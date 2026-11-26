"""Checks for the 0CNX counterexample (R = prod_n Z, f = (2,2,...), U = D(f) u U_n D(e_n)).

Elements of R are modelled by their first L coordinates. This is a sanity check of the
finite arithmetic; the real argument (coordinate n > N) is one line and is in the record.
"""
import random
from fractions import Fraction

L = 40
random.seed(0)

def v2(z):
    if z == 0:
        return 10**9
    c = 0
    while z % 2 == 0:
        z //= 2
        c += 1
    return c

def report(name, ok):
    print(("ok   " if ok else "FAIL ") + name)

# 1. D(e_m) and D(e_n) disjoint for m != n: e_m e_n = 0.
e = lambda m: [1 if i == m else 0 for i in range(L)]
report("e_m * e_n = 0 for m != n (D(e_m) disjoint from D(e_n))",
       all(all(a * b == 0 for a, b in zip(e(m), e(n))) for m in range(8) for n in range(8) if m != n))

# 2. D(e_m) not inside D(f): the prime p_m = {x : x_m in 2Z} contains f but not e_m.
report("f=(2,2,..) lies in p_m={x: x_m even} while e_m does not (point of D(e_m) outside D(f))",
       all((2 % 2 == 0) and (e(m)[m] % 2 == 1) for m in range(L)))

# 3. Gluing of I: on D(f e_n) = Spec Z[1/2], 2^n Z[1/2] = Z[1/2] since 2^n is a unit there.
report("2^n is a unit in Z[1/2] (I consistent on D(f e_n))",
       all(Fraction(1, 2**n) * 2**n == 1 for n in range(L)))

# 4. Global sections of I restricted to D(f): coordinates a_n in 2^n Z.
#    Any R_f-combination sum (r_i / 2^N) s_i with s_i in prod 2^n Z has n-th coordinate
#    in 2^(n-N) Z; so for n > N it is not 1.  Random sample of combinations:
bad = 0
for trial in range(2000):
    N = random.randint(0, 10)
    k = random.randint(1, 4)
    coords = [0] * L
    for _ in range(k):
        r = [random.randint(-50, 50) for _ in range(L)]
        s = [random.randint(-50, 50) * 2**n for n in range(L)]
        coords = [c + a * b for c, a, b in zip(coords, r, s)]
    # element = coords / 2^N ; check it differs from 1 at some coordinate n > N
    if not any(Fraction(coords[n], 2**N) != 1 for n in range(N + 1, L)):
        bad += 1
    if not all(v2(coords[n]) >= n for n in range(L)):
        bad += 1
report("sampled R_f-combinations of Gamma(U,I) have n-th coord in 2^(n-N)Z, never equal 1", bad == 0)

# 5. The exact statement used: 2^N = sum r_i s_i is impossible, because coordinate n = N+1
#    would need v2(2^N) = N >= N+1.
report("v2(2^N) = N < N+1 for N in 0..60 (so 1 is not in the generated submodule)",
       all(v2(2**N) == N < N + 1 for N in range(61)))
