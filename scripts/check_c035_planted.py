"""Planted-subspace family for C035: one instance, checked exactly.

Needs numpy; uses scipy.fft when present. The default instance takes about one minute and
about 6 GB of memory. See notes/c035-first-moment-question.md.

G = F_3^n, points coded as integers in base 3 (first axis = most significant digit).
W = {x : first d digits are 0} = indices 0 .. 3^(n-d)-1, a subspace of codimension d.
A = W union R, R a uniformly random set of n_R points outside W.

Usage: python3 check_c035_planted.py [<n> <d> <n_R> <seed>]     default: 17 10 97222 1

Checks, in the notation of packets/C035-round1/brief.md:
  0. self-test: Lambda by Fourier against a brute-force count on F_3^5
  1. alpha, eta = |W|/|A|, L, and the D6 threshold 1/(4L)
  2. Lambda(A) = sum_r mu_hat(r)^3 (q = 3), against 1 - 3 eta^2 + 2 eta^3 + eta^3 3^d
  3. squared Fourier mass at nonzero r with |mu_hat| >= 1/(4L)
  4. f = mu_A o mu_A on W; the interval of sigma for which (sigma, W, W) meets R2's inequalities
  5. g = mu_A * mu_W: E g, E g^2 (must equal the mean of f over W), m, tail condition (3) of R5
  6. increment of A on V_j = {first j digits 0}, j = 1..d
  7. kappa = max nonzero |mu_R_hat|, for the bound m <= (135/7)(eta + kappa/sqrt(beta))
  8. the single-point output ({0}, {0}), which has m = 1

RESULT is ALL PASS when the instance is anomalous, has large-spectrum mass below 1/32, admits
(sigma, W, W) and the single-point output as R2 outputs, and the identity in check 5 holds.
"""
import math
import sys
import time

import numpy as np

try:
    import scipy.fft as sfft

    def fftn(x):
        return sfft.fftn(x, workers=-1)

    def ifftn(x):
        return sfft.ifftn(x, workers=-1)
except ImportError:
    fftn, ifftn = np.fft.fftn, np.fft.ifftn


def digits(idx, n):
    out = np.empty((len(idx), n), dtype=np.int64)
    v = np.asarray(idx, dtype=np.int64).copy()
    for j in range(n - 1, -1, -1):
        out[:, j] = v % 3
        v //= 3
    return out


def encode(dig):
    n = dig.shape[1]
    w = 3 ** np.arange(n - 1, -1, -1, dtype=np.int64)
    return dig @ w


def self_test():
    n = 5
    N = 3 ** n
    rng = np.random.default_rng(7)
    idx = np.sort(rng.choice(N, size=60, replace=False))
    a = np.zeros(N)
    a[idx] = 1.0
    alpha = len(idx) / N
    mu_hat = fftn(a.reshape((3,) * n)) / N / alpha
    lam_fourier = float(np.sum(mu_hat ** 3).real)
    dg = digits(idx, n)
    alld = digits(np.arange(N), n)
    count = 0
    for x in dg:
        y1 = encode((x[None, :] + alld) % 3)
        y2 = encode((x[None, :] + 2 * alld) % 3)
        count += int(np.sum(a[y1] * a[y2]))
    lam_brute = count / (N * N) / alpha ** 3
    ok = abs(lam_fourier - lam_brute) < 1e-9
    print(f"[0] self-test F_3^5: Lambda Fourier {lam_fourier:.10f}  brute {lam_brute:.10f}  "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


def main():
    args = sys.argv[1:5] if len(sys.argv) >= 5 else ["17", "10", "97222", "1"]
    n, d, n_R, seed = (int(s) for s in args)
    ok = self_test()
    t0 = time.time()
    N = 3 ** n
    wsize = 3 ** (n - d)
    rng = np.random.default_rng(seed)
    R = rng.choice(N - wsize, size=n_R, replace=False) + wsize
    a = np.zeros(N)
    a[:wsize] = 1.0
    a[R] = 1.0
    size_A = int(a.sum())
    alpha = size_A / N
    eta = wsize / size_A
    L = math.log(2 / alpha)
    thr = 1 / (4 * L)
    print(f"[1] n={n} d={d} N={N} |W|={wsize} |R|={n_R} |A|={size_A}")
    print(f"    alpha={alpha:.6e} eta={eta:.6f} L={L:.4f} 1/(4L)={thr:.6f} "
          f"eta<1/(4L): {eta < thr}")

    mu_hat = fftn(a.reshape((3,) * n)).reshape(N) / N / alpha
    print(f"    fft done {time.time() - t0:.1f}s; mu_hat(0)={mu_hat[0].real:.12f}")
    lam = float(np.sum(mu_hat ** 3).real)
    lam_pred = 1 - 3 * eta ** 2 + 2 * eta ** 3 + eta ** 3 * 3 ** d
    print(f"[2] Lambda(A)={lam:.6f}  planted-model prediction {lam_pred:.6f}  "
          f"|Lambda-1|>1/2: {abs(lam - 1) > 0.5}")
    ok &= abs(lam - 1) > 0.5

    absm = np.abs(mu_hat)
    parseval = float(np.sum(absm ** 2))
    print(f"    Parseval sum|mu_hat|^2={parseval:.6f}  1/alpha={1 / alpha:.6f}")
    absm[0] = 0.0
    big = absm >= thr
    mass_big = float(np.sum(absm[big] ** 2))
    print(f"[3] nonzero r with |mu_hat|>=1/(4L): {int(big.sum())}  squared mass {mass_big:.6f}  "
          f"below 1/32: {mass_big < 1 / 32}")
    print(f"    max nonzero |mu_hat| = {float(absm.max()):.6f}")
    ok &= mass_big < 1 / 32
    wperp = np.arange(1, 3 ** d, dtype=np.int64) * wsize
    vals = mu_hat[wperp]
    print(f"    on W-perp minus 0 ({len(wperp)} freqs): mean Re={float(vals.real.mean()):.6f} "
          f"(eta={eta:.6f})  max |.|={float(np.abs(vals).max()):.6f}")
    # kappa for R alone: mu_A_hat = eta 1_{Wperp} + (1-eta) mu_R_hat
    mr = mu_hat.copy()
    mr[wperp] -= eta
    mr[0] = 0.0
    mr /= (1 - eta)
    kappa = float(np.abs(mr).max())
    del mr

    # f = mu_A o mu_A, f_hat = |mu_hat|^2
    power = (mu_hat.real ** 2 + mu_hat.imag ** 2)
    del mu_hat, absm, big
    f = (ifftn(power.reshape((3,) * n)).reshape(N).real) * N
    del power
    print(f"    f done {time.time() - t0:.1f}s; f(0)={f[0]:.4f} (1/alpha={1 / alpha:.4f}) "
          f"mean f={float(f.mean()):.8f}")
    fW = np.sort(f[:wsize])
    mean_fW = float(fW.mean())
    j = wsize // 128
    v = float(fW[j])
    sig_lo = max(9 / 8, mean_fW / 2)
    sig_hi = min(1 / alpha, v * 128 / 127)
    print(f"[4] f on W: min={fW[0]:.4f} value at rank floor(|W|/128)={v:.4f} mean={mean_fW:.4f} "
          f"planted-model eta/alpha+1-eta^2={eta / alpha + 1 - eta ** 2:.4f}")
    print(f"    (sigma, W, W) satisfies both R2 inequalities for sigma in "
          f"[{sig_lo:.4f}, {sig_hi:.4f}]  nonempty: {sig_lo <= sig_hi}")
    ok &= sig_lo <= sig_hi
    f_out_max = float(f[wsize:].max())
    print(f"    max of f outside W = {f_out_max:.4f}")
    beta = wsize / N
    print(f"    density of W = {beta:.3e} = exp(-{-math.log(beta):.2f}); "
          f"alpha^L = exp(-{L * math.log(1 / alpha):.2f})")

    # g = mu_A * mu_W, constant on cosets of W
    idxA = np.flatnonzero(a)
    counts = np.bincount(idxA // wsize, minlength=3 ** d).astype(np.float64)
    g = counts / (alpha * wsize)
    wt = 1.0 / 3 ** d
    Eg = float(g.sum() * wt)
    Eg2 = float((g ** 2).sum() * wt)
    print(f"[5] g=mu_A*mu_W: E g={Eg:.10f}  E g^2={Eg2:.4f} (mean of f on W {mean_fW:.4f})  "
          f"g on W={g[0]:.2f}  max g off W={float(g[1:].max()):.3f}")
    ok &= abs(Eg2 - mean_fW) < 1e-6 * mean_fW
    for sigma in (sig_lo, sig_hi):
        tau = 15 * sigma / 16
        T = g >= tau
        m = float(g[T].sum() * wt)
        t = float(T.sum() * wt)
        tail = float((g[g > 4 * sigma] ** 2).sum() * wt)
        print(f"    sigma={sigma:.4f}: cosets in T={int(T.sum())}  m={m:.6f} (eta={eta:.6f})  "
              f"t={t:.3e}  m-(33/32)t={m - 33 / 32 * t:.6f}  "
              f"E[g^2 1(g>4sigma)]={tail:.4f} vs sigma/64={sigma / 64:.4f}")
    surplus = float(np.clip(g - 33 / 32, 0, None).sum() * wt)
    print(f"    E(g-33/32)_+ = {surplus:.4f} (dominated by sampling noise when alpha|W| is O(1): "
          f"alpha|W|={alpha * wsize:.3f})")

    # increments on V_j
    print("[6] increment of A on V_j = {first j digits zero}:")
    first = None
    for jj in range(1, d + 1):
        vs = 3 ** (n - jj)
        cj = np.bincount(idxA // vs, minlength=3 ** jj).astype(np.float64) / (alpha * vs)
        if first is None and cj.max() >= 33 / 32:
            first = jj
        if jj <= 4 or jj == d:
            print(f"    j={jj}: mu_A*mu_V on V={cj[0]:.4f}  max over cosets={cj.max():.4f}  "
                  f"planted-model 1+eta(3^j-1)={1 + eta * (3 ** jj - 1):.4f}")
    print(f"    smallest j with increment >= 33/32: {first}")

    print(f"[7] kappa = max nonzero |mu_R_hat| = {kappa:.6f}; bound m <= (135/7)(eta + "
          f"kappa/sqrt(beta)) needs beta >> {(kappa * 135 / 7) ** 2:.3f} here (vacuous at this n)")
    print(f"    (135/7) eta = {135 / 7 * eta:.4f}")

    # single-point output ({0}, {0}): mu_{0} o mu_{0} is the unit mass at 0, so the first R2
    # inequality reads f(0) >= (127/128) sigma and the second reads f(0) <= 2 sigma. Then
    # g = mu_A, and T = A as soon as 15 sigma / 16 <= 1/alpha, so m = E[mu_A 1_A] = 1.
    s_lo = max(9 / 8, float(f[0]) / 2)
    s_hi = min(1 / alpha, float(f[0]) * 128 / 127)
    pt_ok = s_lo <= s_hi and 15 * s_hi / 16 <= 1 / alpha
    print(f"[8] single-point output: R2 inequalities hold for sigma in [{s_lo:.2f}, {s_hi:.2f}]; "
          f"T = A and m = 1 there: {pt_ok}.  Its density is 1/N = exp(-{math.log(N):.2f})")
    ok &= pt_ok
    print(f"total {time.time() - t0:.1f}s")
    print("RESULT:", "ALL PASS" if ok else "SOME FAIL")


if __name__ == "__main__":
    main()
