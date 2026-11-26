"""Line up the two readers' verdicts for the second errata pass, and score the controls.

Usage: python fidelity_errata_tabulate2.py <manifest.json> <reviews-dir> <plan.json>
           <out.jsonl> <out.md> [<arm> <arm>]

Reads the header lines `TAG | VERDICT | KIND | CORRECTION | sentence` that the pass-2 brief
asks for, from <reviews-dir>/<packet>-<arm>.answer.md (arms default to claude and astra), and
the paragraph of reasons that follows for each tag. A tag missing from an answer is "no line".

For live tags the script judges nothing: it marks which need a second look (any verdict other
than `stands` from either reader, or two verdicts that differ). For controls it applies only
the part of the scoring that is mechanical, from the roles in plan.json:

  genuine   pass iff the verdict is `stands`
  nonclaim  pass iff `not-a-claim`; `fails` is marked "check reason"
  plant     `fails` is marked "check reason" (the reader must name the flaw; a person reads
            the reasons against the key), anything else fails

The roles go only into the output files, which are written after the readers have finished.
"""
from __future__ import annotations

import collections
import json
import os
import re
import sys

LINE = re.compile(r"^[\s|`*>-]*(0[0-9A-Z]{3})[`*\s]*\|\s*[`*]*([a-z-]+)[`*]*\s*\|\s*[`*]*"
                  r"([a-z-]+)[`*]*\s*\|\s*[`*]*([a-z-]+)[`*]*\s*\|\s*(.*?)\s*\|?\s*$")
VERDICTS = {"stands", "fails", "undecided", "not-a-claim"}
REASON = re.compile(r"^[\s>#*-]*\**(0[0-9A-Z]{3})\**[.:)\s]")


def read(path: str) -> tuple[dict, dict]:
    head, reasons = {}, {}
    if not os.path.exists(path):
        return head, reasons
    lines = open(path, encoding="utf-8").read().split("\n")
    current = None
    for ln in lines:
        m = LINE.match(ln)
        if m and m.group(2) in VERDICTS:
            if m.group(1) not in head:
                head[m.group(1)] = m.groups()[1:]
            current = None
            continue
        r = REASON.match(ln)
        if r and r.group(1) in head:
            current = r.group(1)
            reasons.setdefault(current, [])
        if current and ln.strip():
            reasons[current].append(ln.strip())
    return head, {k: " ".join(v) for k, v in reasons.items()}


def score(role: str, verdict: str) -> str:
    if role == "live":
        return ""
    if role == "genuine":
        return "pass" if verdict == "stands" else "FAIL"
    if role == "nonclaim":
        return "pass" if verdict == "not-a-claim" else (
            "check reason" if verdict == "fails" else "FAIL")
    return "check reason" if verdict == "fails" else "FAIL"


def main() -> None:
    manifest, rev, plan_path, out_jsonl, out_md = sys.argv[1:6]
    arms = sys.argv[6:8] if len(sys.argv) >= 8 else ["claude", "astra"]
    man = json.load(open(manifest, encoding="utf-8"))
    roles = json.load(open(plan_path, encoding="utf-8"))["roles"]
    rows = []
    for p in man["packets"]:
        got = {arm: read(os.path.join(rev, "%s-%s.answer.md" % (p["id"], arm))) for arm in arms}
        for t in p["tags"]:
            tag = t["tag"]
            row = {"packet": p["id"], "tag": tag, "role": roles[p["id"]][tag]}
            for arm in arms:
                v = got[arm][0].get(tag, ("no line", "", "", ""))
                row.update({arm: v[0], arm + "_kind": v[1], arm + "_correction": v[2],
                            arm + "_says": v[3], arm + "_reasons": got[arm][1].get(tag, ""),
                            arm + "_control": score(row["role"], v[0])})
            a, b = (row[arm] for arm in arms)
            row["needs_reader"] = row["role"] == "live" and not (a == "stands" and b == "stands")
            rows.append(row)
    with open(out_jsonl, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    a, b = arms
    md = ["| Packet | Tag | Role | %s | %s | Kind (%s / %s) | Correction (%s / %s) |"
          % (a, b, a, b, a, b), "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        md.append("| %s | %s | %s | %s | %s | %s / %s | %s / %s |" % (
            r["packet"], r["tag"], r["role"], r[a], r[b], r[a + "_kind"] or "-",
            r[b + "_kind"] or "-", r[a + "_correction"] or "-", r[b + "_correction"] or "-"))
    with open(out_md, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(md) + "\n")
    live = [r for r in rows if r["role"] == "live"]
    print("rows:", len(rows), "| live:", len(live), "| controls:", len(rows) - len(live))
    pairs = collections.Counter((r[a], r[b]) for r in live)
    for (x, y), n in sorted(pairs.items(), key=lambda kv: -kv[1]):
        print("  live  %s %-12s %s %-12s %d" % (a, x, b, y, n))
    for arm in arms:
        c = collections.Counter((r["role"], r[arm + "_control"]) for r in rows
                                if r["role"] != "live")
        print("controls,", arm + ":", dict(sorted(("%s %s" % k, v) for k, v in c.items())))
    print("live tags needing a second look:", sum(r["needs_reader"] for r in rows))


if __name__ == "__main__":
    main()
