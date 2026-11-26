"""Rerun every check script of the second errata pass and compare with the saved output.

Usage: python run_all.py [<out.json>]

Each check_<TAG>.py in this folder was written by a helper session while it checked one
claimed erratum; it prints one line per check, starting with `ok` or `FAIL`, and the helper
saved what it printed beside it as check_<TAG>.out.txt. This runs each script again (with
`-I -X utf8`; without `-I` if the script imports sympy), counts the ok and FAIL lines, and
says whether the output is the same as the saved one. A rerun reproduces a computation. It
does not check that the computation is the right one for the claim.
"""
from __future__ import annotations

import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OK = re.compile(r"^\s*(?:\[?ok\]?|OK)\b", re.I)
BAD = re.compile(r"^\s*\[?FAIL", re.I)


def norm(text: str) -> list[str]:
    return [ln.rstrip() for ln in text.replace("\r\n", "\n").split("\n") if ln.strip()]


def main() -> None:
    rows = []
    for path in sorted(glob.glob(os.path.join(HERE, "check_*.py"))):
        name = os.path.basename(path)
        src = open(path, encoding="utf-8").read()
        flags = ["-X", "utf8"] if re.search(r"^\s*(?:import|from)\s+sympy", src, re.M) else [
            "-I", "-X", "utf8"]
        res = subprocess.run([sys.executable] + flags + [path], capture_output=True, cwd=HERE)
        out = res.stdout.decode("utf-8", "replace")
        lines = norm(out)
        saved_path = path[:-3] + ".out.txt"
        saved = norm(open(saved_path, encoding="utf-8", errors="replace").read()) \
            if os.path.exists(saved_path) else None
        row = {"script": name, "exit": res.returncode,
               "ok": sum(1 for ln in lines if OK.match(ln)),
               "fail": sum(1 for ln in lines if BAD.match(ln)), "lines": len(lines),
               "same_as_saved": None if saved is None else saved == lines,
               "sympy": "-I" not in flags}
        rows.append(row)
        print("%-22s exit %d  ok %3d  FAIL %d  lines %3d  same as saved: %s%s" % (
            name, row["exit"], row["ok"], row["fail"], row["lines"], row["same_as_saved"],
            "  (sympy)" if row["sympy"] else ""))
        if res.returncode != 0:
            print("   stderr:", res.stderr.decode("utf-8", "replace").strip()[-300:])
    print("scripts: %d | nonzero exit: %d | with a FAIL line: %d | differing from saved: %d" % (
        len(rows), sum(1 for r in rows if r["exit"]), sum(1 for r in rows if r["fail"]),
        sum(1 for r in rows if r["same_as_saved"] is False)))
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
            json.dump(rows, f, indent=1)
            f.write("\n")


if __name__ == "__main__":
    main()
