"""Check the order aO1Kb2LM3cN with four pure equations and one explicit ratio."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import prod

import check_sparse_cube_eleven_overlaps as overlap
import check_sparse_cube_same_minimum as base


ORDER = "aO1Kb2LM3cN"
NODES, ARMS, _ = overlap.geometry(0, 1)
V0, V1, V2, V3, V4 = (
    (1, 2, 1, 1), (2, 3, 2, 2), (2, 3, 3, 1),
    (4, 6, 6, 3), (5, 9, 9, 3),
)
# The relative interiors of two tetrahedra and their common triangle.
# The direct derivation in the accompanying note includes all strict orders.
CELLS = ((V0, V1, V2, V3), (V0, V2, V3), (V0, V2, V3, V4))


def ratio_factors():
    # RA^4 * RB^(-1) * RC^2, where RC uses the last three C indices.
    powers = Counter()
    for arm, left, mid, right, exponent in (
        (ARMS[0], "1", "2", "3", 4),
        (ARMS[1], "a", "b", "c", -1),
        (ARMS[2], "L", "M", "N", 2),
    ):
        l, m, r = (arm.index(k) for k in (left, mid, right))
        for label, power in ((left, m-r), (mid, r-l), (right, l-m)):
            for other in ORDER:
                if other not in arm:
                    pair = tuple(sorted((label, other), key=ORDER.index))
                    powers[pair] += exponent * power
    collision = {}
    exterior = []
    for (left, right), power in powers.items():
        if not power:
            continue
        diff = base.difference(NODES[right], NODES[left])
        distance = base.dot(diff, V0)
        assert distance >= 0
        if distance:
            exterior.append((diff, power))
        else:
            collision[(left, right)] = power
    assert collision == {("b", "2"): 5, ("2", "L"): 6,
                         ("1", "K"): -4, ("b", "L"): -5}
    assert sum(k for _, k in exterior) == -2
    assert len(exterior) == 28
    assert sum(abs(k) for _, k in exterior) == 130
    assert prod(Fraction(base.dot(f, V0))**k for f, k in exterior) == Fraction(1638400, 243)
    return exterior


EXTERIOR = ratio_factors()


@lru_cache(maxsize=2048)
def corner_data(rays, point):
    weights = [Fraction(1)]
    for t in point:
        weights.append(weights[-1] * t)
    params = tuple(base.dot(weights, col) for col in zip(*rays))
    a, b, s, r = params
    x, u, v = 2*a-b, s+r-2*a, 3*a-s-2*r
    assert a > 0 and min(x, u, v) >= 0
    # With a zero denominator both numerator and denominator vanish.
    # Such corners carry weight zero in fractional interpolation.
    x_share = x / (x+u) if x+u else Fraction(0)
    u_share = u / (2*u+v) if 2*u+v else Fraction(0)
    distances = tuple(base.dot(diff, params) / a for diff, _ in EXTERIOR)
    assert min(distances) >= 0
    return distances, u/a, x_share, u_share


def ratio_below_one(rays, box):
    samples = (corner_data(rays, point) for point in product(*box))
    distances, normalized_u, x_share, u_share = zip(*samples)
    upper = max(normalized_u)**2 * max(x_share)**5 * max(u_share)**4
    for column, (_, power) in zip(zip(*distances), EXTERIOR):
        bound = max(column) if power > 0 else min(column)
        if power < 0 and bound == 0:
            return False
        upper *= bound**power
    return upper < 1


def verify_box(forms, rays, box, depth, limit, counts):
    opened = tuple(lo == 0 for lo, hi in box)
    if any(base.strictly_one_sign(*form, opened) for form in forms):
        counts["Bernstein"] += 1
        return True
    if ratio_below_one(rays, box):
        counts["explicit ratio"] += 1
        return True
    if depth >= limit or not box:
        print("unresolved", rays, box, flush=True)
        return False
    axis = depth % len(box)
    lo, hi = box[axis]
    mid = (lo+hi)/2
    left, right = zip(*(base.halve(form, axis) for form in forms))
    return (verify_box(left, rays, box[:axis]+((lo, mid),)+box[axis+1:],
                       depth+1, limit, counts)
            and verify_box(right, rays, box[:axis]+((mid, hi),)+box[axis+1:],
                           depth+1, limit, counts))


def check(depth_limit):
    pure = overlap.equations(0, 1, NODES, ARMS)[:4]
    assert len(pure) == 4
    assert set(CELLS) == set(overlap.open_simplices(ORDER, NODES))
    counts = Counter()
    for cell in CELLS:
        polys = [base.coefficients(eq, cell) for eq in pure]
        for perm in permutations(range(len(cell))):
            forms = []
            opened = (True,) * (len(cell)-1)
            counts["charts"] += 1
            for poly in polys:
                form = base.bernstein(poly, perm)
                if base.strictly_one_sign(*form, opened):
                    counts["Bernstein"] += 1
                    break
                forms.append(form)
            else:
                rays = tuple(cell[j] for j in perm)
                box = ((Fraction(0), Fraction(1)),) * len(opened)
                if not verify_box(forms, rays, box, 0, depth_limit, counts):
                    return False
    print("excluded", ORDER, dict(counts))
    return True


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, default=45)
    raise SystemExit(0 if check(parser.parse_args().depth) else 1)
