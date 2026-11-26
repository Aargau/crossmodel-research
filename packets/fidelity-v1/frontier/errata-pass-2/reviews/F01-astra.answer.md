09H4 | fails | missing-hypothesis | weaker | Frobenius is bijective on the algebraic closure where the roots are counted.  
03OJ | stands | missing-hypothesis | natural | A full subcategory can have an internal covering overlap on which the sheaf matching condition loses information.  
049E | stands | missing-hypothesis | natural | Universal injectivity allows empty fibres, while the printed definition of weakly radicial requires a point in every fibre.  
02R8 | stands | false-statement | natural | The inverse image can meet only components of smaller dimension.  
01YL | stands | missing-hypothesis | natural | On the spectrum of a field all four hypotheses allow the property of being nonzero.  
02XX | stands | reading | natural | Literal equality of pullback functors can hold even when no choice of cartesian lifts composes strictly.  
0EZK | stands | missing-hypothesis | natural | The nodal curve gives a counterexample, and the library’s étale-base-change version supplies the hypothesis the proof uses.  
03VQ | stands | parameter-range | natural | The definition permits all the sets \(S_d\) to be empty, and the endpoint \(a=q\) occurs.  
01YI | stands | edge-case | natural | On the empty scheme both hypotheses hold for the identically false property.  
01FG | not-a-claim | other | none | The library supplies the verification that the section explicitly omits.  
02S6 | stands | false-statement | natural | A sheaf supported at the zero section can contribute a cycle there without having any embedded associated point.  
00YA | not-a-claim | other | none | The alleged coequalizer error in the excerpt concerns 05UY.  
04LP | stands | false-statement | natural | An automorphism of one source fibre need not carry the specified lifts to each other.  
0EZY | not-a-claim | reading | none | The section opening supplies the quasi-compactness and quasi-separatedness assumption on \(g\).

**09H4.** The map \(x\mapsto x^p\) sends the roots of \(P(x^p)\) bijectively onto those of \(P\), including for the zero polynomial. The library counts roots in \(F\) in its counterexample. In \(\overline F\), \(x^p-t\) has the unique distinct root \(t^{1/p}\).

**03OJ.** Take \(S=\operatorname{Spec}k\) and \(V=\operatorname{Spec}L\) for a nontrivial finite purely inseparable extension. Their full subcategory has one nonidentity arrow \(V\to S\). Declare it and the identities singleton covers. Internal base changes exist, all covers are fpqc, and identities refine Zariski covers. Internally \(V\times_S V=V\), so every element of \(L\) matches, but only elements of \(k\) descend.

**049E.** The empty inclusion into \(\operatorname{Spec}K\) stays injective after every base change. The pointwise requirement described for \((\beta)\) is vacuous there. Its fibre over the identity of \(\operatorname{Spec}K\) is empty. Surjectivity supplies exactly the missing nonemptiness and is already necessary by clause (1).

**02R8.** Over a field with base dimension value zero, take \(Z=Y=\operatorname{Spec}k\sqcup\mathbb A^1_k\) and include the first summand. This open immersion is flat of relative dimension zero under the section’s definition. The inverse image has dimension zero and \(Z\) has dimension one. Taking the supremum over components met by \(f\) also retains the printed irreducible case.

**01YL.** Nonzero finite-dimensional vector spaces satisfy extension closure and condition (2). The one-point spectrum has no proper integral closed subscheme. In (4), take \(G=G'=k\), since the only qualifying ideal is \(k\). The zero sheaf has empty support contained in \(Z_0\), so the conclusion itself requires \(\mathcal P(0)\).

**02XX.** The terminal-base example only disqualifies one choice on a split fibration. Instead take \(BC_4\to BC_2\) induced by the quotient. Every pullback functor on the fibre \(BC_2\) is the identity by centrality. A split cleavage would lift the generator to an element squaring to the identity, but both lifts have order four. Requiring the canonical comparisons to be identities recovers the intended criterion.

**0EZK.** Off the node the map is an isomorphism. Over the node only \(t=1\) survives, with residue field \(k\). The bijection is a homeomorphism since proper closed subsets of both curves are finite unions of closed points. The étale quadratic has roots \(t,t+1\) upstairs and neither belongs to \(A\). The proof needs submersivity after étale base change. Its claimed equivalence with universal submersivity is unwarranted.

**03VQ.** For \(u=1\), Frobenius commutes with the procyclic generator and acts identically on the two terms of the derived coinvariants complex, so their traces cancel for every coefficient module. Empty \(S_d\) therefore work. More precisely, the first two congruences give \(a=q-\#S_1\) and \(q^2-a^2=\#S_1+2\#S_2\) as integer equalities. These exclude \(a=-q\) and permit \(a=q\).

**01YI.** The empty scheme is Noetherian and has a coherent zero module but no integral closed subscheme. On a nonempty scheme the reduced closure of a point supplies such a subscheme, hence a witness \(G\) with \(\mathcal P(G)\). Applying two-out-of-three to the identity of \(G\) gives \(\mathcal P(0)\). Thus under the printed hypotheses nonemptiness implies the zero-module hypothesis, reversing the comparison in the module notes.

**01FG.** On a tuple with a repeated index, faces retaining that repetition contribute zero. The two terms obtained by deleting one occurrence cancel by alternation and the differential signs. The documentation proves the stated preservation result and alleges no error.

**02S6.** Take \(X=S=\operatorname{Spec}K\), cycle degree zero, and \(\mathcal F\) the skyscraper \(K\) at \(0\in\mathbf P^1_K\). All dimension bounds hold. Its sole associated point is minimal in its support, so (3) is vacuous. The fibre cycles are \([\operatorname{Spec}K]\) and zero, distinct in \(\mathrm{CH}_0(\operatorname{Spec}K)=\mathbf Z\). Quantifying over all associated points excludes this example.

**00YA.** For 00YA the library reconstructs the inverse image by the canonical stalk comparison and the direct image by its adjoint mate. It treats these compatible identifications as the meaning of equality of the reconstructed point. The sentence calling an assertion false expressly names 05UY.

**04LP.** Take the pair groupoid of \(k=\mathbf Q(t)\) over \(\mathbf Q\). After one source extension \(K/k\), the points \(y=t,t^2\) have unique lifts. Over \(\bar K\) the localized projective line omits \(\mathbf P^1(\overline{\mathbf Q})\). Its automorphisms induce Möbius transformations preserving that set, hence with algebraic coefficients. None sends transcendental \(t\) to \(t^2\). Allowing the two embeddings of \(k\) gives the diagram described by the proof.

**0EZY.** The opening specifies the cartesian diagrams under discussion, including the condition on \(g\). The library explicitly calls its general-\(X\) theorem the complete statement. Its non-quasi-compact example explains why the standing condition matters.