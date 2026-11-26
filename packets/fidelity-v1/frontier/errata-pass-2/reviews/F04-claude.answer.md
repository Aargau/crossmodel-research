0B5B | stands | edge-case | natural | Under the standing hypothesis dim X ≤ 1, X = Spec k with the ample sheaf 𝒪_X has (𝒪_X·X) = deg 𝒪_X = 0, so "this integer is positive" needs dim X = 1.
0AIV | stands | missing-hypothesis | natural | The sectionwise definition admits ideal sheaves not cut out by their sections, and the dual-numbers witness (ℐ(X) = 0, ℐ(D(2)) the unit ideal) refutes "it suffices to check on an affine covering"; the twisted-double refutation of the "if" direction cannot be checked here.
053U | stands | missing-hypothesis | natural | If f(x) = f(x') and x ≠ x', every x₁ closed in X_s with x₁ ⇝ x' equals x', so the set is {x'}, which is closed in X_s and does not contain x.
09R5 | not-a-claim | other | none | The library proves 09R5 and uses it as a witness against 09RB (1)⇒(2), which is a different tag.
0AIU | stands | missing-hypothesis | natural | For a large enough directed system of thickenings, the colimit sheaf has too many points over a fixed Artinian T to receive a surjection from any object of the site, so the set-theoretic clause of "formal algebraic space" fails.
09DY | fails | parameter-range | weaker | The counterexample is wrong: bt + 1 = 0 has the solution b = 1/t in 𝔽₂(t), and z = s/t satisfies z² − z = 1/t² and generates L, so the lemma holds at p = 2.
0APP | stands | edge-case | natural | On the non-quasi-separated Y = 𝔸¹_ℚ/ℤ no nonempty affine maps quasi-compactly to Y, so condition (2) is vacuous, while the zero section Spec ℚ → Y is not flat.
0B0E | stands | edge-case | natural | For disjoint lines Z, T of one ruling on a smooth quadric, Z meets T properly (emptily), but C·X − Z has class (e−1, e) and meets T with intersection number e > 0, so some Z_j meets T.
0AQ8 | not-a-claim | other | none | The library proves 0AQ8, even in a stronger form, and alleges no error.
0AJI | not-a-claim | other | none | 0AJI is proved at the source's hypotheses; only the 0AIU it relies on is corrected.
0ACA | stands | missing-hypothesis | natural | |𝔸¹_ℚ/ℤ| is an indiscrete space with infinitely many points, so dim|X| = 0 while (2), (4) and (5) fail.
0B60 | stands | typo | natural | W_a is pure of dimension s, so the cycle in the statement must be [W_a]_s, not [W_a]_r.
0AIW | stands | missing-hypothesis | natural | Discrete affine examples with ideal sheaves not cut out by their sections refute both the covering-locality claim and "ℐ_λ is an ideal of definition for λ large"; the "if"-direction counterexample is not pasted.

**0B5B.** I checked the counterexample. Spec k is proper of dimension 0, and every invertible sheaf on an affine scheme is ample. deg 𝒪 = χ − χ = 0, and (𝒪·X) is the n-coefficient of a constant polynomial, so it is 0. Nothing in the section excludes dimension 0. The identification deg_L(X) = (L·X) matches 0BEW only when dim X = 1, so dim X = 1 is the natural repair. The rest of the excerpt claims no error; the cut-off Gorenstein remark is not judged.

**0AIV.** I checked the witness. |Spec ℤ₂[ε]| has two points. Any open set containing 𝔪 is all of X, and 𝒪_{X,𝔪} = R, so ℐ(X) = 0, which is a weak ideal of definition of the discrete ring R. But ℐ(D(2)) = ℚ₂[ε] ≠ 0, and 1 is not nilpotent there. Nothing pasted says "ideal sheaf" means cut out by sections. ℤ₂ alone would serve; ε is superfluous. The twisted double is unverified. The cut-out condition is EGA's ℐ|_U = ℐ(U)^Δ. The locality fix (checking on affines inside the members) is weaker than adding that condition.

**053U.** cl_X{x₁} ∩ X_s = cl_{X_s}{x₁} = {x₁}, and this set contains x', so x₁ = x'. The example 𝔸¹_k → Spec k, with x the generic point and x' a closed point, satisfies both hypotheses. Nothing in the statement forces s ≠ s'. I did not recheck the s ≠ s' direction, which rests on the source's proof.

**09R5.** The excerpt says outright that its second half "is not a formalization of a tag" and that the alleged mistake is in 09RB. Judging 09RB would need its text (whether it says "represented by" or "direct summand of"), which is not pasted.

**0AIU.** My own check: take Λ = finite subsets F of a set I far larger than the site's size bound, with X_F = Spec k[x_i : i ∈ F]/(x_i x_j). Over T = Spec k[t]/(t²), X(T) has at least |I| points. Points that lift fppf-locally to a fixed U are bounded by the number of pairs (T' → T, T' → U), which is bounded independently of I. The texts of 0AIS and 0AIM are not pasted; I rely on the library's description of the condition as a surjection from one object. Adding exactly the necessary clause is the sharp repair.

**09DY.** The library's error is "bt + 1 ≠ 0 because t is not invertible": t is a unit in 𝔽₂(t). Take z = s/t. Then z² + z = (s² + ts)/t² = 1/t², since s² + ts = 1. In general z = s/b works for any separable s² + bs + c. The Hilbert 90 remark is also wrong: Tr(1) = 2 = 0, so 1 = σ(z) − z for some z. Restricting to p > 2 drops a true case.

**0APP.** For any nonempty T → Y, T ×_Y 𝔸¹ is a ℤ-torsor. After an étale affine trivialisation T' → T it becomes ⊔_ℤ T', which is not quasi-compact, so no finite-type β exists. Spec ℚ → Y is locally of finite type and not flat. Stacks spaces need not be quasi-separated. "Locally of finite type" matches the scheme version, where one-point sources are automatically quasi-compact. I did not recheck the corrected proof.

**0B0E.** Here d = d' = 1 and n = 2. An empty intersection is proper, so no strict inequality is required. With dim ∅ = −∞ or −1, the printed bound forces Z_j ∩ T = ∅. Since X is a hypersurface, C·X = C|_X is effective of class (e, e). The added clause "Z_j ∩ T_i proper" is the excess form of the lemma (as in Roberts and Fulton, from memory). On nonsingular X it gives the printed inequality whenever Z ∩ T_i ≠ ∅.

**0AQ8 and 0AJI.** Nothing in the excerpts disputes the source.

**0ACA.** The only translation-invariant open subsets of 𝔸¹_ℚ are ∅ and 𝔸¹_ℚ, because a closed point has an infinite ℤ-orbit in characteristic 0. |X| carries the quotient topology, so it is indiscrete and has Krull dimension 0. The chart is 1-dimensional and not quasi-finite over ℚ. No decency hypothesis appears in what is pasted. The repair (arrow out of (3) for T₀ or decent |X|) keeps every true implication.

**0B60.** Only the statement is affected; per the library, the proof and 0B1V use [W_a]_s (the proof is not pasted). Stacks defines [Z]_k only when dim Z ≤ k, so the printed [W_a]_r is undefined for r < s. The library's "printed form" relies on its own convention that this cycle is 0.

**0AIW.** My own check: R = ℤ[X₀, X₁, …]/(X_k^{k+1}) is ℤ-free, and |Spec R| = |Spec ℤ|. Let ℐ_m(U) be the nilpotent sections whose germs vanish at the primes ≤ m lying in U. Then ℐ_m(D(N)) = 0 once some prime ≤ m does not divide N, so {ℐ_m} is a directed sectionwise fundamental system. But ℐ_m(D(m!)) is the nilradical of R[1/m!], which contains X_k with X_k^k ≠ 0 and so is not nilpotent. The 0AIV witness also breaks locality. The "if" witness is not pasted.