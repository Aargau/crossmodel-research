"""Checks for 0AIU, the finite algebra of the square-zero system (toy field F_2).

A_mu = F_2 + F_2^mu (square-zero extension), mu a finite set; generators e_i (i in mu),
e_i e_j = 0 for all i, j. T = Spec F_2[t]/(t^2).
Checked:
 (1) restriction A_nu -> A_mu (e_i -> e_i for i in mu, e_i -> 0 otherwise) is a ring map
     with kernel squaring to zero, so Spec A_mu -> Spec A_nu is a thickening;
 (2) Hom(A_mu, F_2[t]/t^2) has exactly 2^|mu| elements (brute force), so the colimit's
     T-points include, for each index i, the point s_i: e_i -> t, e_j -> 0;
 (3) the compatible coordinates phi_i (value of e_i, zero when i not in mu) separate the
     s_i: phi_i(s_j) = t if i == j else 0.
The cardinality step (|X(T)| >= |sigma| > number of arrows of the site >= number of
fppf-local lifts) is an argument, not checked here.
Standard library only.
"""
import itertools

def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)

# F_2[t]/t^2 elements: (a, b) = a + b t
D = [(a, b) for a in (0, 1) for b in (0, 1)]
def dmul(u, v):
    return ((u[0] * v[0]) % 2, (u[0] * v[1] + u[1] * v[0]) % 2)
def dadd(u, v):
    return ((u[0] + v[0]) % 2, (u[1] + v[1]) % 2)

# A_mu elements: (c, vec) with c in F_2, vec in F_2^mu
def amul(u, v):
    c = (u[0] * v[0]) % 2
    vec = tuple((u[0] * y + v[0] * x) % 2 for x, y in zip(u[1], v[1]))
    return (c, vec)
def aadd(u, v):
    return ((u[0] + v[0]) % 2, tuple((x + y) % 2 for x, y in zip(u[1], v[1])))
def elems(k):
    return [(c, vec) for c in (0, 1) for vec in itertools.product((0, 1), repeat=k)]

# (1) restriction from nu = {0..k-1} to mu = {0..j-1}
for k in range(1, 4):
    for j in range(0, k + 1):
        res = lambda u: (u[0], u[1][:j])
        hom = all(res(amul(u, v)) == amul(res(u), res(v)) and res(aadd(u, v)) == aadd(res(u), res(v))
                  for u in elems(k) for v in elems(k)) and res((1, (0,) * k)) == (1, (0,) * j)
        ker = [u for u in elems(k) if res(u) == (0, (0,) * j)]
        sqz = all(amul(u, v) == (0, (0,) * k) for u in ker for v in ker)
        surj = set(res(u) for u in elems(k)) == set(elems(j))
        ok(f"restriction A_{k} -> A_{j}: surjective ring map, kernel squares to zero", hom and sqz and surj)

# (2) count ring homs A_mu -> F_2[t]/t^2: determined by images of the e_i
for k in range(0, 5):
    count = 0
    for imgs in itertools.product(D, repeat=k):
        # e_i e_j = 0 must map to 0 (all i, j, including i = j)
        if all(dmul(imgs[i], imgs[j]) == (0, 0) for i in range(k) for j in range(k)):
            count += 1
    ok(f"|Hom(A_{k}, F_2[t]/t^2)| = {count} = 2^{k}", count == 2 ** k)

# (3) coordinates separate the points s_i inside A_mu for mu = {0..k-1}
for k in range(1, 6):
    pts = []
    for i in range(k):
        pts.append(tuple((0, 1) if j == i else (0, 0) for j in range(k)))   # images of e_0..e_{k-1}
    sep = all((pts[j][i] == (0, 1)) == (i == j) for i in range(k) for j in range(k))
    ok(f"k={k}: phi_i(s_j) = t iff i == j, so the {k} points s_i are pairwise distinct", sep and len(set(pts)) == k)
