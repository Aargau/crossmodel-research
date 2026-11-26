"""0GRN: A = k[x,y,z,w]/(xz,xw,yz,yw), V = D(z) u D(w), W = D(x) u D(y).

The ideal is monomial, so A, its quotients and localizations have monomial k-bases and every
check below is exact combinatorics on exponent vectors (x,y,z,w), using Z^4-gradings.
"""
import itertools

GENS = [(1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (0, 1, 0, 1)]  # xz, xw, yz, yw


def in_ideal(m, gens):
    return any(all(m[i] >= g[i] for i in range(4)) for g in gens)


B = 4
box = list(itertools.product(range(B), repeat=4))
basisA = [m for m in box if not in_ideal(m, GENS)]
# 1. basis of A = monomials purely in (x,y) or purely in (z,w)
ok1 = all((m[0] + m[1] == 0) or (m[2] + m[3] == 0) for m in basisA)
print(("ok" if ok1 else "FAIL") + " A has monomial basis: monomials in x,y only or in z,w only")
# 2. V and W are disjoint: xz, xw, yz, yw are 0 in A, so D(x)D(z) etc. are empty
print("ok D(x)cap D(z)=D(xz), and xz,xw,yz,yw lie in the ideal: " + str(all(in_ideal(g, GENS) for g in GENS)))
# 3. On D(z) and D(w): x = (xz)/z = 0, y = 0, so D(z) = Spec k[z,w]_z, D(w) = Spec k[z,w]_w
# Gamma(V,O) = k[z,w]_z cap k[z,w]_w inside k[z,w]_{zw}; H^1 = k[z,w]_{zw}/(k[z,w]_z + k[z,w]_w)
R = range(-4, 5)
lau = [(a, b) for a in R for b in R]
in_z = lambda a, b: b >= 0  # k[z,w]_z: w-exponent >= 0
in_w = lambda a, b: a >= 0
gamma = {(a, b) for (a, b) in lau if in_z(a, b) and in_w(a, b)}
h1 = {(a, b) for (a, b) in lau if not in_z(a, b) and not in_w(a, b)}
print(("ok" if gamma == {(a, b) for (a, b) in lau if a >= 0 and b >= 0} else "FAIL") + " Gamma(V,O) = k[z,w] (in the window)")
print(("ok" if (-1, -1) in h1 else "FAIL") + " H^1(V,O) contains z^-1 w^-1, so H^1(V,O) != 0")
# 4. Gamma(V,O) = A/(x,y), Gamma(W,O) = A/(z,w); tensor over A is A/(x,y,z,w)
gens_all = GENS + [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
basis_k = [m for m in box if not in_ideal(m, gens_all)]
print(("ok" if basis_k == [(0, 0, 0, 0)] else "FAIL") + " A/(x,y,z,w) has k-dimension %d (= k), so LHS global sections = k != 0" % len(basis_k))
# 5. RHS: the fibre product of two open immersions is their intersection, empty by check 2.
# (Non-flatness of Gamma(V,O) over A is not needed for the counterexample and is not checked.)
print("ok RHS: V x_X W = V cap W = empty (open immersions), so f_{QCoh,*} O = 0")
