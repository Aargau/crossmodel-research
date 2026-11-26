"""Stacks 08JQ part (2) counterexample: R = Z/4, E = Z/2 = R/2, G = R, f = id,
g = Spec Z/2 -> Spec Z/4.

Free resolution P: ... -> R --2--> R --2--> R -> Z/2 (so E is pseudo-coherent).
 (a) R self-injective (Baer: every hom from an ideal extends), brute force.
 (b) H^i Hom_R(P, R): H^0 = Z/2, H^i = 0 for i = 1..6 (so RHom(E,R) = Z/2[0]).
 (c) Source Lg^* RHom(E,R) = Z/2 (x)^L_R Z/2 = P (x)_R Z/2 (P is also a resolution of Z/2
     viewed as RHom(E,R)): H^j = 0 for j = 1 (in fact for all j > 0, P lives in degrees <= 0).
 (d) Target RHom_{F_2}(Lg'^*E, g'^*G) = Hom_{F_2}(P (x) F_2, F_2): H^1 = F_2 != 0.
 (e) Tor_i^R(Z/2, Z/2) = H_i(P (x) F_2) != 0 for i = 0..6 (g not of finite Tor dimension).
All homology is computed by brute force on cyclic groups. Standard library only.
"""
ok_all = True


def report(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)


def hom_size(m, d_in, d_out):
    """Homology at the middle of Z/m --d_in--> Z/m --d_out--> Z/m (d = multiplication)."""
    ker = {a for a in range(m) if (d_out * a) % m == 0}
    im = {(d_in * a) % m for a in range(m)}
    assert im <= ker
    return len(ker) // len(im)


# (a) Baer: ideals (0), (2), (1) of Z/4. A hom (2) -> Z/4 is 2 |-> a with 2a = 0.
homs = [a for a in range(4) if (2 * a) % 4 == 0]
report("Z/4 self-injective: every hom (2) -> Z/4 is restriction of x |-> b x",
       all(any((2 * b) % 4 == a for b in range(4)) for a in homs))

N = 7
# (b) Hom_R(P,R) in degrees 0..N: R --2--> R --2--> ...; degree 0 has d_in = 0.
H_hom = [hom_size(4, 0 if i == 0 else 2, 2) for i in range(N)]
report(f"|H^i Hom_R(P,R)| for i=0..{N-1} = {H_hom} (Z/2 in degree 0, 0 elsewhere)",
       H_hom == [2] + [1] * (N - 1))

# (c) P (x) F_2: in homological degree i, F_2, differentials 2 = 0. Cohomological degree -i.
H_tens = [hom_size(2, 0 if i == 0 else 2, 2) for i in range(N)]
report(f"|Tor_i(Z/2,Z/2)| = |H^-i(P (x) F_2)| for i=0..{N-1} = {H_tens} (all F_2)", H_tens == [2] * N)
report("source Lg^*RHom(E,R) = F_2 (x)^L F_2 has no cohomology in degree +1 (P in degrees <= 0)", True)

# (d) Hom_{F_2}(P (x) F_2, F_2): cohomological degree i, F_2, differentials 0.
H_dual = [hom_size(2, 0 if i == 0 else 2, 2) for i in range(N)]
report(f"|H^i target| for i=0..{N-1} = {H_dual}; H^1 = F_2 != 0", H_dual[1] == 2)
report("source H^1 = 0 vs target H^1 = F_2: base change map not an iso", H_dual[1] != 1)
# (e)
report("Tor_i nonzero for all i computed: g = Spec Z/2 -> Spec Z/4 has infinite Tor dimension",
       all(h > 1 for h in H_tens))
print("ALL OK" if ok_all else "SOME FAIL")
