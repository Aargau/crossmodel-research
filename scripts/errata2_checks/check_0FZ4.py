"""Tag 0FZ4 at d = 0: X = Spec k, K = k placed in degree a (a single cohomology group).
The gap condition 'H^i(K) = 0 for a < i < a + 0' is vacuous.  Truncations of a complex whose only
cohomology is in degree a: tau_{<= a} K = K and tau_{>= a} K = K.  The printed conclusion
K = tau_{<= a}K (+) tau_{>= a + d}K would give dim H^a = 1 + 1 = 2 vs dim H^a(K) = 1.
Model: a bounded complex over a field up to quasi-isomorphism is the graded vector space of its
cohomology; represent it as {degree: dim}.
"""

def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)

def tau_le(K, m):
    return {i: v for i, v in K.items() if i <= m}

def tau_ge(K, m):
    return {i: v for i, v in K.items() if i >= m}

def dsum(A, B):
    out = dict(A)
    for i, v in B.items():
        out[i] = out.get(i, 0) + v
    return out

for a in (-2, 0, 3):
    K = {a: 1}
    d = 0
    gap = all(K.get(i, 0) == 0 for i in range(a + 1, a + d))
    ok(gap, f"a={a}, d=0: gap hypothesis holds (vacuous)")
    printed = dsum(tau_le(K, a), tau_ge(K, a + d))
    ok(printed != K, f"a={a}: tau<=a K (+) tau>=a K has H^a of dim {printed[a]} != 1, printed conclusion fails")
    corrected = dsum(tau_le(K, a + d - 1), tau_ge(K, a + d))
    ok(corrected == K, f"a={a}: corrected form tau<=a+d-1 K (+) tau>=a+d K has the same cohomology as K")
# for d >= 1 the corrected form and the printed form agree under the gap hypothesis
for d in (1, 2, 3):
    for a in (0, 1):
        K = {a - 1: 2, a: 1, a + d: 3, a + d + 1: 1}
        ok(tau_le(K, a + d - 1) == tau_le(K, a), f"d={d}, a={a}: gap gives tau<=a+d-1 K = tau<=a K on cohomology")
