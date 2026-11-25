"""Find places where the library's own documentation says the Stacks Project text is wrong:
a gap in a proof, a typo, a statement that is false or ill-defined as written, a hypothesis the
source needs and does not state.

Usage: python fidelity_errata.py <lean-repo> <out.jsonl>

Each hit is a claim made by whoever wrote the docstring (in `StacksFrontier`, an AI). It is a
lead to check against the Stacks text, which needs no Lean: read the tag, read the claim, look
for the counterexample. A confirmed one is an erratum for the Stacks Project, not for this
library. First case read: tag 0E8S (a scheme with exactly one closed point).

Scans the docstring of every tagged declaration and every module docstring (`/-! ... -/`) of a
file that carries a tag.
"""
from __future__ import annotations

import json
import os
import re
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_index as fi  # noqa: E402
import fidelity_lib as fl  # noqa: E402
from fidelity_screen import DOC_DECL  # noqa: E402

CLAIM = re.compile(
    r"gap in the source|the source'?s? (?:proof|argument) (?:has|contains|leaves|skips|omits|"
    r"is (?:incomplete|wrong|incorrect|circular))"
    r"|\btypos?\b|\bmisprints?\b|\berrat(?:um|a)\b"
    r"|(?:false|wrong|incorrect|not true|ill-defined|not well[- ]defined) as (?:literally )?"
    r"(?:stated|written)|as literally (?:stated|written)"
    r"|literal (?:statement|reading|form)[^.]{0,60}(?:false|fails|collapses|wrong|vacuous|"
    r"weaker|stronger|cannot)"
    r"|the source (?:is (?:wrong|incorrect|mistaken|false|imprecise)|omits|forgets|misstates|"
    r"should (?:say|read|assume|require)|must (?:mean|intend|assume)|tacitly|implicitly)"
    r"|(?:tacit|implicit|unstated|missing) (?:assumption|hypothes[ie]s)[^.]{0,40}(?:source|tag|"
    r"Stacks)|(?:source|tag|Stacks)[^.]{0,60}(?:tacit|implicit|unstated)(?:ly)? "
    r"(?:assum|hypothes|requir)"
    r"|counterexample to (?:the )?(?:source|tag|lemma|statement|literal)"
    r"|(?:the )?(?:tag|lemma|source|statement) (?:is false|fails (?:for|when|without))"
    r"|cannot be dropped|is false without|fails without"
    # added 25 November: the wording of 0DHM and 0DHP, which the first version missed
    r"|corrected (?:statement|form|version|hypothes[ie]s|clause)"
    r"|\bas printed\b|printed (?:statement|form|proof|lemma|proposition)"
    r"|as (?:written|stated),? (?:it|this|the \w+) (?:is false|fails)", re.I)
STACKS_TAG = re.compile(r"@\[[^\]]*\bstacks\s+([0-9A-Z]{4})")
MODULE_DOC = re.compile(r"/-!(?P<doc>(?:(?!-/).)*)-/", re.S)


def excerpts(doc: str):
    for m in CLAIM.finditer(doc):
        a, b = max(0, m.start() - 380), min(len(doc), m.end() + 380)
        yield m.group(0).lower(), doc[a:b]


def work(args):
    repo, paths = args
    rows = []
    for path, raw in fi.cat_batch(repo, paths):
        if raw is None or "stacks" not in raw:
            continue
        file_tags = sorted(set(STACKS_TAG.findall(raw)))
        if not file_tags:
            continue
        for m in DOC_DECL.finditer(raw):
            st = fl.stacks_tags(m.group("attrs"))
            if not st:
                continue
            doc = " ".join(m.group("doc").split())
            for phrase, ctx in excerpts(doc):
                rows.append({"path": path, "where": "declaration", "name": m.group("name"),
                             "tags": sorted({t for t, _ in st}), "phrase": phrase,
                             "context": ctx})
        for m in MODULE_DOC.finditer(raw):
            doc = " ".join(m.group("doc").split())
            for phrase, ctx in excerpts(doc):
                rows.append({"path": path, "where": "module", "name": None,
                             "tags": file_tags, "phrase": phrase, "context": ctx})
    return rows


def main() -> None:
    repo, out = sys.argv[1], sys.argv[2]
    names = [n for n in fl.git_tree(repo, fl.LEAN_COMMIT)
             if n.endswith(".lean") and n.startswith(("StacksCore/", "StacksFrontier/"))]
    jobs = [(repo, names[i:i + 400]) for i in range(0, len(names), 400)]
    total = []
    with Pool(min(24, os.cpu_count() or 4)) as pool:
        for rows in pool.imap_unordered(work, jobs):
            total += rows
    total.sort(key=lambda r: (r["tags"], r["path"], r["where"]))
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in total:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    files = {r["path"] for r in total}
    print("claims that the source is wrong, by phrase match:", len(total), "in", len(files),
          "files")
    by: dict = {}
    for r in total:
        key = r["phrase"].split()[0] if r["phrase"].split() else r["phrase"]
        by[key] = by.get(key, 0) + 1
    for k, v in sorted(by.items(), key=lambda kv: -kv[1])[:25]:
        print("  %-14s %d" % (k, v))


if __name__ == "__main__":
    main()
