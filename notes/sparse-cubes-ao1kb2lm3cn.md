# A single additional ratio for the order aO1Kb2LM3cN

The four pure-arm equations have no common solution on this strict real order. The proof uses exact Bernstein bounds and one explicit positive-distance product. It covers arbitrary positive real spacings in this order. [Checker](../scripts/check_sparse_cube_ao1kb2lm3cn.py) · [Derivation of the four necessary equations](sparse-cubes-eleven-overlaps.md)

## The chamber

The two overlapping progressions are A = (0,a,2a,3a), B = (−b,0,b,2b), and the disjoint progression is C = (s,s+r,s+2r,s+3r). Their labels are respectively O123, aObc, and KLMN. Write

    x = 2a − b,     u = s+r − 2a,     v = 3a − s−2r.

Then s = a+2u+v and r = a−u−v. The strict rank order aO1Kb2LM3cN is equivalent to

    x,u,v > 0,     u+2v < 2x,     a > max(2x, x+2u+v).

This follows by taking differences of adjacent knots. In particular the last gap N−c is 2x−u−2v. Divide by x and put y=u/x, z=v/x. The base triangle y,z ≥ 0, y+2z ≤ 2 is cut into two triangles by 2y+z=1. Over this triangle a/x exceeds max(2,1+2y+z), a function affine on each piece. Its graph on each closed triangle gives three rays in the four-dimensional homogeneous cone, and the remaining ray is the common vertical direction where a/x tends to infinity. The normalized slice a=1 is therefore a union of two tetrahedra. In (a,b,s,r) coordinates their primitive rays are

| Ray | a | b | s | r |
| --- | ---: | ---: | ---: | ---: |
| V0 | 1 | 2 | 1 | 1 |
| V1 | 2 | 3 | 2 | 2 |
| V2 | 2 | 3 | 3 | 1 |
| V3 | 4 | 6 | 6 | 3 |
| V4 | 5 | 9 | 9 | 3 |

The strict rank order consists of the relative interiors of V0 V1 V2 V3, V0 V2 V3 V4, and their common face V0 V2 V3. The edges of the common face lie on rank walls. The checker also recovers these cells from the general cone enumerator.

## The ratio

Let H_G(t) be the product of (t−e) over the seven nodes e outside arm G. The pure coefficients in a candidate force the absolute value of each of the following ratios to equal one, by the indexed geometric-progression identities. The fourth identity used for Bernstein bounds is the adjacent C triple K,L,M.

    RA = H_A(2a)^2 / [H_A(a) H_A(3a)]
    RB = H_B(b)^3  / [H_B(−b) H_B(2b)^2]
    RC = H_C(M)^2  / [H_C(L) H_C(N)]

Form R = |RA|^4 |RC|^2 / |RB|. At the ray V0 the knot clusters are {a}, {O}, {1,K}, {b,2,L}, {M,3}, {c,N}, written in order. After common factors cancel, the within-cluster contribution is exactly

    (2−b)^5 (L−2)^6 / [(K−1)^4 (L−b)^5]
      = [x/(x+u)]^5 [u/(2u+v)]^4 u^2.

Here 1 and 2 inside differences denote the labels at a and 2a. All differences are positive on the open chamber. The remaining 28 distinct distances have total signed power −2. The checker derives the integer exponents directly from the definitions of RA, RB and RC, verifies the displayed four exponents, and normalizes every remaining distance by a. It follows that R equals the product of normalized exterior distances to their computed powers times

    [x/(x+u)]^5 [u/(2u+v)]^4 (u/a)^2.

For example this already excludes a neighborhood of the common-collision ray by hand. At V0, with a=1, the exterior product equals 1638400/243, and the sum of absolute powers is 130. If every knot position after division by a lies within 1/128 of its V0 position, each exterior distance changes by at most 1/64. Each reference distance is at least one, so either its quotient by its reference distance or the reciprocal is at most 64/63. In this neighborhood u/a ≤ 1/128, x/(x+u) ≤ 1, and u/(2u+v) ≤ 1/2. Consequently R ≤ (1638400/243)(64/63)^130/(16 · 128²) < 1.

## The full order

Sort the strictly positive barycentric weights in each relative interior, permit ties, set the largest to one, and write the other weights as t1, t1 t2, t1 t2 t3, dropping the last factor on the common face. This parameterizes each ordered chart by 0 < ti ≤ 1. Every knot position is multi-affine in these coordinates. On any closed dyadic subbox, a ratio of multi-affine quantities with nonnegative denominator and positive denominator on the admissible points lies between its minimum and maximum over corners with positive denominator, provided the numerator vanishes at each corner with zero denominator. Indeed the multi-affine interpolation formula writes the ratio at any such point as a convex combination of the eligible corner ratios, with corner weights proportional to the interpolated denominator contributions.

Apply this to x/(x+u), u/(2u+v), u/a, and each exterior distance divided by a. Those two shares have zero numerator wherever their denominator vanishes. For an upper bound on a positive power use the maximum corner ratio, and for a negative power use the minimum. A zero lower bound for a negative power makes this test inconclusive on that box. When the product of these rational bounds is strictly below one the box has no solution.

First test the four pure equations by the integer Bernstein routine on all admitted faces of each box. If necessary, test the single ratio bound, then bisect any undecided box. The checker covers positive barycentric-coordinate order ties and both sides of all dyadic subdivision planes. On the original open lower endpoints, omitted common monomials in the Bernstein representation are strictly positive. [Bernstein and face proof](sparse-cubes-same-minimum.md)

Run `python scripts/check_sparse_cube_ao1kb2lm3cn.py`. At depth limit 45 the 54 charts close in 356 Bernstein leaves and 29 single-ratio leaves. The process exits unsuccessfully on any unresolved box.
