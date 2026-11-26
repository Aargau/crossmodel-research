# Equal exponent gaps in arbitrary degree

Assume each nonzero input binomial has the same difference h>0 between its exponents. Every positive root of a nonzero sum of their signed cubes has multiplicity at most nine. One input with fewer than two monomials leaves at most nine expanded terms and is already covered by Vandermonde.

Normalize a candidate root to one. Work with the expanded exponents, divide them by h, and translate their common coordinate so the three starts sum to zero. These affine changes preserve the span of the moment equations of orders zero through nine, and preserve the spacing within each progression. Each block has the form a,a+1,a+2,a+3. At ten or fewer raw nodes the moment matrix is injective. If there are eleven, the sole collision must be at opposite endpoints of two blocks: equal strides give two or more overlaps for any smaller integral displacement. Their union consists of seven consecutive nodes p,...,p+6. On the third block the moment vector is proportional to w. Consecutive coefficients divided by their binomial factors have ratio −(x−p−6)/(x−p+1), obtained by telescoping the factors from those seven nodes. This fractional linear function is injective wherever defined, so its three values cannot agree. This excludes eleven nodes.

Suppose the twelve raw nodes are distinct. Write a,b,c for the three starts and u=ab+ac+bc. For the block starting at a, write M_a(y)=(y-b)(y-c)=y²+ay+u+a² and H(x)=∏_{j=0}³ M_a(x-j). The interpolation result forces the coefficient at x to be w_x times an affine numerator. At x=a+k the weight is proportional to (−1)^k binom(3,k)/H(x). Dividing a cube's four coefficients by 1,3,3,1 leaves a nonzero geometric progression. Consequently its successive ratios are constant at x=a,a+1,a+2. All denominators below are nonzero at the three nodes; the cube has no zero entries. The sign from the weight cancels in the constancy test.

For a nonconstant numerator x−z the three ratios, up to a common sign, are N(x)/D(x), where
```
N(x)=(x+1−z)M_a(x−3),    D(x)=(x−z)M_a(x+1).
```
This uses H(x)/H(x+1)=M_a(x−3)/M_a(x+1). Both cubics are monic. With T=(x−a)(x−a−1)(x−a−2), the polynomials N−T and D−T have degree at most two. Their values at the three nodes are proportional, hence the polynomials are proportional. The minor of their quadratic and linear coefficients is therefore zero. Expanding that minor gives
```
26a² + (42−28z)a − 7u + 8z² − 24z − 3.
```
The same necessary equation holds for b and c, with the same u and z. A quadratic with leading coefficient 26 cannot vanish at three distinct starts.

For a constant numerator use N=M_a(x−3), D=M_a(x+1). Two quadratics proportional at three points have proportional coefficients, whereas the minor of their quadratic and linear coefficients is 8. This rules out the last case.
