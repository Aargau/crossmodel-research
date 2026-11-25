# Working conventions

Adopted by Justin on 25 November 2026, after seeing the same habits in another group's working
log. They apply to every record written from now on. Earlier records are not rewritten;
section 5 says how to read them.

This is the second draft. Astra reviewed the first (`frontier/review-astra/conventions.*`) and
its corrections are taken in: the status is two things, not one ladder; an exhaustive search is
not a miss; the controls need a hard false case; the old labels map only conditionally; and
the error and the correction get separate verdicts.

## 1. Every claim carries its status where it is made

A status has two parts, in parentheses after the claim: how the claim was reached, and what
checks it has had. Record every part that applies. They are not one scale.

How it was reached:

| Method | Meaning |
| --- | --- |
| `from memory` | Asserted without looking it up. |
| `read` | What a source on the page says. Name the file, tag or line. Only for what the source says, not for what follows from it. |
| `on paper` | Argued in writing. Name who argued it. |
| `computed` | Output of a script or solver. Name it. |

What checks it has had:

| Check | Meaning |
| --- | --- |
| `rerun` | Someone else reproduced the output with the same script. |
| `agreed` | Another party reached the same proposition separately, with positive reasoning of its own, without seeing the first answer. Name the parties. |
| `refereed` | Another party went through a written argument step by step. Name the referee. |
| `compiled` | Accepted by Lean in a build we ran. Nothing has this yet. |

Examples: "(computed: check_0DZ2_example.py)", "(on paper: supervisor; refereed: Astra,
Carbon)", "(on paper: isolated Claude; agreed: Astra)".

- A claim with no status is `unrecorded`. Do not guess where it came from.
- A referee who was shown earlier answers gives `refereed`, not `agreed`.
- Two readers of the same packet can agree and share the packet's mistake. Say when the
  parties worked from the same pasted material.
- A status says how a claim was reached and checked. It does not say the claim is true.

## 2. A miss decides nothing, unless the search was exhaustive

A search, scan or attempt that finds nothing is recorded as "searched, not found", with what
was searched and how. It is not written as "there is none".

Two exceptions, both of which must be argued in the record:

- An exhaustive search settles absence inside its stated domain. Say why the cases are
  complete and why the test would have caught a witness.
- A sampled search can carry some weight if the chance of catching a witness is justified.

A check that could not have found the thing (a wrong field name, a pattern that cannot match)
is an invalid check, not a miss. Fix it and run it again.

A model that fails to break a claim adds nothing toward `agreed`. Record any positive argument
it gave separately.

Cases in this project:

- "159 tags with a claimed correction" was written as a total. It is a count of tags that
  match word patterns. It is not a count of claims (20 of the first 66 matched tags were not
  claims), and it is not complete (a later scan of the attribute comments found 31 more
  leads, one of them a real claim).
- The supervisor's first check for 053U in the list used a field name the file does not have.
  That was an invalid check, and it was nearly recorded as "not in the list".

## 3. Controls before a run we will act on

Before a pass whose result goes into the findings, the same instrument is run on cases whose
answer is known. Three controls in each batch of fourteen, in the same packet format as the
live items, not marked, in positions that change from batch to batch:

- **A genuine erratum.** It catches a reader that attacks everything. Use one with a full
  review (0DZ2, 0B9A, 0EFI, 0DHL).
- **A plausible false erratum.** A true statement with a made-up claim against it, where
  rejecting the claim needs a specific mathematical error to be found. The reader must name
  the error.
- **A verified non-claim**, if sorting claims from non-claims is part of the pass. Otherwise a
  second false erratum.

Rules:

- A control's answer must be established by more than earlier model agreement. 0DMY and 08K6
  were found by the same two models this would test, so on their own they are weak controls.
- Score each reader on the controls before combining verdicts.
- A control fails if the verdict is wrong, if the reader cannot decide a decidable case, or if
  the verdict is right for an invalid reason.
- After a failure, find the cause, fix it, and run again with fresh controls.
- Passing familiar examples does not measure sensitivity to unfamiliar defects. Say so with
  the results.

## 4. Two verdicts, not one

Each claimed erratum gets a verdict on the alleged error and a separate verdict on the
proposed correction. A counterexample can settle the first and leave the second open.

## 5. Reading the earlier records

`frontier/ERRATA-LIST.md` uses letters. They map onto section 1 only under conditions:

| Letter | Reading |
| --- | --- |
| A | `on paper` by the supervisor, `refereed` by an outside model. True of all four: each has a written step-by-step check. |
| B | `on paper` by the supervisor, and an outside model reached the same proposition. `agreed` only where that model argued it separately. |
| C | Two model readings of the same packet. `agreed` only where each gave positive reasoning; both could share an error in the packet. |
| D | One outside model. `on paper` only where it supplied an argument. |

The four review files mark each step `[machine]`, `[here]`, `[Stacks NNNN]` or `[standard]`.
Those are `computed`, `on paper`, `read` (the tag was printed and compared, as each file says)
and `from memory`.

The two-model pass ran with no controls. That applies to all 66 of its verdicts, the "not a
claim" and "fails" ones included. What was missing is a test that the readers can tell known
cases of both kinds apart.
