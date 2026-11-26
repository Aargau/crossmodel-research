```
0FGR | stands | false-statement | natural | For P = P² over a point, c_j(S^∨) = h₁^j, so the printed sum gives h₁² + 2h₁h₂ + h₂², while intersecting with h₁h₂ forces the h₁h₂-coefficient of [Δ] to be 1.
0E8M | fails | missing-hypothesis | weaker | In the cusp example m_A = t²k⟦t⟧ = m_B², so m_A/m_A² → m_B/m_B² is zero and hypothesis (4) fails; the printed lemma follows from two applications of Nakayama.
0EZV | stands | false-statement | natural | The base fibre has K-points on both branches over one point of S, so (2) holds at an on-branch lift while the H⁰ restriction in (1) has nonzero kernel from the off-branch lifts.
0DHM | stands | missing-hypothesis | natural | For K = ℚ and strictly henselian X, H²(X, ℚ) = 0, but the Čech nerve of a resolution with nodal exceptional curve has H² ⊇ coker(H¹(Y, ℚ) → H¹(E, ℚ)) = ℚ.
0EJA | undecided | missing-hypothesis | unclear | The packet lacks the definition of the (2,3)-inequalities, the text of 0EIY(5), and the non-catenary counterexample.
0ENK | undecided | proof-gap | natural | The excerpt only says the source omits a check that the map does not depend on the chart; the source's proof is not pasted, and no statement is changed.
0ENC | stands | typo | natural | f^*ℒ is only defined for an 𝒪_Y-module, as in 02OY, so "invertible 𝒪_X-module" is a slip.
0FGN | not-a-claim | other | none | The excerpts explain a detour in the formalization (an abstract monoidal category, hypotheses carried as data) and never say that 0FGN or its proof is wrong.
0FC5 | stands | edge-case | natural | Under Stacks's definition a field is a Dedekind domain, and for S = Spec k with δ ≡ 0 one has [S]₁ = 0 while 1 ∈ A⁰(S → S) is nonzero.
0F4A | not-a-claim | other | none | The library proves 0F4A as printed with the source's argument; the erratum it records concerns 087F.
0FCB | stands | edge-case | natural | For S = X = Spec k the exterior product lands in CH_{n+m−1} of a scheme of dimension n+m, so Θ(1)·Θ(1) = 0 while Θ(1·1) = [X]₀ ≠ 0.
04G8 | not-a-claim | other | none | The erratum is to 04CY(5); for 04G8 the library proves the three conditions equivalent, as printed.
0EX4 | stands | typo | natural | R^d f_*ℱ is a sheaf on Y, so "𝒪_X-module" must mean "𝒪_Y-module".
```

**0FGR.** The Euler sequence on P² gives 0 → 𝒪(−1) → 𝒪³ → 𝒮^∨ → 0, so c(𝒮^∨) = 1 + h + h². The diagonal Δ_P is the zero scheme of a regular section of pr₁^*𝒮^∨ ⊗ pr₂^*𝒪(1). For V of rank n, c_n(V ⊗ L) = Σ c_{n−i}(V)c₁(L)^i, with every coefficient equal to 1, so the binomials are an error. I did not check the library's extension to smooth separated X.

**0E8M.** A = {Σ aᵢtⁱ : a₁ = 0}, so m_A = t²k⟦t⟧ = m_B². The library infers that the map on cotangent spaces is nonzero from injectivity on m_A, which does not follow.

The printed lemma is true:
- (4) gives m_B = m_A B + m_B².
- Nakayama over B (m_B is finitely generated) gives m_B = m_A B.
- Then B/m_A B equals the residue field of A, and Nakayama over A gives B = A.

Given (2), the library's hypothesis is equivalent to (4), so its version is true but needlessly recast.

**0EZV.**
- 𝒪^sh_S is ind-étale over 𝒪_{S,s}, so the base fibre is a profinite set of K-points, namely the lifts.
- Both minimal primes of 𝒪^sh at the node lie over the generic point η, so there are lifts on and off the branch.
- 𝒪^sh_{X,x̄} = 𝒪^sh_S/(e).

This needs "=" read as the canonical map. Under an abstract-isomorphism reading, C(T_e, ℤ) ≅ C(T, ℤ) can hold for infinite T. I did not check the correction ("at every lift") in detail, but it is the evident repair.

**0DHM.** What I checked:
- X is strictly henselian, so its higher cohomology vanishes.
- H¹(E, ℚ) = ℚ, from the normalization sequence.
- H¹(Y, ℚ) = H¹(Y, ℤ) ⊗ ℚ = 0 for normal, quasi-compact Y.
- The blow-up chart y′² − x′³ − x′² + z = 0 is smooth, and the tangent cone's only singular point lies in that chart.

I did not check the Mayer–Vietoris identification of RΓ(U, ℚ); only the cokernel injection in H² is needed. Nothing in the section excludes non-torsion K.

**0EJA.** A plausible mechanism is that the inequalities use δ^Y_Z(y), which agrees with dim({y}‾) when A/I is catenary; this is from memory and unverified. If 𝒪^∧_{X,y′} means the m-adic completion, hypothesis (4) holds automatically, since complete local rings are excellent. I therefore cannot judge the shape of the correction. The library itself leaves open whether (4) is needed.

**0ENK.** "Canonical" already asserts that the map does not depend on the choice. The usual argument (dominate two elementary étale neighbourhoods by a third) is routine, so whether this is a real gap depends on the unpasted proof. The library's "decent" hypothesis is redundant, because Stacks defines integral algebraic spaces to be decent (from memory).

**0ENC.** The caveats about part (1), which concern two descriptions of 𝒦(ℱ) and the unproved 0EMD, are limitations of the library, not claims against the source.

**0FGN.** Hypotheses 0FGM, 0FFP, 0FGJ and generation are carried as data because 0FGC is not constructed in the library. "What the source's proof has to earn" describes the proof's structure, not a defect in it.

**0FC5.**
- Stacks characterizes Dedekind domains as Noetherian normal domains of dimension at most 1 (from memory; the library agrees), so fields qualify.
- The reference to Example 02QN signals that dimension one is intended, but it does not exclude a point: Spec k with δ ≡ 0 is a valid Situation.
- S is a disjoint union of normal integral schemes, so "no zero-dimensional component" is equivalent to the other file's "components of dimension one".

**0F4A.** The excerpt says "This is [Stacks, Tag 0F4A]. The argument is the source's." The claim about 087F, that finite type alone is insufficient, cannot be judged from the packet.

**0FCB.**
- Spec k dominates S, so rule (1) gives [Spec k]_{−1} = 0.
- The section's own sentence "relative dimension d − 1" also fails over a field component, confirming that the text presupposes dimension one; the literal hypothesis admits the counterexample.
- The repair keeps the first clause unconditional and restricts the second to X₁. This contains the version that simply excludes zero-dimensional components.

**04G8.** The 04CY(5) fault concerns arbitrary set-valued functors. Algebraic spaces are separated for the étale topology, so 04G8 is unaffected. "Become equivalent unconditionally" refers to the library's own earlier partial results.

**0EX4.** I did not check the finite-type conclusion over an arbitrary base.