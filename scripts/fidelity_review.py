"""Run one blind review: one prompt, one model, one fresh isolated session.

Usage: python fidelity_review.py <arm> <prompt-file> <out-dir> <label> [--raw-prompt]
           [--effort=low|medium|high|...] [--timeout=<seconds>] [--model=<model-id>]

--model replaces the default model of the chosen arm for this run (added 25 November 2026 for
the second errata pass, whose Claude arm ran on claude-opus-5-5; the default stays as it was).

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
import sqlite3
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
# Codex reads a global AGENTS.md from its home folder and has no switch to skip it, so the
# Astra arm runs from a dedicated home that holds a login and nothing else. The user logs in to
# it once; this script never creates it and never touches credentials.
CODEX_BLIND_HOME = os.environ.get("FIDELITY_CODEX_HOME") or os.path.join(
    os.path.expanduser("~"), ".codex-blind")
CODEX_HOME_FORBIDDEN = ("agents.md", "agents.override.md", "config.toml", "memories", "skills",
                        "prompts", "rules", "plugins")


def blind_home_state() -> tuple[list[str], list[str]]:
    """(names in the dedicated home, the ones that could reach a reviewer)."""
    names = sorted(os.listdir(CODEX_BLIND_HOME))
    bad = [n for n in names if n.lower() in CODEX_HOME_FORBIDDEN or n.lower().endswith(".md")]
    # Codex unpacks its own bundled skills into skills/.system on first run. That is the
    # vendor's default, not the user's content; anything else under skills/ is flagged.
    if "skills" in bad and os.listdir(os.path.join(CODEX_BLIND_HOME, "skills")) == [".system"]:
        bad.remove("skills")
    return names, bad


BOOKKEEPING = {"_sqlx_migrations", "consolidation_progress", "backfill_state", "thread_sections"}


def blind_home_rows() -> dict:
    """Non-empty tables in the home's state databases, as counts. Contents are never read.
    A table outside BOOKKEEPING that gains rows means state is carrying over between runs."""
    out = {}
    for name in sorted(os.listdir(CODEX_BLIND_HOME)):
        if not name.endswith(".sqlite"):
            continue
        uri = "file:" + os.path.join(CODEX_BLIND_HOME, name).replace("\\", "/") + "?mode=ro"
        try:
            con = sqlite3.connect(uri, uri=True, timeout=5)
            tables = [r[0] for r in con.execute(
                "select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
            for t in tables:
                n = con.execute('select count(*) from "%s"' % t).fetchone()[0]
                if n and t not in BOOKKEEPING:
                    out["%s:%s" % (name, t)] = n
            con.close()
        except sqlite3.Error as e:
            out[name] = "unreadable: %s" % e
    return out


def check_blind_home() -> list[str]:
    """Stops the run before it starts if the dedicated home is missing a login or is not bare."""
    if not os.path.isfile(os.path.join(CODEX_BLIND_HOME, "auth.json")):
        sys.exit("Astra arm: %s has no login. Run `codex login` with CODEX_HOME set to it."
                 % CODEX_BLIND_HOME)
    names, bad = blind_home_state()
    if bad:
        sys.exit("Astra arm: %s holds %s. Remove them before a blind run."
                 % (CODEX_BLIND_HOME, bad))
    return names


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
    global EFFORT
    arm, prompt_file, out_dir, label = sys.argv[1:5]
    raw_prompt = "--raw-prompt" in sys.argv[5:]
    for a in sys.argv[5:]:
        if a.startswith("--effort="):  # a rung of the effort ladder; the default is high
            EFFORT = a.split("=", 1)[1]
        if a.startswith("--model="):  # another model on the same arm; recorded in the meta file
            MODELS[arm] = a.split("=", 1)[1]
    text = open(prompt_file, encoding="utf-8").read()
    prompt = text if raw_prompt else FRAME + text
    out_dir = os.path.abspath(out_dir)  # the runner's working folder is elsewhere
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.join(out_dir, "%s-%s" % (label, arm))
    iso = tempfile.mkdtemp(prefix="fr-")
    last = stem + ".last.txt"
    # A rerun under the same label must not pick up the previous run's answer if this one
    # produces none (found in Astra's review of 24 November 2026).
    for stale in (last, stem + ".answer.md", stem + ".meta.json"):
        if os.path.exists(stale):
            os.remove(stale)
    cmd = command(arm, iso, last)
    # A session launched from inside another Claude session inherits variables that tie it to
    # the parent (session ids, a messaging socket, the user's email). Drop them all.
    env = {k: v for k, v in os.environ.items()
           if not k.upper().startswith(("CLAUDE", "ANTHROPIC_"))}
    home_before = rows_before = None
    if arm == "astra":
        home_before = check_blind_home()
        rows_before = blind_home_rows()
        env["CODEX_HOME"] = CODEX_BLIND_HOME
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
        "codex_home": CODEX_BLIND_HOME if arm == "astra" else None,
        "codex_home_names_before": home_before,
        "codex_home_state_rows_before": rows_before,
        "codex_home_state_rows_after": blind_home_rows() if arm == "astra" else None,
        "codex_home_after": dict(zip(("names", "flagged"), blind_home_state()))
        if arm == "astra" else None,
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
    # A run that timed out, failed or gave no answer is not a review. Everything above is
    # still written, so the failure can be read, but the caller must see it as a failure.
    if timed_out or proc.returncode != 0 or not (answer or "").strip():
        sys.exit(3)


if __name__ == "__main__":
    main()
