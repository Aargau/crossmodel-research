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
- [H] second pass: two blind readers agree (Claude Opus 5.5 and GPT), with unmarked controls in the same packet, and a helper session checked the example piece by piece

The letters map onto the status words of ../CONVENTIONS.md (section 1) only under
conditions:

- [A] `on paper` by the supervisor, `refereed` by an outside model. True of all four: each has a written step-by-step check.
- [B] `on paper` by the supervisor, and an outside model reached the same proposition. `agreed` only where that model argued it separately.
- [C] Two model readings of the same packet. `agreed` only where each gave positive reasoning; both could share an error in the packet.
- [D] One outside model. `on paper` only where it supplied an argument.
- [H] `on paper` by one blind reader, `agreed` by the other from the same packet, `refereed` by a helper session that saw both answers. Pieces are `computed` where errata-pass-2/adjudication.jsonl says so, and those scripts were `rerun` by the supervisor. Six needed a resolution round first; for those the readers had seen earlier answers, so `refereed`, not `agreed`. The supervisor read the helper's record and worked the mathematics for a few lines only.

Each line: tag(s), check level, (kind of result, chapter file), what is wrong.
A tag XXXX is at https://stacks.math.columbia.edu/tag/XXXX
On [C] lines the sentence is quoted from one model's answer; "I" there is that
model. On [H] lines the sentence is the helper's or the supervisor's, and
"(less certain)" marks a line the helper rated below high confidence.

Counts: 131 claims stand, in 130 lines below (59 from the first round of work, 72
from the second pass). 7 did not hold up (section 5).

## 1. The printed statement is false, or needs one more hypothesis (105 lines)

- 01SX [C] (lemma, morphisms) Part (2) as printed is not local, since k → k × k fails it while both localizations k → (k × k)_{e_i} = k satisfy it.
- 01YI [H] (lemma, coherent) The criterion is false on the empty scheme, where (2) is vacuous and P = False satisfies (1); the library adds either P(0) or the existence of one integral closed subscheme (equivalently X nonempty).
- 01YL [H] (lemma, coherent) The conclusion fails for the zero sheaf when Z0 is a closed point, since the four conditions do not give P(0); the library adds hzero : P(0).
- 02R8 [H] (lemma, chow) The first claim dim_delta(f^{-1}Z) = dim_delta(Z) + r (f^{-1}Z nonempty) is false; the library proves the sup over components meeting f(X), and the source formula when every component of Z has nonempty preimage.
- 02S6 [H] (lemma, chow) With (3) quantified over embedded associated points only, as printed, the lemma is false; the library quantifies (3) over every associated point, as the source's proof uses it.
- 02XX [H] (lemma, categories) The biconditional 'split iff for some choice of pullbacks (f o g)^* = g^* o f^*' is false; the library proves 'split iff some choice of pullbacks is a split cleavage' (the canonical comparisons, i.e. the chosen lifts, are strictly unital and associative).
- 03OJ [H] (theorem, etale-cohomology) The first assertion (O is a sheaf on C) is false when fibre products in C along coverings differ from scheme fibre products; the library adds that they agree (PreservesCoveringFibreProducts) and proves both assertions.
- 03VQ [H] (example, trace) The bound |a| < q is false: for u = 1 (Gamma = Zhat^(q) x Zhat) all S_d empty give an abstract trace formula with a = qu = q; the library proves a in Z, |a| <= q, and |a| < q iff u != 1 iff some S_d is nonempty.
- 049E [H] (remark, spaces-more-morphisms) The remark's final claim (property (beta) + universally injective => weakly radicial) is false because weakly radicial, as defined in the remark, forces nonempty fibres; the library proves it with surjectivity added.
- 04CY [C] (lemma, spaces-more-morphisms) The lemma allows arbitrary set-valued G, and a doubled-section functor gives a formally étale composite with two dotted arrows, so (5) and (6) need étale separatedness or sheaf conditions.
- 04LP [H] (lemma, more-groupoids) The printed statement (an automorphism over k' of a single base change R x_{s,Spec k} Spec k' carrying r_1 to r_2) is false; the library proves the 02YF form with two k-structures on k' and an isomorphism between the two base changes. (less certain)
- 053I [H] (lemma, more-algebra) The printed conclusion cannot hold when R is a field (the maximal ideal has no nonzero element a), and clause (4), 'flat over R', is false as printed: the printed proof ends with a lemma that gives flatness over the blowup chart R[I/a] (R = k[u,v] localized at the origin, a valuation with w(u) = 1, w(v) = 2). The library records the corrected conclusion as a predicate, not as a theorem.
- 053U [B] (lemma, more-morphisms) The density claim fails when x != x' lie in the same fibre (the affine line over a field, its generic point and a closed point).
- 053V [B] (remark, more-morphisms) Remark on 053U. Its last clause (the points can avoid any closed set not containing x) fails in the same case.
- 05UY [B] (lemma, sites) p_* does not commute with coequalizers.
- 06ZA [C] (lemma, adequate) The functor coinduced from k[ε] is injective, and its tangent functor (functions V* → J vanishing at 0) is not exact in the middle on 0 → k → k² → k → 0.
- 074E [H] (lemma, brauer) 074E (6) 'End_B(N) = A' fails for N = 0; the library proves it for N != 0.
- 07EV [H] (lemma, more-algebra) The printed identification NL(alpha) = (K (x)_A C -> (+) C dy_j), i.e. J/J^2 = K (x)_A C, is false; the library proves instead that the canonical map K (x)_A C -> J/J^2 is surjective, compatible with the maps to (+) C dy_j, and that Omega_{C/A} = M (x)_A C.
- 07IE [H] (remark, crystalline) 07IE's diagram 'of morphisms of ringed topoi' is wrong when the crystalline topos carries O_{X/S}: U_{X/S} admits no morphism of ringed topoi to the big Zariski topos; the library records the diagram as one of topoi, and a ringed form with U_{X/S}^{-1}O (underline G_a) on the crystalline side.
- 07MG [H] (remark, crystalline) The printed square is called a diagram of ringed topoi. The structure morphism is defined in 07IE by (U, T, delta) -> U, so its inverse image of the structure sheaf evaluates to functions on U, and a map of ringed topoi would need a ring map F_p -> Z/p^2. The square commutes as a square of topoi only.
- 082Q [C] (lemma, quot) The ℚ[t] example satisfies (a) and (b) as printed, and the identity quotient over k(t) comes from no finite stage, so f must also be locally of finite presentation.
- 087F [H] (lemma, spaces-more-morphisms) 087F is false without 'f separated': X = affine line with doubled origin over B = A^1_k, U = A^1 minus 0. The library adds 'f separated'.
- 08AN [C] (lemma, spaces-cohomology) On the empty space P = False satisfies (1)–(3) vacuously yet fails on the zero sheaf, a literal but degenerate failure.
- 08E5 [C] (lemma, perfect) The glued module on Spec k[x,y] is locally cyclic, hence 0-pseudo-coherent, but not globally generated, so it is not a quotient of any quasi-coherent module.
- 08IE [C] (lemma, perfect) For ℤ/4 → ℤ/2 with E = ℤ/2 and G = O, one side has cohomology in all degrees ≤ 0 and the other in all degrees ≥ 0, so case (2) needs a Tor-finiteness condition on g.
- 08JQ [H] (lemma, spaces-perfect) Part (2) of 08JQ (E pseudo-coherent, G bounded, flat over Y, arbitrary base change) is false; it holds for g of finite Tor dimension. Part (1) holds as printed.
- 0935 [B] (lemma, sites-modules) Part (1): sections over a quasi-compact object do not commute with arbitrary coproducts of sheaves of sets.
- 09CF [C] (lemma, cotangent) Existence fails when the two actions differ: with k[x,y] acting on k by two evaluations, Leibniz gives λ(xy) = 1 and λ(yx) = 0.
- 09EQ [C] (lemma, more-algebra) For A → Â with A the characteristic-2 DVR and K₁ = K(√a), both L ⊗ K₁ and B ⊗ A₁ are non-reduced, so the two printed equalities fail.
- 09RB [C] (lemma, dga) The 09R4 algebra lives in degrees −1 and 0, Ker(x) is compact, and an Euler-characteristic count shows it has no finite graded projective model, so (1) ⟹ (2) is false.
- 09RK [B] (lemma, more-morphisms) The conclusion that j is a regular immersion is false (Spec k ⊔ Spec k[ε]).
- 09S2 [H] (lemma, spaces-more-morphisms) Condition (1) of 09S2 asks j Koszul-regular on all of Y; with Z empty, (2) and (3) hold for every j, so (1) <=> (2) fails. The library localizes j's regularity to a neighbourhood of i(Z).
- 09VG [H] (lemma, more-morphisms) 09VG is false with only 'homeomorphism onto a closed subset': i : Spec k[s,1/s] -> Spec A, A = {h in k[s] : h(0) = h(1)}, E = O_X, m = 0. The library replaces the hypothesis by 'closed immersion on reductions'.
- 0AAH [C] (definition, algebra) With Stacks' conventions dim ∅ = −∞ and depth(0) = ∞, the zero module fails 00N3, so "for all primes" literally forces full support, though the repair could equally sit at 00N3.
- 0ACA [H] (lemma, decent-spaces) The asserted equivalence of (2), (3), (4), (5) is false: (3) dim|X| = 0 does not imply the others without a T0 (e.g. decent) hypothesis; X = A^1_Q/Z has indiscrete |X|. The library proves (2) <=> (4) <=> (5) in general and the arrow out of (3) for T0 or decent |X|.
- 0AEU [B] (lemma, spaces-pushouts) Needs Z -> X of finite presentation. Counterexample over k[x1, x2, ...]/(xi^2).
- 0AIU [H] (lemma, formal-spaces) For a directed set too large for the site, the colimit of thickenings does not meet the set-theoretic condition that the source's own definition of a formal algebraic space (0AIM, Remark 0AIS) imposes; the printed proof does not address it. A size proviso of the same kind as 0GVN, not a geometric error.
- 0AIV [H] (remark, formal-spaces) On the literal reading of 'ideal sheaf' (any sheaf of ideals), the sentence 'it suffices to check the condition on the members of an affine open covering' is false for weak ideals of definition (R = Z_(2)[e]/(e^2), the ideal sheaf of sections vanishing at the closed point). It is true for ideal sheaves cut out by an ideal, as in EGA. The verdict depends on that reading. (less certain)
- 0AIW [H] (remark, formal-spaces) As 0AIV, for ideals of definition: on the literal reading of 'ideal sheaf' the affine-covering sentence, and 'I_lambda is an ideal of definition for lambda sufficiently large', are false (R = Z[X_0, X_1, ...]/(X_k^{k+1})). The verdict depends on that reading. (less certain)
- 0APP [H] (lemma, spaces-more-morphisms) Condition (2) with test morphism beta of finite type does not imply smoothness: for Y = A^1_Q/Z (not quasi-separated) and f the zero section Spec Q -> Y there is no beta of finite type at all, so (2) is vacuous while f is not smooth. The library requires beta locally of finite type.
- 0AVS [C] (lemma, divisors) F = 0, G = O_X on Spec ℤ satisfies every printed hypothesis (depth of a zero stalk is ∞) and 0 → G is not an isomorphism; F = 0 is the only failure.
- 0AW0 [C] (lemma, dualizing) I computed H²_I(ℤ/2) = ℤ/2 ≠ 0 for I = (2) in ℤ ⊕ ε(ℚ/ℤ), so both positive-degree clauses of part (1) fail for a non-Noetherian ring.
- 0B0E [H] (lemma, intersection) The inequality dim(Z_j cap T_i) <= dim(Z cap T_i) fails when Z cap T_i is empty (two disjoint lines of one ruling on a smooth quadric surface in P^3); the library states it for Z cap T_i nonempty and adds the alternative dim(Z_j cap T_i) + n <= d + d'.
- 0B5B [H] (section, curves) The section's sentence 'If L is ample, then this integer is positive and is called the degree deg_L(X) = (L . X) = deg(L)' is false under the section's standing hypothesis dim X <= 1 because it fails in dimension 0; the library states the positivity with dim X = 1.
- 0B61 [C] (remark, intersection) With dim ∅ = −∞ the unguarded inequality forces Z_j ∩ T_i = ∅ whenever Z ∩ T_i = ∅, and two disjoint lines on a smooth quadric refute that.
- 0B9A [A] (proposition, pic) Representability of Hilb^d: false at d = 1 unless X -> S is separated (the line with a doubled origin). True as printed for d >= 2.
- 0B9H [H] (lemma, pic) Without separatedness of X -> S the lemma is false; the library adds [IsSeparated X -> S] and proves smoothness of relative dimension d.
- 0BFG [H] (lemma, groupoids) The printed lemma fails for d = 0 when dim A >= 1, since [0] is constant and not finite; the library proves it for nonzero n with degree |n|^(2 dim A).
- 0BFZ [H] (lemma, resolve) Without normality of S the equivalence fails (normalized blowups normalize the whole scheme); the library proves it over a normal base.
- 0BHL [H] (lemma, spaces-resolve) Without normality of X the equivalence fails, because a normalized blowup normalizes the whole space; the library proves it for normal X.
- 0BMA [C] (lemma, pione) B = A/𝔪 is finite, normal, and empty (hence finite étale) over the punctured spectrum, yet not flat over A; only such field factors over the closed point break clause (2).
- 0C1R [H] (lemma, varieties) Parts (6) and (8) fail at a closed point whose local ring has dimension 0; the library states them under dim O_{X,x} = 1 and the other parts at every point.
- 0C1X [H] (lemma, curves) The printed equivalence (1)<=>(2)<=>(3) fails at a nonsingular closed point, where (2) and (3) hold but (1) does not because Definition 0C1W requires n >= 2; the library proves the lemma for a closed point whose local ring is not regular.
- 0C5H, 0BIC [C] (lemma, resolve) False without quasi-compactness: infinitely many planes need infinitely many blowups. Neither statement says Noetherian or quasi-compact.
- 0C5V [H] (lemma, models) Without symmetry the kernel description is false; the library adds A.IsSymm (and remarks that a symmetric zero pattern suffices).
- 0C6S [C] (lemma, more-morphisms) The kernel of Pic(X')[n] → Pic(X)[n] is U/(Uⁿ·im U') for U, U' the global units, and I built a characteristic-0 thickening of P¹ × G_m where it is ℤ/n.
- 0CA9 [C] (remark, models) For a component disjoint from C_n the contraction is an isomorphism near it, so w'_i = w_i, and this need not divide w_n.
- 0CCS [H] (lemma, curves) The source's definition of a linear series (0CCN) allows d = 0 and r = 0, so (O_X, k) on a curve of genus one is a g^0_0 with equality in the printed inequality, and the equality clause would force genus zero. Adding d > 0 repairs it.
- 0CEE [H] (lemma, models) Part (2) of 0CEE (every other component C has kappa = H^0(C,O_C) finite separable over k) is false; the library proves (1) and (2) with separability only when H^1(C,O_C) != 0.
- 0CMC [C] (lemma, spaces-limits) For the identity of Spec of an algebraically closed field the "moreover" clause cannot be met, since K would be algebraically closed and also the fraction field of a DVR.
- 0CNX [H] (lemma, more-morphisms) The printed lemma (any open U of any scheme S; a surjective integral V -> U extends to a surjective integral Vbar -> S with Vbar x_S U = V over U) is false for non-retrocompact U; the library proves it for U retrocompact ([QuasiCompact U.ι]) and proves the negation for arbitrary U.
- 0CPQ [H] (lemma, stacks-morphisms) 0CPQ (f surjective flat lfp universally injective, g o f separated => g separated) is false for algebraic stacks; the library proves it assuming the relative diagonal of g separated (automatic when g is representable by algebraic spaces). (less certain)
- 0CWK [H] (lemma, spaces-flat) 0CWK (flat locus open in a set-theoretic fibre F = f^{-1}(y)) is false for a point y with no quasi-compact field-valued representative; the library proves it under condition (5) of Stacks 03JV at y (automatic for decent Y). (less certain)
- 0CXX [B] (lemma, examples) Fails for the zero abelian variety. The section's construction excludes it; the lemma's wording does not.
- 0D7K [H] (remark, spaces-simplicial) The remark's positive assertion (if only f_{δ^1_1}, f_{δ^1_0} are flat, the cartesian O-modules form an abelian category) is false; the library proves it with one degree-two face also flat. (less certain)
- 0DHL, 0DHM, 0DHN, 0DHP [A] (lemma, spaces-simplicial) Cohomological descent for a proper hypercovering is printed for all complexes. It fails for coefficients that are not torsion (Q on a normal surface whose resolution has a nodal exceptional curve). Four statements, one error.
- 0DIR [C] (remark, spaces-flat) Both counterexamples check out (no lift without flatness; no properly supported lift even for flat X), though the source only calls its proposal "probably correct".
- 0DJA [H] (lemma, perfect) Part (3) (K bounded below, E pseudo-coherent) is false with no condition on g; the library adds 'g of finite Tor dimension', in the form: every O_{S',s'} has Tor amplitude in one fixed interval [a,b] over O_{S,g(s')}. (less certain)
- 0DKI [H] (lemma, spaces-perfect) Part (3) of the algebraic-spaces version is false with no condition on g; the library adds 'g of finite Tor dimension' read chartwise (every affine étale chart square over g has a ring map of finite Tor dimension).
- 0DPW [H] (lemma, moduli) The diagonal of Complexes_{X/B} over B is not affine in general; the library proves it is representable, of finite presentation and quasi-affine (Isom(E,E') factors through the quasi-compact open W(E,E') cap W(E',E) and is affine and fp over it).
- 0DS4 [B] (lemma, stacks-geometry) "Equality on a dense open" fails without quasi-compactness of f (a line with infinitely many thickened origins).
- 0DS6 [C] (lemma, stacks-geometry) "Exactly one of" fails when both dimensions are infinite.
- 0DX5 [C] (lemma, local-cohomology) In the stated example, surjectivity at (u,v,w) forces F'' at (u,v) to be the maximal ideal of a regular two-dimensional local ring, of depth 1, against (3).
- 0DZ2 [A] (lemma, examples-defos) (2) => (1) fails when I^3 = 0 and I^2 != 0, even for a cyclic module. True for I^2 = 0. Two unrelated counterexamples.
- 0E65 [H] (lemma, curves) Over the real numbers the conic C = V(T0^2 + T1^2) in the cubic V(T2 (T0^2 + T1^2)) meets every clause of the source's definition of a rational bridge (0E3M), which has no geometric-integrality clause. Over the complex numbers C becomes two lines through one point, so it is not a disjoint union of rational bridges.
- 0E7P [H] (lemma, curves) Hypothesis (3) allows any m in Z and the lemma is false for every m <= 0; the library requires m >= 1.
- 0E8S [B] (lemma, varieties) On a scheme with exactly one closed point both conditions can hold while V generates nothing (X = Spec k[t]/(t^2), V = k·t).
- 0EFI [A] (lemma, algebraization) False for negative d (a semilocal line with s = 1, d = -1). The printed proof also has one arrow pointing the wrong way.
- 0EGZ [C] (remark, more-algebra) In the stated example with i = 0, no linear map of the displayed shape has kernel killed by I^c, for any c and all large n.
- 0EH0 [H] (lemma, more-algebra) The printed 'Let M, N be A-modules' is a slip; the library proves the lemma for finite B-modules M, N.
- 0EJA [H] (lemma, algebraization) The 'if' direction is false when A/I is not catenary: in a pinched semilocal ring with I = (x1), every dimension-one test passes while the (2,3)-inequalities fail at the point P = (x1, x4, x5), where the distance function is 2 and the closure has dimension 3. The printed proof identifies the two through 0EIY(5), which is stated for catenary rings. Not worked by hand by the supervisor. (less certain)
- 0EZK [B] (lemma, etale-cohomology) Submersive is not enough; the map must be universally submersive. Counterexample in characteristic 2.
- 0EZV [H] (lemma, etale-cohomology) The printed equivalence of (1) and (2) at the single given lift Spec K -> Spec O^sh_{S,s} is false; the library proves (1) iff (2) holds at every lift of Spec K -> S to the strict henselization.
- 0F9Y [C] (lemma, flat) Clause (9) fails as printed on an infinite disjoint union with M = O[n] on the n-th piece, where b is forced to be an isomorphism and Q is unbounded; "locally bounded" is the one-word repair.
- 0FC5 [H] (lemma, chow) A^p(X -> S) = CH_{1-p}(X) via c -> c cap [S]_1 fails when S has a zero-dimensional component (a field is a Dedekind domain); the library adds 'no zero-dimensional component'.
- 0FCB [H] (lemma, chow) The second clause ('composition of bivariant classes turns into the intersection product defined above') fails over a zero-dimensional component of S; the library keeps the first clause unconditional and proves the second on the part X1 of X over the one-dimensional part of S.
- 0FGR [H] (lemma, weil) The printed diagonal formula weights the i-th summand by C(r-1, i); the library says that is false for r >= 3 and proves the formula without the binomials, with integer coefficients, for X smooth and separated over k.
- 0FHT [C] (lemma, weil) Identity and complex conjugation on C over R satisfy every hypothesis (all m_i = 0) with σ ≠ σ', and σ' = θ∘σ is exactly what the trace relation yields.
- 0FUU [H] (lemma, derham) Clauses (1) and (2) are false when the centre Z contains a nonempty open of X (codimension zero somewhere), e.g. S = X = Z = Spec k where the blowup is empty; the library proves (1) and (2) under the added hypothesis that the image of Z has empty interior in X, and (3) as printed.
- 0FXE [H] (lemma, derived) Under hypotheses (1) or (2) a morphism of Postnikov systems is not unique (intermediate components Y_i -> Y'_i can differ); the library proves uniqueness of the totalization component Y_n -> Y'_n under (1) or (2), and full uniqueness under (3). (less certain)
- 0FZ4 [H] (lemma, equiv) The printed splitting K = tau_{<= a}K (+) tau_{>= a+d}K is false for d = 0; the library proves it for d > 0 and proves K = tau_{<= a+d-1}K (+) tau_{>= a+d}K for all d.
- 0G5J [H] (lemma, derham) The unique retraction Rb_*Omega^a_{X'/S} -> Omega^a_{X/S} does not exist when Z contains a nonempty open of X (S = X = Z = Spec k gives an empty blowup); the library proves the lemma under the empty-interior hypothesis.
- 0G7U [H] (remark, perfect) The note '(F')^bullet = g^*F^bullet' is false for a non-quasi-coherent O_X-module F, which the remark's second paragraph allows; the library proves the comparison g^*(F^bullet) -> (g^*F)^bullet is an isomorphism for quasi-coherent F. (less certain)
- 0G8C [C] (lemma, derham) Gysin projection formula: a sign (-1)^{qc} is missing. Three model readings trace it to the same sentence of the printed proof and to the source's own rule for shifting a tensor factor. The chase was not redone by hand, and the library's Gysin map was not compared with the source's.
- 0GEJ [D] (lemma, perfect) An index is wrong: a + r is printed as a + 1.
- 0GEK [C] (lemma, perfect) For A = k[x], f = x, E = O_X, a = 0, condition (2) holds and (1) fails; the true statement is the printed one with (1) and (2) interchanged.
- 0GEU [H] (example, duality) The example asserts for an arbitrary ring R that prod_{n >= 0} O_Y is not quasi-coherent on Y = Spec R; that is false for R a field; the library proves the example for rings with an element t satisfying no equation t^j = t^{j+1}b (e.g. Z), and proves this condition is exactly non-quasi-coherence. (less certain)
- 0GHB [H] (lemma, artin) The library says the printed lemma is false for the literal notion of solution (U any open with f: U' ~ U), and proves it for solutions with |U| = |X| minus T, the reading the printed proof uses.
- 0GHD [H] (remark, artin) The library says the final sentence of Remark 0GHD (a solution E -> V of the triple in (4) represents F x_{Delta, F x F} V) is false for the literal notion of solution, for the same reason as 0GHB, and proves it for solutions with |U| = |E| minus T.
- 0GKJ [H] (example, more-etale) The library says the printed word 'positive' is false: the cited lemma gives a weighting with values in Z_{>=0}, and for Spec F_2 -> Spec Z every weighting vanishes at the point; it states w nonnegative and proves the trace statements, which need no sign.
- 0GQL [H] (remark, stacks-cohomology) The library says part (2) of the remark is false: the image of 2 : O -> O over Spec Z computed in Mod(O_X) is not quasi-coherent; it proves the image lies in LQCoh^fbc and Q(Im phi) is the image in QCoh.
- 0GRN [H] (lemma, stacks-more-morphisms) The library says the printed Kunneth isomorphism is false for representable qcqs flat a, b (two disjoint punctured planes) and proves it when a is in addition affine (b representable qcqs, flatness of b dropped).
- 0GVN [B] (lemma, formal-spaces) For an index set too large for the site, the colimit does not meet the set-theoretic condition in the source's own definition of a formal algebraic space. A size proviso, not a geometric error.
- 0H1C [H] (lemma, algebra) The library says the printed presentation of the kernel of M^{(x)_A n} -> wedge^n_B M fails for n = 2 (A = Z, B = M = Z[X]); it proves the printed form for n >= 3 and a corrected form (first family m_i = b m_j) for all n >= 1.
- 0H1Y [H] (lemma, spaces-limits) The library says (1) => (2) of the printed five-way equivalence fails for finite type f without decency (witness A^1_Q/Z -> Spec Q), and proves (2) => (4) => (5) => (1) <=> (3) unconditionally plus the full equivalence for decent f.

## 2. The two readers agree the text is wrong and class the fault differently (3 lines)

- 00YD [C] (remark, sites) The printed two-object example violates its own condition (2), because for U → X ← U the map u(U) → u(U) × u(U) is a diagonal and not surjective; the headline claim survives. (readers classed it as false-statement and proof-gap)
- 07LJ [C] (example, crystalline) At p = 2 the printed δ_p fails hypothesis (3) of 07GS, since δ(u + v) = 0 while δ(u) + uv + δ(v) = uv ≠ 0; odd p is fine. (readers classed it as parameter-range and proof-gap)
- 0DLR [C] (theorem, spaces-flat) With (3) read in the topological space of Y a non-decent counterexample exists, but the correction is only the étale-chart reading that the source's proof is reported to use. (readers classed it as reading and missing-hypothesis)

## 3. The statement is true; the printed proof has a gap (8 lines)

- 06ZG [C] (lemma, adequate) The statement is kept and only the printed proof is faulted for using the false 06ZA; that proof is not pasted, so its dependence on 06ZA is from my memory.
- 07FH [H] (lemma, smoothing) The statement is true. The printed proof picks elements of Lambda that map into the chosen ring A and have prescribed differentials or are regular parameters, for an A that is an arbitrary member of the family of Lemma 07FG; for some members no such elements exist (Lambda = k[x,y], q = 0, A = k(x/y)). (less certain)
- 08SG [C] (remark, cotangent) The identity holds, but the printed route through sign-twisted coinvariants is false: for ℤ[x] → ℤ and k = 2 it gives ℤ/2 where both sides are 0.
- 0B5J [C] (lemma, constructions) The identity M' ⊗_{S'} N' = (M ⊗_S N)^{(d)} is false (S₁ ⊗ S₁ → S₂ has a kernel), so the proof's justification fails while the statement survives.
- 0C2N [C] (lemma, resolve) A proof that compactifies and applies part (1) needs E closed in the compactification, which fails when E lies over a non-closed point; the source's proof is not pasted, so this rests on the library's paraphrase.
- 0CNZ [H] (lemma, more-morphisms) The statement of 0CNZ is true (the library proves it as printed), but the printed proof applies Tag 0CNX, which is false for non-retrocompact opens, to opens U_j (and W_{j,k}) that are not shown to be retrocompact. (less certain)
- 0E30 [B] (lemma, duality) The statement is true. The printed proof applies 0E2N where its Tor-amplitude hypothesis fails (B = k[u,v]/(u,v)^2, M the dualizing module).
- 0FIE [C] (lemma, weil) With Z-graded H^* and nothing in (A1)–(A4) killing negative degrees, (A3) gives only injectivity of the bundle formula on A = ⊕_{i≥0} H^{2i}(i), so the cited proposition's bijectivity condition is unverified; the statement is kept.

## 4. Misprints (14 lines)

- 03VM [C] (proposition, trace) The degreewise formula H_c^{2-i} = H_i(-1) in the same proposition forces RΓ_c = (M(-1) ⊗^L Λ)[-2], so the printed derived identity lacks a shift.
- 07MH [C] (remark, crystalline) 07IM as printed gives the structure morphism of the small crystalline topos the target Sh(S_Zar), so the big Zariski corners cannot be the targets of "the structure morphisms".
- 07ZH [H] (lemma, constructions) The first identity is printed U(psi o phi) = r_phi^{-1}(U(psi)), which is ill-typed; it should be U(psi o phi) = r_psi^{-1}(U(phi)). The library proves the latter plus the other two identities as printed.
- 09D5 [H] (remark, cotangent) The right-hand term of the exact sequence on C'_{B/A} is printed H_2(L_{B/A}); it should be H_0(L_{B/A}) = Omega_{B/A}. The library proves the sequence with Omega_{B/A} (and constancy of the outer terms); four other clauses of the remark are not formalized.
- 0AYG [C] (lemma, spaces-morphisms) "Morphism of schemes" in a statement opening "Let S be a scheme" and using point-space and Properties of Spaces notions is a slip for "algebraic spaces over S"; the printed sentence is true but weaker.
- 0B60 [H] (lemma, intersection) Misprint: the statement writes [W_a]_r and [W_b]_r; the fibres have dimension s, and the cycles meant are [W_a]_s and [W_b]_s.
- 0CWU [H] (situation, spaces-flat) Situation 0CWU says f_T : X_T -> T 'is of finite type', but f is only locally of finite type, so f_T is only locally of finite type; the library states that instead.
- 0E1T [C] (lemma, more-algebra) Printed (3) merely restates (1), so "relative to B" is evidently meant, but the lemma is true either way.
- 0EF6 [H] (lemma, local-cohomology) Two slips: the E_2 term is printed H^p_T(H^p_{T'}(K)) (inner index should be q), and the lemma says 'Let A be a ring' although H^p_T is defined in the section only for Noetherian A; the library proves the Grothendieck spectral sequence H^p_T(H^q_{T'}(K)) => H^{p+q}_{T cap T'}(K) for A Noetherian.
- 0ENC [H] (lemma, spaces-divisors) Part (2) says 'invertible O_X-module' but pulling back along f : X -> Y needs an O_Y-module; the library reads O_Y, as in the scheme version 02OY.
- 0EX4 [H] (lemma, limits) The conclusion says R^d f_* F is an O_X-module; it is an O_Y-module. The library reads O_Y.
- 0GAA [H] (lemma, local-cohomology) Clause (4) (and by the same token clause (5)) is false if 'I^qM' means the submodule I^q M of M; the library proves the surjection from I^q tensor_A M onto H^0(X, p^*M(q)).
- 0GBN [C] (remark, formal-spaces) The remark defines the cancellation property but cites the label lemma-composition-property-morphisms, a lemma about a different property, so the cross-reference is a slip.
- 0GV6 [C] (lemma, spaces-more-morphisms) For the printed decreasing chain, Z_i ∖ Z_{i−1} is empty and Z_{−1} is undefined, making the clause vacuous, so Z_i ∖ Z_{i+1} must be meant.

## 5. Claims by the library that did not hold up (7)

In these the Stacks Project is right and the library's note is wrong. None is a
wrong theorem in the library.

- 05ZT (lemma, spaces-more-morphisms) The library says the lemma is false on a site of fixed size (a square-zero extension by an oversized module) and proves it after enlarging the site. The chapter's own Conventions section restricts every ring considered to one whose spectrum is in the site, and that excludes the example. The same kind of artifact as 08K6.
- 07SR (lemma, spaces-limits) The library labels a bound on the size of the index set a 'Correction' and says the statement is false without it. Its counterexample is a tower of fields whose colimit is too large for the site; the chapter's Conventions section already excludes such rings. The bound is stronger than that convention.
- 081V (lemma, spaces-morphisms) The library calls its size-bounded anti-equivalence the 'corrected form' and says the unrestricted one is refuted in its development. The oversized algebra it uses is excluded by the chapter's Conventions section, and the library's own text says the bound is implicit in the Stacks Project's conventions.
- 08K6 (proposition, quot) The library adds a size bound and calls its absence a Stacks erratum. The bound comes from the library's own fixed-size site.
- 0DMY (lemma, spaces-over-fields) The library reads "geometrically reduced and connected" as "geometrically reduced, and connected" and records an erratum. Read as "geometrically reduced and geometrically connected" the printed clause is correct.
- 0FIF (lemma, weil) The library says the printed formula ch^H(alpha) = gamma(ch(alpha)) 'does not typecheck' and calls its restatement the corrected form. The printed proof itself spells the formula out as gamma applied to ch(alpha) cap [X] with rational coefficients, and the two statements are equivalent because the target is a vector space over a field of characteristic zero.
- 0GKK (lemma, more-etale) The library says the printed Mayer-Vietoris triangle has a sign wrong and registers the signed version as the corrected form. The printed statement asserts only that a distinguished triangle with those vertices exists, and neither it nor its proof names the maps; with the usual sign the triangle exists for every coefficient ring.

## Not on this list

The word searches flagged 105 further results. The second pass read them all
(errata-pass-2/RESULTS.md). Besides the lines above, 26 of them turned out
not to be claims against the tag: the library's remark concerns a neighbouring
tag, or records a step the source itself says it omits. None is left unread
or open. The searches match words; a claim worded differently would not have
been found, so the list is not known to be complete.
