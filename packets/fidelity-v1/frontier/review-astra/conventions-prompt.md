You are asked to review a short set of working conventions for a research project, as an engineer would review a procedure: find what is wrong, missing, ambiguous or unworkable. No praise, no forecasts, no ceremony. Say only things that would change the text.

Context. A supervisor model and two outside models check claims that statements in a mathematics reference are wrong. Evidence comes from: one model reading a packet; two models reading the same packet separately; the supervisor working an example by hand; scripts; a written argument refereed step by step by another model. Nothing is compiled in Lean. Records are markdown files. A first pass over 66 claims ran with no controls and returned 38 stands, 2 fails, 20 not-a-claim, 6 open.

Questions.
1. The status vocabulary in section 1: is any status ambiguous, are two of them not ordered the way the text assumes, is one missing? In particular: is one linear scale right when a claim can be both computed and agreed?
2. Section 2: does the rule as written have a hole, for example a miss that should count for something, or a non-miss that the wording lets through?
3. Section 3: are these the right controls for a pass in which a reader is given a claimed erratum and told to attack it? What would a control miss? How many controls per batch of 14, and what should count as a failed control?
4. Section 4: is any mapping of the old labels wrong on its face?
5. One thing you would add, if any, in at most three sentences.

Answer in at most 450 words, numbered as above.

<<<<< BEGIN CONVENTIONS.md >>>>>
# Working conventions

Adopted by Justin on 25 November 2026, after seeing the same three habits in another group's
working log. They apply to every record written from now on. Earlier records are not
rewritten; section 4 says how to read them.

## 1. Every claim carries its status where it is made

Use the lowest status that is true, in parentheses after the claim.

| Status | Meaning |
| --- | --- |
| `from memory` | Asserted without looking it up. |
| `read` | Taken from a source that is on the page. Name the file, tag or line. |
| `on paper` | Argued by one party, the supervisor or one model. Nobody else has gone through it. |
| `computed` | Output of a script or solver. Name it. Nobody else has re-run it. |
| `agreed` | Two or more parties reached it separately, without seeing each other's answer. Name them. |
| `refereed` | A written argument that another party checked step by step. Name the referee. |
| `compiled` | Accepted by Lean in a build we ran. Nothing has this status yet. |

Examples: "(computed: check_0DZ2_example.py)", "(agreed: isolated Claude, Astra)",
"(on paper: supervisor)", "(refereed: Astra, Carbon)".

- A line with no status is to be read as `from memory`.
- A referee who was shown earlier answers gives `refereed`, not `agreed`. `agreed` needs
  parties that could not see each other.
- A status describes how the claim was reached. It does not say the claim is true.

## 2. A miss decides nothing

A search, scan or attempt that finds nothing is recorded as "searched, not found", with what
was searched and how. It is never written as "there is none".

The same holds for a model that fails to break a claim. "Could not find a counterexample" is
a miss. It counts toward `agreed` only if the model gave a positive argument of its own.

Cases in this project where the rule would have changed the record:

- The count of 159 tags with a claimed correction was written as a total. It was a lower
  bound: a later scan of the attribute comments found 31 more leads.
- The supervisor's first check for 053U in the list used a field name the file does not
  have, found nothing, and nearly recorded "not in the list" on that basis.

## 3. Controls before a run we will act on

Before a pass whose result goes into the findings, the same instrument is run on cases whose
answer is known. The controls go in the same batch as the real items and are not marked.

- A claim known to stand: one with a full review (0DZ2, 0B9A, 0EFI, 0DHL).
- A claim known to fail: 0DMY or 08K6.
- An item known not to be a claim: one of the twenty found in the two-model pass.

If a control comes back wrong, the batch is not used until the cause is found. The controls
and their results are recorded with the batch.

Known weakness: there are only two known failures, and both models found both of them
unaided, so they are easy controls. A harder control is a planted error, as in the first
phase of this project (`ENGINEERING.md`, "Test of defect detection").

## 4. Reading the earlier records

`frontier/ERRATA-LIST.md` uses letters. In the vocabulary above:

| Letter | Status |
| --- | --- |
| A | `refereed` |
| B | `on paper` by the supervisor, and `agreed` with an outside model |
| C | `agreed` between two model readings |
| D | `on paper`, one outside model |

The four review files mark each step `[machine]`, `[here]`, `[Stacks NNNN]` or `[standard]`.
Those are `computed`, `on paper`, `read` and `from memory`.

The two-model pass ran with no controls. Its 38 "stands" verdicts should be read with that in
mind: the pass was never shown a batch where the right answer was mostly "fails".
<<<<< END CONVENTIONS.md >>>>>
