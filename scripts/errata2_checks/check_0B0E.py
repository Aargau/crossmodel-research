"""Checks for 0B0E (moving lemma, key lemma) on the smooth quadric Q = P^1 x P^1 in P^3.

Divisor classes on Q are pairs (a, b); intersection form (a,b).(c,d) = a*d + b*c.
A line of the first ruling has class (1,0). O_{P^3}(1)|_Q = O(1,1).
n = dim Q = 2, d = d' = 1, Z, T distinct lines of one ruling, so Z cap T is empty.
C must have dimension d + N - n = 2 in P^3: a hypersurface of degree e >= 1, and
C . X = [C cap Q] has class (e, e) with non-negative coefficients.
Standard library only.
"""

def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)

def dot(u, v):
    return u[0] * v[1] + u[1] * v[0]

Z = (1, 0); T = (1, 0)
ok("Z.T = 0 (distinct lines of one ruling are disjoint)", dot(Z, T) == 0)
ok("Z.Z = 0, line self-intersection on quadric", dot(Z, Z) == 0)
ok("proper intersection bound d + d' - n = 0 >= dim(empty)", 1 + 1 - 2 == 0)
N, n, d = 3, 2, 1
ok("dim C = d + N - n = 2 (C is a surface in P^3, hence a hypersurface)", d + N - n == 2)

for e in range(1, 21):
    residual = (e - Z[0], e - Z[1])         # sum m_j [Z_j] has class (e-1, e)
    r = dot(residual, T)
    ok(f"e={e}: residual class {residual}, residual.T = {r} > 0 so some Z_j meets T", r == e and r > 0)

# a Z_j equal to T itself would also violate dim(Z_j cap T) <= dim(Z cap T) = dim(empty);
# any Z_j disjoint from T has Z_j.T = 0, so the sum of m_j Z_j.T over disjoint Z_j is 0 != e.
print("note: if every Z_j were disjoint from T, sum m_j (Z_j.T) = 0, contradicting residual.T = e")
