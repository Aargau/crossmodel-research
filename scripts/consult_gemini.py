"""Put one prompt to a Google model through the Antigravity CLI (`agy`). The third arm.

Usage: python consult_gemini.py <prompt-file> <out-dir> <label>
           [--model=gemini-4-carbon-high] [--timeout=<seconds>] [--ws-root=<dir>]

The run gets the prompt text and nothing else. How that is arranged, and what was observed on
25 November 2026 with gemini-4-carbon-low (probes kept outside the repo):

- `agy -p` is an agent with about sixty tools. Settings alone do not close it: under
  `toolPermission: "strict"` with a deny rule for every rule kind the schema has (command,
  unsandboxed, read_file, write_file, read_url, execute_url, mcp), file reads and shell
  commands were refused, but `search_web` ran and so did `invoke_subagent`. The settings
  schema has no key that turns a named tool off.
- What closes it is a custom agent whose `tools` list is empty, chosen with `--agent`. With
  it the model reported one declared tool (`manage_task`, which only looks at background
  tasks that already exist), no tool step appeared in the event stream, and the input fell
  from about 15,000 tokens to about 2,300.
- No memory was seen between runs: a code word given in one run was not known in the next
  run from the same folder. One test, one model; the CLI does keep each conversation on disk
  under its own home, and nothing here stops that.
- The model's context includes the path of the folder it runs from. So the run happens in a
  new folder under the system temp directory with a neutral name, not inside the repo, and
  the runner refuses a folder whose path names another model or sits under project files.
- The deny rules stay on as a second fence. They are passed with `--settings`, which applies
  to the one run and is not saved; the user's own settings file is not touched.

A run is rejected (exit 3) if it timed out, exited nonzero, did not report SUCCESS, gave an
empty answer, used a model other than the one asked for, or shows any tool or subagent step
in its event stream. Old output for the same label is removed first.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

MODEL = "gemini-4-carbon-high"
AGENT_NAME = "reader"
AGENT_FILE = """---
name: reader
description: Answers from the text of the prompt only. Has no tools.
tools: []
mainAgent: true
subagent: false
commandExecutionPolicy: off
---
You answer using only the text in the prompt and your own reasoning. You have no tools.
"""
SETTINGS = {
    "toolPermission": "strict",
    "permissions": {
        "allow": [], "ask": [],
        "deny": ["command(*)", "unsandboxed(*)", "read_file(*)", "write_file(*)",
                 "read_url(*)", "execute_url(*)", "mcp(*)"],
    },
}
PROJECT_MARKERS = (".git", ".agents", "AGENTS.md", "GEMINI.md", "CLAUDE.md")
TELLTALE = ("claude", "anthropic", "codex", "openai", "astra", "gpt")


def find_agy() -> str:
    exe = shutil.which("agy")
    if exe:
        return exe
    guess = os.path.join(os.environ.get("LOCALAPPDATA", ""), "agy", "bin", "agy.exe")
    if os.path.exists(guess):
        return guess
    sys.exit("agy not found on PATH or under %LOCALAPPDATA%\\agy\\bin")


def check_workspace(ws: str) -> None:
    """Refuse a folder that would tell the reader something, or that sits under a project."""
    low = ws.lower()
    for word in TELLTALE:
        if word in low:
            sys.exit("workspace path contains %r: %s" % (word, ws))
    parent = os.path.dirname(ws)
    while True:
        for marker in PROJECT_MARKERS:
            if os.path.exists(os.path.join(parent, marker)):
                sys.exit("workspace sits under %s in %s" % (marker, parent))
        up = os.path.dirname(parent)
        if up == parent:
            return
        parent = up


def digest(stdout: str) -> dict:
    """What the event stream says happened. The answer is the result event's response."""
    out = {"model_reported": None, "permission_mode": None, "tools_listed_by_cli": None,
           "conversation_id": None, "status": None, "error": None, "finished_reason": None, "answer": None,
           "usage": None,
           "turns": None, "steps_finished": {}, "tool_steps": [], "unparsed_lines": 0}
    seen: dict[int, dict] = {}
    for line in stdout.splitlines():
        if not line.strip():
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            out["unparsed_lines"] += 1
            continue
        kind = ev.get("event")
        if kind == "init":
            init = ev.get("init") or {}
            out["model_reported"] = init.get("model")
            out["permission_mode"] = init.get("permission_mode")
            out["tools_listed_by_cli"] = len(init.get("tools") or [])
            out["conversation_id"] = ev.get("conversation_id")
        elif kind == "step_update":
            su = ev.get("step_update") or {}
            stype = su.get("step_type")
            if su.get("state") in ("DONE", "ERROR"):
                out["steps_finished"][stype] = out["steps_finished"].get(stype, 0) + 1
            if stype not in ("user_input", "agent_response", "error_message"):
                info = su.get("tool_info") or {}
                seen[su.get("step_index")] = {
                    "step_type": stype, "tool": su.get("tool_name"), "state": su.get("state"),
                    "parameters": json.dumps(info.get("parameters"), ensure_ascii=False)[:300],
                    "error": ((info.get("error") or {}).get("message") or "")[:300]}
        elif kind == "result":
            r = ev.get("result") or {}
            out["status"] = r.get("status")
            out["error"] = r.get("error")  # for example a quota message; not a tool step
            out["finished_reason"] = r.get("finished_reason")
            out["answer"] = r.get("response")
            out["usage"] = r.get("usage")
            out["turns"] = r.get("num_turns")
    out["tool_steps"] = [seen[k] for k in sorted(seen, key=lambda x: (x is None, x))]
    return out


def main() -> None:
    prompt_file, out_dir, label = sys.argv[1:4]
    model, limit, ws_root = MODEL, 2400, tempfile.gettempdir()
    for a in sys.argv[4:]:
        if a.startswith("--model="):
            model = a.split("=", 1)[1]
        elif a.startswith("--timeout="):
            limit = int(a.split("=", 1)[1])
        elif a.startswith("--ws-root="):
            ws_root = os.path.abspath(a.split("=", 1)[1])
        else:
            sys.exit("unknown argument: " + a)
    prompt = open(prompt_file, encoding="utf-8").read()
    out_dir = os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.join(out_dir, label)
    for ext in (".answer.md", ".meta.json", ".stdout.txt", ".stderr.txt", ".settings.json"):
        if os.path.exists(stem + ext):  # a rerun must not inherit the previous run's answer
            os.remove(stem + ext)

    ws = tempfile.mkdtemp(prefix="rw-", dir=ws_root)
    check_workspace(ws)
    agent_dir = os.path.join(ws, ".agents", "agents")
    os.makedirs(agent_dir)
    agent_path = os.path.join(agent_dir, AGENT_NAME + ".md")
    with open(agent_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(AGENT_FILE)
    settings_path = stem + ".settings.json"
    with open(settings_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(SETTINGS, f, indent=1)
        f.write("\n")

    cmd = [find_agy(), "--model", model, "--agent", AGENT_NAME, "--settings", settings_path,
           "--disable-slash-commands", "--input-format", "stream-json",
           "--output-format", "stream-json", "--print-timeout", "%ds" % limit, "-p", ""]
    env = {k: v for k, v in os.environ.items()
           if not k.upper().startswith(("CLAUDE", "ANTHROPIC_", "CODEX", "OPENAI_"))}
    line = json.dumps({"event": "user", "message": {"content": prompt}}) + "\n"
    started = dt.datetime.now(dt.timezone.utc)
    # The event stream goes straight to its file, so tool steps and answer text can be seen
    # as they arrive. It does not show thinking: a High run writes its first two lines and
    # then nothing until the answer, so a quiet file does not mean a stalled run.
    with open(stem + ".stdout.txt", "wb") as f_out, open(stem + ".stderr.txt", "wb") as f_err:
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=f_out, stderr=f_err,
                                cwd=ws, env=env)
        timed_out = False
        try:
            proc.communicate(line.encode("utf-8"), timeout=limit + 60)
        except subprocess.TimeoutExpired:
            timed_out = True
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
            proc.communicate()
    ended = dt.datetime.now(dt.timezone.utc)
    stdout = open(stem + ".stdout.txt", encoding="utf-8", errors="replace").read()
    stderr = open(stem + ".stderr.txt", encoding="utf-8", errors="replace").read()

    # Take back what the runner put in the workspace; anything else left there is reported.
    os.remove(agent_path)
    left = []
    for root, dirs, files in os.walk(ws):
        left += [os.path.relpath(os.path.join(root, n), ws) for n in files]
    if not left:
        for d in (agent_dir, os.path.dirname(agent_dir), ws):
            try:
                os.rmdir(d)
            except OSError:
                break

    info = digest(stdout)
    answer = info.pop("answer") or ""
    with open(stem + ".answer.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(answer)
    reasons = []
    if timed_out:
        reasons.append("timed out")
    if proc.returncode != 0:
        reasons.append("exit code %s" % proc.returncode)
    if info["status"] != "SUCCESS":
        reasons.append("status %s" % info["status"])
    if info.get("error"):
        reasons.append("error: %s" % str(info["error"])[:200])
    if info.get("finished_reason") in ("print_timeout", "error"):
        # agy reports status SUCCESS with an empty or partial answer when its own timer fires
        reasons.append("finished: %s" % info["finished_reason"])
    if not answer.strip():
        reasons.append("empty answer")
    if info["model_reported"] != model:
        reasons.append("model reported %s" % info["model_reported"])
    if info["tool_steps"]:
        reasons.append("%d tool or subagent step(s)" % len(info["tool_steps"]))
    meta = {
        "label": label, "arm": "gemini", "role": "reader with the prompt text only",
        "model_requested": model,
        "command": ["agy"] + [("<settings>" if c == settings_path else c) for c in cmd[1:]],
        "agent_file": AGENT_FILE, "settings": SETTINGS,
        "prompt_file": os.path.basename(prompt_file), "prompt_chars": len(prompt),
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "started_utc": started.isoformat(timespec="seconds"),
        "seconds": round((ended - started).total_seconds(), 1),
        "exit_code": proc.returncode, "timed_out": timed_out, "timeout_seconds": limit,
        "workspace_name": os.path.basename(ws), "workspace_left": left,
        "answer_chars": len(answer), "stderr_chars": len(stderr),
        "env_vars_removed": sorted(k for k in os.environ if k not in env),
        "rejected": reasons, **info,
    }
    with open(stem + ".meta.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(label, "exit", proc.returncode, "seconds", meta["seconds"], "model",
          info["model_reported"], "status", info["status"], "tool_steps",
          len(info["tool_steps"]), "answer_chars", len(answer), "usage", info["usage"],
          "left", left, "rejected", reasons or "no")
    if reasons:
        sys.exit(3)


if __name__ == "__main__":
    main()
