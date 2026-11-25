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
- Two readers of the same packet can agree and share the packet's mistake. They count as one
  source for what the packet says. Say when the parties worked from the same pasted material.
- Say the model family of each party. Agreement between two sessions of the same family is
  robustness, not independence.
- Name a party as the run record names it (the runner's meta file), not as the model
  describes itself. Where the record holds only the model that was requested, say "as
  requested".
- Quotes and identifiers (tag numbers, labels, file paths, declaration names) are never
  `from memory`. They are `read`, with the level actually read: statement only, statement and
  proof, an excerpt of a docstring.
- Copying, summarizing or relaying a claim does not raise its status. A model's answer quoted
  in another file keeps the status it had.
- `compiled` would cover proof checking only. Whether the Lean statement says what the
  printed one says, and whether the Lean proof follows the printed argument, are separate
  obligations.
- A status is the writer's own report. It is testimony. It says how a claim was reached and
  checked, not that the claim is true. Nothing in this file makes a claim "verified"; that
  word is kept for a check made by something outside the writer (section 6).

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
- **A known non-claim**, established by reading the library's text and not by earlier model
  agreement, if sorting claims from non-claims is part of the pass. Otherwise a second false
  erratum.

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

## 6. Fit with the cognitive-workspace protocol

Justin already has provenance rules for his cognitive workspace. This file is meant to be a
light working subset for this repository, not a second system. What follows is from a
helper's read-only pass over the workspace on 25 November 2026 (read: workspace entries and
two task files, by the helper; the supervisor has not read them).

`PRINCIPLES.md` the helper could not find on disk. The supervisor then read it whole from
`Aargau/formation` on GitHub the same day (blob `92cb6d67`). Nothing in sections 1 to 4
contradicts it (on paper: supervisor). Three of its lines are taken into section 1: relay
must not upgrade a claim's status; same-family agreement is robustness; observed, inferred
and speculative are kept apart. Its rule that research apparatus stays at the research tier
is why this file lives in this repository and not in any global instruction file.

Review status of this file: Astra reviewed the first draft. The changes made after that
review, and this section, have not been read by an outside model.

How the terms line up. None is an exact synonym.

| Here | Workspace | Fit |
| --- | --- | --- |
| two-part status | `basis_selfreport` with `support_status` | close: the basis there is a tier (OBSERVED, INFERRED, HEURISTIC, SPECULATIVE), not a method; support is `unchecked` or `verified` and is set only from outside |
| `read`, `computed` | OBSERVED | close: OBSERVED does not split the two |
| `on paper` | INFERRED | close: do not treat them as the same word |
| `from memory` | SPECULATIVE, or no custody | close |
| `unrecorded` | empty self-report, never imputed | same |
| `agreed` | blind-first exchange | close: the workspace adds a committed answer before exposure and a different model family |
| `refereed` | cross-model review | close |
| `compiled` | `proof_checking` | close: one of three obligations, with `statement_correspondence` and `argument_correspondence` |
| a miss decides nothing | scope-qualified absence | same |
| controls | planted positive control | close: the hidden placement and the false-claim control are new here |
| `rerun`, two verdicts | none | no counterpart |

Taken from the workspace into section 1: self-report is testimony; "verified" is reserved;
identifiers and quotes need a source; a model's name comes from the run record; same-family
agreement is robustness; compiling does not settle correspondence.

Already done here by other means: the Lean library and the Stacks text are pinned by commit;
each runner records the model requested and, where the tool gives it, the model reported;
first-round answers are saved to files before any resolution round sees them.

Left out as too heavy for this work: statistical freezes, sealed confirmation sets, custody
maps, instrument-identity manifests, per-citation verification records.

Not done: nothing from this repository has been written into the workspace. The smallest
link would be one keyed entry per finding, holding the repository commit and the status
string as written, marked as self-report. That is Justin's to decide.

## 7. Mathematical claims

Agreed with Justin on 25 November 2026. Sections 1 to 6 say where a sentence came from. A
mathematical claim also has a shape, and the shape decides what can settle it. The two are
kept apart: provenance words are not used as mathematical verdicts, and mathematical words
are not used for provenance.

For each claim record three more things.

**Its shape.**

| Shape | The claim is that |
| --- | --- |
| `false` | a printed statement is false as it stands |
| `true` | a statement holds, for example a corrected one |
| `step` | a step of a printed proof does not follow; the statement may still be true |
| `reading` | a printed sentence means a particular thing |

**What settles a claim of that shape.**

| Shape | Settled by |
| --- | --- |
| `false` | a counterexample: an object, a check of every printed hypothesis, and a check that the conclusion fails |
| `true` | a proof. It is `on paper` until `refereed`; only `compiled` settles it without a reader |
| `step` | the sentence named, and a case where its justification fails |
| `reading` | the printed text around it: the proof, the neighbouring statements, the section's conventions |

One example refutes a statement about all cases; no number of examples proves one. An
exhaustive search over a finite domain settles either, inside that domain (section 2).

**Whether the settling object exists, piece by piece.** A counterexample is split into its
pieces and each piece gets its own status from section 1. Aim for `computed`, then `rerun`: a
piece a script can check is worth more than another reader agreeing. Agreement does not turn
an argument into a proof.

**Words.** "Proved", "refuted" and "counterexample" are used only with the settling object
named. "Stands" and "fails" stay as the verdict words for the library's claim and mean
nothing more than that verdict.

**Obligations.** For anything formal, the three the workspace already has: proof checking,
statement correspondence, argument correspondence. This project adds two:

- **Reading.** What the printed sentence asserts. (0DMY turned on one adverb; 0DZ2 on the
  word "cartesian".)
- **Convention match.** Signs, sizes and definitions agree between the sources being
  compared. (0G8C is a sign convention; 08K6 a size convention.)

A claim of shape `false` is not complete on our record until its reading and its conventions
each have a status of their own.

**Export.** If a finding goes into the cognitive workspace, the status string travels as
written, the basis is marked as self-report, and nothing is mapped to "verified".
