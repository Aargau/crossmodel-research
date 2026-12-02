# A dimension-five refinement to 1,559

Assume a matching in \(G=\mathbb F_5^5\) has at least 1,560 rows and thin it to \(r=1560\) rows. The [anchored plane bound](four-ap-five-plane-bound.md) applies even if the columns in a restriction contain isolated vertices. In particular, in each four-dimensional subspace through a translated root, the sum of the four column sizes is at most \(1253\): either all 156 directions have at most eight extras, or the 31 planes through a nine-extra direction have at most 40 extras each outside that direction. Include the four roots in the total.

Take a nonzero linear functional \(\lambda:G\to\mathbb F_5\). Count the matched rows \((a,d)\) in the 25 cells
\[
(i,j)=(\lambda(d),\lambda(a+4d)).
\]
Write \(y\) for this vector of counts. A row in cell \(u=(i,j)\) has four projected leg symbols \(j+(k-4)i\), \(0\le k\le3\). Define \(G_{uv}\) as the number of projected symbols agreeing at the same leg. It is 4 on the diagonal, 0 when exactly one cell coordinate agrees, and 1 when both differ. This matrix is positive semidefinite: its entries are inner products of the cell's four-leg, one-hot symbol vectors.

For each occupied cell \(u\), fix any row there and translate it to zero. The selected vertices in the four cosets of \(\ker\lambda\) through that row are counted by \((Gy)_u\), since every vertex belongs to just one designated row. The four-dimensional observation gives \((Gy)_u\le1253\). For two different rows the difference in each leg is nonzero. A uniformly random nonzero \(\lambda\) vanishes on such a difference with probability \(624/3124\). Counting all ordered pairs of rows, including diagonal ones, yields
\[
\mathbb E[1253r-y^\mathsf{T}Gy]
=1253r-4r-4r(r-1)\,\frac{624}{3124}
=\frac{4138680}{781}.
\]

The [exact grid certificate](../reviews/five-search/astra-grid-original.js) proves that every individual admissible table, even with nonnegative **real** counts totaling 1,560, has deficit \(1253r-y^\mathsf{T}Gy\ge5800\). Here is how to check all tables. For a fixed support \(S\), use the closed polytope defined by nonnegativity, total mass, and the cell bounds for \(u\in S\). A convex quadratic achieves its maximum at some vertex. If that vertex has zero entries inside \(S\), delete them and repeat on the smaller support, where the maximum can only increase. At a strictly positive vertex, the mass equation and at least \(|S|-1\) of the cap equations are independent. Enumerate the single omitted cell, solve those equations exactly, and test positivity and the omitted inequality. This covers every candidate maximum.

The row and column permutations of the grid preserve the relaxation. The program enumerates all 5,624 support classes and finds 45,065 invertible candidate systems. At a tested vertex with omitted cell \(u\), the deficit equals \(y_u(1253-(Gy)_u)\), since all other occupied caps are tight. The exact minimum, 5,800, exceeds the expected deficit by \(391120/781>0\), a contradiction. Therefore \(M_5(5)\le1559\). Run \(\mathtt{node\ reviews/five-search/astra-grid-original.js}\) to reproduce the finite step.

A separate exact elimination, with solutions substituted back into the original equations, found 2,342 positive candidates and 1,516 feasible ones. The minimum of the relaxation is attained, for example, by the table with first row \((232,257,257,257,257)\), next three rows \((0,25,25,25,25)\), and last row zero. This table witnesses sharpness of the finite relaxation at the fixed trial mass. It represents no claimed matching.
