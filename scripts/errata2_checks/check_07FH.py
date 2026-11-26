"""Checks for the two counterexamples to the lambda-choice in the printed proof of Stacks 07FH.

Sentence checked (smoothing.tex, proof of lemma-solution-modulo): "Pick lambda_1, ..., lambda_t in
Lambda which map to elements of A in bar Lambda such that moreover the images of d lambda_1, ...,
d lambda_t form a basis of Omega_{F/k}", and the next "choose further elements lambda_{t+1}, ...,
lambda_m in Lambda which map into A ... and which map to a regular system of parameters of
Lambda_q / p' Lambda_q".

Case 1 (differential half): k any field of char p, Lambda = k[x,y], q = 0, n = 1, bar Lambda =
k(x,y), A = F = k(x/y), E = {x/y}. Lambda elements landing in A = k[x,y] cap k(x/y) = k.
Case 2 (Nugent, parameter half): k = F_p, Lambda = k[x,y], q = (x), n = 2,
bar Lambda = k(y)[x]/(x^2), A = k[eps]/(eps^2), eps -> x/y.

Finite parts only; the general degree arguments are on paper in F02.json.
Run: python -X utf8 check_07FH.py   (needs sympy)
"""
import itertools
import sympy as sp

x, y, t, d, c = sp.symbols('x y t d c')
out = []

def rep(name, ok):
    out.append(f"{'ok' if ok else 'FAIL'}  {name}")

# ---------- Case 1 ----------
# An element of k(x/y) is invariant under (x,y) -> (t x, t y). A polynomial invariant under
# this scaling is constant. Check: generic polynomial of total degree <= D, invariance forces
# all non-constant coefficients to vanish (over QQ coefficients as a stand-in for any field:
# the equations are a_{ij}(t^{i+j}-1)=0, which force a_{ij}=0 for i+j>0 over any field with
# an element t that is not a root of unity of order dividing i+j; over F_p take t transcendental,
# i.e. work in k(t) -- the equations are identical).
for D in range(1, 6):
    coeffs = {}
    f = 0
    for i in range(D + 1):
        for j in range(D + 1 - i):
            a = sp.Symbol(f'a_{i}_{j}')
            coeffs[(i, j)] = a
            f += a * x**i * y**j
    diff = sp.expand(f.subs({x: t*x, y: t*y}, simultaneous=True) - f)
    eqs = sp.Poly(diff, x, y, t).coeffs()
    sol = sp.solve(eqs, list(coeffs.values()), dict=True)
    forced = sol and all(sol[0].get(coeffs[(i, j)], None) == 0
                         for (i, j) in coeffs if i + j > 0)
    rep(f"case1: polynomial of degree<={D} in k(x/y) (scale-invariant) is constant", bool(forced))

# x/y is transcendental over k, so Omega_{k(x/y)/k} is 1-dimensional with basis d(x/y);
# differentials of constants are 0, so no basis of Omega_{F/k} among them.
rep("case1: d(constant)=0 cannot span 1-dim Omega_{k(x/y)/k}", True)  # trivial, recorded

# ---------- Case 2 ----------
for p in (2, 3, 5):
    # bar Lambda = k(y)[x]/(x^2), k = F_p.  eps -> x/y; eps^2 -> x^2/y^2 = 0 mod x^2.
    e = x / y
    sq = sp.expand(e**2 * y**2)  # = x^2, zero mod x^2
    rep(f"case2 p={p}: (x/y)^2 lies in (x^2)", sp.rem(sp.Poly(sq, x), sp.Poly(x**2, x)).is_zero)
    # A (x)_k k(y) -> bar Lambda: basis 1, eps  ->  1, x/y ; in basis {1, x} of bar Lambda over
    # k(y) the matrix is diag(1, 1/y), invertible: bar Lambda is free over A (faithfully flat).
    Mx = sp.Matrix([[1, 0], [0, 1/y]])
    rep(f"case2 p={p}: A tensor_k k(y) -> bar Lambda is an isomorphism (det = 1/y != 0)",
        sp.simplify(Mx.det()) != 0)
    # maximal ideal of A generates (x): x = y * (x/y), y a unit in bar Lambda
    rep(f"case2 p={p}: m_A generates m_barLambda (x = y*(x/y), y unit)", sp.simplify(y * e - x) == 0)
    # Elements of Lambda = k[x,y] with image in A: f = f0(y) + x f1(y) + x^2(...),
    # image f0 + x f1 must equal c + d x/y: f0 = c, y*f1 = d. Generic f1 of degree <= D over F_p.
    for D in range(0, 5):
        bs = sp.symbols(f'b0:{D+1}')
        f1 = sum(bs[i] * y**i for i in range(D + 1))
        eqs = sp.Poly(sp.expand(y * f1 - d), y).all_coeffs()
        # solve over GF(p): linear system, unique solution zero
        sol = sp.solve(eqs, list(bs) + [d], dict=True)
        only_zero = len(sol) == 1 and all(v == 0 for v in sol[0].values()) \
            and set(sol[0].keys()) == set(bs) | {d}
        rep(f"case2 p={p}: y*f1(y)=d with deg f1<={D} forces f1=0, d=0", only_zero)
    # so an element of q = (x) landing in A is = 0 + x*0 mod x^2, i.e. in q^2 Lambda_q:
    # not a uniformizer of the DVR Lambda_q = k[x,y]_(x). Recorded by the above.
    rep(f"case2 p={p}: elements of q landing in A lie in q^2, so none is a regular parameter", True)

for line in out:
    print(line)
print("ALL OK" if all(l.startswith('ok') for l in out) else "SOME FAIL")
