#!/usr/bin/env python3
"""Gate A / Gate B Cross-Vocabulary Priority Sweep (`priority_sweep.py`).

Queries zbMATH Open (`api.zbmath.org`), OpenAlex (`api.openalex.org`), and arXiv
(`export.arxiv.org`) in parallel across multiple query translations (primal, dual,
graph/spectral, finite-geometry, MSC codes).

Why this exists:
- Pure-math papers with 0 citations in OpenAlex/Semantic Scholar (e.g., Carbery & Wilheim 2011,
  `Zbl 1223.15031`) or equivalent theorems under another subfield's vocabulary (e.g., Amghibech
  2006 `p`-Laplacian spectral radius vs. `F_2^n` line Kakeya) evade single-vocabulary arXiv/web
  searches.
- Always pass 2-4 cross-vocabulary translations of your target bound/structure before claiming
  a gap is "searched, not found" (Protocol v2.3 §0.1).

Usage:
  python -I -B scripts/priority_sweep.py "Rearrangements of affine subspaces" "signless p-Laplacian star" --limit 5
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding="utf-8")

UA = "Mozilla/5.0 (compatible; CrossModelResearchPrioritySweep/2.3)"


def fetch_zbmath(query: str, limit: int) -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://api.zbmath.org/v1/document/_search?search_string={q}&results_per_page={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8", errors="replace"))
    except Exception as exc:
        return [{"source": "zbMATH", "error": str(exc)}]
    out = []
    for item in (data.get("result") or [])[:limit]:
        authors = [a.get("name", "") for a in (item.get("contributors", {}).get("authors") or [])]
        reviews = item.get("editorial_contributions") or []
        rev_txt = " ".join(rv.get("text", "") for rv in reviews if rv.get("text")).strip()
        links = item.get("links") or []
        doi = next((lk.get("identifier") for lk in links if lk.get("type") == "doi"), None)
        msc = [m.get("code", "") for m in (item.get("msc") or [])[:4]]
        out.append({
            "source": "zbMATH",
            "id": f"Zbl {item.get('identifier')}",
            "year": item.get("year"),
            "title": (item.get("title") or {}).get("title"),
            "authors": authors,
            "doi": doi,
            "msc": msc,
            "url": item.get("zbmath_url"),
            "review_excerpt": rev_txt[:700],
        })
    return out


def fetch_openalex(query: str, limit: int) -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://api.openalex.org/works?search={q}&per-page={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8", errors="replace"))
    except Exception as exc:
        return [{"source": "OpenAlex", "error": str(exc)}]
    out = []
    for w in (data.get("results") or [])[:limit]:
        inv = w.get("abstract_inverted_index") or {}
        abs_txt = ""
        if inv:
            words = sorted((pos, word) for word, plist in inv.items() for pos in plist)
            abs_txt = " ".join(word for _, word in words)
        out.append({
            "source": "OpenAlex",
            "id": w.get("id"),
            "year": w.get("publication_year"),
            "title": w.get("title"),
            "authors": [a.get("author", {}).get("display_name", "") for a in (w.get("authorships") or [])[:5]],
            "doi": w.get("doi"),
            "cited_by_count": w.get("cited_by_count"),
            "oa_url": (w.get("open_access") or {}).get("oa_url"),
            "abstract_excerpt": abs_txt[:500],
        })
    return out


def fetch_arxiv(query: str, limit: int) -> list[dict]:
    q = urllib.parse.quote(f'all:"{query}"')
    url = f"http://export.arxiv.org/api/query?search_query={q}&start=0&max_results={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            xml_bytes = r.read()
        root = ET.fromstring(xml_bytes)
    except Exception as exc:
        return [{"source": "arXiv", "error": str(exc)}]
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for entry in root.findall("a:entry", ns)[:limit]:
        title = " ".join((entry.findtext("a:title", "", ns) or "").split())
        summary = " ".join((entry.findtext("a:summary", "", ns) or "").split())
        aid = (entry.findtext("a:id", "", ns) or "").strip()
        pub = (entry.findtext("a:published", "", ns) or "")[:10]
        authors = [au.findtext("a:name", "", ns) for au in entry.findall("a:author", ns)[:5]]
        out.append({
            "source": "arXiv",
            "id": aid,
            "published": pub,
            "title": title,
            "authors": authors,
            "abstract_excerpt": summary[:500],
        })
    return out


def sweep_query(query: str, limit: int) -> dict:
    with ThreadPoolExecutor(max_workers=3) as ex:
        fz = ex.submit(fetch_zbmath, query, limit)
        fo = ex.submit(fetch_openalex, query, limit)
        fa = ex.submit(fetch_arxiv, query, limit)
        return {
            "query": query,
            "zbmath": fz.result(),
            "openalex": fo.result(),
            "arxiv": fa.result(),
        }


def main() -> int:
    ap = argparse.ArgumentParser(description="Cross-vocabulary Gate A/B priority sweep (zbMATH + OpenAlex + arXiv).")
    ap.add_argument("queries", nargs="+", help="2-5 cross-vocabulary query strings (primal, dual, spectral/graph, MSC)")
    ap.add_argument("--limit", type=int, default=5, help="Max results per source per query (default 5)")
    ap.add_argument("--out-json", default="", help="Optional path to save full JSON sweep record")
    args = ap.parse_args()

    all_results = []
    with ThreadPoolExecutor(max_workers=min(4, len(args.queries))) as ex:
        futs = [ex.submit(sweep_query, q, args.limit) for q in args.queries]
        for f in futs:
            all_results.append(f.result())

    for block in all_results:
        print(f"\n==================== QUERY: {block['query']!r} ====================")
        for src_key in ("zbmath", "openalex", "arxiv"):
            hits = block[src_key]
            print(f"--- {src_key.upper()} ({len(hits)} hits) ---")
            for h in hits:
                if "error" in h:
                    print(f"  [ERROR] {h['error']}")
                    continue
                yr = h.get("year") or h.get("published") or "?"
                au = ", ".join(h.get("authors") or [])
                doi = h.get("doi") or h.get("url") or h.get("id") or ""
                cites = f" [cites={h['cited_by_count']}]" if "cited_by_count" in h else ""
                print(f"  * ({yr}) {h.get('title')} — {au} ({h.get('id')} | {doi}){cites}")
                exc = h.get("review_excerpt") or h.get("abstract_excerpt") or ""
                if exc:
                    print(f"    {exc}")

    if args.out_json:
        with open(args.out_json, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(all_results, fh, indent=2, ensure_ascii=False)
        print(f"\nSaved JSON priority sweep receipt -> {args.out_json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
