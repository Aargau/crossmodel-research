0A3H | not-a-claim | other | The library explicitly accepts 0A3H and directs its erratum at 0EZK.  
0AAH | stands | parameter-range | Testing every prime makes even the residue field of a discrete valuation ring fail the global definition.  
0AFD | not-a-claim | other | The disputed separated-target assertion belongs to Aoki’s erratum, and Stacks supplies the counterexample.  
0AFJ | not-a-claim | other | The finite-presentation objection concerns 0AEU, and 0AFJ invokes a situation that includes the hypothesis.  
0AVS | stands | edge-case | The zero source sheaf satisfies the depth alternative everywhere and can map to a nonzero torsion-free target.  
0AW0 | stands | false-statement | For a principal ideal, a power-torsion module can have nonzero second derived power-torsion cohomology.  
0AYG | stands | typo | The scheme statement is true, but the section and its codimension reference support the intended wording “algebraic spaces.”  
0B5J | stands | proof-gap | Taking Veronese parts need not commute with tensor products, invalidating the identification quoted from the proof.  
0B61 | stands | edge-case | On a smooth quadric, the printed inequality can require a residual intersection curve to avoid a line it must meet.  
0BBJ | not-a-claim | other | Both objections in the excerpt concern 053I.  
0BMA | stands | missing-hypothesis | A finite normal algebra can have a whole component over the closed point that punctured restriction cannot detect.  
0C2N | stands | proof-gap | The exceptional curve can lie over a nonclosed point, preventing the proposed application of part (1) to a projective compactification.  
0C6R | not-a-claim | other | The library uses the exact sequence of 0C6R to challenge 0C6S.  
0C6S | stands | missing-hypothesis | Restriction on Picard \(n\)-torsion is surjective, but injectivity requires global units to lift modulo \(n\)th powers.

**0A3H.** The documentation says “this tag needs no erratum.” Independently checking its submersivity argument would require settling surjectivity, which depends here on whether a connected geometric fibre must be nonempty. The section opening gives no convention on that point.

**0AAH.** Over a DVR, the residue field has depth and support dimension zero, so it is locally Cohen–Macaulay at the closed point. At the generic point its localization is zero, with depth \(+\infty\) and empty-support dimension \(-\infty\) under the conventions cited in the packet. Thus the printed definition disagrees with the local one already over a local ring. The support-only repair also admits the zero module vacuously.

**0AFD.** The example has separated target \([S/A]\) and nonalgebraic Hom-stack. The library agrees with that conclusion. The bibliographic attribution to Aoki is explicitly outside the formalization.

**0AFJ.** The documentation identifies finite presentation of \(Z\to X\) as part of Situation 0AEV. Its counterexample uses a closed immersion defined by a non-finitely-generated ideal, so it falls outside that situation.

**0AVS.** Take \(X=\operatorname{Spec}\mathbb Z\) and \(0\to\mathcal O_X\). The source is coherent and the target torsion free. At every stalk the maximal ideal times the zero module equals the zero module, so the quoted depth convention gives \(+\infty\). Requiring an isomorphism at the generic point excludes this example.

**0AW0.** Take \(A=\mathbb Z\ltimes(\mathbb Q/\mathbb Z)\) and \(N=\mathbb F_2\) via projection. Dimension shifting gives \(\operatorname{Ext}^2_A(A/(2^j),N)=\operatorname{Hom}_A(\operatorname{ann}(2^j),N)\), since the annihilator acts trivially on \(N\). The annihilators are cyclic of order \(2^j\), and the transition maps dualize multiplication by two, which sends successive generators to preceding ones. Thus their Ext direct limit is \(H^2_{(2)}(N)=\mathbb F_2\). Taking \(M=N\) gives \(M'=0\), contradicting both higher-degree clauses of (1).

**0AYG.** The otherwise unused base \(S\), the section title, the reference to codimension for spaces, and the separate scheme lemma 0AXP all point to the broader scope. The literal statement survives as its scheme special case.

**0B5J.** With \(S=k[x,y]\), \(d=2\), and \(M=N=S(1)\), the comparison in degree zero is \(S_1\otimes_k S_1\to S_2\). It kills the nonzero tensor \(x\otimes y-y\otimes x\). Inserting the multiplication comparison gives the required commuting square on standard opens, where both composites multiply the same fractions.

**0B61.** Take disjoint lines \(Z,T\) of one ruling. To produce \(Z\) in a proper intersection with the quadric, \(C\) must be a surface. Its homogeneous equation has positive degree, so \(C\) meets \(T\). The intersection divisor on the quadric therefore has a component through a point of \(T\). That component differs from \(Z\), whereas the printed bound forces every such component to miss \(T\).

**0BBJ.** The field exception and the choice of ring over which flatness is asserted both refer explicitly to 053I. Neither addresses the finite module of prescribed rank in 0BBJ.

**0BMA.** Even requiring a nonempty surjective cover on the puncture fails to rescue (2). Take \(B=A\times(A/\mathfrak m)\) with its natural \(A\)-algebra structure. It is finite and normal, and restriction to the puncture gives the identity. The residue-field summand has \(A\)-torsion, so \(B\) fails flatness. Clause (1) concerns existence of an extension and survives this example.

**0C2N.** For a DVR \(A\) with uniformizer \(\pi\), its fraction field is \(K=A[1/\pi]\). Blowing up a \(K\)-point of \(\mathbf P^2_K\) gives a finite-type quasi-projective \(A\)-scheme with a closed exceptional \(\mathbf P^1_K\). If that curve were closed in a projective \(A\)-compactification, properness would make its singleton image closed in \(\operatorname{Spec}A\). Its image is the generic point.

**0C6R.** For a square-zero ideal, \(a\mapsto1+a\) identifies its additive sheaf with the kernel of restriction on units. Units lift locally, giving the short exact sequence whose cohomology is displayed. The possible failure of *global* unit lifting is accounted for by the connecting map.

**0C6S.** Glue two \(\operatorname{Spec}(\mathbb Q[x,t^{\pm1},e]/(e^2))\) charts on \(D(x)\) by \(t\mapsto t(1+e/x)\), fixing \(x,e\). The transition unit \(1+e/(2x)\) reduces to \(1\), and its square is the coboundary of \(t\). Any coboundary reducing to \(1\) comes from chart units with common reduction \(ct^m\), so its \(e/x\) coefficient is integral. Here that coefficient is \(1/2\), giving a nonzero kernel class for \(n=2\).