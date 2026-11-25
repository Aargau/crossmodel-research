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
whole tag and takes hypotheses the tag does not have. In every case another declaration has the
same conclusion without them. That the other declaration states the tag in full rests on the
supervisor's source reading: the blind reviewers mostly could not determine it, for lack of
definitions. So these are five candidate annotation fixes. They are not gaps in the
mathematics, and they do not show that the mathematics is complete either. The practical harm
is the unmarked claim: `#stacks_tags` and the website list the conditional theorem as the tag,
and a reviewer moving code to `StacksCore` by tag could pick the wrong one.

| Tag | Declaration, under `StacksFrontier/AlgebraicGeometry/` | What it assumes beyond the tag | Source | Claude, blind | Astra, blind |
| --- | --- | --- | --- | --- | --- |
| 0D01 | `Space.exists_hilbertPresheafModel_isAlgebraicSpace`, `Quot/HilbertFunctorAlgebraicSpace.lean` | The Quot result (`N`, `halg`, `hlfp`: Stacks 09TU) and Hilb ≅ Quot (`e`, `he`: Stacks 0D00). The tag's own hypotheses are bound as `_hfp`, `_hsep`; the docstring says the deduction does not consume them. | falls short | falls short | falls short |
| 0GA1 | `Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow`, `LocalCohomology/BitUniformityII/UniformTorAnnihilation.lean` | `q₀ d c` and `hfilt`: for `i ≥ t` and `q ≥ q₀`, a family `F` of submodules of `Tor_i(M, I^q)` with `F 0 = ⊤`, `F d = ⊥` and `I^c • F k ≤ F (k+1)`. Its docstring: "the geometric input of the source's proof, which is not formalized here". | falls short | falls short | falls short |
| 072E | `Stacks.RelativeCech.exists_modulePushforwardSpectralSequenceData`, `Stacks/Sheaves/Cech/RelativeSpectralSequence/Modules.lean` | `hRightAdjoint` and nine instance hypotheses on Kan extensions, sheafification and enough injectives | falls short | falls short | falls short |
| 060S | `Space.isLocallyProjective_restrictToChartScheme_modulePullback`, `Spaces/LocallyProjectiveEtaleChart.lean` | `hsquare`, the identification of `(f^*G)` on a chart with the pullback of `G` on a chart, and `hqcX`, quasi-coherence of `f^*G`. Its docstring lists three "carried hypotheses"; the third, `hqcY`, is the tag's own quasi-coherence of `G`, asked on charts. The other theorem asks `G.IsQuasicoherentOnSite` instead and drops `hqcX` and `hsquare`. | falls short | falls short | falls short |
| 06FP | `Stack.hasPropertyOnSomeSmoothDiagram_comp_of_precomp`, `Stacks/SmoothLocalMorphismCompGeneral.lean` | Stability of the property under arbitrary base change. The tag's hypothesis gives only smooth base change. This one is a variant with different hypotheses, not an earlier draft. | differs | falls short | falls short |

The twins without those hypotheses: `..._of_isSeparated` (0D01), `..._blowup` (0GA1),
`nonempty_modulePushforwardSpectralSequenceData` (072E), `..._of_isQuasicoherentOnSite` (060S),
`hasPropertyOnSomeSmoothDiagram_comp` (06FP). The blind reviewers mostly could not confirm the
twins either way, for lack of definitions; that is a limit of the packets, not a finding. For
072E both conclusions are `Nonempty (ModulePushforwardSpectralSequenceData …)`; whether that
data type says what the tag says was not checked by anyone.

The 0D01 docstring also says 0D00 and 09TU are "carried as hypotheses because neither is in the
library". Both tags have carriers now. Whether those carriers supply exactly `N`, `halg`,
`hlfp`, `e`, `he` was not checked.

## B. Whole-tag claims with a restriction from the size of the site

Corrected after Astra's review. The first version said these declarations "need the index
category to be smaller than a cardinal". That was the supervisor misreading `IsSiteSmall`. Both
blind reviewers had read it correctly, and the supervisor's summary of them was wrong.

`Space.IsSiteSmall B S hS D` is a disjunction: the index category and its hom-sets are below
`B.cutoff.ord.cof`, or every transition map `D.map f` is a monomorphism.

| Tag | Declarations | What the statements cover |
| --- | --- | --- |
| 0827 | `Space.exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq` (explicit bounds `hSize`, `hHomSize`) and `..._of_isSiteSmall`, both in `Spaces/Limits/DescendOpens.lean` | Systems below the bound, and systems of any size whose transitions are all monomorphisms. Not covered on the fixed site: a system above the bound with a transition that is not a monomorphism. The tag's situation allows affine transitions, which need not be monomorphisms. The Lean statements also drop quasi-compactness and quasi-separatedness of the stages, which is more general. No attribute comment. |
| 086V | `Space.pointTopology_limit` (explicit bounds) and `..._of_isSiteSmall`, in `Spaces/Limits/PointTopology.lean`; `Space.isHomeomorph_pointsLimitComparison`, in `Spaces/Limits/PointsLimitHomeomorph.lean` | The first two identify the topology only. The third gives the homeomorphism of `\|lim D\|` with `lim \|D i\|`, bijection included, under the explicit bounds and decency of the stages. So the tag's full statement is carried only below the bound. None has a comment. |

Open, and checked by nobody here: whether a change of site or a cofinal re-indexing recovers
the cases not covered, and whether the Stacks Project's own convention (a big site chosen to
contain what is in play) makes the bound part of the tag's meaning. Claude's blind reviews
treat it as a modelling choice; Astra's count it as a shortfall. Astra's engineering review
calls these two the strongest mathematical leads in this file, because the restriction
survives across every carrier of the tag.

The bound comes from how the library models the big fppf site; 219 files mention it (text
search, earlier in the day, not rechecked). Elsewhere the library records the same limit in the
attribute (the comment on 09TU says the statement "is false on the size-bounded site" for
arbitrary modules). Here it does not. How many tags this touches was not counted.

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

## E. A tag left on a stand-in, with the real statement untagged (source only)

Tag 08CK: if `K ⊕ L` has tor amplitude in `[a, b]`, so do `K` and `L`.

- The only declaration that claims the whole tag is `Stacks.TorAmplitude.hasTorAmplitude_of_biprod`
  in `StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/Defs.lean`. Its `derivedTensor` is an
  arbitrary bifunctor on `D(𝒪_X)` and `HasTorAmplitude` there is defined relative to it. Nothing in
  the statement ties it to the derived tensor product. The proof uses only that a functor
  preserves split monomorphisms.
- Its docstring and the module notes say the theorem assumes a comparison map, a left-derived-
  functor property and `a ≤ b` (`hab`). None of these is in the statement. The module notes also
  say that quantifying over an arbitrary bifunctor "would make the theorem a statement about
  *some* operation", which is what the statement does.
- The statement at the library's actual derived tensor product exists:
  `hasTorAmplitude_of_biprod` in `.../TorAmplitude/DirectSummands.lean`, line 131, with the
  predicate `HasTorAmplitude X`. It has no `@[stacks]` attribute.
- The two declarations that carry 08CK with part comments (`BiproductSum.lean`) state the
  converse, from the summands to the sum, which the tag does not contain.

So the theorem is true and the right statement is in the library, but the tag points at the
stand-in. The twins screen cannot see this: the correct twin is untagged. It came from a
different filter (`scripts/fidelity_sole.py`): of 75 whole-tag Frontier declarations whose
docstring says something is carried or taken as input, 55 are the only whole-tag carrier of
their tag. The supervisor read the 55 context lines and opened two in the source (08CK, 0H9F).
08CK is confirmed. 0H9F was not resolved, 0FZM was noted and not opened, and most of the 55 are
noise from the phrase match ("nothing is carried", "carried into itself"). Not put to the blind
reviewers.

## The screen that found section A, and how it did

`scripts/fidelity_twins.py` pairs theorems that claim the same whole tag, have the same
conclusion text and differ in the number of explicit binder groups. It flagged 33 pairs on 32
tags; in 16 of the 33 each side has a group the other lacks, so "more" and "fewer" say nothing
about which is stronger (06FP is one of these). All 32 tags were put to both blind reviewers.
Results by tag:

| Outcome | Count | Tags |
| --- | --- | --- |
| Both reviewers: an unmarked shortfall in a whole-tag declaration | 8 | 0D01, 0GA1, 072E, 060S, 06FP (section A); 0827, 086V (B); 009F (C) |
| Both: a shortfall that the attribute comment already declares | 1 | 0BLM |
| The reviewers differ | 3 | 0D3A (Claude: a fibre hypothesis stronger in form; Astra: states it). 05VB (Astra: sheafification instances; Claude: states it). 03FX (Astra: the site bound, on all three declarations; Claude: the two whole-tag ones state it, and the third, which has a comment, names a part the tag does not have) |
| Both: every declaration states what its attribute advertises, the whole tag or the named part (for 0A3M two carriers claim only named cases, and Claude's verdict was conditional on an unseen `IsCoherent`) | 11 | 01XC, 01XD, 05B3, 08E2, 09MW, 0A3M, 0B7K, 0BDD, 0C1I, 0DN2, 0EKS |
| One says states it, the other cannot determine | 6 | 023M, 03RJ, 08B0, 096T, 0AQU, 0EKT |
| Both cannot determine the whole-tag declarations; no shortfall raised | 2 | 0803, 0EY1 |
| One flags a shortfall, the other cannot determine | 1 | 0GBD (Claude: one whole-tag declaration also asks that the property be invariant under isomorphisms of source and target, `hsrc` and `htgt`, which the tag's text presupposes without saying; Astra: cannot determine any of the three) |

Five of the 32 selected tags went to section A. That is a count, not a rate of anything: the
screen was written around 0D01, which is one of its five. On the 11 tags in the fourth row
neither reviewer raised a shortfall. The supervisor had judged nine of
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

The twelve and the thirty-two cannot be compared, and an earlier version of this file compared
them. The twelve were asked whether the declarations together state the tag; the thirty-two
were asked about each declaration. A conditional helper beside a full theorem passes the first
question and fails the second. The twelve were also drawn by the old rule (one file, one
theorem, no part comment), and only eight of them got two "acceptable" verdicts.

## What the whole pass amounts to

- Five candidate annotation fixes (A), one tag left on a stand-in (E), one tag split into
  unmarked parts (C), and two tags whose statements are restricted by the size of the site (B).
- No statement shown to be false or vacuous. No tag shown to be claimed and not proved.
- Nothing in the record shows that two model families found a mathematical defect that one
  reader would have missed. The one place where a second reader changed the record is the
  other way round: Astra's open review caught the supervisor misreporting section B.
- The instrument's clearest success is on itself: showing all carriers and Mathlib
  registrations removed two false accusations against the library (F4, D1).

Astra's review of the approach, and what was changed because of it, is in
`frontier/review-astra/` and in `ENGINEERING.md`.

## Not done

- No Lean build. Every reading here is reading. A proof that depends on `sorryAx` looks the
  same as any other in a statement-only packet.
- Section B was not counted across the library, and section C was looked at on one tag.
- The sole-carrier filter was run on two docstring signals of four; `admits` and `placeholder`
  are not joined yet, and about 50 of its 55 leads were read only as a context line.
- The packets in `frontier/` were built before the builder fixes that followed Astra's review
  (footer wording, the "machine-checked" sentence, carriers that could not be located). They
  were not rebuilt and the nine-packet smoke test was not rerun.
- 009F, 059J, the stale docstrings in section D and the 219-file count were not checked by
  anyone but the supervisor.
- Nothing has been reported to the maintainers.
