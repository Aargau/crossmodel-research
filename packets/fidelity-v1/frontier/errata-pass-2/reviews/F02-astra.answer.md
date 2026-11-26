0AFD | not-a-claim | other | none | Stacks and the library agree that the example contradicts the separated-target criterion attributed to Aoki’s Erratum.  
07FT | not-a-claim | other | none | The library affirms item (9) and locates the disputed proof step in 07FH.  
05UY | stands | false-statement | natural | A point pushforward can fail to preserve an arbitrary coequalizer, while it preserves quotients presented by equivalence relations.  
0378 | fails | missing-hypothesis | weaker | The proposed projection is not open, and openness suffices for a surjection with connected fibres.  
07EV | stands | false-statement | natural | The canonical map onto the conormal module can have a nonzero kernel even for the stated short exact sequence.  
07FH | undecided | proof-gap | natural | The packet omits the printed proof needed to judge the disputed choice, and the library retains all three conclusions.  
07FJ | not-a-claim | other | none | The library affirms the resolution lemma in full and attributes the disputed choice to 07FH.  
06AC | not-a-claim | other | none | The library describes smallness as implicit in the source’s directed-set indexing.  
07IE | stands | false-statement | natural | With the usual crystalline structure sheaf, even the left vertical arrow can fail to admit a morphism of ringed topoi.  
074E | stands | edge-case | natural | The zero module is finite and its double endomorphism ring can differ from \(A\).  
06UM | not-a-claim | other | none | The library uses the pullback maps of 06UM and disputes an isomorphism asserted in 0GRN.  
07ID | not-a-claim | other | none | The printed remark asserts a morphism of topoi, exactly the structure accepted by the library.  
05ZT | fails | reading | natural | The cardinality obstruction depends on fixing a site cutoff that the library itself says may grow in the intended reading.  
053I | stands | false-statement | natural | A field admits no required nonzero \(a\), and over a nonfield every admissible chart can still fail the printed \(R\)-flatness requirement.

**0AFD.** The diagonal of \([S/A]\) is proper because its isomorphism spaces are locally copies of the proper group \(A\). Thus separatedness is compatible with the example. The packet does not independently establish what Aoki’s Erratum says.

**07FT.** The prescribed \(n=N+dc\) is positive and the generator images form a finite \(E\), as required by 07FH. The additional residue-field restriction belongs only to an untagged special case.

**05UY.** At the evaluation point \(0\) of presheaves on \(0\rightrightarrows1\), the pushforward evaluated at \(1\) is \(E\mapsto E^2\). Take the two maps from a singleton to \(\{0,1\}\) selecting its two elements. Their squares identify only \((0,0)\) with \((1,1)\), leaving three classes. The original coequalizer is a singleton. For an equivalence relation, choosing representatives and witnesses splits the coequalizer.

**0378.** The line is open in \(X\), being \(X\cap\{|xy|<1/2\}\), and its image is \(\{0\}\). Over a component of \(Y\), an open surjection remains open and surjective. A separation of its preimage would have disjoint relatively open images by fibre connectedness, separating the component. If empty fibres count as connected, surjectivity matters separately, and even a clopen inclusion can miss components.

**07EV.** Here \(C=\mathbb Z[y_1,y_2]/(2y_1,2y_2)\). The vector \((y_2,-y_1)\in C^2\) stays nonzero modulo \(2\), while its conormal image is the class of \(2y_1y_2-2y_2y_1=0\). The linear relations generate the presentation ideal, giving the claimed surjection. The formula for \(\Omega_{C/A}\) survives by taking the cokernel.

**07FH.** Failure at an arbitrary stage does not rule out a suitable later stage. The printed argument and the relevant statement of 07FG are absent, so one cannot check what licenses the choice of \(\lambda\). The described repair preserves the finite-subset condition without restricting the residue field.

**07FJ.** Item (9) invokes the approximation result. The library says it discharges that input and the later resolution steps, leaving the hypotheses and conclusion of 07FJ intact.

**06AC.** The comment explicitly credits the source with indexing by a set. It also identifies a separate declaration for descent of degree \(d\), so the plain tagged statement supplies no evidence that the refinement was lost.

**07IE.** Take \(X=\operatorname{Spec}\mathbb F_p\) and its indicated divided-power thickening \(T=\operatorname{Spec}(\mathbb Z/p^2)\). The big Zariski structure sheaf over \(X\) has \(p\cdot1=0\), as does its inverse image. A unital map to the crystalline structure sheaf would force \(p\cdot1=0\) in \(\Gamma(T,\mathcal O_T)=\mathbb Z/p^2\). The underlying topos diagram survives, and the pullback structure sheaf gives the stated alternative ringed version.

**074E.** Set \(A=k\) and \(N=0\). Then \(B=\operatorname{End}_k(0)=0\) and \(\operatorname{End}_B(0)=0\). Even allowing matrices of size zero leaves the double-centralizer equality false. Requiring \(N\ne0\) in that equality removes precisely this case.

**06UM.** The adjunction unit produces the relative pullback map. The excerpt uses two such maps to construct \(\mu\). Its objection concerns the later claim that \(\mu\) is invertible.

**07ID.** The word “ringed” occurs in the library’s criticism of 07IE and 07MG. The displayed conclusion of 07ID already has the underlying topoi as its source and target.

**05ZT.** The split example has an explicit realization, \(\operatorname{Spec}(k\oplus k^{(\kappa)})\), with square-zero second summand. Its size obstructs realization inside a fixed smaller site if that site permits the proposed sheaf as input. Enlargement accommodates the realization. The packet omits the global size conventions, so the intended reading here rests on the library’s own account.

**053I.** Take \(R=k[x,y]_{(x,y)}\), \(S=R[y/x]\), \(M=S\), and the total-degree valuation ring \(A\). Each centered chart lies in \(A\), so its strict transform \(C\) of \(S\) maps to \(A\). Thus \(C/xC\ne0\), yet \(y\) annihilates it. This contradicts \(R\)-flatness since \(y\) acts injectively on \(R/xR\). The chart-relative repair is only a predicate in the library.