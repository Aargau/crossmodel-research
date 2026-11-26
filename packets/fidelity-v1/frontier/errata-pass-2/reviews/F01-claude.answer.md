09H4 | fails | false-statement | weaker | The roots are counted in F̄, which is perfect, so every root of P has a p-th root there; the library's example counts roots in F instead.
03OJ | stands | missing-hypothesis | natural | In a full subcategory C, fibre products in C need not be scheme fibre products, and the sheaf condition on C uses the ones in C.
049E | stands | edge-case | natural | Read literally, "weakly radicial" forces nonempty fibres, so ∅ → Spec K refutes the omitted-proof claim; the slip is really in the definition.
02R8 | stands | missing-hypothesis | natural | A component of Z that f(X) misses counts in dim_δ(Z) but not in dim_δ(f⁻¹Z).
01YL | stands | edge-case | natural | When Z₀ is a closed point, condition (3) is vacuous and nothing gives P for the zero sheaf.
02XX | stands | missing-hypothesis | natural | Equal pullback functors do not control the chosen cartesian arrows; the library's own example does not refute the lemma, but BZ/4 → BZ/2 does.
0EZK | stands | missing-hypothesis | natural | The node counterexample checks out: zero sections downstairs, two upstairs.
03VQ | stands | parameter-range | unclear | u = 1 with every S_d empty is an abstract trace formula with a = q, so |a| < q fails.
01YI | stands | edge-case | natural | On the empty scheme, condition (2) is vacuous and P ≡ False satisfies (1).
01FG | not-a-claim | other | none | The excerpts only supply the omitted check that d preserves Č_alt.
02S6 | stands | missing-hypothesis | natural | A skyscraper at 0 on P¹ over a point satisfies the "embedded" reading of (3) and breaks the conclusion.
00YA | not-a-claim | other | none | The excerpts prove (1) and (2); the falsity remark is about 05UY.
04LP | stands | false-statement | natural | For the coarse groupoid of ℚ(T)/ℚ, no automorphism of a single base change carries a point over the generic point to the point over the diagonal.
0EZY | not-a-claim | other | none | The library says explicitly that this is not an erratum: g qcqs is the section's standing assumption.

**09H4.** F̄ is algebraically closed, so Frobenius is bijective on F̄, and x ↦ x^p maps the roots of P(x^p) bijectively onto the roots of P. Nothing about F is used. In the library's example, P = x − t has the root t and x^p − t has the root t^{1/p} ∈ F̄: one root each. Irreducibility of x^p − t only shows it has no root in F. The perfect hypothesis is superfluous. (For P = 0 both root sets are all of F̄.)

**03OJ.** The library's own counterexample is not shown; here is mine. Take k imperfect, L = k(a^{1/p}), C the full subcategory on {Spec k, Spec L}, and as coverings all nonempty families. C is a poset, so Spec L ×^C Spec L = Spec L with both projections the identity. The site axioms and conditions (1)–(4) all hold. The sheaf sequence k → L ⇉ L has two equal arrows, so its equalizer is L ≠ k. Requiring C-fibre products to be scheme fibre products is exactly what descent needs.

**049E.** ∅ → Spec K is universally injective, and (β) holds vacuously; its fibre is empty, not a singleton. But the remark's own phrase "surjective weakly radicial" shows the intended definition allowed empty fibres, as the radicial definition does ("empty or …"; I recall this, it is not pasted). Adding surjectivity is equivalent to that repair by base change to Spec K, so nothing is lost. I did not check the text of (β).

**02R8.** Take Y = Spec k ⊔ A¹_k, X = Spec k the first component, f the open immersion (flat of relative dimension 0, since empty fibres are allowed), and Z = Y. Then dim_δ f⁻¹Z = 0 ≠ 1 + 0. Both repairs, the sup over components meeting f(X) and the hypothesis that every component meets it, are natural. The irreducible part of the lemma is untouched. I saw only the corrected formula's name, not its statement.

**01YL.** Take X = Spec k, Z₀ = X, P = "nonzero". (1) and (2) are clear. (3) is vacuous, because the only integral closed subscheme inside Z₀ is Z₀ itself. (4) holds with G = G′ = O_X. The zero sheaf has support in Z₀ but fails P. When Z₀ is not a point, (3) with ℐ = 0 already gives P(0), so adding hzero costs nothing.

**02XX.** The library's counterexample lives over the terminal category, where every fibred category is split. It shows only that one particular choice is not a splitting; it does not refute the lemma. A genuine counterexample is BZ/4 → BZ/2:
- The fibre is BZ/2, and since the group is abelian every pullback functor is the identity.
- So both the composition law and the unit law hold as equalities of functors.
- A strict Z/2-action on BZ/2 is trivial, so any S_F with this fibre is B(Z/2×Z/2), which is not isomorphic to BZ/4.

Adding 1* = 𝟭 therefore does not repair the lemma. The tagged form, with cleavages strict on the chosen lifts, does.

**0EZK.** Spec B → Spec A is a bijection of curves matching closed points, hence a homeomorphism. Its fibres are single reduced points. In characteristic 2, z²+z+t²+t = (z+t)(z+t+1). Neither root lies in A; both lie in B. The two factors are comaximal, so X_T = X ⊔ X. Since f⁻¹h_T = h_{X_T}, the counts are 0 downstairs and 2 upstairs. Submersivity after étale base change is the minimal fix.

**03VQ.** With u = 1, LH₀(G,M) = [M →(γ−1) M] with F acting on both terms, so all its traces vanish. Empty S_d then satisfy the definition, and cd_ℓ(Ẑ^{(q)}) ≤ 1. This gives a = q. From q^n − a^n = Σ d·#S_d ≥ 0 one gets |a| ≤ q, and a = −q fails at n = 2. The sharp bound is −q < a ≤ q. The library's exact corrected statement is not shown.

**01YI.** Spec of the zero ring is Noetherian, and integral schemes are nonempty, so (2) is vacuous. P ≡ False satisfies (1), and the zero module is coherent. On a nonempty X, (2) gives some G with P, and the sequence 0 → G → G → 0 → 0 then gives P(0). So the only failure is X = ∅, and both repairs (assume P(0), or assume one integral subscheme, i.e. X ≠ ∅) are minimal.

**01FG.** The excerpts formalize the verification the source omits and assert no error.

**02S6.** Take X = S = Spec k, δ = dim, cycle index k = 0, and F = κ(0) on P¹. (1) and (2) hold, and F_∞ = 0. F's only associated point is 0, which is not embedded, so the "embedded" form of (3) is vacuous. The conclusion [pt] ~ 0 fails, since Spec k has no nontrivial rational equivalences. Quantifying (3) over every associated point excludes this F (δ = 0, which is not < 0). That is also how the source's own proof uses (3).

**00YA.** The excerpts only read "equal" as the canonical comparison isomorphism. The "false as stated" remark is about the eighth property in 05UY, a different tag.

**04LP.** R_{k′} = Spec(ℚ(T₁)⊗_ℚ k′). Any k′-automorphism of it is a Möbius map preserving ℚ̄∪{∞}, so it is defined over k′∩ℚ̄. It therefore sends a point α to a point algebraic over ℚ(α). A point over the generic r needs α independent of T; the point over the diagonal r′ is α′ = T. No such automorphism can carry one to the other. With two embeddings of k into k′, the identity works, and that is the form 02YF gives.

**0EZY.** The library carries the section's standing qcqs hypothesis on g and records explicitly that this is not an erratum.