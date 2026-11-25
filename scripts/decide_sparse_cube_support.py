"""Decide order-ten contact on three prescribed pairs of integer exponents."""
from fractions import Fraction
from math import comb, prod


def reconstruct(block, known):
    """Extend three or four known, nonzero entries to a binomial cube up to scale."""
    for k in range(3):
        e, f = block[k:k + 2]
        if e in known and f in known:
            if not known[e] or not known[f]:
                return None
            ratio = Fraction((k + 1) * known[f], (3 - k) * known[e])
            weight = known[e] / (comb(3, k) * ratio**k)
            coeffs = {x: weight * comb(3, j) * ratio**j for j, x in enumerate(block)}
            if all(coeffs[x] == y for x, y in known.items()):
                return weight, ratio
            return None
    raise ValueError("need at least three unshared positions")


def decide(pairs):
    """Return rational (weight, ratio) per pair, or None if no witness exists.

    Each returned term is weight * (X^a + ratio * X^b)^3.
    All three weights may be scaled by one common nonzero constant.
    """
    if len(pairs) != 3 or any(not 0 <= a < b for a, b in pairs):
        raise ValueError("expected three increasingly ordered exponent pairs")
    blocks = [tuple(3*a + j*(b-a) for j in range(4)) for a, b in pairs]
    nodes = set().union(*blocks)
    if len(nodes) <= 10:
        return None
    weights = {x: Fraction(1, prod(x-y for y in nodes if y != x)) for x in nodes}
    coeff = dict(weights)
    if len(nodes) == 12:
        a, b, c, d = blocks[0]
        h = b - a
        left = weights[b]**2 - 3*weights[a]*weights[c]
        right = weights[c]**2 - 3*weights[b]*weights[d]
        if bool(left) != bool(right):
            return None
        if left:
            sq_b = -3*weights[a]*weights[c]*h*h / left
            sq_c = -3*weights[b]*weights[d]*h*h / right
            z = (sq_b - sq_c + c*c - b*b) / (2*h)
            coeff = {x: w*(x-z) for x, w in weights.items()}
    multiplicities = {x: sum(x in block for block in blocks) for x in nodes}
    reconstructed = dict.fromkeys(nodes, 0)
    terms = []
    for block in blocks:
        known = {x: coeff[x] for x in block if multiplicities[x] == 1}
        result = reconstruct(block, known)
        if result is None:
            return None
        weight, ratio = result
        terms.append(result)
        for j, x in enumerate(block):
            reconstructed[x] += weight * comb(3, j) * ratio**j
    return terms if reconstructed == coeff else None

if __name__ == "__main__":
    from argparse import ArgumentParser
    from collections import Counter
    from itertools import combinations
    from math import gcd

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=24)
    limit = parser.parse_args().limit
    pairs = list(combinations(range(limit + 1), 2))
    categories = Counter()
    found = 0
    for index, first in enumerate(pairs):
        if first[0] != 0:
            break
        for second, third in combinations(pairs[index+1:], 2):
            if gcd(first[1], *second, *third) != 1:
                continue
            triple = (first, second, third)
            n_nodes = len({3*a + j*(b-a) for a, b in triple for j in range(4)})
            categories[max(10, n_nodes)] += 1
            result = decide(triple)
            if result is not None:
                found += 1
                print("witness", triple, result)
    print("nodes (10 means at most 10):", sorted(categories.items()))
    print("normalized triples", sum(categories.values()), "witnesses", found)
