"""Put every resolution packet in a folder to one outside model. One line per finished run.

Usage: python fidelity_resolve_run.py <arm> <prompts-dir> <reviews-dir> <workers> [<tag> ...]

<arm> is `astra` (consult_astra.py, extra-high effort), `carbon` (consult_gemini.py,
gemini-4-carbon-high) or `opus` (fidelity_review.py: the isolated Claude arm on
claude-opus-5-5 at extra-high effort; its files are named <TAG>-opus-claude.*). Prompts are <prompts-dir>/<TAG>-resolve-prompt.md; output goes to
<reviews-dir>/<TAG>-<arm>.*. With no tags, every prompt in the folder is run. A run that its
runner rejects is reported as FAILED and is not retried here.
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))


def one(arm: str, tag: str, prompts: str, reviews: str) -> str:
    prompt = os.path.join(prompts, "%s-resolve-prompt.md" % tag)
    label = "%s-%s" % (tag, arm)
    if arm == "astra":
        work = tempfile.mkdtemp(prefix="rv-")  # an empty folder; the prompt holds everything
        cmd = [sys.executable, "-I", "-X", "utf8", os.path.join(HERE, "consult_astra.py"),
               prompt, work, reviews, label, "--effort=xhigh", "--timeout=2400"]
    elif arm == "carbon":
        cmd = [sys.executable, "-I", "-X", "utf8", os.path.join(HERE, "consult_gemini.py"),
               prompt, reviews, label, "--model=gemini-4-carbon-high", "--timeout=2400"]
    elif arm == "opus":
        cmd = [sys.executable, "-I", "-X", "utf8", os.path.join(HERE, "fidelity_review.py"),
               "claude", prompt, reviews, label, "--effort=xhigh", "--timeout=2400",
               "--model=claude-opus-5-5"]
    else:
        sys.exit("unknown arm: " + arm)
    proc = subprocess.run(cmd, capture_output=True)
    out = proc.stdout.decode("utf-8", "replace").strip().splitlines()
    tail = out[-1] if out else proc.stderr.decode("utf-8", "replace").strip()[-300:]
    return "%s %s: %s" % ("ok    " if proc.returncode == 0 else "FAILED", label, tail)


def main() -> None:
    arm, prompts, reviews, workers = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    tags = sys.argv[5:] or sorted(n.split("-")[0] for n in os.listdir(prompts)
                                  if n.endswith("-resolve-prompt.md"))
    os.makedirs(reviews, exist_ok=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = [pool.submit(one, arm, tag, prompts, reviews) for tag in tags]
        for job in as_completed(jobs):
            print(job.result(), flush=True)


if __name__ == "__main__":
    main()
