# Cross-model research protocol

Accepted by Justin on 25 November 2026, and cut down the same day in a deletion round. The full
earlier text is in the git history. Working rules are in `packets/fidelity-v1/CONVENTIONS.md`.

Version 1, 20 November 2026. Written by Astra at the user's request. Transcribed by Claude from the
user's ChatGPT library; the two tables were rebuilt from page text. Check against the original
before treating the wording as authoritative.

Section 1.1 was added on 25 November 2026.

Use two experiments to answer two questions. Independent proposals test whether a second model
finds another mathematical approach. Review of the same frozen argument tests whether it catches
an error the first model would carry forward. A single research run can supply material for both.

## 1. Collect independent proposals

Freeze a problem brief with the precise target, allowed facts, and a budget for time, model usage,
and tools. Give each proposer the identical brief in a fresh session. Withhold the route history,
earlier verdicts, and competing proposals until submissions are locked. Record any prior exposure
you know about. A bare prompt on a familiar public problem cannot guarantee the model has never
seen the problem.

Give each proposer this instruction.

> Give your most promising construction, its first indispensable lemma, and the cheapest
> calculation or counterexample that could make you abandon it. State what would still be missing
> if the lemma held.

Assign a route label before revealing authorship. Use the indispensable lemma to identify
duplicates. Keep a proposal that uses familiar mathematics if its first decisive test differs.

### 1.1 Pair a proof attempt with a counterexample search

Give two different models the same frozen claim, with its exact quantifiers, hypotheses and
definitions. Assign one role to each in separate sessions.

- **Prover.** Try to prove the claim. If the proof is incomplete, identify the first step you
  cannot justify and what would close the gap.
- **Counterexample seeker.** Write out the logical negation and try to establish it. Supply
  the witnesses or general argument its quantifiers require. For example, to refute “every
  admissible input has a solution,” give one input, verify every hypothesis and show why no
  allowed solution works for it. If the search is inconclusive, report the strongest candidate
  or obstruction you found and what you checked.

Freeze both attempts and their supporting files as separate packets, even if incomplete.
Record both packet revisions or content hashes before either model sees the other's work.
Then exchange those exact packets between the same two models.

Ask the prover to test the proposed counterexample and point to the proof step that excludes
it or fails on it. If the search produced no candidate, check which cases it actually ruled
out. Ask the counterexample seeker to identify the first unsupported inference in the proof
or explain why the decisive step holds.

Collect both reviews before sharing either verdict. Adjudicate each attempt on its evidence.
If neither attempt settles the claim, record it as open. Freeze any repair as a new revision
linked to the original attempt.

## 2. Compare reviewers on the same work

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
