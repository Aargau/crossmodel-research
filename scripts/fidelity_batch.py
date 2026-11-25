"""Run a batch of blind reviews: every packet folder given, on both arms, at one effort level.

Usage: python fidelity_batch.py <out-dir> <effort> <jobs> <packets-dir> [<packets-dir> ...]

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
    arm, packet, out_dir, label, effort = job
    res = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", os.path.join(HERE, "fidelity_review.py"), arm,
         packet, out_dir, label, "--effort=" + effort, "--timeout=1500"],
        capture_output=True)
    line = res.stdout.decode("utf-8", "replace").strip()
    if res.returncode != 0:  # timed out, runner error or empty answer: not a review
        return "%s %s FAILED (exit %d): %s" % (
            label, arm, res.returncode,
            line or res.stderr.decode("utf-8", "replace")[-300:])
    return line


def main() -> None:
    out_dir, effort, jobs_n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    jobs = []
    for d in sys.argv[4:]:
        for pid in sorted(os.listdir(d)):
            packet = os.path.join(d, pid, "packet.md")
            if os.path.isfile(packet):
                for arm in ("claude", "astra"):
                    jobs.append((arm, packet, out_dir, pid, effort))
    with ThreadPoolExecutor(jobs_n) as pool:
        for line in pool.map(one, jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main()
