"""Finite checks for the 0CEE counterexample: blow-up of P^1_R, R = F_2(t)[[pi]], at the closed
point X1^2 = t X0^2 of the special fibre.
"""
import sympy as sp

x, t = sp.symbols('x t')

def report(name, ok):
    print(("ok   " if ok else "FAIL ") + name)

# kappa = k[x]/(x^2 - t), k = F_2(t). x^2 + t is irreducible in F_2[t][x] (degree 1 in t,
# primitive), hence over F_2(t) by Gauss; its derivative in x is 0: purely inseparable.
# x^2 - t has a root in F_2(t) iff t is a square there; a square a^2/b^2 has even t-adic
# valuation 2(v(a)-v(b)), and v_t(t) = 1 is odd. So x^2 - t is irreducible, kappa a field.
vt = sp.Poly(t, t, modulus=2).monoms()[-1][0]   # lowest t-power of t, = 1
report("v_t(t) = 1 is odd, so t is not a square in F_2(t) (kappa = k(sqrt t) is a field)",
       vt % 2 == 1)
# univariate sanity: x^2 + c over F_2 for c in F_2 is a square (x+c)^2: inseparable shape
report("x^2 + 1 = (x + 1)^2 over F_2 (Frobenius shape, no separable quadratic)",
       sp.expand((x + 1)**2 - (x**2 + 1), modulus=2) == 0)
report("d/dx (x^2 - t) = 0 in char 2 (kappa/k inseparable, degree 2)",
       sp.Poly(sp.diff(x**2 - t, x), x, modulus=2).is_zero)

# Intersection numbers on X: X_k = C1 + E (multiplicity 1 each, pi in m_p \ m_p^2).
w_E = 2           # [kappa : k]
EE = -w_E         # E.E = deg_k O_E(-1) = -[kappa:k]
C1E = -EE         # from (C1 + E).E = X_k.E = 0
report("C1.E = 2 = w_E (one transverse kappa-point)", C1E == w_E)
C1C1 = -C1E       # (C1 + E).C1 = 0
report("C1.C1 = -2 (strict transform of a fibre through a degree-2 point)", C1C1 == -2)

# H^1 of (X_k)_red = C1 u E via 0 -> O_D -> O_C1 + O_E -> O_{C1 cap E} -> 0, over k:
h0_C1, h0_E, h0_P = 1, 2, 2     # k, kappa, kappa (dims over k)
h1_C1, h1_E = 0, 0              # P^1_k, P^1_kappa
# map k + kappa -> kappa, (a, b) -> a - b, has rank 2 (b alone already surjects)
rank = 2
h0_D = h0_C1 + h0_E - rank
h1_D = (h0_P - rank) + h1_C1 + h1_E
report("h0(D) = 1 and h1(D) = 0", h0_D == 1 and h1_D == 0)

m, e = 2, 1
g_top = 1 - m + e
g_geom = 0 + 0   # (C1)_kbar = P^1; (E)_kbar red = P^1
report("g_top = 0, g_geom = 0, so equality 0 = 0 + 0 holds in 0CEA", g_top == 0 and h1_D == g_top + g_geom)

# genus-weighted inequality of the printed proof at E: w g >= [kappa:k]_s g with g = 0
g_E, sep_E = 0, 1
report("equality w_E g_E = [kappa:k]_s g_E holds with w_E=2 != 1=[kappa:k]_s (g_E=0)",
       w_E * g_E == sep_E * g_E and w_E != sep_E)
# and (change-intersections) term: (a - 1) - (w - 1) = (2-1)-(2-1) = 0, equality
report("equation (change-intersections) is an equality at E: (a-1)-(w-1)=0", (C1E - 1) - (w_E - 1) == 0)
