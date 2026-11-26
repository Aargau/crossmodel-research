"""Exact resultant certificate for finitely many same-minimum support shapes."""

from argparse import ArgumentParser
from math import gcd as integer_gcd

from sympy import Poly, ZZ, degree, expand, factor, gcd, prod, resultant, symbols


h, u, q = symbols("h u q")


def outside_arm(t, other_step):
    return prod(t - k * other_step for k in (1, 2, 3))


def clean_quartic(t):
    return ((t - h) ** 2 - u) * ((t - h) ** 2 - 9 * u)


def arm_determinant(step, other_step):
    entries = [
        outside_arm(k * step, other_step) * clean_quartic(k * step)
        for k in (1, 2, 3)
    ]
    return expand(entries[1] ** 2 - entries[0] * entries[2])


def clean_determinant(second_step, first_step=1):
    knots = (0, first_step, 2 * first_step, 3 * first_step,
             second_step, 2 * second_step, 3 * second_step)

    def symmetric_pair(v):
        return prod((h - knot) ** 2 - v for knot in knots)

    return expand(expand(symmetric_pair(9 * u) - symmetric_pair(u)) / u)


def check_ratios(bound):
    excluded = 0
    collisions = 0
    survivors = []
    for numerator in range(2, bound + 1):
        for denominator in range(1, numerator):
            if integer_gcd(numerator, denominator) != 1:
                continue
            arm_knots = {
                k * step for step in (denominator, numerator) for k in range(4)
            }
            if len(arm_knots) < 7:
                collisions += 1
                continue
            first = arm_determinant(denominator, numerator)
            second = arm_determinant(numerator, denominator)
            clean = clean_determinant(numerator, denominator)
            p = Poly(resultant(first, second, u), h, domain=ZZ)
            t = Poly(resultant(first, clean, u), h, domain=ZZ)
            if gcd(p, t).degree() == 0:
                excluded += 1
            else:
                survivors.append((numerator, denominator))
    print("maximum reduced numerator after exchanging arms =", bound)
    print("arm collisions =", collisions)
    print("excluded by constant gcd =", excluded)
    print("ratios requiring further checks =", survivors)


def check():
    alpha = outside_arm(2, q) ** 2 - outside_arm(1, q) * outside_arm(3, q)
    alpha_expected = (q - 1) ** 2 * (49 * q**2 - 94 * q + 37)
    assert expand(alpha - alpha_expected) == 0

    z = symbols("z")
    inputs = (
        (arm_determinant(1, q), (q - 1) ** 2),
        (arm_determinant(q, 1), q**2 * (q - 1) ** 2),
        (clean_determinant(q), 1),
    )
    degrees = []
    for equation, divisor in inputs:
        equation = Poly(equation.subs(u, z**2), q, h, z)
        reduced = equation.exquo(Poly(divisor, q, h, z))
        degrees.append(reduced.total_degree())
    assert degrees == [10, 10, 12]

    first = arm_determinant(1, 4)
    second = arm_determinant(4, 1)
    clean = clean_determinant(4)
    assert tuple(degree(poly, u) for poly in (first, second, clean)) == (4, 4, 6)
    p = Poly(resultant(first, second, u), h, domain=ZZ)
    t = Poly(resultant(first, clean, u), h, domain=ZZ)
    assert (p.degree(), t.degree()) == (24, 48)
    assert gcd(p.primitive()[1], t.primitive()[1]) == Poly(1, h, domain=ZZ)
    print("alpha(q) =", factor(alpha))
    print("total degrees after the indicated exact divisions =", degrees)
    print("q = 4: degrees in u = (4, 4, 6)")
    print("inner resultant degrees in h =", p.degree(), t.degree())
    print("primitive gcd in Z[h] = 1")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ratio-bound", type=int)
    args = parser.parse_args()
    check()
    if args.ratio_bound is not None:
        check_ratios(args.ratio_bound)
