"""Checks for 0AIV, the locality witness, with Z_(2) (2-adic integers replaced by the
localization Z_(2); only "local domain of characteristic 0 with 2 in the maximal ideal" is used).

R = Z_(2)[e]/(e^2). Elements a + b e with a, b in Z_(2) (rationals with odd denominator).
Checked:
 (1) a + b e is a unit iff a is a unit of Z_(2) (odd numerator); so R is local with maximal
     ideal m = (2, e): tested on a grid;
 (2) 2 lies in m, so D(2) misses the closed point m;
 (3) in R[1/2] = Q[e]/(e^2) the element 1 is not nilpotent and e != 0, so the unit ideal of
     R[1/2] is not a weak ideal of definition of that discrete nonzero ring;
 (4) the germ map R -> R_m is the identity (R local), so the ideal I(X) = ker(R -> R_m) = 0.
Standard library only.
"""
from fractions import Fraction as F
import itertools

def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)

def in_Z2(q):
    return q.denominator % 2 == 1
def unit_Z2(q):
    return in_Z2(q) and q.numerator % 2 == 1

def mul(u, v):
    return (u[0] * v[0], u[0] * v[1] + u[1] * v[0])
def inverse(u):
    a, b = u
    if a == 0:
        return None
    return (1 / a, -b / (a * a))

grid = [F(n, d) for n in range(-6, 7) for d in (1, 3, 5)]
good = True
for a, b in itertools.product(grid, repeat=2):
    inv = inverse((a, b))
    is_unit = inv is not None and in_Z2(inv[0]) and in_Z2(inv[1])
    if is_unit != unit_Z2(a):
        good = False
ok("(1) a + b e unit in R iff a unit in Z_(2) (grid of 13*3 values per coordinate)", good)
ok("(2) 2 is not a unit of R (2 in m), so D(2) misses m", not unit_Z2(F(2)))
ok("(2') e is not a unit of R (e in m)", not unit_Z2(F(0)))
one = (F(1), F(0)); e = (F(0), F(1))
p = one
nil = False
for _ in range(10):
    p = mul(p, one)
    if p == (0, 0):
        nil = True
ok("(3) 1 not nilpotent in Q[e]/(e^2) (powers up to 10 nonzero)", not nil)
ok("(3') e != 0 in R[1/2]; 2^n e != 0 for n <= 30", all(mul((F(2) ** n, F(0)), e) != (0, 0) for n in range(31)))
print("note (4): ker(R -> R_m) = 0 because R is local so R = R_m; this is on paper, not computed")
