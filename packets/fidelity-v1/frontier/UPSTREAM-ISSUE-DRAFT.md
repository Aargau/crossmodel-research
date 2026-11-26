# Draft issue for `AxiomMath/Stacks` (not posted)

Status: second draft, for Justin to read. Nothing has been sent. Everything between the two
lines is the proposed issue text. Every declaration, path, binder name and quotation in it was
read from the library at the pinned commit on 24 November 2026; none of it was compiled. The
second draft follows Astra's review (`review-astra/`): softer title, no claim that the
mathematics is covered, the 0827/086V note corrected, 08CK added. A third pass, after the
sole-carrier search, reframed 08CK as "more general" and added the request about `errata.md`.

---

**Title:** Clarify the scope of five bare `@[stacks TAG]` attributes

At commit `f56a316ddf7a930906d88b78d6f9a2668cffd0cf`, the five theorems below carry
`@[stacks TAG]` with no comment, so `#stacks_tags` and the website list each of them as the
tag. Each takes hypotheses that the Stacks statement does not have. In each case another
declaration with the same tag has the same conclusion without them, so this looks like a
labelling matter and not a gap.

The README says an attribute comment records which part of a tag a declaration covers when it
covers only part. A third declaration of tag 0BLM does this for a conditional form:
`@[stacks 0BLM "the unrestricted Stacks 0BLS is carried as a named general hypothesis"]`.

Paths are under `StacksFrontier/AlgebraicGeometry/`.

| Tag | Theorem with the bare attribute | Hypotheses beyond the tag | Theorem without them |
| --- | --- | --- | --- |
| 0D01 | `AlgebraicGeometry.Space.exists_hilbertPresheafModel_isAlgebraicSpace` in `Quot/HilbertFunctorAlgebraicSpace.lean` | `D`, `N`, `halg`, `hlfp` (Stacks 09TU) and `e`, `he` (Stacks 0D00). The docstring says the deduction does not consume the tag's own `_hfp`, `_hsep`. | `..._of_isSeparated` in `Quot/HilbertFunctorAlgebraicSpaceOfSeparated.lean` |
| 0GA1 | `Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow` in `LocalCohomology/BitUniformityII/UniformTorAnnihilation.lean` | `q₀ d c` and `hfilt`: submodules `F` of `Tor_i(M, I^q)` with `F 0 = ⊤ ∧ F d = ⊥ ∧ ∀ k, I ^ c • F k ≤ F (k + 1)` | `..._blowup` in `LocalCohomology/BitUniformityII/TorAnnihilationBlowup.lean` |
| 072E | `Stacks.RelativeCech.exists_modulePushforwardSpectralSequenceData` in `Stacks/Sheaves/Cech/RelativeSpectralSequence/Modules.lean` | `hRightAdjoint` and nine instance arguments (pointwise Kan extensions, sheafification, `WEqualsLocallyBijective`, enough injectives) | `nonempty_modulePushforwardSpectralSequenceData` in `Stacks/Sheaves/Cech/ModulePushforwardSpectralSequence.lean` |
| 060S | `AlgebraicGeometry.Space.isLocallyProjective_restrictToChartScheme_modulePullback` in `Spaces/LocallyProjectiveEtaleChart.lean` | `hqcX` (quasi-coherence of `f^*G`) and `hsquare` (the base-change identity on charts). It asks quasi-coherence of `G` on charts (`hqcY`); the other theorem asks `G.IsQuasicoherentOnSite`. | `..._of_isQuasicoherentOnSite` in `Spaces/LocallyProjectivePullbackSpaces.lean` |
| 06FP | `AlgebraicGeometry.Stack.hasPropertyOnSomeSmoothDiagram_comp_of_precomp` in `Stacks/SmoothLocalMorphismCompGeneral.lean` | `[(spaceProperty B S hS P).IsStableUnderBaseChange]`: stability under every base change, where the tag's hypothesis gives smooth base change only | `hasPropertyOnSomeSmoothDiagram_comp` in `Stacks/SmoothLocalMorphismComp.lean` |

Notes:

- The docstrings of 0D01, 0GA1 and 060S already say these hypotheses are carried. The 0D01
  docstring says 0D00 and 09TU are carried "because neither is in the library". Both tags have
  declarations now, so that sentence may be out of date.
- 06FP is a different case from the other four. It is a variant, not an earlier draft: it
  drops the three algebraic-stack hypotheses, replaces "smooth local" by stability under smooth
  precomposition, and adds the base-change instance. Its docstring describes this accurately.
  It is neither a special case of the tag nor more general than it.

Suggested fix: give each of the five an attribute comment that names what is carried, as 0BLM
does, or remove the attribute where the other theorem has replaced it.

One more of a related kind:

- 08CK. The only declaration that claims the whole tag is
  `Stacks.TorAmplitude.hasTorAmplitude_of_biprod` in
  `StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/Defs.lean`. Its `derivedTensor` is an
  arbitrary bifunctor, with no hypothesis tying it to the derived tensor product, although the
  docstring and module notes describe such hypotheses (and an `hab`). The statement at the
  library's own derived tensor product is `hasTorAmplitude_of_biprod` in
  `.../TorAmplitude/DirectSummands.lean`, which has no `@[stacks]` attribute. The two
  declarations in `BiproductSum.lean` that carry 08CK with part comments prove the converse
  direction, which the tag does not state. Nothing is missing mathematically: the statement
  for every bifunctor covers the real one. By the README it would carry the comment
  `"more general"`, or the tag could move to the theorem in `DirectSummands.lean`, and the
  docstring in `Defs.lean` could be brought in line with the statement.

A request. 63 files cite an `errata.md`, with entry names and dates, for places where the
library corrects the Stacks text (for example 0DHN, 0EZK, 09RK, 0935, 05UY). There is no such
file in the repository at this commit. Could it be added, or the citations pointed at
something public? For what it is worth, fourteen of those corrections were checked here
against the Stacks text, by hand and by a second model told to break them, and all fourteen
hold up. The notes are available if they are useful. One small thing seen there: the
declarations for 0DHM (`derivedGlobalSectionsIsoOfIsProperHypercovering`) and 0DHP
(`phHypercoveringEtaleSpectralSequenceOfTorsion`) carry bare `@[stacks …]` attributes, while
their statements have the torsion hypothesis and their neighbours for 0DHL and 0DHN record the
correction in the attribute comment.

How these were found: a script paired theorems that carry the same whole tag, have the same
conclusion and differ in explicit hypotheses (33 pairs on 32 tags). The five in the table were
read in the source by one model (Claude) and then checked separately by Claude and by GPT,
each given only the tag text and the declarations with docstrings removed. 08CK came from a
second filter; it was read in the source and then put to GPT with the file pasted. I have not built the library and no proof was
read, so this is a report about statements and labels only.

Two questions from the same pass, which I can file separately if useful:

- 0827 (`Spaces/Limits/DescendOpens.lean`). Between them the two carriers cover index
  categories below `B.cutoff.ord.cof` and, through `IsSiteSmall`, systems whose transitions are
  all monomorphisms. A system above the bound with a non-monomorphic affine transition is not
  covered by either. Is that intended, and should the attribute say so, as the comment on 09TU
  does?
- 086V. `pointTopology_limit` and `..._of_isSiteSmall` (`Spaces/Limits/PointTopology.lean`)
  give the topology only; the homeomorphism is `isHomeomorph_pointsLimitComparison`
  (`Spaces/Limits/PointsLimitHomeomorph.lean`), under the explicit size bounds and decency.
  All three carry a bare `@[stacks 086V]`.

---

## Addendum of 25 November (not yet folded into the text above; for Justin to decide)

Three things the overnight pass adds. Each would be a short paragraph of the issue.

1. **Corrected statements with a bare attribute.** The library records a correction in the
   attribute comment for 125 declarations. For these the docstring says the statement departs
   from the printed one and the attribute has no comment: 01YL, 02S5, 05L4, 07US, 07UT, 0833,
   08E5, 0C6S, 0DHM, 0DHP, 0E8S, 0EF6, 0F06, 0FGR, 0GV6. (Seven were checked against the
   printed statement; eight were judged from the docstring. Check each before listing it.)
2. **Two errata that may not be errata.**
   - 0DMY (7): "geometrically reduced and connected" can be read with the adverb governing
     both adjectives, and then the printed clause follows from clauses (4) and (5) of the same
     lemma. The library's statement is that reading. Is the erratum needed?
   - 08K6: the bound on `F` is called a Stacks erratum, while the documentation of 09TU says
     the source's set-theoretic conventions avoid the same problem. Should 08K6 say the same?
3. **A question about the size bound generally.** Would it be possible to mark every
   statement that holds only below the site's cutoff in its attribute comment, as 09TU does?
   0827, 086V, 084Y and 08K6 are ones we noticed.

## Before posting (coordinator notes, not part of the issue)

- The "I" in the text is Justin. He has read a sample of the mathematics, on the Stacks site
  and in the results, not all of it (from Justin, 25 November 2026). The text says the
  reading was done by models; it can add that he read a sample.
- The 0827/086V questions were read in the source by the supervisor, and Astra checked their
  wording against the pasted source and corrected it. 08CK was read by the supervisor and then
  attacked by Astra with the whole of `Defs.lean` pasted; all four points stood.
- The request about `errata.md` is new in this draft. The corrections it refers to are the
  library authors' discoveries about the Stacks Project. Whether to raise them with the
  Stacks Project, with Axiom, or not at all is Justin's decision; the draft only asks Axiom
  for the file. The fourteen that were checked are in `FINDINGS.md`, section F.
- 009F (five bare carriers, each one clause or the construction) was dropped from the issue:
  nobody but the supervisor checked it against the source.
- The library moves quickly (last push seen 18 November). Check every item against the current
  head of `main` on the day of posting.
- Search the upstream issue tracker for an existing report first.
