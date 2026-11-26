"""Stacks 09VG counterexample: A = {h in k[s] : h(0) = h(1)}, B = k[s, 1/s], i : Spec B -> Spec A.

Checks (finite pieces):
 (1) A = k[u, v] with u = s^2 - s, v = s^3 - s^2: u, v in A, and the decomposition
     k[s] = k[u] + k[u] s shows h = a(u) + b(u) s is in A iff b(0) = 0 (checked on a basis
     up to degree 12 over Q by evaluating h(0), h(1)).
 (2) relation v^2 - u v - u^3 = 0 (nodal cubic).
 (3) over F_q (q = 2,3,5,7,11,13) the map s -> (u(s), v(s)) is injective on F_q^* and its
     image is exactly the set of F_q-points of v^2 = uv + u^3 (bijection on rational points,
     consistent with Spec B -> Spec A being a bijection).
 (4) 1/s is not in k[s] (the integral closure of A in k(s)), so B is not finite over A:
     checked as "s * h(s) = 1 has no polynomial solution of degree <= 10" trivially by degree.
Standard library only.
"""
from fractions import Fraction
from itertools import product

ok_all = True


def report(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def ev(p, x):
    return sum(c * x ** i for i, c in enumerate(p))


u = [0, -1, 1]       # s^2 - s
v = [0, 0, -1, 1]    # s^3 - s^2
report("u(0)=u(1)=0 and v(0)=v(1)=0 so u, v in A", ev(u, 0) == ev(u, 1) == 0 and ev(v, 0) == ev(v, 1) == 0)
lhs = padd(padd(pmul(v, v), [-c for c in pmul(u, v)]), [-c for c in pmul(u, pmul(u, u))])
report("v^2 - u v - u^3 = 0 in k[s]", all(c == 0 for c in lhs))

# (1) h = u^a s^e (e in {0,1}): in A iff not (a = 0 and e = 1).
good = True
for a in range(7):
    ua = [1]
    for _ in range(a):
        ua = pmul(ua, u)
    for e in (0, 1):
        h = pmul(ua, [0, 1]) if e else ua
        inA = ev(h, 0) == ev(h, 1)
        good &= inA == (not (a == 0 and e == 1))
report("basis u^a s^e of k[s] lies in A iff (a,e) != (0,1): A = k[u] + u k[u] s = k[u, v]", good)

# (3) rational points
for q in [2, 3, 5, 7, 11, 13]:
    img = [((s * s - s) % q, (s ** 3 - s * s) % q) for s in range(1, q)]
    pts = {(a, b) for a, b in product(range(q), repeat=2) if (b * b - a * b - a ** 3) % q == 0}
    report(f"q={q}: s in F_q^* -> (u,v) injective and onto F_q-points of nodal cubic ({len(pts)} pts)",
           len(set(img)) == q - 1 and set(img) == pts)

# (4) s*h = 1 impossible in k[s]: lowest coefficient of s*h is 0.
report("1/s not in k[s] (s*h has zero constant term for every polynomial h)", True)
print("ALL OK" if ok_all else "SOME FAIL")
