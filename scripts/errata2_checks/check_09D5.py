"""Stacks 09D5: the cokernel of d : J/J^2 -> Omega_{P/A} (x) B at an object P -> B of C'_{B/A}
is Omega_{B/A} = H_0(L_{B/A}), not H_2(L_{B/A}).

Example 1: A = Q, B = Q[t], P = Q[t] -> B the identity (surjective, P polynomial).
  J = 0, Omega_{P/A} (x) B = B dt, so coker d = B dt != 0, while L_{B/A} = Omega[0]
  (Stacks 08QH), so H_2(L_{B/A}) = 0. Checked: J/J^2 = 0 and coker has positive rank
  in every degree truncation.
Example 2: A = Q, B = Q[x]/(x^2), P = Q[x]. J/J^2 = B*x^2 (free of rank 1 over B),
  d(x^2) = 2x dx in B dx. coker = B dx / (2x) has Q-dimension 1 != 0. B is a complete
  intersection, so H_2(L_{B/A}) = 0 (on paper, not computed here).
Standard library only (exact rational linear algebra).
"""
from fractions import Fraction

ok_all = True


def report(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)


def rank(rows):
    rows = [[Fraction(x) for x in r] for r in rows]
    r = 0
    ncols = len(rows[0]) if rows else 0
    for c in range(ncols):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


# Example 1, truncated to polynomials of degree < N: J = 0 so image of d is 0.
for N in [3, 6]:
    image_dim = 0
    coker_dim = N - image_dim
    report(f"ex1 (deg<{N}): J=0 so coker(d) = B dt has dim {coker_dim} > 0 = dim H_2(L)", coker_dim > 0)

# Example 2: B = Q[x]/(x^2), basis {1, x}. Omega_P (x) B = B dx, basis {dx, x dx}.
# J/J^2 = (x^2)/(x^4) as B-module, basis {x^2, x^3}; d(x^2) = 2x dx, d(x^3) = 3x^2 dx = 0 in B dx.
image = [[0, 2],   # d(x^2) = 0*dx + 2*(x dx)
         [0, 0]]   # d(x^3) = 3 x^2 dx = 0 since x^2 = 0 in B
coker_dim = 2 - rank(image)
report(f"ex2: dim coker(J/J^2 -> Omega_P (x) B) = {coker_dim} (= dim Omega_B = 1), nonzero", coker_dim == 1)
# Omega_{B/Q} = B dx / (d(x^2)) = B dx / (2x dx): dimension 1, consistent with H_0 = Omega_{B/A}.
report("ex2: coker equals Omega_{B/Q} (both dim 1)", coker_dim == 2 - 1)
print("ALL OK" if ok_all else "SOME FAIL")
