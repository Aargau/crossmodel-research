"""Lead certificate: M(n) <= floor(1 + 9(5^n - 1)/16); in particular M(5) <= 1758 < 1768.

Part A (the only computational input to the proof): for all B_0..B_3 subsets of F_5 with
  0 in every B_j, if the scalar progressions P = {(b,h): b+j*h in B_j for all j} are
  pairwise distinct in every leg (b+j*h != b'+j*h' for distinct members, each j),
  then |B_0|+|B_1|+|B_2|+|B_3| <= 13.
Part B (sanity, not part of the proof): on real induced matchings, check the exact
  double-counting identity  sum_{row,v!=0} sum_j |B_j| = 4 r ((N-1) + 4(r-1)),
  admissibility of every rooted line profile, and the resulting inequality.
Written with set arithmetic, independent of lead_rooted1d.py (bitmasks).
"""
import random
from fractions import Fraction
from itertools import combinations, product


def part_a():
    rest = [1, 2, 3, 4]
    subsets = [frozenset((0,) + c) for k in range(5) for c in combinations(rest, k)]
    assert len(subsets) == 16
    worst = 0
    checked = admissible = 0
    for B in product(subsets, repeat=4):
        checked += 1
        P = [(b, h) for b in range(5) for h in range(5)
             if all((b + j * h) % 5 in B[j] for j in range(4))]
        assert (0, 0) in P
        if any(len({(b + j * h) % 5 for b, h in P}) != len(P) for j in range(4)):
            continue
        admissible += 1
        worst = max(worst, sum(map(len, B)))
    print(f"Part A: {checked} configurations, {admissible} admissible, max total size = {worst}")
    assert worst == 13
    return worst


def add(x, y, c=1):
    return tuple((p + c * q) % 5 for p, q in zip(x, y))


def is_induced(n, rows):
    cols = [set() for _ in range(4)]
    for a, d in rows:
        for j in range(4):
            w = add(a, d, j)
            if w in cols[j]:
                return None
            cols[j].add(w)
    cnt = 0
    for x in cols[0]:
        for y in cols[1]:
            d = add(y, x, -1)
            if add(x, d, 2) in cols[2] and add(x, d, 3) in cols[3]:
                cnt += 1
    return cols if cnt == len(rows) else None


def part_b(n, rows, label):
    cols = is_induced(n, rows)
    assert cols is not None, "not an induced matching"
    r, N = len(rows), 5 ** n
    total = 0
    mx = 0
    for a, d in rows:
        for v in product(range(5), repeat=n):
            if not any(v):
                continue
            B = [frozenset(s for s in range(5) if add(add(a, d, j), v, s) in cols[j]) for j in range(4)]
            P = [(b, h) for b in range(5) for h in range(5)
                 if all((b + j * h) % 5 in B[j] for j in range(4))]
            assert all(len({(b + j * h) % 5 for b, h in P}) == len(P) for j in range(4))
            s = sum(map(len, B))
            assert s <= 13
            mx = max(mx, s)
            total += s
    assert total == 4 * r * ((N - 1) + 4 * (r - 1))
    assert 16 * (r - 1) <= 9 * (N - 1)
    print(f"Part B [{label}]: n={n} r={r}: identity ok, all {r*(N-1)} rooted profiles admissible, max profile size {mx}")


def greedy(n, seed):
    rng = random.Random(seed)
    G = list(product(range(5), repeat=n))
    rows = []
    cand = [(a, d) for a in G for d in G]
    rng.shuffle(cand)
    for a, d in cand[:400]:
        if is_induced(n, rows + [(a, d)]) is not None:
            rows.append((a, d))
    return rows


if __name__ == "__main__":
    K = part_a()
    one = [((x,), (0,)) for x in range(3)]
    part_b(1, one, "constant rows on {0,1,2}")
    two = [((x, y), (0, 0)) for x in range(3) for y in range(3)]
    part_b(2, two, "square of 1D example")
    three = [((x, y, z), (0, 0, 0)) for x in range(3) for y in range(3) for z in range(3)]
    part_b(3, three, "cube of 1D example")
    for seed in range(3):
        part_b(2, greedy(2, seed), f"greedy random seed {seed}")
    for n, need in zip(range(1, 6), (5, 20, 89, 397, 1768)):
        N = 5 ** n
        b = 1 + Fraction((K - 4) * (N - 1), 16)
        fl = b.numerator // b.denominator
        print(f"n={n}: M(n) <= floor({b}) = {fl}; rows needed {need}; excluded: {fl < need}")
