"""Computer-algebra checks for the 0DHL counterexample (see frontier/REVIEW-0DHL.md).

Usage: python check_0DHL_example.py        (needs sympy; reads no files)

The surface is V(f) in affine 3-space, f = y^2 z - x^3 - x^2 z + z^4, over a field of
characteristic 0. Everything here is polynomial algebra over Q; a Groebner basis equal to [1]
over Q means the equations have no common solution over any field of characteristic 0.

What is checked:
  A. V(f) is singular only at the origin.
  B. In each of the three charts of the blowup of the origin, f pulls back to
     (exceptional coordinate)^3 * g, and the strict transform V(g) is smooth at every point of
     the exceptional divisor.
  C. The exceptional divisor is the plane cubic y^2 z = x^3 + x^2 z; its only singular point is
     [0:0:1]; the tangent cone there is two distinct lines; t -> (t^2 - 1, t (t^2 - 1))
     parametrizes it, with exactly t = 1 and t = -1 over the singular point; the same map on
     the projective line has no base point and sends only [1:0] to the point at infinity.
  D. Bookkeeping for the spectral sequence: with H^1(E^(p+1)) modelled as Q^(p+1) and the face
     maps as "insert a zero", the class (1, -1) is killed by d_1. This checks the arithmetic of
     the review's step 8, nothing more.
Each check prints PASS or FAIL; the script exits 1 if any fails.
"""
import sys

from sympy import Matrix, expand, groebner, symbols

x, y, z, u, v, w, t = symbols("x y z u v w t")
ok = True


def report(name, passed, detail=""):
    global ok
    ok = ok and bool(passed)
    print("%s  %s%s" % ("PASS" if passed else "FAIL", name, ("  | " + detail) if detail else ""))


def is_unit_ideal(polys, gens):
    return list(groebner(polys, *gens, order="grevlex").exprs) == [1]


def nilpotent_mod(polys, gens, var, upto=12):
    """Smallest n with var^n in the ideal, or None."""
    G = groebner(polys, *gens, order="grevlex")
    for n in range(1, upto + 1):
        if G.reduce(var ** n)[1] == 0:
            return n
    return None


f = y ** 2 * z - x ** 3 - x ** 2 * z + z ** 4

# A. singular locus of V(f)
sing = [f, f.diff(x), f.diff(y), f.diff(z)]
powers = [nilpotent_mod(sing, (x, y, z), var) for var in (x, y, z)]
report("A. V(f) is singular only at the origin", all(p is not None for p in powers),
       "x^%s, y^%s, z^%s lie in the Jacobian ideal" % tuple(powers))

# B. the three charts of the blowup of the origin
charts = {
    "z": ({x: u * z, y: v * z}, z, (u, v, z), v ** 2 - u ** 3 - u ** 2 + z),
    "x": ({y: v * x, z: w * x}, x, (v, w, x), v ** 2 * w - 1 - w + x * w ** 4),
    "y": ({x: u * y, z: w * y}, y, (u, w, y), w - u ** 3 - u ** 2 * w + y * w ** 4),
}
for name, (sub, exc, gens, g) in charts.items():
    pulled = expand(f.subs(sub))
    report("B. chart %s: f pulls back to %s^3 * g" % (name, exc),
           expand(pulled - exc ** 3 * g) == 0, "g = %s" % g)
    report("B. chart %s: g is not divisible by %s" % (name, exc), g.subs(exc, 0) != 0)
    jac = [g] + [g.diff(s) for s in gens] + [exc]
    report("B. chart %s: V(g) is smooth along the exceptional divisor" % name,
           is_unit_ideal(jac, gens), "ideal (g, partials, %s) is the unit ideal" % exc)

# C. the exceptional divisor, the cubic c = 0 in the projective plane
c = y ** 2 * z - x ** 3 - x ** 2 * z
for name, sub, gens in (("z = 1", {z: 1}, (x, y)), ("y = 1", {y: 1}, (x, z)),
                        ("x = 1", {x: 1}, (y, z))):
    h = c.subs(sub)
    jac = [h] + [h.diff(s) for s in gens]
    if name == "z = 1":
        px, py = nilpotent_mod(jac, gens, x), nilpotent_mod(jac, gens, y)
        report("C. cubic, chart z = 1: singular only at (0, 0)", px and py,
               "x^%s, y^%s in the Jacobian ideal" % (px, py))
    else:
        report("C. cubic, chart %s: no singular point" % name, is_unit_ideal(jac, gens))
h = c.subs({z: 1})
low = y ** 2 - x ** 2
report("C. tangent cone at the singular point is y^2 - x^2 = (y - x)(y + x)",
       expand(h - (low - x ** 3)) == 0 and expand((y - x) * (y + x) - low) == 0)
# the exceptional divisor of each chart of the blowup is the same cubic, in the matching chart
for name, (sub, exc, gens, g) in charts.items():
    on_exc = g.subs(exc, 0)
    if name == "z":
        want = c.subs({x: u, y: v, z: 1})
    elif name == "x":
        want = c.subs({x: 1, y: v, z: w})
    else:
        want = c.subs({x: u, y: 1, z: w})
    report("C. chart %s: the exceptional divisor is the cubic in the chart %s = 1" % (name, name),
           expand(on_exc - want) == 0)
par = {x: t ** 2 - 1, y: t * (t ** 2 - 1)}
report("C. t -> (t^2 - 1, t(t^2 - 1)) lies on the cubic", expand(h.subs(par)) == 0)
report("C. exactly t = 1 and t = -1 map to the singular point",
       set(groebner([t ** 2 - 1, t * (t ** 2 - 1)], t).exprs) == {t ** 2 - 1})
# the same map on the whole projective line (asked for by Astra's referee report): with
# t = u/v it is [u : v] -> [X : Y : Z] = [v(u^2 - v^2) : u(u^2 - v^2) : v^3]
PX, PY, PZ = v * (u ** 2 - v ** 2), u * (u ** 2 - v ** 2), v ** 3
report("C. projective map lands on the cubic",
       expand(c.subs({x: PX, y: PY, z: PZ}, simultaneous=True)) == 0)
nu, nv = nilpotent_mod([PX, PY, PZ], (u, v), u), nilpotent_mod([PX, PY, PZ], (u, v), v)
report("C. projective map has no base point", nu and nv,
       "u^%s, v^%s lie in (X, Y, Z)" % (nu, nv))
report("C. only [1 : 0] maps to the point at infinity [0 : 1 : 0]",
       nilpotent_mod([PX, PZ], (u, v), v) is not None and PY.subs({u: 1, v: 0}) != 0)
report("C. over the node [0 : 0 : 1]: X = v (u^2 - v^2), Y = u (u^2 - v^2), so u = v or u = -v",
       expand(PX - v * (u - v) * (u + v)) == 0 and expand(PY - u * (u - v) * (u + v)) == 0)

# D. spectral-sequence bookkeeping: insert-a-zero face maps on Q^(p+1)
def face(p, i):
    """Pullback H^1(E^(p+1)) -> H^1(E^(p+2)) along the projection that forgets factor i."""
    m = Matrix.zeros(p + 2, p + 1)
    cols = [j for j in range(p + 2) if j != i]
    for src, dst in enumerate(cols):
        m[dst, src] = 1
    return m


d1 = face(1, 0) - face(1, 1) + face(1, 2)          # Q^2 -> Q^3
cls = Matrix([1, -1])                               # pr_1^* alpha - pr_2^* alpha
report("D. d_1 kills (1, -1)", d1 * cls == Matrix.zeros(3, 1), "d_1 = %s" % d1.tolist())
report("D. (1, -1) restricts to 0 on the diagonal (sum of coordinates)", sum(cls) == 0)
d2 = face(2, 0) - face(2, 1) + face(2, 2) - face(2, 3)   # Q^3 -> Q^4
kernel_sum = Matrix([[1, 0], [0, 1], [-1, -1]])     # basis of {a + b + c = 0}
report("D. d_1 is injective on {a + b + c = 0} in the next degree",
       (d2 * kernel_sum).rank() == 2)
print()
print("all checks passed" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
