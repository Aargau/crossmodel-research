"""Generate the equal-norm family in F_5^5 for the independent row verifier."""

from itertools import product
import json


def cubic_norm(a, b, c):
    # Determinant of multiplication by a+bT+cT² in F_5[T]/(T³+T+1).
    return (
        a * ((a - c) ** 2 + b * (b + c))
        + c * (b * (a - c) + c * (b + c))
        - b * (b * b - c * (a - c))
    ) % 5


def main():
    points = [
        list(p) for p in product(range(5), repeat=5)
        if (cubic_norm(*p[:3]) - p[3] ** 2 + 2 * p[4] ** 2) % 5 == 0
    ]
    if len(points) != 745:
        raise ValueError("unexpected norm-fiber cardinality")
    print(json.dumps({"n": 5, "rows": [[p, [0] * 5] for p in points]}))


if __name__ == "__main__":
    main()
