0DHL | stands | missing-hypothesis | natural | The Čech nerve of a regular blow-up of a strictly henselian surface singularity whose exceptional curve is a nodal cubic gives H²(U,ℚ) ≠ 0 = H²(X,ℚ), so the coefficients must be torsion.
0DJA | stands | missing-hypothesis | natural | Take A = ℤ/4, g = Spec ℤ/2 → Spec A, f = id, K = 𝒪, E = ℤ/2: the source side has no H¹, while the target side has H¹ = Ext¹_A(ℤ/2, ℤ/2) ≠ 0.
07IM | not-a-claim | other | none | The excerpt proves the remark at its own hypotheses; the only "typo" it mentions (big vs. small Zariski corners) concerns 07MH.
0EF6 | stands | typo | natural | The inner index of E₂ must be q, and the Noetherian hypothesis is the section's own setting rather than a new condition.
0E65 | stands | false-statement | natural | Over ℝ the conic C = V(T₀² + T₁²) in X = V(T₂(T₀² + T₁²)) is a rational bridge, but C_ℂ is two lines meeting at a point, so it is not a disjoint union of bridges.
0DKI | stands | missing-hypothesis | natural | The same ℤ/4 counterexample applies verbatim, since every space in it is an affine scheme.
0DNJ | not-a-claim | other | none | This is a reformulation for any space representing Pic_{X/B}; it reduces to the printed lemma.
053Y | fails | missing-hypothesis | weaker | In a Noetherian space every open subset is quasi-compact, hence retrocompact, so every continuous map between Noetherian spaces is already quasi-compact.
0DPW | stands | false-statement | natural | Isom(E, E′) is empty over the origin and has a section over A² ∖ 0, so it cannot be affine over A².
0EFM | not-a-claim | other | none | The library formalizes the example's own point (failure of Mittag-Leffler) and alleges no error.
0DNI | not-a-claim | other | none | It restates the lemma for representing spaces and generalizes it by dropping a hypothesis; no error is alleged.
0EH0 | stands | typo | natural | Ext^i_B(M, N) needs B-modules, so "A-modules" is a slip.
0E7P | stands | parameter-range | natural | For X = V(xy) with one line contracted, hypothesis (3) holds for every m ≤ 0, but ω_X restricted to the contracted line is 𝒪(−1), not 𝒪.

**0DHL.** I checked the counterexample:
- All three blow-up charts are nonsingular, and E is the projectivized tangent cone, a nodal cubic.
- Y is regular and connected, so ℚ = j_*ℚ_η on Y and H¹(Y,ℚ) = 0. The normalization sequence gives H¹(E,ℚ) = ℚ.
- The Čech nerve is a proper hypercovering, and E^{•+1} has an extra degeneracy. Mayer–Vietoris then gives ℚ ⊆ H²(U); the library's "= ℚ" I did not confirm, and it is immaterial.

No torsion convention appears in the pasted opening. That the scheme analogue carries a torsion hypothesis I know only from memory.

**0DJA.** A = ℤ/4 is self-injective, so RHom_A(ℤ/2, A) ≅ ℤ/2 in degree 0, and after ⊗ᴸℤ/2 it lives in degrees ≤ 0. The target is RHom_{ℤ/2}(ℤ/2⊗ᴸℤ/2, ℤ/2) = RHom_A(ℤ/2, ℤ/2), whose H¹ is nonzero. All hypotheses hold: f = id is flat, the square is cartesian, and K is bounded. The failure is exactly the infinite products against ⊗ᴸR′, so finite Tor dimension is the right repair. I did not check the library's proof of the repaired statement.

**07IM.** The excerpt says τ_{X/S} is defined via the lower route, as the remark does, and that the upper square holds at the remark's own hypotheses. The "typo" sentence sits in the 07MH paragraph and refers to corners inherited from 07MG. The "obstruction (★)" text is cut off. Nothing pasted attributes an error to 07IM.

**0EF6.** H^p_T(H^p_{T′}) converging to H^{p+q} is plainly a slip for q. The section opens with "Let A be a Noetherian ring" and defines H⁰_T there, so Noetherian is the source's intent, not a repair. I did not check whether the lemma survives without it, which would need H⁰_{T′} of injectives to be H⁰_T-acyclic.

**0E65.** The example is an instance of the hypotheses:
- X is a reduced plane cubic over ℝ with H⁰ = ℝ.
- Its singularities are nodes at (0:0:1) and at the degree-2 point C∩L.
- C is an irreducible conic with H⁰(C,𝒪) = ℝ and H¹ = 0, and C∩X′ has degree 2.

Over ℂ, X_ℂ is a triangle: each line in C_ℂ is a bridge, but the two lines meet. C_K is reduced (Cohen–Macaulay and generically smooth), so the union form makes sense. The bridge definition is not pasted; I checked against it from memory.

**0DKI.** The counterexample is the same, read at geometric points; X = Y = S = Spec ℤ/4. The assessment is the same as for 0DJA.

**0DNJ.** The comment says that taking H = Pic_{X/B} recovers the printed lemma. No error is alleged.

**053Y.** The library's error is the claim that preimages of retrocompact opens can fail to be retrocompact here. Every subspace of a Noetherian space is quasi-compact, so all opens are retrocompact. Hence f⁻¹(U∩Vᶜ) = f⁻¹U ∩ (f⁻¹V)ᶜ is constructible, and the source's one-line proof is complete. The cited `not_isConstructible_preimage_of_continuous` cannot be what the docstring says; I cannot see what it actually proves. The corrected theorem is true but carries a vacuous hypothesis.

**0DPW.** I checked the counterexample:
- For (a,b) ≠ 0, E ≃ 𝒪_D and E′ ≃ 𝒪(2)|_D. D is the punctured total space of ker(𝒪² → 𝒪(2)) ≅ 𝒪(−2) over ℙ¹, so 𝒪(2)|_D is trivial, giving a section over U = A² ∖ 0.
- At the origin H⁻¹(E) = 𝒪(−2) and H⁻¹(E′) = 𝒪, so Isom is empty there. Negative self-Exts vanish at every point.
- If Isom were affine over A², U would be a closed subscheme of an affine scheme, hence affine, which it is not.

Quasi-affine is what the open W yields. Stacks 0DLC itself is not pasted.

**0EFM.** I spot-checked the example: H⁰_J(M/pM) = (y) and pⁿ = xⁿyⁿ. No erratum is claimed.

**0DNI.** Dropping cohomological flatness is a generalization, conditional on a representing H being given. I did not check whether quasi-separatedness holds in that generality.

**0EH0.** The B-module repair is forced. The added "finite" fits the section ("finite modules", Noetherian rings) and the likely use of finite free resolutions and Artin–Rees. The proof is not pasted, and I neither found a counterexample without finiteness nor showed it is necessary.

**0E7P.** I checked the counterexample:
- c is the identity on L and constant on C. c_*𝒪_X = 𝒪_L, and R¹c_*𝒪_X = 0 by Mayer–Vietoris.
- ω_X = 𝒪_X(−1), so for m ≤ 0, ω_X^{⊗m} = 𝒪_X(−m) is globally generated with H¹ = 0.

The section's genus ≥ 2 setup would exclude m ≤ 0, but the lemma states self-contained hypotheses and explicitly allows m ∈ ℤ. The case m = 1 is vacuous, since H¹(ω_X) is dual to H⁰(𝒪_X) ≠ 0. I did not check the lemma for m ≥ 2.