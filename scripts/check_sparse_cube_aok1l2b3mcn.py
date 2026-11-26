"""Exact certificates for the two remaining eleven-node overlap orders."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import gcd, prod
import argparse

import check_sparse_cube_eleven_overlaps as overlap
import check_sparse_cube_same_minimum as base

ORDERS = ("aOK1L2b3McN", "aO1Kb2LM3cN")


def det(square):
    if not square:
        return 1
    return sum((-1)**j * v * det([r[:j]+r[j+1:] for r in square[1:]])
               for j, v in enumerate(square[0]))


def circuit_vectors(rows, dim):
    # A cofactor vector kills all columns selected for the minor.
    count = len(rows)
    result = set()
    for k in range(min(dim, count-1)+1):
        for inds in combinations(range(count), k+1):
            for axes in combinations(range(dim), k):
                matrix = [[rows[i][a] for a in axes] for i in inds]
                coeffs = [(-1)**j * det(matrix[:j]+matrix[j+1:]) for j in range(k+1)]
                common = gcd(*coeffs)
                if not common:
                    continue
                common *= 1 if next(v for v in coeffs if v)>0 else -1
                v = [0]*count
                for i, x in zip(inds, coeffs):
                    v[i] = x//common
                result.add(tuple(v))
    return sorted(result, key=lambda vector: (sum(map(abs, vector)), vector))


def ratio_identities(constraints, rays, perm):
    dim = len(perm)-1
    units = {}
    originals = []
    for equation in constraints[:4]:
        assert len(equation) == 2
        assert len(equation[0][1]) == len(equation[1][1])
        c = Fraction(1)
        exps = [0]*dim
        powers = Counter()
        for direction, (scale, factors) in zip((1,-1), equation):
            c *= Fraction(abs(scale))**direction
            for factor in factors:
                values = [base.dot(factor,rays[j]) for j in perm]
                assert min(values) >= 0 or max(values) <= 0
                values = [abs(v) for v in values]
                start = next(i for i,y in enumerate(values) if y)
                for j in range(start):
                    exps[j] += direction
                common = gcd(*values)
                c *= Fraction(common)**direction
                vals = tuple(y//common for y in values[start:])
                while vals and vals[-1]==0:
                    vals = vals[:-1]
                if len(vals) > 1:
                    idx = units.setdefault((start, vals), len(units))
                    powers[idx] += direction
                else:
                    assert vals == (1,)
        originals.append((c,exps,powers))
    equations = []
    for vec in circuit_vectors([r[1] for r in originals],dim):
        scale = prod(row[0]**v for row,v in zip(originals,vec))
        xexp = [sum(v*row[1][j] for v,row in zip(vec,originals)) for j in range(dim)]
        fexp = [sum(v*row[2][j] for v,row in zip(vec,originals)) for j in range(len(units))]
        terms = tuple((j,v) for j,v in enumerate(xexp+fexp) if v)
        equations.append((scale, terms))
    return list(units), equations


def evaluate_unit(start, vals, point):
    val = vals[-1]
    for j in range(len(vals)-2,-1,-1):
        val = vals[j]+point[start+j]*val
    return val


def exclude_box(units, identities, low, high):
    if not identities:
        return False
    lo = [*low, *(evaluate_unit(s,v,low) for s,v in units)]
    hi = [*high, *(evaluate_unit(s,v,high) for s,v in units)]
    for scale, terms in identities:
        for direction in (1,-1):
            # Exact lower bound for the product or its reciprocal. Negative
            # powers need the upper endpoint, which is always positive.
            ratio = scale**direction
            for j,v in terms:
                power = v*direction
                ratio *= (lo[j] if power>0 else hi[j])**power
                if not ratio:
                    break
            if ratio>1:
                return True
    return False


def check_box(forms, units, equations, lo, hi, depth, limit, count, path):
    opened = tuple(x == 0 for x in lo)
    if any(base.strictly_one_sign(*p, opened) for p in forms):
        count["ordinary"] += 1
        return True
    if exclude_box(units, equations, lo, hi):
        count["ratio"] += 1
        return True
    if depth >= limit or not lo:
        print("unresolved", path, lo, hi, flush=True)
        return False
    axis = depth % len(lo)
    mid = (hi[axis] + lo[axis])/2
    left, right = zip(*(base.halve(p, axis) for p in forms))
    left_hi = hi[:axis] + (mid,) + hi[axis+1:]
    right_lo = lo[:axis] + (mid,) + lo[axis+1:]
    return (check_box(left, units, equations, lo, left_hi, depth+1, limit, count, path+"L")
            and check_box(right, units, equations, right_lo, hi, depth+1, limit, count, path+"R"))


def check(depth_limit, order="aOK1L2b3McN"):
    nodes, arms, _ = overlap.geometry(0, 1)
    assert order in ORDERS
    cells = overlap.open_simplices(order, nodes)
    assert sorted(map(len, cells)) == [3, 4, 4]
    constraints = overlap.equations(0, 1, nodes, arms)
    stats = Counter()
    for cellnum, rays in enumerate(cells):
        polys = [base.coefficients(eq, rays) for eq in constraints]
        if any(p and min(p.values()) * max(p.values()) > 0 for p in polys):
            stats["simple"] += 1
            continue
        for perm in permutations(range(len(rays))):
            stats["charts"] += 1
            forms = []
            for poly in polys:
                table = base.bernstein(poly, perm)
                if base.strictly_one_sign(*table, (True,)*(len(perm)-1)):
                    stats["ordinary"] += 1
                    break
                forms.append(table)
            else:
                units, equations = ratio_identities(constraints, rays, perm)
                low = (Fraction(0),)*(len(perm)-1)
                high = (Fraction(1),)*(len(perm)-1)
                if not check_box(forms, units, equations, low, high, 0, depth_limit, stats, ""):
                    print("failed chart", cellnum, perm, stats, flush=True)
                    return False
        print("certified cell", cellnum, dict(stats), flush=True)
    print("excluded", order, dict(stats), flush=True)
    return True


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, default=48)
    parser.add_argument("--order", choices=ORDERS, help="restrict the run to one rank order")
    args = parser.parse_args()
    orders = (args.order,) if args.order else ORDERS
    raise SystemExit(0 if all(check(args.depth, order) for order in orders) else 1)
