# An exact test on prescribed supports

Normalize the root to one by replacing X with rX. The proof of the ten moment conditions and the interpolation weights w_e=1/∏_{f≠e}(e−f) is in [V8](https://github.com/Aargau/crossmodel-packets/blob/6be0a12b01c399bd1971ebd13376ecd142bf060c/V8/argument.md). All exponents are integers. With at most ten distinct raw exponents there is no witness.

With twelve distinct exponents, coefficients c_e=w_e(B+Ae) up to scale are the full moment kernel. At A=0, c is rational up to scale. For A nonzero put z=−B/A. Within a block t_i=t_0+ih define f_i=w_i²−3w_{i−1}w_{i+1} for i=1,2. The cube identities imply
```
f_i(z−t_i)² = −3w_{i−1}w_{i+1}h².
```
Both right sides are nonzero. In the finite case both f_i must be nonzero. If K_i denotes the right side divided by f_i, subtracting the two normalized identities gives z=(t_1+t_2)/2+(K_1−K_2)/(2h). This is rational. The case A=0 requires both f_i=0. Thus each support triple admits at most one projective coefficient vector passing the cube conditions. Test it on all three blocks by dividing the four coefficients by 1,3,3,1 and checking they form a nonzero geometric progression.

With eleven raw exponents, c is proportional to w. A single node is shared between two blocks. Each has three unshared entries and hence an adjacent unshared pair. Recover the ratio and scale from that pair, then check the other unshared coefficients and the sum of the two contributions at the shared exponent. These tests are sufficient as well as necessary. Each passing block has the form q(X^a+sX^b)^3 with q,s rational; take a real cube root of q to recover a binomial permitted by the original statement. No rationality assumption about the initial coefficients or root is used.

The [decision program](../scripts/decide_sparse_cube_support.py) implements these steps with fractions. For degree at most 24 its independently implemented witness reconstruction agreed with V8's rank screen on every normalized support triple. Both implementations use the same interpolation lemma. Reconstruction controls included signed rational ratios and removing each of the four positions before reconstructing a known cube. A separate fresh-context Astra follow-up checked the algebra after its V8 verdict; this deduction was not part of the frozen V8 review.
