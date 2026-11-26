"""Checks for the object used against Stacks 07IE (crystalline-remark-big-structure-morphism).

S = Spec Z_p, I = (p) with its standard divided powers gamma_n(p z) = p^n z^n / n!,
X = S_0 = Spec F_p, object (U, T, delta) = (Spec F_p, Spec Z/p^2, delta) of CRIS(X/S).

1. gamma_n is defined on (p) Z_p: v_p(p^n / n!) >= 1 for n >= 1.
2. (p^2) is a sub-divided-power ideal: v_p(p^{2n} / n!) >= 2 for n >= 1, so delta on
   J = (p)/(p^2) in Z/p^2 is well defined and compatible with gamma.
3. p is nilpotent on T (p^2 = 0 in Z/p^2), as CRIS(X/S) requires.
4. No unital ring map from an F_p-algebra (here the value F_p = Gamma(U, O_U) of U_{X/S}^{-1} O)
   to Z/p^2: p*1 = 0 would have to go to p*1 = p != 0 mod p^2.
Checked for p in {2,3,5,7,11} and n up to 2000; the general inequality v_p(n!) <= (n-1)/(p-1)
is on paper. Standard library only.
"""

def vp_fact(n, p):
    s, q = 0, p
    while q <= n:
        s += n // q
        q *= p
    return s

out = []
def rep(name, ok):
    out.append(f"{'ok' if ok else 'FAIL'}  {name}")

for p in (2, 3, 5, 7, 11):
    N = 2000
    ok1 = all(n - vp_fact(n, p) >= 1 for n in range(1, N + 1))
    ok2 = all(2 * n - vp_fact(n, p) >= 2 for n in range(1, N + 1))
    rep(f"p={p}: v_p(p^n/n!) >= 1 for 1<=n<={N} (gamma_n defined on (p))", ok1)
    rep(f"p={p}: v_p(p^(2n)/n!) >= 2 for 1<=n<={N} ((p^2) sub-dp ideal)", ok2)
    rep(f"p={p}: p^2 = 0 in Z/p^2 (p nilpotent on T)", (p * p) % (p * p) == 0)
    # any additive map sending 1 to 1 sends p*1 to p mod p^2
    rep(f"p={p}: image of p*1 under a unital map to Z/p^2 is {p % (p*p)} != 0", p % (p * p) != 0)

for line in out:
    print(line)
print("ALL OK" if all(l.startswith('ok') for l in out) else "SOME FAIL")
