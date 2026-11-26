"""Check the finite pieces of the BZ/4 -> BZ/2 counterexample to Stacks 02XX.

Base C = one object *, End(*) = Z/2 (addition mod 2).
Total S = one object, End = Z/4; p = reduction mod 2.
Composition in a one-object category with abelian End is addition.
Standard library only.
"""
from itertools import product

Z4 = range(4)
red = lambda n: n % 2
ok_all = True


def report(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)


# 1. every morphism of S is strongly cartesian over its image.
# For one object: Mor(z,y) -> Mor(z,x) x_{Mor(pz,px)} Mor(pz,py),
# psi |-> (phi+psi, red psi); target = {(a,b): red a == red phi + b mod 2}.
cart = True
for phi in Z4:
    target = {(a, b) for a in Z4 for b in range(2) if red(a) == (red(phi) + b) % 2}
    image = [((phi + psi) % 4, red(psi)) for psi in Z4]
    cart &= len(set(image)) == len(image) and set(image) == target
report("every morphism of Z/4 is strongly cartesian over Z/2 (so p is fibred)", cart)

# 2. fibre over * : morphisms over id = kernel of red.
fibre = [n for n in Z4 if red(n) == 0]
report("fibre S_* has one object and End = {0,2} = Z/2", fibre == [0, 2])

# 3. every choice of pullbacks: phi_0 in {0,2} lifts id, phi_1 in {1,3} lifts gen.
choices = list(product([0, 2], [1, 3]))
report("there are 4 choices of pullbacks", len(choices) == 4)


def pullback_on_morphism(phi_f, psi):
    # unique psi' in fibre with phi_f o psi' = psi o phi_f
    sols = [s for s in fibre if (phi_f + s) % 4 == (psi + phi_f) % 4]
    assert len(sols) == 1
    return sols[0]


all_identity = True
for (p0, p1) in choices:
    phi = {0: p0, 1: p1}
    for f in (0, 1):
        for psi in fibre:
            all_identity &= pullback_on_morphism(phi[f], psi) == psi
report("for every choice, every pullback functor f^* is the identity functor of S_*", all_identity)

# Consequently (f o g)^* = g^* o f^* and id^* = id hold as equalities of functors,
# for every choice (objects: only one; morphisms: all functors are identity).
report("composition law and unit law hold on the nose for every choice", all_identity)

# 4. non-split: any S_F over BZ/2 contains w = (gen, id) with w o w = identity,
# lying over gen. Z/4 has no element n with 2n = 0 lying over gen.
no_order2_lift = all(not ((2 * n) % 4 == 0 and red(n) == 1) for n in Z4)
report("Z/4 has no element of order dividing 2 over the generator of Z/2", no_order2_lift)

# 4b. sanity: in S_F with F(*) = BZ/2 and trivial action, End = Z/2 x Z/2;
# no group isomorphism Z/4 -> Z/2 x Z/2 exists.
Z2xZ2 = [(a, b) for a in range(2) for b in range(2)]
add22 = lambda x, y: ((x[0] + y[0]) % 2, (x[1] + y[1]) % 2)
isos = 0
for img in product(Z2xZ2, repeat=4):
    if len(set(img)) != 4:
        continue
    if all(img[(a + b) % 4] == add22(img[a], img[b]) for a in Z4 for b in Z4):
        isos += 1
report("no group isomorphism Z/4 -> Z/2 x Z/2 (count = %d)" % isos, isos == 0)

# 5. no choice of pullbacks is a split cleavage (chosen lifts strictly
# unital and associative): would need phi_0 = 0 and phi_1 + phi_1 = phi_0.
split_cleavages = [(p0, p1) for (p0, p1) in choices if p0 == 0 and (p1 + p1) % 4 == p0]
report("no choice of pullbacks is a split cleavage (consistent with the library's corrected form)",
       split_cleavages == [])

# 6. the library's own first counterexample is over the terminal category; there
# S_F with F(pt) = S is isomorphic to S, so S is split: that example cannot
# refute the 'iff split' of the printed lemma. (Argument, recorded here only.)
print("ALL OK" if ok_all else "SOME CHECK FAILED")
