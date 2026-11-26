# Other shared-knot positions among eleven exponent nodes

The two orders left by the five-equation Bernstein test below were subsequently excluded by multiplying ratios of pure-knot identities. [Completion of the eleven-node case](../adjudications/W4.md)

Write the two meeting progressions as A_k = (k−i)a and B_k = (k−j)b after translating their shared exponent to zero. All arms are ascending, with a,b positive. The disjoint progression C_k = s+kr has r positive. The earlier index cases (0,0) and (0,3) have separate proofs. Exchanging the two arms interchanges i and j; reflecting the exponent axis sends (i,j) to (3−i,3−j). These operations preserve the ten moment conditions and the class of cube coefficients. The remaining representatives are (0,1), (0,2), (1,1) and (1,2). [Same endpoints](sparse-cubes-same-minimum.md) · [Opposite endpoints](sparse-cubes-opposite-endpoints.md)

## Necessary identities

For G in {A,B,C}, set H_G(t) = ∏_(e outside G)(t−e). On every pure knot G_k the observed coefficient divided by binom(3,k) is a constant times (−1)^k/H_G(G_k) by interpolation on the eleven nodes. These values must be geometric in k. For pure indices l < m < n the required equality is

    H_G(G_m)^(n−l) = H_G(G_l)^(n−m) H_G(G_n)^(m−l).

This gives one equation on each of A and B. The two adjacent triples give two more on C. At each of A and B let h denote the shared index. Use adjacent pure indices t and f with 2t−f = h. In order h=0,1,2,3 the choices (t,f) are (1,2), (2,3), (1,0), (2,1). The arm's share of the total coefficient at the shared exponent must be H_G(G_h) H_G(G_f) / H_G(G_t)^2. Indeed, extrapolating the geometric sequence multiplies its observed value at t by the ratio of its values at t and f. The factors (−1)^k combine to (−1)^h, and the binomial factors cancel on taking the share. The two predicted shares sum to one. The checker clears denominators and removes common nonzero distance factors. All five conditions are necessary, including at negative ratios of successive cube coefficients.

## Enumeration

The possible positive ratio walls b/a are precisely (k−i)/(l−j) for nonzero same-sign numerator and denominator. At every wall there is an additional A/B collision. Between walls the order of A ∪ B is fixed. When i=j, exchanging A and B allows b>a; in all other cases the checker considers the full positive ratio range. In each chamber it inserts the four disjoint knots among eleven rank positions. Sign parity on the pure entries and agreement of at least one predicted shared sign with the observed sign are necessary. Strict concavity of log|H_G| on intervals without outside knots gives the outside-knot test even when the three pure indices are unequally spaced: a geometric progression gives collinear logarithms at their actual indices.

The parameterized cone enumerator uses the successive node differences of each order. Its normals and facet triangulation have the same geometric proof as in the same-minimum case. It retains internal triangulation faces whose relative interiors satisfy the strict inequalities. Each cell is tested using the same exact integer Bernstein routines. [Detailed cell and sign proof](sparse-cubes-same-minimum.md) · [Checker](../scripts/check_sparse_cube_eleven_overlaps.py)

| Shared indices | Positive ratio chambers tested | Orders surviving sign and concavity | Geometrically feasible orders |
| --- | ---: | ---: | ---: |
| (0,1) | 6 | 54 | 20 |
| (0,2) | 4 | 26 | 13 |
| (1,1) | 2 | 26 | 11 |
| (1,2) | 4 | 30 | 12 |

**Verified scope.** Every feasible order of types (0,2), (1,1) and (1,2) is excluded in arbitrary degree by the five necessary equations. The depth-54 first-ratio check for (0,1) excludes eighteen of twenty feasible orders. Its two unresolved orders are `aO1Kb2LM3cN` and `aOK1L2b3McN`. A box that survives a sign bound is only a possible location for further analysis. Together with the two earlier endpoint proofs, these checked exclusions restrict every eleven-node witness to these two orders, up to exchange and global reflection.

Run `python scripts/check_sparse_cube_eleven_overlaps.py 01` from the checkout, changing the last argument to `02`, `11` or `12` for the respective type. For full-type runs the checker verifies the expected number of feasible orders and exits unsuccessfully if any order remains unresolved. The optional `--order` restricts verification to named rows. In the output, insert O at index i among the symbols 123 to label A, and at index j among abc to label B. KLMN denotes C in ascending order.
