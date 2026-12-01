"""Verify the scalar line inequality, finite screens, or a proposed matching."""

import argparse
import json
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_line_inequality():
    subsets = [tuple(i for i in range(5) if mask & (1 << i)) for mask in range(32)]
    for left, middle, right in product(subsets, repeat=3):
        completions = [0] * 5
        for a, b in product(left, middle):
            if (2 * b - a) % 5 in right:
                completions[(3 * b - 2 * a) % 5] += 1
        # For fixed fourth size, the cheapest subset consists of the least frequent completions.
        counts = sorted(completions)
        edges = 0
        for k in range(6):
            sizes = (len(left), len(middle), len(right), k)
            within = sum(x * (x - 1) for x in sizes)
            between = sum(x * y for x, y in combinations(sizes, 2))
            require(58 * edges + 82 * sum(sizes) + 7 * within >= 22 * between,
                    f"line inequality failed for {left}, {middle}, {right}, k={k}")
            if k < 5:
                edges += counts[k]


def cap(n):
    size = 5**n
    return (1640 * size * (size - 1) - 560 * size + 1450 * (size - 1)) // (
        3300 * (size - 1) - 560 * size
    )


def gamma_cubed_bounds():
    lo, hi = Fraction(7, 10), Fraction(71, 100)
    def derivative(t):
        return sum((3 * i - 4) * t**i for i in range(5))
    require(derivative(lo) < 0 < derivative(hi), "root bracket")
    for _ in range(64):
        mid = (lo + hi) / 2
        if derivative(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (sum(lo**i for i in range(5))**3 / hi**4,
            sum(hi**i for i in range(5))**3 / lo**4)


def check_witness(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    n, rows = data["n"], data["rows"]
    require(type(n) is int and n >= 1 and rows, "expected n >= 1 and at least one row")
    columns = [set() for _ in range(4)]
    for a, d in rows:
        require(len(a) == len(d) == n and all(type(x) is int and 0 <= x < 5 for x in a + d),
                "expected two length-n digit lists per row")
        for j, col in enumerate(columns):
            word = tuple((x + j * step) % 5 for x, step in zip(a, d))
            require(word not in col, f"repeated vertex in column {j}")
            col.add(word)
    size = len(rows)
    actual = 0
    for a, b in product(columns[0], columns[1]):
        c = tuple((2 * y - x) % 5 for x, y in zip(a, b))
        if c in columns[2]:
            d = tuple((3 * y - 2 * x) % 5 for x, y in zip(a, b))
            actual += d in columns[3]
    require(actual == size, f"{actual - size} mixed progressions")
    lo, hi = gamma_cubed_bounds()
    if size**3 > hi**n:
        verdict = "strict improvement certified"
    elif size**3 <= lo**n:
        verdict = "below or at the benchmark"
    else:
        verdict = "benchmark comparison unresolved at this precision"
    print(f"verified {size} induced rows in dimension {n}; {verdict}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--witness", type=Path)
    args = parser.parse_args()
    if args.witness:
        check_witness(args.witness)
        return
    check_line_inequality()
    lo, hi = gamma_cubed_bounds()
    print("Verified the line inequality for all four subsets of F_5.")
    for n, threshold in enumerate((5, 20, 89, 397, 1768, 7888, 35191), start=1):
        require((threshold - 1)**3 < lo**n < hi**n < threshold**3, "threshold mismatch")
        print(f"n={n}: strict improvement needs {threshold}; line cap {cap(n)}")


if __name__ == "__main__":
    main()
