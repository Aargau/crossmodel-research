0A3H | not-a-claim | other | The docstring says this tag "needs no erratum" and is proved at exactly the source's hypotheses; the erratum it mentions belongs to 0EZK.
0AAH | stands | edge-case | With Stacks' conventions dim ∅ = −∞ and depth(0) = ∞, the zero module fails 00N3, so "for all primes" literally forces full support, though the repair could equally sit at 00N3.
0AFD | not-a-claim | other | The excerpt encodes the remark's mathematical assertion and leaves the bibliography unformalized; it nowhere says the Stacks text is wrong.
0AFJ | not-a-claim | other | The missing-hypothesis claim is aimed at 0AEU, and for 0AFJ the docs say the hypothesis is already in Situation 0AEV.
0AVS | stands | edge-case | F = 0, G = O_X on Spec ℤ satisfies every printed hypothesis (depth of a zero stalk is ∞) and 0 → G is not an isomorphism; F = 0 is the only failure.
0AW0 | stands | missing-hypothesis | I computed H²_I(ℤ/2) = ℤ/2 ≠ 0 for I = (2) in ℤ ⊕ ε(ℚ/ℤ), so both positive-degree clauses of part (1) fail for a non-Noetherian ring.
0AYG | stands | typo | "Morphism of schemes" in a statement opening "Let S be a scheme" and using point-space and Properties of Spaces notions is a slip for "algebraic spaces over S"; the printed sentence is true but weaker.
0B5J | stands | proof-gap | The identity M' ⊗_{S'} N' = (M ⊗_S N)^{(d)} is false (S₁ ⊗ S₁ → S₂ has a kernel), so the proof's justification fails while the statement survives.
0B61 | stands | edge-case | With dim ∅ = −∞ the unguarded inequality forces Z_j ∩ T_i = ∅ whenever Z ∩ T_i = ∅, and two disjoint lines on a smooth quadric refute that.
0BBJ | not-a-claim | other | The pasted excerpt is entirely about Tag 053I and says nothing about 0BBJ.
0BMA | stands | edge-case | B = A/𝔪 is finite, normal, and empty (hence finite étale) over the punctured spectrum, yet not flat over A; only such field factors over the closed point break clause (2).
0C2N | stands | proof-gap | A proof that compactifies and applies part (1) needs E closed in the compactification, which fails when E lies over a non-closed point; the source's proof is not pasted, so this rests on the library's paraphrase.
0C6R | not-a-claim | other | The erratum in these excerpts is for 0C6S; 0C6R is only used and generalized, not disputed.
0C6S | stands | false-statement | The kernel of Pic(X')[n] → Pic(X)[n] is U/(Uⁿ·im U') for U, U' the global units, and I built a characteristic-0 thickening of P¹ × G_m where it is ℤ/n.

**0A3H.** Nothing to defeat: the docstring says the tag is proved at the source's hypotheses. Flatness and quasi-compactness are stable under base change, so going through universal submersivity adds nothing. The erratum alluded to is 0EZK's; 0EZK is not pasted, so I did not assess it.

**0AAH.** Checked: Supp(0) = ∅ has dimension −∞ (0055) and depth(0) = ∞ (00LI), so 00N3 excludes the zero module and "all primes" literally forces Supp M = Spec R. The library's class is the intended one; nothing is weakened. Caveat, from memory: 0AAG says M_𝔭 is Cohen-Macaulay "for any prime", so Stacks tacitly counts 0 as Cohen-Macaulay. The defect arguably sits in 00N3, not in 0AAH's wording.

**0AFD.** The docstring explains how the remark's one mathematical assertion is encoded (a non-effective formal object refutes the separated-target criterion) and that the citations are not formalized. The "which separatedness" paragraph picks the unqualified notion and blames nothing on the source.

**0AFJ.** The alleged defect is in 0AEU (finite presentation of Z → X absent). I checked the valuation-ring example's algebra: B = A ⊕ Iε is flat, B/IB = A/I, and εj ⊗ iε is nonzero and killed by the action map. Not checkable here: the printed texts of 0AEU and 0AEV.

**0AVS.** Depth of the zero module is ∞ by 00LI, so alternative (2) holds at every point, η included; no convention excludes F = 0. The damage is confined. If F ≠ 0 and F_η = 0, a generic point of Supp F has a finite-length stalk of depth 0 that cannot be isomorphic to a torsion-free stalk. If F_η ≠ 0, depth 0 forces (1) at η. 0AV8 and 0AV9 are not pasted.

**0AW0.** I read H^p_I as colim_n Ext^p_A(A/Iⁿ, −), the cohomology of RΓ_I (from memory; the definition is not pasted). For A = ℤ ⊕ ε(ℚ/ℤ), f = 2: A[fⁿ] ≅ ℤ/2ⁿ and Ext²_A(A/fⁿ, ℤ/2) = Hom(A[fⁿ], ℤ/2) = ℤ/2, with transition maps isomorphisms. Take M = N = ℤ/2, M' = 0: both clauses fail. No section convention makes A Noetherian. Noetherian suffices; I did not show it is sharp.

**0AYG.** The printed sentence is true and is a special case of what the library proves, so nothing is weakened. S is otherwise unused, and the point spaces and cited codimension definition are algebraic-space notions in a section about spaces. Not checked: that the printed proof uses an étale chart, and that the scheme case is 0AXP.

**0B5J.** Checked with S = k[x,y], d = 2, M = N = S(1): degree 0 of M' ⊗_{S'} N' is S₁ ⊗_k S₁ (dimension 4), of (M ⊗_S N)' is S₂ (dimension 3). Surjectivity can fail too (S = k[x], degree −1). From memory the proof does say "as can be verified directly from the definitions"; it is not pasted. Only the canonical comparison map is needed.

**0B61.** Checked: on a smooth quadric in P³ with Z, T₁ disjoint lines, C must be a surface. It meets T₁, and the component of C ∩ X through that point is a curve other than Z meeting T₁. Failure occurs only when Z ∩ T_i = ∅ and d + d' ≥ n. A reader would intend proper intersection there, which is what the library proves.

**0BBJ.** The excerpt documents an unproved predicate for 053I and two deviations from 053I (the field case; flatness over the chart rather than over R). Neither is asserted of 0BBJ. Whether the library alters 0BBJ elsewhere cannot be seen from what is pasted.

**0BMA.** A field is a normal ring in Stacks' sense and ∅ → U is finite étale, so the hypotheses hold literally; nothing printed makes A → B injective. I checked that any factor of B meeting the preimage of U is flat there, hence torsion-free of dimension ≥ 2. So only field factors over the closed point fail, and torsion-freeness removes exactly those.

**0C2N.** Checked: E is proper over κ(s), so E is closed in a projective compactification iff s is closed. Over a DVR, the blowup of P²_K at a K-point is a genuine instance with s generic. Shrinking S to make s closed still leaves quasi-projectivity of the glued X' to prove. Not checked: the source's actual proof. The statement itself is not disputed.

**0C6R.** The documentation uses 0C6R's sequence and extends its short exact sequence of sheaves to arbitrary thickenings, with the kernel of restriction of units in place of 1 + I. No defect is alleged. The printed sequence is the cohomology sequence of 0 → I → O*_{X'} → O*_X → 0.

**0C6S.** The kernel K of O*_{X'} → O*_X is uniquely n-divisible, so surjectivity holds and the kernel on n-torsion is δ(U)/nδ(U). Example in characteristic 0: X = P¹ × G_m, charts glued by y = 1/x, η = ε/x², s = t(1 + ε/x). Then c·t^m lifts only for m = 0, giving kernel ℤ/n. For affine X' the lemma holds. I did not see the library's own example.