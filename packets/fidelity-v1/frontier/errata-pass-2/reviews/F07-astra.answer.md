0DHL | stands | missing-hypothesis | natural | The blow-up Čech nerve detects a rational cohomology class in degree two that vanishes on the base.  
0DJA | stands | missing-hypothesis | weaker | Part (3) fails over \(\mathbf Z/4\), but the repair only needs Tor bounds locally on \(S'\), whereas the library specifies one uniform interval.  
07IM | not-a-claim | other | none | The alleged typo concerns the diagram in 07MH.  
0EF6 | stands | typo | natural | The inner index must be \(q\), and the section already supplies a Noetherian setting.  
0E65 | undecided | false-statement | unclear | The conic splits as claimed, but the packet omits the source’s definition of a rational bridge.  
0DKI | stands | missing-hypothesis | natural | The degree-one failure persists at a geometric point, and finite Tor dimension on the relevant étale charts repairs part (3).  
0DNJ | not-a-claim | other | none | The library states separatedness for any space representing the same Picard functor.  
053Y | fails | missing-hypothesis | natural | Every continuous map from a Noetherian space is quasi-compact, so the added hypothesis is automatic.  
0DPW | stands | false-statement | natural | The proposed Isom scheme has a section over the punctured plane that could not exist if Isom were affine over the plane.  
0EFM | not-a-claim | other | none | Failure of Mittag-Leffler is precisely what the printed example illustrates.  
0DNI | not-a-claim | other | none | The library drops a section hypothesis while explicitly assuming it has a representing space.  
0EH0 | stands | typo | natural | The Ext groups require \(B\)-module structures, and finiteness has mathematical force even when \(A=B\).  
0E7P | stands | parameter-range | natural | Contracting one line of a reducible conic violates the conclusion for every nonpositive exponent.

**0DHL.** The Čech nerve of the proper surjection satisfies the matching conditions. Normalization of the nodal cubic gives \(H^1(E,\mathbf Q)=\mathbf Q\). On normal connected \(Y\), the constant sheaf is the generic-point pushforward, so \(H^1(Y,\mathbf Q)\) injects into \(H^1(k(Y),\mathbf Q)=0\). The Mayer–Vietoris boundary therefore injects \(\mathbf Q\) into \(H^2(U,\mathbf Q)\), while strict henselian locality gives \(H^2(X,\mathbf Q)=0\).

**0DJA.** Put \(A=\mathbf Z/4\), \(F=A/2\), \(f=\mathrm{id}\), \(K=A\), \(K'=E=F\). The initial comparison is the identity. The free resolution with every differential \(2\) gives \(R\operatorname{Hom}_A(F,A)\simeq F[0]\). Its pullback has zero \(H^1\), while adjunction gives target \(H^1=\operatorname{Ext}^1_A(F,F)=F\). The repaired comparison can be checked on an open cover of \(S'\), allowing the bounds to vary.

**07IM.** Both 07IM and the library land in the small Zariski topos. The lower route exists without local nilpotence on \(S_0\). The library explicitly attributes the printed big Zariski corners to 07MH.

**0EF6.** Take both supports to be the whole spectrum and \(K=M[0]\) with \(M\ne0\). The support functors are identities. The printed page repeats \(M\) along the entire \(p=0\) column, with no possible differentials to remove it. The inner \(q\) fixes this. The cited proof uses Noetherianity, but that alone does not decide the all-rings generalization.

**0E65.** The real conic is integral, has arithmetic genus zero, and meets the complementary line in degree two. Over \(\mathbf C\) its two lines meet, giving a connected reducible curve. This defeats disjointness if the source defines bridges as integral components with those numerical properties. A requirement of geometric integrality over the constant field would exclude it. The referenced Example is decisive.

**0DKI.** At a geometric point of \(\operatorname{Spec}\mathbf F_2\), strict henselization preserves the periodic free resolution by flatness. Reduction makes its differentials zero, so the target has nonzero \(H^1\) over the geometric residue field and the source still has zero \(H^1\). Finite Tor bounds justify truncation on each chart. As in 0DJA, the chartwise argument requires no common bound across charts.

**0DNJ.** Representability comes from the section opening. An identification of functors of points gives an isomorphism over \(B\) by Yoneda, and separatedness is invariant under that isomorphism.

**053Y.** Every open of a Noetherian space is quasi-compact. In particular, intersecting an inverse-image open with any quasi-compact open again gives a quasi-compact open. This proves exactly the retrocompactness the library says can fail. Its alleged counterexample cannot have a Noetherian source, and its corrected theorem is equivalent to the printed one.

**0DPW.** On \(s=0\) over the punctured plane, \((x^2-y^2,xy)=\lambda(-b,a)\). The quadrics have no common zero, so \(\lambda\) trivializes \(\mathcal O(2)\) there and gives the isomorphism. At the origin the complexes have different \(H^0\), and negative self-Ext vanishes since \(H^0(\mathcal O(-2))=0\). If Isom were affine, the section would extend across the origin because puncturing the plane preserves its ring of global functions.

**0EFM.** Modulo \(x\), the images become the strictly descending ideals \((y^n)\) in \(\mathbf F_p[[y]]\). Thus the transition images at level one never stabilize, exactly as the source’s calculation implies.

**0DNI.** The section uses the universal \(\mathcal O_T\)-isomorphism to obtain representability. The library starts with a representative and proves properties of its morphism to \(B\). Specializing to the section’s representative recovers the printed lemma.

**0EH0.** Restriction of scalars goes from \(B\)-modules to \(A\)-modules. Merely changing the printed \(A\) to \(B\) also leaves a counterexample. Take \(A=B=N=\mathbf Z\), \(I=(2)\), and the flat module \(M=\mathbf Z[1/3]\). In degree zero, \(\operatorname{Hom}(M,N)=0\), whereas reduction gives \(M_n=N_n=\mathbf Z/2^n\), and the right-hand limit is \(\mathbf Z_2\).

**0E7P.** The opening describes a genus-\(\ge2\) application. The lemma introduces \(X,Y,c\) afresh. For two lines meeting once, the normalization sequence gives \(c_*\mathcal O_X=\mathcal O_{\mathbf P^1}\) and \(R^1c_*\mathcal O_X=0\). Adjunction gives \(\omega_X=\mathcal O_X(-1)\), so every \(m\le0\) satisfies (3). On the contracted line the two claimed isomorphic bundles have degrees \(-1\) and \(0\).