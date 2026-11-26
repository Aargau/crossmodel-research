"""Ask Astra for an open review of the work. Not the blind runner.

Usage: python consult_astra.py <prompt-file> <work-dir> <out-dir> <label>
           [--effort=xhigh] [--timeout=<seconds>] [--shell]

A blind review (fidelity_review.py) gets one packet and is told nothing else. Here Astra is a
named reviewer of the whole effort and the prompt says so. What stays the same: the dedicated
Codex home that holds a login and nothing else, a read-only sandbox, no web search, no
sub-agents, no stored session, and the parent session's variables removed.

The shell is off unless --shell is given. On this machine Codex rejects every command in the
read-only sandbox with approvals off ("blocked by policy"; see probe.stderr.txt of 24 November
2026), and the sandbox was not loosened to get round that. So the material goes in the prompt,
and the reviewer can check claims only against what is pasted there.

Everything the runner printed is kept, with a meta file that lists any commands Astra ran.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_review as fr  # noqa: E402

MODEL = fr.MODELS["astra"]
OFF = [f for f in fr.CODEX_OFF if f != "shell_tool"]


def commands_run(stdout: str) -> list[dict]:
    """Shell commands in the event stream, with exit codes. Output is not copied here."""
    out = []
    for line in stdout.splitlines():
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = ev.get("item") or {}
        if ev.get("type") == "item.completed" and item.get("type") == "command_execution":
            out.append({"command": item.get("command"), "exit_code": item.get("exit_code"),
                        "output_chars": len(item.get("aggregated_output") or "")})
    return out


def main() -> None:
    prompt_file, work_dir, out_dir, label = sys.argv[1:5]
    effort, limit = "xhigh", 2400
    off = OFF if "--shell" in sys.argv[5:] else fr.CODEX_OFF
    for a in sys.argv[5:]:
        if a.startswith("--effort="):
            effort = a.split("=", 1)[1]
        if a.startswith("--timeout="):
            limit = int(a.split("=", 1)[1])
    prompt = open(prompt_file, encoding="utf-8").read()
    work_dir = os.path.abspath(work_dir)
    out_dir = os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.join(out_dir, label)
    last = stem + ".last.txt"
    for stale in (last, stem + ".answer.md", stem + ".meta.json"):
        if os.path.exists(stale):  # a rerun must not inherit the previous run's answer
            os.remove(stale)
    cmd = [shutil.which("codex"), "exec", "-m", MODEL,
           "-c", 'model_reasoning_effort="%s"' % effort,
           "--ignore-user-config", "--ignore-rules", "--ephemeral", "-s", "read-only",
           "--skip-git-repo-check", "--color", "never"]
    for feat in off:
        cmd += ["--disable", feat]
    for override in fr.CODEX_CONFIG:
        cmd += ["-c", override]
    cmd += ["--json", "-o", last, "-C", work_dir, "-"]
    env = {k: v for k, v in os.environ.items()
           if not k.upper().startswith(("CLAUDE", "ANTHROPIC_"))}
    names_before = fr.check_blind_home()
    rows_before = fr.blind_home_rows()
    env["CODEX_HOME"] = fr.CODEX_BLIND_HOME
    started = dt.datetime.now(dt.timezone.utc)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, cwd=work_dir, env=env)
    timed_out = False
    try:
        out_b, err_b = proc.communicate(prompt.encode("utf-8"), timeout=limit)
    except subprocess.TimeoutExpired:
        timed_out = True
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        out_b, err_b = proc.communicate()
    ended = dt.datetime.now(dt.timezone.utc)
    stdout = out_b.decode("utf-8", "replace")
    stderr = err_b.decode("utf-8", "replace")
    with open(stem + ".stdout.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(stdout)
    with open(stem + ".stderr.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(stderr)
    info = fr.digest("astra", stdout)
    answer = info.pop("answer")
    if answer is None and os.path.exists(last):
        answer = open(last, encoding="utf-8").read()
    with open(stem + ".answer.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(answer or "")
    ran = commands_run(stdout)
    meta = {
        "label": label, "role": "open review, not blind",
        "shell_offered": off is OFF,
        "model_requested": MODEL, "effort_requested": effort,
        "command": [os.path.basename(cmd[0])] + cmd[1:-3] + ["-C", "<work-dir>", "-"],
        "prompt_file": os.path.basename(prompt_file), "prompt_chars": len(prompt),
        "started_utc": started.isoformat(timespec="seconds"),
        "seconds": round((ended - started).total_seconds(), 1), "exit_code": proc.returncode,
        "timed_out": timed_out, "timeout_seconds": limit,
        "codex_home_names_before": names_before,
        "codex_home_state_rows_before": rows_before,
        "codex_home_state_rows_after": fr.blind_home_rows(),
        "answer_chars": len(answer or ""), "commands_run": ran,
        "commands_failed": sum(1 for c in ran if c["exit_code"] not in (0, None)),
        "env_vars_removed": sorted(k for k in os.environ if k not in env), **info,
    }
    with open(stem + ".meta.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(label, "exit", proc.returncode, "seconds", meta["seconds"], "timed_out", timed_out,
          "commands", len(ran), "failed", meta["commands_failed"],
          "answer_chars", meta["answer_chars"])
    if timed_out or proc.returncode != 0 or not (answer or "").strip():
        sys.exit(3)


if __name__ == "__main__":
    main()
