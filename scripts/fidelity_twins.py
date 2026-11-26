"""Find "twins": two theorems that claim the same whole tag and have the same conclusion text,
where one has more explicit binder groups than the other.

Usage: python fidelity_twins.py <lean-repo> <index-dir> <out.jsonl>

This is the structural form of the first verified finding (tag 0D01), with no reliance on what
docstrings say: a conditional version of a result kept its `@[stacks TAG]` after an
unconditional version was added. A pair is a lead to read and nothing more.

What the script does not know (from Astra's review of 24 November 2026, each seen in the data):
- It counts parenthesized binder groups, so data such as `(k K : Type u)` counts like a
  hypothesis, and instance arguments and section variables are not counted at all.
- "more" and "fewer" are counts, not logic. It never tests whether one set of hypotheses
  implies the other. For 06FP the theorem with fewer groups is the one with the stronger
  hypothesis. `only_in_fewer` is there for that: when it is not empty the pair is a variant.
- Pairs with equal counts, a reworded conclusion, or an untagged twin (08CK) are not found.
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
                    rm, hm, rf, hf = (ra, ha, rb, hb) if len(ha) > len(hb) else (rb, hb, ra, ha)
                    leads.append({"tag": tag, "more": rm["name"], "path_more": rm["path"],
                                  "fewer": rf["name"], "path_fewer": rf["path"],
                                  "only_in_more": [h for h in hm if h not in hf],
                                  "only_in_fewer": [h for h in hf if h not in hm],
                                  "n_more": len(hm), "n_fewer": len(hf),
                                  "conclusion": ca[:300]})
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in leads:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tags with two or more whole-tag theorems:", len(multi))
    print("twin pairs with the same conclusion and different binder-group counts:", len(leads))
    print("of those, variants (each side has a group the other lacks):",
          sum(1 for r in leads if r["only_in_fewer"]))
    for r in leads:
        print("--", r["tag"], r["more"].split(".")[-1], "(%d)" % r["n_more"], "vs",
              r["fewer"].split(".")[-1], "(%d)" % r["n_fewer"])
        for h in r["only_in_more"][:6]:
            print("      + only in more: ", h[:150])
        for h in r["only_in_fewer"][:6]:
            print("      - only in fewer:", h[:150])


if __name__ == "__main__":
    main()
