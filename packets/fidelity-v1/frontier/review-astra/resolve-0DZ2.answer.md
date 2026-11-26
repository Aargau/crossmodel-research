**Q1. The reading.** Reading **(b)** is intended. The preceding lemma explicitly sets \(P=P'\otimes_{A'}A\), and the proof of 0DZ2 invokes that lemma to translate flat liftability into derived liftability. Its footnote also uses \(P\otimes_A I\) as the kernel module for the square-zero thickening of \(P\). These are the constructions for pushouts of rings, or equivalently pullbacks of spectra.

Reading (a) is the literal meaning of “cartesian” in the category of rings. It would force \(A'\to P'\) to map \(I=\ker(A'\to A)\) isomorphically onto \(\ker(P'\to P)\). In particular, the image of \(I\) would already be an ideal of \(P'\). For \(P'=A'[x]\), this forces \(I=0\), since \(ix\) must belong to the constant polynomials for every \(i\in I\).

**Q2. Reader B.** Yes, under (a) the patching argument works. Both pullbacks identify the vertical kernels, including their powers. Writing \(D_j=I^j/I^{j+1}\), flatness therefore identifies the natural map \(D_j\otimes_A P\to D_j\otimes_A Q\) with an isomorphism for \(j>0\). Tensoring over \(P\) with \(M\) gives \(D_j\otimes_A M\cong D_j\otimes_A N\).

In \(M'=M\times_N N'\), put \(F^j=0\times I^jN'\) for \(j>0\). Then \(M'/F^1=M\). By flatness of \(N'\), multiplication gives
\[
D_j\otimes_A M\xrightarrow{\sim}D_j\otimes_A N
\xrightarrow{\sim}F^j/F^{j+1}.
\]
In particular \(F^j=I^jM'+F^{j+1}\), so descending induction from nilpotence gives \(F^j=I^jM'\). The successive square-zero flatness criteria now apply, starting from \(A\)-flatness of \(M\). This proves the disputed implication with ring pullbacks. That stronger hypothesis does not settle the library’s claim under (b).

**Q3. Reader A.**

- **E1 — correct.** Reduction modulo \(e\) gives \(R[y]/(y^2)\), and quotienting by \(y\) gives \(R\). In \(A'\), \(e^2\ne0\) and \(e^3=0\).
- **E2 — correct.** The monic quadratic makes \(P'\) free over \(R'\) on \(1,y\), and a \(k\)-basis of \(R\) gives an \(A'\)-basis of \(R'\). The other flatness assertions follow from localization or flatness over a field. The rings are Noetherian, and quotienting by \(e\) commutes with localization, giving the asserted pushouts.
- **E3 — correct.** A prime containing \(g\) contains \(s+1\) or \(t+1\). Setting \(s=1\) in the defining equation gives \(t^2=0\), and setting \(t=1\) gives \(s^2=0\). Thus \(f\) belongs to no maximal ideal of \(R/(g)\), so localizing \(P'/gP'\) at \(f\) gives the claimed isomorphism.
- **E4 — correct.** \(M\) is a \(k\)-vector space and is generated over \(P\) by \(1\).
- **E5 — correct.** Substitution of \(ea\) satisfies the quadratic relation. The underlying module \(R_h\otimes_k A'\) is \(A'\)-free and reduces to \(M_h\).
- **E6 — correct.** One can verify the kernel argument directly. Lifting \(1\) gives a surjection \(R'_h\to M'\) by nilpotence. Tensor its kernel sequence over \(A'\) with \(k\). Flatness of \(M'\) gives an injection \(K/eK\to R_h\), whose image is zero because the reduced surjection is an isomorphism. Hence \(K=eK=0\) by nilpotence. On this free rank-one \(R'_h\)-module, \(y\) acts by a scalar \(ea+e^2b\). The coefficient of \(e^2\) in the quadratic relation gives \(a^2+a=c\).
- **E7 — correct.** E5 and E6 apply at \(1,f,g\). Inverting any multiple \(g'\) of \(g\) makes \(g\) invertible. Localizing the lift at \(g'\) preserves \(A'\)-flatness, since module localization is a filtered colimit of copies of the module.
- **E8 — correct.** Removing the origin leaves the two axes joined through the third line. Removing the other two nodes leaves the axes joined to each other and the third line separate. Removing all three nodes separates the three lines. Thus the restriction differences on the overlap are precisely the triples \((u,u,v)\), in line order \(L_1,L_2,L_3\), giving the asserted image of order four.

  Explicitly, take **\(c=st\)**. The three distinct line factors make \(R\) reduced, so identities can be checked on the three lines, also after localization. On \(D(f)\), the element \(s/f\) restricts to \(0,1,s\), respectively. On \(D(g)\), the element \(s^2t/g\) restricts to \(0,0,s\), since \(g=st\) on \(L_3\). Applying \(\wp\) to either triple gives \(0,0,s^2+s\), the restrictions of \(st\). A global root would restrict on each axis to a constant in \(\mathbf F_2\), and these constants must agree at the origin. On \(L_3\) the root would be \(s+\delta\) for \(\delta\in\mathbf F_2\). Its values at the two axis intersections differ, contradicting agreement with that common constant.
- **E9 — correct.** The roots on \(D(g)\) and \(D(f)\) give all the required local lifts and the lift in (2). The absence of a global root rules out (1), even for this cyclic \(M\).

**Q4. The printed proof.** The failing sentence is “By induction on the integer \(n>1\) such that \(I^n=0\) we reduce to the case where \(I\) is an ideal of square zero; details omitted.” Modulo \(e^2\), the action \(y=ea\) satisfies the relation for every \(a\). Extending that first-order lift modulo \(e^3\) requires \(\wp(a)=c\). Local choices meeting this second condition exist, but no global first-order choice meets it. Existence at each local stage does not supply the compatible intermediate lift the induction needs.

**Q5. The library’s correction.** The square-zero bound is sharp as a uniform bound on the nilpotence exponent, since exponent three already fails for a finite module. Finiteness of \(M\) justifies the printed proof’s Ext base-change and localization steps over Noetherian \(P\). Its necessity for the square-zero *statement* is unestablished here. The two additions give a natural repair of this proof, with minimality established only for the exponent bound. I checked the explicit ring example above; the cited Lean declaration itself was unavailable for verification from the excerpt.

0DZ2 | stands | missing-hypothesis | The cyclic module with \(c=st\) satisfies every intended hypothesis at \(I^3=0\) and has the required local and base-changed lifts but no global lift.