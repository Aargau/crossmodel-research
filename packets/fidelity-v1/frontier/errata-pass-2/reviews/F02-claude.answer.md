0AFD | not-a-claim | other | none | The library formalizes the remark's own point, that the separated-target criterion fails because [S/A] is separated, and blames nothing on Stacks.
07FT | not-a-claim | proof-gap | none | The only fault named is the λ-choice in the proof of 07FH, and item (9) itself is proved as printed, for arbitrary n and E.
05UY | stands | false-statement | natural | At the point "evaluate at zero" of presheaves on (zero ⇉ one), p_*E(one) = E², and squaring does not preserve coequalizers of sets.
0378 | fails | missing-hypothesis | weaker | The counterexample's projection is not open, and the printed lemma is true without closedness.
07EV | stands | false-statement | unclear | In the ℤ, (ℤ/2)² example, H₁ of NL(α) differs from H₁ of (K⊗C → C²), so no identification of the complexes exists.
07FH | undecided | proof-gap | natural | The disputed λ-choice lives in the source's proofs of 07FH and 07FG, neither of which is pasted; the library proves the printed statement in full.
07FJ | not-a-claim | proof-gap | none | The lemma is proved as printed, and the only fault mentioned belongs to the proof of 07FH.
06AC | not-a-claim | missing-hypothesis | none | The library itself says the source already contains the smallness hypothesis implicitly, by indexing over a directed set.
07IE | stands | false-statement | natural | With 𝒪_{X/S} on the crystalline side, U_{X/S} cannot be a morphism of ringed topoi, because at one object it would need a ring map F_p → ℤ/p².
074E | stands | edge-case | natural | For N = 0 one gets End_B(N) = 0 ≠ A.
06UM | not-a-claim | other | none | The excerpt says 0GRN is false and only uses the pullback maps of 06UM as a construction.
07ID | not-a-claim | other | none | 07ID asserts only a morphism of topoi; the "ringed" complaint is aimed at 07IE and 07MG.
05ZT | fails | other | natural | The fixed-site counterexample is valid mathematics, but (recalled from memory) a Stacks standing convention on ring sizes excludes it.
053I | stands | false-statement | natural | Over a field there is no nonzero a ∈ I ⊂ 𝔪, and over R the strict transform cannot be flat; both repairs are the evident ones, though not yet proved.

**0AFD.** Nothing is blamed on Stacks. The note "Which separatedness" says absolute separatedness is used. That notion implies separatedness over S, so refuting the criterion under it is indeed the stronger refutation. I did not check the bibliographic claims.

**07FT.** The complaint targets the source's justification of item (9), which is 07FH. The library proves item (9)'s statement as printed. Whether that justification really fails is a question for 07FH.

**05UY.** The counterexample is a genuine point of the topos.
- Since Sh = PSh and coequalizers are computed pointwise, p_*E(one) = Map(Hom(zero, one), E) = E².
- Take R = {r}, E = {a, b, c}, f(r) = a, g(r) = b. Then (E/~)² has 4 elements, but the coequalizer of R² ⇉ E² has 8.
- The correction holds: a quotient by an equivalence relation is a split coequalizer (choose a section), and every functor preserves those. This covers kernel pairs, which is presumably the intended use.

**0378.** The library's error is assuming that the restriction of an open map to a subspace is open.
- In X, the set X ∩ ((−1/10, 1/10) × (4, 6)) equals {0} × (4, 6), since hyperbola points with y in (4, 6) have x in (1/6, 1/4). Its image is {0}, which is not open.
- The printed lemma is true. For a component T of Y, the map f⁻¹(T) → T is open, since f(W ∩ f⁻¹T) = f(W) ∩ T.
- It is also surjective, because Stacks requires connected spaces to be nonempty.
- A clopen saturated splitting of f⁻¹(T) has disjoint open images covering T. Complementary opens are automatically closed, so closedness is never needed.

**07EV.** Here C = ℤ[y₁, y₂]/(2y₁, 2y₂), and 2 kills C₊.
- H₁ of (K⊗C → C²) is C₊². Reduced modulo (2, y₁, y₂), this is F₂⁴.
- H₁(NL) = C₊²/N, where N contains (y₂, −y₁). Its reduction is at most F₂³.
- H₁ does not depend on the presentation, so no reading of "=" survives.
- "Ω_{C/A} = M⊗C" still holds. I cannot tell whether the library's surjectivity theorem keeps it, or keeps the flat-M case.

**07FH.** The library proves the printed statement; its complaint is about the proof. "False for a general member" of the 07FG family does not show that the member the source chooses fails, and that proof text is missing. Rendering "essentially smooth" as essentially of finite presentation plus formally smooth is reasonable for local targets. I have not checked whether Stacks defines the term.

**07FJ.** The lemma is proved with no carried hypotheses. Its only dependence on the disputed step is through item (9), i.e. 07FH.

**06AC.** The "without which false" refers to the library's generalization to cofiltered categories that need not be small. It is not an erratum for the source.

**07IE.** (Spec F_p, Spec ℤ/p², δ) is a valid object: the standard divided powers on (p)ℤ_p descend, since (p²) is stable under them.
- At this object, U⁻¹𝒪 (already a sheaf) is F_p.
- A ring map U⁻¹𝒪 → 𝒪_{X/S} would therefore give a ring map F_p → ℤ/p², which is impossible.
- This is simpler than the library's automorphism argument. I could not check what 07IM now says.

**074E.** A simple algebra is nonzero, and Stacks' "finite module" includes 0. For N = 0, B = End_A(0) = 0, so End_B(0) = 0 ≠ A. Excluding N = 0 is the minimal repair. Reading "=" as bijectivity of the natural map A → End_B(N) is what the source means.

**06UM.** Only 0GRN is called false. 06UM supplies a construction used in the excerpt.

**07ID.** The library accepts 07ID's morphism of topoi.

**05ZT.** For a literally fixed site the argument is sound: X′ is affine, R ≅ k ⊕ k^{(κ)}, and faithful flatness over an object of the site bounds #R. The library's error is ignoring a standing convention. From memory, the Conventions sections of the Spaces chapters say all rings considered have their spectrum in the big fppf site. 𝒜(X) violates this, so the example is not an instance. That Conventions section is not pasted. The library's enlargement of the site formalizes that convention.

**053I.** If 𝔪 = 0, no nonzero a exists in I ⊂ 𝔪.

For clause (4) "over R", take R = k[u,v]_{(u,v)}, S = R[v/u], and A centred at the origin of that chart.
- The generic fibre of S_{I,a} is K.
- Suppose S_{I,a} were R-flat. Localizing at a prime over 𝔪 gives a faithfully flat domain B with R ⊆ B ⊆ K.
- A faithfully flat overring of R equals R, so B = R.
- But v/u ∈ B, a contradiction.

So "over R" fails for every admissible chart. The library only states the corrected target; nothing is proved yet.