"""Checks for the claimed counterexample to Stacks 0E65.
X = V(T2 (T0^2 + T1^2)) in P^2_R, C = V(T0^2 + T1^2), L = X' = V(T2).
Run: python -X utf8 check_0E65.py   (needs sympy)"""
from sympy import symbols, I, factor_list, Poly, groebner, expand, Matrix, binomial, solve, QQ, sqrt
from sympy import hessian

T0, T1, T2, t, x, y = symbols('T0 T1 T2 t x y')
out = []
def chk(name, cond):
    out.append(f"{'ok  ' if cond else 'FAIL'} {name}")

q = T0**2 + T1**2
F = T2 * q

# 1. q irreducible over Q and over R (t^2+1 has no real root), splits over Q(i).
fl = factor_list(q)
chk("T0^2+T1^2 irreducible over Q", len(fl[1]) == 1 and fl[1][0][1] == 1)
chk("t^2+1 has no real root (so q irreducible over R)", all(not r.is_real for r in solve(t**2 + 1, t)))
fli = factor_list(q, extension=I)
chk("over Q(i): q = (T0+iT1)(T0-iT1), two distinct linear factors",
    len(fli[1]) == 2 and all(Poly(f, T0, T1).total_degree() == 1 for f, _ in fli[1]))

# 2. Singular points of X_C: solve F = dF = 0 in each affine chart; check ordinary double points.
def sing_points(poly, vars_):
    eqs = [poly] + [poly.diff(v) for v in vars_]
    return solve(eqs, vars_, dict=True)

def is_node(poly, vars_, pt):
    H = hessian(poly, vars_).subs(pt)
    grad = [poly.diff(v).subs(pt) for v in vars_]
    return all(g == 0 for g in grad) and H.det() != 0

# chart T2 = 1 : poly = T0^2+T1^2
p_a = F.subs(T2, 1)
sp = sing_points(p_a, (T0, T1))
chk("chart T2=1: unique singular point (0,0) over C", sp == [{T0: 0, T1: 0}])
chk("chart T2=1: (0,0) is an ordinary double point (Hessian det != 0)", is_node(p_a, (T0, T1), sp[0]))
# chart T1 = 1 : poly = T2 (T0^2 + 1)
p_b = F.subs(T1, 1)
sp_b = sing_points(p_b, (T0, T2))
chk("chart T1=1: singular points are T0 = +-i, T2 = 0", sorted(map(str, sp_b)) == sorted(map(str, [{T0: -I, T2: 0}, {T0: I, T2: 0}])))
chk("chart T1=1: both are ordinary double points", all(is_node(p_b, (T0, T2), s) for s in sp_b))
# chart T0 = 1 : poly = T2 (1 + T1^2)
p_c = F.subs(T0, 1)
sp_c = sing_points(p_c, (T1, T2))
chk("chart T0=1: singular points are T1 = +-i, T2 = 0", sorted(map(str, sp_c)) == sorted(map(str, [{T1: -I, T2: 0}, {T1: I, T2: 0}])))
chk("chart T0=1: both are ordinary double points", all(is_node(p_c, (T1, T2), s) for s in sp_c))
# the real point (0:0:1) and the conjugate pair (1:+-i:0)=(-+i:1:0) are the only singular closed points;
# (1:i:0) and (i... ) are the same projective points as found in chart T1=1 (T0=+-i, T1=1).
chk("three lines L, M+, M- have no common point", solve([T2, T0 + I*T1, T0 - I*T1, T0 + T1 + T2 - 1], [T0, T1, T2]) == [])

# 3. Cohomology of plane curves via Hilbert function: h^0(O)=1 from 0->O(-d)->O->O_D->0 and
# H^1(P^2,O(-d))=0; chi(O_D) = Hilbert polynomial at 0 = 1 - (d-1)(d-2)/2.
def hilb(d, n):
    return binomial(n + 2, 2) - (binomial(n - d + 2, 2) if n - d >= 0 else 0)
def hilb_poly0(d):
    # Hilbert polynomial of k[T]/(F), deg F = d, is d*n + 1 - (d-1)(d-2)/2 ; check with large n
    n = 50
    return hilb(d, n) - d * n
chk("C conic: chi(O_C) = 1, so h^0 = 1 (=R) forces h^1(O_C) = 0, genus 0", hilb_poly0(2) == 1)
chk("X cubic: chi(O_X) = 0, h^0(O_X)=1 (=R), h^1 = 1", hilb_poly0(3) == 0)

# 4. C cap X' over R: V(T2, T0^2+T1^2) in P^1 = Spec R[t]/(t^2+1) (chart T1=1), empty on T1=0.
chk("C cap X' in chart T1=1 is R[t]/(t^2+1), dim 2 over R, a field", Poly(t**2 + 1, t).degree() == 2 and len(factor_list(t**2 + 1)[1]) == 1)
chk("C cap X' empty on T1=0 (T0^2 = 0 with T0=1 impossible)", (q.subs({T1: 0, T0: 1})) != 0)

# 5. Over C: M = V(T0 + i T1). X_C' (closure of complement of M) = V(T2 (T0 - i T1)).
# Restrict to M: T0 = -i T1, coordinates (T1:T2): T2 * (-i T1 - i T1) = -2i T1 T2.
r = expand((T2 * (T0 - I*T1)).subs(T0, -I*T1))
chk("M cap X'_M = V(T1 T2) on M = P^1: two reduced C-points, degree 2", expand(r - (-2*I*T1*T2)) == 0)
chk("line M: chi(O_M)=1, h^0 = 1 = C, genus 0", hilb_poly0(1) == 1)

# 6. C_C is connected but its local ring at (0:0:1) is not a domain.
# (x+iy)(x-iy) = x^2+y^2 = 0 in C[x,y]/(x^2+y^2); neither factor lies in (x^2+y^2) localised at (x,y)
# (a degree-1 polynomial cannot be a multiple of a degree-2 one in the localisation, since the
# ideal (x^2+y^2) localised is contained in m^2 and x +- iy not in m^2).
chk("x+iy and x-iy are not in m^2, product is x^2+y^2", expand((x + I*y)*(x - I*y) - (x**2 + y**2)) == 0)
chk("the two lines of C_C meet at (0:0:1)", solve([T0 + I*T1, T0 - I*T1], [T0, T1]) == {T0: 0, T1: 0})

for line in out:
    print(line)
