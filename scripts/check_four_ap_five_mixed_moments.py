"""Check the finite certificate M_5(5) <= 1755 with Python's standard library."""

from fractions import Fraction
from itertools import product


R = 1756
N = 5**5
CYCLIC_ORDER = (0, 1, 3, 2)
WEIGHTS = (
    (118, 71, 116, 147, 431, 0),
    (-33, -6, -40, 109, 415, 0),
    (-110, -50, 0, 136, 385, 0),
)
LOCAL_MINIMUM = -186253


def scalar_edge_masks():
    """Bit 5*x+d records membership of x+j*d in one scalar subset."""
    return [
        [
            sum(1 << (5 * x + d) for x, d in product(range(5), repeat=2)
                if subset & (1 << ((x + j * d) % 5)))
            for subset in range(32)
        ]
        for j in range(4)
    ]


def minimum_edges_by_sizes():
    masks = scalar_edge_masks()
    sizes = [subset.bit_count() for subset in range(32)]
    minimum_edges = {}
    for a, b, c in product(range(32), repeat=3):
        first_three = masks[0][a] & masks[1][b] & masks[2][c]
        prefix = (sizes[a], sizes[b], sizes[c])
        for d in range(32):
            key = prefix + (sizes[d],)
            edges = (first_three & masks[3][d]).bit_count()
            minimum_edges[key] = min(minimum_edges.get(key, 26), edges)
    if len(minimum_edges) != 6**4:
        raise ArithmeticError("Incomplete cardinality profiles")
    return minimum_edges


def local_expression(sizes, edges):
    k = [sizes[j] for j in CYCLIC_ORDER]
    within = sum(q * (q - 1) for q in k)
    mixed = sum(
        weights[k[i]] * (625 * k[(i + offset) % 4] - R)
        for offset, weights in enumerate(WEIGHTS, start=1)
        for i in range(4)
    )
    return 625 * (700 * edges - 101 * sum(k) + 33 * within) - mixed


def main():
    profiles = minimum_edges_by_sizes()
    lowest = min(local_expression(k, edges) for k, edges in profiles.items())
    if lowest != LOCAL_MINIMUM:
        raise ArithmeticError(f"Unexpected scalar minimum {lowest}")
    mean_size_sum = Fraction(20 * R, N)
    mean_within = Fraction(80 * R * (R - 1), N * (N - 1))
    lower = (101 * mean_size_sum - 33 * mean_within + Fraction(lowest, 625)) / 700
    induced = Fraction(25 * R, N**2)
    if lower <= induced:
        raise ArithmeticError("The certificate does not contradict inducedness")
    print(f"Scalar minimum {lowest} over {32**4} ordered subset quadruples")
    print(f"At r={R}: E[scalar edges] >= {lower}, inducedness gives {induced}")
    print(f"Exact strict gap {lower - induced}; M_5(5) <= {R-1}")


if __name__ == "__main__":
    main()
