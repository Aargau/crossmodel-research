"""Rank-order certificate for opposite endpoint overlaps in three binomial cubes."""
from itertools import combinations, product


def possible_signs(positions, missing):
    # At rank h the barycentric coefficient has sign (-1)^h.
    return [
        (initial, step) for initial, step in product(range(2), repeat=2)
        if all((initial + step*k) % 2 == rank % 2
               for k, rank in enumerate(positions) if k != missing)
    ]


def candidate_orders():
    for c in combinations(range(11), 4):
        d = tuple(h for h in range(11) if h not in c)
        a, b = d[3:], d[:4]
        sa, sb, sc = possible_signs(a, 0), possible_signs(b, 3), possible_signs(c, None)
        if not (sa and sb and sc):
            continue
        if not (any(u == a[0] % 2 for u, v in sa)
                or any((u + 3*v) % 2 == a[0] % 2 for u, v in sb)):
            continue
        intervals = ((a[1], a[3], c), (b[0], b[2], c),
                     (c[0], c[2], d), (c[1], c[3], d))
        if all(any(lo < h < hi for h in outside) for lo, hi, outside in intervals):
            yield a, b, c


if __name__ == "__main__":
    orders = tuple(candidate_orders())
    assert orders == (
        ((5, 6, 9, 10), (0, 3, 4, 5), (1, 2, 7, 8)),
        ((5, 6, 7, 10), (0, 1, 4, 5), (2, 3, 8, 9)),
    )
    for a, b, c in orders:
        print("A", a, "B", b, "C", c)
