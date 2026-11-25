"""Stacks 0EH0 with A = B = N = Z, I = (2), M = Z[1/3] (flat over Z, not finite).
Printed hypotheses (with A = B, 'A-modules' = 'B-modules') hold; conclusion compared in degree i = 0.
Run: python -I -X utf8 check_0EH0.py"""
from math import gcd
out = []
def chk(name, c):
    out.append(f"{'ok  ' if c else 'FAIL'} {name}")

# M_n = Z[1/3] / 2^n Z[1/3] = (Z/2^n)[1/3] = Z/2^n because 3 is a unit mod 2^n.
chk("3 is a unit mod 2^n for n = 1..30 (so M_n = Z/2^n)", all(gcd(3, 2**n) == 1 for n in range(1, 31)))
chk("3 has an explicit inverse mod 2^n (n = 1..30)", all((3 * pow(3, -1, 2**n)) % 2**n == 1 for n in range(1, 31)))

# Hom_Z(Z[1/3], Z) = 0: f(1) = 3^k f(1/3^k) for all k, so f(1) is divisible by every 3^k, f(1)=0,
# and then f(a/3^k) = 0 since 3^k f(a/3^k) = a f(1) = 0 in the torsion-free Z.
def only_zero_divisible(bound=10**6, kmax=20):
    # (an earlier version stepped over 0 and was an invalid check; this one covers every integer in range)
    return [v for v in range(-bound, bound + 1) if all(v % 3**k == 0 for k in range(kmax))] == [0]
chk("the only integer in [-10^6, 10^6] divisible by 3^k for all k < 20 is 0 (illustrates Hom(Z[1/3], Z) = 0; the proof is the docstring argument)", only_zero_divisible())

# RHS in degree 0: Hom_{Z/2^n}(Z/2^n, Z/2^n) = Z/2^n, transition maps reduction mod 2^n: surjective, so
# lim = Z_2 != 0. LHS: lim of 0/2^n 0 = 0.
chk("transition Z/2^{n+1} -> Z/2^n is surjective (n = 1..20)", all({x % 2**n for x in range(2**(n + 1))} == set(range(2**n)) for n in range(1, 21)))
chk("compatible element 1 = (1 mod 2^n)_n is nonzero in lim, so RHS != 0 = LHS", all(1 % 2**n == 1 for n in range(1, 21)))
for l in out:
    print(l)
