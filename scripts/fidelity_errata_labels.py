"""Corrected statements that carry a bare tag.

Usage: python fidelity_errata_labels.py <errata.jsonl> <index-dir> <out.jsonl>

<errata.jsonl> is the output of fidelity_errata.py. A row is a lead when a tagged declaration's
own docstring says the source is wrong or that the statement is a corrected one, and the
declaration carries that tag with no attribute comment. By the library's convention a bare
attribute claims the tag as printed; a corrected statement is not the tag as printed, and its
neighbours (0DHL, 0DHN, 0EFI, 0B9A) say so in the comment. First cases found by hand: 0DHM and
0DHP.

A lead still has to be read: the docstring may be saying that no correction was needed, or the
claim may concern a different tag named in the same docstring.
"""
from __future__ import annotations

import collections
import json
import os
import re
import sys

STRONG = re.compile(r"errat|corrected|as printed|printed (?:statement|form|lemma|proposition)|"
                    r"false|fails|gap in|counterexample|incorrect|not true|wrong", re.I)
DENY = re.compile(r"no errat|not an errat|needs no errat|no correction|is not corrected", re.I)


def main() -> None:
    errata, idx, out = sys.argv[1:4]
    by_decl = collections.defaultdict(list)   # (path, short name) -> tag rows
    for line in open(os.path.join(idx, "tags.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        by_decl[(r["path"], r["name"].split(".")[-1])].append(r)
    leads = {}
    marked = set()
    for line in open(errata, encoding="utf-8"):
        r = json.loads(line)
        if r["where"] != "declaration" or not STRONG.search(r["phrase"]):
            continue
        short = r["name"].split(".")[-1]
        for t in by_decl.get((r["path"], short), []):
            if t["part"]:
                marked.add((t["tag"], t["name"]))
                continue
            key = (t["tag"], t["name"])
            row = leads.setdefault(key, {"tag": t["tag"], "name": t["name"], "path": r["path"],
                                         "kind": t["kind"], "phrases": [], "context": [],
                                         "denies": False})
            if r["phrase"] not in row["phrases"]:
                row["phrases"].append(r["phrase"])
                ctx = r["context"]
                at = max(ctx.lower().find(r["phrase"]), 0)
                row["context"].append(ctx[max(0, at - 260):at + 300])
            row["denies"] = row["denies"] or bool(DENY.search(r["context"]))
    rows = sorted(leads.values(), key=lambda x: (x["denies"], x["tag"]))
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tagged declarations whose own docstring claims a correction or an error:")
    print("  with an attribute comment on that tag:", len(marked))
    print("  with a bare attribute (leads):", len(rows),
          "| of which the docstring denies an erratum:", sum(1 for r in rows if r["denies"]))
    print("  distinct tags among the bare leads:", len({r["tag"] for r in rows}))


if __name__ == "__main__":
    main()
