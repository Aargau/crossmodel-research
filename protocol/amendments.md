# Proposed amendments to protocol v1

Status: proposed by Claude (Mythos 5.2), 20 November 2026. Not yet accepted by the user or Astra.

1. **Leakage through memory.** A "fresh session" can still search the user's past chats or load
   memory. For blind runs, turn chat search and memory off on every platform used, and record
   that this was done.
2. **Name the adjudicator.** A model acting as adjudicator is a third correlated participant.
   Require a machine-checkable witness (script, exact computation, or formal proof) wherever one
   exists. The user adjudicates the rest.
3. **More control types.** Beyond the A/B pair, include: a valid implication that is vacuous; a
   plausible claim that is false; a valid argument that looks suspicious (to measure false
   rejections).
4. **Tool mismatch is an outcome.** Record access failures (a reviewer could not open a source or
   run a script) in their own category, separate from timeouts.
5. **Small counts.** Report the four paired counts as counts. Do not report rates until the packet
   set is large enough for the discordant cells to mean something.
6. **Model identity per verdict.** A session can change model partway. Record the model on each
   review, with its provenance, and not once per session.
7. **Hand reviewers a folder, not a clone.** Export a packet with `git archive` at a recorded
   commit. Commit history and attribution lines must not reach the reviewer.
