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

## Check the crossover scale of an empirical floor

Whenever finite searches yield a suspiciously robust positive constant, independently
investigate constructions with bounded overhead and extensive asymptotic gain, and
explicitly estimate the crossover scale before interpreting negative search results.

Suppose evolutionary and algebraic sweeps up to $10^3$ elements repeatedly stabilize at
$G/Q \ge c_{\mathrm{loc}} \approx 0.93$, tempting the team to assume a positive universal
floor. An $n$-fold construction over base alphabet $B = 16$ with bounded cost $G(n) \le G_0 = 4$
and extensive gain $Q(n) = \alpha n - C_0$ ($\alpha \approx 0.42$, fixed carry overhead
$C_0 \approx 1.5$) has $Q(n) \le 0$ for $n \le 3$ and beats $c_{\mathrm{loc}}$ only past
$n_\times \approx (C_0 + G_0/c_{\mathrm{loc}})/\alpha \approx 13.8$, or
$B^{n_\times} > 10^{16}$ elements—thirteen orders of magnitude past any direct search, even
though $\inf G/Q = 0$. Record the maximum searched scale alongside $(n_\times, B^{n_\times})$
before treating zero finite violations as asymptotic evidence.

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

## Prepare an independent ranking

Give the reader one flat list in ID order, with the same fields for every item.
Keep feasibility constraints. Remove priority labels, section headings, grouping,
authorship, earlier verdicts and links that reveal the source ordering. If IDs give
away priority, issue neutral IDs and keep a private crosswalk. Read the final copy
as a reviewer before freezing it. A correct digest can preserve a biased prompt.

For a parked item, the coordinator keeps its original objection and **reopen if**
condition. At both literature gates the sweep owner compares those conditions
against new evidence, queues matching IDs with sources and dates the check.

## Check the packet at both ends

Use a clean staging folder with only the allowed files. The example uses PowerShell, Python
3 and the standard library. Run from the repository root. For blind folders use
`--exact` on **both** commands. Save the digest independently with the frozen
decision. Use a fresh manifest path outside both folders for each revision.

```powershell
$digest = python -I -B -S scripts/check_handoff.py freeze ./outgoing ./v1.json claim.md proof.md --exact
if ($LASTEXITCODE) { throw 'freeze failed' }
# After copying the packet, use the original digest at the receiving end.
python -I -B -S scripts/check_handoff.py verify ./received ./v1.json --digest $digest --exact
if ($LASTEXITCODE) { throw 'review blocked by a transport discrepancy' }
```

Verify at the receiving end. Use the original digest, even if a new manifest arrives.
A newline conversion changes bytes. Record that discrepancy separately from the argument.
Exact mode permits listed files and their parent directories. Extra entries, including
hidden files and empty directories, fail the check. Without the flag the tool checks
listed files only, which is useful in a working tree. Both modes use the same manifest.
Record the mode separately. Use a stable directory on a real path. Linked parents
(such as `/tmp` on some Macs), Windows device names such as `aux.md`, and names
that differ only by case can all cause rejection.

The check covers ordinary directory entries and primary file bytes. Inspect metadata
and the session's other sources of context separately. It cannot authenticate the author,
establish what a reviewer read, test truth or prevent a later edit.
Use `python -I -B -S scripts/test_check_handoff.py` for controls.

## Record what the review covers

Keep the reviewer's original note outside the packet. In PowerShell obtain its digest
with `(Get-FileHash -LiteralPath ./review.md -Algorithm SHA256).Hash`. Record it
beside the independently saved manifest digest. Verify the received files and rehash
the note when reading back the record. Both hashes are necessary. Neither licenses
a broader claim than the reviewer made.

```text
Revision / claim or section / reviewer and session / prior exposure
Manifest path and SHA-256 / handoff mode / received copy checked
Original note path and SHA-256 / reviewed scope / exclusions
Verdict and evidence / pending if either pin is missing or fails
```

Use a separate entry for each reviewer and revision. If the reviewer saw a summary,
freeze that summary. A manifest assembled after review cannot establish what was sent.
Keep an earlier review with its original evidence when a corrected packet is issued.

## What to measure

Separate the organization of the work from the timing of human interventions.
A large shared search with centralized selection can concentrate resources. Individual
teams running separate verifiable projects disperse them. In either arrangement a human
can contribute at a single decision or intervene repeatedly. Record interventions by
stage, the time to a confirmed obstacle and final correctness separately.

For a comparison, freeze a common state before the intervention, including the retrieval
store, its index and retrieval settings. Record the snapshot ID. Give each arm a
read-only copy with private writes and caches. Block live shared updates until scoring.
If isolation fails, log the exposure and exclude the run from the matched comparison.
Compare an unassisted run, a run with a fixed protocol and one with live human input
under matched budgets, tool access and scoring rules. Keep outcomes from the other
arms hidden. Log human time and charge failed attempts. A written next action documents
intent. Only executing the comparison can show how that choice would have fared.

To isolate the strategic check, pick an observable trigger in advance, for example the
first request to double the scout budget on each route. Log every eligible checkpoint.
Randomly assign a review or the usual continuation while keeping the other changes
fixed. Preserve required checks in both arms. Blind-score validated progress per cost,
including unnecessary pivots and missed opportunities. Decide in advance what difference
would justify the effort. A count of redirects alone cannot establish a benefit.
For small paired samples report counts for each outcome, following
[amendment 5](amendments.md) and §2.3.

The review and revisit functions draw on [Supplementary Figure 7j in the Anthropic
conjectures report](https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf#page=49).
The choices of triggers and comparison arms here are proposals for this protocol.
