0FUU | stands | edge-case | natural | For S = X = Z = Spec k the blowup in the zero ideal is empty, so 𝒪_X → b_*𝒪_{X'} = 0 and 𝒪_Z → p_*𝒪_E = 0 are not isomorphisms.
0G7I | not-a-claim | other | none | The excerpts criticise only the note (ℱ')^• = g^*ℱ^• of 0G7U and say nothing against the construction in 0G7I.
0GAA | stands | typo | natural | For A = ℤ, I = (2), n = 1, c = 0, M = ℤ/2, the submodule I^qM is 0 for q ≥ 1 while H^0(X, p^*M(q)) ≅ ℤ/2, so the source must mean I^q ⊗_A M.
0FZ4 | stands | edge-case | natural | At d = 0 the gap condition is vacuous, and 𝒪_{Spec k}[−a] is not τ_{≤a}K ⊕ τ_{≥a}K, which is K ⊕ K.
0G7U | stands | missing-hypothesis | natural | The base change g^*j_* → j'_*g'^* can fail for non-quasi-coherent ℱ, the library's diagonal example checks out, and the remark uses the identity in its non-quasi-coherent paragraph.
0A3H | not-a-claim | other | none | The library says explicitly that this tag needs no erratum.
0G5J | stands | edge-case | natural | With the same empty blowup, Rb_*Ω^0 = 0, and 𝒪_X → 0 has no retraction.
0GEU | stands | missing-hypothesis | natural | For R a field, Spec R is a point, ∏𝒪_Y is quasi-coherent and the uncohered map is an isomorphism, so the example needs a restriction on R such as R = ℤ.
0BIH | fails | typo | wrong | The determinant is ((−1)^d a_d)^e = (−1)^{[L:K]} a_d^e, so the source is right and the library's (−1)^d a_d^e is false (for example Norm_{ℚ(i)/ℚ}(2) = 4, not −4).
0EFI | stands | parameter-range | natural | The semilocal example with s = 1 and d = −1 satisfies (1)–(4), but H^1_{(x)}(A) = A_x/A is killed by no power of J_0 I ≠ 0.
0FIF | fails | reading | natural | γ(ch(α)) is the standard abuse for γ⊗ℚ applied to ch(α) ∩ [X], and the library's version is equivalent to the source's.
0FV4 | not-a-claim | proof-gap | none | The library fills in a step that the source itself marks as omitted and does not say the source is wrong.
0FXE | stands | false-statement | natural | Under (1), the intermediate components of a morphism of Postnikov systems need not be unique; only the component Y_n → Y'_n is.

**0FUU.** The example meets the hypotheses: id is smooth and Z = X is a smooth closed subscheme. The blowup is Proj of ⊕I^n with I = 0, which is 𝒪_X in degree 0. That Proj is empty, since there are no homogeneous elements of positive degree. Nothing pasted excludes Z = X; I cannot see the More on Morphisms lemma itself. For a smooth Z ⊂ X, empty interior is equivalent to conormal rank ≥ 1 everywhere, i.e. codimension ≥ 1. That is the natural repair.

**0G7I.** The docstrings concern 0G7U. Separately, the printed 0G7I has an index slip that the library does not mention. The map should be ℱ_{i_0…î_j…i_{p+1}} → ℱ_{i_0…i_{p+1}}, coming from U_{i_0…i_{p+1}} ⊂ U_{i_0…î_j…i_{p+1}}. As printed, U_{i_0…i_p} is not contained in U_{i_0…î_j…i_{p+1}} for j ≤ p.

**0GAA.** On X = Spec ℤ, 𝒪_X(q) = I^q is invertible, so H^0 = M ⊗ I^q ≅ ℤ/2 for every q ≥ 0. Taking q ≥ max(q_0, 1) makes the example independent of what q(S) is. Zero cannot surject onto ℤ/2. Clause (5)'s "canonical map I^{…}M → H^0" exists only from the tensor product, which confirms the intended reading; (5) needs the same fix. Not checked: that the definition of an (A, n, c)-module admits ℤ/2 with its trivial presentation.

**0FZ4.** Spec k is regular Noetherian of dimension 0, and K = 𝒪[−a] has τ_{≤a}K ≅ τ_{≥a}K ≅ K. The rank shows K ⊕ K ≇ K. The form τ_{≤a+d−1}K ⊕ τ_{≥a+d}K is the right uniform statement. It equals the source's for d ≥ 1, and it holds at d = 0 because positive Ext groups vanish over fields. Not checked: whether 0FZ3(2) as formalised carries extra hypotheses.

**0G7U.** I checked the example. The stalk at the origin of ℱ_1 = j_{x*}(ℱ restricted to D(x)) is 0: near 0, a nonzero section of j_!𝒪_{D(y)} on D(x) would have non-closed support. So g^*ℱ_1 has stalk 0 there, while (ℱ')_1 has stalk k(t). One defence is that the note precedes "without assuming ℱ quasi-coherent". But that paragraph then writes g^*ℱ^• = (ℱ')^•. The slip is harmless, since the comparison map suffices there.

**0A3H.** The library disclaims any error. Its argument uses the Stacks convention that connected spaces are nonempty. That makes f surjective, hence an fpqc cover and universally submersive, which is consistent with the source.

**0G5J.** A retraction would factor id_{𝒪_X} through 0, which is impossible because 𝒪_X ≠ 0. Existence fails; uniqueness holds trivially. The points about instance-hood and naturality are the same as for 0FUU. The source's local model with n ≥ 1 shows that codimension zero is exactly the gap.

**0GEU.** I checked the library's criterion. On D(t), ∏𝒪_Y has sections ∏R_t. If t^j = t^{j+1}b, then 1/t^k = b^k in R_t and t-torsion is killed by t^j, so (∏R)_t = ∏R_t. Conversely, if (1/t^n)_n lies in the image, such an equation follows. Fields, and indeed all Artinian rings, satisfy it. On a point D_QCoh = D, so the map is an isomorphism there. The example's purpose still works with R = ℤ.

**0BIH.** The characteristic polynomial is P^e, so det = (−1)^{de}·a_d^e. The library's specific error is writing the product of the roots, each taken e times, as (−1)^d a_d^e; it drops the e-th power of the sign. The signs differ exactly when d is odd and e is even, and there the source is right (ℚ(i)/ℚ, α = 2). The declaration name suggests the Lean term may be ((−1)^d a_d)^e, which would equal the source's formula; I did not check this.

**0EFI.** I took T = {𝔭 : V(𝔭) ∩ V(I) ⊂ V(J) ∩ V(I)}, which is the library's description; the definition is not pasted. Then T = {𝔪₁} ⊂ V(I), so (3) is vacuous. Condition (4) at 𝔭 = 0, 𝔮 = 𝔪₁ reads 0 + 1 > 0. The admissible J₀ are (x^k). H¹_{(x)}(A) contains 1/x^n of unbounded order. The added case s ≤ 0 is trivially true, since H⁰ ⊂ M is Noetherian.

**0FIF.** The library's specific error is the claim that the formula "does not typecheck". For smooth X, ch(α) ∈ A^*(X)⊗ℚ is identified with ch(α) ∩ [X]. Any additive γ from CH^*(X) into an F-vector space extends uniquely to CH^*(X)⊗ℚ. So the printed statement and the library's are equivalent, as the library's own later paragraph concedes.

**0FV4.** The source flags this step as omitted. The library's step is correct: for formally smooth g, the conormal map into the pulled-back Ω_{P/Y} is locally split injective, and split monomorphisms survive any additive functor.

**0FXE.** I used the convention Y_i → X_i → Y_{i−1} → Y_i[1], with morphisms as compatible families; this is the library's description and my recollection of Stacks, but the definition is not pasted. Work in D(k):
- X is 0 → k → k[1], with Y_1 = k⊕k and Y_2 = Y_1[−1].
- X′ is k⊕k → k → k[1], with d = projection and Y′_2 = 0.
- f = (0, id, id).

Condition (1) holds vacuously, yet both g_1 = id and g_1 = id + ((x,y) ↦ (0,x)) are compatible. Not checked: that the map on Y_n is unique under (1) or (2).