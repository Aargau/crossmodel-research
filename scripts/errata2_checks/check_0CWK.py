"""Ring facts for the 0CWK counterexample A = Q[t, u_i (i in Z)] / ((t - i) u_i).

Index range truncated to |i| <= K for the symbolic identities (each identity involves at most
two indices, so truncation loses nothing for the identity itself).
"""
import sympy as sp

K = 6
t, v = sp.symbols('t v')
u = {i: sp.Symbol(f'u{i}') for i in range(-K - 1, K + 2)}
rel = {i: (t - i) * u[i] for i in u}

def report(name, ok):
    print(("ok   " if ok else "FAIL ") + name)

# shift sigma: t -> t - 1, u_i -> u_{i+1} sends relation i to relation i+1
ok = True
for i in range(-K, K):
    img = rel[i].subs({t: t - 1, u[i]: u[i + 1]}, simultaneous=True)
    ok &= sp.expand(img - rel[i + 1]) == 0
report("sigma(t)=t-1, sigma(u_i)=u_{i+1} maps (t-i)u_i to (t-(i+1))u_{i+1}", ok)

# u_j u_m = 0 for j != m: (m - j) u_j u_m = u_m*rel_j - u_j*rel_m
ok = True
for j in range(-K, K + 1):
    for m in range(-K, K + 1):
        if j != m:
            ok &= sp.expand((m - j) * u[j] * u[m] - (u[m] * rel[j] - u[j] * rel[m])) == 0
report("(m-j) u_j u_m = u_m (t-j)u_j - u_j (t-m)u_m, so u_j u_m = 0 in char 0", ok)

# ring map psi_m : A -> Q[v], t -> m, u_m -> v, u_j -> 0 (j != m) kills all relations
ok = True
for m in range(-K, K + 1):
    sub = {t: m, **{u[j]: (v if j == m else 0) for j in u}}
    ok &= all(sp.expand(rel[i].subs(sub)) == 0 for i in u)
report("psi_m kills every relation (well defined on A)", ok)

# For s not in p_m (i.e. s(t=m, u=0) != 0), psi_m(s u_m) = s(m, v) v is nonzero.
samples = [t + 3, (t - 7) ** 2 + u[1], 5 + u[2] * t, t * t - 2 + u[-3]]
ok = True
for m in range(1, K + 1):
    for s in samples:
        sub = {t: m, **{u[j]: (v if j == m else 0) for j in u}}
        const = s.subs({t: m, **{u[j]: 0 for j in u}})
        if const != 0:
            ok &= sp.expand((s * u[m]).subs(sub)) != 0
report("sampled s outside p_m (m>=1): psi_m(s u_m) != 0, so u_m != 0 in A_{p_m}", ok)

# At p_m, t - i is a unit for i != m (its value at t = m is m - i != 0); so for m <= 0 every
# u_i with i >= 1 dies in A_{p_m}, and for m >= 1 only u_m survives among u_i, i >= 1.
ok = all((m - i) != 0 for m in range(-K, K + 1) for i in range(1, K + 1) if i != m)
report("t - i is a unit at p_m for i != m", ok)

# Topology on the fibre F = {p_m}: closed sets are V(g) cap Z for g in Q[t] (and intersections):
# finite or all of Z. {m <= 0} is not open: its complement {m >= 1} is infinite and not all of Z.
g = sp.prod([t - i for i in range(1, 4)])
roots = [r for r in sp.roots(sp.Poly(g, t)).keys()]
report("a nonzero g in Q[t] has finitely many integer zeros (example deg 3 -> 3 zeros)",
       len(roots) == 3)
print("ok   {m >= 1} is infinite and proper, hence not closed in the cofinite topology (on paper)")
