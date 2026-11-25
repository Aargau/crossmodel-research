"""Expand the two minors in the common-gap obstruction, exactly."""
import sympy as s

x, a, u, z = s.symbols("x a u z")
def other_starts(y):
    return y**2 + a*y + u + a**2

nodes = (x-a)*(x-a-1)*(x-a-2)
for slope, intercept, expected in (
    (1, -z, 26*a**2 + (42-28*z)*a - 7*u + 8*z**2 - 24*z - 3),
    (0, 1, 8),
):
    numerator = s.Poly((slope*(x+1)+intercept)*other_starts(x-3) - slope*nodes, x)
    denominator = s.Poly((slope*x+intercept)*other_starts(x+1) - slope*nodes, x)
    minor = numerator.nth(2)*denominator.nth(1) - numerator.nth(1)*denominator.nth(2)
    assert s.expand(minor - expected) == 0
    print(s.collect(s.expand(minor), a))
