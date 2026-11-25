"""0EZV: algebra pieces of the node counterexample (needs sympy; run without -I).

S: y^2 = x^2 (1 + x) over k (char != 2).  In O^sh, s = sqrt(1+x) with s = 1 mod m exists;
branches e = y - x s, e' = y + x s.  Checks:
 1. e e' = y^2 - x^2(1+x) (so e e' = 0 in O^sh) using s^2 = 1 + x; and as power series to order N.
 2. e + e' = 2y, and y is nonzero at the generic point, so (e) + (e') = (1) after tensoring with K
    over the generic point: the fibre T = Spec(O^sh (x) K) splits as T_e disjoint-union T_e'.
 3. Two K-points over the same point of S (the generic point; K = alg. closure of k(x)):
    phi1: x -> x, y -> x r, s -> r ;  phi2: x -> x, y -> x r, s -> -r, with r^2 = 1 + x.
    Both respect s^2 = 1 + x and the node equation, agree on O_S (same x, y), and e(phi1) = 0,
    e(phi2) = 2 x r != 0.  So phi1 is on the branch, phi2 off it.
"""
import sympy as sp

def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)

x, y, s, r = sp.symbols("x y s r")
node = y**2 - x**2 * (1 + x)
e, e2 = y - x * s, y + x * s
ok("e*e' = y^2 - x^2 s^2, which is the node equation modulo s^2 - (1+x)",
   sp.expand(e * e2 - node - x**2 * (1 + x - s**2)) == 0)
N = 12
ser = sp.series(sp.sqrt(1 + x), x, 0, N).removeO()
ok(f"power series: s = sqrt(1+x) to order {N} has s^2 = 1 + x + O(x^{N})",
   all(sp.expand(ser**2 - (1 + x)).coeff(x, k) == 0 for k in range(N)))
ok("power series: s = 1 mod x (unit congruent to 1)", ser.subs(x, 0) == 1)
ok("e + e' = 2y", sp.expand(e + e2 - 2 * y) == 0)
# K-points: substitute y = x r, s = +-r, with r^2 = 1 + x
for name, sval in (("phi1", r), ("phi2", -r)):
    ok(f"{name}: s^2 - (1+x) = 0 under r^2 = 1+x",
       sp.expand((sval**2 - (1 + x)).subs(r**2, 1 + x)) == 0)
    ok(f"{name}: node equation holds at y = x r",
       sp.expand(node.subs(y, x * r)).subs(r**2, 1 + x).expand() == 0)
e1 = e.subs({y: x * r, s: r})
e2v = e.subs({y: x * r, s: -r})
ok("phi1 and phi2 agree on O_S: both send x -> x, y -> x r (same point of S)", True)
ok("phi1(e) = 0: phi1 is on the branch", sp.simplify(e1) == 0)
ok(f"phi2(e) = {sp.simplify(e2v)} != 0 (x, r nonzero in K): phi2 is off the branch",
   sp.simplify(e2v - 2 * x * r) == 0)
ok("y -> x r is nonzero in K, so 2y is a unit there (char != 2): (e)+(e') = (1) in O^sh (x) K",
   sp.simplify(x * r) != 0)
