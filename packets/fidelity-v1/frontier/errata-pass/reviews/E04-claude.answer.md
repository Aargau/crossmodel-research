0CA9 | stands | edge-case | For a component disjoint from C_n the contraction is an isomorphism near it, so w'_i = w_i, and this need not divide w_n.
0CD1 | not-a-claim | other | The docstring only recalls that an earlier version projected to y; the printed text already projects to x and is formalized unchanged.
0CMC | stands | edge-case | For the identity of Spec of an algebraically closed field the "moreover" clause cannot be met, since K would be algebraically closed and also the fraction field of a DVR.
0CZM | not-a-claim | other | The pasted excerpt is about Tag 053I only and alleges nothing about 0CZM.
0CZN | not-a-claim | other | Same excerpt as for 0CZM; it concerns 053I and alleges nothing about 0CZN.
0DIR | stands | false-statement | Both counterexamples check out (no lift without flatness; no properly supported lift even for flat X), though the source only calls its proposal "probably correct".
0DLR | stands | reading | With (3) read in the topological space of Y a non-decent counterexample exists, but the correction is only the étale-chart reading that the source's proof is reported to use.
0DMY | fails | reading | "Geometrically reduced and connected" means geometrically reduced and geometrically connected, so Spec Q(i) is not an instance and (7) is right as printed.
0DS4 | stands | missing-hypothesis | The line with infinitely many thickened origins meets every printed hypothesis, yet generic equality would need fibre dimension −1; the excerpts make this claim only implicitly.
0DX5 | stands | false-statement | In the stated example, surjectivity at (u,v,w) forces F'' at (u,v) to be the maximal ideal of a regular two-dimensional local ring, of depth 1, against (3).
0DZ2 | stands | missing-hypothesis | For I³ = 0 the second-step obstruction is not affine-linear in the first-step lift, and an explicit Artin–Schreier example defeats (2) ⇒ (1).
0E1T | stands | typo | Printed (3) merely restates (1), so "relative to B" is evidently meant, but the lemma is true either way.
0E30 | undecided | proof-gap | The statement is kept and the Tor computation is correct, but the printed proof and Tag 0E2N are not in the packet, so the alleged misapplication cannot be confirmed.
0EGZ | stands | false-statement | In the stated example with i = 0, no linear map of the displayed shape has kernel killed by I^c, for any c and all large n.

**0CA9.** Checked by example: over a DVR with residue field ℝ, blow up a degree-2 point of the special fibre of P¹, then a rational point elsewhere. Contracting the second exceptional curve gives w'_i = 2, w_n = 1. The map κ'_i → κ_n needs f(C_n) ∈ C'_i. It is a slip in an informal remark; from memory, the cited lemma already carries the "meets C_n" proviso.

**0CD1.** With the printed projection, k(x) ⊂ k(x)(y) with y³ = x² + a is purely inseparable of degree 3, and I see no fault in the example. Nothing in the excerpt disputes the printed text. Not checked: the history of the "2022 erratum".

**0CMC.** Étale schemes over Spec k, with k the algebraic closure of Q, have residue field k, and a uniformizer has no square root in Frac(A). The first assertion survives (A = k[t] localized at (t)). The clause fails for the identity of any field: a DVR containing k with fraction field algebraic over k is a field. Not checkable here: the 0CM2/00PH diagnosis (it agrees with my memory) and the truncated corrected statement.

**0CZM.** The excerpt describes an unproved predicate for 053I and its two deviations. Nor do I see a fault in the printed lemma: Fit_k(M ⊗ R') = aR' with a a nonzerodivisor on R'.

**0CZN.** As above. The printed lemma looks fine: Fit_{k−1}(M') dies after inverting the nonzerodivisor a, hence is zero, and Fit_k(M') = R' by 0CZM.

**0DIR.** Non-flat: Ann(f) = ∏F₂ is not finitely generated, so A/(f) is not pseudo-coherent, and K ⊗ᴸ A₀ ≅ A₀ over the square-zero surjection B → A₀ forces K ≅ B. Support: the Tor sequence gives c(p^{i+1}) = 0 for all i, so c = 0. Both verified. Caveats: the Situation is not pasted (that it assumes flatness is memory); one docstring wrongly puts O/(x − p⁰) on V(x).

**0DLR.** Verified with my own example (the library's is not shown): V = Spec(k[x] ⊕ ⊕_{n∈Z} k[x]/(x−n)) in characteristic 0, Y = V/Z by translation, f = id, F = O of V_red. Then |Y| has two weakly associated points, and the non-flat locus is the image of Z, which is not closed. No theorem is lost: the correction is the chart condition the source's proof reportedly states (proof not pasted).

**0DMY.** The adverb governs both adjectives. Part (8), and the proof's use of (5) as the library itself reports, confirm the intent, and the counterexample is too elementary to be an oversight. The "corrected" (7) is the printed (7); at most the wording is ambiguous. Not checked: the wording of 0BUG (7), which I recall as identical.

**0DS4.** The kernel of k[u,v] → ∏ O(U_n) is ∩(u,v)^{n+1} = 0, so Z = A² and dim T − dim Z = −1, while every fibre has dimension 1: the inequality holds, equality nowhere. Caveat: the excerpt aims the example at 0DS6's inequality, and its one explicit "erratum" (infinite dimensions) concerns 0DS6. For 0DS4 the library just restricts to quasi-compact f.

**0DX5.** Checked. Ass(F) = {(0), (u,w)}, and the only point of Z reached is m = (u,v,w). Surjectivity at m localizes to p = (u,v); by (1) the kernel there has finite length inside the torsion-free pR_p, so it vanishes. Since p is a "remaining" point, (3) demands depth ≥ 2. Not checked: the if-and-only-if criterion, uniqueness, the pullback clause.

**0DZ2.** My own instance: A' = F₂[ε]/(ε³), R = F₂[s,t]/(st(s+t+1)), P' = R[ε,y]/(ε³, y² + εy + ε²c), M = P/(y), Q' = P'_f, J' = (g), f = s+t, g = (s+1)(t+1). Over each localization M lifts iff c = e² + e. Take c from the nontrivial Z/2-torsor of the triangle that is trivial on D(f) and D(g). Unverified: the library's example; necessity of "M finite" (only the proof's use is cited).

**0E1T.** For K in D(A), "relative to A" uses the presentation A → A and is (1) verbatim. "Relative to B" equals (4) by definition, B → A being surjective. Both versions are true, so the change is cosmetic. Not checkable: the proof's sentence on (3) ⇔ (4).

**0E30.** Verified: Tor over B⊗B of ω_B ⊗_k B against N₁ ⊗_k N₂ is Tor^B(ω_B, N₁) ⊗ N₂, unbounded unless ω_B is free, i.e. B Gorenstein. The example satisfies the lemma's hypotheses. Missing: the printed proof and the hypotheses of 0E2N. My recollection (tor-amplitude in [a, ∞) required, applied to the pullback of M) agrees with the library, but it is memory.

**0EGZ.** I read the left side over A_m (printed A_n is ill-typed for m > n; the library fixes this silently). With B = k[y,z] and q = (y,z), the source is q^c/q^n and the target B/q^{n−1−c}. Comparing z^c φ(y^c) = y^c φ(z^c) forces φ(y^c) ∈ q^c, so y^{n−1−c} lies in the kernel while y^c · y^{n−1−c} ≠ 0. For c = 0 lengths differ.