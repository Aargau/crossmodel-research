# Eleven exponents with opposite endpoint overlap

Suppose three expanded binomial cubes give eleven distinct exponents. At a nonzero root of order ten, rescale that root to 1. Write the sorted exponents as E. The first ten Euler derivative equations force coefficient w(e) up to scale, where w(e) = 1 / ∏_{s in E, s ≠ e} (e − s). In particular the coefficients alternate with rank.

One pair of four-term arithmetic progressions shares a single exponent. The third progression is disjoint. Translate the shared exponent to zero. This note proves the impossibility of order ten when zero is the minimum of the first progression A and the maximum of the second progression B.

Write A = (0,p,2p,3p), B = (−3q,−2q,−q,0), and C = (c0,c1,c2,c3), where p and q are positive. Each list is ascending. Write H_G(T) = ∏_{e in E outside G} (T − e) for each progression G. At a pure (unique) entry g_k of G, w(g_k)/binom(3,k) equals a fixed nonzero constant times (−1)^k/H_G(g_k). Cube coefficients divided by their binomial factors form a geometric progression. Consequently:

1. Each cube has a constant sign pattern or alternating sign pattern through all four entries. All pure entries must agree with the actual barycentric signs. At the shared exponent one summand's sign must agree with the observed coefficient there.
2. Any three pure knots of G have at least one outside knot strictly between the first and last. Otherwise log|H_G| is strictly concave on their interval, because its second derivative is −∑_{e outside G}(T−e)^(−2). The three points of log|H_G| at those knots are collinear, since the associated cube coefficients are geometric after division by the binomial factors.

The seven knots of A union B have fixed order. Choosing the ranks of C gives 330 placements. [The Python 3 check](../scripts/check_sparse_cube_opposite_endpoints.py) applies the two criteria above by exhaustive enumeration with exact integer arithmetic. The two remaining placements are reflections with A and B exchanged. The first gives

−3q < c0 < c1 < −2q < −q < 0 < p < c2 < c3 < 2p < 3p.

This forces c1−c0 < q and c2−c1 > 2q. They must be equal. This proves this overlap case is impossible. Other relative positions of the shared knot are outside this enumeration.

A further necessary condition on any eleven-node witness is visible modulo 11. Translate the set of integer nodes to contain zero and divide by its gcd. If these eleven normalized nodes are all distinct modulo 11 then their product polynomial P(T)=∏(T−e) reduces to T^11−T over the prime field. Every derivative P′(e) is −1 there, so all rational weights w_e=1/P′(e) reduce to −1. On the untouched four-node block w_1²=3w_0w_2 would require 1=3 modulo 11. Thus two normalized nodes must agree modulo 11. This condition is supplementary and does not settle the remaining overlap types.
