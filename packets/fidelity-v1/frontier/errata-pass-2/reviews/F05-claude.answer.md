0C1X | stands | edge-case | natural | At a nonsingular closed point δ = 0 and there is one branch, so (2) and (3) hold, but (1) fails because Definition 0C1W requires n ≥ 2.
0AFJ | not-a-claim | other | none | The excerpts blame 0AEU for omitting finite presentation and say Situation 0AEV already contains it, so 0AFJ is proved as printed.
0B9H | stands | missing-hypothesis | natural | The doubled-line family over Spec ∏𝔽₂ is smooth of relative dimension 1 with every Hilb^d representable, and every Hilb^d with d ≥ 1 has a component whose image in S is not open.
0BFG | stands | edge-case | natural | For d = 0 and dim A ≥ 1 the map [0] is constant, hence not finite, and nothing in the printed lemma excludes d = 0.
0C5X | not-a-claim | other | none | The "false without symmetry" remark concerns 0C5V; 0C5X already assumes symmetry and is proved as stated.
0B9A | stands | parameter-range | natural | At d = 1 the hypothesis is vacuous, yet Hilb^1 of the doubled-origin line over 𝔸¹ is not representable.
0CAR | not-a-claim | other | none | The library proves the full statement with no extra hypotheses; the only repair it mentions belongs to 07FJ.
0C5U | not-a-claim | other | none | 0C5U appears only in the references; the erratum in the shared docstring is about 0C5V.
0BHL | stands | missing-hypothesis | natural | A normalized blowup normalizes the whole space, so non-normality away from the centre breaks the equivalence.
0C5V | stands | missing-hypothesis | natural | A = [[−1,1],[0,0]], m = (1,1), I = {2} satisfies every printed hypothesis but A·x_I = (1,0) ≠ 0.
0BFZ | stands | missing-hypothesis | natural | Spec 𝔽₂ ⊔ Spec ℤ/4 (or a node blown up next to an untouched cusp) defeats the "if" direction.
0C1R | stands | edge-case | natural | At the isolated closed point of Spec(k × k[t]), A^∧ = (A')^∧ = k has dimension 0 and is not a product of DVRs.
09HQ | fails | missing-hypothesis | weaker | 𝔽_p(t^{1/p}) is normal over 𝔽_p(t) in the Stacks sense, since "splits completely" allows repeated roots, so the counterexample is not one.

**0C1X.** At a nonsingular closed point:
- (2) holds: δ = 0 = 1 − 1.
- (3) holds via the empty sequence, or via glueings away from x.
- (1) fails only because Definition 0C1W demands n ≥ 2. That definition is not pasted; I rely on memory that it says "for some n ≥ 2".

On a reduced curve, "not regular" forces x to be closed, since non-closed points have field local rings. So the added hypothesis removes exactly the regular points, which is the right repair.

**0AFJ.** The finite-presentation erratum is aimed at 0AEU. For 0AFJ the library says the hypothesis "is part of Situation 0AEV" and proves 0AFJ without change. I did not check the Hahn-series counterexample to 0AEU.

**0B9H.** I checked the key step. For a degree d ≥ 1 family D, the sets D∖D₂ and D∖D₁ are closed in D and lie over T∖T'. Their images under the finite surjection D → T cover T∖T', so T' is clopen in T. Over T∖T' the idempotents eₙ vanish pointwise and are therefore 0, so the map factors through Z. Z is nonempty ((eₙ) is a proper ideal) with empty interior (S' is dense). The pieces of Hilb^d over Z are open with image Z, contradicting openness of smooth maps.

**0BFG.** Since 2·dim A is even, |n|^{2 dim A} = n^{2 dim A}, so for n ≠ 0 the library's statement is exactly the source's. A reader would probably assume d ≠ 0 tacitly, but no such convention appears in the pasted text. Excluding d = 0 is the minimal repair.

**0C5X.** I verified the statement directly. From Am = 0 and symmetry, xᵗAx = −½Σ_{i≠j} a_ij m_i m_j (x_i/m_i − x_j/m_j)² ≤ 0. Equality forces the ratios x_i/m_i to agree along every edge with a_ij > 0. Connectivity (condition 2) then gives x = qm. No erratum is claimed or needed.

**0B9A.** The counterexample checks out. Let σ be the universal section and Hᵢ = σ⁻¹(Vᵢ). Closedness of the family makes H₁ and H₂ closed, so H_{D(y)} = H₁ ∩ H₂ is closed, and the fat-point argument then contradicts y^N = 0. For d ≥ 2, any two points of a fibre lie in one affine; prime avoidance shrinks that affine over an affine of S, which forces separatedness. So only d = 1 needs repair, and separated X gives Hilb^1 = X.

**0CAR.** The excerpts say both inputs (07QZ and 00U2) are proved and the conclusion is the full printed one. The "λ-choice repair" concerns Lemma 07FJ, a different tag, which I cannot check from the packet.

**0C5U.** Part (1) is Lévy–Desplanques. Part (2) follows by applying (1) to A·diag(m). It is true as printed, and no excerpt says otherwise.

**0BHL.** With U₁ = Spec ℤ/4 and U₂ = Spec ℤ/9 (admissible, since X∖{x₁,x₂} = ∅), the blowup at the nilpotent ideal (2) is empty, so g₁ is ∅ → U₁. The corresponding f is Spec ℤ/9 → X, which is neither an isomorphism nor has normal source. The library's phrase "every" neighbourhood has U_i∖{u_i} empty presumes constraints from 0BHA that are not pasted, but the chosen neighbourhoods suffice. I cannot check 0BB1 or 0BHA.

**0C5V.** The counterexample is verified:
- Row 1 gives 1 ≥ 1 and row 2 gives 0 ≥ 0.
- I = {2} satisfies (1) and (2).
- Ker A = span(1,1).

The alternative repair, two-sided isolation of I, also fails for non-symmetric A. For [[−2,1,1],[0,0,0],[0,0,0]] the kernel is 2-dimensional but only the whole index set qualifies. So symmetry is the right repair. A symmetric zero pattern would suffice, but the source uses the lemma only for symmetric matrices.

**0BFZ.** The blowup of Spec 𝔽₂ at its point (ideal 0) is empty, so g₁ is a one-step sequence. Then f = (Spec ℤ/4 → S) lies in the category and is neither an isomorphism nor normal. A non-degenerate version: a reduced curve with a node at s₁ and a cusp in U. Normality of S is the natural repair. Separately, the printed "{x₁,…,xₙ}" should read "{s₁,…,sₙ}", a typo the library does not flag.

**0C1R.** In Stacks, "dimension 1" does not mean equidimensional, so Spec(k × k[t]) qualifies. Its isolated point is closed, with A = A' = k:
- (6) fails because k has dimension 0.
- (8) fails because a field is not a DVR, and an empty product is 0.

The library says the source already qualifies (8) with "if dim 𝒪_{X,x} = 1", but the printed text pasted here has no such qualifier. Restricting to dim A = 1 is natural.

**09HQ.** The library's counterexample rests on the wrong definition. The section's "splits completely" allows repeated αᵢ, and normality is defined via minimal polynomials splitting over E (the definition itself is not pasted; I recall it). X^p − t = (X − s)^p splits over E, so E/F is normal, and demanding distinct roots is the error. In fact (2)⇒(1) holds in general: given a root β of the minimal polynomial of α, extend F(α) → F̄, α ↦ β, to E; then β ∈ σ'(E) = σ(E). So the separable version is a weaker theorem than the source's.