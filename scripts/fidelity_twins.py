"""Find "twins": two theorems that claim the same whole tag and reach the same conclusion,
where one needs more explicit hypotheses than the other.

Usage: python fidelity_twins.py <lean-repo> <index-dir> <out.jsonl>

This is the structural form of the first verified finding (tag 0D01), with no reliance on what
docstrings say: a conditional version of a result kept its `@[stacks TAG]` after an
unconditional version was added. The one with extra hypotheses does not state the tag.
A pair is a lead to read. Extra hypotheses can also be harmless restatements.
"""
from __future__ import annotations

import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_index as fi  # noqa: E402
import fidelity_lib as fl  # noqa: E402


def split_statement(sig: str) -> tuple[list[str], str] | None:
    """(explicit binder groups, conclusion) of a theorem signature."""
    depth, i, n = 0, 0, len(sig)
    groups, start = [], None
    while i < n:
        c = sig[i]
        if c in fl.OPEN:
            if depth == 0:
                start = i
            depth += 1
        elif c in fl.CLOSE:
            depth -= 1
            if depth == 0 and start is not None:
                groups.append(sig[start:i + 1])
        elif depth == 0 and c == ":" and sig[i:i + 2] != ":=":
            concl = " ".join(sig[i + 1:].split())
            explicit = [" ".join(g.split()) for g in groups if g.startswith("(") and " : " in g]
            return explicit, concl
        i += 1
    return None


def main() -> None:
    repo, idx, out = sys.argv[1:4]
    by_tag = collections.defaultdict(list)
    for line in open(os.path.join(idx, "tags.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        if r["kind"] in ("theorem", "lemma") and not r["part"]:
            by_tag[r["tag"]].append(r)
    multi = {t: v for t, v in by_tag.items() if len(v) > 1}
    paths = sorted({r["path"] for v in multi.values() for r in v})
    parsed = {}
    for path, raw in fi.cat_batch(repo, paths):
        src = fl.strip_comments(raw)
        cache: dict = {}
        for d in fl.parse_decls(src):
            if not fl.stacks_tags(d["attrs"]) or d["sig"] is None:
                continue
            ns = fi.namespaces_at(src, d["start"], cache)
            n = d["name"]
            full = n[7:] if n.startswith("_root_.") else ".".join(ns + [n])
            parsed[(path, full)] = split_statement(d["sig"])
    leads = []
    for tag, rows in sorted(multi.items()):
        items = [(r, parsed.get((r["path"], r["name"]))) for r in rows]
        items = [(r, s) for r, s in items if s]
        for a in range(len(items)):
            for b in range(a + 1, len(items)):
                (ra, (ha, ca)), (rb, (hb, cb)) = items[a], items[b]
                if ca == cb and len(ha) != len(hb) and len(ca) > 20:
                    more, fewer = (ra, ha, rb, hb) if len(ha) > len(hb) else (rb, hb, ra, ha), None
                    rm, hm, rf, hf = more
                    extra = [h for h in hm if h not in hf]
                    leads.append({"tag": tag, "conditional": rm["name"], "path": rm["path"],
                                  "unconditional": rf["name"], "path_unconditional": rf["path"],
                                  "extra_hypotheses": extra, "n_more": len(hm),
                                  "n_fewer": len(hf), "conclusion": ca[:300]})
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in leads:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tags with two or more whole-tag theorems:", len(multi))
    print("twin pairs with the same conclusion and different hypothesis counts:", len(leads))
    for r in leads:
        print("--", r["tag"], r["conditional"].split(".")[-1], "(%d)" % r["n_more"], "vs",
              r["unconditional"].split(".")[-1], "(%d)" % r["n_fewer"])
        for h in r["extra_hypotheses"][:6]:
            print("      +", h[:150])


if __name__ == "__main__":
    main()
