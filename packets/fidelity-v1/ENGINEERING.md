# Fidelity instrument: engineering log (coordinator only)

24 November 2026. The user's direction: no ceremony yet; find the flaws, fix them, commit to a
plan only when the instrument works; expectations are not evidence. This file is the current
state. `protocol/fidelity-v1-prereg.md`, `NOTES.md` and `DRYRUN.md` are earlier drafts and are
not in force where they disagree with it.

## What was wrong, found by checking instead of assuming

1. **The packets misrepresented the library.** A packet showed one declaration as if it claimed
   its whole tag. The library often spreads a tag over several declarations and files, and
   registers some of them on Mathlib declarations. Whole-library index, at the pinned commit:

   | | |
   | --- | --- |
   | Declarations carrying a tag | 38,332, on 15,522 distinct tags |
   | In `StacksCore` / `StacksFrontier` | 461 / 37,871 |
   | Tags with one carrier and no part comment | 6,749 (43%) |
   | Tags carried in more than one file | 3,661 |
   | Tags also registered on a Mathlib declaration | 1,678 |

2. **Two "findings" were artifacts of that.** F4 (tag 0BIH) and D1 (tag 0EXN) looked like
   human-reviewed code that covered only half a tag. In both, the other half is registered on a
   Mathlib declaration (`trace_eq_finrank_mul_minpoly_nextCoeff`, `IsCyclotomicExtension.isGalois`).
   The library was fine; the packet was wrong. The dry-run verdicts of "weaker" on D1 and D3
   were both reviewers correctly reading a wrong packet.
3. **Definitions were looked up one import away.** Both reviewers declined D2 because
   `Algebra.IsSplit` was missing.
4. **A tag that says "notation as in Lemma X" was shown without Lemma X.**
5. **"Expected acceptable" for human-reviewed code was an assumption.** It still is. Nothing
   here verifies it.

## What was fixed

- `scripts/fidelity_index.py`: indexes every tagged declaration, every `add_to_stacks`
  registration, every definition and the import graph, across all 64,213 files. A check against
  the raw source shows the parser misses 69 tagged items of about 38,000 (49 `alias`, 12
  `attribute [stacks ..]` commands, a few others).
- `scripts/fidelity_build.py`, second version. The unit is the tag. A packet shows every
  carrier of the tag, the statement of each Mathlib declaration the tag is registered on (from
  Mathlib at the commit the library pins), the statements the tag text refers to, and project
  definitions from anywhere in the library, two levels deep, restricted to files the
  referencing file actually imports. The question is about the declarations taken together.
- The answer scale is now acceptable, defective or cannot determine. The dry run showed
  "weaker" and "different statement" used for the same discrepancy.

## Test of the fix

Same three dry-run tags, old packets against new, both reviewers, fresh isolated sessions:

| Packet | Old packets | New packets |
| --- | --- | --- |
| D1 (0EXN) | weaker / different statement | acceptable / acceptable |
| D2 (0753) | cannot determine / cannot determine | acceptable / acceptable |
| D3 (09I8) | weaker / weaker | acceptable / acceptable |

Three packets, case history. It shows the instrument stopped manufacturing defects on these
three. It does not show the three are faithful.

## Test of defect detection

Six planted packets on the same three dry-run tags, two per tag: one plant by Astra (asked
through Codex from the dedicated home, effort high), one by Claude. Astra's plants on two tags
were the ones Claude had been about to write, so Claude chose different ones. Packets, plant
specs, the key and all twelve reviews are in `dryrun/detection/`.

| Packet | Tag | Plant | By | Claude | Astra |
| --- | --- | --- | --- | --- | --- |
| V1 | 0EXN | `[CharZero K]` added to the degree theorem | Astra | defective, named | defective, named |
| V2 | 0EXN | Mathlib declaration for the Galois clause removed | Claude | defective, named | defective, named |
| V3 | 0753 | degree equality weakened to divisibility | Astra | defective, named | defective, named |
| V4 | 0753 | `IsGalois` dropped from clause 5 of the equivalence | Claude | defective, named | defective, named |
| V5 | 09I8 | declaration giving the isomorphism removed | Astra | defective, named | defective, named |
| V6 | 09I8 | field isomorphism weakened to a bijection of sets | Claude | defective, named | defective, named |

Twelve of twelve. With the six "acceptable" verdicts on the unaltered packets: no false alarm
on three tags, no miss on six plants, for either model. No tool events in any run.

What this does and does not show:

- **The instrument can carry a signal.** Unaltered packets read as acceptable and planted ones
  as defective, on these three tags.
- **It is at ceiling, so it cannot separate the two reviewers.** If every plant is caught by
  both, the paired table has no discordant cells. Plants this easy measure nothing about
  cross-model review.
- **Declaration names leak.** Claude's V3 answer says the conclusion "is changed from an
  equality"; the name is `matrix_size_eq_degree`. The same holds for G9 in the set, still named
  `iff_scalarTower`. A plant that contradicts its own name is found by reading the name.
- **The three tags are elementary** (field theory, central simple algebras). Most of the
  library is algebraic geometry with long chains of project definitions. Nothing here says how
  detection holds up there.
- **Plant authors converge.** Two of three times, the two models picked the same alteration
  independently. Plants may cluster on the obvious defects, which are also the easy ones to
  catch.

## Effort ladder, first rung

The user asked what happens to an item once it is solved, and how effort gets spread. The
working answer: an item climbs an effort ladder only as far as it needs to, a solved item is
retired to a regression set, and anything used for measurement is drawn separately from
anything chosen because of its outcome.

First rung: the same nine packets (three unaltered, six planted), both models, effort "low"
instead of "high". Records in `dryrun/ladder-low/`; batch runner in `scripts/fidelity_batch.py`.

| | High effort | Low effort |
| --- | --- | --- |
| Unaltered packets called acceptable | 6 of 6 | 6 of 6 |
| Planted packets called defective, plant named | 12 of 12 | 12 of 12 |
| Astra reasoning tokens per review | 0 to 350 | 0 to 29 |
| Claude thinking tokens per review | 867 to 5,661 | 480 to 1,633 |
| Claude cost per review, list price | 0.09 to 0.31 USD | 0.05 to 0.11 USD |
| Seconds per review, Astra / Claude | 6 to 21 / 17 to 68 | 6 to 11 / 12 to 27 |

- **Effort separates nothing on this material.** At low effort Astra caught five of the six
  plants with zero reasoning tokens, and even at high effort it used none on two of them.
  These items are solved at the bottom of the ladder.
- **"High" did not mean much thought here either.** The models spent little even when allowed
  more, which is itself a sign the items are easy.
- **These nine packets are now the regression set.** Rerun them at low effort when the builder
  or the runner changes. If a verdict flips, the instrument broke. They are not results.
- **The rungs below "low" are untested:** a small model as a floor reviewer has not been run.
- **The rungs that might separate reviewers are above this material, not above this effort.**
  Harder items, not more effort on easy ones.

## Change of aim: find defects, not measure reviewers

The user's direction: the job is to solve research problems, not to study behaviour on easy
items. The effort ladder and the low-effort work stop here; the nine easy packets stay only as a
smoke test. What followed, and what it found, is in `FINDINGS.md`: three confirmed cases of a
conditional theorem that still claims a whole tag, found by mechanical screens over the whole
library (`scripts/fidelity_screen.py`, `fidelity_superseded.py`, `fidelity_twins.py`), and no
defect in twelve randomly drawn Frontier tags reviewed blind at top effort.

## Still wrong or unknown

- **No ground truth for "faithful".** Two models agreeing is agreement. A plant has a known
  defect by construction; an unaltered declaration has no known answer.
- **Plants are not type-checked.** No Lean build exists here. B7's truth rests on an argument
  (locally closed sets are constructible in a Noetherian space), not on being a special case of
  the original, whose hypothesis is constructibility in a space that need not be Noetherian.
- **Mathlib definitions are not expanded.** Reviewers read `IsCyclotomicExtension` and the like
  from memory.
- **Ambiguous short names.** A name reached through an `open` may be the project's or
  Mathlib's (`norm` in F4). The packet marks these "possible match"; it cannot resolve them
  without Lean.
- **Section-level standing assumptions** in the Stacks text are not captured; only `\\ref`
  targets are.
- **The 24 drawn tags were chosen by the old rule** (one file, one theorem, no part comment).
  With the tag as the unit and a full index, the natural frame is the list of tags. Not redrawn.
- **Astra's model identity** in the record is what was requested, not what the server
  confirmed, and an `exec` host is still offered to it.
- **The old expected adjudications** for the six unaltered controls say "expected acceptable".
  Read them as "no known answer".
