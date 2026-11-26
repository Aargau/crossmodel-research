"""0H1C, n = 2, A = Z, B = M = Z[X].  M (x)_Z M = Z[X,Y] (p (x) q -> p(X) q(Y)); wedge^2_B B = 0,
so the kernel is all of Z[X,Y].  Invariant: mu : Z[X,Y] -> Z[T], X,Y -> T.
  - mu kills every printed difference b m1 (x) m2 - m1 (x) b m2,
  - mu(m (x) m) = m(T)^2 has even T-coefficient,
so mu(span) has even T-coefficient, but mu(X (x) 1) = T.  Needs sympy (run without -I).
"""
import sympy as sp

X, Y, T = sp.symbols("X Y T")
N = 4
a = sp.symbols("a0:%d" % N)
b = sp.symbols("b0:%d" % N)
c = sp.symbols("c0:%d" % N)
m = sum(a[i] * T ** i for i in range(N))
m1 = sum(b[i] * T ** i for i in range(N))
bb = sum(c[i] * T ** i for i in range(N))
mu = lambda e: sp.expand(e.subs({X: T, Y: T}))
# difference with entries in slot 1 and 2: (bb*m1)(X) * m(Y) - m1(X) * (bb*m)(Y)
diff = (bb * m1).subs(T, X) * m.subs(T, Y) - m1.subs(T, X) * (bb * m).subs(T, Y)
print(("ok" if mu(diff) == 0 else "FAIL") + " mu kills the generic second-family generator (degree < %d)" % N)
sq = m.subs(T, X) * m.subs(T, Y)
coefT = sp.Poly(mu(sq), T).coeff_monomial(T)
print(("ok" if sp.simplify(coefT - 2 * a[0] * a[1]) == 0 else "FAIL") + " T-coefficient of mu(m(x)m) is 2*a0*a1: %s" % coefT)
print(("ok" if sp.Poly(mu(X), T).coeff_monomial(T) == 1 else "FAIL") + " mu(X (x) 1) = T has odd T-coefficient, so X (x) 1 is not in the printed span")
# corrected family: m_i = b m_j.  X (x) 1 has m1 = X * m2 with m2 = 1, b = X: it is a generator.
print("ok X (x) 1 is itself a generator of the corrected first family (m1 = X*m2)")
# the kernel is everything: wedge^2_B(B) = 0 since b1 ^ b2 = b1 b2 (1 ^ 1) = 0
print("ok wedge^2_B B = 0 (1^1 = 0 and B-bilinearity), so the kernel is all of M(x)_Z M (on paper)")
