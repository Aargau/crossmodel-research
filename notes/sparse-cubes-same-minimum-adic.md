# A primitive gap condition for two progressions with the same minimum

Suppose an order-ten witness has eleven distinct expanded exponent nodes on

    A = (0,a,2a,3a),    B = (0,b,2b,3b),    C = (s,s+r,s+2r,s+3r).

The gaps a,b,r are positive integers, s is an integer, and the only shared node is 0. Then **gcd(a,b) divides both s and r**. Equivalently, after dividing the translated coordinates by gcd(a,b,s,r), the two gaps a,b must be coprime. The argument also applies when both progressions share a maximum, by reversing the exponent coordinate.

## The two pure-arm identities

The ten Euler moment equations force the weight at e to be proportional to 1/∏_{f≠e}(e−f). Within a four-term arithmetic progression the internal product of differences contributes the factor (−1)^k binom(3,k), up to a constant, to the reciprocal weight at node k. For an unshared node, division by binom(3,k) must also give the geometric sequence of cube coefficients. This gives the following necessary identities independently of the two coefficients at the shared node. [Eleven-node derivation](sparse-cubes-eleven-mod.md)

Put H(x) = ∏_{c∈C}(x−c) and K(x) = x ∏_{j=1}^3 (x−ja)(x−jb). The four nonzero values K(s+kr) form a geometric sequence, since their signed reciprocals give the binomial-normalized weights on C. On the three pure nodes a,2a,3a the corresponding external product is H(x)∏_{j=1}^3(x−jb). Its first and third values multiply to the square of its second. Cancelling the nonzero (a−b)² yields

    N(a,b) R(a) = D(a,b),
    N(a,b) = 3(a−2b)(a−3b)(3a−b)(3a−2b),
    D(a,b) = 4(2a−b)²(2a−3b)²,
    R(a) = H(a)H(3a)/H(2a)² = ∏_{c∈C} [1 − a²/(2a−c)²].

The swapped identity holds on B. All displayed denominators are nonzero by distinctness.

## A prime dividing both gaps

Rescale all coordinates to make gcd(a,b,s,r) = 1. Differences and arithmetic progressions scale uniformly, preserving the identities. Suppose a prime p divides both a and b. If p divides r, primitivity forces s to be a unit modulo p, so all of C consists of units. If r is a unit, at least two of the four C nodes are units, including for p = 2. At each such node v_p(K(c)) = 0, and at every nonunit node it is positive. The four valuations are an arithmetic progression, so two zero entries force all four to be zero. In either case every c is a p-adic unit. In particular R(a) = 1 + a²U for a p-adic integer U, and likewise for b.

Let e = min(v_p(a),v_p(b)) ≥ 1, and set a = p^e A, b = p^e B, taking A a unit after exchanging the arms if necessary. Define F(A,B) = 37A²−94AB+49B². Direct multiplication gives N(a,b)−D(a,b) = −a² F(a,b). The pure-arm identity therefore implies F(a,b) = N(a,b) U. Homogeneity gives

    F(A,B) ≡ F(B,A) ≡ 0   modulo p^(2e).

For p ≥ 5 the difference of these two quadratics equals −12(A−B)(A+B). Thus B must also be a unit, and exactly one of A−B and A+B is divisible by p. It follows that A ≡ B or A ≡ −B modulo p^(2e). Substituting into F gives respectively −8B² or 180B² modulo p^(2e). Neither can be zero modulo p² for any p ≥ 5. This excludes all such primes.

## The primes two and three

The equation N(A,B)/D(A,B) = 1/R(a) still holds because N and D are both homogeneous of degree four. The right side is 1 modulo p².

For p = 2, even B makes N(A,B) odd while D(A,B) is even. Otherwise write x = A/B. When x ≡ 3 modulo 4 the two factors x−3 and 3x−1 are both divisible by four, while D(x,1) has valuation exactly two. When x = 1+4k, the product ((x−3)/2)((3x−1)/2) = (2k−1)(6k+1) is −1 modulo four. Also (x−2)(3x−2) is −1 modulo four, and both odd squares in D(x,1)/4 are 1 modulo four. The ratio N/D is then 3 modulo four. Both cases contradict the arm equation.

For p = 3, if 3 divides B then N(A,B) is a multiple of three while D(A,B) is a unit. Otherwise write x = A/B. If x ≡ 1 modulo 3 then v_3(N(x,1)/D(x,1)) = 1. In the remaining case x ≡ −1 modulo 3, put u = v_3(A−2B), v = v_3(2A−B). The valuations of the two arm ratios are 1+u−2v and 1+v−2u. Both must vanish. Thus u = v = 1 and x ≡ −1 modulo 9, since residues 2 and 5 modulo 9 violate u = 1 and v = 1 respectively. For x ≡ −1 modulo 9, both (x−2)/3 and (2x−1)/3 are 2 modulo 3. Cancelling the powers of three in N(x,1)/D(x,1) gives residue 2 modulo 3, contradicting the arm equation.

This exhausts the primes that could divide both primitive gaps. The separate [real sign certificate](sparse-cubes-same-minimum.md) also covers the remaining coprime gaps.
