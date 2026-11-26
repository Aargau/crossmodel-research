"""Checks for Stacks 0C5X (models-lemma-recurring-symmetric-real), batch F05.
Needs sympy: run as  python -X utf8 cr/scripts/errata2_checks/check_0C5X.py  (without -I).
1. Symbolic identity behind the first printed proof, n = 2, 3, 4:
   with A symmetric and Am = 0, and x_i = m_i y_i,
   2 x^t A x = - sum_{i != j} a_ij m_i m_j (y_i - y_j)^2.
2. Exhaustive finite-domain check of the printed statement: n <= 3, off-diagonal entries in
   {0,1,2,3}, m in {1,2,3}^n, diagonal forced by Am = 0 (kept only when integral is not needed:
   exact rationals). Checks -A positive semidefinite (all principal minors >= 0) and, under
   condition (2), dim Ker A = 1 (for a negative semidefinite form the zero set of x^tAx is Ker A).
3. The first printed proof's last step: with I = {i : x_i != x_1}, 1 is not in I, so condition
   (2) forces I to be empty, not I = {1..n} as printed (a slip in the proof)."""
from fractions import Fraction as Fr
from itertools import combinations, product

import sympy as sp


def report(name, ok):
    print(f"{'ok' if ok else 'FAIL'}: {name}")


# 1. symbolic identity
for n in (2, 3, 4):
    m = sp.symbols(f"m1:{n+1}", positive=True)
    y = sp.symbols(f"y1:{n+1}")
    a = {}
    for i in range(n):
        for j in range(i + 1, n):
            a[(i, j)] = a[(j, i)] = sp.Symbol(f"a{i+1}{j+1}")
    A = sp.zeros(n, n)
    for (i, j), v in a.items():
        A[i, j] = v
    for i in range(n):
        A[i, i] = -sum(A[i, j] * m[j] for j in range(n) if j != i) / m[i]
    mv = sp.Matrix(m)
    report(f"n={n}: Am = 0 with the forced diagonal", sp.simplify(A * mv) == sp.zeros(n, 1))
    x = sp.Matrix([m[i] * y[i] for i in range(n)])
    lhs = 2 * (x.T * A * x)[0, 0]
    rhs = -sum(A[i, j] * m[i] * m[j] * (y[i] - y[j]) ** 2 for i in range(n) for j in range(n) if i != j)
    report(f"n={n}: 2 x^tAx = -sum_(i!=j) a_ij m_i m_j (y_i-y_j)^2", sp.simplify(lhs - rhs) == 0)
    # printed form with m = 1
    xs = sp.symbols(f"x1:{n+1}")
    A1 = A.subs({mi: 1 for mi in m})
    X = sp.Matrix(xs)
    printed = sum(-A1[i, j] * (xs[j] - xs[i]) ** 2 for i in range(n) for j in range(n) if i != j)
    report(f"n={n}: printed identity sum_(i!=j) -a_ij (x_j-x_i)^2 = 2x^tAx (m = 1)",
           sp.simplify(printed - 2 * (X.T * A1 * X)[0, 0]) == 0)


# 2. exhaustive finite domain
def det(M):
    n = len(M)
    if n == 0:
        return Fr(1)
    if n == 1:
        return M[0][0]
    return sum((-1) ** c * M[0][c] * det([row[:c] + row[c + 1:] for row in M[1:]]) for c in range(n))


def rank(rows):
    M = [list(r) for r in rows]
    nc = len(M[0]) if M else 0
    r = 0
    for c in range(nc):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [p - f * q for p, q in zip(M[i], M[r])]
        r += 1
    return r


total = psd_fail = conn_cases = conn_fail = 0
for n in (1, 2, 3):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for vals in product(range(0, 4), repeat=len(pairs)):
        for m in product((1, 2, 3), repeat=n):
            A = [[Fr(0)] * n for _ in range(n)]
            for (i, j), v in zip(pairs, vals):
                A[i][j] = A[j][i] = Fr(v)
            for i in range(n):
                A[i][i] = -sum(A[i][j] * m[j] for j in range(n) if j != i) / m[i]
            total += 1
            negA = [[-v for v in row] for row in A]
            minors_ok = all(det([[negA[i][j] for j in S] for i in S]) >= 0
                            for k in range(1, n + 1) for S in combinations(range(n), k))
            psd_fail += (not minors_ok)
            connected = not any(
                all(A[i][j] == 0 for i in I for j in range(n) if j not in I)
                for k in range(1, n) for I in map(set, combinations(range(n), k)))
            if connected:
                conn_cases += 1
                conn_fail += (n - rank(A) != 1)
report(f"exhaustive: x^tAx <= 0 (all principal minors of -A >= 0) in all {total} cases", psd_fail == 0)
report(f"exhaustive: under condition (2), Ker A is the line through m in all {conn_cases} cases", conn_fail == 0)

# 3. the slip in the first proof: take x = m = (1,1,1) on a connected A: I = {i : x_i != x_1} is empty
x = [1, 1, 1]
I = {i for i in range(3) if x[i] != x[0]}
report("first proof, last step: I = {i : x_i != x_1} never contains index 1, so (2) gives I = empty (printed: I = {1..n})",
       0 not in I and I == set())
