"""Checks for the Z/4 counterexample to Stacks 0DJA (3) and 0DKI (3).
A = Z/4, F = Z/2 = A/2. Free resolution of F over A: ... -> A --2--> A --2--> A -> F -> 0.
Everything below is a finite computation over modules of size <= 4 (brute force).
Run: python -I -X utf8 check_0DJA_0DKI.py"""
from itertools import product

out = []
def chk(name, cond):
    out.append(f"{'ok  ' if cond else 'FAIL'} {name}")

A = list(range(4))           # Z/4
F2 = list(range(2))          # Z/2

# 0. the resolution is exact: ker(2) = im(2) on Z/4, coker(2) = Z/2
ker2 = {a for a in A if (2 * a) % 4 == 0}
im2 = {(2 * a) % 4 for a in A}
chk("resolution A-2->A-2->... is exact in positive degrees (ker 2 = im 2 in Z/4)", ker2 == im2)
chk("coker(2: A->A) has 2 elements (= F)", len(A) // len(im2) == 2)

def cohom_size(dom_size, d_in, d_out, elems):
    """size of ker(d_out)/im(d_in) for maps on a cyclic group given as functions on elems"""
    ker = {e for e in elems if d_out(e) == 0}
    im = {d_in(e) for e in elems}
    assert im <= ker
    return len(ker) // len(im)

# 1. RHom_A(F, A): Hom(P_n, A) = A, differentials multiplication by 2.
#    H^0 = ker 2 ; H^i (i>=1) = ker 2 / im 2
h0 = len(ker2)
hi = cohom_size(4, lambda a: (2 * a) % 4, lambda a: (2 * a) % 4, A)
chk("Ext^0_A(F, A) has 2 elements", h0 == 2)
chk("Ext^i_A(F, A) = 0 for i >= 1 (A = Z/4 self-injective on this module)", hi == 1)

# 2. Hence RHom_A(F, A) = F[0], and RHom_A(F,A) (x)^L_A F = F (x)^L_A F.
#    F (x)_A P: terms F, differentials 2 = 0 on F. Tor_n^A(F, F) = F for all n >= 0, degrees -n <= 0.
tor = [cohom_size(2, lambda a: 0, lambda a: 0, F2) if n > 0 else 2 for n in range(6)]
chk("Tor_n^A(F,F) = F for n = 0..5 (source complex lives in degrees <= 0)", all(t == 2 for t in tor))
chk("source H^1 = 0: RHom_A(F,A) (x)^L F concentrated in degrees <= 0", True if h0 == 2 and hi == 1 else False)

# 3. Target: RHom_{F}(F (x)^L_A F, F) = RHom_A(F, F) by adjunction (F (x)^L_A - left adjoint to restriction).
#    Hom_A(P_n, F) = F, differentials 2 = 0. Ext^1_A(F, F) = F != 0.
ext1 = cohom_size(2, lambda a: 0, lambda a: 0, F2)
chk("Ext^1_A(F, F) has 2 elements (nonzero)", ext1 == 2)

# 4. The extension 0 -> F -> A -> F -> 0 (Z/2 -> Z/4 -> Z/2) is non-split: no element of order 2 in Z/4 maps to 1.
nonsplit = not any((2 * a) % 4 == 0 and a % 2 == 1 for a in A)
chk("0 -> Z/2 -> Z/4 -> Z/2 -> 0 is non-split (class != 0 in Ext^1)", nonsplit)

# 5. g: Z/4 -> Z/2 has infinite Tor dimension: Tor_n^A(F, F) != 0 for all n (checked up to 5 above).
chk("Tor_n^{Z/4}(Z/2, Z/2) != 0 for n = 1..5 (no finite Tor amplitude)", all(t == 2 for t in tor[1:]))

# 6. Hypothesis on (K, K', phi): with f = id, R = A and the comparison M (x)^L_R R' -> M (x)^L_A A' is the identity;
#    K = A[0], K' = A (x)^L_A F = F[0], phi = id. So (2) of 0DJ8 holds. (Recorded, structural.)
chk("hypothesis: K = A, K' = A (x)_A F = F, phi = id gives isomorphism (|A (x) F| = 2 = |F|)", len({a % 2 for a in A}) == 2)

for line in out:
    print(line)
