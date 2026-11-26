"""Checks for 0ACA: X = A^1_Q / Z (translation action).

Algebraic piece: a closed point of A^1_Q is a monic irreducible p in Q[x] of degree D >= 1.
Translation by m sends it to p(x - m). The orbit is infinite iff p(x - m) != p(x) for all
m != 0. The x^{D-1} coefficient of p(x - m) - p(x) is -D*m (p monic), nonzero in
characteristic 0. Checked symbolically with sympy for D = 1..8, generic coefficients.
Then: a Z-invariant nonempty open of A^1 is the complement of a finite invariant set of
closed points; with all orbits infinite the finite set is empty. So the invariant opens are
{empty, A^1}, |X| is indiscrete (quotient topology; |U| -> |X| is open and surjective).
Topological piece: Krull dimension of an indiscrete finite model space is 0, and it is not
discrete when it has >= 2 points (checked on a finite model by enumeration).
Needs sympy (run without -I).
"""
import itertools
import sympy as sp

def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)

x, m = sp.symbols("x m")
for D in range(1, 9):
    a = sp.symbols(f"a0:{D}")
    p = x**D + sum(a[i] * x**i for i in range(D))
    diff = sp.expand(p.subs(x, x - m) - p)
    c = sp.Poly(diff, x).coeff_monomial(x**(D - 1))
    ok(f"D={D}: coeff of x^{D-1} in p(x-m)-p(x) is {sp.simplify(c)} (nonzero for m != 0 in char 0)",
       sp.simplify(c + D * m) == 0)

# char p contrast: in F_p, x -> x + p fixes everything; orbit finite (shows char 0 is needed)
ok("char 3 contrast: D*m = 1*3 = 0 mod 3, so translation by 3 fixes x - c", (1 * 3) % 3 == 0)

# finite model of an indiscrete space with k points
def krull_dim(points, opens):
    closeds = [frozenset(points) - o for o in opens]
    def irreducible(Cset):
        if not Cset:
            return False
        # irreducible: not union of two proper closed subsets
        subs = [c for c in closeds if c < Cset]
        for c1, c2 in itertools.product(subs, repeat=2):
            if c1 | c2 == Cset:
                return False
        return True
    irr = [c for c in closeds if irreducible(c)]
    best = 0
    def chain(c, length):
        nonlocal best
        best = max(best, length)
        for c2 in irr:
            if c2 < c:
                chain(c2, length + 1)
    for c in irr:
        chain(c, 0)
    return best

for k in range(2, 6):
    pts = frozenset(range(k))
    opens = [frozenset(), pts]
    ok(f"indiscrete space on {k} points: Krull dim 0", krull_dim(pts, opens) == 0)
    ok(f"indiscrete space on {k} points: not discrete (singleton not open)", frozenset({0}) not in opens)
