"""Compare the 4-AP bottom-slice recurrence with the defining F_p moments."""

from argparse import ArgumentParser
from collections import Counter
from itertools import permutations, product
from math import comb, isqrt


def direct_moments(p):
    points = [tuple((a + s * d) % p for s in range(4))
              for a, d in product(range(p), repeat=2)]
    powers = [[pow(x, i, p) for i in range(p)] for x in range(p)]

    def moment(i, j, k, l):
        return sum(powers[a][i] * powers[b][j] * powers[c][k] * powers[d][l]
                   for a, b, c, d in points) % p

    bottom = {}
    for i, j, k in product(range(p), repeat=3):
        l = 2 * (p - 1) - i - j - k
        if 0 <= l < p:
            bottom[i, j, k, l] = moment(i, j, k, l)
    if p <= 7:
        for exponents in product(range(p), repeat=4):
            if sum(exponents) < 2 * (p - 1):
                assert moment(*exponents) == 0, (p, exponents, "below bottom")
    return bottom


def coefficient_row(p, a, b, c, e, inverses):
    # Coefficients of (1+a*z)^c (1+b*z)^e within the surviving index band.
    low, high = max(0, c + e - p + 1), min(p - 1, c + e)
    value = comb(c, low) * pow(a - b, low, p) % p
    assert value, (p, a, b, c, e, low, "lower endpoint")
    previous = 0  # At low>0 its multiplier is 0 mod p; at low=0 it is f[-1].
    for k in range(low, high + 1):
        yield k, value
        if k < high:
            linear = a*c + b*e - (a + b)*k
            back = a*b*(c + e - k + 1)
            previous, value = value, (linear*value + back*previous)*inverses[k+1] % p


def continuant(p, a, b, c, e, k, gap):
    # (k+2)...(k+gap) f[k+gap]/f[k+1], under the condition f[k]=0.
    previous, current = 0, 1
    for j in range(1, gap):
        i = k + j
        linear = a*c + b*e - (a + b)*i
        back = i*a*b*(c + e - i + 1)
        previous, current = current, (linear*current + back*previous) % p
    return current


def check_prime(p):
    if p < 5 or any(p % i == 0 for i in range(2, isqrt(p) + 1)):
        raise ValueError(f"expected a prime at least 5, got {p}")
    bottom = direct_moments(p)
    inverses = [0] + [pow(i, -1, p) for i in range(1, p)]
    holes = Counter()
    for exponents, value in bottom.items():
        if value == 0:
            holes.update(enumerate(exponents))

    compared = 0
    for x, y, u, v in permutations(range(4)):
        # L_s = ((y-s)X + (s-x)Y)/(y-x), with X=L_x, Y=L_y.
        beta_u = (u - x) * inverses[(y - x) % p] % p
        beta_v = (v - x) * inverses[(y - x) % p] % p
        a = (y - u) * inverses[(u - x) % p] % p
        b = (y - v) * inverses[(v - x) % p] % p
        assert a and b and a != b
        for c in range(p):
            witnesses = Counter()
            for e in range(p):
                scale = pow(beta_u, c, p) * pow(beta_v, e, p)
                indices = [0] * 4
                indices[u], indices[v] = c, e
                zeros = []
                for k, value in coefficient_row(p, a, b, c, e, inverses):
                    indices[x], indices[y] = p - 1 - k, p - 1 - (c + e - k)
                    assert scale*value % p == bottom[tuple(indices)], (p, x, y, u, v, indices)
                    compared += 1
                    if value == 0:
                        for earlier in zeros:
                            gap = k - earlier
                            assert gap > 1
                            assert continuant(p, a, b, c, e, earlier, gap) == 0
                            witnesses[earlier, gap] += 1
                        zeros.append(k)
            assert all(count <= gap-1 for (_, gap), count in witnesses.items())
    assert compared == 24 * len(bottom)
    total_holes = sum(value == 0 for value in bottom.values())
    maximums = [max(holes[i, c] for c in range(p)) for i in range(4)]
    print(f"p={p}: {compared} exact comparisons, {total_holes}/{len(bottom)} bottom "
          f"entries vanish, maximum holes per fixed digit by leg {maximums}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("primes", type=int, nargs="*", default=[5, 7, 11, 13, 17, 19])
    for prime in parser.parse_args().primes:
        check_prime(prime)
