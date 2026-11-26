0CNX | stands | missing-hypothesis | natural | The square-zero algebra on the stated open fails global generation, which any extension over the affine base would provide.  
08ZM | fails | missing-hypothesis | weaker | The proposed space fails quasi-compactness, and the printed lemma holds for every quasi-compact Kolmogorov space.  
0CD1 | not-a-claim | typo | none | The pasted text already projects to \(x\), exactly as the historical correction prescribes.  
0CWU | stands | typo | natural | Base change preserves local finite type, while the asserted finite type also requires quasi-compactness.  
0DHP | stands | missing-hypothesis | natural | Proper hyperdescent for the discrete constant sheaf \(\mathbf Q\) would give a false blow-up cohomology sequence.  
0CEE | stands | false-statement | natural | Equality allows a genus-zero exceptional component with purely inseparable constants.  
0CDP | not-a-claim | other | none | The library verifies the example illustrating why 0CC5 needs hypotheses.  
0CE6 | not-a-claim | other | none | The correction mentioned in the proof concerns 0C6S.  
0D7K | stands | missing-hypothesis | natural | Flatness of the two degree-one faces permits a cartesian module morphism that is monic and epic without being invertible.  
0CNZ | stands | proof-gap | natural | The reported applications of 0CNX lack a retrocompactness justification, and local sections recover the full conclusion.  
0CCS | undecided | parameter-range | natural | The trivial series settles the mathematics at zero, but the packet omits the source’s definition governing that parameter.  
0CWK | stands | missing-hypothesis | natural | The shift quotient has a set-theoretic fibre on which the flat locus fails to be open.  
0CPQ | stands | missing-hypothesis | natural | A smooth universally injective gerbe can have separated source over the base while its target has nonseparated stabilizer.

**0CNX.** The idempotent opens and \(D(2)\) have no finite subcover of \(U\). On \(D(2)\), any finite linear combination of global ideal sections has a common denominator \(2^N\) and its \(n\)-th coordinate lies in \(2^{n-N}\mathbf Z\) for \(n>N\). Thus it misses \(1\). An algebra extended from the affine base would globally generate its ideal summand by projection. The square-zero cover is finite locally free and surjective.

**08ZM.** The opens \(\{\eta,n\}\) cover the proposed space with no finite subcover. In a quasi-compact space, every point closure contains a minimal nonempty closed subset by the finite intersection property and Zorn’s lemma. In a Kolmogorov space that subset is a singleton. Consequently ambient opens covering the closed points cover every point and admit a finite subcover.

**0CD1.** In characteristic three, \(x^2+a\) has nonzero derivative in \(k(x)\), so adjoining its cube root gives purely inseparable degree three. Projection to \(y\) instead gives a generically separable quadratic equation for \(x\). The documentation distinguishes those two versions.

**0CWU.** Take \(T=Y=\operatorname{Spec}k\) and \(X\) an infinite disjoint union of copies of \(Y\), with \(\mathcal F=\mathcal O_X\). The identity base change retains every component. The morphism is locally of finite type and its source fails quasi-compactness.

**0DHP.** Blowing up \(xyz+x^4+y^4+z^4=0\) at the origin over \(\mathbf C\) gives a smooth surface near the exceptional triangle \(E\). Its cycle gives \(H^1(E,\mathbf Q)=\mathbf Q\). Higher constant-\(\mathbf Q\) cohomology vanishes on the normal surfaces by generic-point pushforward and Galois averaging. Hyperdescent gives blow-up Mayer–Vietoris since the diagonal and \(E\times E\) properly cover the resolution’s self-product over \(X\). Exactness would inject \(\mathbf Q\) into zero.

**0CEE.** The blow-up centre is a regular closed point with residue field \(\kappa=k(\sqrt t)\), so the exceptional curve is \(\mathbf P^1_\kappa\). Evaluation of its constants surjects onto \(\kappa\) at the intersection, giving \(H^1=0\) for the union. The geometric dual graph is a tree and both genera vanish. Equality of the degree-weighted genus terms forces separability only when the genus factor is positive.

**0CDP.** The removed divisor has degree \(d\), giving the quotient \(\mathbf Z/d\mathbf Z\). After the stated field extension a removed rational point kills the degree-one generator. Both computations agree with the printed example.

**0CE6.** The excerpt combines reduction with bounds on connected components to prove the displayed inequality over the original field. It expressly attributes the corrected intermediate result to another tag.

**0D7K.** On \(w_{02}=w_{01}w_{12}\), descent gives a grading on the degree-zero module \(M\) over \(\mathbf Z[x]\). At \(x=0\) the three ratios vary independently, forcing trivial action on \(M/xM\). A nonzero graded image \(I\subset(x)\) would have \(I/xI\) nonzero in positive degree, impossible for a quotient of \(M/xM\). Thus \(\mathcal O\to\mathcal O/(x)\) is monic as well as epic. Degree-two flatness supplies cocycle cancellation for kernels.

**0CNZ.** Even an affine open can fail retrocompactness in a non-quasi-separated base. The proof as described therefore invokes a false extension lemma without establishing its repair hypothesis. Failure of the reduced-closure construction alone does not establish impossibility over every nonreduced base. The required factorization only uses sections on neighborhoods upstairs.

**0CCS.** On an elliptic curve, \((\mathcal O_X,k\cdot1)\) has degree zero, projective dimension zero and genus one. This defeats the equality clause under the usual definition of a linear series, even if base-point-freeness is required. The opening announces a departure from the classical definition and stops before giving it. Whether it admits \(r=d=0\) determines the verdict.

**0CWK.** The orbit of the origin consists of the integer points on the zero section, with cofinite topology. At \(n\leq0\) every generator \(u_i\) with \(i\geq1\) vanishes locally because \(t-i\) is a unit. At \(n\geq1\) the quotient kills the nonzero proper principal ideal \((u_n)\), so it fails flatness. The étale chart detects relative flatness. The nonpositive integers are not open in this orbit.

**0CPQ.** Over a DVR \(S\), glue two copies of \(S\) along the generic point, with group law induced by \(H=(\mathbf Z/2)_S\), obtaining \(G\). The étale surjection \(H\to G\) makes \(BH\to BG\) a smooth gerbe, universally bijective on points. \(BH\to S\) is separated since \(H\) is finite. The diagonal of \(BG\to S\) pulls back to the nonseparated \(G\to S\), precisely the obstruction addressed by the repair.