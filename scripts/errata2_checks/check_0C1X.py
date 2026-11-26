"""Checks for Stacks 0C1X (curves-lemma-multicross), batch F05. Standard library only.
The multicross ring (equation-multicross) on n branches is
A_n = {(f_1..f_n) in k[[t]]^n : f_1(0) = ... = f_n(0)}, with normalization k[[t]]^n.
The delta invariant is dim_k(k[[t]]^n / A_n) = n - 1 (the section's own count). Check this as a
codimension of linear conditions on the truncation mod t^N (the conditions only touch constant
terms), over F_2, for n = 1..6: the n = 1 case is k[[t]], codimension 0 = (1 branch) - 1, which is
exactly the nonsingular configuration where clause (2) of 0C1X holds while Definition 0C1W
(n >= 2) makes clause (1) fail."""


def report(name, ok):
    print(f"{'ok' if ok else 'FAIL'}: {name}")


def rank_mod2(rows):
    rows = [r[:] for r in rows]
    r = 0
    nc = len(rows[0]) if rows else 0
    for c in range(nc):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


Ntr = 4
for n in range(1, 7):
    dim_total = n * Ntr
    # linear conditions f_1(0) - f_i(0) = 0, coordinates (branch b, coefficient of t^d) at b*Ntr + d
    conds = []
    for i in range(1, n):
        row = [0] * dim_total
        row[0] = 1
        row[i * Ntr] ^= 1
        conds.append(row)
    codim = rank_mod2(conds) if conds else 0
    report(f"n={n}: codim of A_n in k[[t]]^n (mod t^{Ntr}) is n-1 = {n-1}", codim == n - 1)
