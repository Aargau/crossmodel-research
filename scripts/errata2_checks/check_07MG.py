"""Finite pieces of the objection to "ringed topoi" in Stacks 07MG / 07IE.

The structure morphism tau : (X/S)_CRIS -> Sh((Sch/S)_Zar) comes from the cocontinuous
functor (U,T,delta) -> U (07IE), so tau^{-1} O = (U,T,delta) -> Gamma(U, O_U) (Sites 00XO-type
lemma: g^{-1} = (u^p)^#; the presheaf is already a sheaf). A morphism of ringed topoi needs
ring maps Gamma(U,O_U) -> Gamma(T,O_T) on every object. Object used:
X = Spec F_p, S = Spec Z_(p), I = (p), (U,T,delta) = (Spec F_p, Spec Z/p^2, delta).
Checks:
 (a) no unital ring map F_p -> Z/p^2 (additive order of 1 differs);
 (b) the ideal p^2 Z_(p) is a sub-PD-ideal of (p) with its standard PD structure, so
     delta on (p)/(p^2) exists as the quotient PD structure, compatible with gamma
     (v_p(gamma_n(p^2 x)) = 2n - v_p(n!) >= 2 for n >= 1);
 (c) p is nilpotent on T = Spec Z/p^2 and U = V(p) in T.
Standard library only.
"""
ok_all = True


def report(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)


def vp_fact(n, p):
    v, q = 0, p
    while q <= n:
        v += n // q
        q *= p
    return v


for p in [2, 3, 5, 7, 11]:
    m = p * p
    # (a) an additive map F_p -> Z/m is determined by a = image of 1 with p*a = 0 mod m.
    allowed = [a for a in range(m) if (p * a) % m == 0]
    report(f"p={p}: no additive map F_p -> Z/{m} sends 1 to 1 (allowed images {allowed[:4]}...)",
           1 not in allowed)
    # (b) sub-PD ideal: gamma_n(p^2 x) = p^{2n} x^n / n!, valuation >= 2 for n = 1..200
    report(f"p={p}: p^2 Z_(p) stable under gamma_n, n=1..200",
           all(2 * n - vp_fact(n, p) >= 2 for n in range(1, 201)))
    # gamma on (p) itself is defined over Z_(p): v_p(p^n/n!) = n - v_p(n!) >= 1
    report(f"p={p}: standard PD structure on pZ_(p) exists (n - v_p(n!) >= 1, n=1..200)",
           all(n - vp_fact(n, p) >= 1 for n in range(1, 201)))
    # (c) p nilpotent in Z/p^2, and (Z/p^2)/(p) = F_p
    report(f"p={p}: p^2 = 0 in Z/{m}", (p * p) % m == 0)

print("ALL OK" if ok_all else "SOME FAIL")
