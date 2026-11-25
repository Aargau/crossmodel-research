"""Leads of a worse kind than a mislabelled twin: a declaration that claims a whole tag, whose
docstring says a result is carried or taken as an input, and which is the ONLY whole-tag carrier
of that tag (no Mathlib registration either). If the docstring is right, the tag is listed as
formalized while only a conditional form exists.

Usage: python fidelity_sole.py <screen.jsonl> <index-dir> [signal ...]

<screen.jsonl> is the output of fidelity_screen.py. A lead is a line to read: most hits are
phrase noise. First confirmed case: tag 08CK (see FINDINGS.md, section E).
"""
import collections
import json
import os
import sys

screen, idx = sys.argv[1], sys.argv[2]
signals = set(sys.argv[3:]) or {"carried", "input"}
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

leads, seen_rows = [], 0
for line in open(screen, encoding="utf-8"):
    r = json.loads(line)
    if not r["claims_whole_tag"] or not (signals & set(r["hits"])):
        continue
    if not r["path"].startswith("StacksFrontier/"):
        continue
    seen_rows += 1
    for tag in r["tags"]:
        if len(whole[tag]) == 1 and whole[tag][0]["path"] == r["path"] and not added[tag]:
            leads.append((tag, r))
print("whole-tag Frontier declarations with signal %s: %d" % (sorted(signals), seen_rows))
print("of those, the only whole-tag carrier of their tag, no Mathlib registration: %d"
      % len(leads))
for tag, r in sorted(leads, key=lambda x: x[0]):
    print("=" * 100)
    print(tag, "|", r["kind"], r["name"], "| part-carriers of this tag:", parts[tag])
    print("  ", r["path"])
    print("   hits:", {k: v for k, v in r["hits"].items() if k in signals})
    print("   unused hyps:", r["unused_hyps"])
    for c in r["context"][:2]:
        print("   ", c[:520])
