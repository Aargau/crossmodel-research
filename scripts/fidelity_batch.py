"""Run a batch of blind reviews: every packet folder given, on both arms, at one effort level.

Usage: python fidelity_batch.py [--claude-model=<id>] [--only=<packet>,<packet>]
           <out-dir> <effort> <jobs> <packets-dir> [<packets-dir> ...]

--claude-model runs the Claude arm on another model (passed to fidelity_review.py as --model;
the second errata pass used claude-opus-5-5). --only limits the run to the named packets.
Each <packets-dir> holds folders with a packet.md. Reviews run a few at a time; each one is its
own process and its own isolated session, started by fidelity_review.py. Prints one line per
review as it finishes.
"""
from __future__ import annotations

import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))


def one(job):
    arm, packet, out_dir, label, effort, model = job
    cmd = [sys.executable, "-I", "-X", "utf8", os.path.join(HERE, "fidelity_review.py"), arm,
           packet, out_dir, label, "--effort=" + effort, "--timeout=1500"]
    if model:
        cmd.append("--model=" + model)
    res = subprocess.run(cmd, capture_output=True)
    line = res.stdout.decode("utf-8", "replace").strip()
    if res.returncode != 0:  # timed out, runner error or empty answer: not a review
        return "%s %s FAILED (exit %d): %s" % (
            label, arm, res.returncode,
            line or res.stderr.decode("utf-8", "replace")[-300:])
    return line


def main() -> None:
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    claude_model = next((a.split("=", 1)[1] for a in flags if a.startswith("--claude-model=")),
                        None)
    only = next((set(a.split("=", 1)[1].split(",")) for a in flags if a.startswith("--only=")),
                None)
    out_dir, effort, jobs_n = args[0], args[1], int(args[2])
    jobs = []
    for d in args[3:]:
        for pid in sorted(os.listdir(d)):
            packet = os.path.join(d, pid, "packet.md")
            if os.path.isfile(packet) and (only is None or pid in only):
                for arm in ("claude", "astra"):
                    jobs.append((arm, packet, out_dir, pid, effort,
                                 claude_model if arm == "claude" else None))
    with ThreadPoolExecutor(jobs_n) as pool:
        for line in pool.map(one, jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main()
