# Excluding the two remaining eleven-node orders

Suppose the eleven distinct expanded exponents in a sum of three binomial cubes have rank order `aOK1L2b3McN` or `aO1Kb2LM3cN`, with the three increasing progressions `O123`, `aObc`, and `KLMN`. Then a nonzero sum cannot have a positive root of multiplicity ten or greater. The argument allows arbitrary real exponent gaps. These were the last two eleven-node orders left by the [earlier enumeration](sparse-cubes-eleven-overlaps.md). That enumeration supplies the five necessary identities used here.

## Positive ratios of distance products

On a strict rank order every directed knot distance has a known nonzero sign. Each of the first four necessary identities equates two signed products of distances. Taking absolute values and dividing by the right-hand product gives a positive function equal to one. Write these four functions as \(R_1,R_2,R_3,R_4\), in the order A, B, first C triple, second C triple. Every product \(\prod_i R_i^{v_i}\) for integer \(v_i\) must also equal one.

Consider a simplex of rays from the original rank-order enumeration. On a relative interior, its barycentric coefficients are strictly positive. Order them decreasingly, allowing ties, and write them as \(t_0,t_0x_1,t_0x_1x_2,\ldots\), with \(0<x_j\le1\). For a primitive directed distance \(f\), the values on the ordered rays all have the same weak sign, and at least one is nonzero. Let \(c_0,\ldots,c_d\) be their absolute values and \(k\) the first nonzero index. Then its value in absolute value is

\[
t_0 x_1\cdots x_k \bigl(c_k+c_{k+1}x_{k+1}+c_{k+2}x_{k+1}x_{k+2}+\cdots\bigr).
\]

The polynomial in parentheses is strictly positive on the entire closed cube, including all coordinate-zero faces, and it is nondecreasing in each coordinate. The common \(t_0\) cancels by homogeneity in each ratio. Thus each \(R_i\) is a positive rational constant times a coordinate monomial times integer powers of these positive polynomials. Equal factors and scalar contents may be combined exactly.

When a coordinate tends to zero, using the four identities individually can give indeterminate interval comparisons. The checker takes integer combinations of their coordinate-exponent rows. It uses signed minors to generate multipliers that cancel selected coordinate exponents. Every resulting product is a necessary identity whether or not the chosen rows are independent. Completeness of the multiplier search is unnecessary because every excluded box exhibits at least one strict inequality.

On a box with endpoints \(\ell,h\), bound a product below by using the lower endpoint in factors with positive power and the upper endpoint in factors with negative power. Monotonicity gives the bound for all points simultaneously, including ties. A zero lower bound supplies no exclusion. Denominators evaluated at upper endpoints are positive. When this exact rational lower bound exceeds one, the box is impossible. The same test is applied to the reciprocal. Boxes not yet certified are bisected or closed by the existing Bernstein sign test on the five identities. Both children include the new common face.

For a concrete boundary example, take the four original rays \((1,2,0,2),(1,2,1,1),(1,3,0,2),(4,9,0,6)\), with zero-based decreasing coefficient order \((1,3,0,2)\). The four coordinate-exponent rows are \((2,-1,0),(4,-2,0),(2,-1,0),(-1,1,0)\). The necessary identity \(R_2^{-1}R_4^{-2}=1\) has coordinate row \((-2,0,0)\). On \((0,1/8]^3\), the exact lower bound exceeds 50,000. This excludes the corner regardless of how the ratios approach zero relative to each other.

## Reproduction

From the coordinator checkout, run `python -B scripts/check_sparse_cube_aok1l2b3mcn.py --depth 48`. Use `--order` to select one of the two words. Each rank order has two open four-ray cells and an open three-ray internal face, and these give 54 ratio charts. All arithmetic used to certify boxes is integer or rational. [Checker](../scripts/check_sparse_cube_aok1l2b3mcn.py) · [Underlying cone proof](sparse-cubes-same-minimum.md)

| Rank order | Charts | Bernstein terminal boxes | Distance-product terminal boxes | Unresolved |
| --- | ---: | ---: | ---: | ---: |
| `aOK1L2b3McN` | 54 | 147 | 55 | 0 |
| `aO1Kb2LM3cN` | 54 | 113 | 26 | 0 |

Consequently the eleven-node case satisfies the conjectured multiplicity bound of nine in every degree. The argument here uses the one-dimensional moment kernel peculiar to eleven nodes. A counterexample to the full conjecture would have to use twelve distinct expanded exponents.
