07SR | fails | missing-hypothesis | weaker | The counterexample exists only in the library's size model; the Stacks convention the library itself invokes (Section 70.2) already excludes a system whose limit ring is too large for the big site.
09D5 | stands | typo | natural | On C'_{B/A} the cokernel of 𝒥/𝒥² → Ω is Ω_{B/A} = H_0(L_{B/A}), so the printed H_2 is a misprint.
087F | stands | missing-hypothesis | natural | The doubled-origin line over 𝐀¹ meets all four hypotheses, every U-admissible blowup of 𝐀¹ is an isomorphism, and the strict transform X is not injective over 𝐀¹.
09VG | stands | missing-hypothesis | weaker | 𝐀¹∖{0} → nodal curve is a homeomorphism of finite-type k-schemes, but i_*𝒪_X = k[s,1/s] is not finite over A, so it fails 0-pseudo-coherence relative to k while 𝒪_X satisfies it.
07MG | undecided | false-statement | unclear | The claim turns on how the structure morphism is defined in 07IE, and that definition is not pasted.
0935 | stands | false-statement | natural | For W a two-point discrete space and F = G = the terminal sheaf, (F ⊔ G)(W) has four elements while F(W) ⊔ G(W) has two.
09S2 | stands | false-statement | natural | With Z = ∅, conditions (2) and (3) hold for any immersion j, including j : V(x², xy) → 𝐀², which is not Koszul-regular.
086S | not-a-claim | other | none | The library states 086S with exactly the source's hypotheses; its "correction" concerns the relative Spec of 081W/081V, not this tag.
0EM9 | fails | false-statement | weaker | For L = 𝔽_p and all p elements, e = p−1 gives Σ a^{p−1} = p−1 = −1 ≠ 0, and the lemma holds in every characteristic.
08JQ | stands | missing-hypothesis | natural | Over ℤ/4, Lg^*RHom(ℤ/2, ℤ/4) = ℤ/2 ⊗^L ℤ/2 lies in D^{≤0}, while RHom_{𝔽_2}(ℤ/2 ⊗^L_{ℤ/4} ℤ/2, 𝔽_2) has H¹ = 𝔽_2.
08RF | not-a-claim | other | none | The excerpt asserts no error in 08RF; its erratum remarks concern 08SG's proof and 08RG.
07ZH | stands | typo | natural | r_φ lands in Proj(𝒜) while U(ψ) ⊂ Proj(𝒞), so r_φ^{-1}(U(ψ)) is ill-typed; the intended U(ψ∘φ) = r_ψ^{-1}(U(φ)) holds.
081V | fails | missing-hypothesis | natural | The size bound is a standing Stacks convention, as the library's own docstring concedes ("the same bound is implicit"), so there is nothing to correct in the source.
09R1 | not-a-claim | other | none | The library proves the remark's claim (even without projectivity); the alleged mistake is in 09RB (1)⇒(2), a different tag.

**07SR.** Inside a cardinal-cutoff site the counterexample is genuine. No nonempty small scheme maps to Spec of the oversized colimit field, so the sheaf limit is empty. In the source, the convention (from memory: "all rings considered have Spec in the big site") forbids this system. The library's bound on |I| is sufficient but stronger than that convention. It excludes, for example, constant systems on huge directed sets, where the statement is trivial.

**09D5.** By the naive-complex agreement the source cites, Ker(d) = H_1 and Coker(d) = Ω_{B/A}. H_2 cannot be the cokernel. Two caveats: the library's left term is naive H¹, identified with H_1(L_{B/A}) only via 08RB, which is not formalized. Four of the remark's five assertions are not formalized at all.

**087F.** Centres disjoint from U are ∅ or V(xⁿ), and both blowups are isomorphisms. X is integral, so no sections are supported over 0, and the strict transform is X. Its two origins map to one point. Quasi-separatedness would not help, since X is quasi-separated, so adding "separated" is the right repair. I did not check the proof's use of 0879.

**09VG.** I verified the counterexample: the map is bijective between irreducible curves, hence a homeomorphism. 0-pseudo-coherence requires H⁰ to be finite over a polynomial ring surjecting onto A. The library's repair is narrower than needed. The cusp normalization 𝐀¹ → Spec k[t²,t³], and Spec L → Spec K with L/K finite purely inseparable, are finite homeomorphisms that are not closed immersions on reductions. The equivalence still holds for them via the finite-pushforward lemma for relative pseudo-coherence (from memory). "i finite" is the natural hypothesis.

**07MG.** Suppose τ⁻¹F(U,T,δ) = F(U), i.e. the structure morphism factors through U_{X/S}. Then the claim holds, more simply than the library argues: at (Spec 𝔽_p, Spec ℤ/p², δ), the needed map is a ring map 𝔽_p → ℤ/p², which does not exist. Suppose instead it comes from the cocontinuous functor (U,T,δ) ↦ T. Then τ⁻¹𝒪 = 𝒪_{X/S} and the ringed square holds. Neither 07IE nor the alleged 07IM revision is pasted.

**0935.** Coproducts of sheaves are sheafified, so a section over a disconnected quasi-compact W can lie in different summands on different pieces. The library's empty-coproduct case is also valid: if W is covered by the empty family, the initial sheaf has one section over W. Part (2) survives because finite direct sums commute with sections. The replacement (0738(3) plus the finite-subcoproduct presentation) is exactly what the proof uses.

**09S2.** For i : ∅ → Y, the ideal is generated by the unit 1, so i and j∘i are Koszul-regular and the conormal sequence is zero. This is not only an edge case: take Y = Y₁ ⊔ Y₂ with Z ⊂ Y₁ and j non-regular on Y₂. Localizing j's regularity near i(Z) is the natural repair. I did not check whether 0690 is pointwise.

**086S.** The size condition on f_*𝒪_Y is proved rather than assumed, so the hypotheses and conclusion are the source's.

**0EM9.** The library's step "g^e S_e = S_e, hence S_e = 0" divides by g^e − 1, which is zero when (p−1) | e. General proof, valid in any field: the Vandermonde matrix V = (α_i^e) for 0 ≤ e < n is invertible because the α_i are distinct. V·(1,…,1)ᵀ = (p_0,…,p_{n−1}), and (1,…,1) ≠ 0, so some p_e ≠ 0. The library's hypothesis makes its theorem trivial, since e = 0 gives n ≠ 0. Whatever the Lean refutation proves, it is not the printed statement.

**08JQ.** Checks:
- ℤ/4 is self-injective (Baer's criterion).
- Tor_i^{ℤ/4}(ℤ/2, ℤ/2) = ℤ/2 for every i.
- E is pseudo-coherent, and 𝒪_X is bounded and flat.

This assumes the precise statement is the map the library writes, since the proof is not pasted. Finite Tor dimension of g is exactly what the failing step needs.

**08RF.** The excerpt says no declaration carries the 08RF attribute.

**07ZH.** I verified on primes: q avoids ψφ(𝒜₊) if and only if q ∈ U(ψ) and ψ⁻¹q avoids φ(𝒜₊), using φ(𝒜₊) ⊂ ℬ₊. The other two identities are well-typed as printed, and the library keeps them.

**081V.** In a cutoff model, an algebra with at least cutoff-many sections over some chart has no relative Spec in the site. The source excludes such algebras by convention (wording from memory). The bounded target is exactly the essential image, so the repair loses nothing.

**09R1.** The remark's "details omitted" claim is what the library proves.