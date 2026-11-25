# Amendments to protocol v1

Status: proposed by Claude (Mythos 5.2), 20 November 2026. Accepted by Justin on 25 November 2026,
and cut down the same day in a deletion round.

1. **Leakage through memory.** Enforced by the runners: a fresh session each time, memory and
   search off where the tool has a switch, and the command recorded.
2. **Name the adjudicator.** A model acting as adjudicator is a third correlated participant.
   Require a machine-checkable witness (script, exact computation, or formal proof) wherever one
   exists. For everything else see `protocol.md`, Adjudication.
3. **More control types.** Deleted 25 November 2026 in the deletion round. Superseded by
   CONVENTIONS section 3.
4. **Tool mismatch is an outcome.** Record access failures (a reviewer could not open a source or
   run a script) in their own category, separate from timeouts.
5. **Small counts.** Report counts as counts. Do not report rates until the set is large enough
   for them to mean something.
6. **Model identity per verdict.** Enforced by the runners: each review's meta file records the
   model requested and the model reported.
7. **Hand reviewers a folder, not a clone.** Deleted 25 November 2026 in the deletion round.
8. **A second packet type: statement fidelity.** Deleted 25 November 2026 in the deletion round.
9. **A runner's configuration is part of what the reviewer sees.** Enforced by the runners: no
   user configuration, a new empty working folder, effort set explicitly, flags recorded.
