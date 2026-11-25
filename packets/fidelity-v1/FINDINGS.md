# Frontier defect hunt: findings so far (coordinator only)

24 November 2026. Library: `AxiomMath/Stacks` at `f56a316d` (the head of `main` when fetched;
last push 18 November). Nothing here has been sent upstream. Nothing was compiled.

Evidence grades used below: **read in source** means the declaration's text at the pinned commit
was read by Claude (Mythos 5.2) as supervisor; **screen only** means a script flagged it and
nobody has read it.

## Confirmed: conditional statements that still claim a whole tag

The library sometimes proves a result twice: first with the hard inputs taken as hypotheses,
later without them. In these three cases the earlier, conditional theorem still carries
`@[stacks TAG]` with no part comment, which by the library's own convention means it states the
whole tag. It does not. In each case a second declaration does state the tag, so the tag is
covered; the defect is the stale claim on the conditional one. `#stacks_tags` and the website
list both as the tag, and a reviewer moving code to `StacksCore` by tag could pick the wrong
one.

| Tag | Conditional declaration (file under `StacksFrontier/AlgebraicGeometry/`) | What it assumes | Unconditional twin |
| --- | --- | --- | --- |
| 0D01 (Hilbert functor is an algebraic space) | `Space.exists_hilbertPresheafModel_isAlgebraicSpace`, `Quot/HilbertFunctorAlgebraicSpace.lean` | A Quot model that is already an algebraic space locally of finite presentation (`N`, `halg`, `hlfp`: Stacks 09TU) and an isomorphism Hilb ≅ Quot (`e`, `he`: Stacks 0D00). The tag's own hypotheses are unused (`_hfp`, `_hsep`). | `..._of_isSeparated`, `Quot/HilbertFunctorAlgebraicSpaceOfSeparated.lean` |
| 0GA1 (uniform annihilation of Tor) | `Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow`, `LocalCohomology/BitUniformityII/UniformTorAnnihilation.lean` | `hfilt`: a filtration of `Tor_i(M, I^q)` with graded pieces killed by `I^c`. Its docstring calls this "the geometric input of the source's proof, which is not formalized here". | `..._blowup`, `.../TorAnnihilationBlowup.lean` ("Nothing is assumed") |
| 072E (spectral sequence for module pushforward) | `Stacks.RelativeCech.exists_modulePushforwardSpectralSequenceData`, `Stacks/Sheaves/Cech/RelativeSpectralSequence/Modules.lean` | `hRightAdjoint` (the pushforwards have left adjoints) and nine instance hypotheses on Kan extensions, sheafification and enough injectives | `nonempty_modulePushforwardSpectralSequenceData`, `.../ModulePushforwardSpectralSequence.lean` |

All three: read in source. The 0D01 docstring also says 0D00 and 09TU are "carried as hypotheses
because neither is in the library"; both are in the library now (5 and 2 carriers), so the
docstring is stale as well.

How they were found: `scripts/fidelity_twins.py` pairs theorems that claim the same whole tag,
reach the same conclusion and differ in their explicit hypotheses. It reports 33 pairs among 392
tags with two or more whole-tag theorems. Three were read closely and all three are real. The
other 30 are **screen only**; several are visibly harmless (the same statement with variables
written out). Ones that look worth reading next: 060S, 06FP, 0827, 086V, 0AQU, 0A3M, 0D3A,
0C1I, 009F. The full list is in `frontier/screens/twins.jsonl`.

## Minor, read in source

- **059J, universe.** `Module.Finite.tfae_piRightHom_surjective` quantifies its index sets and
  test modules over `Type v`, the universe of `M`. The tag says "every family" and "every set".
  Both reviewers saw this. It is the usual universe-monomorphic form; Mathlib style would ask
  for `Type*`. Whether the project counts it is their call.
- **Stale docstrings.** 046J opens "conditional only on the fppf locality of separatedness" but
  its statement has no such hypothesis. 08H8 says its third assertion "is not available in the
  library"; two declarations carry it. 02ZP and 04WK say the stackification of 02ZN is "not
  assembled in the tree yet"; 02ZN has a carrier. 0GVQ takes a reduction as data "since Stacks
  0AIN ... is not available in this library"; 0AIN has three carriers. These mislead a reader
  but the statements themselves look right.

## The twelve sampled Frontier tags: no defect claimed

Both models, top effort, blind, on the twelve Frontier tags drawn earlier. After two rounds of
builder fixes:

| Outcome | Tags |
| --- | --- |
| acceptable / acceptable | 02IG, 0314, 01YD, 04MQ, 0EVP, 059J (with the universe note), 05DG, 05EN |
| Astra acceptable, Claude cannot determine | 09UF (needs definitions four levels down) |
| Claude acceptable, Astra cannot determine | 09J5 (Claude: acceptable on the definitions shown; Astra wanted one more), 09KU (Claude: acceptable if two unseen project definitions are what their names say; Astra's copy of the packet lacked the Stacks definition of "property (I)", since added) |
| both cannot determine | 07F4 (definitions four levels down) |

The two Claude verdicts in the third row arrived after the first version of this file, which
listed both tags under "both cannot determine". For 09KU the supervisor also read the project's
`dual` and found the graded Q/Z-dual the tag needs.

Neither model called any of the twelve defective. Twelve is a small sample of 15,522 tags, and
random sampling is a slow way to find defects that are rare; the screens above found three in
the time it took to review twelve.

## What the hard material did to the instrument

- A statement containing `let x := ...` was cut off at the `let`. Fixed.
- Definitions reached by field notation (`P.IsElementaryStandardFor`,
  `(algebraMap R S).EssentiallyOfFinitePresentation`) were missing. Fixed, with ambiguous
  short names such as `.obj` and `.map` left out.
- Definitions are now followed three levels deep, up to 24 per packet.
- Terms the Stacks text defines in running italics, such as "has property (I)", are now pulled
  into the packet when the definition is within three sections of the tag.
- Even so, three of twelve packets still end in "cannot determine": algebraic-geometry
  statements sit on definition chains deeper than a static packet can carry. A reviewer who
  can open the library and follow definitions would not have this limit.

## Not done

- No Lean build. "Read in source" is reading, by one model family.
- The three confirmed cases were not put to blind review by both models.
- Thirty twin pairs are unread. So are about 220 leads from `scripts/fidelity_screen.py`, where
  a whole-tag declaration's own docstring admits a restriction or mentions a placeholder. The
  82 leads about results "carried" or "taken as hypotheses" were read; apart from 0D01 they
  were stale or harmless wording.
- Nothing has been reported to the maintainers.
