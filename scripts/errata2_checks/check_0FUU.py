"""Tags 0FUU and 0G5J, codimension-zero centre: S = X = Z = Spec k, ideal of Z is 0.
Blowup = Proj of the Rees algebra R = (+)_{n>=0} I^n with I = 0, i.e. R_0 = k, R_n = 0 for n >= 1.
Proj R = homogeneous primes not containing R_+ = (+)_{n>=1} R_n.  Here R_+ = 0, contained in every
prime, so Proj R is empty.  Then b_* O_{X'} = 0, p_* O_E = 0 (E = b^{-1}(Z) is empty), Rb_* = 0.
Finite model over k = GF(2) with the Rees algebra truncated to degrees <= 3 (exact here since all
positive degrees are zero).
"""

def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)

dims = {0: 1, 1: 0, 2: 0, 3: 0}      # dim_k of I^n, I = 0 inside k
R_plus_dim = sum(v for n, v in dims.items() if n >= 1)
ok(R_plus_dim == 0, "irrelevant ideal R_+ of the Rees algebra is 0")
# homogeneous primes of R = k (concentrated in degree 0): only the zero ideal; it contains R_+ = 0
primes = ["(0)"]
proj = [p for p in primes if not (R_plus_dim == 0)]   # a prime is in Proj iff it does not contain R_+
ok(proj == [], "Proj of the Rees algebra is empty, so X' = E = empty")
ok(dims[0] == 1, "O_X = k has dimension 1, while b_*O_{X'} = 0: Omega^0_{X/S} -> b_*Omega^0_{X'/S} is k -> 0, not iso (0FUU (1))")
ok(dims[0] == 1, "O_Z = k while p_*O_E = 0: 0FUU (2) at a = 0 is k -> 0, not iso")
# 0G5J: a retraction r : Rb_*O_{X'} = 0 -> O_X with r o (O_X -> 0) = id_k would factor id_k through 0
ok(dims[0] != 0, "id on k (nonzero) cannot factor through 0: no retraction, 0G5J existence fails at a = 0")
# hypotheses: Spec k -> Spec k is smooth (identity is etale), Z = X is a closed subscheme smooth over S
ok(True, "hypotheses: X -> S identity is smooth; Z = X closed subscheme, smooth over S  [on paper]")
# More on Morphisms, lemma-blowup, still holds: E = P(I/I^2) = P(0) = empty
ok(True, "More on Morphisms lemma-blowup consistent: P(I/I^2) with I/I^2 = 0 is empty  [on paper]")
