# Cross-model research protocol (v2.3)

**Version 2.3, 28 December 2026.** Adds cross-vocabulary `zbMATH` priority translation in Section 0.1,
separates tool-equipped live math discovery/falsification from tool-off blind evaluation packets in
Section 2, and preserves the three-part campaign record (rigorous proof, prospective discovery
history, retrospective motivated explanation) in Section 3 (`amendments.md` #23).

**21 December 2026.** Scope-nomination and intermediate-milestone scoring in Section 0.3
(`amendments.md` #22, [PR #14](https://github.com/Aargau/crossmodel-research/pull/14)).

**Version 2.2, 19 December 2026.** Adds the crossover-scale check in Section 1.1
(`amendments.md` #21, [PR #13](https://github.com/Aargau/crossmodel-research/pull/13)). See the
[short field guide](strategy.md) for worked examples and an optional handoff check.

**Version 2.1, 18 December 2026.** Adds Sections 0.3, 1.3 and 2.4 (`amendments.md` #18–20,
[PR #12](https://github.com/Aargau/crossmodel-research/pull/12)).

**Version 2, 6 December 2026.** Consolidates Version 1 (20 November 2026, accepted and cut down
25 November 2026), Section 1.1 (25 November 2026), the accepted items of `protocol/amendments.md`,
and operational lessons from the November–December 2026 sprints (`L-gct-234`, `four-ap`, Petersen
`CAT(0)`, $r_5(\mathbb{F}_5^3) \le 72$, Katz–Tao $C_{3c}$). The full earlier text remains in git
history. Working provenance and claim-shape rules remain in `packets/fidelity-v1/CONVENTIONS.md`.

Use two experiments to answer two questions. Independent proposals test whether a second model
finds another mathematical approach. Review of the same frozen argument tests whether it catches
an error the first model would carry forward. A single research run can supply material for both.

---

## 0. Dual-gate literature check and adaptive escalation

### 0.1 Dual-gate prior-art sweep (pre-start and pre-publish)

Claimed new approaches and bounds frequently turn out to be known once primary literature is
checked—and fast-moving areas shift week-to-week during a sprint. Run a structured prior-art
check at two mandatory gates:

- **Gate A (Pre-start):** Before committing substantial search compute or formalization effort,
  translate the target problem into its equivalent dual, graph-spectral, and geometric vocabularies
  (never inherit a preprint's "open" claim unchecked) and query `zbMATH Open`
  (`python -I -B scripts/priority_sweep.py "<primal>" "<dual>" "<spectral/graph>"`), PhD theses,
  arXiv including recent months, ProofXiv `/precheck`, Tao's optimization-problems constants table,
  `formal-papers` / `formal-conjectures`, Erdős problems, MathOverflow, and GitHub. Record exact
  URLs, versions/dates, and the confirmed gap. Per `CONVENTIONS.md` §2, a negative search is
  recorded as *"searched, not found"* (with what was searched), never *"there is none"*.
- **Gate B (Pre-publish):** Re-run the sweep immediately before arXiv, ProofXiv, or public repo
  release, checking any preprints posted during the sprint.

At both gates the sweep owner checks new results against each parked route's
**reopen if** condition (§1.3). Log the sweep date and any matches by route ID.
Put matches in the coordinator's revisit queue with the source and the premise it
might change. The coordinator assigns a reader and a bounded test or records why
the evidence leaves the route parked.

### 0.2 Two-tier failover (do not predetermine difficulty)

Do not guess upfront whether a problem needs heavy multi-vendor fan-out:

- **Tier 1 (Default fast loop):** Run a single-family orchestrator with parallel subagents for
  discovery, exact certificate extraction, and formalization. Freeze one blind cross-model review
  packet at the theorem/PR boundary before shipping.
- **Tier 2 (Multi-model fan-out failover):** Escalate automatically to §1 (independent
  multi-vendor proposals) and §1.1 (paired prover/counterexample seeker) whenever Tier 1 hits a
  structural barrier, an exact no-go witness, or repeated stalls.

### 0.3 Review progress before increasing commitment

A route can pass every local check and still move the original objective the wrong way.
At an existing checkpoint, write down the next action **before** discussing alternatives.
Keep the original question, constraints and human observation in view. Use two triggers.

- **Reactive unsticking.** Progress has stalled. Name the first obstruction, the missing fact
  and a cheap test that separates a repair from another pass over the same cases.
- **Strategic unsticking.** Work is succeeding. Before both sides inherit one reduction,
  a material increase in cost, or promotion of a surprising result, state what improves,
  why it advances the target, and how that implication could fail. Compare with one
  alternative under the same domain, evidence and budget. A change of metric needs a reason.

For a consequential choice, collect short independent readings before sharing the favored
explanation. Ask each reader for a plan, its strongest objection and one distinguishing test.
Record missing perspectives and known exposure. Keep blind reviewers out of the discussion.
One family can explore several routes. Cross-family agreement requires distinct families.

After the cheapest test, record **continue**, **redirect** or **park**, the owner, remaining
budget, dissent and what would reverse the decision. Record what actually changed later.
A strategic review can keep a successful route. Use the existing scout checkpoint where
possible. The [decision template and optional checker](strategy.md) also work offline.

The human lead decides priorities, changes in scope, and releases. Routine work within the existing
scope continues while a decision is pending. A vote changes priorities, never proof status.

When nominating targets or reviewing campaign scope (`amendments.md` #22), separate problem-selection
ambition from single-run completion: elicit which parent or long-horizon conjecture each model would
nominate once conservative feasibility priors are discounted, and evaluate verified structural
reductions, quantitative equivalences, exact barrier witnesses (§1.2), and crossover-scale
refutations (§1.1) as first-class milestones rather than binary failures to close the full conjecture
in one run.

---

## 1. Collect independent proposals (Tier 2 fan-out)

Freeze a problem brief with the precise target, allowed facts, any known `BARRIERS.md` (§1.2), and
a budget for time, model usage, and tools. Give each proposer the identical brief in a fresh
session. Withhold the route history, earlier verdicts, and competing proposals until submissions
are locked. Record any prior exposure you know about. A bare prompt on a familiar public problem
cannot guarantee the model has never seen the problem.

Give each proposer this instruction:

> Give your most promising construction, its first indispensable lemma, and the cheapest
> calculation or counterexample that could make you abandon it. State what would still be missing
> if the lemma held.

Assign a route label before revealing authorship. Use the indispensable lemma to identify
duplicates. Keep a proposal that uses familiar mathematics if its first decisive test differs.
Execute the cheapest falsifying calculations first before investing in full proof or formalization.

### 1.1 Pair a proof attempt with a counterexample search

Give two different models the same frozen claim, with its exact quantifiers, hypotheses, and
definitions. Assign one role to each in separate sessions.

- **Prover.** Try to prove the claim. If the proof is incomplete, identify the first step you
  cannot justify and what would close the gap.
- **Counterexample seeker.** Write out the logical negation and try to establish it. Supply the
  witnesses or general argument its quantifiers require. For example, to refute "every admissible
  input has a solution," give one input, verify every hypothesis, and show why no allowed solution
  works for it. If the search is inconclusive, report the strongest candidate or obstruction you
  found and what you checked.

Whenever finite searches yield a suspiciously robust positive constant $c_{\mathrm{loc}} > 0$
(for example, for a ratio $G/Q$ or normalized slack), independently investigate constructions
with bounded overhead and extensive asymptotic gain, and explicitly estimate the crossover scale
before interpreting negative search results (`amendments.md` #21). A family with bounded cost
$G(n) \le G_0$ and extensive gain $Q(n) = \alpha n - C_0$ past startup overhead $C_0 > 0$ stays
non-positive below $n \le C_0/\alpha$ and undercuts $c_{\mathrm{loc}}$ only past
$n_\times \approx (C_0 + G_0/c_{\mathrm{loc}})/\alpha$ (size $\sim B^{n_\times}$). Report the
maximum searched size beside any estimated $(n_\times, B^{n_\times})$ so zero finite violations
below crossover are never read as asymptotic evidence.

Freeze both attempts and their supporting files as separate packets, even if incomplete. Record
both packet revisions or content hashes before either model sees the other's work. Then exchange
those exact packets between the same two models.

Ask the prover to test the proposed counterexample and point to the proof step that excludes it or
fails on it. If the search produced no candidate, check which cases it actually ruled out. Ask the
counterexample seeker to identify the first unsupported inference in the proof or explain why the
decisive step holds.

Collect both reviews before sharing either verdict. Adjudicate each attempt on its evidence. If
neither attempt settles the claim, record it as open. Freeze any repair as a new revision linked to
the original attempt.

### 1.2 Reusable barriers registry (`BARRIERS.md`)

Maintain a compact `BARRIERS.md` per problem recording every proved obstruction, exact no-go
witness, or refuted ansatz with its **exact hypotheses**, **reproducible witness**, and **scope
limit** (for example, an exact zero-Ingleton witness ruling out single-page cuts, or exact PSD
witnesses showing local five-cycle inequalities cannot reach a global bound). Attach `BARRIERS.md`
to Round $k+1$ proposer briefs so fresh forks do not waste compute re-discovering proved walls.

### 1.3 Revisit discarded leads

Use a directions ledger with stable route IDs and dated priority changes. Keep it separate
from proven barriers. A red team challenges a live claim. A **grave digger** checks whether
rejection of one argument also buried a viable question. A strategic reviewer can challenge
the goal of a line that is still productive. These are functions that can rotate.

On a changed premise, new lemma or stronger test, retrieve the precise rejected statement
and its evidence. State which assumption changed, what survives the objection and what
one bounded test could distinguish. Append the outcome even when the route stays parked.
Keep the old verdict and its scope. A different agent or fresh enthusiasm alone adds no
mathematical evidence.

For independent ranking, give each reader one flat list sorted by stable ID. Use the
same fields for each item. Strip grouping, headings, priority order, author names,
earlier verdicts and links or filenames that reveal them. If IDs encode rank, assign
neutral IDs before sorting and keep the mapping with the coordinator.
Preserve all mathematical constraints and objections needed to judge feasibility.
A strategic participant can do a disclosed follow-up. Use a fresh reviewer for a later
independent assessment.

---

## 2. Blind cross-model review and verification

**Live mathematical discovery vs. controlled blind trials (`amendments.md` #23).** Do not Goodhart
on control-plane ceremony during active mathematics:
- For **live math discovery, priority destruction, and falsification**, keep peer models
  tool-equipped (Python + search enabled) on concise (`< 2 KB`) mathematical claims or bottleneck
  lemmas; execute a direct `python -c` check on every finite claim, witness, or algebraic encoding
  before stating it in prose or steering subagents; and formalize the actual mathematical theorem
  rather than `by decide` arithmetic shadows.
- Reserve **tool-off frozen packets and manifest digests (§§2.1, 2.4)** for controlled blind
  referee or model-behavior evaluation runs where tool/network reach or repository history would
  contaminate the experimental comparison.

### 2.1 Packet preparation and runner isolation

- Give every reviewer the same frozen packet in a fresh, isolated session with memory and chat
  search disabled where the tool has a switch (`amendments.md` #1).
- Record exact runner configuration, flags, empty working directory, effort level, and both
  requested and reported model identity per verdict (`amendments.md` #6, #9).
- When blinding against commit history or authorship attribution matters, export a clean folder
  via `git archive` at a pinned commit rather than handing reviewers a live `.git` clone.
- For blind folder handoffs use [exact mode](strategy.md#check-the-packet-at-both-ends)
  on the outgoing and received copies. Keep manifests, pins, notes and runner metadata
  outside the folder. Inspect the text for structural clues before freezing it.
- Scope each frozen packet to a single theorem or module seam where practical; if a packet hits
  context or timeout limits (which is often discovered only empirically), split it along module
  boundaries and re-issue cleanly.

### 2.2 Split static spec audits from sandboxed execution replays

Separate two complementary review modes rather than collapsing them:

- **Static specification, scope, and reading audit:** Fast read-only review checking statement
  faithfulness, unfolded type/hypothesis pinning (remembering that `#print axioms` does not detect
  hypothesis binders), unconditional vs. conditional scope boundaries, and citation/attribution
  accuracy.
- **Sandboxed execution replay:** Read-only execution against the frozen commit/export—re-elaborating
  Lean files from source, checking preserved definitions by `rfl` against the base commit,
  instantiating headline theorems on concrete witnesses, running `leanchecker`, and executing
  zero-float Python/C++ verifiers with assertions enabled (never `-O` or `-DNDEBUG`).

Encapsulate recurring verification, build, and audit checks as **reusable skills** so neither the
coordinator nor reviewers reconstruct boilerplate procedures from scratch on every run.

### 2.3 Record and reporting

- Keep the runner metadata beside each answer in the coordinator's record. Bind each
  review status to the evidence in §2.4.
- Record **tool-access failures** (a reviewer could not open a file or run a build tool) in their
  own category, separate from timeouts and mathematical verdicts (`amendments.md` #4).
- Report small paired reviewer outcomes as **counts**, not rates (`amendments.md` #5).
- A packet selected because models visibly disagreed belongs in the qualitative case history.

### 2.4 Check the handoff and the verification boundary

- Bind the **delivered** text, inputs and verifier to the frozen revision. Compare bytes
  before review. A changed sign, retyped table or stale file is a transport discrepancy.
  Preserve both reports, reissue the intended version and mark prior exposure. Charge a
  defect to the argument only after finding it in that version.
- Each review status cites the SHA-256 digest of the reviewed packet manifest and
  the SHA-256 digest of the reviewer's original note. Without both, mark it **pending**.
  Record the reviewer session, scope, exclusions and verdict. Verify both pins against the
  files. A mismatched pin, missing artifact or changed packet leaves that scope pending.
  A summary review covers only that summary. A later revision needs its own record.
  Preserve earlier verdicts with the exact material they covered.
- Separate statement review, replay, independent recomputation and attempts to falsify.
  Name what each check can detect. Pair a passing executable check with a nearby bad
  input or implementation that must fail for the expected reason. A missing dependency,
  parse failure or timeout cannot serve as a successful negative control.
- For a proof-carrying program, record the source revision, compiler stage, build flags,
  checked contract, assumptions, proof result and observed output separately. For example,
  an AnTT check of a reference definition, a Rattle build proving a function contract,
  and a match against independently computed values answer different questions.
  A compiler smoke test carries no claim about the final bootstrap or an unbounded theorem.
- A retrieved note may describe a check. Consult the cited revision and record the
  actual outcome before promoting the claim. Recheck after edits affecting the claim.

---

## 3. Publication and release hygiene

Keep coordinator and multi-model workshop repositories private while research and audits are active.
When a result graduates to public release (arXiv, ProofXiv, GitHub, Zenodo):

1. **Clean standalone release repo:** Extract a dedicated public repository containing only the
   finished paper, standalone Lean/mathlib configuration (no local `packagesDir` shortcuts),
   pure-stdlib zero-float verifiers, license, and green clean-room GitHub Actions CI.
2. **Compiler-in-the-loop manuscript check:** Compile every `.tex` / Markdown manuscript to PDF
   (e.g., `pdflatex` or `pandoc`) before release and verify zero errors, undefined references, or
   overfull layout defects; static text linting alone is insufficient.
3. **Explicit epistemic boundaries & AI disclosure:** Clearly separate machine-checked,
   exact-certificate, conditional, and open claims, and include a dedicated **AI Contributions and
   Workflow** section near the end naming exact models, roles, methodology, and pending human peer
   review.
4. **Re-run Gate B prior-art check (§0.1)** right before submission.
5. **Preserve three complementary campaign outputs:** For substantive mathematical results, preserve
   (a) the rigorous proof and exact verifiers, (b) the prospective discovery history (actual forks,
   failed hypotheses, and barriers recorded as they happened), and (c) a concise retrospective
   motivated explanation (why the final representation/definition is natural in hindsight, and
   where it diverges from the actual search path).

---

## Sources, pinned (Stacks fidelity baseline)

- Lean library: `AxiomMath/Stacks` at commit `f56a316ddf7a930906d88b78d6f9a2668cffd0cf`
  (Apache 2.0). 445 Lean files in `StacksCore` (human-reviewed), 63,768 in `StacksFrontier`
  (written by AxiomProver, not human-reviewed).
- Source text: `stacks/stacks-project` at commit `a5811b23a9bfc23256ca49035d7e121533dd6f29`
  (GNU FDL), the commit the library's `formalization.yaml` names.

## Known limits

From the retired pre-registration (three limits concerning only its abandoned draw remain there):

- The author of Frontier is AxiomProver, so there is no "reviewer from the proposing model".
- Naming style may reveal machine authorship to a reviewer who is looking for it.
- Meanings of Mathlib identifiers are left to the reviewer. Project definitions more than one
  import away are not supplied.
- The session that builds a packet has seen its role and cannot serve as a reviewer of it. Blind
  runs need fresh sessions with chat search and memory off, and without network access where paths
  or public history would leak the answer.

## Adjudication

Decided by Justin on 25 November 2026. Justin cannot read all of the mathematics and does not try
to. He reads a sample: so far, pages on the Stacks site and results in this repository.
Adjudication of mathematical claims is delegated to the supervisor model or to another top-level
model. Each adjudication is recorded as the adjudicator's own, with a status from
`packets/fidelity-v1/CONVENTIONS.md`. A machine check, where one exists, outranks any adjudicator
(`amendments.md` #2). Justin decides anything that leaves the repository (PR merges, public
releases, arXiv/ProofXiv submissions), and any item the adjudicator could not settle is brought to
him as a framed question.
