"""Put the two models' verdicts on the claimed errata side by side.

Usage: python fidelity_errata_tabulate.py <manifest.json> <reviews-dir> <out.jsonl> <out.md>

Reads the header lines `TAG | VERDICT | KIND | sentence` that the brief asks for, from
<reviews-dir>/<packet>-claude.answer.md and <packet>-astra.answer.md. A tag missing from an
answer is recorded as "no line". The script does not judge anything; it lines the answers up
and marks which tags need a reader: any verdict other than `stands`, or two verdicts that
differ.
"""
from __future__ import annotations

import collections
import json
import os
import re
import sys

LINE = re.compile(r"^[\s|`*>-]*(0[0-9A-Z]{3})[`*\s]*\|\s*[`*]*([a-z-]+)[`*]*\s*\|\s*[`*]*"
                  r"([a-z-]+)[`*]*\s*\|\s*(.*?)\s*\|?\s*$")
VERDICTS = {"stands", "fails", "undecided", "not-a-claim"}


def read(path: str) -> dict[str, tuple[str, str, str]]:
    out = {}
    if not os.path.exists(path):
        return out
    for ln in open(path, encoding="utf-8"):
        m = LINE.match(ln.rstrip("\n"))
        if m and m.group(2) in VERDICTS and m.group(1) not in out:
            out[m.group(1)] = (m.group(2), m.group(3), m.group(4))
    return out


def main() -> None:
    manifest, rev, out_jsonl, out_md = sys.argv[1:5]
    man = json.load(open(manifest, encoding="utf-8"))
    rows = []
    for p in man["packets"]:
        got = {arm: read(os.path.join(rev, "%s-%s.answer.md" % (p["id"], arm)))
               for arm in ("claude", "astra")}
        for t in p["tags"]:
            tag = t["tag"]
            c = got["claude"].get(tag, ("no line", "", ""))
            a = got["astra"].get(tag, ("no line", "", ""))
            rows.append({"packet": p["id"], "tag": tag, "claude": c[0], "claude_kind": c[1],
                         "claude_says": c[2], "astra": a[0], "astra_kind": a[1],
                         "astra_says": a[2],
                         "needs_reader": not (c[0] == "stands" and a[0] == "stands")})
    with open(out_jsonl, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    pairs = collections.Counter((r["claude"], r["astra"]) for r in rows)
    md = ["| Tag | Claude | Astra | Kind (Claude / Astra) |", "| --- | --- | --- | --- |"]
    for r in rows:
        md.append("| %s | %s | %s | %s / %s |" % (r["tag"], r["claude"], r["astra"],
                                                 r["claude_kind"] or "-", r["astra_kind"] or "-"))
    with open(out_md, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(md) + "\n")
    print("tags:", len(rows))
    for (c, a), n in sorted(pairs.items(), key=lambda kv: -kv[1]):
        print("  claude %-12s astra %-12s %d" % (c, a, n))
    need = [r for r in rows if r["needs_reader"]]
    print("need a reader:", len(need))
    for r in need:
        print("=" * 100)
        print(r["tag"], "(%s)" % r["packet"])
        print("  claude:", r["claude"], "|", r["claude_kind"], "|", r["claude_says"][:400])
        print("  astra: ", r["astra"], "|", r["astra_kind"], "|", r["astra_says"][:400])


if __name__ == "__main__":
    main()
