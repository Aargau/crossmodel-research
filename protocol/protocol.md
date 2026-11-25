# Cross-model research protocol

Accepted by Justin on 25 November 2026, and cut down the same day in a deletion round. The full
earlier text is in the git history. Working rules are in `packets/fidelity-v1/CONVENTIONS.md`.

Version 1, 20 November 2026. Written by Astra at the user's request. Transcribed by Claude from the
user's ChatGPT library; the two tables were rebuilt from page text. Check against the original
before treating the wording as authoritative.

The first version described two experiments: independent proposals from two models, and blind
review of the same frozen argument by a second model. The proposals experiment, the referee
calibration and the scoring were never run and were removed in the deletion round. What is still
in force is below.

## Review

Give every reviewer the same frozen packet in a fresh, isolated session with matched tool access.

## Record

The runners' meta files, one beside each answer, are the review record.

## Reporting

A packet selected because the models visibly disagreed belongs in the qualitative case history.

## Sources, pinned

- Lean library: `AxiomMath/Stacks` at commit `f56a316ddf7a930906d88b78d6f9a2668cffd0cf`
  (Apache 2.0). 445 Lean files in `StacksCore` (human-reviewed), 63,768 in `StacksFrontier`
  (written by AxiomProver, not human-reviewed).
- Source text: `stacks/stacks-project` at commit `a5811b23a9bfc23256ca49035d7e121533dd6f29`
  (GNU FDL), the commit the library's `formalization.yaml` names.

## Known limits

From the retired pre-registration. Three limits that concerned only its abandoned draw were left
there.

- The author of Frontier is AxiomProver, so there is no "reviewer from the proposing model".
- Naming style may reveal machine authorship to a reviewer who is looking for it.
- Meanings of Mathlib identifiers are left to the reviewer. Project definitions more than one
  import away are not supplied.
- The session that builds a packet has seen its role and cannot serve as a reviewer of it. Blind
  runs need fresh sessions with chat search and memory off (amendment 1), and without network
  access, since the library is public and a path reveals the tier.

## Adjudication

Decided by Justin on 25 November 2026. Justin cannot read all of the mathematics and does not try
to. He reads a sample: so far, pages on the Stacks site and results in this repository.
Adjudication of mathematical claims is delegated to the supervisor model or to another top-level
model. Each adjudication is recorded as the adjudicator's own, with a status from
`packets/fidelity-v1/CONVENTIONS.md`. A machine check, where one exists, outranks any adjudicator.
Justin decides anything that leaves the repository, and any item the adjudicator could not settle
is brought to him as a framed question.
