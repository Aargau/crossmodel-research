"""Checks for 0B5B (curves, section Riemann-Roch), positivity sentence at dimension 0.

Model: X = Spec A, A a finite k-algebra (any proper scheme of dimension 0 over k is of
this form). H^0 = A, H^i = 0 for i > 0, so chi(F) = dim_k Gamma(X, F). Every invertible
module on Spec A (A semilocal) is free of rank 1, so chi(L^n) = dim_k A for all n.
The script checks the arithmetic of the defining formulas on these inputs.
Standard library only.
"""

def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)

# dim_k A for some sample 0-dimensional proper schemes:
# Spec k (1), Spec k[e]/e^2 (2), Spec k x k (2), Spec k[x,y]/(x,y)^2 (3), Spec F_{q^3} over F_q (3)
samples = {"Spec k": 1, "Spec k[e]/e^2": 2, "Spec k x k": 2, "Spec k[x,y]/(x,y)^2": 3, "Spec l, [l:k]=3": 3}

for name, dimA in samples.items():
    chi = lambda n: dimA            # chi(X, L^{tensor n}) = dim_k A, constant in n
    deg_L = chi(1) - chi(0)        # Varieties 0BRX / Definition degree-invertible-sheaf
    lin_coeff = chi(1) - chi(0)    # coefficient of n in a polynomial of degree <= 1 (0BEY's reading)
    deg_L_X_0BEW = chi(0)          # (L^0 . X) for dim X = 0: coefficient of the empty monomial
    ok(f"{name}: deg(L) = chi(L) - chi(O) = 0", deg_L == 0)
    ok(f"{name}: (L . X) as coefficient of n = 0", lin_coeff == 0)
    ok(f"{name}: the integer is not positive (value {deg_L}), against the printed sentence", not (deg_L > 0))
    ok(f"{name}: deg_L(X) per 0BEW = (L^0.X) = chi(O_X) = {deg_L_X_0BEW} > 0, differs from deg(L)",
       deg_L_X_0BEW > 0 and deg_L_X_0BEW != deg_L)

# Contrast: dimension 1, X = P^1, L = O(1): chi(O(n)) = n + 1, deg = 1 > 0
chi = lambda n: n + 1
ok("P^1, O(1): deg = 1 > 0 (dimension-one case positive)", chi(1) - chi(0) == 1)
