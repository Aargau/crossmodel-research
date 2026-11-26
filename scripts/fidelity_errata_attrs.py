"""Find claimed corrections that live only in a `@[stacks TAG "..."]` attribute comment.

Usage: python fidelity_errata_attrs.py <lean-repo> <errata.jsonl> <out.jsonl>

fidelity_errata.py reads docstrings. Tag 053U showed that a claim can sit in the attribute
comment alone ("a gap in the source's statement") while the docstring words it in a way the
patterns miss ("its statement overreaches there"). This reads every attribute comment, applies
the same patterns plus a few for that wording, and reports the tags that the docstring scan
did not already have. It is a lead list, not a list of claims: each needs reading.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_errata as fe  # noqa: E402
import fidelity_lib as fl  # noqa: E402

EXTRA = re.compile(
    r"overreach|gap in the (?:source|tag|statement)|(?:source|tag|statement|lemma)[^.]{0,80}"
    r"\b(?:is|are|was) false\b|\bis false\b[^.]{0,60}(?:source|tag|Stacks|as stated|as printed)"
    r"|not true as|does not hold as|fails as (?:stated|printed)|misstate", re.I)
ATTR = re.compile(r'@\[[^\]"]*\bstacks\s+([0-9A-Z]{4})\s+"((?:[^"\\]|\\.)*)"', re.S)


def main() -> None:
    lean_repo, errata_path, out_path = sys.argv[1:4]
    known = set()
    for ln in open(errata_path, encoding="utf-8"):
        if ln.strip():
            known.update(json.loads(ln).get("tags") or [])
    files = subprocess.run(
        ["git", "-C", lean_repo, "grep", "-l", "-E", r'stacks [0-9A-Z]{4} "', fl.LEAN_COMMIT,
         "--", "*.lean"], capture_output=True, check=True).stdout.decode("utf-8").splitlines()
    rows, attrs = [], 0
    for entry in files:
        path = entry.split(":", 1)[1]
        src = fl.git_show(lean_repo, fl.LEAN_COMMIT, path)
        for m in ATTR.finditer(src):
            attrs += 1
            tag, comment = m.group(1), re.sub(r"\\\s*\n\s*", "", m.group(2))
            hit = fe.CLAIM.search(comment) or EXTRA.search(comment)
            if hit:
                rows.append({"tag": tag, "path": path, "phrase": hit.group(0),
                             "known": tag in known, "comment": comment[:600]})
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    tags = {r["tag"] for r in rows}
    new = sorted(t for t in tags if t not in known)
    print("files with a commented attribute:", len(files), "| attribute comments:", attrs)
    print("comments matching a claim pattern:", len(rows), "| tags:", len(tags),
          "| already in the docstring scan:", len(tags) - len(new), "| new:", len(new))
    print("new tags:", " ".join(new))


if __name__ == "__main__":
    main()
