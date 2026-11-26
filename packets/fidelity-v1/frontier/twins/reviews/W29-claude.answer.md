## Verdicts

- **Declaration 1: states it** (the whole tag), on everything the packet prints.
- **Declaration 2: states it**. It is the same statement as Declaration 1 with the existential unpacked into `omega` and `homega`; the `variable` line adds no hypothesis, since `A`, `a`, `f` are rebound.
- **Together:** yes, they state the tag; each one alone already does, so the second is redundant.

The one thing I could not confirm is that `complementZeroLocus A a` is Spec(A) ∖ V(𝔞): its definition is not in the packet, so that rests on its name and usage.

## Clause-by-clause match

| Tag | Lean | Match |
|---|---|---|
| A Noetherian, f ∈ 𝔞 | `[IsNoetherianRing A]`, `hf : f ∈ a` | exact |
| A has a dualizing complex | `∃ omega, IsDualizingComplex omega` (Decl 1) or `omega`, `homega` (Decl 2) | The three fields are the Stacks definition: finite injective dimension, finite cohomology, and A → RHom(ω, ω) a quasi-isomorphism. |
| A complete with respect to f | `IsAdicComplete (Ideal.span {f}) A` | exact |
| For all primes 𝔭 ∌ f and 𝔮 ∈ V(𝔭) ∩ V(𝔞): depth(A_𝔭) + dim((A/𝔭)_𝔮) > 2 | `hdepth`, quantified over `f ∉ p`, `a ≤ q`, `p ≤ q` | Same quantification. `Module.depth` is the Stacks definition of depth, applied to A_𝔭 over its maximal ideal. The dimension is that of A_𝔮/𝔭A_𝔮 ≅ (A/𝔭)_𝔮. |
| Completion is fully faithful on finite locally free objects | `Function.Bijective` on Hom(F, G) → Hom(F^, G^) for all finite locally free F, G | Exact; the functor is F ↦ (F/Iⁿ⁺¹F)ₙ, with the hom sets taken in the inverse-system category. |
| Ideal sheaf on U | `ofIdealTop (span {image of f in Γ(U, O_U)})` | This is f·O_U. |

The `EInt` encoding does not change the inequality: both terms are finite natural numbers here, because A_𝔭 is Noetherian local and A_𝔮/𝔭A_𝔮 is nonzero.

No hypothesis is added beyond the tag's, no clause is dropped, and the conclusion is not weakened.

## Two readings I had to fix

- **"I" in the tag is undefined.** I read it as (f), which is what the Lean uses. It cannot be 𝔞, since 𝔞·O_U = O_U and the target category would be trivial.
- **"Finite locally free objects" means finite locally free O_U-modules in the source.** The Lean puts the condition there. The quoted chapter definition is for objects of Coh(X, I), but requiring only F^ to be finite locally free makes the lemma false. For example, take A = k[[x,y,z]], 𝔞 = 𝔪, f = x: hypothesis (2) holds, yet the sheaf of A/(y,z) on U is nonzero with zero completion.

## What would change the verdict

Each of these rests on a definition the packet does not print:

- **`complementZeroLocus`**: if it is not exactly the open Spec(A) ∖ V(𝔞), the conclusion is about a different scheme and both declarations fall short.
- **`adicQuotientSystem`, `completionIndexShift`, `quotientMapOfHom_idealPowers`**: if these are not F/IⁿF with the canonical maps, the functor is not the completion functor. The naturality proof against the cokernel projections suggests they are.
- **`IsLocallyFreeData` and `IsCoherent`**: if either is stricter than the usual notion, the Lean covers fewer sheaves than the tag and falls short.
- **`liftedEndomorphismComplex`**: if it is not Hom•(I, I), the dualizing hypothesis could be stronger than the tag's.