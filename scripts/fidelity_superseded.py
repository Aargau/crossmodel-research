"""Find declarations that claim a whole tag although the library's own text says they are a
conditional form of another declaration.

Usage: python fidelity_superseded.py <lean-repo> <out.jsonl>

The pattern comes from the first verified finding (tag 0D01): the library proves a result twice,
first with the hard inputs taken as hypotheses and later without them, and the earlier,
conditional declaration keeps `@[stacks TAG]` with no part comment.

Two mechanical tests, both leads to read, not findings:
  named_conditional   another declaration's docstring names this one next to words such as
                      "conditional form", "takes ... as a hypothesis", "supersedes"
  self_conditional    this declaration's own docstring says it is conditional, or that results
                      are carried as hypotheses
A lead is reported only when the declaration carries a `stacks` attribute with no part comment.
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

CUE = re.compile(r"conditional|as (?:a |an )?(?:explicit )?hypothes[ie]s|supersed|same statement "
                 r"with|unconditional form of|takes? .{0,80}? as (?:a |its )?hypothes", re.I)
SELF = re.compile(r"carried as hypothes|are carried as|is carried as|conditional (?:on|only on) "
                  r"|this statement (?:too )?is (?:\*)?conditional|neither is in the library", re.I)
NAME = re.compile(r"`([A-Za-z_][\w.']*)`")


def work(args):
    repo, paths = args
    decls, mentions = [], []
    for path, raw in fi.cat_batch(repo, paths):
        if raw is None or "stacks" not in raw:
            continue
        for m in DOC_DECL.finditer(raw):
            st = fl.stacks_tags(m.group("attrs"))
            doc = " ".join(m.group("doc").split())
            name = m.group("name")
            if st:
                decls.append({"path": path, "name": name, "kind": m.group("kind"),
                              "whole": sorted(t for t, part in st if not part),
                              "parts": sorted(t for t, part in st if part),
                              "self": bool(SELF.search(doc)),
                              "self_text": (lambda x: doc[max(0, x.start() - 200):x.end() + 200]
                                            if x else "")(SELF.search(doc))})
            for cue in CUE.finditer(doc):
                window = doc[max(0, cue.start() - 260):cue.end() + 260]
                for other in NAME.findall(window):
                    short = other.split(".")[-1]
                    if short != name.split(".")[-1] and len(short) > 6:
                        mentions.append((short, name, path, window))
    return decls, mentions


def main() -> None:
    repo, out = sys.argv[1], sys.argv[2]
    names = [n for n in fl.git_tree(repo, fl.LEAN_COMMIT)
             if n.endswith(".lean") and n.startswith(("StacksCore/", "StacksFrontier/"))]
    jobs = [(repo, names[i:i + 400]) for i in range(0, len(names), 400)]
    decls, mentions = [], []
    with Pool(min(24, os.cpu_count() or 4)) as pool:
        for d, m in pool.imap_unordered(work, jobs):
            decls += d
            mentions += m
    by_short: dict[str, list] = {}
    for short, by, path, window in mentions:
        by_short.setdefault(short, []).append((by, path, window))
    leads = []
    for d in decls:
        if not d["whole"]:
            continue
        short = d["name"].split(".")[-1]
        named = by_short.get(short, [])
        if d["self"] or named:
            leads.append({**d, "named_by": [{"by": b, "path": p, "text": w}
                                            for b, p, w in named[:3]]})
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in leads:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("declarations claiming a whole tag:", sum(1 for d in decls if d["whole"]))
    print("leads:", len(leads), " self_conditional:", sum(1 for r in leads if r["self"]),
          " named_conditional:", sum(1 for r in leads if r["named_by"]))


if __name__ == "__main__":
    main()
