# Interpolation in the three means

Consider a real positive root of a nonzero sum of three real signed binomial cubes. Take the local coordinate where the root is at t=0 and the input monomials are exponential functions. If an arm is zero or a single monomial, the sum expands into at most nine distinct exponential terms. A Vandermonde determinant on their frequencies rules out multiplicity ten. If an input vanishes at the root or all three nonvanishing inputs have equal means, the existing Taylor arguments apply. [Boundary cases](sparse-cubes-taylor.md)

For three nonvanishing inputs, divide each by its value at the root and retain its nonzero signed cube mass as the coefficient. Write the resulting binomial logarithmic derivatives as μᵢ. The cube means are 3μᵢ. The signed masses mᵢ satisfy ∑mᵢ=∑mᵢμᵢ=0. If precisely two means were equal, subtracting their common value times the first identity from the second would force the unmatched mass to vanish. Thus the unequal case has three distinct means. A common exponential translation makes the three binomial means sum to zero, multiplying the original sum by an analytic unit. Their centered values are roots of the monic cubic

    P(X) = X³ − bX − c.

The signed mass functional on the values at these roots annihilates 1 and X by the first two moment conditions. It cannot also annihilate X², by the Vandermonde determinant. Thus vanishing of the mixed nth moment is equivalent to vanishing of the quadratic interpolation coefficient of the individual raw nth cube moments. The basis 1, X, K=X²−b has the following multiplication rules.

    X² = b+K,     XK = c,     K² = cX−bK.

Let v and s be the binomial variance and the sum of its two centered frequencies, in the convention of the Taylor derivation. All three values of each parameter interpolate uniquely. The raw second cube moment equals 9X²+3v. Its K coefficient vanishes precisely when v=3(d+eX−K). Interpolate s=u+jX+wK. The raw third cube moment is 27X³+27Xv+3vs. Its K coefficient vanishes precisely when u=(d+b)w+e(j+9). Thus the complete parameterization after the first four moment constraints is

    v = 3(d+eX−K),
    s = (d+b)w + e(j+9) + jX + wK.

The raw frequency sum and negative product for the original binomial are s+2X and v−X²−Xs, respectively. In fact, the centered frequencies have sum s and product −v, and translating them both by X gives these formulas. Therefore the raw derivative sequence has initial values 1,X and obeys the second-order recurrence with those coefficients. Threefold binomial convolution of that sequence gives the raw cubic moments. Keep the coefficient of K at orders four through nine. The resulting six polynomials are necessary for the original Taylor solution. The checker divides each polynomial by its positive rational content to define G₄,…,G₉.

Distinct means require D=4b³−27c² nonzero. For a normalized genuine binomial with weights A+B=1 and frequencies a₁≠a₂, its variance is AB(a₁−a₂)², which is nonzero since both weights are nonzero. The product of the three v values is 27 times the determinant N of multiplication by d+eX−K in the cubic algebra. Indeed, evaluation at the three distinct roots diagonalizes multiplication. The open-set polynomial is H=DN.

Under rescaling of the frequencies by λ, the parameters b,c,d,e,j,w have weights 2,3,2,1,0,−1, respectively. Thus w≠0 can be normalized to w=1. The remaining case w=0 means that the centered root sums are affine in the three binomial means. This condition is intrinsic under relabeling and affine frequency changes. Using an indeterminate w, the checker independently recomputes all six raw residuals in six variables. For every monomial it verifies that the power of w is the physical weight of the other five powers minus n−2, and that its coefficient equals the corresponding coefficient in the w=1 chart. It also verifies that setting w=0 yields the affine-chart coefficients, that all raw contents are 9, and that H is independent of w with physical weight 12.

## Exact exclusion when w=0

There are two explicit rational identities in the five original affine-chart variables. One expresses a nonzero integer multiple of H in the ideal (G₄,…,G₈) with 551 cofactor terms. The other expresses a nonzero integer multiple of D² in the same ideal with 564 cofactor terms. The latter contradicts distinctness of the means even if a variance vanishes. The order-nine multiplier is zero in both identities. Each coefficient file gives the scale and six sparse cofactors with rows ordered as integer coefficient followed by exponents of b,c,d,e,j. [H identity](../adjudications/s3-cofactor/w0-rational-H.json.gz) · [D² identity](../adjudications/s3-cofactor/w0-rational-D2.json.gz)

To find the identities, eliminate b using the linear order-four equation. Give c,d,e weights 3,2,1 and give j weight zero. Both targets are homogeneous of weight 12. There are 19 monomials of this weight in c,d,e, and 42 monomial multiples of the five remaining generators of weight 12 with coefficients in ℚ[j]. Bounding the j degree of each product by 15 gives a linear system over ℚ. A nonsingular minor selected modulo 32003 was solved over ℚ, then both solutions were verified by polynomial multiplication. Lifting back to the ring containing b requires one exact division of the remaining discrepancy by G₄. The final integer identities can be verified directly, independently of this search.

The affine chart also admits the following resultant proof.

The six primitive integer residuals have 7, 16, 29, 51, 84 and 125 monomials. The fourth is linear in b, with coefficient −12. After eliminating b, the fifth is linear in c with coefficient −L, where

    L = j³+15j²+24j−72.

For e≠0 scale e to one. If L≠0, solve the fifth equation for c. When d=−1 this gives b=3, c=2, contradicting D≠0. Otherwise divide each of the last four cleared equations by its factor d+1. Compute the three resultants in d of the order-six equation with orders seven, eight and nine. The monic gcd of these resultants is j²(j+6)². At each of j=0 and j=−6, the monic gcd of the four original substituted residuals in d is (d+1)², already excluded. When L=0, reduction of order five modulo L instead gives d=−1 (its coefficient is invertible modulo L). The resulting order-six equation is −36(c−2)(4j²+9j−30)=0. Its second factor is coprime to L. This again forces b=3,c=2.

For e=0, order five becomes −Lc=0. If L≠0, then c=0. Since d=0 would force b=0, one may scale d to one over the algebraic closure. Orders six and eight then give coprime polynomials in j. If L=0 and d≠0, again scale d to one; order six alone gives a polynomial independent of c and coprime to L. Finally if L=0 and d=e=0, order four gives b=0, hence c≠0. Normalize c to one. The order-eight residual is coprime to L.

The checker verifies the two integer identities, all eliminations and all gcds. For an additional control, it compares the raw cube moments through order nine with direct four-frequency exponential expansions at rational, asymmetric examples in both charts. Run `python -B scripts/check_sparse_cube_mean_symmetry.py`. [Exact check and generator](../scripts/check_sparse_cube_mean_symmetry.py)
