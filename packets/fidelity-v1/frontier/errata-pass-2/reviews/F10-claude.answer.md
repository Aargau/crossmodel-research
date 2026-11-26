0H1Y | stands | missing-hypothesis | natural | 𝔸¹_ℚ/ℤ → Spec ℚ is of finite type and universally closed, but fails even Stacks' field-extension form of the existence part, so (1) ⇒ (2) needs decency.
0GQ1 | undecided | proof-gap | weaker | The only fault alleged is an omitted compatibility in the proof, which is not pasted, and the library's theorem assumes the substantive content as hypotheses.
0GN7 | not-a-claim | other | none | The excerpts describe a library generalization and an open problem attached to 03OJ, and nowhere say 0GN7 is wrong.
0GRN | stands | missing-hypothesis | natural | Two disjoint punctured planes in two planes meeting at a point satisfy every hypothesis, with left side k and right side 0.
0GHB | stands | missing-hypothesis | natural | Under the definition of "solution" as quoted, U need not equal X∖T, so extra components of X break representability.
0GKJ | stands | false-statement | natural | For Spec 𝔽₂ → Spec ℤ every weighting vanishes at the point, so "positive" must be "nonnegative".
09RK | stands | false-statement | natural | Hypotheses on i and j∘i control j only near i(Z), and a component of Y missed by Z refutes the global claim.
0H1C | stands | parameter-range | natural | For n = 2, B·(m⊗m) is not in the A-span of equal-entry tensors, and B = M = ℤ[X] over ℤ realizes this.
0GHD | stands | missing-hypothesis | natural | The final conclusion inherits 0GHB's defect in the definition of solution, and the library's example checks.
09UV | fails | missing-hypothesis | weaker | A quasi-compact Hausdorff space reduces to a finite subcover (set V_i = ∅ elsewhere), so the statement is true as printed and the Dowker example is irrelevant.
09CE | not-a-claim | other | none | The alleged erratum concerns the existence lemma for biderivations of A[S] (09CF), not the definition.
0GQL | stands | false-statement | natural | The Mod-image of 2 : 𝒪 → 𝒪 over Spec ℤ is 2ℤ globally but 0 on 𝔽₂-schemes, so it is not quasi-coherent.
0GKK | fails | reading | natural | The lemma asserts only that a triangle exists and specifies no maps, so there is no sign to get wrong.

**0H1Y.** I checked this myself. A map Spec A′ → X lifts to 𝔸¹ because ℤ-torsors on normal integral schemes are trivial. That forces 1/t + n ∈ A′, which is impossible since v(t) > 0. For universal closedness: a ℤ-invariant closed C ⊂ 𝔸¹_T has fibres ∅ or everything, because characteristic 0 has no finite translation-stable sets. So C = π⁻¹π(C) with π open. I did not check (2) ⇒ (4) or (5) ⇒ (1).

**0GQ1.** Whether the omitted compatibility is a real gap or a routine "omitted" step cannot be judged without the proof. The library assumes the bijection e and hcompat, which together make the equivalence formal. It does not construct the source's first map. The DerivedExtensionClassCriterion registration concerns lifts over S′ via Lf*NL_{S/S′}, which is a different statement.

**0GN7.** The registered theorem is not the printed lemma: it uses an abstract site and carries hcover and X₀. Still, no erratum is asserted. The "false for U affine, V arbitrary" remark concerns a library helper lemma.

**0GRN.** I verified the example. On D(z) we have x = y = 0, so V and W are disjoint punctured planes, and open immersions satisfy every hypothesis. Hartogs gives Γ(V,𝒪) = A/(x,y) and Γ(W,𝒪) = A/(z,w), so the tensor product is k. For qcqs morphisms of schemes, a_{QCoh,*} is the usual pushforward. The affine-leg repair is true by flat base change. Other repairs (vanishing higher pushforwards plus flat a_*𝒪) exist, but none is clearly intended.

**0GHB.** The definition after 0GH8 is not pasted. The library's quotation matches my memory of it, which I flag. Then U = f(f⁻¹(X∖T)) ⊆ X∖T with nothing forcing equality. Adding any component to a genuine solution enlarges Mor_S(V, X) without changing F. So the defect is not just the empty case, and it lives in the definition.

**0GKJ.** Spec 𝔽₂ → Spec ℤ is a valid instance. The example's own w is 0 there, since 𝔽̄₂ has no point over the generic point of the strict henselization. From memory of the weighting definition (not pasted), f_*w must be étale-locally constant, which forces every weighting to vanish there. This is defeated only if Stacks defines "positive" as ≥ 0, which I cannot see.

**09RK.** I checked this. Open immersions are regular (empty sequence), so i is perfect and j∘i is regular. Every element of (ε) is a zerodivisor, so j is not regular. Z = ∅ already refutes the statement. The neighbourhood version follows from openness of Koszul-exactness. I did not recheck the local 09PV/09PW step.

**0H1C.** I checked this. Here ∧²_B M = 0, so the kernel is everything. Multiplication sends the span into the ℤ-span of squares, which mod 2 lies in 𝔽₂[X²], so X⊗1 is missed. Polarization gives only 2bm⊗m. For n ≥ 3, the second family moves b to a third slot. Both repairs are proved.

**0GHD.** Take X′ = S⊔S and the two inclusions. Then E′ = ∅, the triple in (4) is empty, and E = V with U = ∅ is a literal solution, yet the two triples disagree. This rests on the same unpasted definition as 0GHB.

**09UV.** The library's error is importing the normal-space shrinking lemma. Dowker spaces are never compact, since compact Hausdorff spaces are paracompact. Directly: for each x choose W_x with closure inside some U_i, take a finite subcover, and union per index. Point-finiteness is unnecessary. I cannot check whether the printed proof skips the finite reduction.

**09CE.** The counterexample does check: D(xy) = 1 while D(yx) = 0. But the excerpts' own reference list puts the existence lemma at 09CF, not 09CE. Whether 09CF asserts it for unequal actions is not pasted.

**0GQL.** I checked this. An odd n cannot be fppf-locally 2t (test at a point over (2)), so I(Spec ℤ) = 2ℤ. But 2ℤ ⊗ 𝔽₂ ≠ 0 = I(Spec 𝔽₂), so I is not quasi-coherent. This agrees with the remark's own "not exact". The repair Q(Im φ) = Ker_QCoh(𝒢 → Coker φ) is consistent with part (3).

**0GKK.** "Obvious notation" fixes j_{U!} and the restrictions, not the maps. By the library's own account, the proof displays the sequence without naming maps, so nothing unsigned is asserted. The library's theorem is the printed statement. The printed proof is not pasted.