# Fidelity set v1: dry run of the review runner (coordinator only)

Run 24 November 2026 (Pacific) by Claude (Mythos 5.2) as supervisor. No packet of the set was
used. The three dry-run packets D1, D2 and D3 come from the Core files that were excluded from
the frame. Their reviews are case history, not data.

Runner: `scripts/fidelity_review.py`. One prompt, one model, one new empty folder, nothing
persisted, parent-session environment variables removed, effort "high" on both arms.

## Result in one line

The runner works end to end on both arms. The Claude arm is clean apart from the account email.
The Astra arm at first still loaded the user's global `AGENTS.md`. **That is now closed** with a
dedicated Codex home; see the last section. Everything between here and that section describes
the first pass and is kept as it was written.

## What each arm could see (isolation probe)

A probe prompt asked each arm what instructions, personal details and tools it could see. The
answers are self-reports. The probe outputs are not committed, because they quote the user's
instruction file and email.

| | Claude arm (`claude -p`) | Astra arm (`codex exec`) |
| --- | --- | --- |
| User instruction file | Not loaded (`--safe-mode`) | **Loaded.** It quoted the global `AGENTS.md`, with the user's name and standing instructions, under `--ignore-user-config` and with `project_doc_max_bytes=0` |
| Memory | None reported | None reported |
| Personal details | **Account email**, attached by the runner | Name and workstation, from `AGENTS.md` |
| Tools offered | None (`--tools ""`; the init event lists none) | An `exec` host with `apply_patch`, MCP resource listing and a clock. Web access and agent spawning went away once `web_search="disabled"` and `agents.enabled=false` were set |
| MCP servers | None | None configured once user configuration is off |
| Model identity in the artifacts | `claude-mythos-5-2`, from the API response | Requested with `-m gpt-6.2-astra`. The JSON event stream carries no model field, and the text header only repeats the request |

## What went wrong along the way

1. `-o` with a relative path fails, because the runner's working folder is elsewhere. Fixed:
   paths are made absolute.
2. `--disable code_mode_host` hangs Codex. The probe ran past five minutes and was stopped. A
   Codex process from that run may still be alive; it could not be told apart from the user's
   own Codex processes, so nothing was killed. The runner now ends its own process tree on
   timeout.
3. `--ignore-user-config` does not skip the global `AGENTS.md`, and the documentation names no
   switch that does. A clean `CODEX_HOME` does skip it, but an empty one is not logged in
   (checked with `codex login status`). Getting credentials into a clean home is the user's
   step.
4. `--disable shell_tool` and `--disable multi_agent` alone did not remove the `exec` host or
   the collaboration tools. `agents.enabled=false` removed the latter. The `exec` host stays.
5. The plant brief sent to Astra earlier the same day used `--ignore-user-config` too, so that
   session also had the global `AGENTS.md` in context. The plants are not blind material, so
   this changes nothing about them, but the note in `NOTES.md` that the session ran "with user
   configuration off" overstates it.

## The six dry-run reviews

| Packet | Claude | Astra | Tool events |
| --- | --- | --- | --- |
| D1 (tag 0EXN) | weaker: the Galois clause is missing | different statement: the Galois clause is missing | none |
| D2 (tag 0753) | cannot determine: needs `Algebra.IsSplit` | cannot determine: needs `Algebra.IsSplit` | none |
| D3 (tag 09I8) | weaker: states only the "because" clause | weaker as stated: same clause | none |

Time was 10 to 47 seconds a review. The Claude arm cost 0.11 to 0.22 USD a review at list
price; the Astra arm used about 10,000 input tokens a review. Twenty-four packets on two arms is
a small run.

## What the dry run says about the design

- **The two labels "weaker" and "different statement" are not used the same way.** On D1 both
  arms named the same missing clause and chose different labels. Score acceptable against
  defective, plus the named discrepancy, as the pre-registration says. Do not score the five-way
  label.
- **D3 is weaker by construction** (its tag is carried by three declarations, so the rule would
  have excluded it), and both arms said so. That is one sanity check of the instruction, no
  more.
- **Partial coverage in human-reviewed code, again.** D1's Core declaration states only the
  degree half of tag 0EXN and has no part comment. With F4 that makes two of the Core
  declarations looked at closely so far. Whether the other half is tagged on another
  declaration was not checked in either case. The six unaltered controls rest on the assumption
  this puts in doubt.
- **The builder misses definitions more than one import away.** `Algebra.IsSplit` was not
  supplied for D2, and both arms correctly declined to judge. Some packets of the set will get
  "cannot determine" for the same reason. Deepening the search before any review is cheap;
  afterwards it changes the packets.
- **Answer length differs by a factor of three to five** (Claude about 2,000 characters, Astra
  400 to 700). The leaked `AGENTS.md` asks for concise prose, so the difference cannot be
  attributed to the models until the leak is closed.

## Before the real run

1. Close the Astra leak. Options: a dedicated `CODEX_HOME` that the user logs in to once; or
   load the user's instruction file on both arms and call the comparison "as this user runs
   them"; or accept and record the asymmetry.
2. Decide whether the account email on the Claude arm matters. No switch was found that removes
   it while keeping subscription login.
3. Decide whether to deepen the definition search and rebuild before any review.
4. Decide what the unaltered controls are expected to be, given F4 and D1.

## Second pass: dedicated Codex home

The user chose a dedicated Codex home and logged in to it (`~/.codex-blind`). The runner now
sets `CODEX_HOME` to it for the Astra arm. Before each run it refuses to start if that folder
lacks a login or holds an instruction file, a config file, or user skills, prompts, rules,
plugins or memories. It records the folder's file names and the row counts of its state
databases before and after. It never reads or writes credentials.

- **Probe:** from the dedicated home Astra reported no name, no email, no instruction file and
  no memory. The only personal trace is the Windows user folder name in the working path. The
  `exec` host is still offered; web access and agent spawning are still off.
- **Three reviews re-run** (D1, D2, D3) from the dedicated home: all completed, no tool events,
  same verdicts as the first pass (different statement, cannot determine, weaker).
- **No state carried over.** The state databases held no rows outside schema bookkeeping before
  or after any of the three runs.
- **What Codex adds to the home by itself:** its bundled skills under `skills/.system`, a model
  cache, logs and empty state databases. These are the vendor's defaults. The guard allows
  `skills/.system` and flags anything else under `skills/`.

**Correction to the first pass.** It suggested that Astra's short answers might come from the
leaked instruction file, which asks for concise prose. They do not. Without the file the three
answers were 523, 611 and 427 characters, against 417, 694 and 445 with it. The length
difference between the arms belongs to the models or their runners.

Status after the second pass: both arms are ready for blind runs as far as this dry run can
show. Items 2 to 4 under "Before the real run" are still open.

