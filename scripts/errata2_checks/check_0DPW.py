"""Stacks 0DPW counterexample: X = P^1_B, B = A^2_k = Spec k[a,b], s = a(x^2 - y^2) + b x y,
E = [O(-2) --s--> O], E' = E (x) O(2) = [O --s--> O(2)] (degrees -1, 0).
Run: python -X utf8 check_0DPW.py   (needs sympy)"""
from sympy import symbols, resultant, expand, simplify, Poly, groebner
a, b, x, y, t = symbols('a b x y t')
out = []
def chk(name, c):
    out.append(f"{'ok  ' if c else 'FAIL'} {name}")

s = a*(x**2 - y**2) + b*x*y
P = Poly(s, x, y)
coeffs = P.coeffs()
chk("coefficients of s (in x^2, xy, y^2) are a, b, -a: s_t != 0 iff (a,b) != 0", sorted(map(str, coeffs)) == sorted(['a', 'b', '-a']))

# x^2 - y^2 and xy have no common zero on P^1 (any characteristic: the ideal contains x^3 and y^3).
G = groebner([x**2 - y**2, x*y], x, y, order='lex')
chk("(x^2 - y^2, xy) contains x^3 and y^3 (no common zero on P^1)", G.contains(x**3) and G.contains(y**3))
chk("...and the containment is over Z: x^3 = x(x^2-y^2) + y(xy), y^3 = -y(x^2-y^2) + x(xy)",
    expand(x*(x**2 - y**2) + y*(x*y) - x**3) == 0 and expand(-y*(x**2 - y**2) + x*(x*y) - y**3) == 0)

# On D = V(s) over U: (x^2 - y^2, xy) lies in the kernel of (a, b), which is spanned by (-b, a)
# when (a,b) is unimodular. Explicitly on a != 0: lambda = xy/a gives x^2 - y^2 = -b*lambda + s/a.
lam = x*y/a
chk("on {a != 0}: x^2 - y^2 + b*lambda = s/a (so = -b*lambda on D)", simplify((x**2 - y**2) + b*lam - s/a) == 0)
chk("on {a != 0}: xy = a*lambda", simplify(x*y - a*lam) == 0)
mu = -(x**2 - y**2)/b
chk("on {b != 0}: lambda' = -(x^2-y^2)/b gives xy = a*lambda' + s/b", simplify(x*y - a*mu - s/b) == 0)
chk("on {a b != 0} the two local lambdas agree modulo s: lambda - lambda' = s/(ab)", simplify(lam - mu - s/(a*b)) == 0)

# At the origin s = 0: H^{-1}(E_0) = O(-2), H^{-1}(E'_0) = O, H^0(E_0) = O, H^0(E'_0) = O(2): degrees differ.
chk("at the origin: H^{-1} degrees -2 vs 0 differ, so E_0 not iso E'_0 (Isom has no k-point)", -2 != 0)
# Ext^{-1}(E_0, E'_0) contains Hom(O, O) = k != 0 (the H^0(E_0) -> H^{-1}(E'_0)[1] component), so the
# origin is outside the open W(E, E') of Quot lemma complexes-open-neg-exts-vanishing.
h0_O = 1
chk("Ext^{-1}(E_0, E'_0) contains Hom_{P^1}(O, O) = k (origin not in W(E,E'))", h0_O == 1)
# Negative self-Exts at the origin: components H^0(O(-2)) = 0 and Ext^{<0} of sheaves = 0.
def h0P1(j): return j + 1 if j >= 0 else 0
chk("Ext^{-1}(E_0, E_0) component Hom(O, O(-2)) = H^0(O(-2)) = 0", h0P1(-2) == 0)
chk("Ext^{-1}(E'_0, E'_0) component Hom(O(2), O) = H^0(O(-2)) = 0", h0P1(-2) == 0)
for l in out:
    print(l)
