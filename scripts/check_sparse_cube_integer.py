"""Exact integer-exponent lower control and sharp vanishing-branch bounds."""
import sympy as S
from math import isqrt
from pathlib import Path
from runpy import run_path
x,z=S.symbols("x z")
F=125*(x*(x**9-1))**3+125*(x**5*(x**9-1))**3-54*(x**15-1)**3
coeffs=S.Poly(F.subs(x,1+z),z)
assert all(coeffs.nth(j)==0 for j in range(7))
assert coeffs.nth(7)==-11317725
# Three vanishing, candidate through degree 4 after dividing t^3:
# p=k/n reduced and 9 n^2 times each variance must be a square.
sq={t*t%16 for t in range(16)}
third=set()
for k in range(16):
    for n in range(16):
        if k%2==0 and n%2==0:
            continue
        x1=8*k*k-11*k*n+8*n*n
        x2=8*k*k-5*k*n+5*n*n
        x3=5*k*k-5*k*n+8*n*n
        if x1%16 in sq and x2%16 in sq:
            third.add(x3%16)
assert third == {5,12,13} and not (sq & third)
# Exactly one vanishing, degree 4 cumulant restriction and rationality.
d,h,v=S.symbols("d h v")
P=-9*d**4-34*d**2*h**2-7596*d**2*v+4*h**4-7248*h**2*v+7344*v**2
assert S.expand(100*P.subs(v,-d*d/40) -(18549*d**4+14720*d*d*h*h+400*h**4)) == 0
D=844**2+4*816
assert D==715600 and isqrt(D)**2!=D
# Close the two coverage gaps identified by the J4 referees.
taylor = run_path(str(Path(__file__).with_name("check_sparse_cube_taylor.py")))
K = taylor["K"]
assert S.factor(K[4] + S.Rational(2,5)*K[2]**2 + P/3500) == 0
simple = 45*(x**4-x**2)**3 - 9*(x**5-x)**3 + (x**6-1)**3
quotient = sum(c*x**j for j,c in enumerate((1,4,13,23,35,23,13,4,1)))
assert S.expand(simple - (x-1)**7*(x+1)**3*quotient) == 0
assert 8*quotient.subs(x,1) == 936
print("General cumulant identity verified; degree-six input example leading coefficient 936")
print("Order 7 coefficient",coeffs.nth(7))
print("Third-square candidates modulo 16",sorted(third))
print("One-vanishing discriminant",D)
