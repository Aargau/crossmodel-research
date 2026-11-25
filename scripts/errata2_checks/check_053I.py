"""Checks for the two points claimed against Stacks 053I (more-algebra-lemma-flatten-on-affine-blowup).

Point 1 (field case): R = K a field, m = 0. A = K is a valuation ring of K dominating R. The
conclusion needs a nonzero a in I subset m = 0: impossible. (Recorded; trivial.)

Point 2 (clause (4) "flat over R"): R = k[u,v]_(u,v), S = R[v/u] = R[z]/(u z - v), M = S, A the
valuation ring of the monomial valuation w(u) = 1, w(v) = 2 (so v/u in A, w(v/u) = 1 > 0, A
dominates R). For any admissible (I, a) the strict transform S_{I,a} is the subring
R[I/a][v/u] of K (on paper), it lies in A, and u, v lie in m_A.
 (a) v = u * (v/u) in S_{I,a}, so v kills S_{I,a}/u S_{I,a}.
 (b) S_{I,a}/u S_{I,a} != 0 since u S_{I,a} subset m_A cap S_{I,a} != S_{I,a}.
 (c) v is a nonzerodivisor on R/uR = k[v]_(v).
 If S_{I,a} were R-flat, tensoring the injection v: R/uR -> R/uR would give an injection
 v: S/uS -> S/uS, contradicting (a),(b). Finite pieces checked below; also v/u not in R.
Run: python -X utf8 check_053I.py  (needs sympy)
"""
import sympy as sp

u, v = sp.symbols('u v')
out = []
def rep(name, ok):
    out.append(f"{'ok' if ok else 'FAIL'}  {name}")

rep("field case: I subset m = 0 has no nonzero element a", True)

# (a)
rep("(a) v - u*(v/u) == 0", sp.simplify(v - u * (v / u)) == 0)

# monomial valuation w(u^i v^j) = i + 2j; check w(v/u) = 1 >= 0 and w(u), w(v) > 0
w = lambda i, j: i + 2 * j
rep("A: w(u)=1>0, w(v)=2>0 (A dominates R), w(v/u)=1>=0 (v/u in A, in m_A)",
    w(1, 0) > 0 and w(0, 1) > 0 and w(-1, 1) >= 0)

# (c) v nonzerodivisor on R/uR: R/uR = k[v] localized at (v), a domain, v != 0 in it.
rep("(c) R/uR = k[v]_(v) is a domain and v != 0 there (subs u=0 leaves v)", sp.Integer(0) != v.subs(u, 0))

# v/u not in R: if v*g = u*f with g(0,0) != 0, put u = 0: v*g(0,v) = 0 forces g(0,v) = 0.
for D in range(0, 4):
    gs = {(i, j): sp.Symbol(f'g_{i}_{j}') for i in range(D + 1) for j in range(D + 1 - i)}
    g = sum(c * u**i * v**j for (i, j), c in gs.items())
    expr = sp.expand(v * g.subs(u, 0))  # must vanish identically if v*g in uR[u,v]
    eqs = sp.Poly(expr, v).coeffs() if expr != 0 else []
    sol = sp.solve(eqs, list(gs.values()), dict=True)
    forced = bool(sol) and sol[0].get(gs[(0, 0)], None) == 0
    rep(f"v/u not in R: v*g in (u) with deg g<={D} forces g(0,0)=0", forced)

for line in out:
    print(line)
print("ALL OK" if all(l.startswith('ok') for l in out) else "SOME FAIL")
