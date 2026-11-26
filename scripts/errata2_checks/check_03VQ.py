"""Arithmetic of the bound in Stacks 03VQ.

Given a = qu in Z, the congruences q^n - a^n == sum_{d|n} d #S_d mod m for all m
prime to q force the integer identity q^n - a^n = N_n := sum_{d|n} d #S_d
(infinitely many moduli). So a is admissible (as far as this argument goes) iff
the Moebius-inverted values d #S_d = sum_{e|d} mu(d/e) (q^e - a^e) are
nonnegative and divisible by d for every d. We test d <= DMAX.
Standard library only.
"""

DMAX = 40
QMAX = 12


def mobius(n):
    res, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            res = -res
        p += 1
    if m > 1:
        res = -res
    return res


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def counts(q, a, dmax=DMAX):
    """Return list of #S_d for d=1..dmax, or None if some is negative/non-integral."""
    out = []
    for d in range(1, dmax + 1):
        v = sum(mobius(d // e) * (q ** e - a ** e) for e in divisors(d))
        if v < 0 or v % d:
            return None
        out.append(v // d)
    return out


ok_all = True


def report(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)


for q in range(1, QMAX + 1):
    admissible = [a for a in range(-3 * q - 3, 3 * q + 4) if counts(q, a) is not None]
    expected = list(range(-q + 1, q + 1))
    report("q=%d: admissible a (d<=%d) = %s ; expected -q < a <= q" %
           (q, DMAX, admissible if len(admissible) < 8 else "%d..%d" % (admissible[0], admissible[-1])),
           admissible == expected)

for q in range(1, QMAX + 1):
    c = counts(q, q)
    report("q=%d: a=q gives all #S_d = 0" % q, c is not None and all(x == 0 for x in c))
    c1 = counts(q, 1)
    report("q=%d: a=1 gives #S_1=q-1 and #S_2=((q^2-1)-(q-1))/2" % q,
           c1 is not None and c1[0] == q - 1 and 2 * c1[1] == (q * q - 1) - (q - 1))
    # a = -q excluded already at d=2: d#S_2 = (q^2-q^2) - (q-(-q)) = -2q < 0
    v2 = (q ** 2 - q ** 2) - (q + q)
    report("q=%d: a=-q gives 2#S_2 = %d < 0" % (q, v2), v2 < 0)

# q = 1: the printed |a| < q would force a = 0, but a = qu = u is a unit of
# Zhat, and 0 is not; with a in {-1, 1} and a = -1 excluded, a = 1 = q.
report("q=1: admissible set is {1}... restricted to units of Zhat {+-1}: %s" %
       [a for a in (-1, 1) if counts(1, a) is not None],
       [a for a in (-1, 1) if counts(1, a) is not None] == [1])

print("ALL OK" if ok_all else "SOME CHECK FAILED")
