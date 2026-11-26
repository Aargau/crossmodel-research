"""Exact necessary-condition screen for C011. No third-party dependencies."""
from collections import Counter
from itertools import combinations
from math import gcd, lcm, prod
from argparse import ArgumentParser


def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])


def quad(u, v):
    # Coefficients in the ordered variables B^2, BA, A^2.
    return (1, u+v, u*v)


def screen(blocks):
    nodes = set().union(*blocks)
    if len(nodes) <= 10:
        return "at most 10 terms"
    den = {x: prod(x-y for y in nodes if y != x) for x in nodes}
    scale = lcm(*den.values())
    w = {x: scale//dx for x, dx in den.items()}
    if len(nodes) == 11:
        # At most one overlap. A block disjoint from the other two exists.
        for block in blocks:
            if any(len(set(block).intersection(other)) for other in blocks if other != block):
                continue
            a, b, c, d = (w[x] for x in block)
            if b*b != 3*a*c or c*c != 3*b*d:
                return "11 excluded"
        return "11 unresolved"
    rows = []
    for block in blocks:
        for a, b, c in (block[:3], block[1:]):
            rows.append(tuple(w[b]**2*i - 3*w[a]*w[c]*j
                              for i, j in zip(quad(b, b), quad(a, c))))
    nonzero = [r for r in rows if any(r)]
    if nonzero:
        for r in nonzero[1:]:
            normal = cross(nonzero[0], r)
            if any(normal):
                if any(sum(i*j for i, j in zip(normal, s)) for s in rows):
                    return "12 rank 3 excluded"
                u, v, t = normal
                if v*v != u*t:
                    return "12 conic excluded"
                break
    return "12 unresolved"


def run(limit):
    # A 3-term-or-fewer total of distinct input monomial pairs with a repeat
    # or with a singleton produces at most 10 terms in the sum of cubes.
    pairs = list(combinations(range(limit+1), 2))
    blocks = {(a, b): tuple(3*a+k*(b-a) for k in range(4)) for a,b in pairs}
    counts = Counter()
    for triple in combinations(pairs, 3):
        if triple[0][0] != 0:  # divide every input by a common monomial
            continue
        if gcd(*(x for pair in triple for x in pair)) > 1:  # substitute X^g
            continue
        result = screen([blocks[pair] for pair in triple])
        counts[result] += 1
        if result.endswith("unresolved") and counts[result] <= 3:
            print(result, triple)
    print("maximum input degree", limit, "normalized support triples", sum(counts.values()))
    for label in sorted(counts):
        print(label, counts[label])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=18)
    run(parser.parse_args().limit)
