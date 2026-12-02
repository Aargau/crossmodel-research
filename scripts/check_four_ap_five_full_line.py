"""Verify the full-affine-line case of the dimension-five bound 1488."""

from fractions import Fraction
from itertools import combinations

from check_four_ap_five_incidence import matching_profiles


WEIGHTS = (
    (500, 67, (), (-98, -82, -77, -62), -79, (-3, -7, 0)),
    (500, 64, (-57, -44, -40, -31, -25), (-91, -79, -74, -62), 0, (-1, -6, 0)),
    (1000, 128, (-71, -57, -52, -41, -33), (-182, -155, -146, -124), 0, (0, -10, -1)),
    (5000, 638, (-255, -207, -191, -156, -124), (), 0, (0, -51, 0)),
)


def main():
    r, q = 1489, 625
    mu = Fraction(r, q)
    profiles = matching_profiles()
    expected = (Fraction(433, 125), Fraction(186, 125),
                Fraction(2163, 625), Fraction(362, 125))
    for h, (a, b, u, v, w, corrections) in enumerate(WEIGHTS, start=1):
        # Pad the lookups so index is the fibre size, including at zero.
        u, v = (0, *u), (0, *v)
        lowest = None
        for full in combinations(range(4), h):
            rest = [j for j in range(4) if j not in full]
            for *k, e in profiles:
                if any(k[j] == 5 for j in rest):
                    continue
                scores = []
                for pivot in full:
                    if k[pivot] == 5:
                        value = a + b*(e - Fraction(5, q))
                        value += h*sum(k[j]*u[k[j]] for j in full if j != pivot)
                        value += sum(k[j]*v[k[j]] for j in rest)
                        scores.append(value)
                if e:
                    value = -a - mu*sum(v[k[j]] for j in rest)
                    if h > 1:
                        value -= mu*(h-1)*sum(u[k[j]] for j in full)
                    if h == 1:
                        value += w*(1 - mu/k[full[0]])
                    for j, size in enumerate(k):
                        if size == 3 or size == 5:
                            coefficient = corrections[(size == 5) if j in full else 2]
                            value += coefficient*(size*(e == 1) + (size == 3 and e == 3) - 1)
                    scores.append(value)
                if scores and (lowest is None or min(scores) < lowest):
                    lowest = min(scores)
        if lowest != expected[h-1]:
            raise ArithmeticError((h, lowest, expected[h-1]))
        print(f"{h} column(s) with a full line: minimum score {lowest} > 0")


if __name__ == "__main__":
    main()
