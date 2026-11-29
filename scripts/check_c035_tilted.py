"""Tilted product functions on F_3^m: the lower bound on the exponent in C035.

Standard library only. Run: python3 check_c035_tilted.py

w is the function on F_3 with w(0) = 1 + 6 delta, w(1) = w(2) = 1 - 3 delta (mean 1), and
F(x) = prod_i w(x_i) on F_3^m. See the section "Lower bound on the exponent" in claims/C035.md.

  1. One coordinate, exact: Lambda(w) = 1 + 54 delta^3, and the weights 3 + 54 delta^2 and
     3 - 27 delta^2 that give the law of one point of a progression drawn with weight
     w(x) w(x+d) w(x+2d).
  2. Every subspace V of F_3^4, exact: the largest average of F over a coset of V is at most
     (1 + 6 delta)^codim(V).
  3. If max F <= 1/alpha is imposed on the product itself, the largest codimension the family
     can force for a 33/32 increment, as a multiple of sqrt(L).
  4. Truncation. T = {F <= exp(tau)}, F' = F 1_T / P(T), where P has density F. With
     delta = c/L and m = L^3, for L = 100 and L = 1000:
       P(T), max F' against 1/alpha, a lower bound on Lambda(F'), and the largest d for which
       (1 + 6 delta)^d / P(T) < 33/32, so that no subspace of codimension <= d carries a
       33/32 increment of F'.
     Binomial tails are summed exactly in floating point from log-gamma.
"""
import math
from fractions import Fraction
from itertools import product


def one_coordinate():
    ok = True
    for delta in (Fraction(1, 20), Fraction(1, 7), Fraction(1, 400)):
        w = [1 + 6 * delta, 1 - 3 * delta, 1 - 3 * delta]
        lam = sum(w[a] * w[(a + e) % 3] * w[(a + 2 * e) % 3]
                  for a in range(3) for e in range(3)) / 9
        s0 = sum(w[e % 3] * w[(2 * e) % 3] for e in range(3))
        s1 = sum(w[(1 + e) % 3] * w[(1 + 2 * e) % 3] for e in range(3))
        ok &= lam == 1 + 54 * delta ** 3
        ok &= s0 == 3 + 54 * delta ** 2 and s1 == 3 - 27 * delta ** 2
        ok &= sum(w) == 3
    print(f"[1] one coordinate: Lambda = 1 + 54 delta^3, weights 3 + 54 delta^2 and "
          f"3 - 27 delta^2: {'PASS' if ok else 'FAIL'}")
    return ok


def all_subspaces(m):
    pts = list(product(range(3), repeat=m))
    zero = tuple([0] * m)

    def add(u, v):
        return tuple((a + b) % 3 for a, b in zip(u, v))

    seen = {frozenset([zero])}
    frontier = [frozenset([zero])]
    while frontier:
        nxt = []
        for S in frontier:
            for v in pts:
                if v in S:
                    continue
                v2 = add(v, v)
                T = frozenset(S | {add(s, v) for s in S} | {add(s, v2) for s in S})
                if T not in seen:
                    seen.add(T)
                    nxt.append(T)
        frontier = nxt
    return pts, seen, add


def subspace_bound():
    m = 4
    delta = Fraction(1, 20)
    w = [1 + 6 * delta, 1 - 3 * delta, 1 - 3 * delta]
    pts, subs, add = all_subspaces(m)
    F = {}
    for x in pts:
        v = Fraction(1)
        for a in x:
            v *= w[a]
        F[x] = v
    ok = True
    worst = {}
    for V in subs:
        codim = m - round(math.log(len(V), 3))
        best = max(sum(F[add(x, v)] for v in V) / len(V) for x in pts)
        ok &= best <= (1 + 6 * delta) ** codim
        worst[codim] = max(worst.get(codim, Fraction(0)), best)
    line = ", ".join(f"codim {k}: {float(worst[k]):.4f} <= {float((1 + 6 * delta) ** k):.4f}"
                     for k in sorted(worst))
    print(f"[2] all {len(subs)} subspaces of F_3^4, delta = 1/20: {line}: "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


def direct_bound():
    print("[3] max F <= 1/alpha imposed on the product itself:")
    for L in (1e4, 1e6, 1e8):
        # smallest delta with ln(1+6 delta)/ln(1+54 delta^3) <= (L - ln 2)/ln(3/2)
        lo, hi = 1e-9, 0.3
        for _ in range(200):
            mid = (lo + hi) / 2
            if math.log1p(6 * mid) / math.log1p(54 * mid ** 3) <= (L - math.log(2)) / math.log(1.5):
                hi = mid
            else:
                lo = mid
        d = math.log(33 / 32) / math.log1p(6 * hi)
        print(f"    L = {L:.0e}: smallest delta {hi:.3e}, codimension forced {d:.2f} "
              f"= {d / math.sqrt(L):.4f} sqrt(L)")
    return True


def log_binom_pmf(m, k, p):
    return (math.lgamma(m + 1) - math.lgamma(k + 1) - math.lgamma(m - k + 1)
            + k * math.log(p) + (m - k) * math.log1p(-p))


def upper_tail(m, kmax, p):
    """P(Bin(m, p) > kmax), summed until the terms are negligible."""
    sd = math.sqrt(m * p * (1 - p))
    total = 0.0
    k = kmax + 1
    stop = min(m, int(m * p + 80 * sd) + 1)
    while k <= stop:
        total += math.exp(log_binom_pmf(m, k, p))
        k += 1
    return total


def truncation():
    ok = True
    c = 0.25
    print(f"[4] truncation, delta = c/L with c = {c}, m = L^3:")
    for L in (100, 1000):
        m = L ** 3
        delta = c / L
        a1 = math.log1p(6 * delta)
        a0 = math.log1p(-3 * delta)
        log_lam0 = m * math.log1p(54 * delta ** 3)
        tau = L - math.log(2) - 0.01            # exp(tau) = exp(-0.01)/alpha, alpha = 2 e^(-L)
        kmax = math.floor((tau - m * a0) / (a1 - a0))
        pP = (1 + 6 * delta) / 3
        pQ = (1 + 6 * delta) * (3 + 54 * delta ** 2) / (9 * (1 + 54 * delta ** 3))
        outP = upper_tail(m, kmax, pP)
        outQ = upper_tail(m, kmax, pQ)
        PT = 1 - outP
        sup_ok = PT >= math.exp(-0.01)          # then max F' = exp(tau)/P(T) <= 1/alpha
        lam_lower = math.exp(log_lam0) * (1 - 3 * outQ)
        d = 0
        while (d + 1) * a1 - math.log(PT) < math.log(33 / 32):
            d += 1
        mean_logF = m * (pP * a1 + (1 - pP) * a0)
        print(f"    L = {L}: m = {m}, delta = {delta:.2e}, log max F = {m * a1:.1f} against "
              f"log(1/alpha) = {L - math.log(2):.1f}")
        print(f"      mean of log F under P = {mean_logF:.2f} = {mean_logF / L:.4f} L; "
              f"P(T^c) = {outP:.3e}, Q-marginal of T^c = {outQ:.3e}")
        print(f"      max F' <= 1/alpha: {sup_ok};  Lambda(F) = {math.exp(log_lam0):.4f}, "
              f"Lambda(F') >= {lam_lower:.4f};  no 33/32 increment at codimension <= {d} "
              f"= {d / L:.4f} L")
        ok &= sup_ok and lam_lower > 1.5 and d >= 1
    return ok


def main():
    ok = one_coordinate()
    ok &= subspace_bound()
    ok &= direct_bound()
    ok &= truncation()
    print("RESULT:", "ALL PASS" if ok else "SOME FAIL")


if __name__ == "__main__":
    main()
