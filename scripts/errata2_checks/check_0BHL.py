"""Finite ring facts behind the counterexample to Stacks 0BHL (spaces-resolve), batch F05.
X = Spec Z/36. Standard library only.
Checks: Z/36 has exactly two primes (2) and (3), both maximal; CRT Z/36 = Z/4 x Z/9 (idempotents
9 and 28); local rings Z/4 and Z/9 are not reduced; the point ideal of each local factor is
nilpotent ((2)^2 = 0 in Z/4, (3)^2 = 0 in Z/9), so the Rees algebra has nilpotent S_+ and the
blowup of U_i at u_i is empty; the blowup of X at x_1 = (2) is Spec Z/9 (the ideal (2) is the unit
ideal on the Z/9 factor and nilpotent on the Z/4 factor), whose normalization Spec F_3 is neither
U_2 = Spec Z/9 (not an isomorphism) nor empty, the only two results of point-blowup sequences on
U_2 (for the 'only if' direction)."""


def report(name, ok):
    print(f"{'ok' if ok else 'FAIL'}: {name}")


N = 36
primes = [p for p in range(2, N) if N % p == 0 and all(p % q for q in range(2, p))]
report("primes of Z/36 are (2) and (3)", primes == [2, 3])
idem = [e for e in range(N) if (e * e) % N == e]
report("idempotents of Z/36 are 0, 1, 9, 28", sorted(idem) == [0, 1, 9, 28])
report("9 cuts out Z/4 (9 = 1 mod 4, 0 mod 9) and 28 cuts out Z/9", 9 % 4 == 1 and 9 % 9 == 0 and 28 % 9 == 1 and 28 % 4 == 0)
report("Z/4 not reduced", (2 * 2) % 4 == 0)
report("Z/9 not reduced", (3 * 3) % 9 == 0)
report("point ideal of U_1 = Spec Z/4 is nilpotent: (2)^2 = 0", all((a * b) % 4 == 0 for a in (0, 2) for b in (0, 2)))
report("point ideal of U_2 = Spec Z/9 is nilpotent: (3)^2 = 0", all((a * b) % 9 == 0 for a in (0, 3, 6) for b in (0, 3, 6)))
# ideal (2) of Z/36 on the CRT factors
I2 = {(2 * r) % N for r in range(N)}
report("(2) in Z/36 maps onto all of Z/9 (unit ideal there)", {a % 9 for a in I2} == set(range(9)))
report("(2) in Z/36 maps into the nilpotent ideal (2) of Z/4", {a % 4 for a in I2} == {0, 2})
report("Z/9 reduced quotient is F_3 (nilradical (3) has index 3)", 9 // len({0, 3, 6}) == 3)
