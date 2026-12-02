"""Lead: exact Farkas certificate that no induced 4-AP matching with r rows exists in F_5^n.

  python ld_cert.py find n r      -> writes ld_cert_n{n}_r{r}.json (floating LP, then exact repair)
  python ld_cert.py verify FILE   -> exact rational re-verification (no LP, only enumeration)

Slice model: alpha, delta uniform in G=F_5^n, v uniform nonzero, B_j={s: alpha+j delta+s v in A_j}.
Base data of a slice c: k_j=|B_j|, E=#scalar APs inside, C_o=#scalar APs whose three points
outside leg o are present.  Statistics m_i(c) below have expectations mu_i that are forced
by (r, N) for any induced matching with r rows (T_o eliminated).  A certificate is a rational
vector y with  f(c)=sum_i y_i m_i(c) >= 0 for all 2^20 slices and sum_i y_i mu_i < 0.
"""
import sys, json
from fractions import Fraction as F
import numpy as np


def base_tuples():
    cfg = np.arange(1 << 20, dtype=np.int64)
    bit = lambda j, s: 1 << (5 * j + s % 5)
    pc5 = np.array([bin(x).count("1") for x in range(32)], dtype=np.int64)
    k = [pc5[(cfg >> (5 * j)) & 31] for j in range(4)]
    E = np.zeros(1 << 20, dtype=np.int64)
    C = [np.zeros(1 << 20, dtype=np.int64) for _ in range(4)]
    for b in range(5):
        for h in range(5):
            full = sum(bit(j, b + j * h) for j in range(4))
            E += (cfg & full) == full
            for o in range(4):
                m = full - bit(o, b + o * h)
                C[o] += (cfg & m) == m
    M = np.stack(k + [E] + C, axis=1)
    return np.unique(M, axis=0)


def stat_defs(n, r):
    """list of (name, function(base tuple)->Fraction, mu)"""
    N = 5 ** n
    q2 = F(r * (r - 1), N * (N - 1))
    p = F(r, N)
    S = []
    S.append(("one", lambda t: F(1), F(1)))
    S.append(("E", lambda t: F(t[4]), F(25 * r, N * N)))
    for j in range(4):
        S.append((f"k{j}", lambda t, j=j: F(t[j]), 5 * p))
        S.append((f"kk{j}", lambda t, j=j: F(t[j] * (t[j] - 1) // 2), 10 * q2))
        S.append((f"Ek{j}", lambda t, j=j: F(t[4] * (t[j] - 1)), 100 * q2 / N))
    for i in range(4):
        for j in range(i + 1, 4):
            S.append((f"k{i}k{j}", lambda t, i=i, j=j: F(t[i] * t[j]), 25 * p * p))
    for i in range(4):
        for j in range(4):
            if i != j:
                S.append((f"kk{i}k{j}", lambda t, i=i, j=j: F(t[i] * (t[i] - 1) // 2 * t[j]), 50 * q2 * p))
    for o in range(4):
        legs = [j for j in range(4) if j != o]
        S.append((f"Z{o}", lambda t, o=o, legs=legs:
                  F(t[5 + o], 25) + F(N - 1, 100) * (t[legs[0]] * t[legs[1]] * t[legs[2]] - t[5 + o]),
                  F(r ** 3, N * N)))
        for l in range(4):
            if l != o:
                S.append((f"C{o}k{l}", lambda t, o=o, l=l:
                          t[5 + o] * (t[l] - 1) - F(4 * (r - 1), N - 1) * t[5 + o], F(0)))
            else:
                S.append((f"C{o}k{o}", lambda t, o=o:
                          t[5 + o] * t[o] - t[4] - F(4 * r, N - 1) * t[5 + o],
                          F(-100 * r, N * N * (N - 1))))
    return S


def exact_matrix(n, r, T):
    S = stat_defs(n, r)
    rows = [[f(tuple(int(x) for x in t)) for (_, f, _) in S] for t in T]
    return S, rows


def find(n, r):
    from scipy.optimize import linprog
    T = base_tuples()
    S, rows = exact_matrix(n, r, T)
    A = np.array([[float(x) for x in row] for row in rows])
    mu = np.array([float(m) for (_, _, m) in S])
    scale = np.abs(A).max(axis=0)
    As = A / scale
    res = linprog(mu / scale, A_ub=-As, b_ub=np.zeros(len(As)), bounds=(-1, 1), method="highs")
    print("LP status", res.status, "objective", res.fun, "tuples", len(T))
    if res.status != 0 or res.fun >= -1e-12:
        print("no certificate (r not excluded by this LP)")
        return
    y = [F(float(v)).limit_denominator(10 ** 12) / F(float(s)) for v, s in zip(res.x, scale)]
    fmin = min(sum(a * b for a, b in zip(y, row)) for row in rows)
    if fmin < 0:
        y[0] -= fmin  # add constant to restore nonnegativity exactly
    val = sum(a * m for a, (_, _, m) in zip(y, S))
    print("exact min f before repair", float(fmin), " exact y.mu after repair", float(val))
    out = dict(n=n, r=r, names=[s[0] for s in S], y=[f"{v.numerator}/{v.denominator}" for v in y])
    name = f"ld_cert_n{n}_r{r}.json"
    json.dump(out, open(name, "w"))
    print("wrote", name, "VALID" if val < 0 else "INVALID after repair")


def verify(path):
    d = json.load(open(path))
    n, r = d["n"], d["r"]
    T = base_tuples()
    S, rows = exact_matrix(n, r, T)
    assert [s[0] for s in S] == d["names"]
    y = [F(s) for s in d["y"]]
    fmin = min(sum(a * b for a, b in zip(y, row)) for row in rows)
    val = sum(a * m for a, (_, _, m) in zip(y, S))
    ok = fmin >= 0 and val < 0
    print(f"n={n} r={r}: slices checked 2^20 ({len(T)} distinct base tuples); exact min f = {fmin} (>=0: {fmin >= 0});"
          f" exact sum y*mu = {float(val):.6e} (<0: {val < 0})")
    if ok:
        print(f"CERTIFICATE VALID: no induced matching with {r} rows in dimension {n} => M({n}) <= {r-1}")
    else:
        print("CERTIFICATE INVALID")


if __name__ == "__main__":
    if sys.argv[1] == "find":
        find(int(sys.argv[2]), int(sys.argv[3]))
    else:
        verify(sys.argv[2])
