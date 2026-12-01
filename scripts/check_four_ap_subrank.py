"""Check a sufficient condition in CVZ Theorem 1.2.4 using exact arithmetic.

Run with Python and SymPy, optionally followed by the primes to test.
The default checks the four cases in the Mythos referee report.

Let h be the maximum entropy on the bottom support with uniform one-leg
marginals. For rank-two relations, CVZ Lemma 3.5.1 gives H(Q) <= 2h-log2(p).
For rank one, Theorem 1.2.4 requires 2H(Q) <= 3h-log2(p). Every eligible
direction has coordinate sum zero and a zero coordinate. Short primitive
directions are therefore exactly digit swaps. Every other direction has a
coordinate of absolute size at least two, giving the fiber bound below.
All feasibility and entropy comparisons in this script use exact rationals.

CVZ's monomial restrictions give induced diagonals of the bottom support,
independently of coefficient field. Keep one class of matched words with
the same four total leg degrees. There are at most (m*(p-1)+1)^4 classes.
Every surviving mixed tuple has the minimal possible total degree, hence
is on the bottom face in every coordinate. This lifts the diagonal to the
full moment tensor at polynomial cost.
"""

from collections import Counter
from itertools import combinations, product
import sys

from sympy import Matrix, Rational, isprime


def bottom_support(p):
    # On the bottom layer, only a^(p-1) d^(p-1) survives summing over F_p^2.
    # Precompute the moment directly, with t=a/d when d is nonzero.
    # The contribution from d=0 is -1 since the total degree is 2(p-1).
    powers = [[pow(a, i, p) for i in range(p)] for a in range(p)]
    rows = []
    for x, y, z in product(range(p), repeat=3):
        w = 2 * (p - 1) - x - y - z
        if 0 <= w < p:
            # Each nonzero d contributes the same sum, repeated p-1 times.
            value = -1 - sum(powers[t][x] * powers[(t + 1) % p][y]
                             * powers[(t + 2) % p][z] * powers[(t + 3) % p][w]
                             for t in range(p))
            if value % p:
                rows.append((x, y, z, w))
    return rows


def certify(p):
    if p < 5 or not isprime(p):
        raise ValueError("The label alphabet must have prime size at least 5.")
    support = bottom_support(p)
    # A has one column for each support entry. Form AA^T by counting directly.
    gram = [[0] * (4 * p) for _ in range(4 * p)]
    for x in support:
        indices = [i * p + digit for i, digit in enumerate(x)]
        for i, j in product(indices, repeat=2):
            gram[i][j] += 1
    gram = Matrix(gram)
    basis = list(gram.rref(pivots=True)[1])
    uniform = Rational(1, p)
    potentials = gram.extract(basis, basis).inv(method="DM") * Matrix([uniform] * len(basis))
    full = [0] * (4 * p)
    for index, value in zip(basis, potentials):
        full[index] = value
    weights = [sum(full[i * p + digit] for i, digit in enumerate(x)) for x in support]
    assert min(weights) >= 0
    assert gram * Matrix(full) == Matrix([uniform] * (4 * p))
    collision = sum(w * w for w in weights)

    # A primitive rank-one direction with max norm 1 swaps two digits.
    # Its relation fixes the other two. Count ordered pairs including repeats.
    pair_counts = []
    for i, j in combinations(range(4), 2):
        fibers = Counter((x[i], x[j]) for x in support)
        pair_counts.append(sum(size * size for size in fibers.values()))
    max_pairs = max(pair_counts)
    # h >= -log2(collision). H(Q) <= log2(max_pairs) for swaps,
    # and H(Q) <= h + log2((p+1)/2) for all longer primitive directions.
    short = p * max_pairs**2 * collision**3
    long = p * ((p + 1) // 2)**2 * collision
    assert short <= 1 and long <= 1, (p, short, long)
    print(f"p={p}  support={len(support)}  R={max_pairs}  collision={collision}"
          f"  short={float(short):.6f}  long={float(long):.6f}  PASS", flush=True)


if __name__ == "__main__":
    for prime in map(int, sys.argv[1:] or [5, 7, 11, 13]):
        certify(prime)
