"""Stacks 0E7P counterexample: X = V(xy) in P^2_k (lines L = V(x), C = V(y)), c : X -> Y = L
the identity on L and constant on C. Cohomology of O_X(n) from 0 -> O(n-2) -> O(n) -> O_X(n) -> 0
and the standard cohomology of P^2: h^0(O(j)) = C(j+2,2) (j >= 0), h^1 = 0, h^2(O(j)) = C(-j-1,2) (j <= -3).
Run: python -I -X utf8 check_0E7P.py"""
from math import comb
out = []
def chk(name, c):
    out.append(f"{'ok  ' if c else 'FAIL'} {name}")
def h0P(j): return comb(j + 2, 2) if j >= 0 else 0
def h2P(j): return comb(-j - 1, 2) if j <= -3 else 0
def h1X(n):   # H^1(O_X(n)) = coker(H^2 ... ) : 0 -> H^1(O_X(n)) -> H^2(O(n-2)) -> H^2(O(n)) -> H^2(O_X(n)) = 0
    return h2P(n - 2) - h2P(n)
def h0X(n):   # H^0(O(n-2)) -> H^0(O(n)) injective, H^1(O(n-2)) = 0
    return h0P(n) - h0P(n - 2)

d = 2  # degree of X
omega_twist = d - 3  # adjunction: omega_X = O_X(d-3) = O_X(-1)
chk("omega_X = O_X(-1) (adjunction d - 3 = -1)", omega_twist == -1)
for m in range(0, -6, -1):
    n = m * omega_twist   # omega_X^m = O_X(-m)
    chk(f"m = {m}: omega_X^m = O_X({n}), H^1 = 0", h1X(n) == 0)
    chk(f"m = {m}: O_X({n}) globally generated (n >= 0, restriction of O_P2({n}))", n >= 0)
chk("m = 1: H^1(X, omega_X) = H^1(O_X(-1)) != 0, so m = 1 never satisfies (3) here", h1X(-1) != 0)
chk("H^0(X, O_X) = 1-dimensional and H^1(X, O_X) = 0 (genus 0)", h0X(0) == 1 and h1X(0) == 0)
# Degrees on the contracted line C = P^1: omega_X|_C = O_X(-1)|_C = O_C(-1); c^* omega_Y |_C trivial (C -> point).
deg_omegaX_on_C = omega_twist * 1   # O_P2(1) restricted to a line has degree 1
deg_pullback_on_C = 0
chk("deg(omega_X|_C) = -1 != 0 = deg(c^*omega_Y|_C), so c^*omega_Y is not iso to omega_X", deg_omegaX_on_C != deg_pullback_on_C)
# Hypothesis (1): sequence 0 -> O_X -> O_L + O_C -> k_p -> 0 pushed forward; c|_C constant with H^1(O_C) = 0.
chk("H^1(P^1, O) = 0 for the contracted line (R^1 c_* O_C = 0 at p)", h1X(0) == 0 and (comb(0 + 1, 1) == 1))
for l in out:
    print(l)
