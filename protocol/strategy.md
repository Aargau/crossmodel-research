# Checking direction during research

The coordinator can use this at the existing scout or review checkpoint. Keep the entry in the
working ledger. The full protocol is [here](protocol.md). The prompts below fit in one round
of independent proposals and a short decision.

## Before sharing the proposed answer

1. Preserve the human question, constraints and any observation in its original words.
   Record the target, the current plan and the next action the team would take unaided.
2. Choose a trigger. After a stall, ask what fact would unblock the step (**reactive**).
   During success, ask what connects the measured improvement to the objective (**strategic**).
   To **revisit** a dropped lead, retrieve the old objection and identify a changed premise.
3. Ask for separate readings without naming the favored answer. One person can flag the
   assumption and another can devise an example where it fails. Keep participants who
   have seen the discussion out of the independent review pool for this claim.
4. Run the cheapest discriminating test. When choosing between plausible routes, give both
   the same evidence and budget. Either can win. If no test separates them, record the tie.
   Escalate only the decision that needs human judgment.

## Example of a strategic check

A team needs a smaller error **per accepted case**. Its next action is to repeat a filter
that reduced total errors from 20 to 12. Accepted cases also fell from 1,000 to 400.
The rates are 2% and 3%. Repeating the filter on the strength of its total would
reward the wrong behavior. Keep the successful count check, redirect to the rate at
matched coverage, and reopen the filter if it improves that rate. A zero denominator
makes the rate undefined.

## Short entry

```text
Date / route ID / owner / budget left
Original question and constraints
Trigger and observation / plan before discussion
Target / proxy / why a change in the proxy should matter
Alternative / strongest objection / changed premise if revisiting
Test and stop condition fixed before the run
Evidence and exact revision / dissent / who saw what
Decision (continue, redirect, park) / next action / reopen if
Later outcome and remaining uncertainty
```

Use the first six lines before running the test. A short paragraph covering them is enough.
Keep private notes and historical verdicts outside the reviewer copy. Append the result to
the existing entry. A successful technical check and a decision to abandon the route can
both stand.

## Optional byte check for a handoff

Use a clean staging folder with only the allowed files. The example uses PowerShell, Python
3 and the standard library. Run from the repository root. Save the digest independently
with the frozen decision. Use a fresh manifest path for each revision.

```powershell
$digest = python -I -B -S scripts/check_handoff.py freeze ./outgoing ./v1.json claim.md proof.md
if ($LASTEXITCODE) { throw 'freeze failed' }
python -I -B -S scripts/check_handoff.py verify ./received ./v1.json --digest $digest
if ($LASTEXITCODE) { throw 'review blocked by a transport discrepancy' }
```

Verify at the receiving end. Use the original digest, even if a new manifest arrives.
A newline conversion changes bytes. Record that discrepancy separately from the argument.
The tool checks listed files only. Inspect the staging folder separately for extraneous
context. It cannot authenticate the author, establish what a reviewer read, test truth or
prevent a later edit. Use `python -I -B -S scripts/test_check_handoff.py` for controls.

## What to measure

Separate the organization of the work from the timing of human interventions.
A large shared search with centralized selection can concentrate resources. Individual
teams running separate verifiable projects disperse them. In either arrangement a human
can contribute at a single decision or intervene repeatedly. Record interventions by
stage, the time to a confirmed obstacle and final correctness separately.

For a comparison, freeze a common state before the intervention. Compare an unassisted
run, a run with a fixed protocol and one with live human input under matched budgets,
tool access and scoring rules. Keep outcomes from the other arms hidden. Log human
time and charge failed attempts. A written next action documents intent. Only executing
the comparison can show how that choice would have fared.

To isolate the strategic check, pick an observable trigger in advance, for example the
first request to double the scout budget on each route. Log every eligible checkpoint.
Randomly assign a review or the usual continuation while keeping the other changes
fixed. Preserve required checks in both arms. Blind-score validated progress per cost,
including unnecessary pivots and missed opportunities. Decide in advance what difference
would justify the effort. A count of redirects alone cannot establish a benefit.

The review and revisit functions draw on [Supplementary Figure 7j in the Anthropic
conjectures report](https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf#page=49).
The choices of triggers and comparison arms here are proposals for this protocol.
