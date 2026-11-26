"""Certify eleven-node overlap patterns on ascending real progressions."""
from fractions import Fraction
from itertools import combinations, permutations
from collections import Counter
from math import gcd

import check_sparse_cube_same_minimum as certificate


def geometry(i, j):
    A = "123"[:i] + "O" + "123"[i:]
    B = "abc"[:j] + "O" + "abc"[j:]
    C = "KLMN"
    nodes = {k: (n-i, 0, 0, 0) for n, k in enumerate(A)}
    nodes.update({k: (0, n-j, 0, 0) for n, k in enumerate(B)})
    nodes.update({k: (0, 0, 1, n) for n, k in enumerate(C)})
    # A second A/B collision is exactly b/a = (k-i)/(l-j) > 0.
    walls = sorted({Fraction(k-i, l-j) for k in range(4) for l in range(4)
                    if (k-i)*(l-j) > 0})
    endpoints = [Fraction(0), *walls]
    samples = [(low+high)/2 for low, high in zip(endpoints, walls)] + [endpoints[-1]+1]
    if i == j:
        samples = [ratio for ratio in samples if ratio > 1]
    return nodes, (A, B, C), samples


def candidate_orders(i, j, nodes, arms, ratios):
    A, B, C = arms
    for ratio in ratios:
        ab = sorted(A + B.replace("O", ""), key=lambda k: nodes[k][0] + ratio*nodes[k][1])
        for slots in combinations(range(11), 4):
            shared, clear = iter(ab), iter(C)
            order = "".join(next(clear) if n in slots else next(shared) for n in range(11))
            a, b, c = [tuple(map(order.index, group)) for group in arms]
            sa = certificate.possible_signs(a, i)
            sb = certificate.possible_signs(b, j)
            if not (sa and sb and certificate.possible_signs(c, None)):
                continue
            if not any((initial+k*step) % 2 == a[i] % 2
                       for k, options in ((i, sa), (j, sb)) for initial, step in options):
                continue
            pa, pb = a[:i]+a[i+1:], b[:j]+b[j+1:]
            intervals = ((a, pa[0], pa[-1]), (b, pb[0], pb[-1]),
                         (c, c[0], c[2]), (c, c[1], c[3]))
            if all(any(n not in arm for n in range(lo+1, hi)) for arm, lo, hi in intervals):
                yield order


def open_simplices(order, nodes):
    # Parameterized counterpart of the frozen same-minimum cone construction.
    inequalities = [certificate.primitive(certificate.difference(nodes[h], nodes[l]))
                    for l, h in zip(order, order[1:])]
    rays = set()
    for rows in combinations(inequalities, 3):
        ray = certificate.normal(rows)
        if not any(ray):
            continue
        values = [certificate.dot(ray, f) for f in inequalities]
        if min(values) >= 0:
            rays.add(ray)
        elif max(values) <= 0:
            rays.add(tuple(-x for x in ray))
    if not rays or any(all(certificate.dot(r, f) == 0 for r in rays) for f in inequalities):
        return []
    rays = sorted(rays)
    faces = {frozenset(i for i, r in enumerate(rays) if certificate.dot(r, f) == 0)
             for f in inequalities}
    facets = [f for f in faces if len(f) >= 3]
    tetrahedra = {(0, min(f), *sorted(f & g)) for f in facets for g in facets
                  if 0 not in f and len(f & g) == 2 and min(f) not in g}
    assert tetrahedra
    strata = set()
    for tetra in tetrahedra:
        assert certificate.dot(rays[tetra[0]], certificate.normal(tuple(rays[k] for k in tetra[1:])))
        for n in range(1, 5):
            for indices in combinations(sorted(tetra), n):
                cell = tuple(rays[k] for k in indices)
                if all(any(certificate.dot(r, f) > 0 for r in cell) for f in inequalities):
                    strata.add(cell)
    return sorted(strata)


def equations(i, j, nodes, arms):
    def product_term(scalar, factors):
        canonical = Counter()
        for x, y in factors:
            vector = certificate.difference(nodes[x], nodes[y])
            scale = gcd(*vector)
            if next(t for t in vector if t) < 0:
                scale = -scale
            scalar *= scale
            canonical[tuple(t//scale for t in vector)] += 1
        return scalar, canonical

    A, B, C = arms
    h = {(arm, x): [(x, y) for y in nodes if y not in arm] for arm in arms for x in arm}
    result = []
    for arm, missing in ((A, i), (B, j), (C, None)):
        pure = [n for n in range(4) if n != missing]
        for l, m, r in zip(pure, pure[1:], pure[2:]):
            result.append(certificate.remove_common_factors([
                product_term(1, (r-l)*h[arm, arm[m]]),
                product_term(-1, (r-m)*h[arm, arm[l]] + (m-l)*h[arm, arm[r]]),
            ]))
    # Extrapolate one step from an adjacent pure pair on each arm.
    near, far = (1, 2, 1, 2), (2, 3, 0, 1)
    num_a, den_a = h[A, "O"]+h[A, A[far[i]]], 2*h[A, A[near[i]]]
    num_b, den_b = h[B, "O"]+h[B, B[far[j]]], 2*h[B, B[near[j]]]
    result.append(certificate.remove_common_factors([
        product_term(1, num_a+den_b), product_term(1, num_b+den_a),
        product_term(-1, den_a+den_b),
    ]))
    return result


def check_box(forms, open_lower, depth, depth_limit):
    if any(certificate.strictly_one_sign(d, a, open_lower) for d, a in forms):
        return 1
    if depth == depth_limit or not open_lower:
        return 0
    axis = depth % len(open_lower)
    left, right = zip(*(certificate.halve(poly, axis) for poly in forms))
    count = check_box(left, open_lower, depth+1, depth_limit)
    if not count:
        return 0
    right_open = open_lower[:axis] + (False,) + open_lower[axis+1:]
    other = check_box(right, right_open, depth+1, depth_limit)
    return count+other if other else 0


def check_order(cells, constraints, depth_limit):
    charts = boxes = 0
    for rays in cells:
        polys = [certificate.coefficients(eq, rays) for eq in constraints]
        if any(p and (min(p.values()) > 0 or max(p.values()) < 0) for p in polys):
            continue
        for perm in permutations(range(len(rays))):
            charts += 1
            opened = (True,)*(len(rays)-1)
            forms = []
            for poly in polys:
                table = certificate.bernstein(poly, perm)
                if certificate.strictly_one_sign(*table, opened):
                    boxes += 1
                    break
                forms.append(table)
            else:
                leaves = check_box(forms, opened, 0, depth_limit)
                if not leaves:
                    return False, charts, boxes
                boxes += leaves
    return True, charts, boxes


def check_type(pattern, depth_limit, selected_orders):
    i, j = map(int, pattern)
    nodes, arms, ratios = geometry(i, j)
    constraints = equations(i, j, nodes, arms)
    tested = []
    unresolved = []
    for order in candidate_orders(i, j, nodes, arms, ratios):
        cells = open_simplices(order, nodes)
        if not cells or selected_orders and order not in selected_orders:
            continue
        tested.append(order)
        ok, charts, boxes = check_order(cells, constraints, depth_limit)
        print(pattern, order, len(cells), charts, boxes, "excluded" if ok else "unresolved", flush=True)
        if not ok:
            unresolved.append(order)
    assert len(tested) == len(set(tested))
    if selected_orders:
        assert set(selected_orders) == set(tested), "requested order was not tested"
    else:
        assert len(tested) == {"01": 20, "02": 13, "11": 11, "12": 12}[pattern]
    print(pattern, "orders checked", len(tested), "unresolved", len(unresolved), flush=True)
    return not unresolved


if __name__ == "__main__":
    from argparse import ArgumentParser
    if not __debug__:
        raise SystemExit("Run without -O so all certificate checks are active.")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pattern", choices=("01","02","11","12"))
    parser.add_argument("--depth", type=int, default=54)
    parser.add_argument("--order", action="append", default=[])
    args = parser.parse_args()
    if not 0 <= args.depth <= 60:
        parser.error("--depth must be from 0 to 60")
    raise SystemExit(0 if check_type(args.pattern, args.depth, args.order) else 1)
