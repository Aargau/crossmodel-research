"""Multiply an S3-chart cofactor certificate in the indicated prime field."""
import argparse
import gzip
import json
from math import isqrt
from pathlib import Path
import re


VARIABLES = "bcdej"
TERM = re.compile(r"([+-]?)([0-9]*)((?:[bcdej][0-9]*)*)")
FACTOR = re.compile(r"([bcdej])([0-9]*)")


def singular_terms(text):
    """Read the compact monomial syntax used by Singular's string(matrix)."""
    terms = []
    position = 0
    for match in re.finditer(r"[+-]?[^+-]+", text):
        if match.start() != position:
            raise ValueError("Invalid sign or missing coefficient")
        position = match.end()
        term = TERM.fullmatch(match.group())
        if term is None:
            raise ValueError(f"Invalid term {match.group()!r}")
        sign, coefficient, monomial = term.groups()
        exponents = [0] * len(VARIABLES)
        for variable, power in FACTOR.findall(monomial):
            exponents[VARIABLES.index(variable)] += int(power or "1")
        coefficient = int(coefficient or "1")
        terms.append((coefficient if sign != "-" else -coefficient, exponents))
    if position != len(text) or not terms:
        raise ValueError("Incomplete or empty polynomial")
    return terms


def pack(terms, bits):
    return [(c, sum(v << (i * bits) for i, v in enumerate(exps))) for c, exps in terms]


def coefficient_rows(rows):
    terms = []
    for row in rows:
        if (len(row) != len(VARIABLES) + 1 or
                any(type(value) is not int for value in row) or
                any(value < 0 for value in row[1:])):
            raise ValueError(f"Invalid integer coefficient or monomial {row!r}")
        terms.append((row[0], row[1:]))
    if not terms:
        raise ValueError("Empty input polynomial")
    return terms


def compare_generators(data):
    from check_sparse_cube_mean_symmetry import mean_equations

    _, generators, target = mean_equations(1)
    for source, rows in zip([*generators, target], [*data["generators"], data["target"]], strict=True):
        archived = {tuple(exponents): coefficient for coefficient, exponents in coefficient_rows(rows)}
        if len(rows) != len(archived) or dict(source) != archived:
            raise ValueError("The archived polynomial differs from the regenerated chart")
    print("All six integer generators and the integer target match the chart recurrence.")


def verify(data):
    prime = data["prime"]
    if (data["variables"] != list(VARIABLES) or type(prime) is not int or
            prime <= 1 or any(prime % d == 0 for d in range(2, isqrt(prime) + 1))):
        raise ValueError("Unexpected ring")
    generators = [coefficient_rows(f) for f in data["generators"]]
    target = coefficient_rows(data["target"])
    multipliers = [singular_terms(f) for f in data["multipliers"]]
    if len(generators) != 6 or len(multipliers) != len(generators):
        raise ValueError("Expected six generators and six multipliers")
    # Choose enough bits that adding two packed monomials cannot carry across
    # exponent coordinates. This is only a sparse representation of exponents.
    maximum = max(max(exp) for _, exp in target)
    for f, g in zip(generators, multipliers):
        maximum = max(maximum, max(max(e) for _, e in f) + max(max(e) for _, e in g))
    bits = max(1, maximum.bit_length())
    result = {}
    for f, g in zip(generators, multipliers):
        gf = pack(g, bits)
        for c, m in pack(f, bits):
            for d, n in gf:
                index = m + n
                result[index] = result.get(index, 0) + c * d
    for c, m in pack(target, bits):
        result[m] = result.get(m, 0) - c
    residual = next(((m, c % prime) for m, c in result.items() if c % prime), None)
    if residual is not None:
        raise ValueError(f"Nonzero product discrepancy at packed monomial {residual}")
    print(f"Verified the full cofactor identity modulo {prime}.")
    print("Multiplier terms", [len(f) for f in multipliers])
    print("Distinct monomials accumulated before cancellation", len(result))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--compare-generators", action="store_true",
                        help="regenerate the chart equations using SymPy and compare integer coefficients")
    args = parser.parse_args()
    with gzip.open(args.certificate, "rt", encoding="utf8") as stream:
        certificate = json.load(stream)
    if args.compare_generators:
        compare_generators(certificate)
    verify(certificate)
