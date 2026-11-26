07SR | fails | reading | natural | The proposed tower exceeds the index-size bound that the library itself attributes to the Stacks convention.  
09D5 | stands | typo | natural | The cokernel of the conormal differential is \(\Omega_{B/A}=H_0(L_{B/A})\).  
087F | stands | missing-hypothesis | natural | Every admissible blowup in the doubled-origin example leaves both origins in the strict transform.  
09VG | stands | missing-hypothesis | natural | The punctured normalization is a homeomorphism whose structure sheaf has nonfinite direct image.  
07MG | stands | false-statement | natural | With the pullback of the base structure sheaf described in the packet, a vertical ring map would induce a unital map \(\mathbf F_p\to\mathbf Z/p^2\).  
0935 | stands | false-statement | natural | Sections on a disconnected quasi-compact object can choose different coproduct summands on different components.  
09S2 | stands | false-statement | natural | Conditions (2) and (3) cannot detect a failure of regularity of \(j\) away from \(i(Z)\).  
086S | not-a-claim | other | none | The library proves the required size bound for \(f_*\mathcal O_Y\) under the printed hypotheses.  
0EM9 | fails | parameter-range | weaker | The sum in the proposed counterexample equals \(-1\) at \(e=p-1\), and Vandermonde proves the unrestricted statement.  
08JQ | stands | missing-hypothesis | natural | In part (2), base change to the residue field of \(\mathbf Z/4\) gives different degree-one cohomology on the two sides.  
08RF | not-a-claim | other | none | The documentation attributes the proof error to 08SG.  
07ZH | stands | typo | natural | The domain of the composite is \(r_\psi^{-1}(U(\varphi))\), viewed inside \(Z\).  
081V | fails | reading | natural | The oversized algebra comes from allowing a larger size range for algebras than for affine spaces.  
09R1 | not-a-claim | other | none | The disputed converse belongs to 09RB, while 09R1 asserts only the sufficient condition.

**07SR.** A tower of fields with sizes cofinal in the cutoff can exhaust a fixed site's test objects. The library explicitly calls its index bound the translation of Section 70.2 into that model. Using a tower outside that bound to allege a source error drops the reported convention. Its precise wording and the referenced Situation are absent from the packet.

**09D5.** Take \(A=k\) and the identity presentation \(P=B=k[t]\). Then \(J=0\), so the cokernel is \(B\,dt\), whereas \(H_2(L_{B/k})=0\) for a polynomial algebra. This tests the printed degree directly. The library separately acknowledges that its identification of the left term with derived \(H_1\) is incomplete.

**087F.** The doubled line is covered by two affine lines mapping identically to the base, so the map is of finite type and is an isomorphism over \(D(x)\). Every admissible centre has ideal \((x^n)\), including the unit ideal. Its blowup is an isomorphism. The common punctured line is schematically dense in both charts, so its closure retains both origins.

**09VG.** Take \(k\) algebraically closed, \(S=\operatorname{Spec}k\), \(E=\mathcal O_X\), and \(m=0\). Removing \(s=0\) leaves exactly one point over the node. Both curves have finite proper closed subsets, so the bijection is a homeomorphism. The smooth \(X\) has relatively pseudo-coherent structure sheaf. Its pushforward would have to be finite over \(A\), impossible since \(1/s\) has a pole and every element of \(A\) is regular at zero.

**07MG.** The distinction is which scheme the structure morphism takes from \((U,T,\delta)\). For the \(U\)-projection identified in the documentation, the required map evaluates to \(\Gamma(U,\mathcal O_U)\to\Gamma(T,\mathcal O_T)\). Preservation of \(1\) alone contradicts the displayed characteristics. Projection to \(T\) would give a different ringed square. The earlier definition of the vertical arrows is only reported here.

**0935.** On the discrete two-point space \(W\), the terminal sheaf has one section. The coproduct of two copies has four sections over \(W\), while the coproduct of their section sets has two. Quasi-compactness gives the finite-subcoproduct conclusion. For modules, evaluation also preserves finite sums because they are finite products, which explains why part (2) survives.

**09S2.** Take \(Z=\varnothing\) and \(j\) the closed point of \(\operatorname{Spec}(k[\epsilon]/(\epsilon^2))\). Its ideal \((\epsilon)\) has no regular generator. Both immersions from \(Z\) are vacuously regular, and the conormal sequence on \(Z\) is zero. The same defect persists for nonempty \(Z\) by adjoining this example as a disjoint component away from \(Z\).

**086S.** The criticism concerns the unrestricted relative spectrum used in 081V and 081W. Every algebra to which 086S applies is already within the library's bound, so the stated characterization has its original scope.

**0EM9.** The permutation argument gives \((g^e-1)S_e=0\). At \(e=p-1\) the coefficient vanishes and each nonzero field element contributes \(1\). More generally, the first \(n\) power sums form the Vandermonde matrix times the nonzero all-ones vector. Distinctness makes the matrix invertible in every characteristic, even when the first power sum, at \(e=0\), vanishes.

**08JQ.** Write \(R=\mathbf Z/4\) and \(k=R/(2)\). The free resolution of \(k\) with every differential multiplication by \(2\) gives \(R\!\operatorname{Hom}_R(k,R)\simeq k[0]\). Its derived pullback has zero \(H^1\). Tensoring the resolution with \(k\) kills every differential, so its \(k\)-dual has \(H^1=k\). The same resolution shows why the finite-Tor-dimension hypothesis excludes this base change.

**08RF.** The signed-coinvariant objection concerns 08SG's argument for an exterior-power identification. The discussion of 08RF records which spectral-sequence data the library has constructed and which inputs remain outstanding.

**07ZH.** A point of \(\operatorname{Proj}(C)\) first passes through \(r_\psi\) to \(\operatorname{Proj}(B)\), where membership in \(U(\varphi)\) can be tested. The printed expression instead takes a preimage under \(r_\varphi\), whose target is \(\operatorname{Proj}(A)\), although \(U(\psi)\) lies in \(\operatorname{Proj}(C)\). The printed composition formula already gives the intended order.

**081V.** On an affine chart the inverse construction is ordinary relative Spec. Allowing a ring too large for its spectrum to belong to the chosen site creates the claimed failure of essential surjectivity. The library itself describes the matching size bound as implicit in Stacks. The packet supplies that acknowledgment, though it omits the underlying convention's text.

**09R1.** Under the stated Hom comparison, compactness can be tested in the homotopy category. A module map from a finitely generated \(P\) to a direct sum uses only finitely many summands, as seen on generators. This proves the implication asserted in 09R1. The example concerning compact objects without finite graded-projective representatives addresses the reverse direction.