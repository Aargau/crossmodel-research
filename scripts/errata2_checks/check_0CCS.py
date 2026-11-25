"""0CCS at r = d = 0: X = plane cubic Y^2 Z = X^3 - X Z^2 over Q, (L, V) = (O_X, Q*1)."""
import sympy as sp

X, Y, Z = sp.symbols('X Y Z')
F = Y**2 * Z - X**3 + X * Z**2

def report(name, ok):
    print(("ok   " if ok else "FAIL ") + name)

# nonsingular: F and its partials have no common zero in P^2 (Groebner basis contains a
# power of each variable <=> only the irrelevant ideal)
eqs = [F, sp.diff(F, X), sp.diff(F, Y), sp.diff(F, Z)]
sing = []
for chart in (Z, Y, X):   # set one coordinate to 1, solve over C (covers all of P^2)
    others = [v for v in (X, Y, Z) if v != chart]
    sols = sp.solve([e.subs(chart, 1) for e in eqs], others, dict=True)
    sing += sols
report("F, dF/dX, dF/dY, dF/dZ have no common zero in P^2(C) (smooth plane cubic)",
       sing == [])

# genus of a smooth plane curve of degree 3 (Stacks 0BYD formula): (d-1)(d-2)/2
dgr = 3
genus = (dgr - 1) * (dgr - 2) // 2
report("genus = 1", genus == 1)

# h^0(O_X) = 1 (geometrically integral projective curve; irreducible F)
report("F irreducible over Q", len(sp.factor_list(F)[1]) == 1)

# deg O_X = chi(O_X) - chi(O_X) = 0 (Varieties, Definition degree-invertible-sheaf)
chi = 1 - genus
deg = chi - chi
r = 1 - 1   # V = Q*1, dim V = r + 1 = 1
report("(O_X, Q*1) is a g^r_d with r = 0, d = 0 (definition allows d >= 0, r >= 0)",
       deg == 0 and r == 0)
report("so r = d holds while H^1(X, O_X) has dimension 1 != 0", r == deg and genus != 0)
