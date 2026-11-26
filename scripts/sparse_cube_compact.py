"""Build the Taylor equations for three binomial cubes over GF(32003)."""
from contextlib import redirect_stdout
from math import comb
from pathlib import Path
from runpy import run_path
import sys

import sympy as S


def compact_system():
    """Return generators in Taylor order 2 through 9, followed by saturation."""
    # The existing script validates its centered cube moments as it builds them.
    with redirect_stdout(sys.stderr):
        taylor = run_path(str(Path(__file__).with_name("check_sparse_cube_taylor.py")))
    symbols = S.symbols("p v1 v2 v3 s1 s2 s3 u")
    p, v1, v2, v3, s1, s2, s3, u = symbols
    q = 1 - p

    def centered(root_sum, variance):
        subs = {taylor["s"]: root_sum, taylor["v"]: variance}
        return [moment.xreplace(subs) for moment in taylor["cube"]]

    def shifted(n, mean, moments):
        return sum(comb(n, j)*mean**(n-j)*moments[j] for j in range(n+1))

    first, second, target = centered(s1, v1), centered(s2, v2), centered(s3, v3)
    original = []
    equations = []
    for n in range(10):
        original.append(p*shifted(n, q, first) + q*shifted(n, -p, second) - target[n])
        residual = p*shifted(n, 1, first) + q*second[n] - shifted(n, p, target)
        # A common shift of +p gives this triangular identity over the integers.
        assert S.Poly(residual - shifted(n, p, original), *symbols, domain=S.ZZ).is_zero
        if n < 2:
            assert S.expand(residual) == 0
        else:
            equations.append(residual)
    equations.append(u*p*q*v1*v2*v3 - 1)
    generators = [S.Poly(expr, *symbols, modulus=32003) for expr in equations]
    assert [len(g.terms()) for g in generators] == [6, 8, 14, 18, 26, 32, 42, 50, 3]
    return symbols, generators
