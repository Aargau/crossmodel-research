# 081V: whether the Stacks size convention excludes the library's oversized algebra

## Q1. The claim

The library says 081V is false as printed, and the claim is about 081V itself; 081W is cited only as a tool. Its argument: the category of quasi-coherent 𝒪_X-algebras is unbounded in size, while every direct image f_*𝒪_Y has fewer than `B.cutoff` sections over each étale chart. So an algebra with at least `B.cutoff` sections over some chart is not a direct image, and no anti-equivalence exists (`not_nonempty_affineAlgebraAntiEquivalence_of_hasNonzeroAffineChart`).

What it proves instead: f ↦ f_*𝒪_Y is an anti-equivalence onto `BoundedQuasicoherentAlgebra`, compatible with arbitrary base change (`affineAlgebraAntiEquivalence_bounded`). It also proves that the bounded algebras are exactly the essential image.

## Q2. The readers

**Reader A**
- "The size bound is a standing Stacks convention": **correct**. The Conventions section of spaces-morphisms.tex, which is 081V's chapter, says "all rings A considered have the property that Spec(A) is (isomorphic) to an object of this big site."
- "as the library's own docstring concedes ('the same bound is implicit')": **correct** as a quotation. The bound is in fact stated explicitly in the chapter, not merely implicit.
- "In a cutoff model, an algebra with at least cutoff-many sections over some chart has no relative Spec in the site": **correct**. This is `not_mem_essImage_…_of_cutoff_le_mk_sections`. The reason: f_*𝒪_Y(V) = 𝒪(Y ×_X V), and Y ×_X V is a scheme in the site.
- "The source excludes such algebras by convention": **correct**. The convention's text, now supplied, confirms what A quoted from memory (see Q3).
- "The bounded target is exactly the essential image, so the repair loses nothing": **correct**, by `sectionsBelowCutoff_of_mem_essImage` and `essImage_boundedPushforwardAlgebraFunctor_iff`.
- "nothing to correct in the source": **correct** (see Q3).

**Reader B**
- "The oversized algebra comes from allowing a larger size range for algebras than for affine spaces": **correct**. The library's target is unbounded; its site is cut off.
- "On an affine chart the inverse construction is ordinary relative Spec": **correct**. The printed proof applies 01SA on U and R; over an affine chart Spec R this is Spec of the R-algebra of sections.
- "Allowing a ring too large for its spectrum to belong to the chosen site creates the claimed failure of essential surjectivity": **correct**.
- "The library itself describes the matching size bound as implicit": **correct** as a quotation.
- "the packet … omits the underlying convention's text": **correct** of B's packet. Item 3 now supplies it.
- KIND `reading`: defensible, but the convention is explicit text and the sentence of 081V is not ambiguous. I prefer `missing-hypothesis`, the kind of fault the library alleges.

## Q3. The decision

The library's counterexample works like this. Suppose X has an étale chart Spec R → X with R ≠ 0, and take 𝒜 = 𝒪_X[x_i : i ∈ I] with #I ≥ cutoff. Because R ≠ 0, the monomials x_i are distinct, so

#𝒜(Spec R) = #R[x_i : i ∈ I] ≥ #I ≥ cutoff.

I am inferring that this is the construction behind `…_of_hasNonzeroAffineChart`; I cannot see it.

**It defeats the printed conclusion only if the printed hypotheses allow it, and they do not.** By the chapter's standing convention, the ring R[x_i] is a "ring considered", so Spec(R[x_i]) must be isomorphic to an object T of the big site. Then T is affine with Γ(T, 𝒪_T) ≅ R[x_i]. But the library's own documentation says affine schemes of its site have fewer than cutoff global sections; that is exactly why f_*𝒪_Y(V) is bounded. Hence #R[x_i] < cutoff, a contradiction.

So the algebra violates a standing assumption of the source and is not a counterexample to 081V as printed. The library has formalised the target category without that convention, and its bound reinstates it.

For algebras that satisfy the convention, the printed proof goes through. Each application of 01SA on U and R produces schemes of the site. That the Stacks big site is closed under the glueing used there is something I recall from the Sets chapter; it is not shown in the packet.

The library itself implicitly concedes the reverse direction: it proves `essSurj_boundedPushforwardAlgebraFunctor`, so every bounded algebra does have a relative Spec in the site.

The omitted verifications in the printed proof (the equivalence relation, base change) are not at issue, and the library proves base change.

## Q4. The correction

**Natural.** The bounded target is precisely the essential image, and that is the class of algebras the convention admits. One residual question I cannot check: whether "#𝒜(V) < cutoff for all V" coincides ring-by-ring with "Spec(𝒜(V)) lies in the site". This depends on the library's definition of its site. It does not matter for the verdict, because the library proves the bounded class equals the essential image.

The base-change clause stays intact. g^*(f_*𝒪_Z) ≅ f'_*𝒪_{Y×_X Z}, so pulled-back algebras remain bounded.

## Not checked

- The Lean proofs themselves.
- The construction inside `…_hasNonzeroAffineChart`.
- The library's definition of its site and its cutoff.
- The closure properties of the Stacks site, which I have from memory as noted above.

**Verdict**

    081V | fails | missing-hypothesis | natural | The Conventions section of 081V's own chapter requires every ring considered to have its spectrum in the big fppf site, which excludes the library's oversized algebra, so the cutoff bound is an artifact of formalising the target without that convention and the bounded statement is exactly what the source means.