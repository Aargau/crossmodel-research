0FUU | stands | missing-hypothesis | natural | A smooth centre can contain an open component on which both degree-zero comparisons fail.  
0G7I | not-a-claim | other | none | The excerpts attribute the Čech base-change error to 0G7U.  
0GAA | stands | false-statement | natural | Even for an invertible ideal, \(I^qM\) can vanish while the twisted pullback has nonzero global sections.  
0FZ4 | stands | edge-case | natural | In dimension zero both printed truncations retain \(H^a(K)\).  
0G7U | stands | missing-hypothesis | natural | The description of the second diagram uses a Čech base-change isomorphism for arbitrary coefficients.  
0A3H | not-a-claim | other | none | The documentation explicitly endorses 0A3H and assigns its submersivity objection to 0EZK.  
0G5J | stands | missing-hypothesis | natural | On a component contained in the centre, the degree-zero comparison can have no retraction.  
0GEU | stands | missing-hypothesis | natural | The example works over \(\mathbb Z\), but its unqualified assertion about the product fails over a field.  
0BIH | fails | typo | wrong | The library drops the exponent \(e\) from the sign when raising the product of the roots to the \(e\)-th power.  
0EFI | stands | parameter-range | natural | At \(d=-1\) and \(s=1\), the hypotheses allow a local cohomology module with zero annihilator.  
0FIF | fails | reading | natural | The library treats the canonical rational extension of the cycle class map as a change to the theorem.  
0FV4 | not-a-claim | other | none | The library supplies a pullback calculation that the source expressly leaves to the reader.  
0FXE | stands | false-statement | natural | Even when both totalizations vanish, morphisms of Postnikov systems over a fixed chain map can differ at an intermediate object.

**0FUU.** Take \(S=\operatorname{Spec}k\), let \(X\) be two copies of \(S\), and let \(Z\) be one copy. This even makes \(Z\) a proper closed subset. On that component the centre ideal is zero, so its Rees algebra has empty Proj. Both maps for \(a=0\) restrict to \(k\to0\). Empty interior excludes precisely the codimension-zero charts. The cross-referenced blowup lemma is not reproduced.

**0G7I.** The printed remark does have an independent index typo. Restriction from the face omitting \(i_j\) should land in the term indexed by the full tuple \(i_0,\ldots,i_{p+1}\). The library excerpts discuss pullback of the resulting complex under a morphism of schemes, a claim made in 0G7U.

**0GAA.** For \(A=\mathbb Z\), \(I=(2)\), and \(M=A/I\), the blowup is the identity. For every \(q\ge\max(1,q_0)\), its twist corresponds to the free rank-one module \((2^q)\). Thus \(H^0=I^q\otimes_A M\cong\mathbb Z/2\), while \(I^qM=0\). The excerpt identifies this free rank-one \(A/I\)-module as admissible for \((n,c)=(1,0)\). The defining condition is not pasted.

**0FZ4.** On \(\operatorname{Spec}k\), put \(k\) in degree \(a\). The gap condition is vacuous, and the proposed isomorphism would give \(k\cong k^2\) in that degree. Cutting at \(a+d-1\) and \(a+d\) counts each degree once. For \(d>0\) the assumed vanishing identifies the lower truncation with the printed one.

**0G7U.** “Namely” could carry quasi-coherence into the first mention of the equality. The lower-arrow description repeats it after explicitly dropping quasi-coherence. In the diagonal example, every neighbourhood of the origin meets the generic point of \(y=0\) inside \(D(x)\), forcing sections of the extension by zero there to vanish. The pulled-back degree-one stalk is zero. Upstairs the corresponding stalk is \(k[t]_{(t)}[1/t]=k(t)\). The canonical comparison still supplies the arrow.

**0A3H.** The excerpt says “this tag needs no erratum.” Its submersivity argument uses surjectivity, which follows from the fibre hypothesis under the convention that connected fibres are nonempty. The packet does not quote the connectedness definition. That convention question does not change which tag the documentation criticizes.

**0G5J.** For \(S=X=Z=\operatorname{Spec}k\), the blowup is empty, so its derived pushforward is zero. At \(a=0\) any proposed retraction would make the identity of \(k\) factor through zero. The two-component example for 0FUU gives the same obstruction with a proper centre. Empty interior removes it.

**0GEU.** On \(\operatorname{Spec}k\) the product is a vector space on a point. Over \(\mathbb Z\), the sections \((2^{-n})_n\) on \(D(2)\) have no common denominator \(2^N\). In general a common denominator for \((t^{-n})_n\) forces \(t^j(1-tb)=0\) for some \(j,b\). Conversely that equation makes \(D(t)\) clopen, so localization there projects onto a direct factor and commutes with products.

**0BIH.** The characteristic polynomial \(P^e\) has constant coefficient \(a_d^e=(-1)^{de}\det(m_\alpha)\), giving exactly the printed sign. Take \(\alpha=1\) in \(\mathbb C/\mathbb R\). Then \(P=x-1\), \(d=1\), and \(e=2\). Multiplication by \(1\) has determinant \(1\), and the library formula gives \(-1\).

**0EFI.** In the semilocal example the only prime outside \(V(I)\) is \(0\), which lies outside \(T\). There the depth-plus-dimension sum is \(1>d+s=0\). Every admissible \(J_0\) is \((x^r)\) for \(r\ge1\), and \(H^1_{J_0}(A)=A[1/x]/A\) has zero annihilator. Every power of \(J_0I\) is nonzero. Separately, \(J'\subset J_0\) gives the canonical support map from \(R\Gamma_{J_0}\) to \(R\Gamma_{J'}\), reversing the printed arrow.

**0FIF.** The target is a \(\mathbb Q\)-algebra, so every ring map from \(\mathrm{CH}^*(X)\) extends uniquely to its rationalization. On smooth \(X\), evaluating the operational Chern character on \([X]\) gives its corresponding Chow class. These two canonical identifications give the printed equation its usual meaning and preserve both grading and pullback compatibility.

**0FV4.** At a stalk the two-term differential is injective with projective cokernel \(\Omega_{P/Y}\). The resulting short exact sequence splits, so tensoring along \(i\) preserves injectivity. This supplies the degree-\(-1\) vanishing after pullback. The excerpt attributes the local projectivity argument to the source and formalizes just this step.

**0FXE.** In \(D(k)\), take split triangles with terms listed from index zero. Use \(X=(0,k,0,k[-1])\), \(Y=(0,k,k[-1],0)\), \(X'=(k[1],0,k,0)\), and \(Y'=(k[1],k,0,0)\), with identity arrows between matching nonzero terms in each triangle. Both terminal objects vanish, giving (1) and (2). Over the zero chain map, any scalar \(g_1:k\to k\) is compatible with all other \(g_i=0\).