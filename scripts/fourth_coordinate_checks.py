"""Finite tests for the fourth-coordinate referee packet (four-colored 4-APs over F_5).

None of this proves the asymptotic claim.  Each block tests one finite ingredient.

  [P] runs the packet's own Python block unchanged (extracted from the packet file).
  [N] independent numerics: theta, Gamma_{5,3}, the orbit masses, the digit law nu, the fourth-label
      law eta, the entropies, and a check that the symmetric law is the maximum-entropy law for its
      marginals (iterative proportional fitting from the uniform law on the 15 triples).
  [T] toy pipeline at n = 12 with P uniform on the six permutations of (3,1,0).  This type has
      mixed-type edges (U is strictly larger than V).  For random hashes it builds the surviving
      edges, applies the packet's deletion rule, and checks by brute force that the retained rows are
      an induced matching for 4-APs in F_5^12.  Two ablations show what each rule does.
  [G] outside the packet: the same entropy comparison at p = 7, 11, 13 and the rate comparison with
      the earlier norm-form bound sqrt(p * Gamma_{p,4}).

Usage: python fourth_coordinate_checks.py <packet.md> [--trials K]
"""
import itertools
import math
import re
import sys
import time
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction as F

import numpy as np

S5 = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]
ORBITS = [(4, 0, 0), (3, 1, 0), (2, 2, 0), (2, 1, 1)]


def entropy(dist):
    return -sum(float(x) * math.log2(float(x)) for x in dist if x > 0)


def law_from_orbit_masses(masses):
    law = {}
    for orbit, mass in zip(ORBITS, masses):
        perms = set(itertools.permutations(orbit))
        for t in perms:
            law[t] = mass / len(perms)
    return law


def marginals(law, p=5):
    nus = [[0] * p for _ in range(3)]
    for t, m in law.items():
        for j in range(3):
            nus[j][t[j]] += m
    return nus


def fourth_law(law, p=5, label=lambda a, b: (3 * a + b) % 5):
    eta = [0] * p
    for (a, b, c), m in law.items():
        eta[label(a, b)] += m
    return eta


def ipf_three(atoms, target, p, sweeps=20000, tol=1e-15):
    """Maximum-entropy law on the atoms with all three one-digit marginals equal to target."""
    idx = np.array(atoms).T
    w = np.full(len(atoms), 1.0 / len(atoms))
    tgt = np.array([float(x) for x in target])
    for _ in range(sweeps):
        err = 0.0
        for j in range(3):
            marg = np.bincount(idx[j], weights=w, minlength=p)
            err = max(err, float(np.abs(marg - tgt).max()))
            fac = np.divide(tgt, marg, out=np.zeros(p), where=marg > 0)
            w = w * fac[idx[j]]
        if err < tol:
            break
    return w, err


# ----------------------------------------------------------------------------------------------- [P]
def packet_block(path):
    text = open(path, encoding="utf-8").read()
    block = re.search(r"```python\n(.*?)```", text, re.S).group(1)
    exec(compile(block, "packet-block", "exec"), {"__name__": "packet_block"})


# ----------------------------------------------------------------------------------------------- [N]
def numerics():
    getcontext().prec = 40
    z = lambda t: sum(t ** i for i in range(5))
    crit = lambda t: 8 * t ** 4 + 5 * t ** 3 + 2 * t ** 2 - t - 4
    lo, hi = Decimal("0.7"), Decimal("0.71")
    for _ in range(130):
        mid = (lo + hi) / 2
        if crit(mid) > 0:
            hi = mid
        else:
            lo = mid
    theta = (lo + hi) / 2
    gamma = z(theta) * (theta.ln() * Decimal(-4) / 3).exp()
    nu = [theta ** i / z(theta) for i in range(5)]
    A, B = 3 * nu[4], 3 * nu[3]
    C = 3 * nu[0] - 2 * A - B
    D = 1 - A - B - C
    law = law_from_orbit_masses([A, B, C, D])
    margs = marginals(law)
    dev = max(abs(margs[j][i] - nu[i]) for j in range(3) for i in range(5))
    eta = fourth_law(law)
    h, s, s4 = entropy(law.values()), entropy(nu), entropy(eta)
    print(f"[N] theta = {theta:.15f}, Gamma_5,3 = {gamma:.15f}, 2^H(nu) = {2 ** s:.12f}")
    print(f"[N] orbit masses A,B,C,D* = {float(A):.6f}, {float(B):.6f}, {float(C):.6f}, {float(D):.6f}; "
          f"marginals of the symmetric law minus nu: max {float(dev):.1e}")
    print(f"[N] nu  = {[round(float(x), 6) for x in nu]}")
    print(f"[N] eta = {[round(float(x), 6) for x in eta]}, max = {float(max(eta)):.6f}")
    print(f"[N] h = H(P) = {h:.6f}, s = H(nu) = {s:.6f}, s4 = H(eta) = {s4:.6f}, margin s4 - s = {s4 - s:.6f} bits, "
          f"2^s4 = {2 ** s4:.6f} (log2 5 = {math.log2(5):.6f})")
    w, err = ipf_three(S5, nu, 5)
    gap = max(abs(w[i] - float(law[t])) for i, t in enumerate(S5))
    print(f"[N] max-entropy law with marginals (nu,nu,nu) by IPF: entropy {entropy(w):.9f} vs H(P) {h:.9f}; "
          f"max atom difference from P {gap:.1e} (IPF marginal error {err:.0e})")
    chk = law_from_orbit_masses([F(1, 4), F(3, 8), F(3, 16), F(3, 16)])
    cm, ce = marginals(chk), fourth_law(chk)
    assert cm[0] == cm[1] == cm[2]
    print(f"[N] rational checkpoint: nu = {[str(x) for x in cm[0]]}, eta = {[str(x) for x in ce]}, "
          f"2^H(nu) = {2 ** entropy(cm[0]):.10f}, H(eta) - H(nu) = {entropy(ce) - entropy(cm[0]):.6f} bits")


# ----------------------------------------------------------------------------------------------- [T]
def type_class(counts, n):
    items = sorted(counts.items())
    out = []

    def rec(i, free, word):
        d, m = items[i]
        if i == len(items) - 1:
            w = word.copy()
            w[free] = d
            out.append(w)
            return
        for pos in itertools.combinations(free, m):
            w = word.copy()
            w[list(pos)] = d
            rec(i + 1, [x for x in free if x not in pos], w)

    rec(0, list(range(n)), np.zeros(n, dtype=np.int8))
    return np.array(out, dtype=np.int8)


def stanley(limit):
    out = []
    for m in range(limit):
        x, ok = m, True
        while x:
            if x % 3 == 2:
                ok = False
                break
            x //= 3
        if ok:
            out.append(m)
    return out


def check_rows(a, b, c, pow5):
    """Brute-force check of the induced-matching property for rows (a, -b/2, c+1, 3a+b) in F_5^n."""
    r = a.shape[0]
    x = [a % 5, (2 * b) % 5, (c + 1) % 5, (3 * a + b) % 5]
    for k in range(3):
        assert ((x[k + 1] - x[k]) % 5 == (x[1] - x[0]) % 5).all(), "a designated row is not a progression"
    keys = [v.astype(np.int64) @ pow5 for v in x]
    dups = [r - len(set(k.tolist())) for k in keys]
    col2 = {int(k): i for i, k in enumerate(keys[2])}
    col3 = {}
    for i, k in enumerate(keys[3]):
        col3.setdefault(int(k), []).append(i)
    need2 = ((2 * x[1][None, :, :].astype(np.int64) - x[0][:, None, :]) % 5) @ pow5
    need3 = ((3 * x[1][None, :, :].astype(np.int64) - 2 * x[0][:, None, :]) % 5) @ pow5
    mixed3 = mixed4 = 0
    for i0 in range(r):
        for i1 in range(r):
            i2 = col2.get(int(need2[i0, i1]))
            if i2 is None:
                continue
            if not (i0 == i1 == i2):
                mixed3 += 1
            for i3 in col3.get(int(need3[i0, i1]), ()):
                if not (i0 == i1 == i2 == i3):
                    mixed4 += 1
    return dups, mixed3, mixed4


def toy(q, trials, rng):
    n = 12
    pow5 = 5 ** np.arange(n, dtype=np.int64)
    W = type_class({0: 4, 1: 4, 3: 4}, n)
    keys = W.astype(np.int64) @ pow5
    order = np.argsort(keys)
    sorted_keys = keys[order]
    vcodes = [a + 5 * b for a, b, c in set(itertools.permutations((3, 1, 0)))]

    def in_v(a, b):
        codes = a.astype(np.int16) + 5 * b
        return np.all([(codes == code).sum(axis=1) == n // 6 for code in vcodes], axis=0)

    # exact degree of one word, and exact fourth-word fibre of one fourth word
    a0 = W[0]
    c0 = (4 - a0[None, :] - W) % 5
    ok = np.isin(c0.astype(np.int64) @ pow5, sorted_keys)
    assert (a0[None, :].astype(np.int16) + W[ok] + c0[ok] == 4).all()
    deg_u, deg_v = int(ok.sum()), int(in_v(np.repeat(a0[None, :], ok.sum(), axis=0), W[ok]).sum())
    d0 = (3 * W[0] + W[np.flatnonzero(ok)[np.flatnonzero(in_v(np.repeat(a0[None, :], ok.sum(), axis=0), W[ok]))[0]]]) % 5
    bb = (d0[None, :] - 3 * W.astype(np.int16)) % 5
    cc = (4 - W - bb) % 5
    okb = np.isin(bb.astype(np.int64) @ pow5, sorted_keys) & np.isin(cc.astype(np.int64) @ pow5, sorted_keys)
    fibre_u = int(okb.sum())
    fibre_v = int(in_v(W[okb], bb[okb]).sum())
    size_v = math.factorial(12) // 2 ** 6
    size_eta = math.factorial(12) // (2 * 24 * 24 * 2)
    print(f"[T] n=12, type (3,1,0): |W|={len(W)}, degree in U={deg_u}, degree in V={deg_v}, "
          f"|U|={len(W) * deg_u}, |V|={len(W) * deg_v} (formula {size_v}); fourth-word fibre in V={fibre_v} "
          f"(|V|/|type(eta)| = {size_v / size_eta:g}), in U={fibre_u}")

    b0 = stanley((q + 1) // 2)
    inv2 = (q + 1) // 2
    bset = set(b0)
    assert all(((x + y) * inv2) % q not in bset for x in b0 for y in b0 if x != y), "B0 has a 3-AP mod q"
    in_b = np.zeros(q, dtype=bool)
    in_b[b0] = True
    expect = size_v * len(b0) / q ** 2
    tot = Counter()
    worst = Counter()
    for _ in range(trials):
        u, v = (int(t) for t in rng.integers(0, q, 2))
        alpha = rng.integers(0, q, n)
        dot = (W.astype(np.int64) @ alpha) % q
        ha, hb = (u + dot) % q, (v + dot) % q
        hc = ((u + v + 4 * int(alpha.sum()) - dot) * inv2) % q
        ka, kb, kc = (np.flatnonzero(in_b[h]) for h in (ha, hb, hc))
        A, B = W[ka], W[kb]
        C = ((4 - A[:, None, :] - B[None, :, :]) % 5).reshape(-1, n)
        ckeys = C.astype(np.int64) @ pow5
        hit = np.isin(ckeys, np.sort(keys[kc]))
        eq = (ha[ka][:, None] == hb[kb][None, :]).ravel()
        assert int((eq & np.isin(ckeys, sorted_keys)).sum()) == int(hit.sum()), "survival is not H_a = H_b in B0"
        flat = np.flatnonzero(hit)
        ia, ib = np.divmod(flat, len(kb))
        a, b, c = A[ia], B[ib], C[flat]
        assert (a.astype(np.int16) + b + c == 4).all(), "an edge of U is not an integer identity"
        assert eq[flat].all()
        cand = in_v(a, b)
        fkeys = ((3 * a.astype(np.int64) + b) % 5) @ pow5
        ca = np.bincount(ia, minlength=len(ka))[ia]
        cb = np.bincount(ib, minlength=len(kb))[ib]
        _, inv_c, cnt_c = np.unique(ckeys[flat], return_inverse=True, return_counts=True)
        cc_ = cnt_c[inv_c]
        cf = np.zeros(len(flat), dtype=np.int64)
        _, inv_f, cnt_f = np.unique(fkeys[cand], return_inverse=True, return_counts=True)
        cf[cand] = cnt_f[inv_f]
        first3 = cand & (ca == 1) & (cb == 1) & (cc_ == 1)
        full = first3 & (cf == 1)
        # ablation V-only: first-three conflicts counted against surviving candidates only
        va = np.bincount(ia[cand], minlength=len(ka))[ia]
        vb = np.bincount(ib[cand], minlength=len(kb))[ib]
        _, inv_vc, cnt_vc = np.unique(ckeys[flat][cand], return_inverse=True, return_counts=True)
        vc = np.zeros(len(flat), dtype=np.int64)
        vc[cand] = cnt_vc[inv_vc]
        vonly = cand & (va == 1) & (vb == 1) & (vc == 1) & (cf == 1)
        tot["surviving edges of U"] += len(flat)
        tot["surviving candidates"] += int(cand.sum())
        tot["fourth-sharing"] += int((cf > 1).sum())
        tot["fourth-sharing after first three"] += int((first3 & (cf > 1)).sum())
        tot["other-type edges"] += int((~cand).sum())
        for name, mask in (("packet rule", full), ("no fourth rule", first3), ("V-only first three", vonly)):
            dups, m3, m4 = check_rows(a[mask], b[mask], c[mask], pow5)
            tot[name + ": rows"] += int(mask.sum())
            tot[name + ": repeated fourth vertices"] += dups[3]
            tot[name + ": repeated first-three vertices"] += sum(dups[:3])
            tot[name + ": mixed 3-APs in columns 0-2"] += m3
            tot[name + ": mixed 4-APs"] += m4
            worst[name] = max(worst[name], dups[3] + sum(dups[:3]) + m4)
    print(f"[T] q={q}, |B0|={len(b0)}, {trials} hashes; expected surviving candidates per hash "
          f"|V||B0|/q^2 = {expect:.1f}, observed mean {tot['surviving candidates'] / trials:.1f}; "
          f"surviving edges of U per hash {tot['surviving edges of U'] / trials:.1f}")
    print(f"    totals over all hashes: surviving edges of another joint type {tot['other-type edges']}; surviving "
          f"candidates that share a fourth vertex with another surviving candidate {tot['fourth-sharing']}, "
          f"of which {tot['fourth-sharing after first three']} pass the first-three rule")
    for name in ("packet rule", "no fourth rule", "V-only first three"):
        print(f"    {name:>18}: mean rows {tot[name + ': rows'] / trials:.1f}; totals over all hashes: "
              f"repeated fourth vertices {tot[name + ': repeated fourth vertices']}, "
              f"repeated first-three vertices {tot[name + ': repeated first-three vertices']}, "
              f"mixed 3-APs in columns 0-2 {tot[name + ': mixed 3-APs in columns 0-2']}, "
              f"mixed 4-APs {tot[name + ': mixed 4-APs']}")
    return worst["packet rule"]


# ----------------------------------------------------------------------------------------------- [G]
def gamma(p, k):
    best = (float("inf"), None)
    lo, hi = 1e-6, 1.0
    f = lambda t: math.log(sum(t ** i for i in range(p))) - (p - 1) / k * math.log(t)
    for _ in range(200):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(m1) < f(m2):
            hi = m2
        else:
            lo = m1
    t = (lo + hi) / 2
    return math.exp(f(t)), t


def general_primes():
    print("[G] outside the packet (numerical only).  p, Gamma_{p,3}, sqrt(p Gamma_{p,4}), then for the "
          "max-entropy law with marginals nu: H(nu), H(eta) for the label -2a - (3/2)b mod p, margin, and -7/2 mod p")
    for p in (5, 7, 11, 13, 17, 19):
        g3, t3 = gamma(p, 3)
        g4, _ = gamma(p, 4)
        zt = sum(t3 ** i for i in range(p))
        nu = [t3 ** i / zt for i in range(p)]
        atoms = [(a, b, p - 1 - a - b) for a in range(p) for b in range(p - a)]
        w, err = ipf_three(atoms, nu, p, sweeps=200000, tol=1e-13)
        inv2 = pow(2, -1, p)
        eta = [0.0] * p
        for (a, b, c), m in zip(atoms, w):
            eta[(-2 * a - 3 * inv2 * b) % p] += m
        coeff = (-7 * inv2) % p
        print(f"    p={p}: Gamma_p,3 = {g3:.6f} ({g3 / p:.4f} p), sqrt(p Gamma_p,4) = {math.sqrt(p * g4):.6f} "
              f"({math.sqrt(p * g4) / p:.4f} p); H(nu) = {entropy(nu):.5f}, H(eta) = {entropy(eta):.5f}, "
              f"margin {entropy(eta) - entropy(nu):+.5f}; -7/2 mod p = {coeff}; IPF error {err:.0e}, "
              f"min atom {w.min():.2e}")


def main():
    args = sys.argv[1:]
    trials = int(args[args.index("--trials") + 1]) if "--trials" in args else 20
    print("[P] packet block:", end=" ")
    packet_block(args[0])
    numerics()
    rng = np.random.default_rng(20261201)
    t0 = time.time()
    bad = toy(1031, trials, rng) + toy(4099, max(1, trials // 2), rng)
    print(f"[T] packet-rule violations over all hashes: {bad}  ({time.time() - t0:.0f}s)")
    general_primes()


if __name__ == "__main__":
    main()
