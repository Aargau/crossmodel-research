"""For each tag, has the Stacks Project changed the printed statement since our pinned text?

Usage: python fidelity_errata_upstream.py <text-repo> <newer-commit> <out.jsonl> <tag> ...
       (or `@file` in place of the tags: a file with one tag per whitespace-separated token)

Compares the statement environment of each tag at the pinned commit (fidelity_lib.TEXT_COMMIT)
with the same label at <newer-commit>, ignoring whitespace. A change is a lead that upstream
has already dealt with a claimed erratum; "unchanged" is evidence that it has not. A tag whose
label is missing at the newer commit is reported as such.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_lib as fl  # noqa: E402


def statement_at(repo: str, commit: str, label: str) -> str | None:
    """The statement environment for `label` at `commit`, or None."""
    old_commit, old_cache = fl.TEXT_COMMIT, dict(fl._TEX_CACHE)
    try:
        fl.TEXT_COMMIT = commit
        fl._TEX_CACHE.clear()
        got = fl.tag_statement(repo, label)
    finally:
        fl.TEXT_COMMIT = old_commit
        fl._TEX_CACHE.clear()
        fl._TEX_CACHE.update(old_cache)
    return got[1] if got else None


def main() -> None:
    repo, newer, out = sys.argv[1:4]
    args = sys.argv[4:]
    tags: list[str] = []
    for a in args:
        if a.startswith("@"):
            tags += open(a[1:], encoding="utf-8").read().split()
        else:
            tags.append(a)
    labels = fl.load_tags(repo)
    rows, changed, missing = [], [], []
    cache_new: dict = {}
    for tag in tags:
        label = labels.get(tag)
        if not label:
            rows.append({"tag": tag, "status": "no label at pinned commit"})
            missing.append(tag)
            continue
        old = fl.tag_statement(repo, label)
        old_text = old[1] if old else None
        new_text = statement_at(repo, newer, label)
        if old_text is None or new_text is None:
            status = "statement not located (%s)" % ("pinned" if old_text is None else "newer")
            missing.append(tag)
        elif " ".join(old_text.split()) == " ".join(new_text.split()):
            status = "unchanged"
        else:
            status = "changed"
            changed.append(tag)
        row = {"tag": tag, "label": label, "status": status}
        if status == "changed":
            row["pinned"], row["newer"] = old_text, new_text
        rows.append(row)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tags compared:", len(tags), "| unchanged:",
          sum(1 for r in rows if r["status"] == "unchanged"), "| changed:", len(changed),
          "| not located:", len(missing))
    print("changed:", " ".join(changed) or "none")
    print("not located:", " ".join(missing) or "none")


if __name__ == "__main__":
    main()
