"""Screen every tagged declaration in the library for cheap signs of a statement that does not
say what its tag says. A hit is a lead to read, not a finding.

Usage: python fidelity_screen.py <lean-repo> <out.jsonl>

Signals, all mechanical:
  admits      the declaration's own docstring admits a restriction ("special case", "we assume",
              "weaker", "only prove ...") while the attribute claims the whole tag (no part
              comment)
  input       the docstring says a result is taken as a hypothesis or an input
  placeholder the docstring says placeholder, stub, TODO, vacuous, surrogate and the like
  other_tag   the declaration's name or docstring names a different Stacks tag than the one
              in its attribute (the kind of mis-tag reported in upstream issue 26)
  trivial     the statement's conclusion is `True`, or it assumes `False`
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

DOC_DECL = re.compile(
    r"/--(?P<doc>(?:(?!-/).)*)-/\s*(?P<attrs>(?:@\[[^\]]*\]\s*)+)"
    r"(?P<head>(?:(?:private|protected|noncomputable|public|nonrec)\s+)*"
    r"(?P<kind>theorem|lemma|def|abbrev|instance|structure|class)\s+(?P<name>[^\s:({\[]+))",
    re.S)
SIGNALS = {
    "admits": re.compile(
        r"special case|particular case|\bonly (?:prove|state|treat|handle|cover|establish|show)"
        r"|restrict(?:ed|ion)? to\b|\bweaker\b|\bpartial(?:ly)?\b|not (?:the )?full\b"
        r"|simplified|simplification|under the (?:additional|extra|further|stronger)"
        r"|(?:additional|extra|further|stronger) (?:assumption|hypothes[ie]s)"
        r"|\bwe (?:also |additionally |further )?assume\b|assuming (?:in addition|moreover|also)"
        r"|instead of the (?:full|general)|does not (?:cover|include|prove|state|treat)"
        r"|not (?:covered|included|proved|stated|treated)", re.I),
    "input": re.compile(
        r"as (?:a |an )?(?:explicit |extra |additional )?hypothes[ie]s\b|taken as (?:a |an )?"
        r"(?:hypothes|input|assumption|given)|\bis (?:an |taken as an )?input\b|as (?:an )?input\b"
        r"|black[- ]box|supplied (?:as|by the caller)|caller[- ]supplied|must be supplied"
        r"|abstract(?:ed)? (?:as|into) (?:a |an )?hypothes", re.I),
    # the pattern of the first verified finding (tag 0D01): the statement assumes results the
    # source proves, with a docstring that says they are carried because the library lacks them
    "carried": re.compile(
        r"\b(?:is|are|both of which are|which (?:is|are)) carried\b|carried as (?:a |an )?"
        r"(?:hypothes|assumption|input|field|data)|(?:not|n't|neither is|none (?:is|are)) "
        r"(?:yet )?(?:in|available in|part of) (?:this |the )?library"
        r"|does not consume|do(?:es)? not use (?:them|it|this hypothes)"
        r"|recorded as `_|conditional (?:on|form|version|statement)", re.I),
    "placeholder": re.compile(
        r"placeholder|\bstub\b|\bTODO\b|\bFIXME\b|not yet (?:formali|proved|available|in)"
        r"|\bmorally\b|surrogate|\bproxy\b|stand-in|vacuous|\bdummy\b|degenerate", re.I),
}
TAG_IN_TEXT = re.compile(r"\b(0[0-9A-Z]{3})\b")
TRIVIAL = re.compile(r":\s*True\s*$|\(\s*\w+\s*:\s*False\s*\)|\[\s*Fact\s+False\s*\]")


def work(args):
    repo, paths = args
    rows = []
    n_decl = 0
    for path, raw in fi.cat_batch(repo, paths):
        if raw is None or "stacks" not in raw:
            continue
        for m in DOC_DECL.finditer(raw):
            st = fl.stacks_tags(m.group("attrs"))
            if not st:
                continue
            n_decl += 1
            doc = " ".join(m.group("doc").split())
            tags = {t for t, _ in st}
            whole = any(not part for _, part in st)
            hits = {}
            context = []
            for name, rx in SIGNALS.items():
                found = sorted({x.group(0).lower() for x in rx.finditer(doc)})
                if found:
                    hits[name] = found
                    for x in list(rx.finditer(doc))[:3]:  # the sentence around each phrase
                        a = max(0, x.start() - 260)
                        context.append("[%s] ...%s..." % (name, doc[a:x.end() + 260]))
            mentioned = {t for t in TAG_IN_TEXT.findall(m.group("name") + " " + doc)
                         if re.search(r"[A-Z]", t) or re.search(r"\d{3}", t)}
            # a tag-like token in the name, or "Tag XXXX" in the docstring, that is not ours
            other = {t for t in TAG_IN_TEXT.findall(m.group("name"))} - tags
            other |= {t for t in re.findall(r"[Tt]ag\s+(0[0-9A-Z]{3})\b", doc)} - tags
            if other:
                hits["other_tag"] = sorted(other)
            end = fl.signature_end(raw, m.start("head"))
            sig = raw[m.start("head"):end] if end else ""
            if sig and TRIVIAL.search(" ".join(sig.split())):
                hits["trivial"] = ["conclusion True or hypothesis False"]
            # a hypothesis whose name starts with an underscore is one the proof never uses
            unused = sorted(set(re.findall(r"[({]\s*(_h\w*)\s*:", sig)))
            if unused:
                hits["unused_hyp"] = unused
            if hits:
                rows.append({"path": path, "tier": path.split("/")[0], "kind": m.group("kind"),
                             "name": m.group("name"), "tags": sorted(tags),
                             "claims_whole_tag": whole, "hits": hits,
                             "doc": doc[:900], "context": context,
                             "unused_hyps": sorted(set(re.findall(r"\(\s*(_h\w*)\s*:", sig))),
                             "sig_lines": sig.count("\n") + 1 if sig else None})
    return rows, n_decl


def main() -> None:
    repo, out = sys.argv[1], sys.argv[2]
    names = [n for n in fl.git_tree(repo, fl.LEAN_COMMIT)
             if n.endswith(".lean") and n.startswith(("StacksCore/", "StacksFrontier/"))]
    jobs = [(repo, names[i:i + 400]) for i in range(0, len(names), 400)]
    total, n_all = [], 0
    with Pool(min(24, os.cpu_count() or 4)) as pool:
        for rows, n in pool.imap_unordered(work, jobs):
            total += rows
            n_all += n
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in total:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tagged declarations with a docstring:", n_all, " with any signal:", len(total))
    for sig in list(SIGNALS) + ["other_tag", "trivial", "unused_hyp"]:
        hit = [r for r in total if sig in r["hits"]]
        print("  %-12s %6d   claiming the whole tag: %d" % (
            sig, len(hit), sum(1 for r in hit if r["claims_whole_tag"])))


if __name__ == "__main__":
    main()
