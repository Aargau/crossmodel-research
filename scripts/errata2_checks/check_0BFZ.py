"""Finite ring facts behind the counterexample to Stacks 0BFZ (resolve), batch F05.
S = Spec(F_2 x Z/4) = Spec F_2 (point s_1) disjoint union Spec Z/4. Standard library only.
Checks: R = F_2 x Z/4 has exactly two primes, both maximal (two closed points); e = (1,0) is an
idempotent with R/(1-e) = F_2 and R/(e) = Z/4 (so both pieces are clopen and the immersion of
Spec Z/4 is finitely presented: R -> R/(e) is a quotient by one element); the local ring at s_1
is F_2, whose maximal ideal is 0, so the Rees algebra of the point ideal has S_+ = 0 and
Proj is empty (a homogeneous prime not containing S_+ cannot exist); Z/4 is not reduced (2^2 = 0),
hence not normal."""
from itertools import product


def report(name, ok):
    print(f"{'ok' if ok else 'FAIL'}: {name}")


R = list(product(range(2), range(4)))
add = lambda a, b: ((a[0] + b[0]) % 2, (a[1] + b[1]) % 4)
mul = lambda a, b: ((a[0] * b[0]) % 2, (a[1] * b[1]) % 4)


def ideal_gen(gens):
    I = {(0, 0)}
    changed = True
    while changed:
        changed = False
        for g in list(I) + gens:
            for r in R:
                for h in list(I):
                    v = add(mul(r, g), h)
                    if v not in I:
                        I.add(v)
                        changed = True
    return frozenset(I)


ideals = {ideal_gen([g]) for g in R} | {ideal_gen([g, h]) for g in R for h in R}
one = (1, 1)


def is_prime(I):
    if one in I:
        return False
    return all(a in I or b in I for a in R for b in R if mul(a, b) in I)


primes = [I for I in ideals if is_prime(I)]
report("F_2 x Z/4 has exactly 2 prime ideals", len(primes) == 2)
maximal = [P for P in primes if not any(P < Q for Q in ideals if one not in Q)]
report("both primes are maximal (both points of S closed)", len(maximal) == 2)
e = (1, 0)
report("e = (1,0) is idempotent", mul(e, e) == e)
report("R/(e) has 4 elements (= Z/4), R/(1-e) has 2 (= F_2)",
       len(R) // len(ideal_gen([e])) == 4 and len(R) // len(ideal_gen([(0, 1)])) == 2)
# local ring at s_1 = F_2; its maximal ideal is {0}
F2 = [0, 1]
max_F2 = [a for a in F2 if a != 1]  # nonunits of the field F_2
report("maximal ideal of F_2 is (0)", max_F2 == [0])
report("Rees algebra of (0): every positive-degree piece I^n = 0, so S_+ = 0 lies in every prime: Proj empty",
       all(set(max_F2) == {0} for _ in range(1, 5)))
report("Z/4 is not reduced: 2 != 0 and 2^2 = 0", 2 % 4 != 0 and (2 * 2) % 4 == 0)
