# Second pass on the claimed errata, with controls

25 November 2026. Results are in `RESULTS.md`. This file says what is in the folder.

**Warning before reading any packet.** Each packet in `packets/` holds three control items
that are not marked. One of the three is a made-up claim: text written by the supervisor in
the library's style, alleging an error in a Stacks tag that the library formalizes as printed.
That text is not in the AxiomMath/Stacks library, and the Lean names in it do not exist. The
ten made-up items are tags 0EM9, 0378, 09UV, 053Y, 09HQ, 09H4, 08ZM, 09DY, 0E8M, 0BIH. Do not
quote a packet as the library's documentation without checking the tag against
`control-key/KEY.md`. No batch was rerun, so there are no others.

| Path | What it is |
| --- | --- |
| `RESULTS.md` | Control scores, verdicts, the claims that fail, questions for Justin, limits. |
| `BRIEF.md` | The instructions every reader got. As the first pass, plus a separate verdict on the correction. |
| `unread.json`, `live-tags.txt` | The tags this pass covers and how the list was computed. |
| `control-key/` | The answer key, the made-up excerpts and the batch plan with roles. Never pasted into a packet. Committed before any reader ran. |
| `packets/` | Ten packets, F01 to F10, and a manifest. |
| `reviews/` | Each blind reader's answer and the runner's meta file beside it. |
| `verdicts.jsonl`, `verdicts.md` | The two readers side by side, with the mechanical part of the control scores. |
| `resolve/` | Resolution packets for thirteen items (`config.json`, `prompts/`, `reviews/`) and a second round for two (`config-round2*.json`, `prompts-round2/`, `reviews-round2/`). |
| `helper-notes/` | One file per batch: what a helper session checked for each live item, piece by piece. The helper saw both readers' answers; it is not a blind reader. |
| `checks-rerun.json` | The supervisor's rerun of the helpers' 48 check scripts (`scripts/errata2_checks/`). |
| `adjudication-overrides.json` | The supervisor's own decisions, written by hand, with reasons. |
| `adjudication.jsonl`, `adjudication.md` | One row per claim: shape, settling object, pieces with statuses, two verdicts. Built by `scripts/fidelity_errata_adjudicate2.py`. |

To rebuild the tables after changing an override:

    python -I -X utf8 scripts/fidelity_errata_adjudicate2.py <stacks-text> packets/fidelity-v1/frontier/errata-pass-2 <out.jsonl> <out.md>
    python -I -X utf8 scripts/fidelity_errata_list.py <stacks-text> packets/fidelity-v1/frontier/errata-pass packets/fidelity-v1/frontier/ERRATA-LIST.md packets/fidelity-v1/frontier/errata-pass-2/adjudication.jsonl
