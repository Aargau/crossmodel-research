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


def unequal_mean_equations():
    """The six cleared Taylor residuals and the open-set equation, over Q."""
    from math import comb
    from sympy.polys.rings import ring

    symbols = S.symbols("p v1 v2 s1 s2 u")
    ring_q, p, v1, v2, s1, s2, u = ring(symbols, S.QQ)
    q = 1 - p
    # Orders 2 and 3 determine the target's v and v*s respectively.
    V = p*v1 + q*v2 + p*q/3
    W = p*v1*s1 + q*v2*s2 + 3*p*q*(v1-v2) + p*q*(q-p)/3
    moments = [S.Poly(moment, s, v).terms() for moment in cube]

    def shifted(n, mean, skew, variance):
        return sum(comb(n, j) * mean**(n-j) * int(coef) * skew**i * variance**k
                   for j in range(n+1) for (i, k), coef in moments[j])

    residuals = []
    for n in range(4, 10):
        mixture = p*shifted(n, q, s1, v1) + q*shifted(n, -p, s2, v2)
        # V^(n-3) times the target moment evaluated at (s,v) = (W/V,V).
        target = sum(int(coef) * W**i * V**(n-3+k-i)
                     for (i, k), coef in moments[n])
        cleared = (V**(n-3)*mixture - target).exquo(p*q)
        residuals.append(cleared)
    residuals.append(u*p*q*v1*v2*V - ring_q.one)
    return symbols, [S.Poly.from_dict(dict(f), symbols, domain=S.QQ) for f in residuals]


def check_unequal_mean_equations(symbols, equations):
    """Compare the generators to direct four-node expansions at an asymmetric point."""
    from math import comb

    p, q = S.Rational(2, 5), S.Rational(3, 5)
    V, target_s = S.Rational(49, 50), S.Rational(-941, 245)
    parameters = dict(zip(symbols, (p, S.Rational(-3, 4), 2, 2, -1, S.Rational(-1250, 441))))
    gap = S.sqrt(target_s**2 + 4*V)
    target_roots = ((target_s-gap)/2, (target_s+gap)/2)

    def direct(n, mean, a, b):
        # Centered two-node coefficients have mass one and first moment zero.
        left, right = b/(b-a), -a/(b-a)
        return S.expand(sum(comb(3, k)*left**(3-k)*right**k
                            * (mean + (3-k)*a + k*b)**n for k in range(4)))

    for n in range(10):
        discrepancy = (p*direct(n, q, S.Rational(1, 2), S.Rational(3, 2))
                       + q*direct(n, -p, S.Integer(-2), S.Integer(1))
                       - direct(n, 0, *target_roots))
        if n < 4:
            assert discrepancy == 0
        else:
            assert equations[n-4].eval(parameters) == V**(n-3)*discrepancy/(p*q)
    assert equations[-1].eval(parameters) == 0


def probe_groebner():
    prime = 32003
    symbols, equations = unequal_mean_equations()
    check_unequal_mean_equations(symbols, equations)
    print("Exact expansion control passed for orders 0 through 9.", flush=True)
    generators = []
    for label, equation in zip((*range(4, 10), "saturation"), equations):
        denominator, integer_poly = equation.clear_denoms(convert=True)
        content, primitive = integer_poly.primitive()
        assert denominator % prime and content % prime
        reduced = primitive.set_modulus(prime)
        generators.append(reduced)
        print(f"{label}: degree {reduced.total_degree()}, {len(reduced.terms())} terms", flush=True)
    print(f"Starting SymPy {S.__version__} Buchberger, grevlex, GF({prime}).", flush=True)
    basis = S.groebner(generators, *symbols, order="grevlex", modulus=prime, method="buchberger")
    print("Basis size:", len(basis), "unit ideal:", basis.polys == [S.Poly(1, *symbols, modulus=prime)])
    print("Leading monomials:", [poly.LM(order=basis.order).exponents for poly in basis.polys])


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--groebner", action="store_true", help="run the unequal-means finite-field pilot")
    if parser.parse_args().groebner:
        probe_groebner()
