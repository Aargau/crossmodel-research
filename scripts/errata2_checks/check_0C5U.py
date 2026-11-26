"""Checks for Stacks 0C5U (models-lemma-recurring), batch F05. Standard library only.
0C5U is not claimed false by the library; this is a finite-domain sanity check of the printed
statement (evidence, not proof) and of the printed reduction of (2) to (1):
det((a_ij m_j)) = m_1 ... m_n det(A).
Domain: n in {1,2,3}, Gaussian-integer entries a + bi with a, b in {-1,0,1} off the diagonal
(n = 3: real entries in {-2..2} only, to keep it small), diagonal in a small range, m in {1,2,3}^n."""
from fractions import Fraction as Fr
from itertools import product


def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    return sum((-1) ** c * M[0][c] * det([row[:c] + row[c + 1:] for row in M[1:]]) for c in range(n))


def report(name, ok):
    print(f"{'ok' if ok else 'FAIL'}: {name}")


gauss = [complex(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
cases1 = fails1 = cases2 = fails2 = scale_fail = 0
for n, entries in ((1, gauss), (2, gauss), (3, [complex(a, 0) for a in range(-2, 3)])):
    for flat in product(entries, repeat=n * n):
        A = [list(flat[i * n:(i + 1) * n]) for i in range(n)]
        d = det(A)
        if all(abs(A[i][i]) > sum(abs(A[i][j]) for j in range(n) if j != i) for i in range(n)):
            cases1 += 1
            fails1 += (abs(d) < 1e-12)
        for m in product((1, 2, 3), repeat=n):
            if all(abs(A[i][i] * m[i]) > sum(abs(A[i][j] * m[j]) for j in range(n) if j != i) for i in range(n)):
                cases2 += 1
                fails2 += (abs(d) < 1e-12)
                B = [[A[i][j] * m[j] for j in range(n)] for i in range(n)]
                prod_m = 1
                for v in m:
                    prod_m *= v
                scale_fail += (abs(det(B) - prod_m * d) > 1e-9)
report(f"part (1): det != 0 in all {cases1} strictly diagonally dominant cases of the domain", fails1 == 0)
report(f"part (2): det != 0 in all {cases2} weighted-dominant cases of the domain", fails2 == 0)
report("reduction used in the printed proof: det(a_ij m_j) = m_1...m_n det A", scale_fail == 0)
