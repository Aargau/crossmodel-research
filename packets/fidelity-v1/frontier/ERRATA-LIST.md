# Claimed errors in the Stacks Project that held up when checked

25 November 2026. Stacks Project text at commit a5811b23 (16 April 2026). Lean
library AxiomMath/Stacks at commit f56a316d.

Who found these. Every item was found by the authors of the AxiomMath/Stacks Lean
library and is recorded in that library's documentation. We did not find them. We
took each claim and tried to knock it down, using three AI models (Claude, GPT and
Gemini) kept apart from one another.

How far to trust the list. Nothing here was compiled in Lean by us, and no
mathematician has read it. The letter in brackets says how each item was checked:

- [A] full written review, step by step, refereed by an outside model
- [B] example worked or source passage read by Claude as supervisor, and an outside model agrees
- [C] two model readings agree; nothing worked by hand
- [D] one outside model only

The letters map onto the status words of ../CONVENTIONS.md (section 1) only under
conditions:

- [A] `on paper` by the supervisor, `refereed` by an outside model. True of all four: each has a written step-by-step check.
- [B] `on paper` by the supervisor, and an outside model reached the same proposition. `agreed` only where that model argued it separately.
- [C] Two model readings of the same packet. `agreed` only where each gave positive reasoning; both could share an error in the packet.
- [D] One outside model. `on paper` only where it supplied an argument.

Each line: tag(s), check level, (kind of result, chapter file), what is wrong.
A tag XXXX is at https://stacks.math.columbia.edu/tag/XXXX
On [C] lines the sentence is quoted from one model's answer; "I" there is that
model. Most of the 59 are [C].

Counts: 59 claims stand, in 58 lines below. 2 did not hold up (section 5).

## 1. The printed statement is false, or needs one more hypothesis (43 lines)

- 01SX [C] (lemma, morphisms) Part (2) as printed is not local, since k → k × k fails it while both localizations k → (k × k)_{e_i} = k satisfy it.
- 04CY [C] (lemma, spaces-more-morphisms) The lemma allows arbitrary set-valued G, and a doubled-section functor gives a formally étale composite with two dotted arrows, so (5) and (6) need étale separatedness or sheaf conditions.
- 053U [B] (lemma, more-morphisms) The density claim fails when x != x' lie in the same fibre (the affine line over a field, its generic point and a closed point).
- 053V [B] (remark, more-morphisms) Remark on 053U. Its last clause (the points can avoid any closed set not containing x) fails in the same case.
- 05UY [B] (lemma, sites) p_* does not commute with coequalizers.
- 06ZA [C] (lemma, adequate) The functor coinduced from k[ε] is injective, and its tangent functor (functions V* → J vanishing at 0) is not exact in the middle on 0 → k → k² → k → 0.
- 082Q [C] (lemma, quot) The ℚ[t] example satisfies (a) and (b) as printed, and the identity quotient over k(t) comes from no finite stage, so f must also be locally of finite presentation.
- 08AN [C] (lemma, spaces-cohomology) On the empty space P = False satisfies (1)–(3) vacuously yet fails on the zero sheaf, a literal but degenerate failure.
- 08E5 [C] (lemma, perfect) The glued module on Spec k[x,y] is locally cyclic, hence 0-pseudo-coherent, but not globally generated, so it is not a quotient of any quasi-coherent module.
- 08IE [C] (lemma, perfect) For ℤ/4 → ℤ/2 with E = ℤ/2 and G = O, one side has cohomology in all degrees ≤ 0 and the other in all degrees ≥ 0, so case (2) needs a Tor-finiteness condition on g.
- 0935 [B] (lemma, sites-modules) Part (1): sections over a quasi-compact object do not commute with arbitrary coproducts of sheaves of sets.
- 09CF [C] (lemma, cotangent) Existence fails when the two actions differ: with k[x,y] acting on k by two evaluations, Leibniz gives λ(xy) = 1 and λ(yx) = 0.
- 09EQ [C] (lemma, more-algebra) For A → Â with A the characteristic-2 DVR and K₁ = K(√a), both L ⊗ K₁ and B ⊗ A₁ are non-reduced, so the two printed equalities fail.
- 09RB [C] (lemma, dga) The 09R4 algebra lives in degrees −1 and 0, Ker(x) is compact, and an Euler-characteristic count shows it has no finite graded projective model, so (1) ⟹ (2) is false.
- 09RK [B] (lemma, more-morphisms) The conclusion that j is a regular immersion is false (Spec k ⊔ Spec k[ε]).
- 0AAH [C] (definition, algebra) With Stacks' conventions dim ∅ = −∞ and depth(0) = ∞, the zero module fails 00N3, so "for all primes" literally forces full support, though the repair could equally sit at 00N3.
- 0AEU [B] (lemma, spaces-pushouts) Needs Z -> X of finite presentation. Counterexample over k[x1, x2, ...]/(xi^2).
- 0AVS [C] (lemma, divisors) F = 0, G = O_X on Spec ℤ satisfies every printed hypothesis (depth of a zero stalk is ∞) and 0 → G is not an isomorphism; F = 0 is the only failure.
- 0AW0 [C] (lemma, dualizing) I computed H²_I(ℤ/2) = ℤ/2 ≠ 0 for I = (2) in ℤ ⊕ ε(ℚ/ℤ), so both positive-degree clauses of part (1) fail for a non-Noetherian ring.
- 0B61 [C] (remark, intersection) With dim ∅ = −∞ the unguarded inequality forces Z_j ∩ T_i = ∅ whenever Z ∩ T_i = ∅, and two disjoint lines on a smooth quadric refute that.
- 0B9A [A] (proposition, pic) Representability of Hilb^d: false at d = 1 unless X -> S is separated (the line with a doubled origin). True as printed for d >= 2.
- 0BMA [C] (lemma, pione) B = A/𝔪 is finite, normal, and empty (hence finite étale) over the punctured spectrum, yet not flat over A; only such field factors over the closed point break clause (2).
- 0C5H, 0BIC [C] (lemma, resolve) False without quasi-compactness: infinitely many planes need infinitely many blowups. Neither statement says Noetherian or quasi-compact.
- 0C6S [C] (lemma, more-morphisms) The kernel of Pic(X')[n] → Pic(X)[n] is U/(Uⁿ·im U') for U, U' the global units, and I built a characteristic-0 thickening of P¹ × G_m where it is ℤ/n.
- 0CA9 [C] (remark, models) For a component disjoint from C_n the contraction is an isomorphism near it, so w'_i = w_i, and this need not divide w_n.
- 0CMC [C] (lemma, spaces-limits) For the identity of Spec of an algebraically closed field the "moreover" clause cannot be met, since K would be algebraically closed and also the fraction field of a DVR.
- 0CXX [B] (lemma, examples) Fails for the zero abelian variety. The section's construction excludes it; the lemma's wording does not.
- 0DHL, 0DHM, 0DHN, 0DHP [A] (lemma, spaces-simplicial) Cohomological descent for a proper hypercovering is printed for all complexes. It fails for coefficients that are not torsion (Q on a normal surface whose resolution has a nodal exceptional curve). Four statements, one error.
- 0DIR [C] (remark, spaces-flat) Both counterexamples check out (no lift without flatness; no properly supported lift even for flat X), though the source only calls its proposal "probably correct".
- 0DS4 [B] (lemma, stacks-geometry) "Equality on a dense open" fails without quasi-compactness of f (a line with infinitely many thickened origins).
- 0DS6 [C] (lemma, stacks-geometry) "Exactly one of" fails when both dimensions are infinite.
- 0DX5 [C] (lemma, local-cohomology) In the stated example, surjectivity at (u,v,w) forces F'' at (u,v) to be the maximal ideal of a regular two-dimensional local ring, of depth 1, against (3).
- 0DZ2 [A] (lemma, examples-defos) (2) => (1) fails when I^3 = 0 and I^2 != 0, even for a cyclic module. True for I^2 = 0. Two unrelated counterexamples.
- 0E8S [B] (lemma, varieties) On a scheme with exactly one closed point both conditions can hold while V generates nothing (X = Spec k[t]/(t^2), V = k·t).
- 0EFI [A] (lemma, algebraization) False for negative d (a semilocal line with s = 1, d = -1). The printed proof also has one arrow pointing the wrong way.
- 0EGZ [C] (remark, more-algebra) In the stated example with i = 0, no linear map of the displayed shape has kernel killed by I^c, for any c and all large n.
- 0EZK [B] (lemma, etale-cohomology) Submersive is not enough; the map must be universally submersive. Counterexample in characteristic 2.
- 0F9Y [C] (lemma, flat) Clause (9) fails as printed on an infinite disjoint union with M = O[n] on the n-th piece, where b is forced to be an isomorphism and Q is unbounded; "locally bounded" is the one-word repair.
- 0FHT [C] (lemma, weil) Identity and complex conjugation on C over R satisfy every hypothesis (all m_i = 0) with σ ≠ σ', and σ' = θ∘σ is exactly what the trace relation yields.
- 0G8C [C] (lemma, derham) Gysin projection formula: a sign (-1)^{qc} is missing. Three model readings trace it to the same sentence of the printed proof and to the source's own rule for shifting a tensor factor. The chase was not redone by hand, and the library's Gysin map was not compared with the source's.
- 0GEJ [D] (lemma, perfect) An index is wrong: a + r is printed as a + 1.
- 0GEK [C] (lemma, perfect) For A = k[x], f = x, E = O_X, a = 0, condition (2) holds and (1) fails; the true statement is the printed one with (1) and (2) interchanged.
- 0GVN [B] (lemma, formal-spaces) For an index set too large for the site, the colimit does not meet the set-theoretic condition in the source's own definition of a formal algebraic space. A size proviso, not a geometric error.

## 2. The two readers agree the text is wrong and class the fault differently (3 lines)

- 00YD [C] (remark, sites) The printed two-object example violates its own condition (2), because for U → X ← U the map u(U) → u(U) × u(U) is a diagonal and not surjective; the headline claim survives. (readers classed it as false-statement and proof-gap)
- 07LJ [C] (example, crystalline) At p = 2 the printed δ_p fails hypothesis (3) of 07GS, since δ(u + v) = 0 while δ(u) + uv + δ(v) = uv ≠ 0; odd p is fine. (readers classed it as parameter-range and proof-gap)
- 0DLR [C] (theorem, spaces-flat) With (3) read in the topological space of Y a non-decent counterexample exists, but the correction is only the étale-chart reading that the source's proof is reported to use. (readers classed it as reading and missing-hypothesis)

## 3. The statement is true; the printed proof has a gap (6 lines)

- 06ZG [C] (lemma, adequate) The statement is kept and only the printed proof is faulted for using the false 06ZA; that proof is not pasted, so its dependence on 06ZA is from my memory.
- 08SG [C] (remark, cotangent) The identity holds, but the printed route through sign-twisted coinvariants is false: for ℤ[x] → ℤ and k = 2 it gives ℤ/2 where both sides are 0.
- 0B5J [C] (lemma, constructions) The identity M' ⊗_{S'} N' = (M ⊗_S N)^{(d)} is false (S₁ ⊗ S₁ → S₂ has a kernel), so the proof's justification fails while the statement survives.
- 0C2N [C] (lemma, resolve) A proof that compactifies and applies part (1) needs E closed in the compactification, which fails when E lies over a non-closed point; the source's proof is not pasted, so this rests on the library's paraphrase.
- 0E30 [B] (lemma, duality) The statement is true. The printed proof applies 0E2N where its Tor-amplitude hypothesis fails (B = k[u,v]/(u,v)^2, M the dualizing module).
- 0FIE [C] (lemma, weil) With Z-graded H^* and nothing in (A1)–(A4) killing negative degrees, (A3) gives only injectivity of the bundle formula on A = ⊕_{i≥0} H^{2i}(i), so the cited proposition's bijectivity condition is unverified; the statement is kept.

## 4. Misprints (6 lines)

- 03VM [C] (proposition, trace) The degreewise formula H_c^{2-i} = H_i(-1) in the same proposition forces RΓ_c = (M(-1) ⊗^L Λ)[-2], so the printed derived identity lacks a shift.
- 07MH [C] (remark, crystalline) 07IM as printed gives the structure morphism of the small crystalline topos the target Sh(S_Zar), so the big Zariski corners cannot be the targets of "the structure morphisms".
- 0AYG [C] (lemma, spaces-morphisms) "Morphism of schemes" in a statement opening "Let S be a scheme" and using point-space and Properties of Spaces notions is a slip for "algebraic spaces over S"; the printed sentence is true but weaker.
- 0E1T [C] (lemma, more-algebra) Printed (3) merely restates (1), so "relative to B" is evidently meant, but the lemma is true either way.
- 0GBN [C] (remark, formal-spaces) The remark defines the cancellation property but cites the label lemma-composition-property-morphisms, a lemma about a different property, so the cross-reference is a slip.
- 0GV6 [C] (lemma, spaces-more-morphisms) For the printed decreasing chain, Z_i ∖ Z_{i−1} is empty and Z_{−1} is undefined, making the clause vacuous, so Z_i ∖ Z_{i+1} must be meant.

## 5. Claims by the library that did not hold up (2)

In these two the Stacks Project is right and the library's note is wrong. Neither
is a wrong theorem in the library.

- 0DMY (lemma, spaces-over-fields) The library reads "geometrically reduced and connected" as "geometrically reduced, and connected" and records an erratum. Read as "geometrically reduced and geometrically connected" the printed clause is correct.
- 08K6 (proposition, quot) The library adds a size bound and calls its absence a Stacks erratum. The bound comes from the library's own fixed-size site.

## Not on this list

About 106 further results are flagged by a word search as possible claimed
corrections and have not been read.
