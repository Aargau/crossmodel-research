"""Ring facts for the 0D7K counterexample (cosimplicial ring of unit ratios).

R_n = Z[x_i, w_ij^{+-1} (i<j)] / (x_i - w_ij x_j), w_ii = 1.
Checks: the identity putting (w02 - w01 w12) x2 in the relation ideal of R_2; that
w02 - w01 w12 is nonzero in R_2 (specialisation x_i = 0 kills the relations); that both
degree-one faces Z[x] -> R_1 are coordinate changes of Z[x][w^{+-1}] (hence free); and that
the cosimplicial structure (x_i -> x_phi(i), w_ij -> w_phi(i)phi(j)) respects relations.
"""
import sympy as sp

x0, x1, x2, w01, w02, w12, w, x = sp.symbols('x0 x1 x2 w01 w02 w12 w x')

def report(name, ok):
    print(("ok   " if ok else "FAIL ") + name)

r01 = x0 - w01 * x1
r02 = x0 - w02 * x2
r12 = x1 - w12 * x2
target = (w02 - w01 * w12) * x2
combo = -r02 + r01 + w01 * r12
report("(w02 - w01 w12) x2 = -(x0-w02x2) + (x0-w01x1) + w01(x1-w12x2)",
       sp.expand(combo - target) == 0)
report("(w02 - w01 w12) x0 = w02 * [(w02 - w01 w12) x2] modulo r02",
       sp.expand((w02 - w01 * w12) * x0 - w02 * target - (w02 - w01 * w12) * r02) == 0)

# nonzero: the ring map R_2 -> Z[w01^+-, w02^+-, w12^+-], x_i -> 0, kills every relation
sub = {x0: 0, x1: 0, x2: 0}
report("specialisation x_i=0 kills r01, r02, r12",
       all(sp.expand(r.subs(sub)) == 0 for r in (r01, r02, r12)))
report("image of w02 - w01 w12 under it is nonzero Laurent polynomial",
       sp.expand(w02 - w01 * w12) != 0)

# R_1 = Z[x0, x1, w^{+-}]/(x0 - w x1) = Z[x1, w^{+-}].
# face A: x -> x1 : R_1 = Z[x][w^{+-}] free over Z[x] with basis w^k.
# face B: x -> x0 = w x1 : substitution y = w x1, x1 = y / w gives R_1 = Z[y][w^{+-}].
y = sp.symbols('y')
inv1 = sp.simplify((w * x1).subs(x1, y / w) - y) == 0
inv2 = sp.simplify((y / w).subs(y, w * x1) - x1) == 0
report("x1 <-> y = w x1 is an inverse pair of substitutions over Z[w^{+-}] (face B is free)",
       inv1 and inv2)

# cosimplicial functoriality on relations: for phi:[1]->[2] monotone, relation x_0 - w_01 x_1
# maps to x_phi0 - w_phi0phi1 x_phi1, which is a relation (or 0 if phi0=phi1).
X = {0: x0, 1: x1, 2: x2}
W = {(0, 1): w01, (0, 2): w02, (1, 2): w12}
ok = True
for a in range(3):
    for b in range(a, 3):
        img = X[a] - (1 if a == b else W[(a, b)]) * X[b]
        if a == b:
            ok &= sp.expand(img) == 0
        else:
            ok &= sp.expand(img - {(0, 1): r01, (0, 2): r02, (1, 2): r12}[(a, b)]) == 0
report("monotone maps [1]->[2] send the defining relation to a relation", ok)
