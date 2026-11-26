"""Machine checks for the counterexample to Stacks 0DZ2 as printed (REVIEW-0DZ2.md).

Run: python -X utf8 check_0DZ2_example.py     (needs sympy; do not pass -I)

Setting: k = F_2, R = k[s,t]/(s t (s+t+1)), f = s+t, g = (s+1)(t+1), c = t(s+t+1),
wp(a) = a^2 + a. The checks are polynomial identities over F_2. Membership in the principal
ideal (s t (s+t+1)) is tested by reduction against its one generator. What is checked here is
arithmetic only; the argument that turns it into a counterexample is in the review.
"""
from sympy import Poly, expand, reduced, symbols

s, t, e, a, b, x = symbols("s t e a b x")
REL = s * t * (s + t + 1)
f = s + t
g = (s + 1) * (t + 1)
c = t * (s + t + 1)
results = []


def zero_in_R(expr) -> bool:
    _, rem = reduced(expand(expr), [REL], s, t, modulus=2)
    return rem == 0


def mod2(expr, *gens) -> Poly:
    return Poly(expand(expr), *gens, modulus=2)


def check(name: str, ok: bool) -> None:
    results.append(ok)
    print("PASS" if ok else "FAIL", name)


# A. f is a unit modulo g in R: 1 = g + f (1 + s t) in R.
check("A1  1 = g + f(1 + st) in R", zero_in_R(1 + g + f * (1 + s * t)))

# B. c = wp(c/f) in R_f and c = wp(c/g) in R_g. Cleared of denominators:
#    c^2 + c f = c f^2 and c^2 + c g = c g^2 in R.
check("B1  c(c + f + f^2) = 0 in R, so c = wp(c/f) in R_f", zero_in_R(c * (c + f + f**2)))
check("B2  c(c + g + g^2) = 0 in R, so c = wp(c/g) in R_g", zero_in_R(c * (c + g + g**2)))
check("B3  c/f + c/g = c/(fg) in R_fg:  c(f + g) = c in R", zero_in_R(c * (f + g) + c))

# C. Restrictions to the three lines L1: s = 0, L2: t = 0, L3: s = t + 1.
check("C1  c on L1 is t^2 + t", mod2(c.subs(s, 0), t) == mod2(t**2 + t, t))
check("C2  c on L2 is 0", mod2(c.subs(t, 0), s).is_zero)
check("C3  c on L3 is 0", mod2(c.subs(s, t + 1), t).is_zero)
check("C4  f on L1, L2, L3 is t, s, 1",
      mod2(f.subs(s, 0), t) == mod2(t, t) and mod2(f.subs(t, 0), s) == mod2(s, s)
      and mod2(f.subs(s, t + 1), t) == mod2(1, t))
check("C5  g on L1, L2, L3 is t+1, s+1, t(t+1)",
      mod2(g.subs(s, 0), t) == mod2(t + 1, t) and mod2(g.subs(t, 0), s) == mod2(s + 1, s)
      and mod2(g.subs(s, t + 1), t) == mod2(t * (t + 1), t))
check("C6  c/(fg) on L1 is 1:  c = f g on L1",
      mod2(c.subs(s, 0), t) == mod2((f * g).subs(s, 0), t))

# D. c is not in wp(R). On L1 the solutions of x^2 + x = t^2 + t in k[t] are t and t + 1
#    (two solutions differ by a root of d^2 + d, and k[t] is a domain). Each takes different
#    values at t = 0 and t = 1. On L2 and L3 a solution of x^2 + x = 0 is a constant. A
#    solution in R would need equal values at the three vertices, forcing x(0) = x(1) on L1.
for name, sol in (("t", t), ("t + 1", t + 1)):
    check("D1  x = %s solves x^2 + x = t^2 + t" % name,
          mod2(sol**2 + sol + t**2 + t, t).is_zero)
    check("D2  x = %s has different values at t = 0 and t = 1" % name,
          mod2(sol.subs(t, 0) + sol.subs(t, 1), t) == mod2(1, t))
check("D3  x^2 + x + t^2 + t = (x + t)(x + t + 1)",
      mod2(x**2 + x + t**2 + t, x, t) == mod2((x + t) * (x + t + 1), x, t))

# E. The equation for the action of y: with n = e a + e^2 b and e^3 = 0,
#    n^2 + e n + e^2 c = e^2 (a^2 + a + c).
n = e * a + e**2 * b
lhs = mod2(n**2 + e * n + e**2 * x, e, a, b, x)
rhs = mod2(e**2 * (a**2 + a + x), e, a, b, x)
diff = lhs - rhs
check("E1  n^2 + e n + e^2 c = e^2(a^2 + a + c) modulo e^3",
      all(m[0] >= 3 for m in diff.monoms()))

# F. The triangle: s t (s+t+1) has three distinct linear factors, pairwise meeting in
#    (0,0), (0,1), (1,0); f vanishes only at (0,0), g only at (0,1) and (1,0).
pts = {"(0,0)": (0, 0), "(0,1)": (0, 1), "(1,0)": (1, 0)}
vals = {k: (int(f.subs({s: p[0], t: p[1]})) % 2, int(g.subs({s: p[0], t: p[1]})) % 2)
        for k, p in pts.items()}
check("F1  (f, g) at (0,0), (0,1), (1,0) is (0,1), (1,0), (1,0)",
      vals == {"(0,0)": (0, 1), "(0,1)": (1, 0), "(1,0)": (1, 0)})

# G. A referee's own choice, found without seeing ours: c2 = s t, with local roots s/f on
#    D(f) and s^2 t/g on D(g). It differs from c by wp(t), so it is the same class.
c2 = s * t
check("G1  c + c2 = wp(t) in R", zero_in_R(c + c2 + t**2 + t))
check("G2  c2 = wp(s/f) in R_f:  s^2 + s f = c2 f^2 in R",
      zero_in_R(s**2 + s * f + c2 * f**2))
check("G3  c2 = wp(s^2 t/g) in R_g:  g (s^4 t^2 + s^2 t g + c2 g^2) = 0 in R",
      zero_in_R(g * (s**4 * t**2 + s**2 * t * g + c2 * g**2)))
check("G4  c2 on L1, L2, L3 is 0, 0, s^2 + s",
      mod2(c2.subs(s, 0), t).is_zero and mod2(c2.subs(t, 0), s).is_zero
      and mod2(c2.subs(t, s + 1), s) == mod2(s**2 + s, s))

# H. Identities from the second referee's report.
check("H1  f^2 + 1 = (s+t+1) g in R, so f is its own inverse modulo g",
      zero_in_R(f**2 + 1 + (s + t + 1) * g))
check("H2  c + f + f^2 = s(s+t+1) over F_2",
      mod2(c + f + f**2, s, t) == mod2(s * (s + t + 1), s, t))
check("H3  c + g + g^2 = s(1 + s + s t^2) over F_2",
      mod2(c + g + g**2, s, t) == mod2(s * (1 + s + s * t**2), s, t))
check("H4  st/g and (s+t+1)/g are idempotents of R_g that sum to 1",
      zero_in_R(g * (s * t) * (s * t + g)) and zero_in_R(g * (s + t + 1) * (s + t + 1 + g))
      and zero_in_R(g * (s * t + s + t + 1 + g)))

# I. The blind reader's own example: S = F_2[j, w] inside F_2[t], j = t^2 + t, w = t j
#    (a nodal cubic), relation u^2 + e u + e^2 j, J' = (j), Q' an Artin-Schreier cover
#    y^2 + y = j localized at y + 1.
j = t**2 + t
w = t * j
check("I1  j and w take equal values at t = 0 and t = 1, so every element of S does",
      all(int(p.subs(t, 0)) % 2 == int(p.subs(t, 1)) % 2 for p in (j, w)))
check("I2  t = w/j in S_j solves x^2 + x = j", mod2(t**2 + t + j, t).is_zero)
check("I3  t and t + 1 take different values at 0 and 1, so neither is in S",
      all((int(p.subs(t, 0)) + int(p.subs(t, 1))) % 2 == 1 for p in (t, t + 1)))
check("I4  modulo j the cover is y(y + 1), so inverting y + 1 leaves the factor y = 0",
      mod2((x**2 + x + j).subs(t, 0), x) == mod2(x * (x + 1), x))

print("%d checks, %d passed" % (len(results), sum(results)))
raise SystemExit(0 if all(results) else 1)
