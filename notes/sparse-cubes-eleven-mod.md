# An exact finite-field exclusion for eleven monomials

Let E be the eleven distinct integer exponents in three expanded real binomial cubes, with no coefficient at those exponents cancelling to zero. A nonzero root of order ten can be moved to 1 by rescaling the variable. Let P_E(T) = ∏_{e∈E}(T−e). The ten vanishing Euler derivatives force the coefficient at e to equal K/P_E′(e) for a nonzero common real K, by Lagrange interpolation and the Vandermonde rank. Write w(e) = 1/P_E′(e).

There are three four-term arithmetic progressions A, B, C, with one knot shared by A and B. If an expansion had fewer than four terms, its binomial input would be a monomial or identically zero and one could have at most nine expanded terms in total. If a pair of coincident nonzero contributions cancelled, the expanded support would lose at least two of the twelve term occurrences.

On each pure knot, the k-th cube contribution divided by K is w(e). Dividing the four contributions of a cube by binom(3,k) gives a geometric sequence. This remains meaningful over the rationals: the clean C has four nonzero rational entries; each collided arm has a consecutive pair of pure entries from which its ratio and scale are uniquely rational after the common normalization. The predicted A and B coefficients at the shared knot must sum to the actual w(e).

Let P be a prime > 7 such that the eleven exponents have pairwise distinct residues. Reduction modulo P preserves every inverse used above, including the consecutive pure-entry ratios. Shift the shared exponent to zero, and set the A step to 1 by scaling exponents by the inverse of its step over the field. These affine changes multiply all barycentric weights by the same nonzero constant. Write the knots as

    A[k] = k−i,   B[k] = q(k−j),   C[k] = s+rk,    0 ≤ k ≤ 3.

Both steps q and r are nonzero. Exchanging A and B and reversing all lists leaves six overlap-index representatives (0,0), (0,1), (0,2), (0,3), (1,1), (1,2). Every integer progression satisfying the distinctness condition therefore maps to at least one case tested by the program.

For each field triple the program discards collisions other than the prescribed shared knot. To check C efficiently, put H(T) = ∏_{e∈A∪B}(T−e). At c_k, w(c_k)/binom(3,k) is proportional to (−1)^k/H(c_k). The four values H(c_k) must form a geometric progression. The program tests both adjacent 2×2 determinants. For each survivor it computes w directly by the product formula, recovers each partial cube from a consecutive pure pair, checks the third pure coefficient, and adds the predicted contributions at the shared knot.

## Reproduction

For each P equal to 17, 257, 521, or 1021, build and run, replacing 521 in the example:

    g++ -std=c++17 -O3 -DP=521 scripts/eleven_finite_field.cpp -o check
    ./check

The columns are prime, two overlap indices, number of collision-free parameter triples, number satisfying the disjoint C cube test, and number satisfying all tests. Each of the six final counts was zero at each prime. All arithmetic used to test equations is exact modular arithmetic. The program checks primality by trial division. The largest product of residues is below the maximum signed 32-bit integer for its supported primes. An independent small-prime Python check enumerates each possible ratio and independently computes all barycentric weights; its six complete output rows at 17 exactly match the C++ results.

It follows that any eleven-exponent order-ten example has a collision modulo EACH tested prime when its exponents are first affinely normalized to integer exponents of greatest common difference 1. In particular its normalized diameter is at least 1021. This calculation does not exclude exponents with larger normalized diameter that have congruence collisions.
