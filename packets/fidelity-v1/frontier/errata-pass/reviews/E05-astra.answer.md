0EZY | not-a-claim | reading | The section supplies the hypothesis on \(g\), and the library explicitly accepts the lemma in that setting.  
0F9Y | stands | false-statement | Clause (9) demands a global degree bound that can fail even on the complement of the divisor.  
0FHT | stands | false-statement | The identity and complex conjugation are distinct surjections with the same real trace.  
0FIE | stands | proof-gap | On the grading described in the packet, (A3) does not give the surjectivity needed for the reported application of 0FI9.  
0G8C | undecided | false-statement | The tensor shift contributes the claimed sign, but the packet does not establish the net sign in the source’s Gysin formula.  
0GBN | stands | typo | The printed reference points to the composition lemma where the cancellation lemma fits.  
0GEK | stands | parameter-range | For \(A=k[x]\) and \(a=0\), condition (2) holds while condition (1) fails.  
0GIC | not-a-claim | reading | The library records the source’s explicit reliance on an external algebraization result.  
0GV6 | stands | typo | The descending filtration has strata \(Z_i\setminus Z_{i+1}\), and the printed predecessor is undefined at \(i=0\).  
0GVN | undecided | missing-hypothesis | The packet omits the size conventions needed to tell whether the alleged counterexample is an allowed diagram.

**0EZY.** The opening quantifies over squares with \(g\) quasi-compact and quasi-separated. The proposed infinite disjoint union \(T\) is not quasi-compact over the point, so it tests what happens upon dropping that restriction. The documentation expressly calls this “not an erratum.”

**0F9Y.** Take one affine line for each \(n\geq 0\), with its origin as divisor and \(\mathcal O[n]\) on that component. These complexes assemble into a locally bounded complex of finite locally free sheaves. On each punctured line \(b\) is an isomorphism and the divisor ideal is the unit ideal, so \(Q\) there has nonzero cohomology in degree \(-n\). No bounded representative can do this.

**0FHT.** Set \(F=\mathbb R\), \(A=F'=\mathbb C\), \(n=2\), and \(m_1=0\). Both trace composites send \(z\) to \(2\operatorname{Re}(z)\), so the displayed relation holds. The surjections disagree on \(i\). Postcomposition by any target automorphism preserves trace, which explains the ambiguity in the corrected conclusion.

**0FIE.** Tensor ordinary rational cohomology over \(\mathbb C\) with \(\mathbb Q[t,t^{-1}]\), \(|t|=-2\), taking trivial twists. Axioms (A1)–(A4) persist coefficientwise. On \(\mathbf P^1\), the hyperplane class \(h\) gives \(ht\) in degree zero. In the projective bundle basis \(1,h\), its unique \(h\)-coefficient is \(t\), excluded from the nonnegative part. This checks the obstruction for the application described in the excerpt; the source proof itself is omitted.

**0G8C.** Moving the second shift past degree \(q\) gives \((-1)^{qc}\). To settle the claim one also needs the source’s comparison of its Gysin edge map with its cup product, including signs. For \(q=c=1\) the distinction is detectable on \(E\times\mathbf P^1\) with divisor \(E\times\{0\}\) in characteristic zero: a nonzero \(H^1(E,\mathcal O_E)\) class has nonzero product with the point class. The comparison itself is absent.

**0GBN.** Composition deduces \(P(C\to A)\) from the two factors. The remark instead assumes \(P(C\to A)\) and \(P(C\to B)\) and deduces \(P(B\to A)\). The printed reference label explicitly names composition. The documentation identifies 0GBM as the matching cancellation lemma; the two lemmas can share a proof method.

**0GEK.** For \(E=A\), the dual Koszul complex is \(A\xrightarrow{x}A\) in degrees \(0,1\). Injectivity of \(x\) gives vanishing in every degree \(n\leq0\), exactly (2). But the degree-zero map in (1) is \(A\to A[1/x]\), which misses \(1/x\). This refutes the forward implication at the printed cutoff. The library’s stronger reverse implication also implies the printed reverse one.

**0GIC.** The remark says where separatedness enters, cites literature for obtaining \(x'\) under quasi-separatedness, and expressly defers a detailed proof. The library proves the contraction result conditional on obtaining \(x'\). Its “no proof in Stacks” entry identifies that dependency. The hypotheses of the external algebraization results are unavailable here.

**0GV6.** For \(1\leq i<t\), inclusion \(Z_i\subseteq Z_{i-1}\) makes the printed difference empty, so admissibility imposes no restriction on the centre. At \(i=0\) there is no \(Z_{-1}\). Using the successor gives a defined open stratum at every required index, including \(Z_{t-1}\setminus Z_t=Z_{t-1}\) when \(t>0\).

**0GVN.** The decisive question is whether an allowed directed set can lack a cofinal family small enough for the site. If the site admits coproducts indexed by every allowed \(\Lambda\), the library’s proviso holds with \(K=\Lambda\). The excerpts name a counterexample theorem but give neither its diagram nor the source’s site-size convention, so its applicability cannot be checked.