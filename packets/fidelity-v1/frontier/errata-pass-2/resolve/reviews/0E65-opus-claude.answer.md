**Q1. The claim**

The library says 0E65 is false as printed. Its counterexample is k = ℝ, X = V(T₂(T₀²+T₁²)) ⊂ P²_ℝ and C = V(T₀²+T₁²). Here C_ℂ is two lines meeting in a point, so it is not a *disjoint* union of rational bridges.

In its place, at the same hypotheses and for every K/k, the library proves something weaker. C_K is the scheme-theoretic *union* of finitely many rational bridges of X_K, namely the reduced irreducible components of X_K lying over C. Separately, it proves the disjoint form when C is geometrically integral over k′. The claim is made about 0E65 itself.

**Q2. The readers**

Reader A:
- "C is a rational bridge over ℝ": **correct**. This is checked against 0E3M in Q3.
- "X is a reduced plane cubic with H⁰ = ℝ": **correct**. The factors T₂ and T₀²+T₁² are distinct and irreducible. Also H¹(P², 𝒪(−3)) = 0.
- "Nodes at (0:0:1) and at the degree-2 point C∩L": **correct**. Over ℂ the three lines are not concurrent, so each singular point is an ordinary double point. I rely from memory on the source's definition of node and at-worst-nodal, which is not pasted.
- "H⁰(C) = ℝ, H¹(C) = 0, deg(C∩X′) = 2": **correct**.
- "X_ℂ is a triangle; each line of C_ℂ is a bridge; the lines meet": **correct**. M₊ meets L ∪ M₋ in the two distinct points (1:i:0) and (0:0:1), a reduced divisor of degree 2 on M₊ ≅ P¹_ℂ.
- "C_K is reduced (Cohen–Macaulay and generically smooth)": **correct**. For K = ℂ this is visible, since (T₀+iT₁)(T₀−iT₁) is squarefree. For general K it uses the 0E3M fact that the points of C∩X′ are smooth on C, plus the fact that CM ascends along field extensions. That last fact is from memory and not pasted.
- "Checked the definition from memory": accurate self-report. The pasted 0E3M bears it out.

Reader B:
- "The conic splits as claimed; C is integral, has genus 0 and meets the line in degree 2": **correct**.
- "Over ℂ the lines meet, giving a connected reducible curve": **correct**.
- "This defeats disjointness if bridges are integral components with those numerical properties": **correct**. 0E3M confirms that condition holds.
- "A geometric-integrality requirement would exclude it": **correct as a conditional**. C is not geometrically integral over k′ = ℝ. But 0E3M imposes no such requirement, so the conditional does not apply.
- "The packet omits the definition; the Example is decisive": true of B's packet. The Example, now pasted, decides the point in the library's favour.

**Q3. The decision**

0E3M defines a rational bridge as "an irreducible component C ⊂ X (viewed as an integral closed subscheme)" satisfying (1)–(3). Nothing more is required, in particular no geometric integrality. Checking each hypothesis:

- **X.** X is proper over ℝ and of dimension 1. From 0 → 𝒪(−3) → 𝒪 → 𝒪_X → 0 and H¹(𝒪_{P²}(−3)) = 0, we get H⁰(X, 𝒪_X) = ℝ. Over ℂ, X_ℂ = L ∪ M₊ ∪ M₋ with M_± = V(T₀ ± iT₁). The pairwise intersections (0:0:1), (1:i:0) and (1:−i:0) are distinct, so X has at worst nodes.
- **C is a component.** T₀²+T₁² is irreducible over ℝ, so C is an integral component.
- **(1).** X′ = V(T₂) ≠ ∅.
- **(2).** C∩X′ = V(T₂, T₀²+T₁²) ≅ Spec ℝ[t]/(t²+1) = Spec ℂ. From 0 → 𝒪(−2) → 𝒪 → 𝒪_C → 0 we get k′ = H⁰(C, 𝒪_C) = ℝ. So the degree over k′ is 2.
- **(3).** The same sequence gives H¹(C, 𝒪_C) = H²(𝒪(−2)) = 0, so C has genus 0. This holds under any reading of "genus" here; the genus definition itself is not pasted.
- **0E3M's derived consequences.** k′/k = ℝ/ℝ is finite separable, and k″ = ℂ. At (1:±i:0), ∂/∂T₀ = 2T₀ ≠ 0, so these points are smooth on C.

The conclusion fails at K = ℂ:

- C_ℂ = M₊ ∪ M₋ has H⁰ = ℂ and is connected, since both lines pass through (0:0:1).
- Suppose C_ℂ ≅ B₁ ⊔ … ⊔ B_m with each B_j a rational bridge, hence integral. Connectedness forces m = 1, so C_ℂ would be integral.
- But C_ℂ has two irreducible components. This is a contradiction.
- Reading "disjoint" as "pairwise disjoint inside X_ℂ" fails the same way, since M₊ ∩ M₋ ≠ ∅.

**Where the printed proof breaks.** The decomposition sentence "Set C_i = C_{K′_i}. Then C_K = ∐ C_i" is true as written. In the example n = 1, K′₁ = ℂ and C₁ = C_ℂ. The proof then checks genus 0 and degree 2 for each C_i; both hold here, since K″₁ = ℂ⊗_ℝℂ = ℂ×ℂ. But it never shows that C_i is integral, that is, an irreducible component of X_K, which the definition requires. That fails exactly when C is not geometrically integral over k′, and the example is such a case.

**Q4. The correction**

The union form is the natural repair. The counterexample meets every printed hypothesis, so disjointness cannot be kept at these hypotheses. The union form keeps the real content the proof was after: every component of X_K over C is a rational bridge of X_K. In the example it is right, since M₊ and M₋ are each bridges of the triangle X_ℂ. The library also keeps the disjoint version under the extra hypothesis of geometric integrality over k′.

The union form does leave out one piece of structure: the docstring's dichotomy, that components come singly or in pairs meeting in one point. I cannot tell from the excerpts whether that is proved.

**What I could not check:**
- the Lean proofs themselves;
- whether later Stacks arguments rely on disjointness;
- the source's definitions of node, at-worst-nodal and genus, which I took from memory.

    0E65 | stands | false-statement | natural | The real conic V(T₀²+T₁²) satisfies every condition of 0E3M as printed (integral component, X′ = V(T₂) ≠ ∅, deg_{ℝ}(C∩X′) = 2, H¹ = 0) inside the nodal cubic with H⁰ = ℝ, yet C_ℂ is two lines meeting at (0:0:1), connected and reducible, so it is no disjoint union of integral bridges; the printed proof never shows C_{K′_i} is integral.