"""0GKK: stalk-level Mayer-Vietoris maps at a point of U cap V, coefficients Z/n.

At a geometric point of U cap V all three extensions by zero have stalk F_x, the sequence is
F_x -> F_x + F_x -> F_x.  Check: unsigned first map (1,1) with sum map composes to 2;
signed first map (1,-1) gives a short exact sequence.  At a point of U minus V the sequence is
0 -> F_x -> F_x -> 0 with the identity, exact for any sign.  Brute force over Z/n, n = 2..7.
"""


def run():
    ok_all = True
    for n in range(2, 8):
        G = range(n)
        for name, first in (("unsigned", (1, 1)), ("signed", (1, n - 1))):
            f = lambda s: ((first[0] * s) % n, (first[1] * s) % n)
            g = lambda a, b: (a + b) % n
            comp = {g(*f(s)) for s in G}
            is_complex = comp == {0}
            inj = len({f(s) for s in G}) == n
            surj = {g(a, b) for a in G for b in G} == set(G)
            ker_g = {(a, b) for a in G for b in G if g(a, b) == 0}
            im_f = {f(s) for s in G}
            exact_mid = ker_g == im_f
            ses = is_complex and inj and surj and exact_mid
            if name == "unsigned":
                comp2 = all(g(*f(s)) == (2 * s) % n for s in G)
                expect = (n == 2)  # unsigned is exact only when 2 = 0
                good = comp2 and (ses == expect)
                print("%s n=%d unsigned: composite is mult by 2: %s; short exact: %s (expected %s)"
                      % ("ok" if good else "FAIL", n, comp2, ses, expect))
            else:
                good = ses
                print("%s n=%d signed (1,-1),(1,1): short exact: %s" % ("ok" if good else "FAIL", n, ses))
            ok_all &= good
    print("ok all" if ok_all else "FAIL some")


run()
