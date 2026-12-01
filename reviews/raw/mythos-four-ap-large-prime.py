"""Independent numerical corroboration for the large-prime referee packet (four linear forms).

Nothing here is needed for the proof; each block tests one claim of the packet on real data.

  [S1] Section 1: moments on the slice computed directly in (a,d) coordinates (no rescaling,
       no recurrence).  Counts missing entries per (leg, digit), checks "no adjacent zeros in a
       row" and "at most t-1 digits e give zeros at positions k and k+t" for all 24 leg roles.
  [S2] Section 2: C = 8F'(1) / (3(F(1)+F'(1))) from the power series.
  [S3] Section 3: sup-norm of the inverse of G on the complement of its null space, the
       perturbation ||G'-G||, rank of G', and p^3 * c for the exactly repaired distribution.
  [S4] Section 4: the two rank-one inequalities p L^2 c <= 1 and p R0^2 c^3 <= 1 at finite p,
       plus the Shannon form 2 log2 R0 <= 3h - log2 p.

Usage: python large_prime_checks.py            (default prime list, AP forms + two other form sets)
       python large_prime_checks.py 23 29      (AP forms only at the listed primes)
"""
import itertools
import math
import sys
import time

import numpy as np
from scipy.optimize import minimize

LOG2 = math.log(2.0)


# --------------------------------------------------------------------------- moments on the slice
def form_powers(alpha, beta, p):
    """Coefficient arrays of (alpha*a + beta*d)^i as polynomials in d (a-exponent implied)."""
    pows = [np.array([1], dtype=np.int64)]
    base = np.array([alpha % p, beta % p], dtype=np.int64)
    for _ in range(p - 1):
        pows.append(np.convolve(pows[-1], base) % p)
    return pows


def slice_moments(forms, p):
    """zero4[i1,i2,i3,i4] = True where the slice entry sum_{a,d} prod L_j^{i_j} vanishes mod p.

    On the slice (index sum 2n) the moment equals the coefficient of a^n d^n of prod L_j^{i_j}.
    Returns (zero4, inslice4) boolean arrays.
    """
    n = p - 1
    pw = [form_powers(al, be, p) for al, be in forms]
    zero4 = np.zeros((p,) * 4, dtype=bool)
    inslice = np.zeros((p,) * 4, dtype=bool)
    for r in range(0, 2 * n + 1):  # r = i3 + i4, so i1 + i2 = 2n - r
        s12 = 2 * n - r
        p34 = [(i3, r - i3) for i3 in range(max(0, r - n), min(n, r) + 1)]
        p12 = [(i1, s12 - i1) for i1 in range(max(0, s12 - n), min(n, s12) + 1)]
        ks = np.arange(max(0, n - r), min(n, s12) + 1)
        B34 = np.array([(np.convolve(pw[2][i3], pw[3][i4]) % p)[n - ks] for i3, i4 in p34], dtype=np.float64)
        B12 = np.array([(np.convolve(pw[0][i1], pw[1][i2]) % p)[ks] for i1, i2 in p12], dtype=np.float64)
        block = np.rint(B12 @ B34.T).astype(np.int64) % p
        for row, (i1, i2) in enumerate(p12):
            i3s = np.array([q[0] for q in p34])
            i4s = np.array([q[1] for q in p34])
            inslice[i1, i2, i3s, i4s] = True
            zero4[i1, i2, i3s, i4s] = block[row] == 0
    return zero4, inslice


def brute_force_moments(forms, p):
    pwr = np.array([[pow(x, i, p) for i in range(p)] for x in range(p)], dtype=np.int64)
    arr = np.zeros((p,) * 4, dtype=np.int64)
    for a in range(p):
        for d in range(p):
            v = [pwr[(al * a + be * d) % p] for al, be in forms]
            arr += np.einsum("i,j,k,l->ijkl", *v)
    return arr % p


def check_rows(zero4, inslice, p):
    """For every ordered choice (fixed leg, second leg, X leg, Y leg): no adjacent zeros in a row,
    and for each fixed digit c, position y and gap t >= 2, at most t-1 second digits e have zeros
    at both positions.  Returns (adjacent_zero_found, worst ratio count/(t-1))."""
    n = p - 1
    adjacent = False
    worst = 0.0
    for perm in itertools.permutations(range(4)):
        Z = np.transpose(zero4, perm)
        V = np.transpose(inslice, perm)
        zr = np.zeros((p, p, p), dtype=bool)  # [c, e, y]
        for c in range(p):
            for e in range(p):
                r = 2 * n - c - e
                ys = np.arange(max(0, r - n), min(n, r) + 1)
                if ys.size:
                    assert V[c, e, r - ys, ys].all()
                    zr[c, e, ys] = Z[c, e, r - ys, ys]
        if (zr[:, :, :-1] & zr[:, :, 1:]).any():
            adjacent = True
        for t in range(2, n + 1):
            cnt = (zr[:, :, :-t] & zr[:, :, t:]).sum(axis=1)  # over e, for each (c, y)
            worst = max(worst, float(cnt.max()) / (t - 1))
    return adjacent, worst


# --------------------------------------------------------------------------- optimisation helpers
def ipf(idx, nvals, sweeps=100000, tol=1e-13):
    ncoords, natoms = idx.shape
    w = np.full(natoms, 1.0 / natoms)
    target = 1.0 / nvals
    err = 1.0
    for _ in range(sweeps):
        err = 0.0
        for j in range(ncoords):
            marg = np.bincount(idx[j], weights=w, minlength=nvals)
            err = max(err, float(np.max(np.abs(marg - target))))
            w = w * (target / marg)[idx[j]]
        if err < tol:
            break
    w = w[w > 0]
    return float(-(w * np.log(w)).sum() / LOG2), err


def min_collision(idx, p):
    """min p^3 sum P^2 over P >= 0 on the atoms with exactly uniform marginals (dual-certified lower
    bound, primal value at the dual optimum, relative marginal error, min of unconstrained Gram form)."""
    b = float(p * p)

    def neg_dual(lam):
        lam = lam.reshape(4, p)
        s = np.maximum(sum(lam[j][idx[j]] for j in range(4)), 0.0)
        val = 0.5 * float((s * s).sum()) - b * float(lam.sum())
        grad = np.stack([np.bincount(idx[j], weights=s, minlength=p) for j in range(4)]) - b
        return val, grad.ravel()

    res = minimize(neg_dual, np.full(4 * p, 0.4), jac=True, method="L-BFGS-B",
                   options={"maxiter": 50000, "ftol": 1e-16, "gtol": 1e-11})
    lam = res.x.reshape(4, p)
    raw = sum(lam[j][idx[j]] for j in range(4))
    s = np.maximum(raw, 0.0)
    merr = max(float(np.max(np.abs(np.bincount(idx[j], weights=s, minlength=p) - b))) for j in range(4)) / b
    return 2.0 * (-res.fun) / p ** 3, float((s * s).sum()) / p ** 3, merr, float(raw.min())


def gram(idx, p):
    G = np.zeros((4 * p, 4 * p))
    for j in range(4):
        for k in range(4):
            H = np.zeros((p, p))
            np.add.at(H, (idx[j], idx[k]), 1.0)
            G[j * p:(j + 1) * p, k * p:(k + 1) * p] = H
    return G / p ** 2


def inf_norm(mat):
    return float(np.abs(mat).sum(axis=1).max())


# --------------------------------------------------------------------------- report
def series_constant(terms=400):
    c, f1, fp1 = 1.0, 0.0, 0.0
    for j in range(terms):
        f1 += c
        fp1 += 2 * j * c
        c *= ((2 * j) * (2 * j - 1) + 6) / (3 * (2 * j + 1) * (2 * j + 2))
    return 8 * fp1 / (3 * (f1 + fp1)), f1, fp1


def run(forms, p, label, row_checks):
    t0 = time.time()
    n = p - 1
    zero4, inslice = slice_moments(forms, p)
    if p <= 11:
        bf = brute_force_moments(forms, p)
        assert ((bf == 0) & inslice == zero4).all(), "slice moments disagree with brute force"
        low = [i for i in itertools.product(range(p), repeat=4) if sum(i) < 2 * n]
        assert all(bf[i] == 0 for i in low), "nonzero moment below the slice"
    full = np.argwhere(inslice).T
    zeros = np.argwhere(zero4).T
    supp = np.argwhere(inslice & ~zero4).T
    per_digit = max(int(np.bincount(zeros[j], minlength=p).max()) for j in range(4)) if zeros.size else 0
    out = [f"{label} p={p}: |S|={full.shape[1]}, missing={zeros.shape[1]} "
           f"({100.0 * zeros.shape[1] / full.shape[1]:.2f}%), max missing per (leg,digit)={per_digit} "
           f"[p={p}, p^(5/3)={p ** (5 / 3):.0f}]"]
    if row_checks:
        adjacent, worst = check_rows(zero4, inslice, p)
        out.append(f"   rows: adjacent zeros found={adjacent}; max over (roles,c,k,t) of #e/(t-1) = {worst:.3f} (claim <= 1)")
    G = gram(full, p)
    Gp = gram(supp, p)
    rank_full = int(np.linalg.matrix_rank(G, tol=1e-9))
    rank_supp = int(np.linalg.matrix_rank(Gp, tol=1e-9))
    out.append(f"   G: rank {rank_full}, G': rank {rank_supp} (4p-4 = {4 * p - 4}); "
               f"||G^+||_inf = {inf_norm(np.linalg.pinv(G, rcond=1e-9)):.3f}, "
               f"||G'^+||_inf = {inf_norm(np.linalg.pinv(Gp, rcond=1e-9)):.3f}, "
               f"||G'-G||_inf = {inf_norm(Gp - G):.4f} [p^(-1/3) = {p ** (-1 / 3):.4f}]")
    lower, primal, merr, rawmin = min_collision(supp, p)
    h, ierr = ipf(supp, p)
    logp = math.log2(p)
    L = (p + 1) / 2
    R0 = (p ** 4 + p ** 2) / 2
    c = primal / p ** 3
    out.append(f"   p^3*c = {primal:.6f} (dual lower bound {lower:.6f}, marg err {merr:.0e}, "
               f"min Gram weight {rawmin:+.3f}); Shannon deficit 3log2p-h = {3 * logp - h:.6f}")
    out.append(f"   rank-1 tests: p L^2 c = {p * L * L * c:.4f}; p R0^2 c^3 = {p * R0 * R0 * c ** 3:.4f} "
               f"(both need <= 1); Shannon form 3h - log2 p - 2 log2 R0 = {3 * h - logp - 2 * math.log2(R0):+.4f} bits (needs >= 0)")
    out.append(f"   ({time.time() - t0:.1f}s)")
    print("\n".join(out), flush=True)


def main():
    C, f1, fp1 = series_constant()
    print(f"[S2] F(1) = {f1:.8f}, F'(1) = {fp1:.8f}, C = {C:.8f}; packet bound 16552/10491 = {16552 / 10491:.8f}; "
          f"4^(1/3) = {4 ** (1 / 3):.8f}; C^3/4 = {C ** 3 / 4:.6f}; C/4 = {C / 4:.6f}")
    ap = lambda p: [(1, 0), (1, 1), (1, 2), (1, 3)]
    args = [int(a) for a in sys.argv[1:] if a.isdigit()]
    if args:
        for p in args:
            run(ap(p), p, "AP", row_checks=p <= 47)
        return
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 37, 47, 61, 79, 101):
        run(ap(p), p, "AP", row_checks=p <= 47)
    for p in (13, 29, 61):
        run([(1, 0), (0, 1), (1, 1), (1, 2)], p, "forms a,d,a+d,a+2d", row_checks=p <= 29)
        lam = (p + 1) // 2
        run([(1, 0), (0, 1), (1, 1), (1, lam)], p, f"forms a,d,a+d,a+{lam}d", row_checks=p <= 29)


if __name__ == "__main__":
    main()
