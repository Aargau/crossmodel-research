0B5B | stands | edge-case | natural | The trivial line bundle on a point is ample and has curve degree zero.  
0AIV | stands | missing-hypothesis | natural | An arbitrary ideal sheaf can pass the test on an affine cover and fail it on a smaller affine open.  
053U | stands | edge-case | natural | For a nontrivial specialization inside one fibre, the proposed dense set is the singleton consisting of the endpoint.  
09R5 | not-a-claim | other | none | The library invokes 09R5 as a counterexample to an implication in 09RB.  
0AIU | undecided | reading | natural | The packet does not settle whether the directed index may be oversized relative to the chosen fppf site.  
09DY | fails | parameter-range | weaker | The library overlooks \(1/t\in\mathbf F_2(t)\), and \(s/t\) is the required generator.  
0APP | stands | false-statement | natural | Requiring the test morphism to be quasi-compact can exclude every lifting square at a nonsmooth point.  
0B0E | stands | edge-case | natural | On a smooth quadric, a residual curve can be forced to meet a test line disjoint from the original line.  
0AQ8 | not-a-claim | other | none | The library proves 0AQ8 in greater generality and attributes a correction to 0AIU.  
0AJI | not-a-claim | other | none | The library derives the size condition needed in its proof from the printed hypotheses of 0AJI.  
0ACA | stands | missing-hypothesis | natural | The translation quotient has a point space of Krull dimension zero with distinct, topologically indistinguishable points.  
0B60 | stands | typo | natural | The fibre cycle used in the intersection calculation has dimension \(s\), and the printed \(r\)-indexed assertion is also true.  
0AIW | stands | missing-hypothesis | natural | Eventual vanishing on each fixed affine open can coexist with failure of the ideal-of-definition test somewhere for every index.

**0B5B.** On \(\operatorname{Spec}k\), the defining difference of Euler characteristics is \(1-1=0\). The polarization degree in dimension zero uses the zeroth power of the line bundle. This explains the intended dimension-one reading, but the positivity sentence explicitly refers to the preceding integer under \(\dim X\leq1\). The later Gorenstein lemma supplies its own dimension hypothesis.

**0AIV.** Every neighbourhood of the closed point is the whole local spectrum, so the germ kernel has zero global sections and restricts to the unit ideal on nonempty \(D(2)\). Even if the family must already consist of weak ideals, intersect that kernel with \((\epsilon)\). The resulting square-zero ideal is weak everywhere, yet its singleton misses the zero neighbourhood on \(D(2)\). The separate twisted-double argument is only cited.

**053U.** Take the affine line over a field, its generic point \(x\), and the origin \(x'\). A closed point specializing to the origin equals the origin, whose closure omits \(x\). The same argument handles every nontrivial same-fibre specialization. Equality \(x=x'\) gives density immediately. The proof for distinct base points is not pasted.

**09R5.** The example supplies exactly the compact object without a finite graded-projective representative asserted by 09R5. The disputed wording about how every compact object can be represented belongs to the other tag.

**0AIU.** If the site contains the disjoint union of scheme atlases for all stages, that scheme surjects onto the sheaf colimit. This defeats the proposed obstruction for such systems. The excerpt supplies neither the governing size convention nor the oversized construction. On the fixed-site reading allowing oversized systems, requiring the precise size clause of the conclusion is a natural repair.

**09DY.** Substitution gives \((s/t)^2-s/t=1/t^2\), and \(s=t(s/t)\). More generally, in any separable quadratic extension of characteristic two, choose \(s\notin K\) and let \(\sigma\) be the involution. Then \(u=\sigma(s)-s\) lies in \(K^\times\), and \(\sigma(s/u)=s/u+1\). Thus \((s/u)^2-s/u\) is fixed. The entire excluded characteristic works.

**0APP.** The translation quotient is locally Noetherian by its étale affine-line chart. Pulling a test square back to that chart produces distinct geometric points indexed by the integer translates of zero. A quasi-compact étale space over an Artinian local ring has finite geometric fibre. Thus no finite-type test square occurs. On the same chart the point map pulls back to copies of closed-point immersions and fails flatness.

**0B0E.** Take distinct lines \(Z,T\) of one ruling. The required \(C\) must be a surface in \(\mathbf P^3\), hence a hypersurface of some degree \(e>0\). Its divisor on the quadric has intersection number \(e\) with \(T\), while \(Z\cdot T=0\). Some residual component therefore meets \(T\). The corrected bound permits the expected zero-dimensional intersection.

**0AQ8.** The documented cartesian-square result even permits an arbitrary fppf sheaf as target. The extra hypotheses in the earlier library module were dependencies subsequently proved.

**0AJI.** Representability over the formal target supplies the set-theoretic condition for the source and the base-changed charts. The final declaration has the same hypotheses and conclusion as the printed lemma.

**0ACA.** Every proper closed subset of \(\mathbf A^1_{\mathbf Q}\) is finite, and every closed point has infinite translation orbit. Thus the quotient is indiscrete, although the generic point and the orbit of zero remain distinct. Its étale chart has dimension one. The \(T_0\) condition makes distinct comparable points give distinct closures. The library also uses \(\dim\leq0\) for the equivalence including the empty space.

**0B60.** The fibres are pure of dimension \(s\). When \(r\ne s\), both printed fibre cycles vanish and the asserted equivalence reads \(0\sim_{\mathrm{rat}}0\). When \(r=s\), the subscripts agree. Using \(s\) gives the intended product in dimension \(r+s-\dim X\) in both cases.

**0AIW.** In the displayed truncated polynomial ring, the surviving monomials form a free \(\mathbf Z\)-basis. A zero germ at one prime forces a section on a nonempty affine open to vanish. Each such open eventually contains a prime dividing \(n!\), yet on \(D(n!)\) the nilradical has unbounded nilpotence orders. This verifies the failure of uniformity. The counterexample to the colimit characterization is only cited.