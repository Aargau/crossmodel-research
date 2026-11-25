# Second pass on the claimed errata, with controls

25 November 2026. Results are in `RESULTS.md`. This file says what is in the folder.

**Warning before reading any packet.** Each packet in `packets/` holds three control items
that are not marked. One of the three is a made-up claim: text written by the supervisor in
the library's style, alleging an error in a Stacks tag that the library formalizes as printed.
That text is not in the AxiomMath/Stacks library, and the Lean names in it do not exist. The
ten made-up items are tags 0EM9, 0378, 09UV, 053Y, 09HQ, 09H4, 08ZM, 09DY, 0E8M, 0BIH (and any
listed in `control-key/` for a rerun). Do not quote a packet as the library's documentation
without checking the tag against `control-key/KEY.md`.

| Path | What it is |
| --- | --- |
| `BRIEF.md` | The instructions every reader got. As the first pass, plus a separate verdict on the correction. |
| `unread.json`, `live-tags.txt` | The tags this pass covers and how the list was computed. |
| `control-key/` | The answer key, the made-up excerpts and the batch plan with roles. Never pasted into a packet. |
| `packets/` | Ten packets, F01 to F10, and a manifest. |
| `reviews/` | Each reader's answer and the runner's meta file beside it. |
| `verdicts.jsonl`, `verdicts.md` | The two readers side by side, with control scores. |
| `resolve/` | Resolution packets for the items the readers left open, and the answers. |
| `RESULTS.md` | Control scores, verdicts, adjudication, open questions. |
