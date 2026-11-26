0CA9 | stands | missing-hypothesis | Divisibility by \(w_n\) can fail for a component disjoint from the contracted curve.  
0CD1 | not-a-claim | other | The historical correction is already present in the printed projection to \(x\).  
0CMC | stands | edge-case | Even the identity of an algebraically closed point contradicts the étale residue-field clause.  
0CZM | not-a-claim | other | Both documented objections concern 053I.  
0CZN | not-a-claim | other | The excerpt makes no objection to the local-freeness assertion in 0CZN.  
0DIR | stands | false-statement | The proposed generalization fails, including its proper-support conclusion even in a flat example.  
0DLR | stands | missing-hypothesis | Local finiteness in the topological space \(|Y|\) can hold while the flat locus fails to be open.  
0DMY | fails | reading | “Geometrically reduced and connected” naturally allows “geometrically” to qualify both adjectives.  
0DS4 | not-a-claim | other | The explicit erratum concerns 0DS6, although its example independently defeats the printed generic equality in 0DS4.  
0DX5 | stands | false-statement | Surjectivity at the origin forces a depth-one stalk where clause (3) requires depth two.  
0DZ2 | fails | reading | For cartesian squares of rings as printed, a flat lift descends by patching across the pullback.  
0E1T | stands | typo | “Relative to \(B\)” explains the proof’s use of \(B\to A\), although the printed equivalence remains true.  
0E30 | stands | proof-gap | The tensor factor in the reported application of 0E2N can have infinite absolute Tor dimension.  
0EGZ | stands | false-statement | Even after correcting the source Ext ring to \(A_m\), one exponent cannot always serve both purposes.

**0CA9.** Blow up \(\mathbf P^1_{\mathbf Q[[t]]}\) at a degree-two closed point of the special fibre and at a distinct rational point. Contract the second exceptional curve. The first exceptional curve retains its quadratic constant field, so \(w'_i=2\) while \(w_n=1\). Restricting the sentence to components meeting the contraction centre resolves the problem.

**0CD1.** In \(k(x)\), the derivative of \(x^2+a\) is \(2x\ne0\), so \(x^2+a\) cannot be a cube. Thus \(y^3=x^2+a\) gives exactly the purely inseparable cubic extension claimed for the printed projection.

**0CMC.** Take \(X=Y=\operatorname{Spec}\overline{\mathbf Q}\). Every étale residue field is a finite separable extension of \(\overline{\mathbf Q}\), hence equals it. A DVR uniformizer has valuation one and cannot have a square root in the fraction field. The basic diagram still exists using \(\overline{\mathbf Q}[[t]]\).

**0CZM.** The field case and the choice of base ring for flatness belong to the weak-flattening statement 053I. Neither objection addresses the displayed Fitting ideal.

**0CZN.** The excerpt discusses clause (4) of 053I. It says nothing about the rank-\(k\) hypothesis or the strict transform’s local freeness here.

**0DIR.** A proper closed support in the affine-line example would lie in \(V(h)\) for some nonzero polynomial \(h\). In each fixed degree, powers of \(h\) kill the two adjacent finite cohomology modules, so the reduction Tor sequence forces \(h(2^{i+1})=0\) for every \(i\), impossible. In the nonflat example, the infinitely generated annihilator of \(f\) obstructs pseudo-coherence of the forced lift \(A/(f)\). The remark is explicitly conjectural.

**0DLR.** Take \(B=k[\epsilon]/(\epsilon^2)\) and the ring \(R\) of \(B\)-valued sequences eventually constant in \(k\). Identify the isolated copies of \(\operatorname{Spec}B\) in \(\operatorname{Spec}R\) by identity isomorphisms. This étale equivalence relation gives a two-point quotient. The cyclic module \(R/(\bigoplus_i k\epsilon)\) descends. For the identity morphism its flat locus pulls back to the nonopen singleton at infinity, with stalk \(k\).

**0DMY.** Over \(\overline{\mathbf Q}\), \(\operatorname{Spec}\mathbf Q(i)\) splits into two points. It defeats only the narrow reading of the adverb. The reported appeal to (5) supports the shared-adverb reading. Under the usual convention that the empty space is connected, nonemptiness is a separate issue for (7) on either reading.

**0DS4.** The excerpt assigns the infinite-dimension objection to 0DS6. Separately, in the many-origins example the chart kernels \((\epsilon,\delta)^{n+1}\) intersect to zero, so the scheme-theoretic image has dimension two. The source has dimension one, and the fibre over the origin has dimension one everywhere. Thus equality with \(1-2=-1\) holds nowhere.

**0DX5.** Multiplication by \(v\) is injective on \(F\), so (1) forces the map to be injective. The immediate specialization \((u,w)\leadsto(u,v,w)\) forces surjectivity at the origin, hence also at \(p=(u,v)\). There \(F_p\) is the maximal ideal of a two-dimensional regular local ring and has depth one. Neither associated prime, \(0\) or \((u,w)\), immediately specializes to \(p\).

**0DZ2.** Put \(I=\ker(A'\to A)\), \(D_j=I^j/I^{j+1}\). Cartesianness identifies the vertical kernels, so flatness gives \(D_j\otimes_A P\cong D_j\otimes_A Q\) for \(j>0\). Given a flat lift \(N'\) of \(N=M\otimes_P Q\), filter \(M'=M\times_N N'\) by \(I^jN'\) in positive degrees. Multiplication identifies successive quotients with \(D_j\otimes_A M\). Nilpotence gives \(I^jM'=I^jN'\), and the successive square-zero flatness criteria give \(A'\)-flatness.

**0E1T.** Relative pseudo-coherence over \(A\) via the identity repeats (1). Relative pseudo-coherence over \(B\) via the surjection is tested on the restricted \(B\)-complex, giving exactly (4). This accounts for the reported proof step and for the intended extra equivalence.

**0E30.** Take \(B=k[u,v]/(u,v)^2\). Its dualizing module \(\omega_B\) has infinite projective dimension since \(B\) is Artinian local and non-Gorenstein. Restriction along \(B\to B\otimes_k B\) preserves projectives and takes \(\omega_B\otimes_k B\) to a direct sum of copies of \(\omega_B\). This verifies the obstruction. The precise invocation of 0E2N is reported only in the documentation.

**0EGZ.** Put \(\mathfrak m=(y,z)\subset S=k[y,z]\). For \(c>0\) the corrected source and target are \(\mathfrak m^c/\mathfrak m^n\) and \(S/\mathfrak m^{n-c-1}\). The relations \(ze_j=ye_{j+1}\) between consecutive monomial generators force their images into \(\mathfrak m^c\) for \(n\gg c\). Thus the kernel contains \(\mathfrak m^{n-c-1}/\mathfrak m^n\), which survives multiplication by \(\mathfrak m^c\). For \(c=0\) the source dimension grows with \(m\) at fixed \(n\).