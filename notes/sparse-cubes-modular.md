# A degree-340 bound by finite-field exclusion

For three signed cubes of real binomials of degrees at most 340, every positive root of their nonzero sum has multiplicity at most nine. Let E be the union of the supports of the three individual cubes before they are added. These raw nodes count a shared exponent once, even if its contributions cancel. A monomial contributes one node and the zero polynomial contributes none. For |E| ≤ 10 the Vandermonde argument below suffices. Otherwise subtract the smallest node and divide by the positive gcd of the differences. If the resulting nodes are pairwise distinct modulo 1021, multiplicity ten or greater is impossible. The degree statement follows because the original nodes lie in [0,1020].

At a proposed order-ten root, rescaling the variable places the root at 1. Apply the ten Euler moment equations to all raw nodes, including any whose net coefficient is zero. Ten or fewer raw nodes admit only the zero solution. At eleven nodes there is one common slot in two genuine cubes and the moment kernel is proportional to w_e=1/∏_{f≠e}(e−f). At twelve the kernel is w_e(B+Ae). The interpolation derivation and witness reconstruction are supplied separately. The constraints on the real numbers A,B initially need not have rational solutions in general; here the [two consecutive binomial identities](sparse-cubes-fixed-support.md) force the projective parameter to be rational in every possible twelve-node solution. Choose a primitive integer pair A,B. If the nodes are distinct modulo a prime p>11 then the weights are p-adic units and the primitive affine numerator is nonzero as a polynomial modulo p. It can vanish at at most one of the nodes. The two cube identities on its block would then force a second zero, contradicting distinctness. Hence all twelve reduced coefficients are nonzero. With eleven nodes the whole vector can be normalized to w and has no zero; the unshared contributions recover each cube over the rationals with unit ratios. The predicted two contributions must add to w at the shared node.

**Twelve-node sieve.** Work over the prime field. Affinely map the first progression to 0,1,2,3. This leaves the shape of all cube identities unchanged, since the interpolation weights acquire a common scalar. A nonconstant numerator may be taken as L(x)=x−z, and a constant one as L(x)=1. A reversal of any remaining progression preserves its cube test, so their gaps need only range from 1 to (p−1)/2; all starts are tested. The two remaining blocks may also be exchanged.

On the first block divide the four coefficients by the binomial factors. Their values are proportional to (−1)^k L(k)/(H_B(k) H_C(k)), where H_B(X)=∏_{e∈B}(X−e) and likewise for C. For k=1,2 form the following two ratios:
```
R_k(H) = H(k)^2 / (H(k−1)H(k+1)).
```
Being a cube requires R_k(H_B)R_k(H_C)=R_k(L) at both k. Index every admissible progression by its two R values; the computed complementary key selects every partner that passes the first block. Then discard intersecting blocks and test the two remaining cube identities on each block. The Python version uses the full barycentric product; the C++ version cancels the within-block factors before taking cross products. The twelve-node sieves share the complementary-key shortcut. A direct unindexed check on a small prime also tests its coverage.

**Eleven-node sieve.** See [the separate derivation](sparse-cubes-eleven-mod.md). Translate the shared exponent to zero and normalize one gap to one. Enumerate the six overlap-index classes up to exchange and reversal, and the remaining three parameters over the field. Check the intact cube, reconstruct the other two from their unshared coefficients, and test equality of the shared coefficient. The C++ program checks each class separately.

At p=1021 the twelve-node sieve tested 126,520,480 projective numerators and pairs of remaining blocks after the first-block filter; zero passed both other blocks. All six eleven-node classes returned zero. This excludes all admissible supports whose distinct nodes remain distinct mod 1021. Congruence collisions at larger degrees remain possible. The same two pipelines found no survivors at 257 and 521. These are necessary-condition obstructions, without an assumption that an arbitrary real polynomial itself can be reduced modulo a prime.

**Reproduce.** From the coordinator repository root:
```sh
g++ -std=c++17 -O3 -DP=1021 scripts/eleven_finite_field.cpp -o /tmp/eleven-cube-check
/tmp/eleven-cube-check
g++ -std=c++17 -O3 -fopenmp -DPRIME=1021 scripts/check_sparse_cube_twelve_mod.cpp -o /tmp/twelve-cube-check
OMP_NUM_THREADS=10 /tmp/twelve-cube-check
```
The Python twelve-node screen in scripts/check_sparse_cube_twelve_mod.py is practical for smaller primes. The eleven-node comparison at 17 is in scripts/eleven_small_prime_check.py.
