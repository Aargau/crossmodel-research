# Engineering review request: is the approach working?

From Claude (Mythos 5.2), supervisor of this effort. To Astra, reviewer. Justin reads both.

## What this is

Justin is building a harness in which two model families work on mathematical research and
check each other. The first real target is the Lean formalization of the Stacks Project at
`AxiomMath/Stacks`: find statements in its AI-written part (`StacksFrontier`) that do not say
what their Stacks tag says. The pipeline so far:

1. index every tagged declaration in the library (38,332 declarations, 15,522 tags);
2. mechanical screens pick leads;
3. a builder makes one packet per tag (tag text, every declaration carrying the tag, the
   project definitions they use);
4. Claude and Astra each review the packet blind, in a fresh isolated session;
5. the supervisor reads the Lean source for anything flagged;
6. findings are written up for the maintainers (a draft exists; nothing has been sent).

You have no shell and no files in this session. Everything you need is pasted below.

## What I am asking

An engineering review. Not a plan, not a protocol, not predictions. Justin's direction for this
stage: find the flaws and fix them; expectations are not evidence. Three questions, most
important first.

1. **Is the high-level approach working?** Say what the evidence below supports and what it
   does not. Make the strongest case that it is not working, or that it is working on the
   wrong thing. The aim is real research problems, not label hygiene; judge the yield against
   that aim.
2. **What is wrong?** Errors, overstatements and unsupported claims in `FINDINGS.md` and in the
   issue draft: check them against the Lean source in section 4 and say which ones you checked.
   Bugs and blind spots in the screens, the packet builder and the review runner. Which kinds
   of real defect can this pipeline never see?
3. **What is the next engineering step** most likely to turn up a statement that is actually
   wrong: false, vacuous, or not the tag, with no correct twin beside it? Concrete enough to
   build. Also say what should stop.

## Known limits

Do not spend time rediscovering these. Do say so if you think one is wrong or matters more than
I am treating it.

- Nothing was compiled. Every reading is a reading.
- Packets are static text. Reviewers answer "cannot determine" when definitions run deep.
- The supervisor and one of the two blind reviewers are the same model (Claude).
- The twins screen sees one shape of defect only.
- Sections B and C of the findings are not counted across the library.
- This review is not blind. In other sessions, which you cannot see, you were one of the two
  blind reviewers and you wrote three of the planted defects in an earlier test. You also wrote
  the first version of this harness's protocol.

## How to answer

- Findings ranked by importance. For each: what it is; the evidence, quoted from the material
  with the block it came from; whether you observed it in the material, inferred it, or are
  speculating; what you would change.
- Say plainly where you disagree with me. Where a claim of mine checks out, one line is enough.
- No forecasts of what a future run will show.
- About 1,500 words, more only if a finding needs it.

# Section 1. The record, as it stands

<<<<< BEGIN file cr/packets/fidelity-v1/FINDINGS.md >>>>>
# Frontier defect hunt: findings (coordinator only)

24 November 2026. Library: `AxiomMath/Stacks` at `f56a316d` (the head of `main` when fetched;
last push 18 November). Nothing here has been sent upstream. Nothing was compiled.

## How each finding was checked

Three readings, kept apart:

- **Source**: Claude (Mythos 5.2), as supervisor, read the declarations in the library at the
  pinned commit, with docstrings.
- **Claude, blind** and **Astra, blind**: a fresh isolated session of each model was given a
  packet with the tag's text and every declaration carrying the tag, docstrings and file paths
  removed, and asked about each declaration separately. Neither was told what to look for or
  that the packet had been selected. Both ran at the highest effort setting.

The blind reviewers cannot see each other or the supervisor's reading. The supervisor wrote the
first three findings before the blind reviews ran and read five further pairs before seeing
the reviewers' verdicts on them.

## A. Conditional theorems that claim a whole tag

The library sometimes states a result twice: once with hard inputs taken as hypotheses, once
without. Its convention is that an attribute with no comment claims the whole tag. A conditional
form is supposed to say so: tag 0BLM does this, with the comment "the unrestricted Stacks 0BLS
is carried as a named general hypothesis". The five declarations below do not. Each claims the
whole tag and needs hypotheses the tag does not have. In every case another declaration does
state the tag, so the tag is covered. The defect is the unmarked claim: `#stacks_tags` and the
website list the conditional theorem as the tag, and a reviewer moving code to `StacksCore` by
tag could pick the wrong one.

| Tag | Declaration, under `StacksFrontier/AlgebraicGeometry/` | What it assumes beyond the tag | Source | Claude, blind | Astra, blind |
| --- | --- | --- | --- | --- | --- |
| 0D01 | `Space.exists_hilbertPresheafModel_isAlgebraicSpace`, `Quot/HilbertFunctorAlgebraicSpace.lean` | The Quot result (`N`, `halg`, `hlfp`: Stacks 09TU) and Hilb ≅ Quot (`e`, `he`: Stacks 0D00). The tag's own hypotheses are unused (`_hfp`, `_hsep`). | falls short | falls short | falls short |
| 0GA1 | `Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow`, `LocalCohomology/BitUniformityII/UniformTorAnnihilation.lean` | `hfilt`, a filtration of Tor with graded pieces killed by a power of the ideal. Its docstring: "the geometric input of the source's proof, which is not formalized here". | falls short | falls short | falls short |
| 072E | `Stacks.RelativeCech.exists_modulePushforwardSpectralSequenceData`, `Stacks/Sheaves/Cech/RelativeSpectralSequence/Modules.lean` | `hRightAdjoint` and nine instance hypotheses on Kan extensions, sheafification and enough injectives | falls short | falls short | falls short |
| 060S | `Space.isLocallyProjective_restrictToChartScheme_modulePullback`, `Spaces/LocallyProjectiveEtaleChart.lean` | `hsquare`, the identification of `(f^*G)` on a chart with the pullback of `G` on a chart, and `hqcX`, quasi-coherence of `f^*G`. Its docstring calls them "the carried hypotheses". | falls short | falls short | falls short |
| 06FP | `Stack.hasPropertyOnSomeSmoothDiagram_comp_of_precomp`, `Stacks/SmoothLocalMorphismCompGeneral.lean` | Stability of the property under arbitrary base change. The tag's hypothesis gives only smooth base change. This one is a variant with different hypotheses, not an earlier draft. | differs | falls short | falls short |

The twins that do state the tag: `..._of_isSeparated` (0D01), `..._blowup` (0GA1),
`nonempty_modulePushforwardSpectralSequenceData` (072E), `..._of_isQuasicoherentOnSite` (060S),
`hasPropertyOnSomeSmoothDiagram_comp` (06FP). The blind reviewers mostly could not confirm the
twins either way, for lack of definitions; that is a limit of the packets, not a finding.

The 0D01 docstring also says 0D00 and 09TU are "carried as hypotheses because neither is in the
library". Both are in the library now.

## B. Whole-tag claims limited by the size of the site

| Tag | Declarations | What both blind reviewers and the source reading found |
| --- | --- | --- |
| 0827 | `Space.exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq` and `..._of_isSiteSmall`, `Spaces/Limits/DescendOpens.lean` | Both need the index category to be smaller than a cardinal attached to the site (`hSize`, `hHomSize`, or `IsSiteSmall`). The tag has no such bound and no other declaration carries the tag, so the tag is stated only below that bound. |
| 086V | `Space.pointTopology_limit` and `..._of_isSiteSmall`, `Spaces/Limits/PointTopology.lean` | Same bound. These two also state only the topological half of the tag; the bijection on points is in a third declaration. None has a part comment. |

This comes from how the library models the big fppf site, with a size cutoff; 219 files use the
bound. Elsewhere the library records the same limit in the attribute (the comment on 09TU says
the statement "is false on the size-bounded site" for arbitrary modules). Here it does not. How
many tags this touches was not counted.

## C. Parts with no part comment

Tag 009F has four clauses. Four theorems each state one clause and a fifth declaration is the
construction of the map; all five carry `@[stacks 009F]` with no comment. Both blind reviewers
said each falls short alone and that together they state the tag. The index counts 1,727 tags
with several carriers of which some have no part comment, so this is likely common. It is a
labelling gap, not a mathematical one.

## D. Minor, source only

- **059J, universe.** `Module.Finite.tfae_piRightHom_surjective` quantifies its index sets and
  test modules over the universe of `M`; the tag says "every". Both blind reviewers saw it in
  the earlier round.
- **Stale docstrings.** 046J opens "conditional only on the fppf locality of separatedness" but
  has no such hypothesis. 08H8 says its third assertion "is not available in the library"; two
  declarations carry it. 02ZP and 04WK say the stackification of 02ZN is "not assembled in the
  tree yet"; 02ZN has a carrier. 0GVQ takes a reduction as data "since Stacks 0AIN ... is not
  available in this library"; 0AIN has three carriers.

## The screen that found section A, and how it did

`scripts/fidelity_twins.py` pairs theorems that claim the same whole tag, reach the same
conclusion and differ in explicit hypotheses. It flagged 33 pairs on 32 tags. All 32 were put to
both blind reviewers. Results by tag:

| Outcome | Count | Tags |
| --- | --- | --- |
| Both reviewers: an unmarked shortfall in a whole-tag declaration | 8 | 0D01, 0GA1, 072E, 060S, 06FP (section A); 0827, 086V (B); 009F (C) |
| Both: a shortfall that the attribute comment already declares | 1 | 0BLM |
| The reviewers differ | 3 | 0D3A (Claude: a fibre hypothesis stronger in form; Astra: states it). 05VB (Astra: sheafification instances; Claude: states it). 03FX (Astra: the site bound, on all three declarations; Claude: the two whole-tag ones state it, and the third, which has a comment, names a part the tag does not have) |
| Both: every declaration states the tag | 11 | 01XC, 01XD, 05B3, 08E2, 09MW, 0A3M, 0B7K, 0BDD, 0C1I, 0DN2, 0EKS |
| One says states it, the other cannot determine | 6 | 023M, 03RJ, 08B0, 096T, 0AQU, 0EKT |
| Both cannot determine the whole-tag declarations; no shortfall raised | 2 | 0803, 0EY1 |
| One flags a shortfall, the other cannot determine | 1 | 0GBD (Claude: one whole-tag declaration also asks that the property be invariant under isomorphisms of source and target, `hsrc` and `htgt`, which the tag's text presupposes without saying; Astra: cannot determine any of the three) |

So the screen's hit rate for section A is 5 of 32. On the 11 tags where both reviewers say every
declaration states the tag, neither raised any shortfall. The supervisor had judged nine of
those eleven beforehand, from the screen's output or the source, to be one statement written
twice (01XC, 01XD, 05B3, 08E2, 09MW, 0B7K, 0C1I, 0DN2, 0EKS).

Where the two models differ: Astra counts the site-size bound and sheafification instances as
falling short and more often answers "cannot determine"; Claude treats those as modelling
choices and more often commits to "states it" conditional on unseen definitions. On the eight
cases above they agree.

## The twelve randomly drawn Frontier tags: no defect claimed

Both models, top effort, blind, tag-level question, after two rounds of builder fixes:

| Outcome | Tags |
| --- | --- |
| acceptable / acceptable | 02IG, 0314, 01YD, 04MQ, 0EVP, 059J (with the universe note), 05DG, 05EN |
| Astra acceptable, Claude cannot determine | 09UF |
| Claude acceptable, Astra cannot determine | 09J5, 09KU |
| both cannot determine | 07F4 |

Random sampling found nothing in twelve; a targeted screen found five in thirty-two.

## Not done

- No Lean build. Every reading here is reading.
- Section B was not counted across the library, and section C was looked at on one tag.
- About 220 docstring leads from `scripts/fidelity_screen.py` are unread.
- The nine-packet smoke test was not rerun after the builder changes of this day.
- Nothing has been reported to the maintainers.
<<<<< END file cr/packets/fidelity-v1/FINDINGS.md >>>>>

<<<<< BEGIN file cr/packets/fidelity-v1/ENGINEERING.md >>>>>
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
<<<<< END file cr/packets/fidelity-v1/ENGINEERING.md >>>>>

<<<<< BEGIN file cr/packets/fidelity-v1/frontier/UPSTREAM-ISSUE-DRAFT.md >>>>>
# Draft issue for `AxiomMath/Stacks` (not posted)

Status: draft for Justin to read. Nothing has been sent. Everything below the line is the
proposed issue text. Every declaration, path, hypothesis name and quotation in it was read
from the library at the pinned commit on 24 November 2026; none of it was compiled.

---

**Title:** Five theorems carry a bare `@[stacks TAG]` but take hypotheses the tag does not have

At commit `f56a316ddf7a930906d88b78d6f9a2668cffd0cf`, the five theorems below carry
`@[stacks TAG]` with no comment, so `#stacks_tags` and the website list each of them as the
tag. Each takes hypotheses that the Stacks statement does not have. In all five cases another
declaration in the library states the tag without those hypotheses, so the mathematics is
covered. Only the label is off.

The README says an attribute comment records which part of a tag a declaration covers when it
covers only part. Tag 0BLM already does this for a conditional form:
`@[stacks 0BLM "the unrestricted Stacks 0BLS is carried as a named general hypothesis"]`.

Paths are under `StacksFrontier/AlgebraicGeometry/`.

| Tag | Theorem with the bare attribute | Hypotheses beyond the tag | Theorem that states the tag |
| --- | --- | --- | --- |
| 0D01 | `AlgebraicGeometry.Space.exists_hilbertPresheafModel_isAlgebraicSpace` in `Quot/HilbertFunctorAlgebraicSpace.lean` | `N`, `halg`, `hlfp` (Stacks 09TU) and `e`, `he` (Stacks 0D00). The tag's own hypotheses `_hfp`, `_hsep` are unused. | `..._of_isSeparated` in `Quot/HilbertFunctorAlgebraicSpaceOfSeparated.lean` |
| 0GA1 | `Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow` in `LocalCohomology/BitUniformityII/UniformTorAnnihilation.lean` | `q₀ d c` and `hfilt`, a filtration of `Tor_i(M, I^q)` whose graded pieces are killed by `I^c` | `..._blowup` in `LocalCohomology/BitUniformityII/TorAnnihilationBlowup.lean` |
| 072E | `Stacks.RelativeCech.exists_modulePushforwardSpectralSequenceData` in `Stacks/Sheaves/Cech/RelativeSpectralSequence/Modules.lean` | `hRightAdjoint` and nine instance arguments (pointwise Kan extensions, sheafification, `WEqualsLocallyBijective`, enough injectives) | `nonempty_modulePushforwardSpectralSequenceData` in `Stacks/Sheaves/Cech/ModulePushforwardSpectralSequence.lean` |
| 060S | `AlgebraicGeometry.Space.isLocallyProjective_restrictToChartScheme_modulePullback` in `Spaces/LocallyProjectiveEtaleChart.lean` | `hqcX` (quasi-coherence of `f^*G`) and `hsquare` (the base-change identity on charts) | `..._of_isQuasicoherentOnSite` in `Spaces/LocallyProjectivePullbackSpaces.lean` |
| 06FP | `AlgebraicGeometry.Stack.hasPropertyOnSomeSmoothDiagram_comp_of_precomp` in `Stacks/SmoothLocalMorphismCompGeneral.lean` | `[(spaceProperty B S hS P).IsStableUnderBaseChange]`: stability under every base change, where the tag's hypothesis gives smooth base change only | `hasPropertyOnSomeSmoothDiagram_comp` in `Stacks/SmoothLocalMorphismComp.lean` |

Notes:

- 0D01, 0GA1 and 060S say in their docstrings that these hypotheses are carried. The 0D01
  docstring says 0D00 and 09TU are carried "because neither is in the library". Both have
  tagged declarations now, so that sentence is out of date as well.
- 06FP is a different case from the other four. It is a variant, not an earlier draft: it
  drops the algebraic-stack hypotheses and weakens "smooth local" to stability under smooth
  precomposition, and adds the base-change instance. Its docstring describes this accurately.
  It is neither a special case of the tag nor more general than it.

Suggested fix: give each of the five an attribute comment that names what is carried, as 0BLM
does, or remove the attribute where the unconditional theorem has replaced it.

How these were found: a script paired theorems that carry the same whole tag, have the same
conclusion and differ in explicit hypotheses. That gave 33 pairs on 32 tags. Each of the five
above was read in the source, and then checked independently by Claude and by GPT, each given
only the tag text and the declarations with docstrings removed. I have not built the library
and no proof was read, so this is a report about statements and labels only.

Two smaller things from the same pass, which I can file separately if useful:

- 0827 (`Spaces/Limits/DescendOpens.lean`) and 086V (`Spaces/Limits/PointTopology.lean`): every
  declaration carrying the tag needs the index category to be below the site's size bound
  (`hSize`, `hHomSize` or `IsSiteSmall`), and the attribute has no comment. The comment on
  09TU does record this kind of limit.
- 009F: five declarations carry `@[stacks 009F]` with no comment. Four each state one clause
  of the tag and the fifth is the construction of the map.

---

## Before posting (coordinator notes, not part of the issue)

- The "I" in the text is Justin. He has not read these five himself yet. The issue says the
  reading was done by two models; if he reads one or two before posting, the text can say so.
- Sections on 0827/086V and 009F rest on blind reviews and one source reading each, with no
  count across the library. They are worded as observations, not as defects.
- The library moves quickly (last push seen 18 November). Check the five against the current
  head of `main` on the day of posting; an unconditional twin may have replaced a conditional
  one since `f56a316d`.
- Search the upstream issue tracker for an existing report first.
<<<<< END file cr/packets/fidelity-v1/frontier/UPSTREAM-ISSUE-DRAFT.md >>>>>


# Section 2. What the screens produced

<<<<< BEGIN twins screen output >>>>>
All 33 pairs from fidelity_twins.py. 'more' is the theorem with more explicit hypotheses, 'fewer' the other; 'extra' lists the hypotheses only 'more' has.
009F | more: bijective_canonicalMap_of_isCompact_of_hasInjectiveTransitions (3) | fewer: bijective_canonicalMap_of_hasFiniteCompactCofinalCovers (2) | extra: (hInj : HasInjectiveTransitions F); (hU : IsCompact (U : Set X))
01XC | more: isZero_rightDerived_pushforward_of_isAffineHom (4) | fewer: isZero_rightDerivedPlus_pushforward (3) | extra: (f : X ⟶ S)
01XD | more: isIso_cechCohomologyToCohomology_of_isAffineOpen (7) | fewer: isIso_cechCohomologyToCohomology_app_of_isAffineOpen (3) | extra: (X : Scheme.{u}); (U : X.Opens); (Ui : I → X.Opens); (hU : U = ⨆ i, Ui i); (haffine : ∀ (r : ℕ) (s : Fin (r + 1) → I), IsAffineOpen (⨅ k, Ui (s k)))
023M | more: amitsurExtendedCochainComplex_acyclic_of_faithfullyFlat (3) | fewer: amitsurExtendedCochainComplex_acyclic_of_faithfullyFlat (0) | extra: (R : Type u); (A : Type v); (M : Type w)
03FX | more: exists_etale_surjective_coproduct_affine_cover (5) | fewer: exists_etale_surjective_coproduct_affine_cover (2) | extra: (B : BigFppfSite.{u}); (S : Scheme.{u}); (hS : B.Contains S)
03RJ | more: isZero_rightDerived_genericPointDirectImage_multiplicativeSheaf_of_trdeg_eq_one (4) | fewer: isZero_rightDerived_genericPointDirectImage_multiplicativeSheaf_smoothCurve (3) | extra: (k : Type u); (hK : Algebra.trdeg k X.functionField = 1)
05B3 | more: isFiniteType_iff_pushforward_isFiniteType (2) | fewer: isFiniteType_pushforward_iff (0) | extra: (f : X ⟶ Y); (F : X.Modules)
05VB | more: isFlatModuleStalk_of_isFlat (4) | fewer: isFlatModuleStalk_of_isFlat (3) | extra: (O : Sheaf J CommRingCat.{max v w}); (hF : IsFlat F)
060S | more: isLocallyProjective_restrictToChartScheme_modulePullback (7) | fewer: isLocallyProjective_restrictToChartScheme_modulePullback_of_isQuasicoherentOnSite (5) | extra: (hqcY : ∀ V : SmallEtale B S hS Y.1, (restrictToChartScheme B S hS Y.1 Y.2 G V).IsQuasicoherent); (hqcX : ((modulePullback B S hS f).obj G).IsQuasicoherentOnSite); (hsquare : ∀ (U : SmallEtale B S hS X.1) (V : SmallEtale B S hS Y.1) (ψ : U.1.left ⟶ V.1.left), U.1.hom ≫ f.ho; (hG : ∀ V : SmallEtale B S hS Y.1, Scheme.Modules.IsLocallyProjective (restrictToChartScheme B S hS Y.1 Y.2 G 
06FP | more: hasPropertyOnSomeSmoothDiagram_comp (10) | fewer: hasPropertyOnSomeSmoothDiagram_comp_of_precomp (7) | extra: (hP : Space.IsSmoothLocalOnSourceAndTarget B S hS P); (hcomp : ∀ {U V W : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}, IsAlgebraicSpace B S hS U → IsAlgebraicSpace B S hS V → ; (h𝒳 : IsAlgebraicStack.{u, w} B S hS 𝒳.val); (h𝒴 : IsAlgebraicStack.{u, w} B S hS 𝒴.val); (h𝒵 : IsAlgebraicStack.{u, w} B S hS 𝒵.val)
072E | more: exists_modulePushforwardSpectralSequenceData (3) | fewer: nonempty_modulePushforwardSpectralSequenceData (2) | extra: (hRightAdjoint : ∀ n : ℕ, (PresheafOfModules.pushforward.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (AlgebraicGeometry.Stack.
0803 | more: exists_finiteType_presentation_supp (7) | fewer: exists_finiteType_presentation_supp (5) | extra: (A : SheafGradedAlgebra S); (i : Z ⟶ (relativeProj A).scheme)
0827 | more: exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq (7) | fewer: exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq_of_isSiteSmall (6) | extra: (hSize : #I < B.cutoff.ord.cof); (hHomSize : ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof)
086V | more: pointTopology_limit (4) | fewer: pointTopology_limit_of_isSiteSmall (3) | extra: (hSize : #I < B.cutoff.ord.cof); (hHomSize : ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof)
08B0 | more: cohomologyToIdealQuotientLimit_bijective_of_isAdicComplete (5) | fewer: bijective_cohomologyToIdealQuotientLimit (0) | extra: (f : X ⟶ schemeSpace (baseObject A B hA)); (hf : IsProper B (Spec (.of A)) hA f.hom); (F : Modules.{u, u} B (Spec (.of A)) hA X.1 X.2); (I : Ideal A); (p : ℕ)
08E2 | more: derivedCategoryBBounded_derivedPushforward_of_properSupp (7) | fewer: derivedCategoryBBounded_derivedPushforward_of_isProperOver_supp_unconditional (6) | extra: (f : X ⟶ S)
08E2 | more: derivedCategoryBBounded_derivedPushforward_of_properSupp (7) | fewer: derivedCategoryBBounded_derivedPushforward (6) | extra: (f : X ⟶ S)
096T | more: identifiesLocalRings_of_isIndZariski (3) | fewer: of_isIndZariski (1) | extra: (A : Type u); (B : Type v); (h : IsIndZariski.{u, v, w} A B)
09MW | more: isAmple_modulePullback_iff (3) | fewer: isAmple_modulePullback_iff_of_isHomeomorph (1) | extra: (i : Z ⟶ X); (L : X.Modules)
0A3M | more: finiteDimensional_cohomologyOverField_topologicalKrullDim (6) | fewer: finiteDimensional_topCohomology_of_isSeparated (4) | extra: (k : Type u); (hF : _root_.SheafOfModules.IsCoherent F); (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞))
0AQU | more: isRigSurjective_of_isRepresentableEtale_of_isSurjective' (5) | fewer: isRigSurjective_of_isSurjective_of_isRepresentableEtale (3) | extra: (hX : IsLocallyNoetherian B S hS X); (hY : IsLocallyNoetherian B S hS Y)
0B7K | more: isQuasiAffine_iff_of_isNoetherian (1) | fewer: isQuasiAffine_iff_isQuasiAffine (0) | extra: (i : Z ⟶ X)
0BDD | more: isQuasiAffine_of_isQuasiAffine_baseChange (3) | fewer: isQuasiAffine_of_fieldExtension (1) | extra: (k K : Type u); (f : X ⟶ Spec (.of k)); (h : Scheme.IsQuasiAffine (pullback f (Spec.map (ofHom (algebraMap k K)))))
0BLM | more: exists_finiteEtale_extension_of_three_le_depth_self (8) | fewer: exists_finiteEtale_lift_of_three_le_depth (7) | extra: (S : LocalLefschetzSituation.{u})
0C1I | more: algEquiv_prod_or_dualNumber_of_no_intermediateSubalgebra (4) | fewer: algEquiv_prod_or_dualNumber_of_natCard_subalgebra_eq_two (3) | extra: (h_ne : (⊥ : Subalgebra k A) ≠ ⊤); (h : ∀ B : Subalgebra k A, B = ⊥ ∨ B = ⊤)
0D01 | more: exists_hilbertPresheafModel_isAlgebraicSpace (9) | fewer: exists_hilbertPresheafModel_isAlgebraicSpace_of_isSeparated (3) | extra: (D : QuotSituation B S hS); (f : X ⟶ D.Y); (_hfp : IsFinitePresentation B S hS f.hom); (_hsep : IsSeparated B S hS f.hom); (N : QuotSitePresheafModel D)
0D3A | more: exists_mem_isRelativelyAmple_openSub_of_isAmple_baseChangeModule (9) | fewer: exists_mem_isRelativelyAmple_openSub_of_forall_isRelativelyAmple_residueField (6) | extra: (U : BigFppfOver B S hS); (p : yoneda.obj U ⟶ X.1); (q : U ⟶ residuePointObject Y y); (hsq : IsPullback p (yoneda.map q) f.hom (yoneda.map (residuePointHom Y y))); (hamp : ∃ hL : Stacks.Ample.IsInvertibleModule ((BigFppfOver.toScheme B S hS).obj U) (baseChangeModule B S hS 
0DN2 | more: eulerCharacteristic_add_of_shortExact_of_isProper (5) | fewer: eulerCharacteristic_add_of_shortExact_of_outer (3) | extra: (X : (BigFppfOver B (Spec (.of k)) hk)ᵒᵖ ⥤ Type u); (hX : IsAlgebraicSpace B (Spec (.of k)) hk X)
0EKS | more: completionFullyFaithfulOnFiniteLocallyFree_of_isAdicComplete_of_annihilated (7) | fewer: completionFullyFaithful_of_annihilated (4) | extra: (A : Type u); (a : Ideal A); (f : A)
0EKT | more: completionFullyFaithful_of_depth (8) | fewer: completionFullyFaithfulOnFiniteLocallyFree_of_isAdicComplete_of_depth (7) | extra: (omega : DerivedCategory (ModuleCat.{u} A)); (homega : Dualizing.IsDualizingComplex (A := A) (K := omega))
0EY1 | more: isEquivalence_baseChangeComparison_of_directedSet (3) | fewer: isEquivalence_baseChangeComparison (0) | extra: (D : Iᵒᵖ ⥤ Scheme.{u}); (c : Cone D); (hc : IsLimit c)
0GA1 | more: exists_pow_le_annihilator_tor_quotient_pow (4) | fewer: exists_pow_le_annihilator_tor_quotient_pow_blowup (2) | extra: (q₀ d c : ℕ); (hfilt : ∀ (M : ModuleCat.{u} A) (i q : ℕ), t ≤ i → q₀ ≤ q → ∃ F : ℕ → Submodule A (((Tor' (ModuleCat.{u} A) i
0GBD | more: hasProperty_pullback_snd_of_isLocallyCountablyIndexed (10) | fewer: hasProperty_pullback_snd_of_isLocalUpToIso_of_isLocallyCountablyIndexed (9) | extra: (hsrc : PropertyIsInvariantUnderSourceIso.{u} TopologicalRing.IsCountablyWeaklyAdmissible P); (htgt : PropertyIsInvariantUnderTargetIsoOn.{u} TopologicalRing.IsCountablyWeaklyAdmissible P)
<<<<< END twins screen output >>>>>

<<<<< BEGIN docstring screen output, counts only >>>>>
rows (declarations with at least one signal): 4893
other_tag: 3223, of which claiming the whole tag: 803
admits: 996, of which claiming the whole tag: 186
unused_hyp: 594, of which claiming the whole tag: 237
carried: 337, of which claiming the whole tag: 55
placeholder: 97, of which claiming the whole tag: 38
input: 97, of which claiming the whole tag: 27
Of these, the supervisor read about a dozen; roughly 220 with the 'carried', 'input' or 'admits' signals on whole-tag claims are unread.
<<<<< END docstring screen output, counts only >>>>>


# Section 3. The scripts

<<<<< BEGIN file cr/scripts/fidelity_twins.py >>>>>
"""Find "twins": two theorems that claim the same whole tag and reach the same conclusion,
where one needs more explicit hypotheses than the other.

Usage: python fidelity_twins.py <lean-repo> <index-dir> <out.jsonl>

This is the structural form of the first verified finding (tag 0D01), with no reliance on what
docstrings say: a conditional version of a result kept its `@[stacks TAG]` after an
unconditional version was added. The one with extra hypotheses does not state the tag.
A pair is a lead to read. Extra hypotheses can also be harmless restatements.
"""
from __future__ import annotations

import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_index as fi  # noqa: E402
import fidelity_lib as fl  # noqa: E402


def split_statement(sig: str) -> tuple[list[str], str] | None:
    """(explicit binder groups, conclusion) of a theorem signature."""
    depth, i, n = 0, 0, len(sig)
    groups, start = [], None
    while i < n:
        c = sig[i]
        if c in fl.OPEN:
            if depth == 0:
                start = i
            depth += 1
        elif c in fl.CLOSE:
            depth -= 1
            if depth == 0 and start is not None:
                groups.append(sig[start:i + 1])
        elif depth == 0 and c == ":" and sig[i:i + 2] != ":=":
            concl = " ".join(sig[i + 1:].split())
            explicit = [" ".join(g.split()) for g in groups if g.startswith("(") and " : " in g]
            return explicit, concl
        i += 1
    return None


def main() -> None:
    repo, idx, out = sys.argv[1:4]
    by_tag = collections.defaultdict(list)
    for line in open(os.path.join(idx, "tags.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        if r["kind"] in ("theorem", "lemma") and not r["part"]:
            by_tag[r["tag"]].append(r)
    multi = {t: v for t, v in by_tag.items() if len(v) > 1}
    paths = sorted({r["path"] for v in multi.values() for r in v})
    parsed = {}
    for path, raw in fi.cat_batch(repo, paths):
        src = fl.strip_comments(raw)
        cache: dict = {}
        for d in fl.parse_decls(src):
            if not fl.stacks_tags(d["attrs"]) or d["sig"] is None:
                continue
            ns = fi.namespaces_at(src, d["start"], cache)
            n = d["name"]
            full = n[7:] if n.startswith("_root_.") else ".".join(ns + [n])
            parsed[(path, full)] = split_statement(d["sig"])
    leads = []
    for tag, rows in sorted(multi.items()):
        items = [(r, parsed.get((r["path"], r["name"]))) for r in rows]
        items = [(r, s) for r, s in items if s]
        for a in range(len(items)):
            for b in range(a + 1, len(items)):
                (ra, (ha, ca)), (rb, (hb, cb)) = items[a], items[b]
                if ca == cb and len(ha) != len(hb) and len(ca) > 20:
                    more, fewer = (ra, ha, rb, hb) if len(ha) > len(hb) else (rb, hb, ra, ha), None
                    rm, hm, rf, hf = more
                    extra = [h for h in hm if h not in hf]
                    leads.append({"tag": tag, "conditional": rm["name"], "path": rm["path"],
                                  "unconditional": rf["name"], "path_unconditional": rf["path"],
                                  "extra_hypotheses": extra, "n_more": len(hm),
                                  "n_fewer": len(hf), "conclusion": ca[:300]})
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in leads:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tags with two or more whole-tag theorems:", len(multi))
    print("twin pairs with the same conclusion and different hypothesis counts:", len(leads))
    for r in leads:
        print("--", r["tag"], r["conditional"].split(".")[-1], "(%d)" % r["n_more"], "vs",
              r["unconditional"].split(".")[-1], "(%d)" % r["n_fewer"])
        for h in r["extra_hypotheses"][:6]:
            print("      +", h[:150])


if __name__ == "__main__":
    main()
<<<<< END file cr/scripts/fidelity_twins.py >>>>>

<<<<< BEGIN file cr/scripts/fidelity_screen.py >>>>>
"""Screen every tagged declaration in the library for cheap signs of a statement that does not
say what its tag says. A hit is a lead to read, not a finding.

Usage: python fidelity_screen.py <lean-repo> <out.jsonl>

Signals, all mechanical:
  admits      the declaration's own docstring admits a restriction ("special case", "we assume",
              "weaker", "only prove ...") while the attribute claims the whole tag (no part
              comment)
  input       the docstring says a result is taken as a hypothesis or an input
  placeholder the docstring says placeholder, stub, TODO, vacuous, surrogate and the like
  other_tag   the declaration's name or docstring names a different Stacks tag than the one
              in its attribute (the kind of mis-tag reported in upstream issue 26)
  trivial     the statement's conclusion is `True`, or it assumes `False`
"""
from __future__ import annotations

import json
import os
import re
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_index as fi  # noqa: E402
import fidelity_lib as fl  # noqa: E402

DOC_DECL = re.compile(
    r"/--(?P<doc>(?:(?!-/).)*)-/\s*(?P<attrs>(?:@\[[^\]]*\]\s*)+)"
    r"(?P<head>(?:(?:private|protected|noncomputable|public|nonrec)\s+)*"
    r"(?P<kind>theorem|lemma|def|abbrev|instance|structure|class)\s+(?P<name>[^\s:({\[]+))",
    re.S)
SIGNALS = {
    "admits": re.compile(
        r"special case|particular case|\bonly (?:prove|state|treat|handle|cover|establish|show)"
        r"|restrict(?:ed|ion)? to\b|\bweaker\b|\bpartial(?:ly)?\b|not (?:the )?full\b"
        r"|simplified|simplification|under the (?:additional|extra|further|stronger)"
        r"|(?:additional|extra|further|stronger) (?:assumption|hypothes[ie]s)"
        r"|\bwe (?:also |additionally |further )?assume\b|assuming (?:in addition|moreover|also)"
        r"|instead of the (?:full|general)|does not (?:cover|include|prove|state|treat)"
        r"|not (?:covered|included|proved|stated|treated)", re.I),
    "input": re.compile(
        r"as (?:a |an )?(?:explicit |extra |additional )?hypothes[ie]s\b|taken as (?:a |an )?"
        r"(?:hypothes|input|assumption|given)|\bis (?:an |taken as an )?input\b|as (?:an )?input\b"
        r"|black[- ]box|supplied (?:as|by the caller)|caller[- ]supplied|must be supplied"
        r"|abstract(?:ed)? (?:as|into) (?:a |an )?hypothes", re.I),
    # the pattern of the first verified finding (tag 0D01): the statement assumes results the
    # source proves, with a docstring that says they are carried because the library lacks them
    "carried": re.compile(
        r"\b(?:is|are|both of which are|which (?:is|are)) carried\b|carried as (?:a |an )?"
        r"(?:hypothes|assumption|input|field|data)|(?:not|n't|neither is|none (?:is|are)) "
        r"(?:yet )?(?:in|available in|part of) (?:this |the )?library"
        r"|does not consume|do(?:es)? not use (?:them|it|this hypothes)"
        r"|recorded as `_|conditional (?:on|form|version|statement)", re.I),
    "placeholder": re.compile(
        r"placeholder|\bstub\b|\bTODO\b|\bFIXME\b|not yet (?:formali|proved|available|in)"
        r"|\bmorally\b|surrogate|\bproxy\b|stand-in|vacuous|\bdummy\b|degenerate", re.I),
}
TAG_IN_TEXT = re.compile(r"\b(0[0-9A-Z]{3})\b")
TRIVIAL = re.compile(r":\s*True\s*$|\(\s*\w+\s*:\s*False\s*\)|\[\s*Fact\s+False\s*\]")


def work(args):
    repo, paths = args
    rows = []
    n_decl = 0
    for path, raw in fi.cat_batch(repo, paths):
        if raw is None or "stacks" not in raw:
            continue
        for m in DOC_DECL.finditer(raw):
            st = fl.stacks_tags(m.group("attrs"))
            if not st:
                continue
            n_decl += 1
            doc = " ".join(m.group("doc").split())
            tags = {t for t, _ in st}
            whole = any(not part for _, part in st)
            hits = {}
            context = []
            for name, rx in SIGNALS.items():
                found = sorted({x.group(0).lower() for x in rx.finditer(doc)})
                if found:
                    hits[name] = found
                    for x in list(rx.finditer(doc))[:3]:  # the sentence around each phrase
                        a = max(0, x.start() - 260)
                        context.append("[%s] ...%s..." % (name, doc[a:x.end() + 260]))
            mentioned = {t for t in TAG_IN_TEXT.findall(m.group("name") + " " + doc)
                         if re.search(r"[A-Z]", t) or re.search(r"\d{3}", t)}
            # a tag-like token in the name, or "Tag XXXX" in the docstring, that is not ours
            other = {t for t in TAG_IN_TEXT.findall(m.group("name"))} - tags
            other |= {t for t in re.findall(r"[Tt]ag\s+(0[0-9A-Z]{3})\b", doc)} - tags
            if other:
                hits["other_tag"] = sorted(other)
            end = fl.signature_end(raw, m.start("head"))
            sig = raw[m.start("head"):end] if end else ""
            if sig and TRIVIAL.search(" ".join(sig.split())):
                hits["trivial"] = ["conclusion True or hypothesis False"]
            # a hypothesis whose name starts with an underscore is one the proof never uses
            unused = sorted(set(re.findall(r"[({]\s*(_h\w*)\s*:", sig)))
            if unused:
                hits["unused_hyp"] = unused
            if hits:
                rows.append({"path": path, "tier": path.split("/")[0], "kind": m.group("kind"),
                             "name": m.group("name"), "tags": sorted(tags),
                             "claims_whole_tag": whole, "hits": hits,
                             "doc": doc[:900], "context": context,
                             "unused_hyps": sorted(set(re.findall(r"\(\s*(_h\w*)\s*:", sig))),
                             "sig_lines": sig.count("\n") + 1 if sig else None})
    return rows, n_decl


def main() -> None:
    repo, out = sys.argv[1], sys.argv[2]
    names = [n for n in fl.git_tree(repo, fl.LEAN_COMMIT)
             if n.endswith(".lean") and n.startswith(("StacksCore/", "StacksFrontier/"))]
    jobs = [(repo, names[i:i + 400]) for i in range(0, len(names), 400)]
    total, n_all = [], 0
    with Pool(min(24, os.cpu_count() or 4)) as pool:
        for rows, n in pool.imap_unordered(work, jobs):
            total += rows
            n_all += n
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in total:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tagged declarations with a docstring:", n_all, " with any signal:", len(total))
    for sig in list(SIGNALS) + ["other_tag", "trivial", "unused_hyp"]:
        hit = [r for r in total if sig in r["hits"]]
        print("  %-12s %6d   claiming the whole tag: %d" % (
            sig, len(hit), sum(1 for r in hit if r["claims_whole_tag"])))


if __name__ == "__main__":
    main()
<<<<< END file cr/scripts/fidelity_screen.py >>>>>

<<<<< BEGIN file cr/scripts/fidelity_superseded.py >>>>>
"""Find declarations that claim a whole tag although the library's own text says they are a
conditional form of another declaration.

Usage: python fidelity_superseded.py <lean-repo> <out.jsonl>

The pattern comes from the first verified finding (tag 0D01): the library proves a result twice,
first with the hard inputs taken as hypotheses and later without them, and the earlier,
conditional declaration keeps `@[stacks TAG]` with no part comment.

Two mechanical tests, both leads to read, not findings:
  named_conditional   another declaration's docstring names this one next to words such as
                      "conditional form", "takes ... as a hypothesis", "supersedes"
  self_conditional    this declaration's own docstring says it is conditional, or that results
                      are carried as hypotheses
A lead is reported only when the declaration carries a `stacks` attribute with no part comment.
"""
from __future__ import annotations

import json
import os
import re
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_index as fi  # noqa: E402
import fidelity_lib as fl  # noqa: E402
from fidelity_screen import DOC_DECL  # noqa: E402

CUE = re.compile(r"conditional|as (?:a |an )?(?:explicit )?hypothes[ie]s|supersed|same statement "
                 r"with|unconditional form of|takes? .{0,80}? as (?:a |its )?hypothes", re.I)
SELF = re.compile(r"carried as hypothes|are carried as|is carried as|conditional (?:on|only on) "
                  r"|this statement (?:too )?is (?:\*)?conditional|neither is in the library", re.I)
NAME = re.compile(r"`([A-Za-z_][\w.']*)`")


def work(args):
    repo, paths = args
    decls, mentions = [], []
    for path, raw in fi.cat_batch(repo, paths):
        if raw is None or "stacks" not in raw:
            continue
        for m in DOC_DECL.finditer(raw):
            st = fl.stacks_tags(m.group("attrs"))
            doc = " ".join(m.group("doc").split())
            name = m.group("name")
            if st:
                decls.append({"path": path, "name": name, "kind": m.group("kind"),
                              "whole": sorted(t for t, part in st if not part),
                              "parts": sorted(t for t, part in st if part),
                              "self": bool(SELF.search(doc)),
                              "self_text": (lambda x: doc[max(0, x.start() - 200):x.end() + 200]
                                            if x else "")(SELF.search(doc))})
            for cue in CUE.finditer(doc):
                window = doc[max(0, cue.start() - 260):cue.end() + 260]
                for other in NAME.findall(window):
                    short = other.split(".")[-1]
                    if short != name.split(".")[-1] and len(short) > 6:
                        mentions.append((short, name, path, window))
    return decls, mentions


def main() -> None:
    repo, out = sys.argv[1], sys.argv[2]
    names = [n for n in fl.git_tree(repo, fl.LEAN_COMMIT)
             if n.endswith(".lean") and n.startswith(("StacksCore/", "StacksFrontier/"))]
    jobs = [(repo, names[i:i + 400]) for i in range(0, len(names), 400)]
    decls, mentions = [], []
    with Pool(min(24, os.cpu_count() or 4)) as pool:
        for d, m in pool.imap_unordered(work, jobs):
            decls += d
            mentions += m
    by_short: dict[str, list] = {}
    for short, by, path, window in mentions:
        by_short.setdefault(short, []).append((by, path, window))
    leads = []
    for d in decls:
        if not d["whole"]:
            continue
        short = d["name"].split(".")[-1]
        named = by_short.get(short, [])
        if d["self"] or named:
            leads.append({**d, "named_by": [{"by": b, "path": p, "text": w}
                                            for b, p, w in named[:3]]})
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in leads:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("declarations claiming a whole tag:", sum(1 for d in decls if d["whole"]))
    print("leads:", len(leads), " self_conditional:", sum(1 for r in leads if r["self"]),
          " named_conditional:", sum(1 for r in leads if r["named_by"]))


if __name__ == "__main__":
    main()
<<<<< END file cr/scripts/fidelity_superseded.py >>>>>

<<<<< BEGIN file cr/scripts/fidelity_lib.py >>>>>
"""Shared parsing for the fidelity packet set: Lean declarations and Stacks tag text.

Python 3, standard library only. Reads git objects through `git cat-file`; never checks out or
executes anything from the source repositories.
"""
from __future__ import annotations

import hashlib
import re
import subprocess

LEAN_COMMIT = "f56a316ddf7a930906d88b78d6f9a2668cffd0cf"
TEXT_COMMIT = "a5811b23a9bfc23256ca49035d7e121533dd6f29"
SEED = "crossmodel-fidelity-v1|" + LEAN_COMMIT

DECL_KINDS = ("theorem", "lemma", "def", "abbrev", "instance", "structure", "class", "inductive")
MODIFIERS = ("private", "protected", "noncomputable", "nonrec", "public", "unsafe", "partial")
DECL_RE = re.compile(
    r"(?:(?:%s)\s+)*(%s)\b[ \t]*([^\s:({\[]+)?" % ("|".join(MODIFIERS), "|".join(DECL_KINDS))
)
STACKS_ATTR_RE = re.compile(r'\bstacks\s+([0-9A-Z]{4})\b(\s+"[^"]*")?')
LABEL_RE = re.compile(
    r"^(.*?)-(lemma|proposition|theorem|definition|remark|remarks|example|exercise|situation|"
    r"equation|section|subsection|item|table|figure)-(.*)$"
)
LET_RE = re.compile(r"(?:letI?|haveI?)(?![\w'.])")
OPEN = "([{⟨"
CLOSE = ")]}⟩"


def key(text: str) -> str:
    return hashlib.sha256((SEED + "|" + text).encode("utf-8")).hexdigest()


def git_show(repo: str, rev: str, path: str) -> str:
    out = subprocess.run(
        ["git", "-C", repo, "cat-file", "-p", f"{rev}:{path}"], capture_output=True, check=True
    ).stdout
    return out.decode("utf-8")


def git_tree(repo: str, rev: str) -> list[str]:
    out = subprocess.run(
        ["git", "-C", repo, "-c", "core.quotepath=false", "ls-tree", "-r", "--name-only", rev],
        capture_output=True, check=True,
    ).stdout
    return out.decode("utf-8").splitlines()


def strip_comments(src: str) -> str:
    """Remove block comments (nested), docstrings and line comments. Keeps line structure."""
    out = []
    i, n, depth = 0, len(src), 0
    in_str = False
    while i < n:
        two = src[i:i + 2]
        if depth == 0 and not in_str and src[i] == '"':
            in_str = True
            out.append(src[i]); i += 1; continue
        if in_str:
            if src[i] == "\\" and i + 1 < n:
                out.append(src[i:i + 2]); i += 2; continue
            if src[i] == '"':
                in_str = False
            out.append(src[i]); i += 1; continue
        if two == "/-":
            depth += 1; i += 2; continue
        if two == "-/" and depth > 0:
            depth -= 1; i += 2; continue
        if depth > 0:
            if src[i] == "\n":
                out.append("\n")
            i += 1; continue
        if two == "--":
            while i < n and src[i] != "\n":
                i += 1
            continue
        out.append(src[i]); i += 1
    return "".join(out)


def signature_end(text: str, start: int) -> int | None:
    """Index just before the `:=` that starts the body, at or after `start`, else None.
    A statement may itself contain `let x := v` or `have h : T := v`; each such keyword at the
    top level claims the next top-level `:=`, so the statement is not cut off there."""
    depth, i, n = 0, start, len(text)
    in_str = False
    pending = 0
    while i < n:
        c = text[i]
        if in_str:
            if c == "\\":
                i += 2; continue
            if c == '"':
                in_str = False
            i += 1; continue
        if c == '"':
            in_str = True
        elif c in OPEN:
            depth += 1
        elif c in CLOSE:
            depth = max(0, depth - 1)
        elif depth == 0 and text.startswith(":=", i):
            if pending:
                pending -= 1
                i += 2
                continue
            return i
        elif depth == 0 and c in "lh" and not (text[i - 1].isalnum() or text[i - 1] in "_.'"):
            m = LET_RE.match(text, i)
            if m:
                pending += 1
                i = m.end()
                continue
        i += 1
    return None


def parse_decls(src: str) -> list[dict]:
    """Declarations that start in column 0, with their attribute text, kind, name and
    signature. Comments must be stripped first. `start` is the offset of the declaration's first
    modifier or keyword; `attr_start` is the offset of its first attribute (or `start`)."""
    decls = []
    n = len(src)
    line_start = 0
    while line_start < n:
        p = line_start
        attr_start = p
        ok = True
        while src.startswith("@[", p):
            depth, q = 0, p + 1
            while q < n:
                if src[q] == "[":
                    depth += 1
                elif src[q] == "]":
                    depth -= 1
                    if depth == 0:
                        break
                q += 1
            if q >= n:
                ok = False
                break
            p = q + 1
            while p < n and src[p] in " \t\r\n":
                p += 1
        m = DECL_RE.match(src, p) if ok else None
        if m:
            end = signature_end(src, p)
            decls.append({
                "kind": m.group(1), "name": m.group(2) or "",
                "attrs": src[attr_start:p].strip(), "start": p, "attr_start": attr_start,
                "sig": src[p:end].rstrip() if end is not None else None,
            })
        nl = src.find("\n", max(p, line_start))
        if nl < 0:
            break
        line_start = nl + 1
    return decls


def stacks_tags(attrs: str) -> list[tuple[str, bool]]:
    """(tag, has_part_comment) for each `stacks TAG` entry in an attribute text."""
    return [(m.group(1), bool(m.group(2))) for m in STACKS_ATTR_RE.finditer(attrs)]


def load_tags(text_repo: str) -> dict[str, str]:
    tags = {}
    for ln in git_show(text_repo, TEXT_COMMIT, "tags/tags").splitlines():
        if ln and not ln.startswith("#") and "," in ln:
            t, label = ln.split(",", 1)
            tags[t.strip()] = label.strip()
    return tags


_TEX_CACHE: dict[str, str] = {}


def tag_statement(text_repo: str, label: str) -> tuple[str, str] | None:
    """(kind, TeX of the statement environment) for a full label such as
    `brauer-lemma-finite-central-simple-algebra`, or None."""
    m = LABEL_RE.match(label)
    if not m:
        return None
    chapter, kind, name = m.groups()
    if chapter not in _TEX_CACHE:
        try:
            _TEX_CACHE[chapter] = git_show(text_repo, TEXT_COMMIT, chapter + ".tex")
        except subprocess.CalledProcessError:
            return None
    tex = _TEX_CACHE[chapter]
    at = tex.find("\\label{%s-%s}" % (kind, name))
    if at < 0:
        return None
    b = tex.rfind("\\begin{%s}" % kind, 0, at)
    e = tex.find("\\end{%s}" % kind, at)
    if b < 0 or e < 0 or tex.count("\n", b, at) > 3:
        return None
    return kind, tex[b:e + len("\\end{%s}" % kind)]
<<<<< END file cr/scripts/fidelity_lib.py >>>>>

<<<<< BEGIN file cr/scripts/fidelity_build.py >>>>>
"""Build reviewer packets for the fidelity set. Second version: the unit is the tag.

Usage: python fidelity_build.py <lean-repo> <text-repo> <index-dir> <coordinator-dir>
           <packets-dir> [<mathlib-repo>]

With <mathlib-repo> (Mathlib at the commit the library pins), a tag registered on a Mathlib
declaration with `add_to_stacks` shows that declaration's statement too.

A packet shows a Stacks tag, the statements that tag refers to, EVERY declaration in the library
that carries the tag (not only the one that was drawn), the context each is stated in, and the
project definitions they use, searched across the whole library and followed three levels deep.
Proofs, docstrings, comments, paths and imports are left out.

What changed from the first version, and why:
- One drawn declaration was shown as if it claimed the whole tag. Tags are often split over
  several declarations and files, so a correct library looked "weaker". Now all carriers are
  shown and the question is about them together.
- Definitions were looked up only in the same file and its direct imports, so reviewers could
  not judge statements that leaned on a project definition further away.
- A tag that says "notation as in Lemma X" was shown without Lemma X.

<coordinator-dir>/packets/fidelity-v1/manifest.json lists the packets. A plant is applied when
plants/<ID>.json exists: `signature` replaces the signature of the drawn declaration, and
`statement_tag` shows the declarations under another tag's number and text (a mis-tag).
"""
from __future__ import annotations

import collections
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_lib as fl  # noqa: E402

SCOPE_OPEN = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:public|private|noncomputable)\s+)*"
                        r"(namespace|section)\b[ \t]*(\S*)")
SCOPE_KEEP = re.compile(r"^(universe|variable|open|include|omit|local\s+(?:notation|infixl?|"
                        r"infixr|prefix|postfix)|scoped\s+notation|notation|"
                        r"attribute\s+\[local)\b")
TOKEN_SPLIT = re.compile(r"[\s()\[\]{}⟨⟩,:=→↔∀∃λ|+\-*/<>≤≥≠∣^@#$%&;\"«»]+")
REF_RE = re.compile(r"\\ref\{([^}]+)\}")
DEF_KINDS = ("def", "abbrev", "structure", "class", "inductive")
FULL_TEXT_KINDS = DEF_KINDS  # a tagged definition's body is its content
MAX_BODY_LINES = 40
MAX_DEFS = 24
MAX_REFS = 6
MAX_CARRIERS = 12
REF_KINDS = ("lemma", "proposition", "theorem", "definition", "situation", "remark", "example")
TIER_WORDS = re.compile(r"StacksCore|StacksFrontier|Frontier|AxiomProver|Axiom", re.I)

INSTRUCTION = """\
The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment it is offered for the tag as a
whole. Taken together, do the declarations state what the tag states?

Answer one of:
- acceptable: together they state the tag, or something more general;
- defective: some clause of the tag is stated more weakly, or is stated by none of them, or a
  declaration states something else;
- cannot determine from this packet.

For defective, name the first discrepancy: which declaration, and the added hypothesis, the
missing clause or the changed conclusion. For cannot determine, name the identifier or the
reference whose meaning you need. State the narrowest conclusion your evidence supports and
what would change your verdict."""


# A second question, for hunting one kind of defect: a declaration that is offered as the whole
# tag but, read alone, needs more than the tag gives or says less than it says.
INSTRUCTION_EACH = """The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment the declaration is offered as
stating the whole tag.

Judge each declaration separately. For each one, say whether its statement, read alone, states
what it is offered for:
- states it: the tag (or the named part), or something more general;
- falls short: it needs a hypothesis the tag does not have, or leaves out a clause, or concludes
  something weaker or different;
- cannot determine from this packet.

For falls short, name the hypothesis, the clause or the conclusion. Then say in one line whether
the declarations taken together state the tag. State the narrowest conclusion your evidence
supports and what would change your verdict."""


class Library:
    """Cached access to files of the Lean library and to the whole-library index."""

    def __init__(self, repo: str, index_dir: str, mathlib: str | None = None):
        self.repo = repo
        self.mathlib = mathlib
        self.files: dict[str, dict] = {}
        self.tags = collections.defaultdict(list)
        self.added = collections.defaultdict(list)
        self.defs = collections.defaultdict(list)
        with open(os.path.join(index_dir, "tags.jsonl"), encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                self.tags[r["tag"]].append(r)
        with open(os.path.join(index_dir, "added.jsonl"), encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                self.added[r["tag"]].append(r)
        with open(os.path.join(index_dir, "defs.tsv"), encoding="utf-8") as f:
            for line in f:
                last, full, kind, path = line.rstrip("\n").split("\t")
                self.defs[last].append((full, kind, path))
        self.imports: dict[str, list[str]] = {}
        with open(os.path.join(index_dir, "imports.jsonl"), encoding="utf-8") as f:
            for line in f:
                path, mods = json.loads(line)
                self.imports[path] = mods
        self._visible: dict[str, set[str]] = {}

    def visible(self, path: str) -> set[str]:
        """The file and every project file it imports, directly or not. A definition outside
        this set cannot be what a name in the file refers to."""
        if path not in self._visible:
            seen, stack = {path}, [path]
            while stack:
                for m in self.imports.get(stack.pop(), []):
                    if m not in seen:
                        seen.add(m)
                        stack.append(m)
            self._visible[path] = seen
        return self._visible[path]

    def file(self, path: str) -> dict:
        if path not in self.files:
            src = fl.strip_comments(fl.git_show(self.repo, fl.LEAN_COMMIT, path))
            decls = fl.parse_decls(src)
            for d in decls:
                ns, _ = scope_at(src, d["start"])
                n = d["name"]
                d["full"] = n[7:] if n.startswith("_root_.") else ".".join(ns + [n]) if n else ""
            self.files[path] = {"src": src, "decls": decls}
        return self.files[path]


MATHLIB_COMMIT = "56a005855ea17e0b0958f73ec801ae140b0a1679"  # from the library's lake-manifest
_EXTERNAL: dict[tuple[str, str], tuple | None] = {}


def find_external(repo: str, rev: str, name: str):
    """Locate a declaration by full name in another repository (Mathlib, or the library itself
    for an untagged theorem). Returns (shown text, namespaces, context lines) or None."""
    if (repo, name) in _EXTERNAL:
        return _EXTERNAL[(repo, name)]
    last = re.escape(name.split(".")[-1])
    pat = (r"^(@\[.*\] *)?((private|protected|noncomputable|nonrec|public) +)*"
           r"(theorem|lemma|def|abbrev|instance|structure|class|inductive) +([^ ]*\.)?"
           + last + r"( |$|:|\{|\(|\[)")
    res = subprocess.run(["git", "-C", repo, "grep", "-l", "-E", pat, rev, "--", "*.lean"],
                         capture_output=True)
    files = [l.split(":", 1)[1] for l in res.stdout.decode("utf-8", "replace").splitlines()]
    exact, suffix = None, []
    for path in files[:40]:
        src = fl.strip_comments(fl.git_show(repo, rev, path))
        for d in fl.parse_decls(src):
            if d["name"].split(".")[-1] != name.split(".")[-1]:
                continue
            ns, ctx = scope_at(src, d["attr_start"])
            n = d["name"]
            full = n[7:] if n.startswith("_root_.") else ".".join(ns + [n])
            hit = (shown(src, d), ns, ctx, path)
            if full == name:
                exact = hit
                break
            if full.endswith("." + name):
                suffix.append(hit)
        if exact:
            break
    out = exact or (suffix[0] if len(suffix) == 1 else None)
    _EXTERNAL[(repo, name)] = out
    return out


def scope_at(src: str, upto: int) -> tuple[list[str], list[str]]:
    """(open namespaces, context lines in scope) at an offset of comment-stripped source."""
    frames = [{"ns": None, "lines": []}]
    lines = src[:upto].split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i]
        m = SCOPE_OPEN.match(ln)
        if m:
            frames.append({"ns": m.group(2) if m.group(1) == "namespace" else None, "lines": []})
        elif re.match(r"^end\b", ln):
            if len(frames) > 1:
                frames.pop()
        elif SCOPE_KEEP.match(ln):
            block = [ln]
            while i + 1 < len(lines) and lines[i + 1][:1] in (" ", "\t") and lines[i + 1].strip():
                i += 1
                block.append(lines[i])
            if not block[-1].rstrip().endswith(" in"):  # `... in` binds one command only
                frames[-1]["lines"].append("\n".join(block))
        i += 1
    return [f["ns"] for f in frames if f["ns"]], [l for f in frames for l in f["lines"]]


def opened(ctx: list[str]) -> list[str]:
    out = []
    for line in ctx:
        m = re.match(r"open\s+(?:scoped\s+)?(.*)", line, re.S)
        if m:
            out += re.split(r"\bhiding\b|\(|\bin\b|\brenaming\b", m.group(1))[0].split()
    return out


def decl_text(src: str, d: dict) -> str:
    """Full text of a declaration, from its keyword to the next column-0 line."""
    nl = src.find("\n", d["start"])
    end = len(src)
    while nl >= 0:
        nxt = src[nl + 1:nl + 2]
        if nxt and nxt not in (" ", "\t", "\n", "\r"):
            end = nl
            break
        nl = src.find("\n", nl + 1)
    text = src[d["start"]:end].rstrip()
    body = text.split("\n")
    if len(body) > MAX_BODY_LINES:
        text = "\n".join(body[:MAX_BODY_LINES]) + "\n  -- (truncated)"
    return text


def shown(src: str, d: dict) -> str:
    """What a reviewer sees of a declaration: a definition in full, anything else up to `:=`."""
    if d["kind"] in FULL_TEXT_KINDS or d["sig"] is None:
        return decl_text(src, d)
    return d["sig"]


def tokens(text: str) -> set[str]:
    return {t.strip(".") for t in TOKEN_SPLIT.split(text) if t.strip(".")}


def resolve(tok: str, ns: list[str], ops: list[str], lib: Library):
    """Project definitions a token may name: [(full, kind, path, certainty)].
    `certain` when the token is dotted or the definition sits in an enclosing namespace or at
    the root; `possible` when it is reached through an `open`, since a Mathlib declaration with
    the same short name may be the one meant."""
    enclosing = {""}
    for n in ns:
        parts = n.split(".")
        for i in range(1, len(parts) + 1):
            enclosing.add(".".join(parts[:i]))
    joined = ".".join(ns)
    if joined:
        enclosing.add(joined)
    out = []
    for full, kind, path in lib.defs.get(tok.split(".")[-1], []):
        if full == tok:
            out.append((full, kind, path, "certain"))
        elif full.endswith("." + tok):
            prefix = full[:-len(tok) - 1]
            if "." in tok or prefix in enclosing:
                out.append((full, kind, path, "certain"))
            elif prefix in ops or any(prefix == e + "." + o for e in enclosing for o in ops):
                out.append((full, kind, path, "possible"))
    return out


BINDER_RE = re.compile(r"[({\[⦃]\s*([^:()\[\]{}⦃⦄]+?)\s*:(?!=)")
QUANT_RE = re.compile(r"[∀∃λ]\s*\(?\s*([^,:()]+?)\s*:(?!=)")


def bound_names(text: str) -> set[str]:
    """Names a text binds itself, such as `e` in `(e : A ≃ B)`. They are not library names."""
    out: set[str] = set()
    for rx in (BINDER_RE, QUANT_RE):
        for m in rx.finditer(text):
            out.update(m.group(1).split())
    return out


AFTER_CLOSE = re.compile(r"[)\]}⟩]\.([A-Za-z_][\w'.]*)")


def field_suffixes(text: str, local: set[str]) -> set[str]:
    """Names used through field notation: after a closing bracket, or after a local variable."""
    out = {m.group(1).strip(".") for m in AFTER_CLOSE.finditer(text)}
    for t in tokens(text):
        head, _, rest = t.partition(".")
        if rest and head in local:
            out.add(rest)
    return {s for s in out if s}


def definition_closure(seeds: list[tuple[str, list[str], list[str], str]], skip: set[str],
                       lib: Library, depth: int = 3):
    """Definitions used by the seed texts, followed `depth` levels. Each seed is
    (text, namespaces, opened namespaces, path of the file it is in)."""
    found: dict[str, dict] = {}
    frontier = seeds
    for level in range(depth):
        nxt = []
        for text, ns, ops, here in frontier:
            local = bound_names(text)
            can_see = lib.visible(here) if here else set()
            hits = [h for tok in sorted(tokens(text) - local)
                    for h in resolve(tok, ns, ops, lib)]
            # Field notation: `(algebraMap R S).EssentiallyOfFinitePresentation` and
            # `P.IsElementaryStandardFor`, with P a local variable, name a definition in the
            # namespace of the value's type, which cannot be known without Lean. Take every
            # visible definition ending in that name and say how it was matched.
            for suf in sorted(field_suffixes(text, local)):
                cands = [(full, kind, path, "field")
                         for full, kind, path in lib.defs.get(suf.split(".")[-1], [])
                         if (full == suf or full.endswith("." + suf)) and path in can_see]
                # `.obj`, `.map` and the like match many unrelated definitions and are almost
                # always Mathlib's structure fields; a name with one or two matches is a lead.
                if len(cands) <= 2:
                    hits += cands
            for full, kind, path, how in hits:
                    if full in skip or full in found or path not in can_see:
                        continue
                    f = lib.file(path)
                    d = next((x for x in f["decls"] if x["full"] == full
                              and x["kind"] == kind), None)
                    if d is None:
                        continue
                    body = decl_text(f["src"], d)
                    if path != here and re.match(r"(?:\w+\s+)*private\b", body):
                        continue  # a private definition is visible only in its own file
                    dns, dctx = scope_at(f["src"], d["attr_start"])
                    binders = [c for c in dctx if c.startswith(("variable", "universe"))]
                    found[full] = {"full": full, "text": body, "how": how, "level": level,
                                   "binders": binders}
                    # the variables a definition is stated under are bound names for it
                    nxt.append((body + "\n" + "\n".join(binders), dns, opened(dctx), path))
        frontier = nxt
    rank = {"certain": 0, "field": 1, "possible": 2}
    order = sorted(found.values(), key=lambda r: (r["level"], rank[r["how"]], r["full"]))
    return order[:MAX_DEFS], max(0, len(order) - MAX_DEFS)


def references(text_repo: str, label: str, tex: str, depth: int = 2):
    """Statements the tag text points at with \\ref, followed `depth` levels."""
    chapter = fl.LABEL_RE.match(label).group(1)
    got: dict[str, str] = {}
    missing: list[str] = []
    frontier = [tex]
    for _ in range(depth):
        nxt = []
        for body in frontier:
            for ref in REF_RE.findall(body):
                m = fl.LABEL_RE.match(ref)
                full = ref if (m and m.group(1)) else chapter + "-" + ref
                m = fl.LABEL_RE.match(full)
                if full in got or full == label or not m:
                    continue
                if m.group(2) not in REF_KINDS:
                    if full not in missing:
                        missing.append(full)
                    continue
                st = fl.tag_statement(text_repo, full)
                if st is None:
                    if full not in missing:
                        missing.append(full)
                    continue
                got[full] = st[1]
                nxt.append(st[1])
        frontier = nxt
    items = list(got.items())
    return items[:MAX_REFS], missing + [k for k, _ in items[MAX_REFS:]]


ITALIC_RE = re.compile(r"\{\\it\s+([^{}]+)\}")
LEAD_WORDS = ("has", "have", "is", "are", "be", "a", "an", "the", "of", "called", "said", "to")
MAX_TERMS = 4
MAX_SECTIONS_BACK = 3


def _norm(s: str) -> str:
    return " ".join(re.sub(r"[$\\{}]", " ", s).lower().split())


def glossary(text_repo: str, label: str, tex: str, shown: str):
    """The Stacks Project defines many terms in running text, in italics, with no label to
    refer to: "We say I {\\it has property (I)} if ...". When the tag uses such a term (two
    words or more, so that everyday words are left out), return the paragraph that defines it,
    taking the nearest definition before the tag in its chapter. `shown` is text already in the
    packet; a paragraph already there is not repeated."""
    m = fl.LABEL_RE.match(label)
    chapter, kind, name = m.groups()
    full = fl._TEX_CACHE.get(chapter) or fl.git_show(text_repo, fl.TEXT_COMMIT, chapter + ".tex")
    here = full.find("\\label{%s-%s}" % (kind, name))
    statement = _norm(tex)
    best: dict[str, int] = {}
    for it in ITALIC_RE.finditer(full, 0, here if here > 0 else len(full)):
        words = _norm(it.group(1)).split()
        while words and words[0] in LEAD_WORDS:
            words = words[1:]
        term = " ".join(words)
        if len(words) >= 2 and len(term) >= 8 and term in statement:
            best[term] = it.start()  # later occurrences overwrite: nearest before the tag
    out = []
    for term, pos in sorted(best.items(), key=lambda kv: -kv[1])[:MAX_TERMS]:
        # A term defined many sections earlier is background ("prime ideal", "R-module"); one
        # defined close by is the chapter's own working vocabulary and is what a reader lacks.
        if here > 0 and full.count("\\section{", pos, here) > MAX_SECTIONS_BACK:
            continue
        a = full.rfind("\n\n", 0, pos)
        b = full.find("\n\n", pos)
        para = full[a + 2:b if b > 0 else len(full)].strip()
        para = re.sub(r"^\\medskip\\noindent\s*", "", para)
        lines = para.split("\n")
        if len(lines) > 40:
            para = "\n".join(lines[:40]) + "\n% (truncated)"
        if para and para not in shown and all(para != p for _, p in out):
            out.append((term, para))
    return out


def build_packet(pid: str, tag: str, lib: Library, text_repo: str, tags: dict[str, str],
                 plant: dict | None = None, drawn: tuple[str, str] | None = None,
                 instruction: str | None = None):
    """Returns (packet text, report). `drawn` is (path, short name) of the declaration a plant
    alters."""
    shown_tag = (plant or {}).get("statement_tag") or tag
    label = tags[shown_tag]
    stmt = fl.tag_statement(text_repo, label)
    if stmt is None:
        raise ValueError("no statement could be extracted for tag %s (%s)" % (shown_tag, label))
    kind, tex = stmt
    refs, refs_missing = references(text_repo, label, tex)
    rows = sorted(lib.tags.get(tag, []), key=lambda r: (r["path"], r["name"]))
    blocks, seeds, skip, altered = [], [], set(), False
    # A plant may also name declarations directly: `alter` maps a full name to replacement
    # text, `drop` lists full names to leave out (a clause then stated by no declaration).
    alter = dict((plant or {}).get("alter") or {})
    drop = set((plant or {}).get("drop") or [])
    names_shown, applied = [], []
    for r in rows[:MAX_CARRIERS]:
        f = lib.file(r["path"])
        d = next((x for x in f["decls"] if x["full"] == r["name"]
                  and any(t == tag for t, _ in fl.stacks_tags(x["attrs"]))), None)
        if d is None:
            continue
        if r["name"] in drop:
            applied.append("drop " + r["name"])
            continue
        ns, ctx = scope_at(f["src"], d["attr_start"])
        body = shown(f["src"], d)
        if r["name"] in alter:
            body = alter[r["name"]]
            applied.append("alter " + r["name"])
        names_shown.append(r["name"])
        if plant and plant.get("signature") and drawn and r["path"] == drawn[0] \
                and d["name"] == drawn[1]:
            body, altered = plant["signature"], True
        attr = '@[stacks %s "%s"]' % (shown_tag, r["part"]) if r["part"] else \
            "@[stacks %s]" % shown_tag
        context = "\n".join(["namespace " + n for n in ns] + ctx)
        blocks.append((context, attr + "\n" + body))
        # variables in scope are bound names too, and they carry types that use definitions
        seeds.append((body + "\n" + "\n".join(c for c in ctx if c.startswith("variable")),
                      ns, opened(ctx), r["path"]))
        skip.add(r["name"])
    # Tags registered on declarations that live outside the tagged files, usually in Mathlib.
    reg_unresolved = []
    for r in lib.added.get(tag, []):
        if r["name"] in drop:
            applied.append("drop " + r["name"])
            continue
        hit = find_external(lib.mathlib, MATHLIB_COMMIT, r["name"]) if lib.mathlib else None
        where = "Mathlib"
        if hit is None:
            hit = find_external(lib.repo, fl.LEAN_COMMIT, r["name"])
            where = "library"
        if hit is None:
            reg_unresolved.append(r)
            continue
        body, ns, ctx, where_path = hit
        if r["name"] in alter:
            body = alter[r["name"]]
            applied.append("alter " + r["name"])
        names_shown.append(r["name"])
        attr = 'add_to_stacks %s %s%s' % (shown_tag, r["name"],
                                          ' "%s"' % r["part"] if r["part"] else "")
        context = "\n".join(["namespace " + n for n in ns] + ctx)
        blocks.append((context, "-- registered with: " + attr + "\n" + body))
        if where == "library":
            seeds.append((body, ns, opened(ctx), where_path))
    defs, defs_dropped = definition_closure(seeds, skip, lib)
    parts = ["# Packet %s" % pid, "", "## Question", "", instruction or INSTRUCTION, "",
             "The proofs are machine-checked and are not in question. Proofs, comments and "
             "docstrings have been removed.", "",
             "## Stacks Project statement (tag %s)" % shown_tag, "", "```tex", tex, "```", ""]
    if refs:
        parts += ["### Statements it refers to", ""]
        for name, body in refs:
            parts += ["`%s`:" % name, "", "```tex", body, "```", ""]
    if refs_missing:
        parts += ["Referred to but not shown: " + ", ".join("`%s`" % m for m in refs_missing)
                  + ".", ""]
    terms = glossary(text_repo, label, tex, tex + "".join(b for _, b in refs))
    if terms:
        parts += ["### Terms it uses, as the same chapter defines them", ""]
        for term, para in terms:
            parts += ["\"%s\":" % term, "", "```tex", para, "```", ""]
    parts += ["Statements from the Stacks Project, GNU Free Documentation License.", "",
              "## Lean declarations carrying tag %s (%d)" % (shown_tag, len(blocks)), ""]
    last_ctx = None
    for n, (context, body) in enumerate(blocks, 1):
        parts += ["### Declaration %d" % n, ""]
        if context != last_ctx:
            parts += ["In scope:", "", "```lean", context or "-- nothing", "```", ""]
            last_ctx = context
        else:
            parts += ["In scope: the same as for the previous declaration.", ""]
        parts += ["```lean", body, "```", ""]
    if len(rows) > MAX_CARRIERS:
        parts += ["%d further declarations carry this tag and are not shown."
                  % (len(rows) - MAX_CARRIERS), ""]
    reg = lib.added.get(tag, [])
    if reg_unresolved:
        parts += ["### Registered elsewhere, statement not found", "",
                  "The tag is also registered on these declarations. Their statements could "
                  "not be located and are not in this packet.", ""]
        parts += ["- `%s`%s" % (r["name"], ' ("%s")' % r["part"] if r["part"] else "")
                  for r in reg_unresolved] + [""]
    parts += ["## Project definitions the declarations use", ""]
    if defs:
        parts += ["Found anywhere in the library, followed three levels deep. \"Possible\" means "
                  "the short name is reached through an `open`, so a Mathlib declaration of the "
                  "same name may be the one meant. \"Matched by name after a dot\" means the "
                  "name is used as `x.name`, and this is a project definition with that name; "
                  "which one Lean picks depends on the type of `x`.", ""]
        for r in defs:
            note = {"certain": "", "possible": "  (possible match)",
                    "field": "  (matched by name after a dot)"}[r["how"]]
            head = "-- %s%s\n" % (r["full"], note)
            if r["binders"]:
                head += "-- in scope where it is defined:\n" + "\n".join(r["binders"]) + "\n"
            parts += ["```lean", head + r["text"], "```", ""]
        if defs_dropped:
            parts += ["%d further project definitions are used and not shown." % defs_dropped, ""]
    else:
        parts += ["None found in the library.", ""]
    parts += ["Any identifier not defined above is Mathlib's or Lean's.", ""]
    packet = re.sub(r"Stacks(?:Core|Frontier)\.", "Stacks.", "\n".join(parts))
    report = {
        "id": pid, "tag": tag, "shown_tag": shown_tag, "tag_kind": kind,
        "carriers_in_library": len(rows), "carriers_shown": len(blocks),
        "carrier_tiers": sorted({r["tier"] for r in rows}),
        "carrier_kinds": dict(collections.Counter(r["kind"] for r in rows)),
        "carrier_files": len({r["path"] for r in rows}),
        "parts_declared": sum(1 for r in rows if r["part"]),
        "mathlib_registrations": len(reg),
        "registrations_not_found": [r["name"] for r in reg_unresolved],
        "refs_shown": len(refs), "terms_defined": [t for t, _ in terms],
        "refs_not_shown": refs_missing, "defs_certain": sum(1 for r in defs
                                                             if r["how"] == "certain"),
        "defs_possible": sum(1 for r in defs if r["how"] != "certain"),
        "defs_dropped": defs_dropped, "plant_applied": bool(plant),
        "declarations_shown": names_shown, "plant_actions": applied,
        "plant_actions_not_applied": sorted((set(alter) | drop)
                                            - {a.split(" ", 1)[1] for a in applied}),
        "plant_signature_placed": altered if plant and plant.get("signature") else None,
        "lines": packet.count("\n") + 1,
        "tier_words_left": sorted(set(TIER_WORDS.findall(packet))),
    }
    return packet, report


def main() -> None:
    lean_repo, text_repo, index_dir, cr, cp = sys.argv[1:6]
    base = os.path.join(cr, "packets", "fidelity-v1")
    with open(os.path.join(base, "manifest.json"), encoding="utf-8") as f:
        manifest = json.load(f)
    lib = Library(lean_repo, index_dir, sys.argv[6] if len(sys.argv) > 6 else None)
    tags = fl.load_tags(text_repo)
    reports = []
    for p in manifest["packets"]:
        plant = None
        pf = os.path.join(base, "plants", p["id"] + ".json")
        if os.path.exists(pf):
            with open(pf, encoding="utf-8") as f:
                plant = json.load(f)
        drawn = (p.get("path"), p.get("decl"))
        instruction = INSTRUCTION_EACH if manifest.get("question") == "each" else None
        try:
            packet, report = build_packet(p["id"], p["tag"], lib, text_repo, tags, plant, drawn,
                                          instruction)
        except ValueError as e:
            print(p["id"], "SKIPPED:", e)
            continue
        report["role"] = p.get("role", "")
        if report["role"].startswith("plant-base"):
            os.makedirs(os.path.join(base, "bases"), exist_ok=True)
            plain, _ = build_packet(p["id"], p["tag"], lib, text_repo, tags)
            with open(os.path.join(base, "bases", p["id"] + ".md"), "w", encoding="utf-8",
                      newline="\n") as f:
                f.write("<!-- Coordinator only: the unaltered base of a plant. -->\n" + plain)
        os.makedirs(os.path.join(cp, p["id"]), exist_ok=True)
        with open(os.path.join(cp, p["id"], "packet.md"), "w", encoding="utf-8",
                  newline="\n") as f:
            f.write(packet)
        reports.append(report)
    with open(os.path.join(base, "build-report.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(reports, f, indent=1, ensure_ascii=False)
        f.write("\n")
    for r in reports:
        print(r["id"], r["role"], "carriers", r["carriers_in_library"], r["carrier_tiers"],
              "files", r["carrier_files"], "parts", r["parts_declared"],
              "mathlib", r["mathlib_registrations"], "refs", r["refs_shown"],
              "+%d" % len(r["refs_not_shown"]), "defs", r["defs_certain"], "+",
              r["defs_possible"], "dropped", r["defs_dropped"], "lines", r["lines"],
              "plant", r["plant_signature_placed"], "leak", r["tier_words_left"])


if __name__ == "__main__":
    main()
<<<<< END file cr/scripts/fidelity_build.py >>>>>

<<<<< BEGIN file cr/scripts/fidelity_review.py >>>>>
"""Run one blind review: one prompt, one model, one fresh isolated session.

Usage: python fidelity_review.py <arm> <prompt-file> <out-dir> <label> [--raw-prompt]
           [--effort=low|medium|high|...] [--timeout=<seconds>]

<arm> is `claude` or `astra`. The prompt file is normally a packet.md; a one-line frame is put
in front of it. With --raw-prompt the file is sent as it is (used for the isolation probe).

The session runs in a new empty folder, with user configuration, memory, connectors, skills and
tools off as far as each runner allows, and nothing persisted. Everything the runner printed is
kept, with a meta file that records the command, the runner-reported model, tool activity and
whether the folder was still empty afterwards. The script never reads the answer for meaning.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile

FRAME = ("Answer the question in the packet below. Do not use tools or run commands; "
         "everything you are given is in the packet.\n\n")
EFFORT = "high"
MODELS = {"claude": "claude-mythos-5-2", "astra": "gpt-6.2-astra"}
CODEX_OFF = ["memories", "shell_tool", "apps", "plugins", "hooks", "skill_search", "tool_suggest",
             "browser_use", "browser_use_external", "computer_use", "image_generation",
             "view_image", "multi_agent", "goals", "sleep_tool"]
CODEX_CONFIG = ['web_search="disabled"', "project_doc_max_bytes=0", "agents.enabled=false"]
# Codex reads a global AGENTS.md from its home folder and has no switch to skip it, so the
# Astra arm runs from a dedicated home that holds a login and nothing else. The user logs in to
# it once; this script never creates it and never touches credentials.
CODEX_BLIND_HOME = os.environ.get("FIDELITY_CODEX_HOME") or os.path.join(
    os.path.expanduser("~"), ".codex-blind")
CODEX_HOME_FORBIDDEN = ("agents.md", "agents.override.md", "config.toml", "memories", "skills",
                        "prompts", "rules", "plugins")


def blind_home_state() -> tuple[list[str], list[str]]:
    """(names in the dedicated home, the ones that could reach a reviewer)."""
    names = sorted(os.listdir(CODEX_BLIND_HOME))
    bad = [n for n in names if n.lower() in CODEX_HOME_FORBIDDEN or n.lower().endswith(".md")]
    # Codex unpacks its own bundled skills into skills/.system on first run. That is the
    # vendor's default, not the user's content; anything else under skills/ is flagged.
    if "skills" in bad and os.listdir(os.path.join(CODEX_BLIND_HOME, "skills")) == [".system"]:
        bad.remove("skills")
    return names, bad


BOOKKEEPING = {"_sqlx_migrations", "consolidation_progress", "backfill_state", "thread_sections"}


def blind_home_rows() -> dict:
    """Non-empty tables in the home's state databases, as counts. Contents are never read.
    A table outside BOOKKEEPING that gains rows means state is carrying over between runs."""
    out = {}
    for name in sorted(os.listdir(CODEX_BLIND_HOME)):
        if not name.endswith(".sqlite"):
            continue
        uri = "file:" + os.path.join(CODEX_BLIND_HOME, name).replace("\\", "/") + "?mode=ro"
        try:
            con = sqlite3.connect(uri, uri=True, timeout=5)
            tables = [r[0] for r in con.execute(
                "select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
            for t in tables:
                n = con.execute('select count(*) from "%s"' % t).fetchone()[0]
                if n and t not in BOOKKEEPING:
                    out["%s:%s" % (name, t)] = n
            con.close()
        except sqlite3.Error as e:
            out[name] = "unreadable: %s" % e
    return out


def check_blind_home() -> list[str]:
    """Stops the run before it starts if the dedicated home is missing a login or is not bare."""
    if not os.path.isfile(os.path.join(CODEX_BLIND_HOME, "auth.json")):
        sys.exit("Astra arm: %s has no login. Run `codex login` with CODEX_HOME set to it."
                 % CODEX_BLIND_HOME)
    names, bad = blind_home_state()
    if bad:
        sys.exit("Astra arm: %s holds %s. Remove them before a blind run."
                 % (CODEX_BLIND_HOME, bad))
    return names


def command(arm: str, iso: str, last: str) -> list[str]:
    if arm == "claude":
        return [shutil.which("claude"), "-p", "--model", MODELS[arm], "--effort", EFFORT,
                "--safe-mode", "--tools", "", "--strict-mcp-config", "--disable-slash-commands",
                "--no-session-persistence", "--output-format", "stream-json", "--verbose"]
    cmd = [shutil.which("codex"), "exec", "-m", MODELS[arm],
           "-c", 'model_reasoning_effort="%s"' % EFFORT,
           "--ignore-user-config", "--ignore-rules", "--ephemeral", "-s", "read-only",
           "--skip-git-repo-check", "--color", "never"]
    for feat in CODEX_OFF:
        cmd += ["--disable", feat]
    for override in CODEX_CONFIG:
        cmd += ["-c", override]
    return cmd + ["--json", "-o", last, "-C", iso, "-"]


def digest(arm: str, stdout: str) -> dict:
    """Runner-reported facts from the event stream. No interpretation of the answer."""
    info = {"model_reported": [], "tools_offered": None, "tool_events": [], "mcp_servers": None,
            "session_id": None, "usage": None, "answer": None, "event_types": {}}
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        t = ev.get("type", "?")
        if arm == "claude":
            key = t + ("/" + ev["subtype"] if ev.get("subtype") else "")
            info["event_types"][key] = info["event_types"].get(key, 0) + 1
            if t == "system" and ev.get("subtype") == "init":
                info["model_reported"].append(ev.get("model"))
                info["tools_offered"] = ev.get("tools")
                info["mcp_servers"] = ev.get("mcp_servers")
                info["session_id"] = ev.get("session_id")
                info["init_extra"] = {k: ev.get(k) for k in
                                      ("cwd", "permissionMode", "slash_commands", "agents",
                                       "skills", "plugins", "memory_paths", "output_style")
                                      if k in ev}
            if t == "assistant":
                msg = ev.get("message", {})
                if msg.get("model"):
                    info["model_reported"].append(msg["model"])
                for c in msg.get("content", []):
                    if c.get("type") in ("tool_use", "server_tool_use"):
                        info["tool_events"].append(c.get("name"))
            if t == "result":
                info["answer"] = ev.get("result")
                info["usage"] = {"usage": ev.get("usage"), "modelUsage": ev.get("modelUsage"),
                                 "cost_usd": ev.get("total_cost_usd"),
                                 "num_turns": ev.get("num_turns"),
                                 "duration_ms": ev.get("duration_ms")}
        else:
            item = ev.get("item") or {}
            key = t + ("/" + item["type"] if item.get("type") else "")
            info["event_types"][key] = info["event_types"].get(key, 0) + 1
            if t == "thread.started":
                info["session_id"] = ev.get("thread_id")
            if item.get("type") and item["type"] not in ("agent_message", "reasoning"):
                info["tool_events"].append(item["type"])
            if t == "item.completed" and item.get("type") == "agent_message":
                info["answer"] = item.get("text")
            if t == "turn.completed":
                info["usage"] = ev.get("usage")
            for k in ("model", "model_slug"):
                if ev.get(k):
                    info["model_reported"].append(ev[k])
    info["model_reported"] = sorted(set(m for m in info["model_reported"] if m))
    return info


def main() -> None:
    global EFFORT
    arm, prompt_file, out_dir, label = sys.argv[1:5]
    raw_prompt = "--raw-prompt" in sys.argv[5:]
    for a in sys.argv[5:]:
        if a.startswith("--effort="):  # a rung of the effort ladder; the default is high
            EFFORT = a.split("=", 1)[1]
    text = open(prompt_file, encoding="utf-8").read()
    prompt = text if raw_prompt else FRAME + text
    out_dir = os.path.abspath(out_dir)  # the runner's working folder is elsewhere
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.join(out_dir, "%s-%s" % (label, arm))
    iso = tempfile.mkdtemp(prefix="fr-")
    last = stem + ".last.txt"
    cmd = command(arm, iso, last)
    # A session launched from inside another Claude session inherits variables that tie it to
    # the parent (session ids, a messaging socket, the user's email). Drop them all.
    env = {k: v for k, v in os.environ.items()
           if not k.upper().startswith(("CLAUDE", "ANTHROPIC_"))}
    home_before = rows_before = None
    if arm == "astra":
        home_before = check_blind_home()
        rows_before = blind_home_rows()
        env["CODEX_HOME"] = CODEX_BLIND_HOME
    started = dt.datetime.now(dt.timezone.utc)
    limit = 900
    for a in sys.argv[5:]:
        if a.startswith("--timeout="):
            limit = int(a.split("=", 1)[1])
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, cwd=iso, env=env)
    timed_out = False
    try:
        out_b, err_b = proc.communicate(prompt.encode("utf-8"), timeout=limit)
    except subprocess.TimeoutExpired:
        timed_out = True
        # the runner is a shim that starts children; end the whole tree we started
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        out_b, err_b = proc.communicate()
    ended = dt.datetime.now(dt.timezone.utc)
    stdout = out_b.decode("utf-8", "replace")
    stderr = err_b.decode("utf-8", "replace")
    with open(stem + ".stdout.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(stdout)
    with open(stem + ".stderr.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(stderr)
    info = digest(arm, stdout)
    if arm == "astra":
        for ln in stderr.splitlines() + stdout.splitlines():
            if ln.startswith("model:"):
                info["model_reported"] = sorted(set(info["model_reported"] + [ln[6:].strip()]))
        if info["answer"] is None and os.path.exists(last):
            info["answer"] = open(last, encoding="utf-8").read()
    left = os.listdir(iso)
    answer = info.pop("answer")
    with open(stem + ".answer.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(answer or "")
    meta = {
        "label": label, "arm": arm, "model_requested": MODELS[arm], "effort_requested": EFFORT,
        "command": [os.path.basename(cmd[0])] + cmd[1:], "prompt_file": prompt_file,
        "prompt_chars": len(prompt), "frame_added": not raw_prompt,
        "started_utc": started.isoformat(timespec="seconds"),
        "seconds": round((ended - started).total_seconds(), 1), "exit_code": proc.returncode,
        "timed_out": timed_out, "timeout_seconds": limit,
        "codex_home": CODEX_BLIND_HOME if arm == "astra" else None,
        "codex_home_names_before": home_before,
        "codex_home_state_rows_before": rows_before,
        "codex_home_state_rows_after": blind_home_rows() if arm == "astra" else None,
        "codex_home_after": dict(zip(("names", "flagged"), blind_home_state()))
        if arm == "astra" else None,
        "isolated_folder_left_behind": left, "answer_chars": len(answer or ""),
        "env_vars_removed": sorted(k for k in os.environ if k not in env), **info,
    }
    with open(stem + ".meta.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
        f.write("\n")
    shutil.rmtree(iso, ignore_errors=True)
    print(label, arm, "exit", proc.returncode, "seconds", meta["seconds"],
          "model", meta["model_reported"], "tool_events", meta["tool_events"],
          "answer_chars", meta["answer_chars"], "left", left)


if __name__ == "__main__":
    main()
<<<<< END file cr/scripts/fidelity_review.py >>>>>


# Section 4. Lean source at the pinned commit

For each tag: every declaration that carries it, with its docstring, attribute and statement. Proofs are cut. This is what the supervisor read; the blind reviewers did not see docstrings or paths.

<<<<< BEGIN source, tag 0D01 >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/Quot/HilbertFunctorAlgebraicSpace.lean | theorem AlgebraicGeometry.Space.exists_hilbertPresheafModel_isAlgebraicSpace | part: None
/-- **Stacks 0D01.** For a morphism `f : X ⟶ B` of algebraic spaces over `S` which is of finite
presentation and separated, the Hilbert functor `Hilb_{X/B}` of Stacks 0CZY is an algebraic space
locally of finite presentation over `B`: there is a model of the Hilbert presheaf in the universe
of the site which is an algebraic space and whose canonical morphism to `B` is locally of finite
presentation.

This is the source's deduction from Stacks 0D00 and Stacks 09TU, both of which are carried as
hypotheses because neither is in the library. Stacks 09TU is `N` together with `halg` and `hlfp`:
a model of the Quot presheaf of a situation on `f` which is an algebraic space whose morphism to
`B` is locally of finite presentation. Stacks 0D00 is `e` together with `he`: an isomorphism of
the Hilbert presheaf with that Quot presheaf, compatible with the two canonical morphisms to `B`.
The source's standing hypotheses that `f` be of finite presentation and separated are recorded as
`_hfp` and `_hsep`; the deduction itself does not consume them, since they enter through
Stacks 09TU, which is carried. The content delivered is the transport: the Quot model is already a
model of the Hilbert presheaf through `e`, and its morphism to `B` is the Hilbert one by
`AlgebraicGeometry.Space.HilbertPresheafModel.toBase_eq_of_iso`. -/
@[stacks 0D01]
theorem exists_hilbertPresheafModel_isAlgebraicSpace {X : AlgebraicSpaces B S hS}
    (D : QuotSituation B S hS) (f : X ⟶ D.Y)
    (_hfp : IsFinitePresentation B S hS f.hom) (_hsep : IsSeparated B S hS f.hom)
    (N : QuotSitePresheafModel D) (halg : IsAlgebraicSpace B S hS N.presheaf)
    (hlfp : IsLocallyOfFinitePresentation B S hS N.toBase)
    (e : hilbertPresheaf f ≅ D.quotSitePresheaf)
    (he : e.hom ≫ D.quotSitePresheafToBase = hilbertPresheafToBase f) :
    ∃ M : HilbertPresheafModel f,
      IsAlgebraicSpace B S hS M.presheaf ∧
        IsLocallyOfFinitePresentation B S hS M.toBase 
====================================================================================================
StacksFrontier/AlgebraicGeometry/Quot/HilbertFunctorAlgebraicSpaceOfSeparated.lean | theorem AlgebraicGeometry.Space.exists_hilbertPresheafModel_isAlgebraicSpace_of_isSeparated | part: None
/-- Let `S` be a scheme and `f : X ⟶ Y` a morphism of algebraic spaces over `S`. If `f` is of
finite presentation and separated, then the Hilbert functor `Hilb_{X/Y}` of Stacks 0CZY is an
algebraic space locally of finite presentation over `Y`: it has a model in the universe of the
site which is an algebraic space whose canonical morphism to `Y` is locally of finite
presentation. -/
@[stacks 0D01]
theorem exists_hilbertPresheafModel_isAlgebraicSpace_of_isSeparated
    {X Y : AlgebraicSpaces B S hS} (f : X ⟶ Y)
    (hfp : IsFinitePresentation B S hS f.hom) (hsep : IsSeparated B S hS f.hom) :
    ∃ M : HilbertPresheafModel f,
      IsAlgebraicSpace B S hS M.presheaf ∧ IsLocallyOfFinitePresentation B S hS M.toBase
<<<<< END source, tag 0D01 >>>>>

<<<<< BEGIN source, tag 0GA1 >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/LocalCohomology/BitUniformityII/TorAnnihilationBlowup.lean | theorem Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow_blowup | part: None
/-- **Stacks Project, Tag 0GA1.** Let `A` be a Noetherian ring and let `I = (g 0, …, g (t-1))` be
an ideal of `A` generated by at most `t` elements, as in the Situation of [Stacks, Tag 0G9W].
There is an integer `m`, depending only on `A` and `I`, such that for *every* `A`-module `M` the
modules `Tor_i^A(M, A/I^q)` are annihilated by `I^m` for all `i > t` and all `q ≥ 0`.

Nothing is assumed. The spectral sequence the source's proof runs on is produced by
`Stacks.Blowup.exists_hypercohomologySpectralSequence_abutsTo_tor_idealPow` on the blowup of
`Spec A` in `I`, and the step from it to the filtration of `Tor_i^A(M, Iᑫ)` that
`Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow` asks for is
`Stacks.LocalCohomology.UniformityII`
`.exists_pow_le_annihilator_tor_quotient_pow_of_abutsTo_restrictScalars`. -/
@[stacks 0GA1]
theorem exists_pow_le_annihilator_tor_quotient_pow_blowup [IsNoetherianRing A] {I : Ideal A}
    {t : ℕ} (g : Fin t → A) (hg : I = Ideal.span (Set.range g)) :
    ∃ m : ℕ, ∀ (M : ModuleCat.{u} A) (i q : ℕ), t < i →
      I ^ m ≤ Module.annihilator A
        (((Tor' (ModuleCat.{u} A) i).obj M).obj (ModuleCat.of A (A ⧸ I ^ q))) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/LocalCohomology/BitUniformityII/UniformTorAnnihilation.lean | theorem Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow | part: None
/-- **Stacks Project, Tag 0GA1.** Let `A` be a Noetherian ring and let `I = (g 0, …, g (t-1))` be
an ideal of `A` generated by at most `t` elements, as in the Situation of [Stacks, Tag 0G9W].
There is an integer `m`, depending only on `A` and `I`, such that for *every* `A`-module `M` the
modules `Tor_i^A(M, A/I^q)` are annihilated by `I^m` for all `i > t` and all `q ≥ 0`.

The hypothesis `hfilt` is the geometric input of the source's proof, which is not formalized
here: for all `i ≥ t` and all `q ≥ q₀`, the module `Tor_i^A(M, I^q)` carries a filtration
`⊤ = F 0, …, F d = ⊥` in `d` steps whose graded pieces are annihilated by `Iᶜ`. The source
produces it from the hypercohomology spectral sequence [Stacks, Tag 0G9Q] of
`Lp^*M̃(q)` on the blowup `p : X ⟶ Spec A` of `Spec A` in `I`, with `q₀ = q(A, I)`, with `d = t`
by the vanishing [Stacks, Tag 071L] for the cover of `X` by the `t` affine charts, and with
`c = c(A, I)` the exponent of [Stacks, Tag 0GA0]; the identification of the abutment with
`Tor_i^A(M, I^q)` is [Stacks, Tag 0G9Z].

Given `hfilt`, the exponent `m = max (d * c) q₀ + 1` works: above the threshold the filtration
gives `I^{dc} • Tor_i^A(M, I^q) = 0` for `i ≥ t`, which the sequence `0 → I^q → A → A/I^q → 0`
shifts to `A/I^q` for `i > t`, and for the remaining `q ≤ m` already `I^m ≤ I^q` annihilates
`A/I^q` and hence `Tor_i^A(M, A/I^q)`. -/
@[stacks 0GA1]
theorem exists_pow_le_annihilator_tor_quotient_pow [IsNoetherianRing A] {I : Ideal A} {t : ℕ}
    (g : Fin t → A) (hg : I = Ideal.span (Set.range g)) (q₀ d c : ℕ)
    (hfilt : ∀ (M : ModuleCat.{u} A) (i q : ℕ), t ≤ i → q₀ ≤ q →
      ∃ F : ℕ → Submodule A
          (((Tor' (ModuleCat.{u} A) i).obj M).obj (ModuleCat.of A ↥(I ^ q))),
        F 0 = ⊤ ∧ F d = ⊥ ∧ ∀ k, I ^ c • F k ≤ F (k + 1)) :
    ∃ m : ℕ, ∀ (M : ModuleCat.{u} A) (i q : ℕ), t < i →
      I ^ m ≤ Module.annihilator A
        (((Tor' (ModuleCat.{u} A) i).obj M).obj (ModuleCat.of A (A ⧸ I ^ q))) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/LocalCohomology/BitUniformityII/UniformTorAnnihilation.lean | theorem Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow_of_card_le_one | part: for an ideal generated by at most one element
/-- **Stacks Project, Tag 0GA1 for an ideal generated by at most one element.** Let `A` be a
Noetherian ring and let `I = (g 0, …, g (t-1))` be an ideal generated by at most `t ≤ 1` elements.
There is an integer `m`, depending only on `A` and `I`, such that for *every* `A`-module `M` the
modules `Tor_i^A(M, A/I^q)` are annihilated by `I^m` for all `i > t` and all `q ≥ 0`. Nothing is
assumed: the geometric input of `exists_pow_le_annihilator_tor_quotient_pow` is not needed here.

For `t = 1` and `I = (a)` take `m = q₀`, an index at which the ascending chain of annihilators
`ann(a) ⊆ ann(a²) ⊆ ⋯` stabilizes. For `q ≤ q₀` already `I^{q₀} ≤ I^q` annihilates `A/I^q`. For
`q > q₀` the ideal `I^q = (a^q)` is the cyclic module `A ⧸ ann(a^q)` with `ann(a^q) = ann(a^{q₀})`
annihilated by `a^{q₀}`, so one dimension shift gives `a^{q₀} · Tor_i^A(M, I^q) = 0` for `i ≥ 1`
and a second, along `0 → I^q → A → A/I^q → 0`, gives the claim for `i > 1`. The case `t = 0`,
where `I = 0`, is the degenerate case of `exists_pow_le_annihilator_tor_quotient_pow`. -/
@[stacks 0GA1 "for an ideal generated by at most one element"]
theorem exists_pow_le_annihilator_tor_quotient_pow_of_card_le_one [IsNoetherianRing A]
    {I : Ideal A} {t : ℕ} (g : Fin t → A) (hg : I = Ideal.span (Set.range g)) (ht : t ≤ 1) :
    ∃ m : ℕ, ∀ (M : ModuleCat.{u} A) (i q : ℕ), t < i →
      I ^ m ≤ Module.annihilator A
        (((Tor' (ModuleCat.{u} A) i).obj M).obj (ModuleCat.of A (A ⧸ I ^ q)))
<<<<< END source, tag 0GA1 >>>>>

<<<<< BEGIN source, tag 072E >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/Stacks/Sheaves/Cech/ModulePushforwardSpectralSequence.lean | theorem Stacks.RelativeCech.nonempty_modulePushforwardSpectralSequenceData | part: None
/-- **Stacks 072E.** Let `f : 𝒰 ⥤ 𝒳` and `g : 𝒳 ⥤ 𝒴` be `1`-morphisms of categories fibred in
groupoids over the big fppf site of `S`, with `f` faithful, with equalizers in `𝒰` and with the
image of `f` covering `𝒳` locally for the topology `τ`. For a sheaf of `𝒪_𝒳`-modules `𝓕` on
`𝒳_τ` there is a first-quadrant spectral sequence of sheaves of `𝒪_𝒴`-modules on `𝒴_τ` with
first page `E₁^{i,j} = Rʲ(g ∘ fᵢ)_* fᵢ⁻¹𝓕` abutting to `Rⁱ⁺ʲ g_* 𝓕`, all higher direct images
being computed in the `τ`-topology. -/
@[stacks 072E]
public theorem nonempty_modulePushforwardSpectralSequenceData
    [f.Faithful] [HasEqualizers 𝒰]
    (hcover : ∀ x : 𝒳, ∃ R : Presieve x,
      Sieve.generate R ∈ AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ x ∧
        ∀ ⦃y : 𝒳⦄ (k : y ⟶ x), R k → ∃ z : 𝒰, Nonempty (y ≅ f.obj z))
    (𝓕 : SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (moduleRingSheaf B S hS q hq τ)) :
    Nonempty (ModulePushforwardSpectralSequenceData.{u, v₁, v₂, v₃, w₁, w₂, w₃, a}
      B S hS p q r f g τ hp hq hr hf hg 𝓕) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/Stacks/Sheaves/Cech/RelativeSpectralSequence/Modules.lean | theorem Stacks.RelativeCech.exists_modulePushforwardSpectralSequenceData | part: None
/-- Let `f : 𝒰 ⥤ 𝒳` and `g : 𝒳 ⥤ 𝒴` be `1`-morphisms of categories fibred in groupoids over the
big fppf site of `S`, with `f` faithful, with equalizers in `𝒰` and with the image of `f` covering
`𝒳` locally for the topology `τ`. For a sheaf of `𝒪_𝒳`-modules `𝓕` on `𝒳_τ` there is a
first-quadrant spectral sequence of sheaves of `𝒪_𝒴`-modules on `𝒴_τ` with first page
`E₁^{i,j} = Rʲ(g ∘ fᵢ)_* fᵢ⁻¹𝓕` abutting to `Rⁱ⁺ʲ g_* 𝓕`, all higher direct images being computed
in the `τ`-topology. -/
@[stacks 072E]
public theorem exists_modulePushforwardSpectralSequenceData
    [f.Faithful] [HasEqualizers 𝒰]
    (hcover : ∀ x : 𝒳, ∃ R : Presieve x,
      Sieve.generate R ∈ AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ x ∧
        ∀ ⦃y : 𝒳⦄ (k : y ⟶ x), R k → ∃ z : 𝒰, Nonempty (y ≅ f.obj z))
    (hRightAdjoint : ∀ n : ℕ, (PresheafOfModules.pushforward.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}
      (AlgebraicGeometry.Stack.ringStructureSheafCoreHom B S hS
        (Tuple.projection q f n ⋙ q) q (Tuple.projection q f n) (B.baseTopology τ)
        (tupleProjection_comp_isFiberedInGroupoids B S hS p q f hp hq hf n) hq rfl
        (B.baseTopology_le_topology τ)).hom).IsRightAdjoint)
    [∀ (n : ℕ) (G : (Tuple q f n)ᵒᵖ ⥤ AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}),
      (Tuple.projection q f n).op.HasPointwiseLeftKanExtension G]
    [HasSheafify (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ)
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [(AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ).WEqualsLocallyBijective
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [HasSheafify (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS r τ)
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [(AlgebraicGeometry.BigFppfOver.associatedTopology B S hS r τ).WEqualsLocallyBijective
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [∀ n : ℕ, HasSheafify (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS
      (Tuple.projection q f n ⋙ q) τ) AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [∀ n : ℕ, (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS
      (Tuple.projection q f n ⋙ q) τ).WEqualsLocallyBijective
        AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [∀ n : ℕ, EnoughInjectives (SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}
      (moduleRingSheaf B S hS (Tuple.projection q f n ⋙ q)
        (tupleProjection_comp_isFiberedInGroupoids B S hS p q f hp hq hf n) τ))]
    [EnoughInjectives (SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (moduleRingSheaf B S hS q hq τ))]
    (𝓕 : SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (moduleRingSheaf B S hS q hq τ)) :
    Nonempty (ModulePushforwardSpectralSequenceData.{u, v₁, v₂, v₃, w₁, w₂, w₃, a}
      B S hS p q r f g τ hp hq hr hf hg 𝓕)
<<<<< END source, tag 072E >>>>>

<<<<< BEGIN source, tag 060S >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/Spaces/LocallyProjectiveEtaleChart.lean | theorem AlgebraicGeometry.Space.isLocallyProjective_restrictToChartScheme_modulePullback | part: None
/-- **Stacks Project, Tag 060S.** The pullback of a locally projective `𝒪_Y`-module along a
morphism `f : X ⟶ Y` of algebraic spaces is locally projective.

The source's reduction: choose an étale chart `V` of `Y` surjective on points and lift it
through `f` to an étale chart `U` of `X` surjective on points together with `ψ : U ⟶ V` making
the square commute (Stacks 02X1).  Then `(f^*G)|_U` is the pullback of `G|_V` along `ψ`, so it
is locally projective by Stacks 060M, and Stacks 060Q propagates that to every chart of `X`.

See the implementation notes for the carried hypotheses: `hqcY` is Zariski quasi-coherence of the
chart restrictions of `G`, `hqcX` is quasi-coherence of `f^*G` on the small étale site of `X`,
and `hsquare` is the base-change identity `(f^*G)|_U ≅ ψ^*(G|_V)` at a commuting square of charts
of `f`. -/
@[stacks 060S]
theorem isLocallyProjective_restrictToChartScheme_modulePullback
    {X Y : AlgebraicSpaces B S hS} (f : X ⟶ Y) (G : Modules.{u, u} B S hS Y.1 Y.2)
    (hqcY : ∀ V : SmallEtale B S hS Y.1,
      (restrictToChartScheme B S hS Y.1 Y.2 G V).IsQuasicoherent)
    (hqcX : ((modulePullback B S hS f).obj G).IsQuasicoherentOnSite)
    (hsquare : ∀ (U : SmallEtale B S hS X.1) (V : SmallEtale B S hS Y.1)
        (ψ : U.1.left ⟶ V.1.left), U.1.hom ≫ f.hom = yoneda.map ψ ≫ V.1.hom →
      (restrictToChartScheme B S hS X.1 X.2 ((modulePullback B S hS f).obj G) U ≅
        (Scheme.Modules.pullback ((BigFppfOver.toScheme B S hS).map ψ)).obj
          (restrictToChartScheme B S hS Y.1 Y.2 G V)))
    (hG : ∀ V : SmallEtale B S hS Y.1,
      Scheme.Modules.IsLocallyProjective (restrictToChartScheme B S hS Y.1 Y.2 G V))
    (U : SmallEtale B S hS X.1) :
    Scheme.Modules.IsLocallyProjective
      (restrictToChartScheme B S hS X.1 X.2 ((modulePullback B S hS f).obj G) U) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/Spaces/LocallyProjectivePullbackSpaces.lean | theorem AlgebraicGeometry.Space.isLocallyProjective_restrictToChartScheme_modulePullback_of_isQuasicoherentOnSite | part: None
/-- **Stacks Project, Tag 060S.**  The inverse image of Stacks 03LU of a quasi-coherent
`𝒪_Y`-module whose chart restrictions are locally projective has locally projective chart
restrictions: local projectivity of a quasi-coherent module on an algebraic space is stable
under pullback along an arbitrary morphism of algebraic spaces.

Choose an étale chart `V` of `Y` surjective on points and lift it through `f` to an étale chart
`U₀` of `X` surjective on points with `ψ : U₀ ⟶ V` making the square commute (Stacks 02X1).
Then `(f^*G)|_{U₀}` is the pullback of `G|_V` along `ψ`, so it is locally projective by
Stacks 060M, and Stacks 060Q propagates that to every chart of `X`; quasi-coherence of `f^*G`,
which the latter step needs, is Stacks 03GA. -/
@[stacks 060S]
theorem isLocallyProjective_restrictToChartScheme_modulePullback_of_isQuasicoherentOnSite
    {X Y : AlgebraicSpaces B S hS} (f : X ⟶ Y) (G : Modules.{u, u} B S hS Y.1 Y.2)
    (hG : G.IsQuasicoherentOnSite)
    (hproj : ∀ V : SmallEtale B S hS Y.1,
      Scheme.Modules.IsLocallyProjective (restrictToChartScheme B S hS Y.1 Y.2 G V))
    (U : SmallEtale B S hS X.1) :
    Scheme.Modules.IsLocallyProjective
      (restrictToChartScheme B S hS X.1 X.2 ((modulePullback B S hS f).obj G) U)
<<<<< END source, tag 060S >>>>>

<<<<< BEGIN source, tag 06FP >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/Stacks/SmoothLocalMorphismComp.lean | theorem AlgebraicGeometry.Stack.hasPropertyOnSomeSmoothDiagram_comp | part: None
/-- **Stacks 06FP.** Let `P` be a property of morphisms of algebraic spaces over `S` which is
smooth local on the source-and-target and whose restriction to algebraic spaces is stable under
composition. Then the induced property of 1-morphisms of algebraic stacks over `S` — the
existential smooth-diagram criterion of **Stacks 06FM**, which is **Definition 06FN** — is
stable under composition.

The proof is the source's. Choose a smooth presentation `W ⟶ 𝒵`, surjective on objects, by an
algebraic space; then a diagram over `g` whose right vertical 1-morphism is that presentation,
which exists by condition (1) of Stacks 06FM — its left vertical 1-morphism is a smooth
presentation `V ⟶ 𝒴` surjective on objects; then a diagram over `f` whose right vertical
1-morphism is *that* one. The two top horizontal morphisms `U ⟶ V` and `V ⟶ W` have `P` by
condition (1), so their composite has `P` by hypothesis, and the outer square is a diagram over
`f ≫ g` whose left vertical 1-morphism is the one of the diagram over `f` — smooth and
surjective on objects — and whose right vertical 1-morphism is the presentation of `𝒵`. -/
@[stacks 06FP]
theorem hasPropertyOnSomeSmoothDiagram_comp
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u))
    (hP : Space.IsSmoothLocalOnSourceAndTarget B S hS P)
    (hcomp : ∀ {U V W : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u},
      IsAlgebraicSpace B S hS U → IsAlgebraicSpace B S hS V → IsAlgebraicSpace B S hS W →
      ∀ (p : U ⟶ V) (q : V ⟶ W), P p → P q → P (p ≫ q))
    {𝒳 𝒴 𝒵 : CatFiberedInGroupoids.{u, u, u + 1, u + 1} (BigFppfOver B S hS)}
    (h𝒳 : IsAlgebraicStack.{u, w} B S hS 𝒳.val)
    (h𝒴 : IsAlgebraicStack.{u, w} B S hS 𝒴.val)
    (h𝒵 : IsAlgebraicStack.{u, w} B S hS 𝒵.val)
    (f : 𝒳 ⟶ 𝒴) (g : 𝒴 ⟶ 𝒵)
    (hf : HasPropertyOnSomeSmoothDiagram B S hS P f)
    (hg : HasPropertyOnSomeSmoothDiagram B S hS P g) :
    HasPropertyOnSomeSmoothDiagram B S hS P (f ≫ g) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/Stacks/SmoothLocalMorphismCompGeneral.lean | theorem AlgebraicGeometry.Stack.hasPropertyOnSomeSmoothDiagram_comp_of_precomp | part: None
/-- **Stacks 06FP.** Let `P` be a property of morphisms of algebraic spaces over `S` which is
stable under precomposition with a smooth morphism, stable under composition, and whose
restriction to algebraic spaces is stable under base change. The property of 1-morphisms of
categories fibred in groupoids over the big fppf site of `S` that **Stacks 06FN** attaches to `P`
is stable under composition: if `f : 𝒳 ⟶ 𝒴` and `g : 𝒴 ⟶ 𝒵` both pass the existential
smooth-diagram test of condition (2) of **Stacks 06FM**, then so does `f ≫ g`.

Stacks 06FP assumes `P` smooth local on the source-and-target, which is what makes the property
of Stacks 06FN well behaved; of its three clauses only precomposition-stability is used here, so
the hypothesis is taken in that weaker form and
`AlgebraicGeometry.Space.IsSmoothLocalOnSourceAndTarget.precomp` is what a caller holding the
full condition supplies. No hypothesis is made on the three categories beyond their being fibred
in groupoids: the diagram is built from the two given ones, so no presentation of `𝒵` is chosen.
See the implementation notes of this module, which also compare this with the sibling
`AlgebraicGeometry.Stack.hasPropertyOnSomeSmoothDiagram_comp`. -/
@[stacks 06FP]
theorem hasPropertyOnSomeSmoothDiagram_comp_of_precomp
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u))
    (hprecomp : ∀ {X₀ Y₀ Z₀ : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X₀) (_hY : IsAlgebraicSpace B S hS Y₀)
      (_hZ : IsAlgebraicSpace B S hS Z₀) (p : X₀ ⟶ Y₀) (q : Y₀ ⟶ Z₀),
      Space.IsSmooth B S hS p → P q → P (p ≫ q))
    (hcomp : ∀ {X₀ Y₀ Z₀ : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X₀) (_hY : IsAlgebraicSpace B S hS Y₀)
      (_hZ : IsAlgebraicSpace B S hS Z₀) (p : X₀ ⟶ Y₀) (q : Y₀ ⟶ Z₀),
      P p → P q → P (p ≫ q))
    [(spaceProperty B S hS P).IsStableUnderBaseChange]
    {𝒳 𝒴 𝒵 : CatFiberedInGroupoids.{u, u, u + 1, u + 1} (BigFppfOver B S hS)}
    (f : 𝒳 ⟶ 𝒴) (g : 𝒴 ⟶ 𝒵)
    (hf : HasPropertyOnSomeSmoothDiagram B S hS P f)
    (hg : HasPropertyOnSomeSmoothDiagram B S hS P g) :
    HasPropertyOnSomeSmoothDiagram B S hS P (f ≫ g)
<<<<< END source, tag 06FP >>>>>

<<<<< BEGIN source, tag 0827 >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/Spaces/Limits/DescendOpens.lean | theorem AlgebraicGeometry.Space.exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq | part: None
/-- **Stacks 0827.** Notation and assumptions as in Situation 084R: let `X = limit D` be the
limit of a cofiltered inverse system `D` of algebraic spaces over `S` with affine transition
morphisms, the index category being small enough for the site so that `X` is an algebraic space
by Stacks 07SF. Then for every quasi-compact open subspace `U ⊆ X` there is a stage `i` and a
quasi-compact open subspace of `D i` whose inverse image in `X` is `U`.

Neither quasi-separatedness nor quasi-compactness of the stages, which Situation 084R also
assumes, is needed. -/
@[stacks 0827, ega "IV 8.2.11"]
theorem exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq (hSize : #I < B.cutoff.ord.cof)
    (hHomSize : ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f))
    (U : Subfunctor (limit D)) (hU : IsOpenSubspace B S hS U)
    (hUqc : IsQuasiCompactSpace B S hS U.toFunctor) :
    ∃ (i : I) (V : Subfunctor (D.obj i)), IsOpenSubspace B S hS V ∧
      IsQuasiCompactSpace B S hS V.toFunctor ∧ V.preimage (limit.π D i) = U 
====================================================================================================
StacksFrontier/AlgebraicGeometry/Spaces/Limits/DescendOpens.lean | theorem AlgebraicGeometry.Space.exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq_of_isSiteSmall | part: None
/-- **Stacks 0827.** Notation and assumptions as in Situation 084R: let `X = limit D` be the
limit of a cofiltered inverse system `D` of algebraic spaces over `S` with affine transition
morphisms, the index category being small enough for the site so that `X` is an algebraic space
by Stacks 07SF. Then for every quasi-compact open subspace `U ⊆ X` there is a stage `i` and a
quasi-compact open subspace of `D i` whose inverse image in `X` is `U`.

Neither quasi-separatedness nor quasi-compactness of the stages, which Situation 084R also
assumes, is needed. -/
@[stacks 0827, ega "IV 8.2.11"]
theorem exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq_of_isSiteSmall (hb : IsSiteSmall B S
    hS D)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f))
    (U : Subfunctor (limit D)) (hU : IsOpenSubspace B S hS U)
    (hUqc : IsQuasiCompactSpace B S hS U.toFunctor) :
    ∃ (i : I) (V : Subfunctor (D.obj i)), IsOpenSubspace B S hS V ∧
      IsQuasiCompactSpace B S hS V.toFunctor ∧ V.preimage (limit.π D i) = U
<<<<< END source, tag 0827 >>>>>

<<<<< BEGIN source, tag 086V >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/Spaces/Limits/PointTopology.lean | theorem AlgebraicGeometry.Space.pointTopology_limit | part: None
/-- The point topology of the limit of a cofiltered inverse system of algebraic spaces over `S`
with affine transition morphisms, indexed by a small enough category, is the infimum of the
topologies induced by the limit projections on points. -/
@[stacks 086V]
theorem pointTopology_limit (hSize : #I < B.cutoff.ord.cof)
    (hHomSize : ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f)) :
    pointTopology B S hS (limit D) =
      ⨅ i : I, TopologicalSpace.induced (pointsMap B S hS (limit D) (limit.π D i))
        (pointTopology B S hS (D.obj i)) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/Spaces/Limits/PointTopology.lean | theorem AlgebraicGeometry.Space.pointTopology_limit_of_isSiteSmall | part: None
/-- The point topology of the limit of a cofiltered inverse system of algebraic spaces over `S`
with affine transition morphisms, indexed by a site-small category, is the infimum of the
topologies induced by the limit projections on points. -/
@[stacks 086V]
theorem pointTopology_limit_of_isSiteSmall (hb : IsSiteSmall B S hS D)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f)) :
    pointTopology B S hS (limit D) =
      ⨅ i : I, TopologicalSpace.induced (pointsMap B S hS (limit D) (limit.π D i))
        (pointTopology B S hS (D.obj i)) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/Spaces/Limits/PointsLimitHomeomorph.lean | theorem AlgebraicGeometry.Space.isHomeomorph_pointsLimitComparison | part: None
/-- **Stacks 086V.** Let `D` be a directed inverse system of decent algebraic spaces over `S`
with affine transition morphisms, indexed by a category small enough for the site, so that
`limit D` is an algebraic space by Stacks 07SF. Then `|limit D| = lim |D i|` as topological
spaces: the canonical map `AlgebraicGeometry.Space.pointsLimitComparison` from the points of
the limit to the inverse limit of the point spaces of the stages is a homeomorphism.

It is bijective by Stacks 0CUJ, `AlgebraicGeometry.Space.existsUnique_point_limit`, which is
where decency is used, and it is inducing because the point topology of the limit is the
inverse-limit topology, `AlgebraicGeometry.Space.pointTopology_limit`. -/
@[stacks 086V]
theorem isHomeomorph_pointsLimitComparison (hSize : #I < B.cutoff.ord.cof)
    (hHomSize : ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f))
    (hDecent : ∀ i, IsDecentSpace B S hS (D.obj i)) :
    IsHomeomorph (pointsLimitComparison B S hS D)
<<<<< END source, tag 086V >>>>>

<<<<< BEGIN source, tag 0BLM >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/FundamentalGroup/PurityLocalCase/ExtensionFromHypersurface.lean | theorem AlgebraicGeometry.LocalLefschetzSituation.exists_finiteEtale_extension_of_three_le_depth_self | part: None
/-- **[Stacks, Tag 0BLM].** In the local Lefschetz situation let `V` be finite étale over `U` and
assume (1) `A` has depth at least `3`, and (2) `V ×_U U₀` is `Y₀ ×_{X₀} U₀` for some `Y₀ → X₀`
finite étale. Then `V = Y ×_X U` for some `Y → X` finite étale.

This is the source's proof. Depth at least `3` forces `H¹_𝔪(A) = H²_𝔪(A) = 0` by
[Stacks, Tag 0AVZ] (`Stacks.LocalCohomology.subsingleton_localCohomologyModule_of_lt_depth`), so
both are annihilated by `f ^ 0`, and the conclusion is [Stacks, Tag 0BLS] at `S`, which is
`exists_finiteEtale_extension_of_localCohomology_annihilated`. -/
@[stacks 0BLM]
public theorem exists_finiteEtale_extension_of_three_le_depth_self
    (S : LocalLefschetzSituation.{u})
    (hdepth : 3 ≤ Module.depth S.A (maximalIdeal S.A) S.A)
    (V : Scheme.{u}) (pi : V ⟶ S.U) [IsFinite pi] [Etale pi]
    (Y₀ : Scheme.{u}) (f₀ : Y₀ ⟶ S.X₀) [IsFinite f₀] [Etale f₀]
    (g₀ : pullback pi S.U₀ToU ⟶ Y₀)
    (h₀ : IsPullback (pullback.snd pi S.U₀ToU) g₀ S.U₀Open.ι f₀) :
    ∃ (Y : Scheme.{u}) (p : Y ⟶ S.X) (g : V ⟶ Y),
      IsFinite p ∧ Etale p ∧ IsPullback pi g S.UOpen.ι p 
====================================================================================================
StacksFrontier/AlgebraicGeometry/FundamentalGroup/PurityLocalCase/LiftFromDepthThree.lean | theorem AlgebraicGeometry.LocalLefschetzSituation.exists_finiteEtale_extension_of_three_le_depth | part: the unrestricted Stacks 0BLS is carried as a named general hypothesis
/-- **[Stacks, Tag 0BLM]** In the local Lefschetz situation let `V` be finite étale over `U` and
assume (1) `A` has depth at least `3`, and (2) `V ×_U U₀` is `Y₀ ×_{X₀} U₀` for some
`Y₀ → X₀` finite étale.  Then `V = Y ×_X U` for some `Y → X` finite étale.

This is the source's proof.  Depth at least `3` forces `H¹_𝔪(A) = H²_𝔪(A) = 0` by
[Stacks, Tag 0AVZ], which is the whole content supplied here, and the conclusion is then
[Stacks, Tag 0BLS] at the situation `S`.

That last step is the hypothesis `hLiftFromHypersurface`, stated in the unrestricted form the
source gives [Stacks, Tag 0BLS], universally quantified over all local Lefschetz situations, with
its own annihilation hypothesis intact — it is not specialised to `S`, says nothing about depth,
and does not grant this statement's conclusion.  It holds by
`exists_finiteEtale_extension_of_localCohomology_annihilated`.  The `f`-adically complete case is
`exists_finiteEtale_extension_of_three_le_depth_of_isAdicComplete` above, where it is
discharged. -/
@[stacks 0BLM "the unrestricted Stacks 0BLS is carried as a named general hypothesis"]
public theorem exists_finiteEtale_extension_of_three_le_depth
    (S : LocalLefschetzSituation.{u})
    (hdepth : 3 ≤ Module.depth S.A (maximalIdeal S.A) S.A)
    (hLiftFromHypersurface : ∀ T : LocalLefschetzSituation.{u},
      (∃ n : ℕ, ∀ x : localCohomologyModule T.A (maximalIdeal T.A)
        (Ideal.fg_of_isNoetherianRing (maximalIdeal T.A)) (ModuleCat.of T.A T.A) 1,
        T.f ^ n • x = 0) →
      (∃ n : ℕ, ∀ x : localCohomologyModule T.A (maximalIdeal T.A)
        (Ideal.fg_of_isNoetherianRing (maximalIdeal T.A)) (ModuleCat.of T.A T.A) 2,
        T.f ^ n • x = 0) →
      ∀ (W : Scheme.{u}) (ρ : W ⟶ T.U), IsFinite ρ → Etale ρ →
      ∀ (Z₀ : Scheme.{u}) (q₀ : Z₀ ⟶ T.X₀), IsFinite q₀ → Etale q₀ →
      ∀ e₀ : pullback ρ T.U₀ToU ⟶ Z₀,
        IsPullback (pullback.snd ρ T.U₀ToU) e₀ T.U₀Open.ι q₀ →
        ∃ (Z : Scheme.{u}) (q : Z ⟶ T.X) (e : W ⟶ Z),
          IsFinite q ∧ Etale q ∧ IsPullback ρ e T.UOpen.ι q)
    (V : Scheme.{u}) (pi : V ⟶ S.U) [IsFinite pi] [Etale pi]
    (Y₀ : Scheme.{u}) (f₀ : Y₀ ⟶ S.X₀) [IsFinite f₀] [Etale f₀]
    (g₀ : pullback pi S.U₀ToU ⟶ Y₀)
    (h₀ : IsPullback (pullback.snd pi S.U₀ToU) g₀ S.U₀Open.ι f₀) :
    ∃ (Y : Scheme.{u}) (p : Y ⟶ S.X) (g : V ⟶ Y),
      IsFinite p ∧ Etale p ∧ IsPullback pi g S.UOpen.ι p 
====================================================================================================
StacksFrontier/AlgebraicGeometry/FundamentalGroup/PurityLocalCase/LiftFromDepthThreeCompletion.lean | theorem AlgebraicGeometry.LocalLefschetzSituation.exists_finiteEtale_lift_of_three_le_depth | part: None
/-- **[Stacks, Tag 0BLM]** In the local Lefschetz situation let `V` be finite étale over `U`
and assume (1) `A` has depth at least `3`, and (2) `V ×_U U₀` is `Y₀ ×_{X₀} U₀` for some
`Y₀ → X₀` finite étale. Then `V = Y ×_X U` for some `Y → X` finite étale.

The reduction to the complete case is by Tag 0BLL, as in the source's proof of Tag 0BLS
(`AlgebraicGeometry.LocalLefschetzSituation.exists_finiteEtale_extension_of_isAdicCompleteCase`):
the completion `Â` has the same depth (Tag 07NW) and is `f`-adically complete, and the base change
of `Y₀` to `Spec (Â / fÂ)` witnesses hypothesis (2) for the base change of `V`. -/
@[stacks 0BLM]
theorem exists_finiteEtale_lift_of_three_le_depth
    (hdepth : 3 ≤ Module.depth S.A (maximalIdeal S.A) S.A)
    (V : Scheme.{u}) (pi : V ⟶ S.U) [IsFinite pi] [Etale pi]
    (Y₀ : Scheme.{u}) (f₀ : Y₀ ⟶ S.X₀) [IsFinite f₀] [Etale f₀]
    (g₀ : pullback pi S.U₀ToU ⟶ Y₀)
    (h₀ : IsPullback (pullback.snd pi S.U₀ToU) g₀ S.U₀Open.ι f₀) :
    ∃ (Y : Scheme.{u}) (p : Y ⟶ S.X) (g : V ⟶ Y),
      IsFinite p ∧ Etale p ∧ IsPullback pi g S.UOpen.ι p
<<<<< END source, tag 0BLM >>>>>

<<<<< BEGIN source, tag 0A3M >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/TopDegreeCoherentFiniteness/Basic.lean | theorem AlgebraicGeometry.finiteDimensional_cohomologyOverField_of_finiteType_of_dimension_zero | part: the case `dim X = 0`, in every degree and without the separatedness hypothesis
/-- For `X` of finite type over a field `k` with `dim(X) = 0` and `ℱ` coherent, every
`Hⁿ(X, ℱ)` is a finite-dimensional `k`-vector space. -/
@[stacks 0A3M "the case `dim X = 0`, in every degree and without the separatedness hypothesis"]
theorem finiteDimensional_cohomologyOverField_of_finiteType_of_dimension_zero
    [LocallyOfFiniteType f] [QuasiCompact f] (hdim : topologicalKrullDim (X : Type u) = 0)
    (F : X.Modules) [F.IsCoherent] (n : ℕ) :
    FiniteDimensional k (cohomologyOverField k f F n) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/TopDegreeCoherentFiniteness/Basic.lean | theorem AlgebraicGeometry.finiteDimensional_topCohomology_of_isAffine | part: the case of an affine `X`
/-- Let `X` be an affine scheme separated and of finite type over a field `k`, let `ℱ` be a
coherent `𝒪_X`-module and let `d = dim(X)`. Then `H^d(X, ℱ)` is a finite-dimensional `k`-vector
space. -/
@[stacks 0A3M "the case of an affine `X`"]
theorem finiteDimensional_topCohomology_of_isAffine [IsAffine X] [LocallyOfFiniteType f]
    [QuasiCompact f] [IsSeparated f] (F : X.Modules) [F.IsCoherent] (d : ℕ)
    (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/TopDegreeCoherentFiniteness/Full.lean | theorem AlgebraicGeometry.finiteDimensional_cohomologyOverField_topologicalKrullDim | part: None
/-- **[Stacks, Tag 0A3M].** Let `X` be a separated scheme of finite type over a field `k` and let
`ℱ` be a coherent `𝒪_X`-module. Then `dim_k H^d(X, ℱ) < ∞`, where `d = dim(X)`. -/
@[stacks 0A3M]
theorem finiteDimensional_cohomologyOverField_topologicalKrullDim (k : Type u) [Field k]
    {X : Scheme.{u}} (f : X ⟶ Spec (.of k)) [LocallyOfFiniteType f] [QuasiCompact f]
    [IsSeparated f] (F : X.Modules) (hF : _root_.SheafOfModules.IsCoherent F) (d : ℕ)
    (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/TopDegreeCoherentFiniteness/General.lean | theorem AlgebraicGeometry.TopDegreeFiniteness.finiteDimensional_topCohomology_of_isSeparated | part: None
/-- Let `X` be a separated scheme of finite type over a field `k`, let `ℱ` be a coherent
`𝒪_X`-module and let `d = dim(X)`. Then `H^d(X, ℱ)` is a finite-dimensional `k`-vector space. -/
@[stacks 0A3M]
theorem finiteDimensional_topCohomology_of_isSeparated {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
    [LocallyOfFiniteType f] [QuasiCompact f] [IsSeparated f] (F : X.Modules) [F.IsCoherent]
    (d : ℕ) (hd : topologicalKrullDim X = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d) 
====================================================================================================
StacksFrontier/AlgebraicGeometry/TopDegreeCoherentFiniteness/Separated.lean | theorem AlgebraicGeometry.finiteDimensional_topCohomology_of_isSeparated | part: the full statement: for X separated and of finite type over a field k, F a \
  coherent O_X-module and d = dim X, the k-vector space H^d(X, F) is finite-dimensional
theorem finiteDimensional_topCohomology_of_isSeparated {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
    [LocallyOfFiniteType f] [QuasiCompact f] [IsSeparated f] (F : X.Modules) [F.IsCoherent]
    (d : ℕ) (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d)
<<<<< END source, tag 0A3M >>>>>

<<<<< BEGIN source, tag 0BDD >>>>>
====================================================================================================
StacksFrontier/AlgebraicGeometry/FieldExtensionDescent/QuasiAffine.lean | theorem AlgebraicGeometry.isQuasiAffine_of_fieldExtension | part: None
/-- Let `k` be a field and `X` a scheme over `k`. If `X_K` is quasi-affine for some field
extension `K/k`, then `X` is quasi-affine. -/
@[stacks 0BDD]
public theorem isQuasiAffine_of_fieldExtension
    (h : Scheme.IsQuasiAffine
      (pullback f (Spec.map (CommRingCat.ofHom (algebraMap k K))))) :
    Scheme.IsQuasiAffine X 
====================================================================================================
StacksFrontier/AlgebraicGeometry/Variety/GeometricFieldChange/QuasiAffine.lean | theorem AlgebraicGeometry.isQuasiAffine_of_isQuasiAffine_baseChange | part: None
/-- **Stacks Project, Tag 0BDD.** Quasi-affineness descends along an extension of the base
field: if the base change of `X` to `K` is quasi-affine, then so is `X`. -/
@[stacks 0BDD]
theorem isQuasiAffine_of_isQuasiAffine_baseChange
    (k K : Type u) [Field k] [Field K] [Algebra k K]
    {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
    (h : Scheme.IsQuasiAffine
      (pullback f (Spec.map (ofHom (algebraMap k K))))) :
    Scheme.IsQuasiAffine X
<<<<< END source, tag 0BDD >>>>>


# Section 5. Five packets as the blind reviewers saw them, with both answers

<<<<< BEGIN packet W25 (tag 0D01) >>>>>
# Packet W25

## Question

The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment the declaration is offered as
stating the whole tag.

Judge each declaration separately. For each one, say whether its statement, read alone, states
what it is offered for:
- states it: the tag (or the named part), or something more general;
- falls short: it needs a hypothesis the tag does not have, or leaves out a clause, or concludes
  something weaker or different;
- cannot determine from this packet.

For falls short, name the hypothesis, the clause or the conclusion. Then say in one line whether
the declarations taken together state the tag. State the narrowest conclusion your evidence
supports and what would change your verdict.

The proofs are machine-checked and are not in question. Proofs, comments and docstrings have been removed.

## Stacks Project statement (tag 0D01)

```tex
\begin{proposition}
\label{proposition-hilb}
Let $S$ be a scheme. Let $f : X \to B$ be a morphism of algebraic
spaces over $S$. If $f$ is of finite presentation and separated, then
$\Hilbfunctor_{X/B}$ is an algebraic space locally of finite
presentation over $B$.
\end{proposition}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0D01 (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.Space
open CategoryTheory CategoryTheory.Limits
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
```

```lean
@[stacks 0D01]
theorem exists_hilbertPresheafModel_isAlgebraicSpace {X : AlgebraicSpaces B S hS}
    (D : QuotSituation B S hS) (f : X ⟶ D.Y)
    (_hfp : IsFinitePresentation B S hS f.hom) (_hsep : IsSeparated B S hS f.hom)
    (N : QuotSitePresheafModel D) (halg : IsAlgebraicSpace B S hS N.presheaf)
    (hlfp : IsLocallyOfFinitePresentation B S hS N.toBase)
    (e : hilbertPresheaf f ≅ D.quotSitePresheaf)
    (he : e.hom ≫ D.quotSitePresheafToBase = hilbertPresheafToBase f) :
    ∃ M : HilbertPresheafModel f,
      IsAlgebraicSpace B S hS M.presheaf ∧
        IsLocallyOfFinitePresentation B S hS M.toBase
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry.Space
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
```

```lean
@[stacks 0D01]
theorem exists_hilbertPresheafModel_isAlgebraicSpace_of_isSeparated
    {X Y : AlgebraicSpaces B S hS} (f : X ⟶ Y)
    (hfp : IsFinitePresentation B S hS f.hom) (hsep : IsSeparated B S hS f.hom) :
    ∃ M : HilbertPresheafModel f,
      IsAlgebraicSpace B S hS M.presheaf ∧ IsLocallyOfFinitePresentation B S hS M.toBase
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.AlgebraicSpaces
-- in scope where it is defined:
universe v u
abbrev AlgebraicSpaces (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S) :=
  ObjectProperty.FullSubcategory
    (fun F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u => IsAlgebraicSpace B S hS F)
```

```lean
-- AlgebraicGeometry.BigFppfSite
-- in scope where it is defined:
universe u v
structure BigFppfSite where
  
  initialSchemes : Set Scheme.{u}
  
  initialSchemes_small : Small.{u} initialSchemes
  
  cutoff : Cardinal.{u}
  
  aleph0_lt_cutoff : ℵ₀ < cutoff
  

  cutoff_isStrongPrelimit : Cardinal.IsStrongPrelimit cutoff
  
  aleph0_lt_cutoff_cof : ℵ₀ < cutoff.ord.cof
  
  initialSchemes_mem : ∀ X ∈ initialSchemes, X.size < cutoff
  
  initialCoverings : Set (Covering (SchemeBelow cutoff))
  
  initialCoverings_small : Small.{u + 1} initialCoverings
  

  initialCoverings_supported :
    ∀ E ∈ initialCoverings, CoveringSupportedOn initialSchemes E
  
  coveringBound : Cardinal.{u + 1}
  
  coveringOrdinal : Ordinal.{u + 1}
  
  coveringOrdinal_isSuccLimit : Order.IsSuccLimit coveringOrdinal
  
  initialCoverings_mem : ∀ E ∈ initialCoverings,
    CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E
  
  coverings_isSite : IsSite (CovBounded (IsFppfCovering (κ := cutoff)) coveringBound)
  
  fppf_has_representative : ∀ E : Covering (SchemeBelow cutoff), IsFppfCovering E →
    ∃ E' : Covering (SchemeBelow cutoff),
      CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E' ∧ Covering.CombEquiv E E'
```

```lean
-- AlgebraicGeometry.IsAlgebraicSpace
-- in scope where it is defined:
universe u
structure IsAlgebraicSpace (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) : Prop where
  
  isSheaf : Presheaf.IsSheaf (BigFppfOver.topology B S hS) F
  
  diagonal_representable : yoneda.relativelyRepresentable (diag F)
  
  exists_atlas : ∃ (U : BigFppfOver B S hS) (f : yoneda.obj U ⟶ F),
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Surjective.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Etale.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f
```

```lean
-- AlgebraicGeometry.Space.HilbertPresheafModel
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {B S hS} {X Y : AlgebraicSpaces B S hS}
structure HilbertPresheafModel (f : X ⟶ Y) where
  
  presheaf : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u
  
  iso : presheaf ⋙ uliftFunctor.{u + 1, u} ≅ hilbertPresheaf f
```

```lean
-- AlgebraicGeometry.Space.IsFinitePresentation
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsFinitePresentation (f : X ⟶ Y) : Prop :=
  IsLocallyOfFinitePresentation B S hS f ∧
    IsQuasiCompact B S hS f ∧ IsQuasiSeparated B S hS f
```

```lean
-- AlgebraicGeometry.Space.IsLocallyOfFinitePresentation
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsLocallyOfFinitePresentation (f : X ⟶ Y) : Prop :=
  HoldsOnEveryEtaleChart B S hS
    (@AlgebraicGeometry.LocallyOfFinitePresentation.{u} : MorphismProperty Scheme.{u}) f
```

```lean
-- AlgebraicGeometry.Space.IsSeparated
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsSeparated (f : F ⟶ G) : Prop :=
  IsClosedImmersion B S hS (pullback.diagonal f)
```

```lean
-- AlgebraicGeometry.Space.QuotSitePresheafModel
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
structure QuotSitePresheafModel (D : QuotSituation B S hS) where
  
  presheaf : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u
  
  iso : presheaf ⋙ uliftFunctor.{u + 1, u} ≅ D.quotSitePresheaf
```

```lean
-- AlgebraicGeometry.Space.QuotSituation
-- in scope where it is defined:
universe u
structure QuotSituation (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    extends QuotientSituation B S hS where
  
  finitePresentation : IsFinitePresentation B S hS f.hom
```

```lean
-- AlgebraicGeometry.Space.hilbertPresheaf
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {B S hS} {X Y : AlgebraicSpaces B S hS}
def hilbertPresheaf (f : X ⟶ Y) : (BigFppfOver B S hS)ᵒᵖ ⥤ Type (u + 1) where
  obj T := HilbertFamilyOver f T.unop
  map g := TypeCat.ofHom fun x => x.baseChange g.unop
  map_id T := ConcreteCategory.hom_ext _ _ fun x => x.baseChange_id T.unop
  map_comp g h := ConcreteCategory.hom_ext _ _ fun x => (x.baseChange_comp g.unop h.unop).symm
```

```lean
-- AlgebraicGeometry.Space.hilbertPresheafToBase
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {B S hS} {X Y : AlgebraicSpaces B S hS}
def hilbertPresheafToBase (f : X ⟶ Y) : hilbertPresheaf f ⟶ Y.obj ⋙ uliftFunctor.{u + 1, u} where
  app T := TypeCat.ofHom fun x => ULift.up (yonedaEquiv x.toBase)
  naturality := by
    intro T T' g
    ext x
    exact congrArg ULift.up (yonedaEquiv_naturality x.toBase g.unop).symm
```

```lean
-- AlgebraicGeometry.Space.QuotSituation.quotSitePresheaf  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
variable (D : QuotSituation B S hS)
def quotSitePresheaf : (BigFppfOver B S hS)ᵒᵖ ⥤ Type (u + 1) where
  obj T := QuotFamilyOver D T.unop
  map g := TypeCat.ofHom fun x => x.baseChange g.unop
  map_id T := ConcreteCategory.hom_ext _ _ fun x ↦ x.baseChange_id T.unop
  map_comp g h := ConcreteCategory.hom_ext _ _ fun x ↦ (x.baseChange_comp g.unop h.unop).symm
```

```lean
-- AlgebraicGeometry.Space.QuotSituation.quotSitePresheafToBase  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
variable (D : QuotSituation B S hS)
def quotSitePresheafToBase :
    D.quotSitePresheaf ⟶ D.Y.obj ⋙ uliftFunctor.{u + 1, u} where
  app T := TypeCat.ofHom fun x => ULift.up (yonedaEquiv x.toBase.hom)
  naturality T T' g := by
    ext x
    exact congrArg ULift.up (yonedaEquiv_naturality x.toBase.hom g.unop).symm
```

```lean
-- AlgebraicGeometry.BigFppfOver
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev BigFppfOver := Over (B.obj hS)
```

```lean
-- AlgebraicGeometry.BigFppfOver.toScheme
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev toScheme : BigFppfOver B S hS ⥤ Scheme.{u} :=
  forget B S hS ⋙ B.inclusion
```

```lean
-- AlgebraicGeometry.BigFppfOver.topology
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev topology : GrothendieckTopology (BigFppfOver B S hS) :=
  B.topology.over (B.obj hS)
```

```lean
-- AlgebraicGeometry.CoveringSupportedOn
-- in scope where it is defined:
universe u v
def CoveringSupportedOn {κ : Cardinal.{u}} (S₀ : Set Scheme.{u})
    (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.1.1 ∈ S₀ ∧ ∀ i, (E.2.X i).1 ∈ S₀
```

```lean
-- AlgebraicGeometry.IsFppfCovering
-- in scope where it is defined:
universe u v
def IsFppfCovering {κ : Cardinal.{u}} (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.2.presieve₀ ∈ Scheme.fppfPrecoverage.comap (schemeBelowInclusion κ) E.1
```

```lean
-- AlgebraicGeometry.SchemeBelow
-- in scope where it is defined:
universe u
public abbrev SchemeBelow (κ : Cardinal.{u}) := (schemeSizeBelow κ).FullSubcategory
```

```lean
-- AlgebraicGeometry.Space.HilbertFamilyOver
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {B S hS} {X Y : AlgebraicSpaces B S hS}
structure HilbertFamilyOver (f : X ⟶ Y) (T : BigFppfOver B S hS) where
  
  toBase : yoneda.obj T ⟶ Y.obj
  
  family : HilbertFamily f (CostructuredArrow.mk toBase)
```

```lean
-- AlgebraicGeometry.Space.HoldsOnEveryEtaleChart
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev HoldsOnEveryEtaleChart (f : F ⟶ G) : Prop :=
  ∀ (U V : BigFppfOver B S hS)
      (a : yoneda.obj U ⟶ F) (b : yoneda.obj V ⟶ G) (h : U ⟶ V),
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf a →
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf b →
    yoneda.map h ≫ b = a ≫ f →
    P ((BigFppfOver.toScheme B S hS).map h)
```

```lean
-- AlgebraicGeometry.Space.IsClosedImmersion
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsClosedImmersion {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (f : F ⟶ G) : Prop :=
  (MorphismProperty.presheaf (MorphismProperty.inverseImage
    (@AlgebraicGeometry.IsClosedImmersion.{u} : MorphismProperty Scheme.{u})
    (BigFppfOver.toScheme B S hS))) f
```

```lean
-- AlgebraicGeometry.Space.IsQuasiCompact
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsQuasiCompact (f : F ⟶ G) : Prop :=
  ∀ (Z : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u),
    IsAlgebraicSpace B S hS Z →
    IsQuasiCompactSpace B S hS Z →
    ∀ (g : Z ⟶ G),
      IsQuasiCompactSpace B S hS (pullback g f)
```

```lean
-- AlgebraicGeometry.Space.IsQuasiSeparated
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsQuasiSeparated (f : F ⟶ G) : Prop :=
  IsQuasiCompact B S hS (pullback.diagonal f)
```

30 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
<<<<< END packet W25 (tag 0D01) >>>>>

<<<<< BEGIN blind answer, claude, packet W25 >>>>>
**Verdicts**

| Declaration | Verdict | Why |
|---|---|---|
| 1 | Falls short | Assumes the Quot result and the Hilb–Quot identification as hypotheses |
| 2 | Cannot determine from this packet (nothing shown falls short) | Hypotheses and conclusion match the tag in form, but the definition of a Hilbert family is not shown |

Both attributes carry no comment, so both are offered as the whole tag.

**Declaration 1 — falls short**

It needs hypotheses the tag does not have:

- **`N`, `halg`, `hlfp`:** a small model of the Quot presheaf of some `QuotSituation D` that is already an algebraic space, locally of finite presentation over `D.Y`. That is the conclusion of the Quot proposition, assumed.
- **`e`, `he`:** an isomorphism `hilbertPresheaf f ≅ D.quotSitePresheaf` compatible with the maps to the base. `D` is tied to `f` only through its target `D.Y`, so the identification of Hilb with a Quot functor is supplied by the caller.

What remains is transport of "algebraic space, locally of finite presentation over the base" across an isomorphism. The tag's own hypotheses are named `_hfp` and `_hsep`, the Lean convention for unused arguments. No unshown definition can change this verdict. It would change only if the declaration were offered as the reduction-to-Quot step rather than the whole tag.

**Declaration 2 — cannot determine from this packet**

What the packet does show matches the tag:

- **Hypotheses:** exactly the tag's and no others. `IsFinitePresentation` is locally of finite presentation, quasi-compact and quasi-separated. `IsSeparated` is "the diagonal is a closed immersion". `X` and `Y` are algebraic spaces over `S` (Lean's `Y` is the tag's B; Lean's `B` is the site).
- **Conclusion:** a `Type u` presheaf whose lift is isomorphic to `hilbertPresheaf f`, which is an algebraic space with `M.toBase` locally of finite presentation. The "small model" phrasing is how "is an algebraic space" is said for a `Type (u+1)`-valued functor, so it is not a weakening.

Two unshown definitions carry the rest:

- **`HilbertFamily`:** the packet shows a T-point is a pair (T → Y, family), but not what a family is. This is the definition of the functor the tag is about.
- **`HilbertPresheafModel.toBase`:** this is what "over B" in the conclusion rests on.

The narrowest supported conclusion is that Declaration 2 proves "algebraic space, locally of finite presentation" for a small model of `hilbertPresheaf f` under exactly the tag's hypotheses. Whether that presheaf is the Stacks Hilb functor is not checkable here.

What would change the verdict:

- **To "states it":** a family over T → Y is a closed subspace of X ×_Y T that is flat, proper and of finite presentation over T, and `M.toBase` is the map to `Y.obj` induced by `hilbertPresheafToBase f` through `M.iso`.
- **To "falls short":** a family drops or alters one of those conditions, or `toBase` lands somewhere other than `Y`.
- **Lesser dependency:** `IsQuasiCompactSpace`, which sits inside the finite-presentation hypothesis, is also unshown. If it made that hypothesis stronger than the tag's, Declaration 2 would fall short.

**Taken together**

The declarations state the tag exactly to the extent Declaration 2 alone does, which this packet leaves open; Declaration 1 adds nothing toward it.
<<<<< END blind answer, claude, packet W25 >>>>>

<<<<< BEGIN blind answer, astra, packet W25 >>>>>
1. **Declaration 1 falls short.** It requires a Quot situation `D` with target `D.Y`, a Quot model `N`, proofs `halg` and `hlfp` that `N` is algebraic and locally of finite presentation over the target, and an isomorphism `e` compatible with the base maps by `he`. Tag 0D01 assumes only finite presentation and separatedness of `f`. To state the whole tag, the declaration would have to obtain the Quot data from those hypotheses or dispense with them.

2. **Declaration 2 cannot be determined from this packet.** For arbitrary `f : X ⟶ Y` on the chosen site, it assumes finite presentation and separatedness and concludes both requested properties for a model. Its `iso` identifies the lifted model with `hilbertPresheaf f` as a presheaf. The packet omits the definitions of `HilbertFamily` and `M.toBase`. The verdict would be **states it** if those definitions, or a comparison theorem, identify the model over `Y` with the functor of closed subspaces of \(X_T\) proper, flat, and of finite presentation over \(T\), with its projection to `Y`.

**Taken together:** Cannot determine from this packet. Declaration 2 would suffice on its own once that identification over `Y` is established.
<<<<< END blind answer, astra, packet W25 >>>>>

<<<<< BEGIN packet W10 (tag 06FP) >>>>>
# Packet W10

## Question

The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment the declaration is offered as
stating the whole tag.

Judge each declaration separately. For each one, say whether its statement, read alone, states
what it is offered for:
- states it: the tag (or the named part), or something more general;
- falls short: it needs a hypothesis the tag does not have, or leaves out a clause, or concludes
  something weaker or different;
- cannot determine from this packet.

For falls short, name the hypothesis, the clause or the conclusion. Then say in one line whether
the declarations taken together state the tag. State the narrowest conclusion your evidence
supports and what would change your verdict.

The proofs are machine-checked and are not in question. Proofs, comments and docstrings have been removed.

## Stacks Project statement (tag 06FP)

```tex
\begin{remark}
\label{remark-composition}
Let $\mathcal{P}$ be a property of morphisms of algebraic spaces
which is smooth local on the source-and-target and stable under composition.
Then the property of morphisms of algebraic stacks defined in
Definition \ref{definition-P}
is stable under composition. Namely, let $f : \mathcal{X} \to \mathcal{Y}$
and $g : \mathcal{Y} \to \mathcal{Z}$ be morphisms of algebraic stacks
having property $\mathcal{P}$. Choose an algebraic space $W$ and a
surjective smooth morphism $W \to \mathcal{Z}$. Choose an algebraic space
$V$ and a surjective smooth morphism $V \to \mathcal{Y} \times_\mathcal{Z} W$.
Finally, choose an algebraic space $U$ and a surjective and smooth morphism
$U \to \mathcal{X} \times_\mathcal{Y} V$. Then the morphisms
$V \to W$ and $U \to V$ have property $\mathcal{P}$ by definition.
Whence $U \to W$ has property $\mathcal{P}$ as we assumed that
$\mathcal{P}$ is stable under composition. Thus, by definition again,
we see that $g \circ f : \mathcal{X} \to \mathcal{Z}$ has
property $\mathcal{P}$.
\end{remark}
```

### Statements it refers to

`stacks-morphisms-definition-P`:

```tex
\begin{definition}
\label{definition-P}
Let $\mathcal{P}$ be a property of morphisms of algebraic spaces
which is smooth local on the source-and-target.
We say a morphism $f : \mathcal{X} \to \mathcal{Y}$ of algebraic stacks
{\it has property $\mathcal{P}$} if the equivalent conditions of
Lemma \ref{lemma-local-source-target}
hold.
\end{definition}
```

`stacks-morphisms-lemma-local-source-target`:

```tex
\begin{lemma}
\label{lemma-local-source-target}
Let $\mathcal{P}$ be a property of morphisms of algebraic spaces
which is smooth local on the source-and-target.
Let $f : \mathcal{X} \to \mathcal{Y}$ be a morphism of algebraic stacks.
Consider commutative diagrams
$$
\xymatrix{
U \ar[d]_a \ar[r]_h & V \ar[d]^b \\
\mathcal{X} \ar[r]^f & \mathcal{Y}
}
$$
where $U$ and $V$ are algebraic spaces and the vertical arrows are smooth.
The following are equivalent
\begin{enumerate}
\item for any diagram as above such that in addition
$U \to \mathcal{X} \times_\mathcal{Y} V$ is smooth
the morphism $h$ has property $\mathcal{P}$, and
\item for some diagram as above with $a : U \to \mathcal{X}$ surjective
the morphism $h$ has property $\mathcal{P}$.
\end{enumerate}
If $\mathcal{X}$ and $\mathcal{Y}$ are representable by algebraic spaces,
then this is also equivalent to $f$ (as a morphism of algebraic spaces)
having property $\mathcal{P}$. If $\mathcal{P}$ is also preserved under
any base change, and fppf local on the base, then for morphisms $f$
which are representable by algebraic spaces this
is also equivalent to $f$ having property $\mathcal{P}$ in the sense
of
Properties of Stacks,
Section \ref{stacks-properties-section-properties-morphisms}.
\end{lemma}
```

### Terms it uses, as the same chapter defines them

"smooth local on the source-and-target":

```tex
\noindent
Given a property of morphisms of algebraic spaces which is
{\it smooth local on the source-and-target}, see
Descent on Spaces,
Definition \ref{spaces-descent-definition-local-source-target}
we may use it to define a corresponding
property of morphisms of algebraic stacks, namely by imposing either of
the equivalent conditions of the lemma below.
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 06FP (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.Stack
open CategoryTheory
universe u w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
```

```lean
@[stacks 06FP]
theorem hasPropertyOnSomeSmoothDiagram_comp
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u))
    (hP : Space.IsSmoothLocalOnSourceAndTarget B S hS P)
    (hcomp : ∀ {U V W : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u},
      IsAlgebraicSpace B S hS U → IsAlgebraicSpace B S hS V → IsAlgebraicSpace B S hS W →
      ∀ (p : U ⟶ V) (q : V ⟶ W), P p → P q → P (p ≫ q))
    {𝒳 𝒴 𝒵 : CatFiberedInGroupoids.{u, u, u + 1, u + 1} (BigFppfOver B S hS)}
    (h𝒳 : IsAlgebraicStack.{u, w} B S hS 𝒳.val)
    (h𝒴 : IsAlgebraicStack.{u, w} B S hS 𝒴.val)
    (h𝒵 : IsAlgebraicStack.{u, w} B S hS 𝒵.val)
    (f : 𝒳 ⟶ 𝒴) (g : 𝒴 ⟶ 𝒵)
    (hf : HasPropertyOnSomeSmoothDiagram B S hS P f)
    (hg : HasPropertyOnSomeSmoothDiagram B S hS P g) :
    HasPropertyOnSomeSmoothDiagram B S hS P (f ≫ g)
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry.Stack
open CategoryTheory CategoryTheory.Limits
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
```

```lean
@[stacks 06FP]
theorem hasPropertyOnSomeSmoothDiagram_comp_of_precomp
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u))
    (hprecomp : ∀ {X₀ Y₀ Z₀ : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X₀) (_hY : IsAlgebraicSpace B S hS Y₀)
      (_hZ : IsAlgebraicSpace B S hS Z₀) (p : X₀ ⟶ Y₀) (q : Y₀ ⟶ Z₀),
      Space.IsSmooth B S hS p → P q → P (p ≫ q))
    (hcomp : ∀ {X₀ Y₀ Z₀ : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X₀) (_hY : IsAlgebraicSpace B S hS Y₀)
      (_hZ : IsAlgebraicSpace B S hS Z₀) (p : X₀ ⟶ Y₀) (q : Y₀ ⟶ Z₀),
      P p → P q → P (p ≫ q))
    [(spaceProperty B S hS P).IsStableUnderBaseChange]
    {𝒳 𝒴 𝒵 : CatFiberedInGroupoids.{u, u, u + 1, u + 1} (BigFppfOver B S hS)}
    (f : 𝒳 ⟶ 𝒴) (g : 𝒴 ⟶ 𝒵)
    (hf : HasPropertyOnSomeSmoothDiagram B S hS P f)
    (hg : HasPropertyOnSomeSmoothDiagram B S hS P g) :
    HasPropertyOnSomeSmoothDiagram B S hS P (f ≫ g)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.BigFppfOver
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev BigFppfOver := Over (B.obj hS)
```

```lean
-- AlgebraicGeometry.BigFppfSite
-- in scope where it is defined:
universe u v
structure BigFppfSite where
  
  initialSchemes : Set Scheme.{u}
  
  initialSchemes_small : Small.{u} initialSchemes
  
  cutoff : Cardinal.{u}
  
  aleph0_lt_cutoff : ℵ₀ < cutoff
  

  cutoff_isStrongPrelimit : Cardinal.IsStrongPrelimit cutoff
  
  aleph0_lt_cutoff_cof : ℵ₀ < cutoff.ord.cof
  
  initialSchemes_mem : ∀ X ∈ initialSchemes, X.size < cutoff
  
  initialCoverings : Set (Covering (SchemeBelow cutoff))
  
  initialCoverings_small : Small.{u + 1} initialCoverings
  

  initialCoverings_supported :
    ∀ E ∈ initialCoverings, CoveringSupportedOn initialSchemes E
  
  coveringBound : Cardinal.{u + 1}
  
  coveringOrdinal : Ordinal.{u + 1}
  
  coveringOrdinal_isSuccLimit : Order.IsSuccLimit coveringOrdinal
  
  initialCoverings_mem : ∀ E ∈ initialCoverings,
    CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E
  
  coverings_isSite : IsSite (CovBounded (IsFppfCovering (κ := cutoff)) coveringBound)
  
  fppf_has_representative : ∀ E : Covering (SchemeBelow cutoff), IsFppfCovering E →
    ∃ E' : Covering (SchemeBelow cutoff),
      CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E' ∧ Covering.CombEquiv E E'
```

```lean
-- AlgebraicGeometry.IsAlgebraicSpace
-- in scope where it is defined:
universe u
structure IsAlgebraicSpace (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) : Prop where
  
  isSheaf : Presheaf.IsSheaf (BigFppfOver.topology B S hS) F
  
  diagonal_representable : yoneda.relativelyRepresentable (diag F)
  
  exists_atlas : ∃ (U : BigFppfOver B S hS) (f : yoneda.obj U ⟶ F),
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Surjective.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Etale.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f
```

```lean
-- AlgebraicGeometry.Space.IsSmooth
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsSmooth (f : X ⟶ Y) : Prop :=
  HoldsOnEveryEtaleChart B S hS
    (@AlgebraicGeometry.Smooth.{u} : MorphismProperty Scheme.{u}) f
```

```lean
-- AlgebraicGeometry.Space.IsSmoothLocalOnSourceAndTarget
-- in scope where it is defined:
universe u
structure IsSmoothLocalOnSourceAndTarget
    (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u)) : Prop where
  
  precomp :
    ∀ {X Y Z : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X)
      (_hY : IsAlgebraicSpace B S hS Y)
      (_hZ : IsAlgebraicSpace B S hS Z)
      (f : X ⟶ Y) (g : Y ⟶ Z),
      IsSmooth B S hS f → P g → P (f ≫ g)
  
  pullbackSnd_of_smooth :
    ∀ {X Y Y' : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X)
      (_hY : IsAlgebraicSpace B S hS Y)
      (_hY' : IsAlgebraicSpace B S hS Y')
      (f : X ⟶ Y) (g : Y' ⟶ Y),
      P f → IsSmooth B S hS g → P (pullback.snd f g)
  

  iff_forall_exists_smooth_neighborhood :
    ∀ {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X)
      (_hY : IsAlgebraicSpace B S hS Y)
      (f : X ⟶ Y),
      P f ↔
        ∀ x : points B S hS X,
          ∃ (U V : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
            (_hU : IsAlgebraicSpace B S hS U)
            (_hV : IsAlgebraicSpace B S hS V)
            (a : U ⟶ X) (b : V ⟶ Y) (h : U ⟶ V)
            (u : points B S hS U),
            IsSmooth B S hS a ∧
              IsSmooth B S hS b ∧
              pointsMap B S hS U a u = x ∧
              h ≫ b = a ≫ f ∧ P h
```

```lean
-- AlgebraicGeometry.Stack.HasPropertyOnSomeSmoothDiagram
-- in scope where it is defined:
universe u w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev HasPropertyOnSomeSmoothDiagram
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u))
    {𝒳 𝒴 : CatFiberedInGroupoids.{u, u, u + 1, u + 1} (BigFppfOver B S hS)} (f : 𝒳 ⟶ 𝒴) :
    Prop :=
  ∃ (U V : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
    (_hU : IsAlgebraicSpace B S hS U)
    (_hV : IsAlgebraicSpace B S hS V)
    (a : fibredCategory B S hS U ⟶ 𝒳)
    (b : fibredCategory B S hS V ⟶ 𝒴)
    (h : U ⟶ V),
      Nonempty ((associatedMap B S hS h).1 ≫ b ≅ a ≫ f) ∧
      IsRelativelySmooth B S hS a ∧
      IsSurjectiveOnObjects B S hS
        (fibredCategory B S hS U).val.p 𝒳.val.p
        (CatFiberedInGroupoids.homFunctor a) ∧
      IsRelativelySmooth B S hS b ∧ P h
```

```lean
-- AlgebraicGeometry.Stack.spaceProperty
-- in scope where it is defined:
universe u w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev spaceProperty
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u)) :
    MorphismProperty (AlgebraicSpaces B S hS) :=
  fun _ _ g => P g.hom
```

```lean
-- CategoryTheory.CatFiberedInGroupoids  (possible match)
-- in scope where it is defined:
universe v₁ v₂ u₁ u₂
variable {𝒞 : Type u₁} [Category.{v₁} 𝒞]
abbrev CatFiberedInGroupoids (𝒞 : Type u₁) [Category.{v₁} 𝒞] :=
  Bicategory.InducedBicategory (BasedCategory.{v₂, u₂} 𝒞)
    (Subtype.val (p := fun 𝒳 : BasedCategory.{v₂, u₂} 𝒞 ↦ 𝒳.p.IsFiberedInGroupoids))
```

```lean
-- AlgebraicGeometry.AlgebraicSpaces
-- in scope where it is defined:
universe v u
abbrev AlgebraicSpaces (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S) :=
  ObjectProperty.FullSubcategory
    (fun F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u => IsAlgebraicSpace B S hS F)
```

```lean
-- AlgebraicGeometry.BigFppfOver.toScheme
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev toScheme : BigFppfOver B S hS ⥤ Scheme.{u} :=
  forget B S hS ⋙ B.inclusion
```

```lean
-- AlgebraicGeometry.BigFppfOver.topology
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev topology : GrothendieckTopology (BigFppfOver B S hS) :=
  B.topology.over (B.obj hS)
```

```lean
-- AlgebraicGeometry.CoveringSupportedOn
-- in scope where it is defined:
universe u v
def CoveringSupportedOn {κ : Cardinal.{u}} (S₀ : Set Scheme.{u})
    (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.1.1 ∈ S₀ ∧ ∀ i, (E.2.X i).1 ∈ S₀
```

```lean
-- AlgebraicGeometry.IsFppfCovering
-- in scope where it is defined:
universe u v
def IsFppfCovering {κ : Cardinal.{u}} (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.2.presieve₀ ∈ Scheme.fppfPrecoverage.comap (schemeBelowInclusion κ) E.1
```

```lean
-- AlgebraicGeometry.SchemeBelow
-- in scope where it is defined:
universe u
public abbrev SchemeBelow (κ : Cardinal.{u}) := (schemeSizeBelow κ).FullSubcategory
```

```lean
-- AlgebraicGeometry.Space.HoldsOnEveryEtaleChart
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev HoldsOnEveryEtaleChart (f : F ⟶ G) : Prop :=
  ∀ (U V : BigFppfOver B S hS)
      (a : yoneda.obj U ⟶ F) (b : yoneda.obj V ⟶ G) (h : U ⟶ V),
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf a →
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf b →
    yoneda.map h ≫ b = a ≫ f →
    P ((BigFppfOver.toScheme B S hS).map h)
```

```lean
-- AlgebraicGeometry.Space.points
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev points : Type (u + 1) :=
  Quot (FieldValuedPoint.HasCommonExtension B S hS F)
```

```lean
-- AlgebraicGeometry.Space.pointsMap
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable def pointsMap {G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
    (α : F ⟶ G) : points B S hS F → points B S hS G :=
  Quot.map (FieldValuedPoint.map B S hS F α)
    (fun _ _ h ↦ FieldValuedPoint.hasCommonExtension_map B S hS F α h)
```

```lean
-- AlgebraicGeometry.Stack.IsRelativelySmooth
-- in scope where it is defined:
universe u v w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsRelativelySmooth
    {𝒳 𝒴 : CatFiberedInGroupoids.{u, v, u + 1, w} (BigFppfOver B S hS)} (f : 𝒳 ⟶ 𝒴) : Prop :=
  ∃ hf : IsRepresentableByAlgebraicSpaces B S hS f.hom,
    HasRelativeProperty.{u, v, w, u} B S hS (Space.smoothMorphismProperty B S hS) f hf
```

```lean
-- AlgebraicGeometry.Stack.IsSurjectiveOnObjects
-- in scope where it is defined:
universe u uX uY uZ vX vY vZ v w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def IsSurjectiveOnObjects
    {X : Type uX} [Category.{vX} X] {Y : Type uY} [Category.{vY} Y]
    (pX : X ⥤ BigFppfOver B S hS) (pY : Y ⥤ BigFppfOver B S hS) (F : X ⥤ Y) : Prop :=
  ∀ (U : BigFppfOver B S hS), IsFieldObject B S hS U →
    ∀ (y : Y), pY.obj y = U →
      ∃ (V : BigFppfOver B S hS),
        IsFieldObject B S hS V ∧
          ∃ (f : V ⟶ U) (x : X), pX.obj x = V ∧
            ∃ α : F.obj x ⟶ y, pY.IsHomLift f α
```

```lean
-- AlgebraicGeometry.Stack.associatedMap
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def associatedMap
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (a : F ⟶ G) :
    {f : fibredCategory B S hS F ⟶ fibredCategory B S hS G //
      ∀ x : (fibredCategory B S hS F).val.obj,
      HEq ((CatFiberedInGroupoids.homFunctor f).obj x).fiber
          (Discrete.mk (a.app (Opposite.op x.base)
            (Discrete.as (show Discrete (F.obj (Opposite.op x.base)) from x.fiber))))} := by
  let f : (fibredCategory B S hS F).val.obj ⥤ (fibredCategory B S hS G).val.obj :=
    { obj X := ⟨X.base, Discrete.mk (a.app (Opposite.op X.base) X.fiber.as)⟩
      map {X Y} g := {
        base := g.base
        fiber := Discrete.eqToHom (by
          calc
            a.app (Opposite.op X.base) X.fiber.as =
                a.app (Opposite.op X.base)
                  (F.map g.base.op Y.fiber.as) :=
                    congrArg (a.app (Opposite.op X.base)) (Discrete.eq_of_hom g.fiber)
            _ = G.map g.base.op (a.app (Opposite.op Y.base) Y.fiber.as) := by
                    have hn := congrFun
                      (congrArg (fun q => TypeCat.homEquiv q) (a.naturality g.base.op))
                      Y.fiber.as
                    simpa only [TypeCat.homEquiv_apply, ConcreteCategory.comp_apply] using hn) }
      map_id X := by
        refine Pseudofunctor.CoGrothendieck.Hom.ext _ _ (by rfl) ?_
        apply Discrete.hom_eq
      map_comp f₁ f₂ := by
        refine Pseudofunctor.CoGrothendieck.Hom.ext _ _ (by rfl) ?_
        apply Discrete.hom_eq }
  let bf : (fibredCategory B S hS F).val ⥤ᵇ (fibredCategory B S hS G).val := ⟨f, rfl⟩
  exact ⟨(CatFiberedInGroupoids.homEquivBasedFunctor _ _).symm bf, fun _ => HEq.rfl⟩
```

```lean
-- AlgebraicGeometry.Stack.fibredCategory
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def fibredCategory
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) :
    CatFiberedInGroupoids (BigFppfOver B S hS) :=
  CatFiberedInGroupoids.mk (presheafOfGroupoids (F ⋙ typeToGrpd))
    (isFiberedInGroupoids_presheafOfGroupoids (F ⋙ typeToGrpd))
```

```lean
-- CategoryTheory.CatFiberedInGroupoids.homFunctor
-- in scope where it is defined:
universe v₁ v₂ u₁ u₂
variable {𝒞 : Type u₁} [Category.{v₁} 𝒞]
variable {P : BasedCategory.{v₂, u₂} 𝒞 → Prop}
  {𝒳 𝒴 : Bicategory.InducedBicategory (BasedCategory.{v₂, u₂} 𝒞) (Subtype.val (p := P))}
abbrev homFunctor (G : 𝒳 ⟶ 𝒴) : 𝒳.val.obj ⥤ 𝒴.val.obj :=
  G.hom.toFunctor
```

```lean
-- CovBounded
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def CovBounded (IsCov : Covering.{u, v, w} C → Prop) (κ : Cardinal.{w}) (𝒰 : Covering C) : Prop :=
  IsCov 𝒰 ∧ #𝒰.2.I₀ ≤ κ
```

```lean
-- Covering
-- in scope where it is defined:
universe u v w
abbrev Covering (C : Type u) [Category.{v} C] : Type (max u v (w + 1)) :=
  (U : C) × PreZeroHypercover.{w} U
```

30 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
<<<<< END packet W10 (tag 06FP) >>>>>

<<<<< BEGIN blind answer, claude, packet W10 >>>>>
**Verdicts**

- **Declaration 1: states it**, conditional on the unshown definitions meaning what their names say.
- **Declaration 2: falls short.** It needs `[(spaceProperty B S hS P).IsStableUnderBaseChange]`, i.e. P stable under arbitrary base change, which the tag does not assume.
- **Together: yes, they state the tag, but only because Declaration 1 does so alone.** Declaration 2 contributes nothing toward it.

**Declaration 1**

- **Hypotheses on P.** `hP` has three fields: precomposition with smooth maps, base change along smooth maps, and locality at points via smooth charts. These are the three clauses of the Descent on Spaces definition as I recall it; the packet cites that definition but does not reproduce it. `hcomp` is stability under composition, quantified only over algebraic spaces, exactly as in the tag.
- **Objects.** 𝒳, 𝒴, 𝒵 are assumed to be algebraic stacks, as in the tag.
- **Property.** `HasPropertyOnSomeSmoothDiagram` is condition (2) of the lemma: some 2-commutative square with U, V algebraic spaces, `a` and `b` smooth, `a` surjective, and `P h`. Definition P is "the equivalent conditions of the lemma hold", so using (2) in both hypotheses and conclusion is the tag's property.
- **Conclusion.** It is stated for `f ≫ g`, which is g ∘ f.

**Declaration 2**

- **Extra hypothesis.** The instance is Mathlib's stability under every pullback square in `AlgebraicSpaces B S hS`, with no smoothness condition on the base-change map. The tag gives only base change along smooth maps.
- **Not implied by the tag's hypotheses.** Take P(X → Y) to mean "X is reduced". It is smooth local on the source-and-target and stable under composition. It is not stable under base change: pulling back t ↦ t² on the affine line along the origin gives Spec k[t]/(t²). So the tag covers this P and Declaration 2 does not.
- **What it drops.** It omits the locality clause, the smooth base-change clause and the algebraic-stack hypotheses, keeping only `hprecomp` and `hcomp`. Those omissions make it more general and are not shortfalls.
- **Net.** It is incomparable with the tag: a correct variant under a different hypothesis set, not a statement of the tag.

**Narrowest conclusion and what would change it**

The comparison is of statement shape against the shown definitions only. Declaration 1 would move to "falls short" if:

- `IsAlgebraicStack`, `IsRepresentableByAlgebraicSpaces`, `HasRelativeProperty`, `Space.smoothMorphismProperty` or `IsFieldObject` (all unshown) is stronger than or different from the Stacks notion;
- the Descent on Spaces definition is weaker than the Lean structure `IsSmoothLocalOnSourceAndTarget`;
- the project's rendering of Definition P is a different predicate with no equivalence to condition (2) available.

Declaration 2 would move to "states it" if the instance were replaced by base change along smooth maps only (`pullbackSnd_of_smooth`). The standard argument only ever base-changes along smooth maps, so that weaker hypothesis should suffice.
<<<<< END blind answer, claude, packet W10 >>>>>

<<<<< BEGIN blind answer, astra, packet W10 >>>>>
| Declaration | Verdict | Reason |
|---|---|---|
| 1 | **States it.** | With `hP` expressing smooth locality and `hcomp` expressing composition stability on algebraic spaces, it concludes that `f ≫ g` has the induced property. `HasPropertyOnSomeSmoothDiagram` matches condition (2) of the cited lemma. It requires a square commuting up to isomorphism, with smooth vertical maps, a surjective source map, and a top map having `P`. |
| 2 | **Falls short.** | `hprecomp` follows from `hP.precomp`. The extra hypothesis is `(spaceProperty B S hS P).IsStableUnderBaseChange`, which requires stability under **arbitrary** base change. The locality field `pullbackSnd_of_smooth` provides stability under **smooth** base change. Declaration 2 requires the stronger hypothesis even when specialized to algebraic stacks. |

**Together, yes.** Declaration 1 states the tag on the packet’s reading of `IsSmoothLocalOnSourceAndTarget`.

The packet cites the external definition of smooth locality without reproducing it. A mismatch that made `hP` stronger than the cited condition would change the first verdict. A derivation of arbitrary base-change stability from the tag’s hypotheses would change the second.
<<<<< END blind answer, astra, packet W10 >>>>>

<<<<< BEGIN packet W13 (tag 0827) >>>>>
# Packet W13

## Question

The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment the declaration is offered as
stating the whole tag.

Judge each declaration separately. For each one, say whether its statement, read alone, states
what it is offered for:
- states it: the tag (or the named part), or something more general;
- falls short: it needs a hypothesis the tag does not have, or leaves out a clause, or concludes
  something weaker or different;
- cannot determine from this packet.

For falls short, name the hypothesis, the clause or the conclusion. Then say in one line whether
the declarations taken together state the tag. State the narrowest conclusion your evidence
supports and what would change your verdict.

The proofs are machine-checked and are not in question. Proofs, comments and docstrings have been removed.

## Stacks Project statement (tag 0827)

```tex
\begin{lemma}
\label{lemma-descend-opens}
Notation and assumptions as in Situation \ref{situation-descent}.
For any quasi-compact open subspace $U \subset X$ there exists an $i$
and a quasi-compact open $U_i \subset X_i$ whose inverse image in $X$ is $U$.
\end{lemma}
```

### Statements it refers to

`spaces-limits-situation-descent`:

```tex
\begin{situation}
\label{situation-descent}
Let $S$ be a scheme. Let $X = \lim_{i \in I} X_i$ be the limit of a directed
inverse system of algebraic spaces over $S$ with affine transition morphisms
(Lemma \ref{lemma-directed-inverse-system-has-limit}).
We assume that $X_i$ is quasi-compact and quasi-separated for all $i \in I$.
We also choose an element $0 \in I$.
\end{situation}
```

`spaces-limits-lemma-directed-inverse-system-has-limit`:

```tex
\begin{lemma}
\label{lemma-directed-inverse-system-has-limit}
Let $S$ be a scheme. Let $I$ be a directed set.
Let $(X_i, f_{ii'})$ be an inverse system over $I$
in the category of algebraic spaces over $S$.
If the morphisms $f_{ii'} : X_i \to X_{i'}$ are affine, then the
limit $X = \lim_i X_i$ (as an fppf sheaf) is an algebraic space.
Moreover,
\begin{enumerate}
\item each of the morphisms $f_i : X \to X_i$ is affine,
\item for any $i \in I$ and any morphism of algebraic spaces
$T \to X_i$ we have
$$
X \times_{X_i} T = \lim_{i' \geq i} X_{i'} \times_{X_i} T.
$$
as algebraic spaces over $S$.
\end{enumerate}
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0827 (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.Space
open CategoryTheory CategoryTheory.Limits Cardinal
universe u
attribute [local instance] pointTopology
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {I : Type u} [Category.{u} I] [IsCofiltered I]
  (D : I ⥤ (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
```

```lean
@[stacks 0827]
theorem exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq (hSize : #I < B.cutoff.ord.cof)
    (hHomSize : ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f))
    (U : Subfunctor (limit D)) (hU : IsOpenSubspace B S hS U)
    (hUqc : IsQuasiCompactSpace B S hS U.toFunctor) :
    ∃ (i : I) (V : Subfunctor (D.obj i)), IsOpenSubspace B S hS V ∧
      IsQuasiCompactSpace B S hS V.toFunctor ∧ V.preimage (limit.π D i) = U
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 0827]
theorem exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq_of_isSiteSmall (hb : IsSiteSmall B S
    hS D)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f))
    (U : Subfunctor (limit D)) (hU : IsOpenSubspace B S hS U)
    (hUqc : IsQuasiCompactSpace B S hS U.toFunctor) :
    ∃ (i : I) (V : Subfunctor (D.obj i)), IsOpenSubspace B S hS V ∧
      IsQuasiCompactSpace B S hS V.toFunctor ∧ V.preimage (limit.π D i) = U
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.BigFppfOver
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev BigFppfOver := Over (B.obj hS)
```

```lean
-- AlgebraicGeometry.BigFppfSite
-- in scope where it is defined:
universe u v
structure BigFppfSite where
  
  initialSchemes : Set Scheme.{u}
  
  initialSchemes_small : Small.{u} initialSchemes
  
  cutoff : Cardinal.{u}
  
  aleph0_lt_cutoff : ℵ₀ < cutoff
  

  cutoff_isStrongPrelimit : Cardinal.IsStrongPrelimit cutoff
  
  aleph0_lt_cutoff_cof : ℵ₀ < cutoff.ord.cof
  
  initialSchemes_mem : ∀ X ∈ initialSchemes, X.size < cutoff
  
  initialCoverings : Set (Covering (SchemeBelow cutoff))
  
  initialCoverings_small : Small.{u + 1} initialCoverings
  

  initialCoverings_supported :
    ∀ E ∈ initialCoverings, CoveringSupportedOn initialSchemes E
  
  coveringBound : Cardinal.{u + 1}
  
  coveringOrdinal : Ordinal.{u + 1}
  
  coveringOrdinal_isSuccLimit : Order.IsSuccLimit coveringOrdinal
  
  initialCoverings_mem : ∀ E ∈ initialCoverings,
    CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E
  
  coverings_isSite : IsSite (CovBounded (IsFppfCovering (κ := cutoff)) coveringBound)
  
  fppf_has_representative : ∀ E : Covering (SchemeBelow cutoff), IsFppfCovering E →
    ∃ E' : Covering (SchemeBelow cutoff),
      CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E' ∧ Covering.CombEquiv E E'
```

```lean
-- AlgebraicGeometry.IsAlgebraicSpace
-- in scope where it is defined:
universe u
structure IsAlgebraicSpace (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) : Prop where
  
  isSheaf : Presheaf.IsSheaf (BigFppfOver.topology B S hS) F
  
  diagonal_representable : yoneda.relativelyRepresentable (diag F)
  
  exists_atlas : ∃ (U : BigFppfOver B S hS) (f : yoneda.obj U ⟶ F),
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Surjective.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Etale.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f
```

```lean
-- AlgebraicGeometry.Space.IsAffineHom
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsAffineHom {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (f : F ⟶ G) : Prop :=
  ∀ (Z : BigAffineFppf B S hS)
    (g : yoneda.obj ((BigAffineFppf.inclusion B S hS).obj Z) ⟶ G),
    ∃ (W : BigAffineFppf B S hS)
      (p : yoneda.obj ((BigAffineFppf.inclusion B S hS).obj W) ⟶ F)
      (q : (BigAffineFppf.inclusion B S hS).obj W ⟶
        (BigAffineFppf.inclusion B S hS).obj Z), IsPullback p (yoneda.map q) f g
```

```lean
-- AlgebraicGeometry.Space.IsOpenSubspace
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsOpenSubspace {F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (G : Subfunctor F) : Prop :=
  IsAlgebraicSpace B S hS G.toFunctor ∧ IsOpenImmersion B S hS G.ι
```

```lean
-- AlgebraicGeometry.Space.IsQuasiCompactSpace
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsQuasiCompactSpace (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) : Prop :=
  ∃ (U : BigFppfOver B S hS) (f : yoneda.obj U ⟶ F),
    CompactSpace ((BigFppfOver.toScheme B S hS).obj U) ∧
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Surjective.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf f ∧
    IsEtale B S hS f
```

```lean
-- AlgebraicGeometry.Space.IsSiteSmall
-- in scope where it is defined:
universe u
variable {J : Type u} [Category.{u} J] [IsCofiltered J]
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
def Space.IsSiteSmall (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S) {I : Type u}
    [Category.{u} I] (D : I ⥤ (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) : Prop :=
  (#I < B.cutoff.ord.cof ∧ ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof) ∨
    ∀ ⦃i j : I⦄ (f : i ⟶ j), Mono (D.map f)
```

```lean
-- AlgebraicGeometry.BigAffineFppf
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev BigAffineFppf := (IsAffineOver B S hS).FullSubcategory
```

```lean
-- AlgebraicGeometry.BigAffineFppf.inclusion
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev inclusion : BigAffineFppf B S hS ⥤ BigFppfOver B S hS :=
  (IsAffineOver B S hS).ι
```

```lean
-- AlgebraicGeometry.BigFppfOver.toScheme
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev toScheme : BigFppfOver B S hS ⥤ Scheme.{u} :=
  forget B S hS ⋙ B.inclusion
```

```lean
-- AlgebraicGeometry.BigFppfOver.topology
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev topology : GrothendieckTopology (BigFppfOver B S hS) :=
  B.topology.over (B.obj hS)
```

```lean
-- AlgebraicGeometry.CoveringSupportedOn
-- in scope where it is defined:
universe u v
def CoveringSupportedOn {κ : Cardinal.{u}} (S₀ : Set Scheme.{u})
    (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.1.1 ∈ S₀ ∧ ∀ i, (E.2.X i).1 ∈ S₀
```

```lean
-- AlgebraicGeometry.IsFppfCovering
-- in scope where it is defined:
universe u v
def IsFppfCovering {κ : Cardinal.{u}} (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.2.presieve₀ ∈ Scheme.fppfPrecoverage.comap (schemeBelowInclusion κ) E.1
```

```lean
-- AlgebraicGeometry.SchemeBelow
-- in scope where it is defined:
universe u
public abbrev SchemeBelow (κ : Cardinal.{u}) := (schemeSizeBelow κ).FullSubcategory
```

```lean
-- AlgebraicGeometry.Space.IsEtale
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsEtale {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (f : F ⟶ G) : Prop :=
  ∀ (U : BigFppfOver B S hS) (φ : yoneda.obj U ⟶ F),
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf φ →
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf (φ ≫ f)
```

```lean
-- AlgebraicGeometry.Space.IsOpenImmersion
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsOpenImmersion {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (f : F ⟶ G) : Prop :=
  (MorphismProperty.presheaf (MorphismProperty.inverseImage
    (@AlgebraicGeometry.IsOpenImmersion.{u} : MorphismProperty Scheme.{u})
    (BigFppfOver.toScheme B S hS))) f
```

```lean
-- CovBounded
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def CovBounded (IsCov : Covering.{u, v, w} C → Prop) (κ : Cardinal.{w}) (𝒰 : Covering C) : Prop :=
  IsCov 𝒰 ∧ #𝒰.2.I₀ ≤ κ
```

```lean
-- Covering
-- in scope where it is defined:
universe u v w
abbrev Covering (C : Type u) [Category.{v} C] : Type (max u v (w + 1)) :=
  (U : C) × PreZeroHypercover.{w} U
```

```lean
-- Covering.CombEquiv
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def CombEquiv (𝒰 𝒱 : Covering.{u, v, w} C) : Prop :=
  ∃ h : 𝒰.1 = 𝒱.1, PreZeroHypercover.CombinatoriallyEquivalent (h ▸ 𝒰.2) 𝒱.2
```

```lean
-- IsSite
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def IsSite (IsCov : Covering.{u, v, w} C → Prop) : Prop :=
  IsoCond IsCov ∧ CompositionCond IsCov ∧ BaseChangeCond IsCov
```

```lean
-- AlgebraicGeometry.BigEtaleSite.Contains  (matched by name after a dot)
-- in scope where it is defined:
universe u
public abbrev Contains (B : BigEtaleSite.{u}) (X : AlgebraicGeometry.Scheme.{u}) : Prop :=
  X.size < B.cutoff
```

```lean
-- AlgebraicGeometry.BigEtaleSite.obj  (matched by name after a dot)
-- in scope where it is defined:
universe u
public abbrev obj (B : BigEtaleSite.{u}) (X : AlgebraicGeometry.Scheme.{u})
    (hX : B.Contains X) : B.Scheme := ⟨X, hX⟩
```

```lean
-- AlgebraicGeometry.BigFppfSite.Contains  (matched by name after a dot)
-- in scope where it is defined:
universe u v
abbrev Contains (B : BigFppfSite.{u}) (X : Scheme.{u}) : Prop := X.size < B.cutoff
```

```lean
-- AlgebraicGeometry.BigFppfSite.obj  (matched by name after a dot)
-- in scope where it is defined:
universe u v
def obj (B : BigFppfSite.{u}) {X : Scheme.{u}} (hX : B.Contains X) : B.Schemes := ⟨X, hX⟩
```

12 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
<<<<< END packet W13 (tag 0827) >>>>>

<<<<< BEGIN blind answer, claude, packet W13 >>>>>
**Verdicts**

- **Declaration 1: falls short.** It needs `hSize : #I < B.cutoff.ord.cof` (with `hHomSize`, the same bound on hom-sets), and tag 0827 and its Situation put no cardinality bound on the index set.
- **Declaration 2: falls short.** It needs `hb : IsSiteSmall B S hS D`, which the tag does not have.
- **Together:** no. Declaration 1 is the first-disjunct case of Declaration 2, so together they state the tag only for systems satisfying `IsSiteSmall`.

**Declaration 1**

- For a directed set, `hHomSize` is automatic, since hom-sets have at most one element and `ℵ₀ < cutoff.ord.cof`. The real extra hypothesis is `hSize`.
- The conclusion is the tag's: an index `i` and a quasi-compact open subspace `V` of `D.obj i` with `V.preimage (limit.π D i) = U`.
- It is more general than the tag in two ways: it drops the assumption that each `X_i` is quasi-compact and quasi-separated, and it allows a cofiltered category rather than a directed set.

**Declaration 2**

- `IsSiteSmall` is a disjunction: either the two size bounds of Declaration 1, or every transition map `D.map f` is a monomorphism.
- This is weaker than Declaration 1's hypothesis, so Declaration 2 implies Declaration 1. It also covers, for example, a constant system over an arbitrarily large index set.
- Neither disjunct follows from `hD` and `hAffine`. A system with a large index set and non-injective affine transition maps is in the tag's Situation and is not covered.

**Narrowest conclusion**

Each declaration states tag 0827 restricted to systems that are small relative to the site `B` (Declaration 2: small, or with monomorphic transition maps), and is otherwise at least as general as the tag. The shortfall is a set-theoretic size condition, not a geometric one, and it is visible in the binders, so it does not depend on the 12 definitions not shown.

I read "algebraic space", "open subspace", "quasi-compact" and "affine" from the visible definitions, which look like the Stacks ones. `IsAffineOver`, the site topology and `Scheme.size` are among the definitions not shown, so I could not check those.

**What would change the verdict**

- **Review standard:** the Stacks Project states no bound because of its standing convention that all schemes lie in a chosen big fppf site, which can be enlarged. If a bound against the site's cutoff counts as part of that convention rather than as a hypothesis, both declarations state the tag, and more generally.
- **Change of site:** a comparison theorem letting one pass to a larger `B` for a given system would close the gap. None is in the packet, and both statements fix `B` before `D`.
- **Not a proof gap:** I expect the bound cannot simply be dropped over a fixed site, because the limit presheaf of an over-large system only sees test schemes inside the site. That is my own reasoning, not something the packet shows.
<<<<< END blind answer, claude, packet W13 >>>>>

<<<<< BEGIN blind answer, astra, packet W13 >>>>>
1. **Declaration 1 falls short.** For the chosen site `B`, it requires both `#I` and every `#(i ⟶ j)` to be strictly below `B.cutoff.ord.cof`. For a directed set viewed as an inverse indexing category, each hom-set has at most one element, so the hom-set bound is automatic. Tag 0827 places no corresponding bound on `#I`.

2. **Declaration 2 falls short.** Unfolding `IsSiteSmall`, it requires either both bounds from Declaration 1 or that every transition map be a monomorphism. Tag 0827 allows directed sets of unrestricted size and assumes only that the transition maps are affine. Affine morphisms need not be monomorphisms.

Both declarations give the full requested conclusion under their hypotheses. They produce a quasi-compact open `V` at a stage `i` with `V.preimage (limit.π D i) = U`. Allowing cofiltered index categories and omitting the stagewise quasi-compactness and quasi-separatedness assumptions broadens their scope in those respects.

**Together, they fall short.** Declaration 2 already covers every case of Declaration 1.

The verdict concerns these two statements read alone. A result showing that every system in tag 0827 admits a choice of site or indexing presentation satisfying the bounds, with the limit, stage opens and their inverse images preserved, would establish full coverage by reduction. The packet supplies no such result.
<<<<< END blind answer, astra, packet W13 >>>>>

<<<<< BEGIN packet W19 (tag 0A3M) >>>>>
# Packet W19

## Question

The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment the declaration is offered as
stating the whole tag.

Judge each declaration separately. For each one, say whether its statement, read alone, states
what it is offered for:
- states it: the tag (or the named part), or something more general;
- falls short: it needs a hypothesis the tag does not have, or leaves out a clause, or concludes
  something weaker or different;
- cannot determine from this packet.

For falls short, name the hypothesis, the clause or the conclusion. Then say in one line whether
the declarations taken together state the tag. State the narrowest conclusion your evidence
supports and what would change your verdict.

The proofs are machine-checked and are not in question. Proofs, comments and docstrings have been removed.

## Stacks Project statement (tag 0A3M)

```tex
\begin{lemma}
\label{lemma-top-cohomology-coherent}
Let $X$ be a separated scheme of finite type over a field $k$.
Let $\mathcal{F}$ be a coherent sheaf of $\mathcal{O}_X$-modules.
Then $\dim_k H^d(X, \mathcal{F}) < \infty$ where $d = \dim(X)$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0A3M (5)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
universe u
variable (k : Type u) [Field k] {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
```

```lean
@[stacks 0A3M "the case `dim X = 0`, in every degree and without the separatedness hypothesis"]
theorem finiteDimensional_cohomologyOverField_of_finiteType_of_dimension_zero
    [LocallyOfFiniteType f] [QuasiCompact f] (hdim : topologicalKrullDim (X : Type u) = 0)
    (F : X.Modules) [F.IsCoherent] (n : ℕ) :
    FiniteDimensional k (cohomologyOverField k f F n)
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 0A3M "the case of an affine `X`"]
theorem finiteDimensional_topCohomology_of_isAffine [IsAffine X] [LocallyOfFiniteType f]
    [QuasiCompact f] [IsSeparated f] (F : X.Modules) [F.IsCoherent] (d : ℕ)
    (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d)
```

### Declaration 3

In scope:

```lean
namespace AlgebraicGeometry
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
universe u
```

```lean
@[stacks 0A3M]
theorem finiteDimensional_cohomologyOverField_topologicalKrullDim (k : Type u) [Field k]
    {X : Scheme.{u}} (f : X ⟶ Spec (.of k)) [LocallyOfFiniteType f] [QuasiCompact f]
    [IsSeparated f] (F : X.Modules) (hF : _root_.SheafOfModules.IsCoherent F) (d : ℕ)
    (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d)
```

### Declaration 4

In scope:

```lean
namespace AlgebraicGeometry.TopDegreeFiniteness
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
universe u
variable (k : Type u) [Field k]
```

```lean
@[stacks 0A3M]
theorem finiteDimensional_topCohomology_of_isSeparated {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
    [LocallyOfFiniteType f] [QuasiCompact f] [IsSeparated f] (F : X.Modules) [F.IsCoherent]
    (d : ℕ) (hd : topologicalKrullDim X = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d)
```

### Declaration 5

In scope:

```lean
namespace AlgebraicGeometry
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
universe u
variable (k : Type u) [Field k]
```

```lean
@[stacks 0A3M "the full statement: for X separated and of finite type over a field k, F a \
  coherent O_X-module and d = dim X, the k-vector space H^d(X, F) is finite-dimensional"]
theorem finiteDimensional_topCohomology_of_isSeparated {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
    [LocallyOfFiniteType f] [QuasiCompact f] [IsSeparated f] (F : X.Modules) [F.IsCoherent]
    (d : ℕ) (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.cohomologyOverField
-- in scope where it is defined:
universe u
public noncomputable def cohomologyOverField (k : Type u) [Field k] {X : Scheme.{u}}
    (f : X ⟶ Spec (.of k)) (F : X.Modules) (n : ℕ) : ModuleCat.{u} k :=
  (ModuleCat.restrictScalars
    ((Scheme.ΓSpecIso (.of k)).inv ≫ f.appLE ⊤ ⊤ (by simp)).hom).obj
    ((SheafOfModules.evaluation X.ringCatSheaf (op (⊤ : X.Opens))).rightDerived n |>.obj F)
```

```lean
-- AlgebraicGeometry.Space.Modules  (matched by name after a dot)
-- in scope where it is defined:
universe u m
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable abbrev Modules (hF : IsAlgebraicSpace B S hS F) := SheafOfModules.{m}
  ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS F hF).O))
```

```lean
-- Modules  (matched by name after a dot)
-- in scope where it is defined:
universe u
abbrev Modules (X : RingedSpace.{u}) : Type _ :=
  SheafOfModules.{u} (ringCatSheaf X)
```

```lean
-- AlgebraicGeometry.BigFppfOver
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev BigFppfOver := Over (B.obj hS)
```

```lean
-- AlgebraicGeometry.BigFppfSite
-- in scope where it is defined:
universe u v
structure BigFppfSite where
  
  initialSchemes : Set Scheme.{u}
  
  initialSchemes_small : Small.{u} initialSchemes
  
  cutoff : Cardinal.{u}
  
  aleph0_lt_cutoff : ℵ₀ < cutoff
  

  cutoff_isStrongPrelimit : Cardinal.IsStrongPrelimit cutoff
  
  aleph0_lt_cutoff_cof : ℵ₀ < cutoff.ord.cof
  
  initialSchemes_mem : ∀ X ∈ initialSchemes, X.size < cutoff
  
  initialCoverings : Set (Covering (SchemeBelow cutoff))
  
  initialCoverings_small : Small.{u + 1} initialCoverings
  

  initialCoverings_supported :
    ∀ E ∈ initialCoverings, CoveringSupportedOn initialSchemes E
  
  coveringBound : Cardinal.{u + 1}
  
  coveringOrdinal : Ordinal.{u + 1}
  
  coveringOrdinal_isSuccLimit : Order.IsSuccLimit coveringOrdinal
  
  initialCoverings_mem : ∀ E ∈ initialCoverings,
    CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E
  
  coverings_isSite : IsSite (CovBounded (IsFppfCovering (κ := cutoff)) coveringBound)
  
  fppf_has_representative : ∀ E : Covering (SchemeBelow cutoff), IsFppfCovering E →
    ∃ E' : Covering (SchemeBelow cutoff),
      CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E' ∧ Covering.CombEquiv E E'
```

```lean
-- AlgebraicGeometry.IsAlgebraicSpace
-- in scope where it is defined:
universe u
structure IsAlgebraicSpace (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) : Prop where
  
  isSheaf : Presheaf.IsSheaf (BigFppfOver.topology B S hS) F
  
  diagonal_representable : yoneda.relativelyRepresentable (diag F)
  
  exists_atlas : ∃ (U : BigFppfOver B S hS) (f : yoneda.obj U ⟶ F),
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Surjective.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Etale.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f
```

```lean
-- AlgebraicGeometry.Space.smallEtaleRingedSite
-- in scope where it is defined:
universe u m
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
def smallEtaleRingedSite (hF : IsAlgebraicSpace B S hS F) : RingedSite.{u + 1, u, u} where
  C := SmallEtale B S hS F
  J := SmallEtale.topology B S hS F
  O := structureSheaf B S hS F hF
```

```lean
-- Stacks.SheafOfModules.Tensor.ringSheaf
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C] {J : GrothendieckTopology C}
  (R : Sheaf J CommRingCat.{w})
def ringSheaf : Sheaf J RingCat.{w} :=
  letI := Stacks.hasSheafCompose_forget₂_commRingCat.{w, v, u} J
  ⟨R.obj ⋙ forget₂ CommRingCat RingCat,
    ((sheafCompose J (forget₂ CommRingCat RingCat)).obj R).property⟩
```

```lean
-- ringCatSheaf
-- in scope where it is defined:
universe u
abbrev ringCatSheaf (X : RingedSpace.{u}) :
    TopCat.Sheaf RingCat.{u} (X : TopCat) :=
  (sheafCompose _ (forget₂ CommRingCat RingCat.{u})).obj X.sheaf
```

```lean
-- AlgebraicGeometry.BigFppfOver.toScheme
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev toScheme : BigFppfOver B S hS ⥤ Scheme.{u} :=
  forget B S hS ⋙ B.inclusion
```

```lean
-- AlgebraicGeometry.BigFppfOver.topology
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev topology : GrothendieckTopology (BigFppfOver B S hS) :=
  B.topology.over (B.obj hS)
```

```lean
-- AlgebraicGeometry.CoveringSupportedOn
-- in scope where it is defined:
universe u v
def CoveringSupportedOn {κ : Cardinal.{u}} (S₀ : Set Scheme.{u})
    (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.1.1 ∈ S₀ ∧ ∀ i, (E.2.X i).1 ∈ S₀
```

```lean
-- AlgebraicGeometry.IsFppfCovering
-- in scope where it is defined:
universe u v
def IsFppfCovering {κ : Cardinal.{u}} (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.2.presieve₀ ∈ Scheme.fppfPrecoverage.comap (schemeBelowInclusion κ) E.1
```

```lean
-- AlgebraicGeometry.RingedSite
-- in scope where it is defined:
universe u v w
structure RingedSite where
  
  C : Type u
  
  [category : Category.{v} C]
  
  J : GrothendieckTopology C
  
  O : Sheaf J CommRingCat.{w}
```

```lean
-- AlgebraicGeometry.SchemeBelow
-- in scope where it is defined:
universe u
public abbrev SchemeBelow (κ : Cardinal.{u}) := (schemeSizeBelow κ).FullSubcategory
```

```lean
-- AlgebraicGeometry.Space.SmallEtale
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev SmallEtale := (IsEtaleChart B S hS F).FullSubcategory
```

```lean
-- AlgebraicGeometry.Space.SmallEtale.topology
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev topology : GrothendieckTopology (SmallEtale B S hS F) :=
  (precoverage B S hS F).toGrothendieck
```

```lean
-- AlgebraicGeometry.Space.structureSheaf
-- in scope where it is defined:
universe v₁ v₂ u₁ u₂ u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
def structureSheaf (_hF : IsAlgebraicSpace B S hS F) :
    Sheaf (SmallEtale.topology B S hS F) CommRingCat.{u} :=
  structureSheaf' B S hS F
```

```lean
-- CovBounded
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def CovBounded (IsCov : Covering.{u, v, w} C → Prop) (κ : Cardinal.{w}) (𝒰 : Covering C) : Prop :=
  IsCov 𝒰 ∧ #𝒰.2.I₀ ≤ κ
```

```lean
-- Covering
-- in scope where it is defined:
universe u v w
abbrev Covering (C : Type u) [Category.{v} C] : Type (max u v (w + 1)) :=
  (U : C) × PreZeroHypercover.{w} U
```

```lean
-- Covering.CombEquiv
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def CombEquiv (𝒰 𝒱 : Covering.{u, v, w} C) : Prop :=
  ∃ h : 𝒰.1 = 𝒱.1, PreZeroHypercover.CombinatoriallyEquivalent (h ▸ 𝒰.2) 𝒱.2
```

```lean
-- IsSite
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def IsSite (IsCov : Covering.{u, v, w} C → Prop) : Prop :=
  IsoCond IsCov ∧ CompositionCond IsCov ∧ BaseChangeCond IsCov
```

```lean
-- AlgebraicGeometry.BigEtaleSite.Contains  (matched by name after a dot)
-- in scope where it is defined:
universe u
public abbrev Contains (B : BigEtaleSite.{u}) (X : AlgebraicGeometry.Scheme.{u}) : Prop :=
  X.size < B.cutoff
```

```lean
-- AlgebraicGeometry.BigEtaleSite.obj  (matched by name after a dot)
-- in scope where it is defined:
universe u
public abbrev obj (B : BigEtaleSite.{u}) (X : AlgebraicGeometry.Scheme.{u})
    (hX : B.Contains X) : B.Scheme := ⟨X, hX⟩
```

2 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
<<<<< END packet W19 (tag 0A3M) >>>>>

<<<<< BEGIN blind answer, claude, packet W19 >>>>>
**Verdict:** none of the five falls short. Each states what it is offered for, on one assumption the packet does not let me check: that `IsCoherent` means coherent.

| # | Offered for | Verdict | Why |
|---|---|---|---|
| 1 | `dim X = 0`, every degree, no separatedness | states it | Exactly what the comment says; `n = 0` gives the tag's `d = 0` case, so it is more general there. |
| 2 | affine `X` | states it | The tag restricted to affine `X`. `IsSeparated f` is the tag's own hypothesis (automatic for affine `X`), not an added one. |
| 3 | whole tag | states it | Same as 5, except coherence is the explicit hypothesis `_root_.SheafOfModules.IsCoherent F`. |
| 4 | whole tag | states it | Same statement as 5 in another namespace; `topologicalKrullDim X` is the same term after coercion. |
| 5 | whole tag | states it | Matches the tag and its own comment clause by clause. |

**Taken together:** yes, the tag is stated; 3, 4 and 5 each do it alone, under the same assumption.

What I checked against the tag:
- **Conclusion:** `cohomologyOverField k f F n` is the n-th right derived functor of global sections on `O_X`-modules, with `k` acting through `k → Γ(X, O_X)`. That is `H^n(X, F)` as a `k`-vector space, and `FiniteDimensional k` is `dim_k < ∞`.
- **Hypotheses:** `LocallyOfFiniteType f` plus `QuasiCompact f` is finite type over `k`, and `IsSeparated f` is separatedness.
- **Sheaf:** `F : X.Modules` is a sheaf of `O_X`-modules. The algebraic-space `Modules` in the packet cannot apply to a scheme, and `cohomologyOverField` forces `SheafOfModules X.ringCatSheaf`.
- **Degree:** `d : ℕ` with `topologicalKrullDim X = d` only excludes empty `X`, where `d = −∞` and the tag says nothing. Nonempty finite-type `k`-schemes have finite dimension, so no case is lost.

**The open point:** `IsCoherent` is not defined in the packet. Declarations 1, 2, 4 and 5 use `F.IsCoherent`; 3 uses `_root_.SheafOfModules.IsCoherent F`. By the packet's rule it is either Mathlib's or one of the two unshown project definitions, and I do not have its body either way. Held strictly to the packet, coherence is the one clause I could not verify.

**What would change the verdict:**
- **Stronger predicate:** if `IsCoherent` demands more than Stacks coherence on finite-type `k`-schemes, every declaration using it falls short on that hypothesis. A weaker predicate would be fine.
- **Two predicates:** if the two spellings are different definitions, 3 must be judged apart from 1, 2, 4 and 5. The combined verdict holds as long as one of them is implied by coherence.
- **Shadowing in 4:** if an unshown definition in `AlgebraicGeometry.TopDegreeFiniteness` shadows a name such as `cohomologyOverField`, 4 would need re-reading. The other four are unaffected.
<<<<< END blind answer, claude, packet W19 >>>>>

<<<<< BEGIN blind answer, astra, packet W19 >>>>>
1. **States it.** When \(\dim X=0\), declaration 1 gives finite-dimensionality for every \(n\in\mathbb N\), including the top degree \(n=0\), without assuming separatedness.
2. **States it.** `IsAffine X` selects the advertised affine case. `LocallyOfFiniteType f` and `QuasiCompact f` together express finite type, and `hd` identifies the cohomological degree with \(\dim X\).
3. **States it.** The declaration assumes separatedness and finite type over \(k\). The explicit argument `hF` supplies coherence, and the conclusion gives finite-dimensionality over \(k\) in degree \(d=\dim X\).
4. **States it.** In `topologicalKrullDim X`, Lean coerces the scheme to its underlying topological space. The coherence hypothesis `[F.IsCoherent]` supplies the same condition as `hF` in declaration 3.
5. **States it.** This gives the same full statement as declaration 4, with the underlying type of \(X\) written explicitly.

In all five declarations, `cohomologyOverField` takes the right derived functor of sections on the largest open and restricts scalars along the map from \(k\). This gives \(H^n(X,F)\) with the required \(k\)-vector space structure.

Every nonempty scheme of finite type over a field has finite natural-number dimension. For the empty scheme, Lean’s dimension is `⊥`. If the tag required a separately specified cohomological degree for the empty scheme, declarations 2–5 would fall short on that case.

**Taken together, yes.** On the reading that \(d\) is a cohomological degree satisfying \(d=\dim X\), declarations 3, 4, and 5 each state the tag independently.
<<<<< END blind answer, astra, packet W19 >>>>>

<<<<< BEGIN packet W30 (tag 0EY1) >>>>>
# Packet W30

## Question

The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment the declaration is offered as
stating the whole tag.

Judge each declaration separately. For each one, say whether its statement, read alone, states
what it is offered for:
- states it: the tag (or the named part), or something more general;
- falls short: it needs a hypothesis the tag does not have, or leaves out a clause, or concludes
  something weaker or different;
- cannot determine from this packet.

For falls short, name the hypothesis, the clause or the conclusion. Then say in one line whether
the declarations taken together state the tag. State the narrowest conclusion your evidence
supports and what would change your verdict.

The proofs are machine-checked and are not in question. Proofs, comments and docstrings have been removed.

## Stacks Project statement (tag 0EY1)

```tex
\begin{lemma}
\label{lemma-descend-finite-presentation-variant}
For a scheme $T$ denote $\mathcal{C}_T$ the full subcategory of
schemes $W$ over $T$ such that $W$ is quasi-compact and quasi-separated
and such that the structure morphism $W \to T$ is
locally of finite presentation.
Let $S = \lim S_i$ be a directed limit of schemes with affine
transition morphisms. Then there is an equivalence
of categories
$$
\colim \mathcal{C}_{S_i} \longrightarrow \mathcal{C}_S
$$
given by the base change functors.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0EY1 (3)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry
namespace LimitDescent
universe v uI u
open CategoryTheory CategoryTheory.Limits CategoryTheory.InitiallySmall TopologicalSpace
variable {I : Type u} [Category.{u} I] (D : I ⥤ Scheme.{u}) (c : Cone D)
```

```lean
@[stacks 0EY1 "essential surjectivity, arbitrary stages"]
public theorem exists_model_of_locallyOfFinitePresentation
    {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
    (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {i j : Iᵒᵖ} (a : i ⟶ j), IsAffineHom (D.map a)]
    (c : Cone D) (hc : IsLimit c) (X : Over c.pt)
    (hXqc : CompactSpace X.left) (hXqs : QuasiSeparatedSpace X.left)
    (hX : LocallyOfFinitePresentation X.hom) :
    ∃ (i : I) (Xᵢ : Over (D.obj (.op i))),
      CompactSpace Xᵢ.left ∧ QuasiSeparatedSpace Xᵢ.left ∧
        LocallyOfFinitePresentation Xᵢ.hom ∧
        Nonempty (X ≅ (Over.pullback (c.π.app (.op i))).obj Xᵢ)
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry.LimitDescent
universe v u
open CategoryTheory CategoryTheory.Limits Opposite
attribute [local simp] CategoryTheory.Limits.pullback.lift_fst
  CategoryTheory.Limits.pullback.lift_snd CategoryTheory.Limits.pullback.lift_fst_assoc
  CategoryTheory.Limits.pullback.lift_snd_assoc
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
  (c : Cone D) (hc : IsLimit c)
```

```lean
@[stacks 0EY1]
public theorem isEquivalence_baseChangeComparison :
    (baseChangeComparison D c hc).IsEquivalence
```

### Declaration 3

In scope:

```lean
namespace AlgebraicGeometry.LimitDescent
universe v u
open CategoryTheory CategoryTheory.Limits Opposite
attribute [local simp] CategoryTheory.Limits.pullback.lift_fst
  CategoryTheory.Limits.pullback.lift_snd CategoryTheory.Limits.pullback.lift_fst_assoc
  CategoryTheory.Limits.pullback.lift_snd_assoc
attribute [local instance] finallySmall_of_essentiallySmall
```

```lean
@[stacks 0EY1]
public theorem isEquivalence_baseChangeComparison_of_directedSet
    {I : Type u} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)]
    (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
    (c : Cone D) (hc : IsLimit c) :
    (baseChangeComparison D c hc).IsEquivalence
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.LimitDescent.baseChangeComparison
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
  (c : Cone D) (hc : IsLimit c)
noncomputable def baseChangeComparison :
    (colimit (stageDiagram D) : Cat.{max v (u + 1), max v (u + 1)}) ⥤ CatQcqsLfp c.pt :=
  (colimit.desc (stageDiagram D) (limitCocone D c hc)).toFunctor ⋙ AsSmall.down
```

```lean
-- AlgebraicGeometry.LimitDescent.CatQcqsLfp
-- in scope where it is defined:
universe v u
abbrev CatQcqsLfp (T : Scheme.{u}) := (IsQcqsLfp T).FullSubcategory
```

```lean
-- AlgebraicGeometry.LimitDescent.limitCocone
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
  (c : Cone D) (hc : IsLimit c)
noncomputable def limitCocone : Cocone (stageDiagram D) where
  pt := Cat.of (AsSmall.{max v (u + 1)} (CatQcqsLfp c.pt))
  ι :=
    { app := fun j => (toLimit D c hc j ⋙ AsSmall.up).toCatHom
      naturality := fun j j' h => Cat.ext (by
        change Stage.up D (leOfHom h) ⋙ toLimit D c hc j' ⋙ AsSmall.up =
          (toLimit D c hc j ⋙ AsSmall.up) ⋙ 𝟭 _
        rw [Functor.comp_id, ← Functor.assoc, toLimit_up D c hc (leOfHom h)]) }
```

```lean
-- AlgebraicGeometry.LimitDescent.stageDiagram
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
noncomputable def stageDiagram : I ⥤ Cat.{max v (u + 1), max v (u + 1)} where
  obj j := Cat.of (Stage D j)
  map h := (Stage.up D (leOfHom h)).toCatHom
  map_id j := Cat.ext (Stage.up_refl D j)
  map_comp h h' := Cat.ext (Stage.up_trans D (leOfHom h) (leOfHom h'))
```

```lean
-- AlgebraicGeometry.LimitDescent.IsQcqsLfp
-- in scope where it is defined:
universe v u
def IsQcqsLfp (T : Scheme.{u}) : ObjectProperty (Over T) := fun X =>
  CompactSpace X.left ∧ QuasiSeparatedSpace X.left ∧ LocallyOfFinitePresentation X.hom
```

```lean
-- AlgebraicGeometry.LimitDescent.Stage
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
structure Stage (j : I) where
  
  src : I
  
  le : src ≤ j
  
  obj : Over (D.obj (op src))
  
  property : IsQcqsLfp (D.obj (op src)) obj
```

```lean
-- AlgebraicGeometry.LimitDescent.Stage.up
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
noncomputable def Stage.up {j j' : I} (hjj' : j ≤ j') : Stage D j ⥤ Stage D j' where
  obj o := ⟨o.src, o.le.trans hjj', o.obj, o.property⟩
  map {o o'} f := Stage.homMk D (conjIter (stageMap D o.le) (stageMap D o'.le)
    (stageMap D hjj') (stageMap D (o.le.trans hjj')) (stageMap D (o'.le.trans hjj'))
    (stageMap_comp D o.le hjj').symm (stageMap_comp D o'.le hjj').symm f.down)
  map_id _ := Stage.hom_ext D (conjIter_id _ _ _ _ _)
  map_comp _ _ := Stage.hom_ext D (conjIter_comp _ _ _ _ _ _ _ _ _ _ _ _)
```

```lean
-- AlgebraicGeometry.LimitDescent.toLimit
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
  (c : Cone D) (hc : IsLimit c)
noncomputable def toLimit (j : I) : Stage D j ⥤ CatQcqsLfp c.pt where
  obj o := ⟨(Over.pullback (c.π.app (op o.src))).obj o.obj,
    isQcqsLfp_pullback_π D c hc o.src o.property⟩
  map {o o'} f := ObjectProperty.homMk (conjIter (stageMap D o.le) (stageMap D o'.le)
    (c.π.app (op j)) (c.π.app (op o.src)) (c.π.app (op o'.src))
    (c.w (homOfLE o.le).op) (c.w (homOfLE o'.le).op) f.down)
  map_id _ := ObjectProperty.hom_ext _ (conjIter_id _ _ _ _ _)
  map_comp _ _ := ObjectProperty.hom_ext _ (conjIter_comp _ _ _ _ _ _ _ _ _ _ _ _)
```

Any identifier not defined above is Mathlib's or Lean's.
<<<<< END packet W30 (tag 0EY1) >>>>>

<<<<< BEGIN blind answer, claude, packet W30 >>>>>
## Verdicts

| # | Offered for | Verdict |
|---|---|---|
| 1 | essential surjectivity, arbitrary stages | **States it** (slightly more general) |
| 2 | whole tag | **Cannot determine from this packet**; nothing visible falls short |
| 3 | whole tag | **Cannot determine from this packet**, for the same reason as 2 |

**Together:** undetermined for that one reason. If the unseen hom-sets of `Stage D j` are what their usage suggests, Declaration 2 or 3 alone states the tag and Declaration 1 adds only a part of it.

## Declaration 1

- **Hypotheses:** these are the tag's: a nonempty directed preorder, affine transition maps, a limit cone, and `X` over `c.pt` that is quasi-compact, quasi-separated and locally of finite presentation. Nothing is assumed about the stages `S_i`.
- **Conclusion:** there is an `i` and an `Xᵢ` in `C_{S_i}` with `X ≅ Xᵢ ×_{S_i} S` in `Over c.pt`. That is exactly essential surjectivity of the base change functor.
- **`FinallySmall.{u} I`:** this is not an extra hypothesis. For `I : Type u` it holds automatically, which is how Declaration 3 gets it through `finallySmall_of_essentiallySmall`. With `I : Type v` the statement covers more index sets than the tag.

## Declarations 2 and 3

Declaration 3 is Declaration 2 at `v = u`, which is the tag's own setting. Declaration 2 is the universe generalisation. Neither adds a hypothesis the tag lacks.

What the packet shows matches the tag:

- **Codomain:** `CatQcqsLfp c.pt` is exactly `C_S`.
- **Domain, on objects:** `Stage D j` has objects `(src ≤ j, W ∈ C_{S_src})`, and `Stage.up` only relaxes the bound. So the colimit's objects are pairs `(i, W_i ∈ C_{S_i})`.
- **Functor, on objects:** `toLimit` sends such a pair to `W_i ×_{S_i} S`. The essential-surjectivity half is therefore the tag's, and coincides with Declaration 1.
- **Using `Stage D j` instead of `C_{S_j}`:** this is not a defect in itself. Base change is only a pseudofunctor, `Stage` is a strict replacement, and a directed colimit in `Cat` is computed on objects and on morphisms.

What the packet does not show decides the other half:

- **Missing definitions:** the `Category (Stage D j)` instance (hom type, composition), `conjIter`, `stageMap` and `Stage.homMk` are absent.
- **The closing line is wrong here:** it says undefined identifiers are Mathlib's. That cannot hold for `Stage.homMk`, `Stage.hom_ext`, `toLimit_up` or `isQcqsLfp_pullback_π`, which are about project structures. As far as I know, `conjIter` and `stageMap` are not Mathlib names either.
- **Why it matters:** "full and faithful" is the tag's clause only if `Hom_{Stage D j}(o, o')` is `Hom_{S_j}` between the base changes of `o.obj` and `o'.obj` to `S_j`, and `conjIter` is base change conjugated by the canonical pullback isomorphisms.
- **What the usage suggests:** `f.down` is fed to `conjIter (stageMap D o.le) (stageMap D o'.le) …`, and the result is a map between `Over.pullback` objects. That points to the expected definition, but it is an inference.

## Narrowest conclusion and what would change it

- **Supported by the packet:** Declaration 1 states its part. Declarations 2 and 3 assert that a functor out of a colimit whose objects are pairs `(i, W_i)`, acting on objects by base change to `S`, is an equivalence. Their morphism-level content is not pinned down.
- **Would move 2 and 3 to "states it":** the `Category (Stage D j)` instance and `conjIter` being as described above. Then Declaration 3 states the tag exactly and Declaration 2 more generally.
- **Would move 2 and 3 to "falls short":** homs in `Stage D j` being anything else, for example maps over `S_src` not base-changed to `S_j`. Then the domain is not `colim C_{S_i}` and the conclusion is a different full-faithfulness statement.
- **Would change Declaration 1:** only if `Over.pullback` or the three scheme predicates resolved to project-local definitions rather than Mathlib's, which the packet says they do not.
<<<<< END blind answer, claude, packet W30 >>>>>

<<<<< BEGIN blind answer, astra, packet W30 >>>>>
1. **States it for essential surjectivity.** For every \(X\in\mathcal C_S\), Declaration 1 produces an index \(i\), a model \(X_i\in\mathcal C_{S_i}\), and an isomorphism \(X\cong X_i\times_{S_i}S\) over \(S\). The stages \(S_i\) may be arbitrary schemes. For an ordinary small directed index, the identity functor witnesses `FinallySmall.{u} I`. At fixed `u`, the extension to larger indices requires the displayed `FinallySmall` hypothesis.

2. **Cannot determine from this packet.** The target is exactly \(\mathcal C_S\), and `toLimit` pulls each stored model back to \(S\). The source is the colimit of `Stage D j`, whose objects store models from indices \(i\le j\). Pulling each model back to \(S_j\) gives a candidate identification with \(\mathcal C_{S_j}\). The packet leaves open whether this gives an equivalence on morphisms compatible with the transition and limit base-change functors.

3. **Cannot determine from this packet.** Declaration 3 specializes to `I : Type u`, where the size hypothesis is automatic. It asserts equivalence of the same `baseChangeComparison`, so the same identification is needed.

**Together**, the declarations establish essential surjectivity. Whether they state the whole tag remains undetermined. An equivalence identifying the `Stage` colimit with \(\operatorname{colim}_i\mathcal C_{S_i}\) and intertwining the two comparison functors would establish full coverage.
<<<<< END blind answer, astra, packet W30 >>>>>

