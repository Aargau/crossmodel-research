"""Checks for Stacks 0C5V (models-lemma-recurring-real), batch F05.
Exact rational arithmetic, standard library only.
1. The library's counterexample A = [[-1,1],[0,0]], m = (1,1): every printed hypothesis, and the
   failure of the conclusion.
2. The Opus reader's claim that the two-sided-isolation repair also fails:
   A = [[-2,1,1],[0,0,0],[0,0,0]], m = (1,1,1).
3. Exhaustive check, on a finite domain, of the corrected statement (A symmetric) and of the
   symmetric-zero-pattern variant, and a count of how often the printed statement fails for
   non-symmetric A in the same domain."""
from fractions import Fraction as Fr
from itertools import combinations, product


def rank(rows):
    M = [[Fr(x) for x in r] for r in rows]
    if not M:
        return 0
    nc = len(M[0])
    r = 0
    for c in range(nc):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def mulvec(A, x):
    return [sum(Fr(a) * Fr(b) for a, b in zip(row, x)) for row in A]


def hyps(A, m):
    n = len(A)
    off = all(A[i][j] >= 0 for i in range(n) for j in range(n) if i != j)
    pos = all(mi > 0 for mi in m)
    ineq = all(-A[i][i] * m[i] >= sum(A[i][j] * m[j] for j in range(n) if j != i) for i in range(n))
    return off and pos and ineq


def good_sets(A, m, two_sided=False):
    n = len(A)
    out = []
    for k in range(0, n + 1):
        for I in combinations(range(n), k):
            I = set(I)
            c1 = all(A[i][j] == 0 for i in I for j in range(n) if j not in I)
            if two_sided:
                c1 = c1 and all(A[j][i] == 0 for i in I for j in range(n) if j not in I)
            c2 = all(-A[i][i] * m[i] == sum(A[i][j] * m[j] for j in range(n) if j != i) for i in I)
            if c1 and c2:
                out.append(I)
    return out


def xI(I, m):
    return [m[i] if i in I else 0 for i in range(len(m))]


def printed_holds(A, m, two_sided=False):
    """Kernel of A equals span of x_I over the good sets I."""
    n = len(A)
    vecs = [xI(I, m) for I in good_sets(A, m, two_sided)]
    vecs = [v for v in vecs if any(v)]
    # span contained in kernel?
    if any(any(c != 0 for c in mulvec(A, v)) for v in vecs):
        return False
    dimker = n - rank(A)
    return rank(vecs) == dimker


def report(name, ok):
    print(f"{'ok' if ok else 'FAIL'}: {name}")


# 1. library counterexample (0-indexed: source I = {2} is {1})
A = [[-1, 1], [0, 0]]
m = [1, 1]
report("0C5V cex: off-diagonal entries >= 0", A[0][1] >= 0 and A[1][0] >= 0)
report("0C5V cex: m_i > 0", all(x > 0 for x in m))
report("0C5V cex: row 1 inequality -a11 m1 >= a12 m2 (1 >= 1)", -A[0][0] * m[0] >= A[0][1] * m[1])
report("0C5V cex: row 2 inequality -a22 m2 >= a21 m1 (0 >= 0)", -A[1][1] * m[1] >= A[1][0] * m[0])
I = {1}
report("0C5V cex: I={2} satisfies (1): a_2j = 0 for j not in I", A[1][0] == 0)
report("0C5V cex: I={2} satisfies (2): equality in row 2", -A[1][1] * m[1] == A[1][0] * m[0])
report("0C5V cex: A x_I = (1, 0), not 0", mulvec(A, xI(I, m)) == [1, 0])
report("0C5V cex: dim Ker A = 1 (spanned by (1,1))", 2 - rank(A) == 1 and mulvec(A, [1, 1]) == [0, 0])
report("0C5V cex: printed conclusion fails", not printed_holds(A, m))

# 2. two-sided isolation repair also fails (Opus reader's example)
B = [[-2, 1, 1], [0, 0, 0], [0, 0, 0]]
mb = [1, 1, 1]
report("two-sided variant: hypotheses hold", hyps(B, mb))
gs = good_sets(B, mb, two_sided=True)
report("two-sided variant: only good sets are {} and {1,2,3}",
       sorted(map(sorted, gs)) == [[], [0, 1, 2]])
report("two-sided variant: dim Ker = 2", 3 - rank(B) == 2)
report("two-sided variant: printed-with-two-sided-(1) conclusion fails", not printed_holds(B, mb, True))
report("one-sided printed version also fails on this matrix", not printed_holds(B, mb, False))

# 3. exhaustive domain: n in {1,2,3}, off-diagonal entries in {0,1,2}, diagonal in {-4..0},
#    m in {1,2}^n.
cnt_sym = cnt_pat = cnt_nonsym = fail_sym = fail_pat = fail_nonsym = 0
for n in (1, 2, 3):
    offpos = [(i, j) for i in range(n) for j in range(n) if i != j]
    for diag in product(range(-4, 1), repeat=n):
        for offv in product(range(0, 3), repeat=len(offpos)):
            A = [[0] * n for _ in range(n)]
            for i in range(n):
                A[i][i] = diag[i]
            for (i, j), v in zip(offpos, offv):
                A[i][j] = v
            for m in product((1, 2), repeat=n):
                if not hyps(A, m):
                    continue
                sym = all(A[i][j] == A[j][i] for i in range(n) for j in range(n))
                pat = all((A[i][j] == 0) == (A[j][i] == 0) for i in range(n) for j in range(n))
                h = printed_holds(A, m)
                if sym:
                    cnt_sym += 1
                    fail_sym += (not h)
                if pat:
                    cnt_pat += 1
                    fail_pat += (not h)
                if not pat:
                    cnt_nonsym += 1
                    fail_nonsym += (not h)
report(f"exhaustive domain: symmetric A, printed conclusion holds in all {cnt_sym} cases", fail_sym == 0)
report(f"exhaustive domain: symmetric zero pattern, conclusion holds in all {cnt_pat} cases", fail_pat == 0)
report(f"exhaustive domain: non-symmetric zero pattern, conclusion fails in {fail_nonsym} of {cnt_nonsym} cases (expect > 0)",
       fail_nonsym > 0)
