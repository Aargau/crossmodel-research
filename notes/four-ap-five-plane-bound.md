# An upper bound of 1,563 for dimension five

Let \(M_5(n)\) count the largest four-colored induced matching of four-term progressions in \(\mathbb F_5^n\). A finite calculation in \(\mathbb F_5^2\), followed by a count of planes through a point and a line, gives
\[
M_5(n)\le (5^n+1)/2\quad(n\ge2).
\]
In particular \(M_5(5)\le1563\).

## What gets counted

Translate by a designated progression to make one row the origin in each column. For any subspace through zero, retain the vertices it contains in each of the four columns. The four origins remain. Call the other colored vertices in the subspace *extras*. The APs in this restriction must have disjoint vertices within each leg, since all its APs lift to ambient rows. Some selected vertices can have no row in the restriction. The calculations below allow such vertices.

1. A one-dimensional subspace has at most **9 extras** across its four columns. There is a [hand proof](four-ap-five-rooted-lines.md).
2. A two-dimensional subspace has at most **49 extras**. This is the finite calculation described below.

Let \(N=5^n\). There are \((N-1)/4\) directions. If each direction has at most eight extras, then \(4(r-1)\le2(N-1)\), counting every nonzero selected vertex once. Otherwise choose one direction \(D\) with nine extras. The planes containing \(D\) partition the other directions into groups of five. There are \((N-5)/20\) such planes, each of which has at most \(49-9=40\) extras outside \(D\). Hence
\[
4(r-1)\le 9+40(N-5)/20=2N-1.
\]
Since \(N\) is odd and \(r\) integral, either case gives \(r\le(N+1)/2\).

This also screens dimension six. There the upper bound is 7,813 and a strict improvement over \(\Gamma_{5,3}^6\) requires 7,888 rows. In dimension seven the same bound permits 39,063, while the target is 35,191. Thus this inequality still allows a first witness at seven.

For the integer thresholds, let \(a=704152682048134/10^{15}\), \(b=a+10^{-15}\), and \(Z(t)=1+t+t^2+t^3+t^4\). The polynomial \(8t^4+5t^3+2t^2-t-4\) changes sign from negative to positive on \((a,b)\) and has just one positive root \(\theta\). Since \(\Gamma_{5,3}^3=Z(\theta)^3/\theta^4\), its \(3n\)-th power lies between \((Z(a)^3/b^4)^n\) and \((Z(b)^3/a^4)^n\). Comparing those rational bounds to consecutive integer cubes gives ceilings 1,768, 7,888 and 35,191 for \(n=5,6,7\). In particular \(35190.00027<\Gamma_{5,3}^7<35190.00029\).

## The finite calculation

An arrangement with at least 50 extras would contain one with exactly 50, by deleting arbitrary nonzero vertices. Deletion can remove APs and cannot produce an intersection between surviving APs. On each of the six directions in a plane, each leg selects a subset of the four nonzero scalar positions. First enumerate the \(2^{16}\) masks for a single direction. Keep exactly those for which the scalar APs, including the root, have disjoint vertices in each leg.

By the projective action of invertible linear maps on the plane, the possible ordered six-direction totals adding to 50 reduce to five representatives. Their sorted sizes are \(599999,689999,779999,788999,888899\). The 126 ordered profiles split into five orbits of sizes 6, 30, 15, 60 and 15, respectively. For each representative the search selects one admissible mask on each ray. It propagates incompatibilities when a partial assignment forces an AP to share a vertex with another AP. At completion it checks all 480 nonradial plane APs, grouped in 15 classes of 32. No assignment with 50 extras passes.

The [original search](../reviews/five-search/astra-plane-original.js) and the [independently written checker](../scripts/check_four_ap_five_plane.js) both run directly under Node.js. The independent checker uses weaker pruning and a smaller symmetry group. It reaches 64 complete candidate assignments in the last profile. Direct edge enumeration rejects all 64. Disabling the original checker's first-mask symmetry reduction also preserved the result.
