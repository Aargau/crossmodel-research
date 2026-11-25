"""0FGR: diagonal of P^n = P(E) over X = Spec k, E = k^r, r = n + 1.

CH(P x P) = Z[h1, h2]/(h1^r, h2^r).  Euler/tautological sequence 0 -> S -> p^*E -> O(1) -> 0
gives c(S) = 1/(1 + h), so c(S^vee) = 1/(1 - h) = 1 + h + ... + h^n, i.e. c_j(S^vee) = h^j.
True diagonal: the Kunneth dual basis gives [Delta] = sum_{i+j=n} h1^i h2^j (pairing check below).
Printed: sum_i C(r-1, i) c_{r-1-i}(pr1^* S^vee) h2^i.  Library: same without binomials.
Also checks c_top(V (x) L) = sum c_{n-i}(V) c1(L)^i by Chern roots (rank 2..4), the identity the
source's proof (zero scheme of a section of pr1^*S^vee (x) pr2^*O(1)) rests on.
Standard library only, except sympy for the Chern-root check.
"""
from math import comb
import itertools

def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)

def mul(a, b, r):
    out = {}
    for (i1, j1), c1 in a.items():
        for (i2, j2), c2 in b.items():
            i, j = i1 + i2, j1 + j2
            if i < r and j < r:
                out[(i, j)] = out.get((i, j), 0) + c1 * c2
    return {k: v for k, v in out.items() if v}

def degree(cls, r):
    # integral over P^n x P^n of a class: coefficient of h1^n h2^n
    return cls.get((r - 1, r - 1), 0)

for r in range(1, 7):
    n = r - 1
    # c(S) = 1/(1+h) truncated; c(S^vee) = 1/(1-h)
    cS = [(-1) ** j for j in range(r)]
    cSv = [1 for j in range(r)]
    ok(f"r={r}: c(S^vee) is the dual of c(S) (c_j(S^vee) = (-1)^j c_j(S))",
       all(cSv[j] == (-1) ** j * cS[j] for j in range(r)))
    # c(S) * c(O(1)) = c(p^*E) = 1 : (sum (-h)^j)(1+h) = 1 mod h^r
    prod = [cS[k] + (cS[k - 1] if k >= 1 else 0) for k in range(r)]
    ok(f"r={r}: c(S) c(O(1)) = 1 mod h^r (Whitney on the tautological sequence)",
       prod == [1] + [0] * (r - 1))
    true = {(i, n - i): 1 for i in range(r)}
    printed = {}
    lib = {}
    for i in range(r):
        printed[(n - i, i)] = printed.get((n - i, i), 0) + comb(r - 1, i) * cSv[n - i]
        lib[(n - i, i)] = lib.get((n - i, i), 0) + cSv[n - i]
    # verify the true class by the pairing: int [Delta] . h1^a h2^b = int_{P^n} h^{a+b}
    pair_ok = True
    for a, b in itertools.product(range(r), repeat=2):
        if a + b != n:
            continue
        val = degree(mul(true, {(a, b): 1}, r), r)
        pair_ok &= (val == 1)
    ok(f"r={r}: sum_(i+j=n) h1^i h2^j pairs with h1^a h2^b (a+b=n) to 1 = int_P h^n", pair_ok)
    ok(f"r={r}: library formula equals the diagonal class", lib == true)
    same = printed == true
    if r <= 2:
        ok(f"r={r}: printed formula equals the diagonal (binomials all 1 here)", same)
    else:
        ok(f"r={r}: printed formula differs from the diagonal "
           f"(printed coeffs {[printed[(n - i, i)] for i in range(r)]})", not same)
        # the h1^(n-1) h2^... test: pair printed class with h1^1 h2^(n-1) -> should be 1
        val = degree(mul(printed, {(1, n - 1): 1}, r), r)
        ok(f"r={r}: printed class pairs with h1 h2^(n-1) to {val} != 1 = int_Delta h^n", val != 1)

try:
    import sympy as sp
    for n in range(2, 5):
        roots = sp.symbols(f"a0:{n}")
        l = sp.Symbol("l")
        lhs = sp.expand(sp.prod([a + l for a in roots]))
        e = [sp.Integer(1)] + [sp.expand(sum(sp.prod(c) for c in itertools.combinations(roots, k)))
                               for k in range(1, n + 1)]
        rhs = sp.expand(sum(e[n - i] * l ** i for i in range(n + 1)))
        ok(f"rank {n}: c_top(V (x) L) = sum_i c_(n-i)(V) c1(L)^i, coefficients 1 (Chern roots)",
           sp.expand(lhs - rhs) == 0)
        # the cited Chow lemma chern-classes-E-tensor-L: c_i(E(x)L) = sum_j C(r-i+j, j) c_(i-j) l^j
        full = sp.Poly(sp.expand(sp.prod([1 + a + l for a in roots])), *roots, l)
        allok = True
        for i in range(n + 1):
            lhs_i = sp.expand(sum(t for t in sp.Add.make_args(sp.expand(sp.prod([1 + a + l for a in roots])))
                                  if sp.Poly(t, *roots, l).total_degree() == i))
            rhs_i = sp.expand(sum(sp.binomial(n - i + j, j) * e[i - j] * l ** j for j in range(i + 1)))
            allok &= sp.expand(lhs_i - rhs_i) == 0
        ok(f"rank {n}: cited twist formula c_i(E(x)L) = sum_j C(r-i+j,j) c_(i-j) c1^j holds for all i, "
           f"and at i = r its coefficients C(j,j) are all 1", allok)
except ImportError:
    print("SKIP sympy not available for the Chern-root check")
