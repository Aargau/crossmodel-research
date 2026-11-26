"""Generate both mean charts and verify the affine chart's rational certificates."""
import gzip
import json
from fractions import Fraction
from math import comb, isqrt, prod
from pathlib import Path

import sympy as S
from sympy.polys.rings import ring


def mean_equations(curvature, *, primitive=True):
    """Return orders four through nine and the open-set polynomial.

    In the basis (1, X, K), X^2=b+K, XK=c, and K^2=cX-bK.
    The three centered binomial means X are the roots of X^3-bX-c.
    """
    if curvature is None:
        domain, b, c, d, e, j, curvature = ring("b,c,d,e,j,w", S.QQ)
    else:
        domain, b, c, d, e, j = ring("b,c,d,e,j", S.QQ)
    zero = domain.zero
    one = domain.one
    x = (zero, one, zero)
    k = (zero, zero, one)

    def scale(value, coefficient):
        return tuple(term * coefficient for term in value)

    def add(*terms):
        return tuple(sum(entries, zero) for entries in zip(*terms))

    def multiply(left, right):
        a0, a1, a2 = left
        b0, b1, b2 = right
        return (
            a0*b0 + b*a1*b1 + c*(a1*b2 + a2*b1),
            a0*b1 + a1*b0 + c*a2*b2,
            a0*b2 + a2*b0 + a1*b1 - b*a2*b2,
        )

    variance = (3*d, 3*e, -3*one)
    skew = ((d+b)*curvature + e*(j+9), j, curvature*one)
    root_sum = add(skew, scale(x, 2))
    neg_root_product = add(variance, scale(multiply(x, x), -1),
                           scale(multiply(x, skew), -1))
    moments = [(one, zero, zero), x]
    for n in range(2, 10):
        moments.append(add(multiply(root_sum, moments[n-1]),
                           multiply(neg_root_product, moments[n-2])))

    def convolution(left, right, n):
        return add(*(scale(multiply(left[i], right[n-i]), comb(n, i))
                     for i in range(n+1)))

    square = [convolution(moments, moments, n) for n in range(10)]
    residuals = [convolution(square, moments, n)[2] for n in range(10)]
    assert not any(residuals[:4])

    v = (d, e, -one)
    xv = multiply(v, x)
    kv = multiply(v, k)
    norm = (v[0]*(xv[1]*kv[2] - xv[2]*kv[1])
            - xv[0]*(v[1]*kv[2] - v[2]*kv[1])
            + kv[0]*(v[1]*xv[2] - v[2]*xv[1]))
    equations = residuals[4:]
    if primitive:
        equations = [poly.primitive()[1] for poly in equations]
    return domain, equations, (4*b**3-27*c**2)*norm


def check_symbolic_scaling():
    """Check every coefficient in the general-w physical scaling identities."""
    _, general, general_h = mean_equations(None, primitive=False)
    _, affine, affine_h = mean_equations(0, primitive=False)
    _, curved, curved_h = mean_equations(1, primitive=False)
    for n, (full, f0, f1) in enumerate(zip(general, affine, curved), 4):
        assert full.content() == f0.content() == f1.content() == 9
        reconstructed = {}
        for powers, coefficient in f1.items():
            b, c, d, e, _ = powers
            w_degree = 2*b + 3*c + 2*d + e - (n-2)
            assert w_degree >= 0
            reconstructed[(*powers, w_degree)] = coefficient
        assert dict(full) == reconstructed
        assert dict(f0) == {m[:-1]:v for m,v in full.items() if m[-1] == 0}
    assert general_h == general_h.ring.from_dict({(*m,0):v for m,v in curved_h.items()})
    assert dict(affine_h) == dict(curved_h)
    assert all(2*b+3*c+2*d+e == 12 for b,c,d,e,_ in curved_h)
    print("Verified all six general-w residuals coefficient by coefficient",
          [len(f) for f in general], "and the weight-12 open-set polynomial.")


def check_four_frequency_expansions():
    """Compare to the spectral expansion of each individual binomial cube."""
    means = (-3, 1, 2)
    b, c = 7, -6
    assert all(x**3 == b*x+c for x in means)
    masses = [Fraction(1, 3*x*x-b) for x in means]
    # Lagrange interpolation gives these masses as the X^2 coefficients.
    assert sum(masses) == sum(a*x for a,x in zip(masses, means)) == 0
    assert sum(a*x*x for a,x in zip(masses, means)) == 1
    for w, d, e, j in ((0, -10, 6, -7), (1, -25, 6, -2)):
        _, raw, h = mean_equations(w, primitive=False)
        totals = [Fraction(0) for n in range(10)]
        variances = []
        for x, mass in zip(means, masses):
            v = 3*(d + e*x - (x*x-b))
            s = (d+b)*w + e*(j+9) + j*x + w*(x*x-b)
            discriminant = s*s + 4*v
            gap = isqrt(discriminant)
            assert gap*gap == discriminant and gap != 0
            lo, hi = Fraction(s-gap, 2), Fraction(s+gap, 2)
            a, a_other = hi/gap, -lo/gap
            # a*exp((x+lo)t) + a_other*exp((x+hi)t) has
            # value 1 and derivative x. Expand its cube into four terms.
            assert a + a_other == 1 and a*lo + a_other*hi == 0
            variances.append(v)
            for k in range(4):
                coefficient = mass*comb(3, k)*a**(3-k)*a_other**k
                frequency = 3*x + (3-k)*lo + k*hi
                for n in range(10):
                    totals[n] += coefficient*frequency**n
        point = (b,c,d,e,j)
        assert not any(totals[:4])
        assert totals[4:] == [f(*point) for f in raw]
        assert h(*point) == Fraction((4*b**3-27*c**2)*prod(variances),27)


def check_affine_cofactors():
    domain, generators, h = mean_equations(0)
    b, c, _, _, _ = domain.gens
    certificate_dir = Path(__file__).resolve().parents[1] / "adjudications" / "s3-cofactor"
    for label, target in (("H", h), ("D2", (4*b**3-27*c**2)**2)):
        path = certificate_dir / f"w0-rational-{label}.json.gz"
        with gzip.open(path, "rt", encoding="utf8") as stream:
            data = json.load(stream)
        assert data["variables"] == list("bcdej") and data["target"] == label
        scale = data["target_multiplier"]
        assert type(scale) is int and scale > 0
        multipliers = []
        for rows in data["multipliers"]:
            terms = {}
            for coefficient, *powers in rows:
                assert type(coefficient) is int and coefficient
                assert len(powers) == 5 and all(type(x) is int and x >= 0 for x in powers)
                assert tuple(powers) not in terms
                terms[tuple(powers)] = coefficient
            multipliers.append(domain.from_dict(terms))
        assert len(multipliers) == len(generators) == 6
        actual = sum((f*g for f,g in zip(multipliers, generators)), domain.zero)
        assert actual == scale*target
        print(f"Verified the w=0 {label} identity with {sum(map(len,multipliers))} cofactor terms.")


def check_affine_skew():
    domain, generators, _ = mean_equations(0)
    b, c, d, e, j = domain.symbols
    raw = [f.as_expr() for f in generators]
    # Order four always solves for b.
    assert S.diff(raw[0], b) == -12
    b_value = S.solve(raw[0], b)[0]
    f5, *later = [S.factor(f.subs(b, b_value)) for f in raw[1:]]
    ell = j**3 + 15*j**2 + 24*j - 72
    assert S.diff(f5, c) == -ell
    c_value = S.solve(f5, c)[0]

    # e != 0: scale frequencies to e=1. First suppose ell != 0.
    b1, c1 = b_value.subs(e, 1), c_value.subs(e, 1)
    assert b1.subs(d, -1) == 3
    assert S.cancel(c1.subs(d, -1)) == 2
    # d=-1 would give the repeated-root cubic X^3-3X-2.
    cleared = []
    for f in later:
        numerator, denominator = S.cancel(f.subs(e, 1).subs(c, c1)).as_numer_denom()
        assert denominator.free_symbols <= {j}
        for factor, _ in S.factor_list(denominator, j)[1]:
            assert S.rem(ell, factor, j) == 0
        quotient, remainder = S.div(numerator, d+1, d)
        assert remainder == 0
        cleared.append(quotient)
    eliminants = [S.resultant(cleared[0], g, d) for g in cleared[1:]]
    assert S.Poly(S.gcd_list(eliminants), j).monic().as_expr() == S.expand(j**2*(j+6)**2)
    for slope in [0, -6]:
        polynomials = [f.subs(e, 1).subs(c, c1).subs(j, slope) for f in later]
        assert S.Poly(S.gcd_list(polynomials), d).monic().as_expr() == S.expand((d+1)**2)

    # ell=0 needs no division by ell. Compute order five modulo ell.
    def mod_ell(f):
        return S.rem(S.expand(f), ell, j)

    f5_exception = mod_ell(f5.subs(e, 1))
    in_d = S.Poly(f5_exception, d)
    assert in_d.degree() == 1
    assert mod_ell(-in_d.nth(0)*S.invert(in_d.nth(1), ell, j)) == -1
    f6_exception = mod_ell(later[0].subs({e: 1, d: -1}))
    assert S.expand(f6_exception + 36*(c-2)*(4*j**2+9*j-30)) == 0
    assert S.gcd(4*j**2+9*j-30, ell) == 1
    # This again forces b=3,c=2 and a repeated mean.

    # e=0: if ell!=0 then c=0. d=0 would also give b=0.
    # Over C we may rescale nonzero d to 1 (weight two).
    assert S.expand(f5.subs(e, 0) + ell*c) == 0
    assert b_value.subs({e: 0, d: 0}) == 0
    even = [later[i].subs({e: 0, c: 0, d: 1}) for i in (0, 2)]
    assert S.Poly(S.gcd_list(even), j).degree() == 0

    # If ell=0 and d!=0 the sixth residual alone contradicts ell.
    f6 = mod_ell(later[0].subs({e: 0, d: 1}))
    assert not f6.has(c) and S.gcd(f6, ell) == 1
    # For ell=d=e=0, the distinctness of roots forces c!=0. Its
    # scaling weight is three, so normalize c to 1.
    f8 = mod_ell(later[2].subs({e: 0, d: 0, c: 1}))
    assert S.gcd(f8, ell) == 1
    print("The affine-skew branch is empty over characteristic zero.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to execute the exact checks.")
    check_symbolic_scaling()
    check_four_frequency_expansions()
    check_affine_cofactors()
    check_affine_skew()
