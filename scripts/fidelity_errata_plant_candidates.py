"""List Stacks tags that could carry a false-erratum control: carried by exactly one theorem
of StacksCore with a bare `@[stacks TAG]`, and with no hit in either errata screen.

Usage: python fidelity_errata_plant_candidates.py <index-dir> <text-repo> <errata.jsonl>
           <errata-attrs.jsonl>

<index-dir> holds tags.jsonl from fidelity_index.py. Prints tag, label, file, declaration and
signature length. A candidate is only that: whoever writes a control still reads the
declaration and checks that it states the printed result.
"""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_lib as fl  # noqa: E402


def main():
    index_dir, text_repo, errata, attrs = sys.argv[1:5]
    tags = collections.defaultdict(list)
    for l in open(os.path.join(index_dir, "tags.jsonl"), encoding="utf-8"):
        r = json.loads(l)
        tags[r["tag"]].append(r)
    hit = set()
    for l in open(errata, encoding="utf-8"):
        hit.update(json.loads(l)["tags"])
    for l in open(attrs, encoding="utf-8"):
        hit.add(json.loads(l)["tag"])
    labels = fl.load_tags(text_repo)
    out = []
    for t, v in sorted(tags.items()):
        if t in hit or len(v) != 1:
            continue
        r = v[0]
        if r["tier"] != "StacksCore" or r["part"] or r["kind"] not in ("theorem", "lemma"):
            continue
        out.append((t, labels.get(t, ""), r["path"], r["name"], r["sig_lines"]))
    print(len(out), "candidates; tags with any screen hit:", len(hit))
    for o in out:
        print("	".join(str(x) for x in o))


if __name__ == "__main__":
    main()
