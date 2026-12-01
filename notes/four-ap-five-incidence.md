# Incidences in four parallel lines imply \(M_5(5)\le1715\)

Let \(G=\mathbb F_5^5\) and \(N=3125\). Assume there is an induced four-colored matching with at least 1,716 rows. Delete whole rows to leave exactly \(r=1716\). Deletion preserves the property because every vertex in a column belongs to just one row. Write \(A_j\) for the four retained columns.

Take \(\alpha,\delta\) independently uniform in \(G\), and \(v\) independently uniform in \(G\setminus\{0\}\). Form four subsets of \(\mathbb F_5\),
\[
B_j=\{s:\alpha+j\delta+sv\in A_j\},\qquad K_j=|B_j|.
\]
Let \(E\) count the scalar progressions in their four-fold product, including constant progressions. The map on each leg is injective. Each scalar progression maps to a designated ambient row. Two scalar progressions sharing a leg vertex must therefore agree on the ambient row and, by injectivity, agree everywhere. This restricts which profiles \((K_0,K_1,K_2,K_3,E)\) can occur.

## Three expectation identities

Put \(t=5r/N\). Each \(K_j\) has mean \(t\), and the mean of \(\sum_j K_j(K_j-1)\) is \(80r(r-1)/(N(N-1))\). The latter follows by sampling two distinct scalar positions in one leg. Their first ambient point is uniform independently of \(v\) and their difference is uniform nonzero.

For \(i\ne j\), the two origins \(\alpha+i\delta,\alpha+j\delta\) are independent uniform conditional on \(v\). For every function \(f\) on the possible sizes,
\[
\mathbb E[f(K_i)(K_j-t)]=0.
\]
This is the conditional-count observation used in the [mixed-moment proof](four-ap-five-mixed-moments.md).

There is another identity particular to a matching:
\[
\mathbb E\!\left[f(K_j)\left(\frac N5 E-K_j\right)\right]=0.
\]
To see it, fix \(v\) and \(u=\alpha+j\delta\). The ambient step parameter \(\delta\) is still uniform. For each \(s\in B_j\) the vertex \(u+sv\) belongs to exactly one ambient row in leg \(j\); write \(d_s\) for that row's step. A scalar progression through \(s\) of slope \(h\in\mathbb F_5\) survives precisely when \(\delta+h v=d_s\). This has probability \(1/N\) for each \(h\), including zero. Summing gives \(\mathbb E[E\mid v,u]=5K_j/N\). Multiplication by \(f(K_j)\) and averaging proves the identity.

## An exact finite certificate

The [standard-library checker](../scripts/check_four_ap_five_incidence.py) enumerates the \(32^4\) ordered quadruples of scalar subsets. It retains exactly those in which the scalar APs have disjoint vertices in each leg. These give 1,379 distinct profiles. Its function \(\mathrm{score}\) specifies a fixed linear combination of the centered quantities above, using indicators of single sizes for \(f\). Consequently the expected score of the random restriction must be zero.

Every admissible profile instead has score at least \(47984976/44375>0\). The check uses integer subset masks and exact fractions. The integer coefficients were found by separating the expected values from the convex hull of admissible profiles, then rounding and checking exhaustively. Their verification needs no numerical solver. This contradicts the existence of the proposed matching and proves \(M_5(5)\le1715\).

Run \(\mathtt{python\ scripts/check\_four\_ap\_five\_incidence.py}\) from the repository root. This finite result concerns dimension five. It leaves open whether larger dimensions can beat \(\Gamma_{5,3}\).
