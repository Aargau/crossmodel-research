"""Leads of a worse kind than a mislabelled twin: a theorem that claims a whole tag, whose
docstring says something is carried, taken as an input, restricted or a placeholder, and which
is the ONLY whole-tag carrier of that tag (no Mathlib registration either). If the docstring is
right, the tag is listed as formalized while only a conditional or stand-in form carries it.

Usage: python fidelity_sole.py <screen.jsonl> <index-dir> <out.jsonl> [signal ...]

<screen.jsonl> is the output of fidelity_screen.py. Signals default to carried, input, admits
and placeholder. A lead is a line to read: most hits are phrase noise. Leads whose matched
sentence denies the thing ("nothing is carried", "is not needed as a hypothesis") are marked
`denied` and listed last; they are not dropped, because a denial can be stale.

First confirmed case: tag 08CK (FINDINGS.md, section E).
"""
import collections
import json
import os
import re
import sys

DENIED = re.compile(
    r"\b(?:nothing|no hypothesis|no (?:extra |additional |further )?(?:assumption|hypothes[ie]s))"
    r"[^.]{0,80}\b(?:carried|assumed|taken|needed|supplied)"
    r"|\bnot (?:needed|assumed|required|used|taken|supplied)\b|\bis not asked\b"
    r"|does not (?:use|consume|need)|carried (?:out|along|across|back|into|to one another)"
    r"|rather than (?:assumed|taken|supplied)|discharged|unconditional", re.I)


def main() -> None:
    screen, idx, out = sys.argv[1:4]
    signals = set(sys.argv[4:]) or {"carried", "input", "admits", "placeholder"}
    whole = collections.defaultdict(list)   # tag -> whole-tag carriers
    parts = collections.Counter()
    for line in open(os.path.join(idx, "tags.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        if r["part"]:
            parts[r["tag"]] += 1
        else:
            whole[r["tag"]].append(r)
    added = collections.Counter()
    for line in open(os.path.join(idx, "added.jsonl"), encoding="utf-8"):
        added[json.loads(line)["tag"]] += 1

    leads, seen = [], 0
    for line in open(screen, encoding="utf-8"):
        r = json.loads(line)
        hit = signals & set(r["hits"])
        if not hit or r["kind"] not in ("theorem", "lemma"):
            continue
        if not r["path"].startswith("StacksFrontier/"):
            continue
        short = r["name"].split(".")[-1]
        counted = False
        for tag in r["tags"]:
            w = whole[tag]
            # this declaration must itself be the one whole-tag carrier of this tag
            if len(w) != 1 or w[0]["path"] != r["path"] or added[tag] \
                    or w[0]["name"].split(".")[-1] != short:
                continue
            if not counted:
                seen += 1
                counted = True
            ctx = [c for c in r["context"] if c[1:c.find("]")] in hit]
            denied = bool(ctx) and all(DENIED.search(c) for c in ctx)
            leads.append({"tag": tag, "name": w[0]["name"], "path": r["path"],
                          "signals": sorted(hit), "phrases": {k: r["hits"][k] for k in hit},
                          "part_carriers": parts[tag], "unused_hyps": r["unused_hyps"],
                          "denied": denied, "context": ctx[:3]})
    leads.sort(key=lambda x: (x["denied"], x["tag"]))
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in leads:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    live = [r for r in leads if not r["denied"]]
    print("Frontier theorems that are the only whole-tag carrier of a tag, with a signal in",
          sorted(signals), ":", seen, "declarations,", len(leads), "tag leads")
    print("matched sentence denies the thing:", len(leads) - len(live), "| left to read:",
          len(live))
    by = collections.Counter(s for r in live for s in r["signals"])
    print("left to read, by signal:", dict(by))


if __name__ == "__main__":
    main()
