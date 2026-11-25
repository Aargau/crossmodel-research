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
8. **A second packet type: statement fidelity.** Proposed 24 November 2026 with the fidelity set
   (`protocol/fidelity-v1-prereg.md`). The packet holds a source statement and a formal
   statement, with no argument. The reviewer answers faithful, more general, weaker, different
   or cannot determine, and names the first discrepancy. Protocol v1 has no instruction for
   this; the pre-registration carries one. Astra has not seen this design.
9. **A runner's configuration is part of what the reviewer sees.** A Codex smoke test on
   24 November tried to reach a local MCP server, so user-level connectors load by default. For
   blind runs, start the runner without user configuration
   (`codex exec --ignore-user-config --ephemeral`, and the equivalent elsewhere), in a folder
   that holds only the packet, and record the flags used. Turning user configuration off also
   changed the reasoning effort from "high" to "none", so set effort explicitly and record it.
   Correction, same day: the first draft of this item read the smoke test's 26,318 tokens as
   evidence that user instructions were loaded. A run with user configuration off still used
   23,171 tokens on a prompt of about 3,600 characters, so most of that is the runner's own
   overhead and says nothing about user instructions.
