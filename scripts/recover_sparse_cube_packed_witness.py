"""Recover the w=1 rational certificate from the four literals in a Lean packet."""

import argparse
import gzip
import heapq
import json
import math
import os
import re
import tempfile
from pathlib import Path

from check_sparse_cube_independent_identity import cube_equations


WEIGHTS = (2, 3, 2, 1, 1)
MACAULAY_DEGREE = 21


def read_packet(source):
    """Read the packet's literal declarations without evaluating Lean source."""
    def literal(name, lean_type, pattern):
        header = rf"^[ \t]*def\s+{name}\s*:\s*{lean_type}\s*:=\s*"
        matches = re.findall(header + "(" + pattern + r")[ \t]*\r?$", source, re.M)
        if len(matches) != 1:
            raise ValueError(f"Expected one literal declaration for {name}")
        return matches[0]

    limit = int(literal("eliminationLimit", "Nat", r"[0-9]+"))
    support = int(literal("support", "Nat", r"0x[0-9a-fA-F]+"), 16)
    denominator = int(literal("denominator", "Nat", r"0x[0-9a-fA-F]+"), 16)
    contents = literal("seeds", r"List\s+Int", r"\[[^\]]*\]")[1:-1].strip()
    tokens = contents.removesuffix(",").split(",") if contents else []
    if any(not re.fullmatch(r"-?0x[0-9a-fA-F]+", token.strip()) for token in tokens):
        raise ValueError("Expected a comma-separated list of signed hex seed values")
    if denominator == 0:
        raise ValueError("Expected a positive denominator")
    return limit, support, denominator, [int(token, 16) for token in tokens]


def monomials(budget, weights=WEIGHTS):
    """Enumerate every exponent tuple of weight at most budget in lexicographic order."""
    if not weights:
        yield ()
        return
    first, *tail = weights
    for power in range(budget // first + 1):
        for remaining in monomials(budget - power * first, tail):
            yield (power, *remaining)


def weight(powers):
    return sum(a*b for a, b in zip(powers, WEIGHTS))


def supported_system(support, denominator):
    equations, target = cube_equations(1, "H")
    degrees = [max(map(weight, equation)) for equation in equations]
    all_columns = [(slot, powers) for slot, degree in enumerate(degrees)
                   for powers in monomials(MACAULAY_DEGREE - degree)]
    if len(all_columns) != 8007 or support.bit_length() > len(all_columns):
        raise ValueError("Support does not fit the 8007-column Macaulay basis")
    columns = [column for index, column in enumerate(all_columns) if (support >> index) & 1]
    row_ids = {powers: i for i, powers in enumerate(monomials(MACAULAY_DEGREE))}
    rows = [{} for _ in row_ids]
    for j, (slot, powers) in enumerate(columns):
        for exponent, coefficient in equations[slot].items():
            product = tuple(a+b for a, b in zip(powers, exponent))
            rows[row_ids[product]][j] = int(coefficient)
    rhs = [0] * len(rows)
    for exponent, coefficient in target.items():
        rhs[row_ids[exponent]] = denominator * int(coefficient)
    return columns, degrees, rows, rhs


def recover_values(rows, rhs, column_count, limit, seeds):
    """Fraction-free elimination with deterministic seed placement and pivot recovery."""
    active = [row.copy() for row in rows]
    right = rhs.copy()
    by_column = [set() for _ in range(column_count)]
    for i, row in enumerate(active):
        for j in row:
            by_column[j].add(i)
    queue = [(len(row), i) for i, row in enumerate(active) if row]
    heapq.heapify(queue)
    seed_count = 0
    values = {}
    pivots = []
    while queue:
        degree, r = heapq.heappop(queue)
        row = active[r]
        if len(row) != degree:
            continue
        j = min(row, key=lambda col: (len(by_column[col]), col))
        if degree > limit:
            if seed_count == len(seeds):
                raise ValueError("Packed list ran out of seeds")
            values[j] = seeds[seed_count]
            seed_count += 1
            for i in sorted(by_column[j]):
                target = active[i]
                right[i] -= target.pop(j) * values[j]
                if target:
                    heapq.heappush(queue, (len(target), i))
                elif right[i]:
                    raise ValueError(f"Seed leaves an inconsistent equation at row {i}")
            by_column[j].clear()
            continue

        coefficient = row.pop(j)
        pivots.append((j, coefficient, row, right[r]))
        for k in row:
            by_column[k].remove(r)
        by_column[j].remove(r)
        active[r] = {}
        for i in sorted(by_column[j]):
            target = active[i]
            entry = target.pop(j)
            common = math.gcd(coefficient, entry)
            scale, multiple = coefficient // common, entry // common
            if scale != 1:
                for k in target:
                    target[k] *= scale
            for k, other in row.items():
                if k in target:
                    target[k] -= multiple * other
                    if not target[k]:
                        del target[k]
                        by_column[k].remove(i)
                else:
                    target[k] = -multiple * other
                    by_column[k].add(i)
            right[i] = scale * right[i] - multiple * right[r]
            if target:
                if abs(scale) != 1:
                    content = math.gcd(*target.values())
                    if content > 1:
                        right[i], remainder = divmod(right[i], content)
                        if remainder:
                            raise ValueError(f"Nonintegral normalized right side at row {i}")
                        for k in target:
                            target[k] //= content
                heapq.heappush(queue, (len(target), i))
            elif right[i]:
                raise ValueError(f"Elimination leaves an inconsistent equation at row {i}")
        by_column[j].clear()

    if seed_count != len(seeds):
        raise ValueError("Packed list contains unused seeds")
    if seed_count + len(pivots) != column_count:
        raise ValueError("Some supported columns have no pivot or seed")
    for j, coefficient, row, value in reversed(pivots):
        residual = value - sum(entry * values[k] for k, entry in row.items())
        values[j], remainder = divmod(residual, coefficient)
        if remainder:
            raise ValueError(f"Nonintegral reconstructed numerator at column {j}")
    if not all(values.values()):
        raise ValueError("Recovered support differs from the packed bitmask")
    for i, (row, expected) in enumerate(zip(rows, rhs)):
        if sum(entry * values[k] for k, entry in row.items()) != expected:
            raise ValueError(f"Reconstructed identity fails at original row {i}")
    return values


def recover(source):
    limit, support, denominator, seeds = read_packet(source)
    columns, degrees, rows, rhs = supported_system(support, denominator)
    values = recover_values(rows, rhs, len(columns), limit, seeds)
    # Match the archive's prefixJ ordering after recovery in Macaulay column order.
    def archive_key(item):
        _, (slot, powers) = item
        return min(slot, 2), powers[-1], degrees[slot] + weight(powers), slot, powers

    terms = [[slot, *powers, str(values[j])]
             for j, (slot, powers) in sorted(enumerate(columns), key=archive_key)]
    return {"denominator": str(denominator), "rows": terms}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Lean packet containing the four data definitions")
    parser.add_argument("output", type=Path, help="destination for the verified certificate (.json.gz)")
    args = parser.parse_args()
    certificate = recover(args.source.read_text(encoding="utf8"))
    # Publish the verified output atomically, including when rerunning the decoder.
    payload = json.dumps(certificate, separators=(",", ":")).encode("ascii")
    if args.output.resolve() == args.source.resolve():
        parser.error("Output path must differ from the Lean source")
    with tempfile.NamedTemporaryFile(dir=args.output.parent, delete=False) as temporary:
        path = Path(temporary.name)
    try:
        path.write_bytes(gzip.compress(payload, mtime=0))
        os.replace(path, args.output)
    finally:
        path.unlink(missing_ok=True)
    print(f"Verified and wrote {len(certificate['rows'])} cofactor terms to {args.output}")
