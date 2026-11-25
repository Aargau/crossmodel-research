"""Modular sieve for twelve distinct expanded exponents in three cubes.

Normalize one progression to 0,1,2,3. The second and third are unordered
progressions over F_p, each identified with its reversal. Search exhaustively
using the two necessary cube ratios of the fixed block to index the others.
"""
from argparse import ArgumentParser
from collections import defaultdict
from math import isqrt, prod


def run(p):
    if p < 13 or any(p%i == 0 for i in range(2, isqrt(p)+1)):
        raise ValueError("use a prime >= 13")
    inverse = [0] + [pow(k, -1, p) for k in range(1, p)]
    base = (0, 1, 2, 3)
    blocks = []
    index = defaultdict(list)
    for gap in range(1, (p+1)//2):
        for start in range(p):
            block = tuple((start+k*gap)%p for k in base)
            if min(block) <= 3:
                continue
            vals = [prod(x-e for e in block)%p for x in base]
            r = [vals[i]**2*inverse[vals[i-1]*vals[i+1]%p]%p for i in (1,2)]
            key = tuple(r)
            index[key].append(len(blocks))
            blocks.append((block, inverse[r[0]], inverse[r[1]]))
    survivors = 0
    candidates = 0
    for z in [None, *range(4, p)]:
        l = [1 if z is None else (x-z)%p for x in base]
        targets = [l[i]**2*inverse[l[i-1]*l[i+1]%p]%p for i in (1,2)]
        for idx, (left, inv1, inv2) in enumerate(blocks):
            key = (targets[0]*inv1%p, targets[1]*inv2%p)
            for idx2 in index.get(key, ()):
                if idx2 <= idx:
                    continue
                right = blocks[idx2][0]
                if any(x in left for x in right):
                    continue
                candidates += 1
                nodes = base + left + right
                def passes(block):
                    coeffs = [(1 if z is None else x-z) *
                              inverse[prod(x-e for e in nodes if x!=e)%p] %p
                              for x in block]
                    a,b,c,d = coeffs
                    return ((b*b-3*a*c)%p == 0 and (c*c-3*b*d)%p == 0)
                if passes(left) and passes(right):
                    survivors += 1
                    if survivors <= 5:
                        print("survivor", left, right, z)
    print("prime", p, "candidate triples and projective numerators", candidates,
          "survivors", survivors)
    return survivors


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int)
    run(parser.parse_args().prime)
