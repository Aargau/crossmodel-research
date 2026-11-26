082Q | stands | missing-hypothesis | The ℚ[t] example satisfies (a) and (b) as printed, and the identity quotient over k(t) comes from no finite stage, so f must also be locally of finite presentation.  
08AN | stands | edge-case | On the empty space P = False satisfies (1)–(3) vacuously yet fails on the zero sheaf, a literal but degenerate failure.  
08E5 | stands | false-statement | The glued module on Spec k[x,y] is locally cyclic, hence 0-pseudo-coherent, but not globally generated, so it is not a quotient of any quasi-coherent module.  
08IE | stands | missing-hypothesis | For ℤ/4 → ℤ/2 with E = ℤ/2 and G = O, one side has cohomology in all degrees ≤ 0 and the other in all degrees ≥ 0, so case (2) needs a Tor-finiteness condition on g.  
08K6 | fails | other | The counterexample is only a set-theoretic size failure on a fixed site, which Stacks' conventions exclude, as the library itself says under 09TU.  
08RF | not-a-claim | proof-gap | Nothing in the excerpt says 08RF is wrong; the one erratum it mentions is the proof route of 08SG.  
08RG | not-a-claim | proof-gap | Every clause of the remark is reported true and proved; the defect is located in 08SG's argument.  
08SG | stands | proof-gap | The identity holds, but the printed route through sign-twisted coinvariants is false: for ℤ[x] → ℤ and k = 2 it gives ℤ/2 where both sides are 0.  
09CE | not-a-claim | missing-hypothesis | The definition is not disputed; the "false" sentence concerns existence in Lemma 09CF.  
09CF | stands | missing-hypothesis | Existence fails when the two actions differ: with k[x,y] acting on k by two evaluations, Leibniz gives λ(xy) = 1 and λ(yx) = 0.  
09EQ | stands | false-statement | For A → Â with A the characteristic-2 DVR and K₁ = K(√a), both L ⊗ K₁ and B ⊗ A₁ are non-reduced, so the two printed equalities fail.  
09R5 | not-a-claim | false-statement | 09R5 is treated as correct and used as the witness against 09RB.  
09RB | stands | false-statement | The 09R4 algebra lives in degrees −1 and 0, Ker(x) is compact, and an Euler-characteristic count shows it has no finite graded projective model, so (1) ⟹ (2) is false.  
09TU | not-a-claim | other | The excerpt attributes the size condition to the library's bounded site and says the source's conventions avoid the problem.  

**082Q.** I checked the example. B₀ ⊗ k(t) = k(t). Over k[t]_g a flat quotient is torsion-free, so it kills every y_a and must be k[t]_g. Its kernel I has I/I² = ⊕_{g(a)≠0} k, so I is not finitely generated. Adding finite presentation is the natural fix, since flatness descent needs it. Situation 082M and the proof are not pasted; from memory the Situation puts no finiteness on f.

**08AN.** The empty space is Noetherian and its only coherent sheaf is 0. Stacks requires irreducible spaces to be nonempty (recalled, not pasted), so (3) is vacuous. For nonempty X, (3) and the sequence 0 → G → G → 0 → 0 give P(0), so the source is right everywhere else. The correction is minimal.

**08E5.** Sections of Q are rational functions regular along the relevant part of L. A global section (a, b) with a = gb has b regular at p0, which lies on g = 0, so v_g(a) ≥ 1 and a ∈ g·O_{X,p1} ⊂ m_{p1}. Global sections therefore miss the fibre at p1. On affine X every quotient of a quasi-coherent module is globally generated. The local clause is the natural correction.

**08IE.** RHom_{ℤ/4}(ℤ/2, ℤ/4) = ℤ/2[0] because ℤ/4 is self-injective, so its derived pullback has ℤ/2 in every degree ≤ 0. RHom_{ℤ/2}(ℤ/2 ⊗^L ℤ/2, ℤ/2) has ℤ/2 in every degree ≥ 0. The hypotheses of (2) hold (f = id, E pseudo-coherent, G = O flat). The "precise statement" is in the unpasted proof; I matched the library's version from memory, and no derived reading rescues it.

**08K6.** Hom(F, G) is always represented by a relative affine scheme; it can only fail to lie in a fixed partial universe. Stacks' standing conventions choose the big site to contain the schemes and rings in play (recalled, not pasted). The library's own 09TU note says the source "avoids this". The added bound is a formalization artifact, not an erratum.

**08RF.** The pasted text explains how the E₁ display and differentials are handled and says no declaration carries the 08RF attribute. It never says the theorem's statement or proof is wrong. Its "proof erratum" sentence is explicitly about Remark 08SG.

**08RG.** The excerpts list each clause as proved, including H_k(Sym^k Ω) = ∧^k(I/I²), and say both sides agree in the test instance. The abelian-group versus B-module caveat is presented as the library's own limitation. 08RG only cites 08SG for a true result.

**08SG.** The sketch needs sign-twisted S_k-coinvariants of M^{⊗k} to equal ∧^k M, which fails for M = ℤ, k = 2 (ℤ/2 against 0). The instance is the one 08RG uses, so it is in scope. H₂(C, Sym²Ω) = 0 also follows from 08RF itself, since Tor₂^{ℤ[x]}(ℤ, ℤ) = 0. The general décalage identity I take from Illusie, from memory.

**09CE.** Only the definition is printed, and the library formalizes it (generalized to semirings) without objection. The erratum language in the shared module docstring is about prescribing values of a biderivation on polynomial variables, which is 09CF.

**09CF.** Leibniz applied to xy and yx forces [x, m_y] = [y, m_x], and the printed lemma imposes nothing. The example is a genuine P ⊗_k P-module. I checked sufficiency of the compatibility condition by adjacent transpositions, so it is exactly the obstruction and the correction is natural. One variable is unaffected. Where the source applies the lemma is not pasted.

**09EQ.** A → Â is weakly unramified with trivial residue extension, hence formally smooth. Take f ∈ k[[x]] outside A; then a = f² lies in A and is not a square in K. L[T]/(T² − a) = L[T]/(T − f)² is non-reduced, and √a ⊗ 1 − 1 ⊗ f is a nonzero nilpotent in B ⊗ A₁. That L₁ is defined as the reduction, and the content of 00PB, are from memory.

**09R5.** The excerpts call 09R5 the source's own true result and, in the truncated first paragraph, prove it by a parity count. Nothing in 09R5 is corrected. It appears only as the counterexample to 09RB.

**09RB.** I verified this independently. H(A) = k × k, and E has one-dimensional cohomology. A finite graded projective P has a finite filtration with pieces A^r[n], so χ(H(P)) is even. Hence no P exists, although Aⁿ = 0 outside {−1, 0}. The library's replacement is essentially Proposition 09R3 and makes boundedness idle. That is weaker than intended, but the intended statement is false.

**09TU.** The text says the first assertion is false "on the size-bounded site" and that the source's set-theoretic conventions let the site grow with the data. That describes a formalization constraint. It cites an errata.md entry I cannot see; if that entry blames the source, it fails for the reason given under 08K6.