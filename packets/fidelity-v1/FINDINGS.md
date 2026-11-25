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
