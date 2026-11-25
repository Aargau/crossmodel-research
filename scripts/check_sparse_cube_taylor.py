"""Exact identities for positive-root contact in three binomial cubes. Run with sympy."""
from math import factorial
import sympy as S

def same(g, f):
    assert S.cancel(g - f) == 0, (g, f)

s, v, h, d = S.symbols("s v h d")
mom = [1, 0]
for n in range(2, 10):
    mom.append(S.expand(s * mom[-1] + v * mom[-2]))
cube = [S.expand(sum(S.binomial(n, i)*S.binomial(n-i, j)*mom[i]*mom[j]*mom[n-i-j]
                     for i in range(n+1) for j in range(n+1-i))) for n in range(10)]
# Exactly one vanishing. Normalized (F(h+d)^3-F(h-d)^3)/(v*d*t^3).
raw = [S.factor((cube[n+3].subs(s,h+d) - cube[n+3].subs(s,h-d))
                *factorial(n)/(v*d*factorial(n+3))) for n in range(7)]
same(raw[0], 1)
K = [0]
for n in range(1,7):
    K.append(S.factor(raw[n]-sum(S.binomial(n-1,j-1)*K[j]*raw[n-j] for j in range(1,n))))
same(K[3], h*(d*d+40*v)/20)
bracket = 2*d**4+d*d*h*h-836*d*d*v-280*h*h*v+2240*v*v
same(K[5], -h*bracket/140)
same(bracket.subs(v,-d*d/40), S.Rational(243,10)*d**4+8*d*d*h*h)
u = S.symbols("u")
C4 = 816*u*u-844*u-1
C6 = (8*u-1)*(1744*u*u-1126*u+1)
same((K[4]+S.Rational(2,5)*K[2]**2).subs({h:0,v:u*d*d}), -9*d**4*C4/3500)
same((K[6]-S.Rational(16,21)*K[2]**3).subs({h:0,v:u*d*d}), 36*d**6*C6/21000)
same(S.gcd(C4,C6),1)
# All three vanish. Cubed sinh(z)/z, z = t sqrt(v), central moments.
t,z=S.symbols("t z")
central = {n: S.factorial(n)*S.series((S.sinh(z)/z)**3,z,0,7).removeO().coeff(z,n)
           for n in (0,2,4,6)}
assert list(central.values()) == [1,1,S.Rational(13,5),S.Rational(205,21)]
p,V=S.symbols("p V")
q=1-p
weights=[p,q,-1]
means=[q,-p,0]
vs=[V+(2*p-1)/3,V,V+p*(2*p-1)/3+p*q]
def discrepancy(n):
    return S.factor(sum(weight*sum(S.binomial(n,j)*mean**(n-j)*central[j]*variance**(j//2)
                                   for j in range(0,n+1,2))
                        for weight,mean,variance in zip(weights,means,vs)))
for n in (0,1,2,3):
    same(discrepancy(n),0)
target_V=(8*p*p-11*p+8)/9
same(discrepancy(4)/(p*q),S.Rational(4,5)*(V-target_V))
same((discrepancy(5)/(p*q)).subs(V,target_V),4*(p-2)*(p+1)*(2*p-1)/27)
same(discrepancy(6).subs({p:S.Rational(1,2),V:S.Rational(1,2)}),S.Rational(1,42))
# All three nonvanishing and equal means. Compute quotient divided differences.
w,a,b,c=S.symbols("w a b c")
P=w**3-a*w*w+b*w-c
dv=-(w*w-a*w+b)/7
def second_diff(poly):
    return S.rem(poly,P,w).coeff(w,2)
same(cube[4]/(3*v),s*s+7*v)
same(cube[5]/(3*v),s**3+22*s*v)
same(cube[6]/(3*v),s**4+53*s*s*v+61*v*v)
same(second_diff(S.cancel(cube[6]/(3*v)).subs({s:w+7*a,v:dv})), -12*(196*a*a-b)/49)
print("All coefficient, cumulant, coprimality and divided-difference identities verified exactly.")
# All nonvanishing in reflection-symmetric configuration, with distinct means.
# Exponential translations to means +1 and -1 average to cancel odd moments.
# The target is even with mean zero. Match second moment first: v_* = v+1/3.
def symmetric_constraint(n):
    discrepancy=sum(S.binomial(n,j)*cube[j] for j in range(n+1)) - cube[n].subs({s:0,v:v+S.Rational(1,3)})
    return S.fraction(S.factor(discrepancy))[0]
s4,s6,s8=[symmetric_constraint(n) for n in [4,6,8]]
same(S.gcd(S.resultant(s4,s6,v),S.resultant(s4,s8,v)),36)
print("Reflection-symmetric nonzero case resultant gcd also verified exactly.")
