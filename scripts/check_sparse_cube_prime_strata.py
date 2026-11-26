"""Check the exact Taylor identities needed on the degenerate finite-field strata."""
from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path

import sympy as S


def check(primes):
    taylor = run_path(str(Path(__file__).with_name("check_sparse_cube_taylor.py")))
    p, V = taylor["p"], taylor["V"]
    discrepancy, target_V = taylor["discrepancy"], taylor["target_V"]
    sixth = S.factor(discrepancy(6).subs(V, target_V))
    three_vanishing = [sixth.subs(p, value) for value in (2, -1, S.Rational(1, 2))]
    assert three_vanishing == [-S.Rational(64, 21), -S.Rational(64, 21), S.Rational(1, 42)]

    h, d, v, K = (taylor[key] for key in ("h", "d", "v", "K"))
    fourth_cumulant = K[4] + S.Rational(2, 5)*K[2]**2
    one_vanishing = S.factor(S.rem(fourth_cumulant.subs({d: 1, v: -S.Rational(1, 40)}),
                                    h**2 + S.Rational(243, 80), h))
    assert one_vanishing == S.Rational(359559, 5600000)
    resultant = abs(S.resultant(taylor["C4"], taylor["C6"], taylor["u"]))
    assert S.factorint(resultant) == {2: 10, 3: 4, 5: 8, 7: 1, 29: 1}

    w, a, b, c, s = (taylor[key] for key in ("w", "a", "b", "c", "s"))
    residual = {}
    for n in (6, 7, 8):
        moment = S.cancel(taylor["cube"][n]/(3*v))
        residual[n] = S.factor(taylor["second_diff"](moment.subs({s: w + 7*a, v: taylor["dv"]})))
    assert S.expand(residual[6] + 12*(196*a*a-b)/49) == 0
    seventh = S.factor(residual[7].subs(b, 196*a*a))
    assert S.expand(seventh - 36*(1764*a**3-11*c)/49) == 0
    eighth = S.factor(residual[8].subs({b: 196*a*a, c: 1764*a**3/11}))
    assert eighth == -824256*a**4/77

    # A nonzero fourth moment coefficient is needed when the three divided
    # vanishing cubes have a common mean and possibly different variances.
    constants = (*three_vanishing, taylor["central"][4], one_vanishing,
                 resultant, S.Rational(-824256, 77))
    # 11 is needed to solve the seventh equation. Small thresholds also allow
    # exponential jets through order eleven and the earlier rational identities.
    exceptional = {2, 3, 5, 7, 11}
    for value in constants:
        for integer in S.fraction(value):
            exceptional.update(S.factorint(abs(integer)))
    assert exceptional == {2, 3, 5, 7, 11, 13, 23, 29, 53, 193}
    print("Three vanishing sixth discrepancies:", three_vanishing)
    print("One vanishing nonzero-h fourth discrepancy:", one_vanishing)
    print("One vanishing zero-h resultant factors:", S.factorint(resultant))
    print("Equal means seventh and eighth residuals:", seventh, eighth)
    print("Excluded prime characteristics in the bridge:", sorted(exceptional))
    for prime in primes:
        if not S.isprime(prime) or prime <= 11 or prime in exceptional:
            raise ValueError(f"The finite-field bridge has not been checked at {prime}")
        for value in constants:
            numerator, denominator = S.fraction(value)
            assert int(numerator) % prime and int(denominator) % prime
        assert S.gcd(S.Poly(taylor["C4"], taylor["u"], modulus=prime),
                     S.Poly(taylor["C6"], taylor["u"], modulus=prime)).degree() == 0
        print(f"Prime {prime}: each displayed obstruction survives reduction.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("primes", nargs="*", type=int, default=[32003])
    if not __debug__:
        parser.error("Run without -O to execute the exact checks.")
    check(parser.parse_args().primes)
