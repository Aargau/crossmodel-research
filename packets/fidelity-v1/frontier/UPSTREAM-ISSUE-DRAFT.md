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
