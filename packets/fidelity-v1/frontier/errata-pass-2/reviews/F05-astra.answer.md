0C1X | stands | edge-case | natural | The origin of the affine line satisfies (2) and (3), while the reported two-branch minimum excludes it from (1).  
0AFJ | not-a-claim | other | none | The finite-presentation objection concerns 0AEU, and 0AFJ already assumes the relevant situation.  
0B9H | stands | missing-hypothesis | natural | The doubled-line example has representable Hilbert functors with open pieces whose images in the base are nonopen.  
0BFG | stands | parameter-range | natural | Multiplication by zero on a positive-dimensional abelian variety has a positive-dimensional fibre.  
0C5X | not-a-claim | other | none | The symmetry objection concerns 0C5V, and 0C5X explicitly assumes symmetry.  
0B9A | stands | edge-case | natural | At degree one the affine-neighbourhood hypothesis is automatic, and the doubled origin gives a nonrepresentable functor.  
0CAR | not-a-claim | other | none | The documentation affirms the printed conclusion and locates the repair in 07FJ.  
0C5U | not-a-claim | other | none | The cited counterexample concerns a kernel description, whereas 0C5U asserts invertibility under strict diagonal dominance.  
0BHL | stands | missing-hypothesis | natural | A global normalized blowup can change a second marked component even when its prescribed local sequence is empty.  
0C5V | stands | false-statement | weaker | The proposed indicator can lie outside the kernel, but symmetry of the zero pattern already repairs the formula.  
0BFZ | stands | missing-hypothesis | natural | A local normalized blowup can leave a nonnormal complementary component untouched in the corresponding global morphism.  
0C1R | stands | edge-case | natural | A closed point on an isolated field component contradicts both (6) and (8) as pasted.  
09HQ | fails | missing-hypothesis | weaker | The library confuses splitting with splitting into distinct factors, and the printed equivalence holds for every algebraic extension.

**0C1X.** At the origin, the local ring is a DVR, so its normalization quotient has length zero and it has one branch. The affine line itself supplies a resolution of length zero. The cutoff \(n\ge2\) comes from the excerpt’s account of 0C1W. The added closedness costs nothing at a nonregular point here, since every nonclosed point is generic and has a field as stalk.

**0AFJ.** The lemma begins “In Situation \(\ref{situation-formal-glueing}\).” The documentation explicitly says that Situation 0AEV includes finite presentation of \(Z\to X\). The non-finitely-generated ideal in the example therefore cannot refute 0AFJ.

**0B9H.** For a family \(D\), each chart intersection is closed in \(\mathbb A^1_T\) and satisfies the monic characteristic polynomial of the coordinate acting on \(\mathcal O_D\). Each is thus finite over \(T\) and clopen in \(D\). Their intersection maps onto the preimage of \(S'\), which is clopen since \(D\to T\) is open and closed in positive degree. This justifies the decomposition whose pieces over \(Z\) violate openness.

**0BFG.** The notation \([d]\) makes sense at zero, and the packet gives no positive-integer convention. The fibre of \([0]\) over the identity is all of \(A\), whereas a finite morphism has zero-dimensional nonempty fibres. The nonzero-integer formulation also covers negative \(d\) by inversion. The trivial abelian variety separately satisfies the formula at zero.

**0C5X.** Setting \(y_i=x_i/m_i\), symmetry and \(Am=0\) give \(x^tAx=-\sum_{i<j}a_{ij}m_im_j(y_i-y_j)^2\). Equality forces the ratios to agree across every positive edge. The second hypothesis makes that graph connected.

**0B9A.** A degree-one family is a closed section. On the doubled line its intersections with the two copies of \(T\) are clopen in the section, so their overlap \(D(y)\) is clopen. A representer would have an affine neighbourhood of the first origin’s class where \(y^N=0\). The compatible first-chart sections over \(k[y]/(y^{n+1})\) all land there, contradicting that bound at \(n=N\).

**0CAR.** The residue-field equality and the prescribed congruence both appear in the library statement. The choice repaired in 07FJ enters through the proof of an input theorem.

**0C5U.** Apply strict diagonal dominance to \(A\operatorname{diag}(m)\). In a nonzero kernel vector, a coordinate of maximal absolute value makes its row equation impossible. The diagonal scaling is invertible, and taking all \(m_i=1\) gives the first assertion.

**0BHL.** Choose the clopen charts \(\operatorname{Spec}\mathbf Z/4\) and \(\operatorname{Spec}\mathbf Z/9\). Each point ideal is nilpotent, so its blowup is empty. Deleting only the first chart leaves a nonnormal source, ruling out global factorization. Conversely, a global step at the first point reduces the second chart to \(\operatorname{Spec}\mathbf F_3\), impossible by point blowups there. I use from memory that locally Noetherian schemes satisfy the unquoted 0BB1.

**0C5V.** For the displayed matrix, both row inequalities are equalities and \(I=\{2\}\) satisfies the outgoing-zero condition. Yet \(A(0,1)^t=(1,0)^t\). The defect is the incoming entry \(a_{12}\). Requiring \(a_{ij}=0\iff a_{ji}=0\) makes the support graph undirected while allowing unequal positive entries in opposite directions.

**0BFZ.** Over the distinguished field the point ideal is zero, so its Rees algebra has empty Proj. The inclusion of the other component is clopen, hence finitely presented, and is an isomorphism off the centre. It misses the centre and has nonnormal source, excluding respectively an empty and a positive-length global sequence. Reading the undefined \(x_i\) as \(s_i\) leaves this obstruction intact.

**0C1R.** Dimension one permits \(\operatorname{Spec}k\amalg\mathbb A^1_k\). At the isolated point all the displayed local rings and completions are \(k\). Its dimension is zero and it is not a DVR. The documentation also says the source already qualifies (8), but the pasted (8) contains no such qualification.

**09HQ.** The section’s definition allows repetitions, so \(X^p-t=(X-s)^p\) splits completely over \(E\). More generally, fix an embedding of \(E\) into \(\overline F\). Every root of the minimal polynomial of \(\alpha\in E\) gives an embedding of \(F(\alpha)\) that extends to \(E\). Equality of embedding images puts every such root in the fixed copy of \(E\), proving normality.