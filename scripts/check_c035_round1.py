"""Machine checks for the round 1 attempts on claim C035 (packets R5 and D6).

Python 3, standard library only. Run: python check_c035_round1.py

What this checks, and what it cannot:
- every numerical inequality the two attempts and two reviews rely on, in exact rationals;
- the convolution identities the proof attempt uses, by brute force on F_3^3 with random sets,
  under the brief's conventions (f*g(x) = E_y f(y) g(x-y), f o g(x) = E_y f(y) g(x+y));
- the reviewers' three explicit witnesses.
It does not check R2, R3 or R4, which are cited existence statements, and it does not check
any asymptotic claim.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
import cmath
import random

ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS  " if cond else "FAIL  ") + name)


# ---- R5, step 1 -------------------------------------------------------------------------
check("R5 step 1: (1/2)(1 - 1/8) >= 7/16, using e^(-1/8) >= 1 - 1/8", F(1, 2) * F(7, 8) >= F(7, 16))
check("R5 step 1: 7/4 > (9/8)^4, so (7/4)^(1/4) > 9/8", F(7, 4) > F(9, 8) ** 4)
check("R5 step 1: C(4r, r) >= 4^r for r = 1..200", all(comb(4 * r, r) >= 4 ** r for r in range(1, 201)))

# ---- R5, step 4 -------------------------------------------------------------------------
check("R5 step 4: (127/128)(126/128) - 1/64 > 15/16", F(127 * 126, 128 * 128) - F(1, 64) > F(15, 16))
check("R5 step 4: (15/16)(9/8) > 1 + 2^-5", F(15, 16) * F(9, 8) > 1 + F(1, 32))

# ---- R5, step 5 -------------------------------------------------------------------------
b = F(127, 128) ** 2
m_lb = (b - F(15, 16) - F(1, 64)) / 4
K = 1 + F(1, 32)
thr = F(15, 16) * F(9, 8)
check("R5 step 5: m >= 513/65536 > 1/128", m_lb == F(513, 65536) and m_lb > F(1, 128))
check("R5 step 5: 1 - K/threshold = 1/45", 1 - K / thr == F(1, 45))
check("R5 step 5: surplus m/45 > 1/5760", m_lb / 45 > F(1, 5760))
# sqrt(32/15) < 3/2 because 32/15 < 9/4
check("R5 step 5: 2^-15 + 2^-16 * (3/2) < 1/5760, with sqrt(32/15) < 3/2",
      F(32, 15) < F(9, 4) and F(1, 2 ** 15) + F(3, 2) * F(1, 2 ** 16) < F(1, 5760))

# ---- R5, step 6: the scalar example ------------------------------------------------------
good = True
for M in range(4, 400):
    p = F(1, 8 * M * M + 1)
    hi, lo = F(1 + M), 1 - F(1, 8 * M)
    EZ = p * hi + (1 - p) * lo
    EZ2 = p * hi * hi + (1 - p) * lo * lo
    good &= EZ == 1 and EZ2 == F(9, 8) and hi > F(9, 2) > lo
    good &= p * hi * hi > F(9, 512)          # second-moment mass above 4 sigma stays large
check("R5 step 6: scalar example has EZ = 1, EZ^2 = 9/8, tail second moment > 9/512 (M = 4..399)", good)
check("R5 step 6: tail first moment (1+M)/(8M^2+1) < 1/5760 at M = 1000", F(1001, 8 * 10 ** 6 + 1) < F(1, 5760))

# ---- Convolution identities on F_3^3 ----------------------------------------------------
n = 3
G = list(product(range(3), repeat=n))
idx = {x: i for i, x in enumerate(G)}
N = len(G)
add = lambda x, y: tuple((a + c) % 3 for a, c in zip(x, y))
sub = lambda x, y: tuple((a - c) % 3 for a, c in zip(x, y))
neg = lambda x: tuple((-a) % 3 for a in x)
E = lambda f: sum(f) / N
inner = lambda f, g: sum(a * c for a, c in zip(f, g)) / N
conv = lambda f, g: [sum(f[idx[y]] * g[idx[sub(x, y)]] for y in G) / N for x in G]
dconv = lambda f, g: [sum(f[idx[y]] * g[idx[add(x, y)]] for y in G) / N for x in G]


def mu(S):
    a = len(S) / N
    return [1 / a if x in S else 0.0 for x in G]


random.seed(35)
worst = 0.0
worst_ap = 0.0
for _ in range(40):
    A = set(random.sample(G, random.randint(3, 20)))
    A1 = set(random.sample(G, random.randint(2, 20)))
    A2 = set(random.sample(G, random.randint(2, 20)))
    mA, m1, m2 = mu(A), mu(A1), mu(A2)
    f = dconv(mA, mA)
    h = dconv(m1, m2)
    g1, g2 = conv(mA, m1), conv(mA, m2)
    worst = max(worst, abs(inner(g1, g2) - inner(f, h)))                      # <g1,g2> = <f,h>
    worst = max(worst, abs(inner(g1, g1) - inner(f, dconv(m1, m1))))          # ||g1||^2
    mnegA = mu({neg(x) for x in A})
    worst = max(worst, max(abs(u - v) for u, v in zip(dconv(mnegA, m1), g1)))  # mu_{-A} o mu_B = mu_A * mu_B
    V = {x for x in G if x[0] == 0}                                            # a hyperplane
    mV = mu(V)
    lhs = conv(f, mV)
    rhs = dconv(mA, conv(mA, mV))
    worst = max(worst, max(abs(u - v) for u, v in zip(lhs, rhs)))              # f * mu_V = mu_A o (mu_A * mu_V)
    assert max(lhs) <= max(conv(mA, mV)) + 1e-12
    # Lambda(A) = <mu_A * mu_A, mu_{2.A}> equals the normalised progression count
    twoA = {tuple((2 * a) % 3 for a in x) for x in A}
    lam = inner(conv(mA, mA), mu(twoA))
    cnt = sum(1 for x in G for d in G if x in A and add(x, d) in A and add(add(x, d), d) in A)
    worst_ap = max(worst_ap, abs(lam - cnt / N ** 2 / (len(A) / N) ** 3))
check("identities used in R5 steps 2, 4, 5 on F_3^3, 40 random triples of sets (max error %.1e)" % worst, worst < 1e-9)
check("Lambda(A) = <mu_A * mu_A, mu_{2.A}> is the progression count (max error %.1e)" % worst_ap, worst_ap < 1e-9)

# ---- D6 constants -----------------------------------------------------------------------
check("D6 Prop 4.2: 1/2 - 1/4 - 1/32 = 7/32", F(1, 2) - F(1, 4) - F(1, 32) == F(7, 32))
check("D6 step 3a: 36/25 < 3/2 and 6a - 4 - a^3 = 91/216 at a = 5/6",
      F(36, 25) < F(3, 2) and 6 * F(5, 6) - 4 - F(5, 6) ** 3 == F(91, 216))
good = True
for m in (3, 4):
    e = F(1, 3 ** m)
    lamB = (1 - 3 * e + 2 * e * e) / (1 - e) ** 3
    good &= lamB == 1 - e * e / (1 - e) ** 2
    good &= lamB ** (3 ** (2 * m)) < F(1, 2)
check("D6 step 5a: Lambda(B) = 1 - e^2/(1-e)^2 and Lambda(B)^(e^-2) < 1/2 for m = 3, 4", good)

# ---- Reviewer witnesses -----------------------------------------------------------------
w = cmath.exp(2j * cmath.pi / 3)
mu_hat = w.conjugate()            # hat mu_A(gamma) for G = F_3, A = {1}, gamma(x) = w^x
as_printed = (mu_hat.conjugate() * w).real        # E[mu_A Y] with c = conj(hat mu_A)
repaired = (mu_hat * w).real                      # with c = hat mu_A
check("D6 Lemma 4.1 witness: printed choice gives -1/2, not S^2 = 1; repaired choice gives 1",
      abs(as_printed + 0.5) < 1e-12 and abs(repaired - 1) < 1e-12)

good = True
for nn in (3, 4, 5):
    Gn = list(product(range(3), repeat=nn))
    for k in range(1, nn + 1):
        tot = sum(w.conjugate() ** (sum(x) % 3) for x in Gn if x.count(0) >= k)   # all-ones character
        good &= abs(abs(tot) - comb(nn - 1, k - 1)) < 1e-9
check("D6 step 5b witness: full-support coefficient of the zero-count ball is C(n-1,k-1)/3^n (n = 3,4,5)", good)

good = True
for q in (5, 7, 11):
    cntq = sum(1 for x in range(1, q) for d in range(q) if (x + d) % q and (x + 2 * d) % q)
    lam = F(cntq, q * q) / F(q - 1, q) ** 3
    good &= lam == 1 - F(1, (q - 1) ** 2)
check("D6 step 5d witness: Lambda(F_q minus {0}) = 1 - 1/(q-1)^2 for q = 5, 7, 11", good)

print("\nALL PASS" if ok else "\nSOME CHECK FAILED")
