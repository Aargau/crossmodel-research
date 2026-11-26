0CNX | stands | missing-hypothesis | natural | The Spec ∏ℤ counterexample checks out: an integral extension would make 𝒪_U ⊕ I the restriction of a quasi-coherent sheaf on affine S, so I would be globally generated, but Γ(U,I)=∏2ⁿℤ generates a proper ideal of R_f.
08ZM | fails | false-statement | weaker | The proposed space is not quasi-compact (the cover {η,n}, n∈ℕ, has no finite subcover), and the printed lemma is true.
0CD1 | not-a-claim | other | none | The library formalizes the example as printed (projection to x); its remark about a y-projection concerns an earlier version that the printed text already corrects.
0CWU | stands | typo | natural | Base change of a morphism that is only locally of finite type is only locally of finite type, so "f_T is of finite type" is false as written.
0DHP | stands | missing-hypothesis | natural | For 𝓕=ℚ, descent along a proper hypercovering of a normal cusp surface would put H¹_ét(E,ℚ)=ℚ inside H²_ét(X,ℚ), which vanishes on a normal scheme.
0CEE | stands | false-statement | natural | The blow-up of ℙ¹ over 𝔽₂(t)⟦π⟧ at a point with residue field k(√t) gives equality in 0CEA with a component ℙ¹_κ where κ/k is purely inseparable.
0CDP | not-a-claim | other | none | The library proves only Pic(X)≠0 for d>1 and uses the example against 0CC5, as the source does; it says nothing is wrong.
0CE6 | not-a-claim | other | none | The excerpt describes a proof of 0CE6; the only "corrected form" it mentions belongs to Tag 0C6S.
0D7K | stands | false-statement | natural | In the unit-ratio cosimplicial ring both degree-one faces are flat, but O→O/(x₀) is mono and epi among cartesian modules without being an isomorphism.
0CNZ | stands | proof-gap | natural | The statement is true (the library proves it as printed), but the proof applies 0CNX at affine opens of an arbitrary S, which need not be retrocompact.
0CCS | stands | edge-case | natural | (𝒪_X, k) is a 𝔤⁰₀ on every such X, so the equality clause would force an elliptic curve to have genus 0.
0CWK | stands | missing-hypothesis | natural | For Spec A modulo a free ℤ-shift, the fibre over the image of the nodes carries the cofinite topology, and the flat locus is an infinite, co-infinite subset of it.
0CPQ | stands | missing-hypothesis | natural | A gerbe BH→BG, with G the étale "line with doubled origin" group over 𝔸¹, gives separated h and non-separated g.

**0CNX.** Integral implies affine, so V̄ = Spec B and B~|_U ≅ 𝒪_U ⊕ I; projecting B onto I generates I. Suppose 1 = Σ(b_i/2^N)s_i in R_f. Then 2^N = Σb_i s_i in ∏ℤ, which fails in every coordinate n > N. U is not quasi-compact: the point (2) of D(e_m) lies in no other member of the cover. The printed proof is not pasted.

**08ZM.** The lemma is true. In a quasi-compact space, Zorn gives each nonempty closed set a minimal nonempty closed subset, and T₀ makes it a single point. So every point specializes to a closed point, and opens are stable under generization; an open family covering X₀ therefore covers X. The library confuses "a point in every nonempty open" (a generic point) with "a point whose only neighbourhood is X". The Noetherian version is true but needlessly narrow.

**0CD1.** The function field extension is k(x)⊂k(x,y) with y³=x²+a, purely inseparable of degree 3; projecting to y would give degree 2, separable. At x=0, y³=a the local ring is regular (F = x²−u with u = y³−a a parameter) though not smooth. The point (0:1:0) is smooth. The 2022 history is unverifiable here.

**0CWU.** Example: X=⊔_ℕ Y and T=Y. "Of finite type" is a defined term that includes quasi-compactness. Only the locally-finite-type half of 03XH applies, and that is what is used later.

**0DHP.**
- For an m-cycle E: 0→ℚ→ℚ^m→ℚ^m→H¹(E,ℚ)→0, so H¹(E,ℚ)=ℚ.
- For normal X: ℚ_X = g_*ℚ and Galois cohomology with ℚ coefficients vanishes, so Hⁱ(X,ℚ)=0 for i>0.
- I did not fully derive Mayer–Vietoris from convergence alone.
- That ph/étale comparison needs torsion coefficients is from memory; the pasted opening imposes no torsion convention.

**0CEE.** The special fibre is C₁+E, meeting transversally in one κ-point. H¹((X_k)_red,𝒪) = coker(k⊕κ→κ) = 0, and g_top = g_geom = 0, so equality holds while H⁰(E,𝒪)=κ. Equality forces [κ_i:k] = [κ_i:k]_s only when g_i>0, which is equivalent to H¹(C,𝒪_C)≠0. Situation 0C61 is not pasted; if it demanded minimal models, this non-minimal blow-up would not qualify.

**0CDP / 0CE6.** Nothing to attack. The 0CDP mathematics as printed is fine.

**0D7K.**
- R₁=ℤ[x₁,w^{±1}] is free over ℤ[x] via both faces.
- In R₂, (w₀₂−w₀₁w₁₂)x₂=0 with a nonzero factor.
- Cartesian modules behave like G_m-equivariant ℤ[x]-modules with trivial action on the fibre at 0. Anything nonzero inside xℤ[x] has positive weight there, so the map to O/(x₀) is a mono.
- I did not check the corrected form's kernel construction.

**0CNZ.** The printed proof is not in the packet. The description that it applies 0CNX at members of an open covering is the library's, and it matches my memory. Affine opens of a non-quasi-separated S are not retrocompact. The library does not show that 0CNX actually fails in the specific instance used (finite locally free over an affine open), so the fault lies in the justification.

**0CCS.** This rests on the definition of 𝔤^r_d (deg L = d, dim V = r+1, with d,r ≥ 0), which is not pasted; I recall it from Stacks. If that definition required d ≥ 1, the claim would fail.

**0CWK.** My reconstruction:
- ℤ acts by t↦t−1, u_i↦u_{i+1}, freely since n≠0 in ℚ.
- Setting u=0, a function vanishing at infinitely many nodes is zero, so the subspace topology on the nodes is cofinite.
- A/(u_i : i≥1) is flat exactly at nodes i≤0.
- The fibre ⊔_ℤ Spec ℚ shows y has no quasi-compact representative.

I assumed the index i ranges over ℤ.

**0CPQ.** This is my own example; I have not seen the library's.
- K=ker(H→G) is open, so f is a BK-gerbe: smooth, surjective, universally injective.
- The diagonal of BG pulls back to the non-separated G, so g is not separated; the diagonal of BH pulls back to finite H, so h is separated.
- g is quasi-separated, so adding quasi-separatedness would not repair the lemma; separatedness of Δ_g is the right condition.