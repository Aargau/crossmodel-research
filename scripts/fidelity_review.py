"""Run one blind review: one prompt, one model, one fresh isolated session.

Usage: python fidelity_review.py <arm> <prompt-file> <out-dir> <label> [--raw-prompt]

<arm> is `claude` or `astra`. The prompt file is normally a packet.md; a one-line frame is put
in front of it. With --raw-prompt the file is sent as it is (used for the isolation probe).

The session runs in a new empty folder, with user configuration, memory, connectors, skills and
tools off as far as each runner allows, and nothing persisted. Everything the runner printed is
kept, with a meta file that records the command, the runner-reported model, tool activity and
whether the folder was still empty afterwards. The script never reads the answer for meaning.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile

FRAME = ("Answer the question in the packet below. Do not use tools or run commands; "
         "everything you are given is in the packet.\n\n")
EFFORT = "high"
MODELS = {"claude": "claude-mythos-5-2", "astra": "gpt-6.2-astra"}
CODEX_OFF = ["memories", "shell_tool", "apps", "plugins", "hooks", "skill_search", "tool_suggest",
             "browser_use", "browser_use_external", "computer_use", "image_generation",
             "view_image", "multi_agent", "goals", "sleep_tool"]
CODEX_CONFIG = ['web_search="disabled"', "project_doc_max_bytes=0", "agents.enabled=false"]


def command(arm: str, iso: str, last: str) -> list[str]:
    if arm == "claude":
        return [shutil.which("claude"), "-p", "--model", MODELS[arm], "--effort", EFFORT,
                "--safe-mode", "--tools", "", "--strict-mcp-config", "--disable-slash-commands",
                "--no-session-persistence", "--output-format", "stream-json", "--verbose"]
    cmd = [shutil.which("codex"), "exec", "-m", MODELS[arm],
           "-c", 'model_reasoning_effort="%s"' % EFFORT,
           "--ignore-user-config", "--ignore-rules", "--ephemeral", "-s", "read-only",
           "--skip-git-repo-check", "--color", "never"]
    for feat in CODEX_OFF:
        cmd += ["--disable", feat]
    for override in CODEX_CONFIG:
        cmd += ["-c", override]
    return cmd + ["--json", "-o", last, "-C", iso, "-"]


def digest(arm: str, stdout: str) -> dict:
    """Runner-reported facts from the event stream. No interpretation of the answer."""
    info = {"model_reported": [], "tools_offered": None, "tool_events": [], "mcp_servers": None,
            "session_id": None, "usage": None, "answer": None, "event_types": {}}
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        t = ev.get("type", "?")
        if arm == "claude":
            key = t + ("/" + ev["subtype"] if ev.get("subtype") else "")
            info["event_types"][key] = info["event_types"].get(key, 0) + 1
            if t == "system" and ev.get("subtype") == "init":
                info["model_reported"].append(ev.get("model"))
                info["tools_offered"] = ev.get("tools")
                info["mcp_servers"] = ev.get("mcp_servers")
                info["session_id"] = ev.get("session_id")
                info["init_extra"] = {k: ev.get(k) for k in
                                      ("cwd", "permissionMode", "slash_commands", "agents",
                                       "skills", "plugins", "memory_paths", "output_style")
                                      if k in ev}
            if t == "assistant":
                msg = ev.get("message", {})
                if msg.get("model"):
                    info["model_reported"].append(msg["model"])
                for c in msg.get("content", []):
                    if c.get("type") in ("tool_use", "server_tool_use"):
                        info["tool_events"].append(c.get("name"))
            if t == "result":
                info["answer"] = ev.get("result")
                info["usage"] = {"usage": ev.get("usage"), "modelUsage": ev.get("modelUsage"),
                                 "cost_usd": ev.get("total_cost_usd"),
                                 "num_turns": ev.get("num_turns"),
                                 "duration_ms": ev.get("duration_ms")}
        else:
            item = ev.get("item") or {}
            key = t + ("/" + item["type"] if item.get("type") else "")
            info["event_types"][key] = info["event_types"].get(key, 0) + 1
            if t == "thread.started":
                info["session_id"] = ev.get("thread_id")
            if item.get("type") and item["type"] not in ("agent_message", "reasoning"):
                info["tool_events"].append(item["type"])
            if t == "item.completed" and item.get("type") == "agent_message":
                info["answer"] = item.get("text")
            if t == "turn.completed":
                info["usage"] = ev.get("usage")
            for k in ("model", "model_slug"):
                if ev.get(k):
                    info["model_reported"].append(ev[k])
    info["model_reported"] = sorted(set(m for m in info["model_reported"] if m))
    return info


def main() -> None:
    arm, prompt_file, out_dir, label = sys.argv[1:5]
    raw_prompt = "--raw-prompt" in sys.argv[5:]
    text = open(prompt_file, encoding="utf-8").read()
    prompt = text if raw_prompt else FRAME + text
    out_dir = os.path.abspath(out_dir)  # the runner's working folder is elsewhere
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.join(out_dir, "%s-%s" % (label, arm))
    iso = tempfile.mkdtemp(prefix="fr-")
    last = stem + ".last.txt"
    cmd = command(arm, iso, last)
    # A session launched from inside another Claude session inherits variables that tie it to
    # the parent (session ids, a messaging socket, the user's email). Drop them all.
    env = {k: v for k, v in os.environ.items()
           if not k.upper().startswith(("CLAUDE", "ANTHROPIC_"))}
    started = dt.datetime.now(dt.timezone.utc)
    limit = 900
    for a in sys.argv[5:]:
        if a.startswith("--timeout="):
            limit = int(a.split("=", 1)[1])
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, cwd=iso, env=env)
    timed_out = False
    try:
        out_b, err_b = proc.communicate(prompt.encode("utf-8"), timeout=limit)
    except subprocess.TimeoutExpired:
        timed_out = True
        # the runner is a shim that starts children; end the whole tree we started
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        out_b, err_b = proc.communicate()
    ended = dt.datetime.now(dt.timezone.utc)
    stdout = out_b.decode("utf-8", "replace")
    stderr = err_b.decode("utf-8", "replace")
    with open(stem + ".stdout.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(stdout)
    with open(stem + ".stderr.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(stderr)
    info = digest(arm, stdout)
    if arm == "astra":
        for ln in stderr.splitlines() + stdout.splitlines():
            if ln.startswith("model:"):
                info["model_reported"] = sorted(set(info["model_reported"] + [ln[6:].strip()]))
        if info["answer"] is None and os.path.exists(last):
            info["answer"] = open(last, encoding="utf-8").read()
    left = os.listdir(iso)
    answer = info.pop("answer")
    with open(stem + ".answer.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(answer or "")
    meta = {
        "label": label, "arm": arm, "model_requested": MODELS[arm], "effort_requested": EFFORT,
        "command": [os.path.basename(cmd[0])] + cmd[1:], "prompt_file": prompt_file,
        "prompt_chars": len(prompt), "frame_added": not raw_prompt,
        "started_utc": started.isoformat(timespec="seconds"),
        "seconds": round((ended - started).total_seconds(), 1), "exit_code": proc.returncode,
        "timed_out": timed_out, "timeout_seconds": limit,
        "isolated_folder_left_behind": left, "answer_chars": len(answer or ""),
        "env_vars_removed": sorted(k for k in os.environ if k not in env), **info,
    }
    with open(stem + ".meta.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
        f.write("\n")
    shutil.rmtree(iso, ignore_errors=True)
    print(label, arm, "exit", proc.returncode, "seconds", meta["seconds"],
          "model", meta["model_reported"], "tool_events", meta["tool_events"],
          "answer_chars", meta["answer_chars"], "left", left)


if __name__ == "__main__":
    main()
