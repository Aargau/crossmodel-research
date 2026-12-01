"""Independently replay the two rooted plane exclusions with python-sat (CaDiCaL 1.9.5).

Install python-sat, then run: python scripts/check_four_ap_five_sat.py --workers 12
For a fast orbit and CNF build check only, use --encoding-only.

A plane has six rays. In the 48-slot case every ray has eight occupied
noncentral leg-point pairs. At 47 slots one ray has seven and the others
eight. A radial pattern must include all four centers, omit a point of each
leg's line, and support disjoint progression edges. The CNF enforces these
conditions on every ray, omits a point on every affine leg-line, and requires
every supported plane edge to be disjoint from the others. The 47-slot
formula additionally forbids every edge with linearly independent start
and step. Selected vertices may belong to no edge in the slice.

Two rays give a linear basis, allowing independent scalings and, when both
have eight slots, exchange. The column action (j,z) -> ((aj+b)/(cj+d),
z/(cj+d)) permutes the four positions and preserves the plane progressions:
if z=x+jy, its transformed start and step are invertible linear combinations
of x,y. This preserves their independence as well as line fullness in each
leg. canonical_cases verifies that the resulting pair orbits cover every
normalized pair. Each solver call then checks the unrestricted remaining
four rays under its pair of assumptions.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from itertools import product
from multiprocessing import get_context
import random
import time

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver


POINTS = list(product(range(5), repeat=2))
DIRECTIONS = [(1, i) for i in range(5)] + [(0, 1)]
SOLVER_NAME = "cadical195"


def vertex(leg, p):
    return 1 + 25 * leg + 5 * p[0] + p[1]


def translate(a, v, t):
    return tuple((x + t * y) % 5 for x, y in zip(a, v))


def cell(leg, k):
    return 1 << (4 * leg + k % 5 - 1)


def occupied(mask, leg, k):
    return k % 5 == 0 or bool(mask & cell(leg, k))


def ray_variables(v):
    return [vertex(j, translate((0, 0), v, t)) for j in range(4) for t in range(1, 5)]


def radial_options():
    options = {7: [], 8: []}
    for mask in range(1 << 16):
        size = mask.bit_count()
        if size not in options or any(((mask >> (4*j)) & 15) == 15 for j in range(4)):
            continue
        edges = [tuple((x + j*d) % 5 for j in range(4)) for x, d in POINTS
                 if all(occupied(mask, j, x + j*d) for j in range(4))]
        if all(len({row[j] for row in edges}) == len(edges) for j in range(4)):
            options[size].append(mask)
    if (len(options[7]), len(options[8])) != (2592, 732):
        raise ArithmeticError("unexpected radial pattern count")
    return options


@lru_cache(None)
def normalized(mask):
    return min(sum(cell(j, g*k) for j in range(4) for k in range(1, 5)
                   if occupied(mask, j, k)) for g in range(1, 5))


def column_actions():
    # t -> (at+b)/(ct+d), accompanied by z_t -> z_t/(ct+d).
    # The emitted second coordinates may include a common nonzero scalar.
    group = set()
    for a, b, c, d in product(range(5), repeat=4):
        if (a*d-b*c) % 5 == 0 or any((c*j+d) % 5 == 0 for j in range(4)):
            continue
        action = tuple((((a*j+b)*pow((c*j+d) % 5, -1, 5)) % 5,
                        pow((c*j+d) % 5, -1, 5)) for j in range(4))
        if all(t < 4 for t, g in action):
            group.add(action)
    scalar_edges = {tuple((a+j*d) % 5 for j in range(4)) for a, d in POINTS}
    for action in group:
        images = set()
        for edge in scalar_edges:
            target = [None] * 4
            for j, (t, g) in enumerate(action):
                target[t] = edge[j]*g % 5
            images.add(tuple(target))
        if images != scalar_edges:
            raise ArithmeticError("column map does not preserve progressions")
    return sorted(group)


def canonical_cases(slots, options):
    # Any two distinct rays form a basis. GL_2 lets us normalize their scalar
    # coordinates independently; for 47 slots choose the deficient ray first.
    group = column_actions()
    base = {k: sorted({normalized(m) for m in v}) for k, v in options.items()}
    images = {m: tuple(normalized(sum(cell(t, g*k) for j, (t, g) in enumerate(q)
                                      for k in range(1, 5) if occupied(m, j, k)))
                       for q in group) for m in set(base[7]+base[8])}
    first_size = 7 if slots == 47 else 8
    pairs = []
    for a in base[first_size]:
        if min(images[a]) < a:
            continue
        stabilizer = [i for i, y in enumerate(images[a]) if y == a]
        for b in base[8]:
            if min(images[b][i] for i in stabilizer) != b:
                continue
            if slots == 48 and min(zip(images[b], images[a])) < (a, b):
                continue
            pairs.append((a, b))
    # Verify full coverage without relying on the canonical-choice rule.
    uncovered = set(product(base[first_size], base[8]))
    for a, b in pairs:
        orbit = set(zip(images[a], images[b]))
        if slots == 48:
            orbit |= {(y, x) for x, y in list(orbit)}
        if not orbit <= uncovered:
            raise ArithmeticError("overlapping pair orbits")
        uncovered.difference_update(orbit)
    if uncovered or len(pairs) != {47: 14912, 48: 2207}[slots]:
        raise ArithmeticError("incomplete pair enumeration")
    return pairs


def encode_ray(cnf, pool, variables, masks):
    # Reduced binary decision diagram accepting exactly the enumerated masks.
    cache = {}
    yes = pool.id()
    cnf.append([yes])

    def build(i, allowed):
        if not allowed:
            return -yes
        if i == len(variables):
            return yes
        left = build(i+1, [m for m in allowed if not m & (1 << i)])
        right = build(i+1, [m for m in allowed if m & (1 << i)])
        if left == right:
            return left
        key = (i, left, right)
        if key not in cache:
            node = pool.id()
            cache[key] = node
            x = variables[i]
            cnf.extend([[-node, x, left], [-node, -x, right],
                        [node, x, -left], [node, -x, -right]])
        return cache[key]

    cnf.append([build(0, masks)])


def plane_cnf(slots, options):
    cnf = CNF()
    pool = IDPool(start_from=101)
    for j in range(4):
        cnf.append([vertex(j, (0, 0))])
    for ray, v in enumerate(DIRECTIONS):
        for j in range(4):
            representatives = {}
            for p in POINTS:
                representatives[(p[1]*v[0]-p[0]*v[1]) % 5] = p
            for p in representatives.values():
                cnf.append([-vertex(j, translate(p, v, k)) for k in range(5)])
        encode_ray(cnf, pool, ray_variables(v), options[7 if slots == 47 and ray == 0 else 8])
    through = {}
    for a, d in product(POINTS, repeat=2):
        cells = [vertex(j, translate(a, d, j)) for j in range(4)]
        if slots == 47 and (a[0]*d[1]-a[1]*d[0]) % 5:
            cnf.append([-x for x in cells])
            continue
        edge = pool.id()
        cnf.append([edge] + [-x for x in cells])
        for x in cells:
            cnf.append([-edge, x])
            through.setdefault(x, []).append(edge)
    for edges in through.values():
        cnf.extend(CardEnc.atmost(edges, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
    return cnf


def assumptions(v, mask):
    return [x if mask & (1 << i) else -x for i, x in enumerate(ray_variables(v))]


def init_worker():
    global models, solvers
    options = radial_options()
    models = {k: plane_cnf(k, options).clauses for k in (47, 48)}
    solvers = {}


def run_chunk(item):
    slots, cases = item
    if slots not in solvers:
        solvers[slots] = Solver(name=SOLVER_NAME, bootstrap_with=models[slots])
    solver = solvers[slots]
    for a, b in cases:
        if solver.solve(assumptions(DIRECTIONS[0], a) + assumptions(DIRECTIONS[1], b)):
            raise ArithmeticError(f"satisfying plane at {slots} slots and masks {(a,b)}: {solver.get_model()}")
    return slots, len(cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--encoding-only", action="store_true")
    args = parser.parse_args()
    if args.workers <= 0:
        parser.error("choose at least one worker")
    start = time.perf_counter()
    options = radial_options()
    cases = {s: canonical_cases(s, options) for s in (48, 47)}
    for s in cases:
        cnf = plane_cnf(s, options)
        print(f"{s} slots: {len(cases[s])} exactly covering cases, {cnf.nv} variables, {len(cnf.clauses)} clauses", flush=True)
    if args.encoding_only:
        return
    work = []
    for s in (48, 47):
        size = 10 if s == 48 else 30
        work.extend((s, cases[s][i:i+size]) for i in range(0, len(cases[s]), size))
    random.Random(337).shuffle(work)
    tally = {s: 0 for s in cases}
    with ProcessPoolExecutor(args.workers, mp_context=get_context("spawn"), initializer=init_worker) as pool:
        jobs = [pool.submit(run_chunk, item) for item in work]
        for i, job in enumerate(as_completed(jobs), 1):
            slots, count = job.result()
            tally[slots] += count
            if i % 30 == 0:
                print(f"completed {i}/{len(work)} chunks, cases {tally}", flush=True)
    if tally != {s: len(cases[s]) for s in cases}:
        raise ArithmeticError("incomplete solver run")
    print(f"UNSAT in every case: {tally}. Elapsed {time.perf_counter()-start:.1f} seconds.")


if __name__ == "__main__":
    main()
