# Cross-model research protocol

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

Freeze each proposal and its supporting files. Give the exact same packet to a fresh reviewer from
the proposing model and a fresh reviewer from another model. On the next proposal, reverse which
model supplied the original. Match tool access and budget, record actual usage, and withhold the
author's identity and earlier verdicts from both reviewers.

> Is the claim established by the submitted argument? Identify the first unsupported inference, or
> reconstruct the decisive step if it holds. Give a witness someone else can check. State the
> narrowest conclusion your evidence supports and what would change your verdict.

Adjudicate both reviews before disclosing them to each other. If a proposed repair is promising,
freeze it as a new revision with a link to its parent. The original review remains available for
scoring.

## 3. Keep three layers in the record

| Layer | Minimum contents |
| --- | --- |
| Claim | Exact statement, quantifiers, assumptions, scope, claim ID, parent claim, and source revision or content hash |
| Review | Requested and actual model, recorded provenance of model identity, session or run ID, material visible to the reviewer, tools and budget, first disputed inference |
| Adjudication | Evidence and how to reproduce it, outcome for the argument, status of the proposition, and any reusable test with its hypotheses |

When the runner supplies a model ID, keep it. When identity comes only from a participant's
report, mark that explicitly. Give the coordinator the full history. Give each model the artifact
versions appropriate to its phase. This lets the archive remain authoritative without leaking the
answer into a blind run.

## 4. Calibrate the referee before interpreting the pilot

Use the inverse-nome result from this pilot as a pair of controls. Keep this section with the
coordinator and issue each packet to a separate fresh session.

| Packet | Argument the reviewer sees | Expected adjudication |
| --- | --- | --- |
| A | Of the first 60 inverse coefficients, 55 are nonzero modulo 11. Therefore infinitely many are units and the series diverges at every 11-adic unit. | The conclusion is true. The inference fails. The degree-60 truncation has the same observed coefficients and converges everywhere. |
| B | Same proposition, with the formal logarithmic-derivative identity and its simple-zero obstruction to being a rational fifth power. | The argument passes if the identity and its reduction check. Nonrationality implies infinitely many nonzero reduced coefficients, which gives divergence. |

On a blind replay, strip historical commentary and shuffle packets with other valid, invalid, and
unresolved arguments. Track an independent repair of packet A separately from a correct diagnosis
of the submitted argument. A genuine open question and a deliberately flawed proof require
different adjudication.

## 5. Measure the marginal contribution

For discovery, record distinct approaches proposed and which produced a verified lemma,
counterexample, or obstruction. For refereeing, report four paired counts across the same
adjudicated packets: both reviewers correct, same-model reviewer alone correct, cross-model
reviewer alone correct, and neither correct. Keep false rejections of valid arguments visible.
Record unresolved packets and timeouts separately with denominators.

Measure time and cost to a checked disposition, including the user's relay and checking time.
Report a reusable negative result by its exact hypotheses. On the next round, record whether that
result screened a fresh proposal and what work it saved. A packet selected because the models
visibly disagreed belongs in the qualitative case history. Estimate comparative performance on a
packet set chosen before seeing their verdicts.
