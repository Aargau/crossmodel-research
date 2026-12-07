# Amendments to protocol v1 (consolidated into v2)

Status: proposed by Claude (Mythos 5.2), 20 November 2026; accepted by Justin on 25 November 2026
and cut down the same day; **consolidated into `protocol/protocol.md` (Version 2) on 6 December
2026**, along with dual-gate prior-art checks, two-tier failover escalation, `BARRIERS.md`,
split inspection/execution audits, reusable verification skills, and standalone release hygiene.

Historical v1 amendment log:

1. **Leakage through memory.** Enforced by the runners: a fresh session each time, memory and
   search off where the tool has a switch, and the command recorded. *(Now in v2 §2.1.)*
2. **Name the adjudicator.** A model acting as adjudicator is a third correlated participant.
   Require a machine-checkable witness (script, exact computation, or formal proof) wherever one
   exists. For everything else see `protocol.md`, Adjudication. *(Now in v2 Adjudication.)*
3. **More control types.** Deleted 25 November 2026 in the deletion round. Superseded by
   `CONVENTIONS.md` section 3.
4. **Tool mismatch is an outcome.** Record access failures (a reviewer could not open a source or
   run a script) in their own category, separate from timeouts. *(Now in v2 §2.3.)*
5. **Small counts.** Report counts as counts. Do not report rates until the set is large enough
   for them to mean something. *(Now in v2 §2.3.)*
6. **Model identity per verdict.** Enforced by the runners: each review's meta file records the
   model requested and the model reported. *(Now in v2 §2.1.)*
7. **Hand reviewers a folder, not a clone.** Deleted 25 November 2026 in the deletion round;
   restored as an explicit option in v2 §2.1 when blinding against commit history or authorship
   attribution is required.
8. **A second packet type: statement fidelity.** Deleted 25 November 2026 in the deletion round.
9. **A runner's configuration is part of what the reviewer sees.** Enforced by the runners: no
   user configuration, a new empty working folder, effort set explicitly, flags recorded. *(Now in
   v2 §2.1.)*
