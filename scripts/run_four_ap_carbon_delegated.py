"""Commission one independent Carbon team with the frozen four-AP brief.

Run from the project root. Logs remain in the neutral temporary workspace.
Supply a new label for each run. The native route uses the CLI's default lead and
built-in research child. Historical named-profile attempts and host replays are
distinguished in the review record.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import stat
import subprocess
import tempfile
from pathlib import Path

from consult_gemini import MODEL, check_workspace, digest, find_agy


def guard_path(path: Path) -> None:
    for part in (path, *path.parents):
        if part.exists() and part.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"reparse point: {part}")


def create(path: Path, data: str) -> None:
    guard_path(path)
    with path.open("x", encoding="utf-8", newline="\n") as output:
        output.write(data)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("label")
    parser.add_argument("--replay", type=Path, metavar="EVENTS_JSONL",
                        help="replay one rejected delegation issued by a previous Carbon lead")
    parser.add_argument("--role", choices=["matching-reader", "subrank-reader", "seven-reader"])
    args = parser.parse_args()
    label = args.label
    if not label.isalnum():
        raise ValueError("label must be alphanumeric")
    if bool(args.replay) != bool(args.role):
        parser.error("--replay and --role must be specified together")
    repo = Path.cwd()
    brief = (repo / "packets/four-ap-independent-orchestration.md").read_bytes()
    out = repo / "reviews"
    guard_path(out)
    verdict = out / f"december-carbon-{label}.md"
    metadata = out / f"december-carbon-{label}.json"
    if verdict.exists() or metadata.exists():
        raise FileExistsError("a run with this label already exists")
    temp_root = Path(tempfile.gettempdir())
    guard_path(temp_root)
    ws = Path(tempfile.mkdtemp(prefix="pt-", dir=temp_root))
    check_workspace(str(ws))
    prompt = brief.decode("utf-8")
    profile_args = []
    if args.replay:
        agents = ws / ".agents/agents"
        guard_path(agents)
        agents.mkdir(parents=True)
        profile_args = ["--agent", "specialist"]
        tasks = []
        for line in args.replay.read_text(encoding="utf-8").splitlines():
            step = json.loads(line).get("step_update", {})
            if step.get("state") == "ERROR":
                tasks.extend(item["initial_prompt"] for item in step.get("subagent_info", {}).get("subagents", [])
                             if item.get("type_name") == args.role)
        if len(tasks) != 1:
            raise ValueError("expected exactly one rejected assignment for the specified child")
        prompt = ("The lead assigned you this specialist task. Return your own findings.\n\n"
                  + tasks[0] + "\n\nSource brief sent to the lead:\n\n" + prompt)
        create(agents / "specialist.md", "---\nname: specialist\n"
               "description: Independent specialist mathematical referee\n"
               "mainAgent: true\nsubagent: false\ntools: [search_web]\ncommandExecutionPolicy: off\n"
               "---\nReview the mathematical text supplied in your prompt. You are the specialist "
               "assigned by its lead reviewer. Published-only searches with generic keywords "
               "are available. Report what you actually checked.\n")
    else:
        prompt = ("Use the built-in research subagent type (TypeName research) for all three "
                  "roles in the commission. Send each reader the relevant mathematical text "
                  "directly in its assignment. The workspace is an empty disposable folder. "
                  "The math is all here. Have each child send its mathematical result directly "
                  "to its parent. Work on your independent integrated answer immediately. "
                  "If a child stalls or cannot report, complete the mathematics yourself "
                  "and return your substantive verdict in the current response, identifying "
                  "which roles returned. Use public searches only for published titles and "
                  "generic subject terms.\n\n" + prompt)
    # The CLI's built-in research child may enumerate its own empty workspace on
    # startup. Permit only that exact literal listing. Strict mode gates other
    # commands, and the tool rules separately deny file and network writes.
    listing = "^Get-ChildItem -Force " + re.escape(str(ws)) + "$"
    allowed = [] if args.replay else [f"command(regex:{listing})", f"unsandboxed(regex:{listing})"]
    settings = {
        "toolPermission": "strict",
        "permissions": {
            "allow": allowed,
            "deny": ["read_file(*)", "read_url(*)", "write_file(*)", "execute_url(*)",
                     "download_url(*)", "mcp(*)"] + (["command(*)", "unsandboxed(*)"] if args.replay else []),
        },
    }
    create(ws / "settings.json", json.dumps(settings))
    command = [find_agy(), "--model", MODEL, *profile_args,
               "--settings", str(ws / "settings.json"), "--disable-slash-commands",
               "--input-format", "stream-json", "--output-format", "stream-json",
               "--print-timeout", "0s", "-p", ""]
    env = {k: v for k, v in os.environ.items()
           if not k.upper().startswith(("CLAUDE", "ANTHROPIC_", "CODEX", "OPENAI_"))}
    request = json.dumps({"event": "user", "message": {"content": prompt}}).encode() + b"\n"
    started = dt.datetime.now(dt.timezone.utc)
    print(f"Workspace {ws}, packet SHA-256 {hashlib.sha256(brief).hexdigest()}", flush=True)
    with (ws / "events.jsonl").open("xb") as stdout, (ws / "stderr.txt").open("xb") as stderr:
        process = subprocess.run(command, input=request, stdout=stdout, stderr=stderr,
                                 env=env, cwd=ws)
    ended = dt.datetime.now(dt.timezone.utc)
    raw = (ws / "events.jsonl").read_bytes()
    result = digest(raw.decode("utf-8", errors="replace"))
    answer = result.pop("answer") or ""
    # Transcript excerpts are in the answer. The raw stream includes private conversation ids.
    steps = [{k: v for k, v in s.items() if k in {"step_type", "tool", "state"}}
             for s in result["tool_steps"]]
    info = {"requested_model": MODEL, "reported_model": result["model_reported"],
            "started_utc": started.isoformat(), "ended_utc": ended.isoformat(),
            "exit_code": process.returncode, "status": result["status"],
            "reason": result["finished_reason"], "error": result["error"],
            "usage": result["usage"], "tool_steps": steps, "answer_chars": len(answer),
            "role": args.role or "lead", "host_replay": bool(args.replay),
            "source_packet_sha256": hashlib.sha256(brief).hexdigest(),
            "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
            "events_sha256": hashlib.sha256(raw).hexdigest(),
            "answer_sha256": hashlib.sha256(answer.encode()).hexdigest()}
    if answer.strip():
        create(verdict, answer)
    create(metadata, json.dumps(info, indent=2, ensure_ascii=False) + "\n")
    print(f"Model {info['reported_model']}, status {info['status']}, "
          f"reason {info['reason']}, answer characters {len(answer)}", flush=True)
    if process.returncode or info["reported_model"] != MODEL or info["status"] != "SUCCESS" or not answer.strip():
        raise SystemExit(3)


if __name__ == "__main__":
    main()
