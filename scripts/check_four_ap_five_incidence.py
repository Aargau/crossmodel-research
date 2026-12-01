"""Exact unrestricted upper bound M_5(5) <= 1715. Python 3 standard library."""

from fractions import Fraction
from itertools import product


N = 3125
R = 1716
ORDER = (0, 1, 3, 2)
PAIR_COEFFICIENTS = (
    (206354, 922, 1000000),
    (-106366, 62872, -59851),
    (49167, 537488, 84053),
    (-291786, 179742, -268529),
    (-710844, -511029, -552115),
)
EDGE_COEFFICIENTS = (625670, 312870, 561, -312870, -312384)


def matching_profiles():
    # Bit 5*a+d identifies the scalar AP with start a and step d.
    incident = [[sum(1 << (5*a+d) for a, d in product(range(5), repeat=2)
                     if (a + j*d) % 5 == x) for x in range(5)] for j in range(4)]
    allowed = [[sum(bits for x, bits in enumerate(leg) if subset & (1 << x))
                for subset in range(32)] for leg in incident]
    forbidden_pairs = []
    for leg in incident:
        for cell in leg:
            edge_ids = [i for i in range(25) if cell & (1 << i)]
            forbidden_pairs.extend((1 << i) | (1 << j) for i in edge_ids for j in edge_ids if i < j)
    # For a fixed triple of masks, cache which of its fourth restrictions are matchings.
    valid = {0: True}
    profiles = set()
    sizes = [s.bit_count() for s in range(32)]
    for a, b, c in product(range(32), repeat=3):
        triples = allowed[0][a] & allowed[1][b] & allowed[2][c]
        for d in range(32):
            edges = triples & allowed[3][d]
            if edges not in valid:
                valid[edges] = not any(edges & pair == pair for pair in forbidden_pairs)
            if valid[edges]:
                profiles.add((sizes[a], sizes[b], sizes[c], sizes[d], edges.bit_count()))
    return profiles


def score(profile):
    k = [profile[i] for i in ORDER]
    e = profile[4]
    t = Fraction(5 * R, N)
    mean_factorial = Fraction(80 * R * (R-1), N * (N-1))
    total = -1000000 * (sum(k) - 4*t)
    total -= 94437 * (sum(x*(x-1) for x in k) - mean_factorial)
    for j, size in enumerate(k):
        if size < 5:
            for d, weight in enumerate(PAIR_COEFFICIENTS[size], start=1):
                total += weight * (k[(j+d) % 4] - t)
        if size:
            total += EDGE_COEFFICIENTS[size-1] * ((N//5)*e - size)
    return total


def main():
    profiles = matching_profiles()
    minimum, at = min((score(p), p) for p in profiles)
    if minimum <= 0:
        raise ArithmeticError((minimum, at))
    print(f"{len(profiles)} admissible profiles, exact minimum score {minimum}, attained at {at}")
    print(f"Every profile has positive score; a matching of {R} rows would have expected score zero.")


if __name__ == "__main__":
    main()
