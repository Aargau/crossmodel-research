"""Exact sign certificate for eleven exponent nodes with a shared minimum."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, prod

from check_sparse_cube_opposite_endpoints import possible_signs


# Coordinates are (a,b,s,r). The shared knot O is the origin; a<b by exchange.
NODES = {"O": (0, 0, 0, 0)}
NODES.update({k: (i, 0, 0, 0) for i, k in enumerate("123", 1)})
NODES.update({k: (0, i, 0, 0) for i, k in enumerate("abc", 1)})
NODES.update({k: (0, 0, 1, i) for i, k in enumerate("KLMN")})
ARMS = ("O123", "Oabc", "KLMN")


def difference(x, y):
    return tuple(a-b for a, b in zip(x, y))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def primitive(row):
    scale = gcd(*row)
    return tuple(x//scale for x in row) if scale else row


def candidate_orders():
    # Test representatives of the four chambers for b/a: the walls above 1
    # are 3/2, 2 and 3, and each wall adds a forbidden collision.
    for a, b in ((4, 5), (4, 7), (2, 5), (1, 4)):
        base = sorted("O123abc", key=lambda k: dot(NODES[k], (a, b, 0, 0)))
        for slots in combinations(range(11), 4):
            clear, shared = iter("KLMN"), iter(base)
            order = "".join(next(clear) if i in slots else next(shared) for i in range(11))
            A, B, C = [tuple(map(order.index, arm)) for arm in ARMS]
            sa, sb = possible_signs(A, 0), possible_signs(B, 0)
            if not (sa and sb and possible_signs(C, None)):
                continue
            if not any(initial == A[0] % 2 for initial, step in sa + sb):
                continue
            intervals = ((A, A[1], A[3]), (B, B[1], B[3]),
                         (C, C[0], C[2]), (C, C[1], C[3]))
            if all(any(i not in arm for i in range(lo+1, hi)) for arm, lo, hi in intervals):
                yield order


def det3(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


@lru_cache(maxsize=None)
def normal(rows):
    return primitive(tuple((-1)**j * det3(*(r[:j]+r[j+1:] for r in rows)) for j in range(4)))


def open_simplices(order):
    inequalities = [primitive(difference(NODES[hi], NODES[lo])) for lo, hi in zip(order, order[1:])]
    rays = set()
    for three in combinations(inequalities, 3):
        ray = normal(three)
        if not any(ray):
            continue
        values = [dot(ray, face) for face in inequalities]
        if min(values) >= 0:
            rays.add(ray)
        elif max(values) <= 0:
            rays.add(tuple(-x for x in ray))
    if not rays or not all(any(dot(ray, f) > 0 for ray in rays) for f in inequalities):
        return []
    rays = sorted(rays)
    # Section by largest minus smallest node = 1. Cone vertex 0 to all
    # facets missing it. In each such polygon, fan from its least vertex.
    faces = {frozenset(i for i, r in enumerate(rays) if dot(r, f) == 0) for f in inequalities}
    facets = [f for f in faces if len(f) >= 3]
    tetrahedra = set()
    for face in facets:
        if 0 in face:
            continue
        vertex = min(face)
        for other in facets:
            edge = face & other
            if len(edge) == 2 and vertex not in edge:
                tetrahedra.add(tuple(sorted((0, vertex, *edge))))
    assert tetrahedra
    strata = set()
    for tetra in tetrahedra:
        assert dot(rays[tetra[0]], normal(tuple(rays[i] for i in tetra[1:]))) != 0
        for size in range(1, 5):
            for indices in combinations(tetra, size):
                cell = tuple(rays[i] for i in indices)
                if all(any(dot(r, f) > 0 for r in cell) for f in inequalities):
                    strata.add(cell)
    return sorted(strata)


def product_term(sign, factors):
    # Keep proportional directed distances once, with signs in the scalar.
    linear_factors = Counter()
    for x, y in factors:
        row = difference(NODES[x], NODES[y])
        scale = gcd(*row)
        if next(value for value in row if value) < 0:
            scale = -scale
        linear_factors[tuple(v//scale for v in row)] += 1
        sign *= scale
    return sign, linear_factors


def remove_common_factors(terms):
    common = terms[0][1].copy()
    for _, factors in terms[1:]:
        common &= factors
    return [(scalar, tuple((factors-common).elements())) for scalar, factors in terms]


def constraints():
    h = {(arm, x): [(x, y) for y in NODES if y not in arm] for arm in ARMS for x in arm}
    equations = []
    for arm in ARMS:
        for i in ((2,) if arm[0] == "O" else (1, 2)):
            equations.append(remove_common_factors([
                product_term(1, 2*h[arm, arm[i]]),
                product_term(-1, h[arm, arm[i-1]] + h[arm, arm[i+1]]),
            ]))
    A, B = ARMS[:2]
    equations.append(remove_common_factors([
        product_term(1, h[A, "O"] + h[A, "2"] + 2*h[B, "a"]),
        product_term(1, h[B, "O"] + h[B, "b"] + 2*h[A, "1"]),
        product_term(-1, 2*h[A, "1"] + 2*h[B, "a"]),
    ]))
    return equations


def coefficients(equation, rays):
    # Pack exponents in base 64. Degrees before cancellation are at most 28.
    polynomial = Counter()
    for multiplier, factors in equation:
        assert len(factors) < 64
        terms = {0: multiplier}
        for factor in factors:
            values = [(1 << (6*i), dot(factor, ray)) for i, ray in enumerate(rays)]
            values = [(key, value) for key, value in values if value]
            expanded = {}
            for key, coefficient in terms.items():
                for shift, value in values:
                    monomial = key + shift
                    expanded[monomial] = expanded.get(monomial, 0) + value*coefficient
            terms = expanded
        polynomial.update(terms)
    return {key: value for key, value in polynomial.items() if value}


def bernstein(polynomial, perm):
    # Sort positive barycentric coordinates and set the largest to one.
    # Each new coordinate is the ratio to its predecessor, in (0,1].
    powers = {}
    dim = len(perm)-1
    for key, coefficient in polynomial.items():
        exponents = [(key >> (6*i)) & 63 for i in perm]
        power = tuple(sum(exponents[j:]) for j in range(1, dim+1))
        assert power not in powers  # all monomials have the same total degree
        powers[power] = coefficient
    if not powers:
        return (), []
    low = [min(e[j] for e in powers) for j in range(dim)]
    degrees = tuple(max(e[j] for e in powers)-low[j] for j in range(dim))
    strides = [prod(d+1 for d in degrees[:j]) for j in range(dim)]
    values = [0]*prod(d+1 for d in degrees)
    for exponents, coefficient in powers.items():
        values[sum((e-m)*s for e, m, s in zip(exponents, low, strides))] = coefficient
    # In degree d, t^j has Bernstein coefficient binom(i,j)/binom(d,j)
    # at index i. d! supplies one common positive integer scale per axis.
    for stride, degree in zip(strides, degrees):
        matrix = [[comb(i, j)*(factorial(degree)//comb(degree, j)) for j in range(i+1)]
                  for i in range(degree+1)]
        for block in range(0, len(values), stride*(degree+1)):
            for start in range(block, block+stride):
                section = slice(start, start+stride*degree+1, stride)
                old = values[section]
                values[section] = [sum(x*y for x, y in zip(row, old)) for row in matrix]
    return degrees, values


def strictly_one_sign(degrees, values, open_lower):
    if not values or min(values) < 0 < max(values):
        return False
    strides = [prod(d+1 for d in degrees[:j]) for j in range(len(degrees))]
    corners = [(d,) if opened else (0, d) for d, opened in zip(degrees, open_lower)]
    return all(values[dot(corner, strides)] != 0 for corner in product(*corners))


def halve(poly, axis):
    degrees, values = poly
    if not values or not degrees[axis]:
        return poly, poly
    degree = degrees[axis]
    stride = prod(d+1 for d in degrees[:axis])
    left, right = values.copy(), values.copy()
    for block in range(0, len(values), stride*(degree+1)):
        for start in range(block, block+stride):
            row = values[start:start+stride*degree+1:stride]
            for level in range(degree+1):
                # Midpoint de Casteljau subdivision, both children scaled by 2^degree.
                left[start+stride*level] = row[0] << (degree-level)
                right[start+stride*(degree-level)] = row[-1] << (degree-level)
                row = [x+y for x, y in zip(row, row[1:])]
    return (degrees, left), (degrees, right)


def verify_box(forms, open_lower, depth=0):
    if any(strictly_one_sign(degrees, values, open_lower) for degrees, values in forms):
        return 1
    assert open_lower and depth < 15, "unresolved parameter box"
    axis = depth % len(open_lower)
    left, right = zip(*(halve(poly, axis) for poly in forms))
    right_open = open_lower[:axis] + (False,) + open_lower[axis+1:]
    return verify_box(left, open_lower, depth+1) + verify_box(right, right_open, depth+1)


def verify_order(cells, equations):
    simple = charts = boxes = 0
    for rays in cells:
        polynomials = [coefficients(e, rays) for e in equations]
        if any(p and (min(p.values()) > 0 or max(p.values()) < 0) for p in polynomials):
            simple += 1
            continue
        for perm in permutations(range(len(rays))):
            charts += 1
            open_lower = (True,)*(len(rays)-1)
            forms = []
            for polynomial in polynomials:
                table = bernstein(polynomial, perm)
                if strictly_one_sign(*table, open_lower):
                    boxes += 1
                    break
                forms.append(table)
            else:
                boxes += verify_box(forms, open_lower)
    return simple, charts, boxes


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all certificate checks are active.")
    equations = constraints()
    orders = tuple(candidate_orders())
    assert len(set(orders)) == len(orders) == 52
    feasible = 0
    for order in orders:
        cells = open_simplices(order)
        if cells:
            feasible += 1
            simple, charts, boxes = verify_order(cells, equations)
            print(order, len(cells), simple, charts, boxes, flush=True)
    assert feasible == 22
    print("All 22 feasible same-minimum order types excluded.")
