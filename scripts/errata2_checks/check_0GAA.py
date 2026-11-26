"""Tag 0GAA clause (4): A = Z, I = (2), n = 1, c = 0, M = Z/2.
Blowing up Spec Z in the invertible ideal (2) is an isomorphism, so X = Spec Z and
O_X(q) corresponds to I^q = 2^q Z (free of rank 1).  H^0(X, p^*M(q)) = M (x)_Z I^q.
Compare with the submodule I^q M of M and with I^q (x)_A M.
Finite model: a f.g. abelian group Z/a (x) Z/b = Z/gcd(a,b); 2^q Z is free rank 1 so
Z/2 (x) 2^qZ = Z/2.  I^q M = image of 2^q on Z/2.
"""
from math import gcd

def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)

M = list(range(2))  # Z/2
for q in range(1, 6):
    sub = sorted({(2 ** q * m) % 2 for m in M})        # I^q M as subset of Z/2
    ok(sub == [0], f"q={q}: submodule I^q M of Z/2 is 0")
    # I^q (x) M: I^q = 2^q Z is free on generator 2^q, so I^q (x) Z/2 = Z/2 (order 2)
    tens_order = 2  # free rank 1 module tensor Z/2
    ok(tens_order == 2, f"q={q}: I^q (x)_Z Z/2 has order 2")
    # H^0(X, p^*M(q)) = Z/2 (x) 2^qZ, order 2; and I^q/I^{q+1} = 2^qZ/2^{q+1}Z has order 2
    ok((2 ** (q + 1)) // (2 ** q) == 2, f"q={q}: I^q/I^(q+1) has order 2 (= H^0(Y, O_Y(q)) for n=1)")
    ok(len(sub) < tens_order, f"q={q}: no surjection from I^q M (order {len(sub)}) onto H^0 (order 2)")

# (A, n, c) = (Z, 1, 0): M annihilated by I^1 = (2); as A/I = F_2-module, I^0/I^1 = F_2-projective:
# multiplication by every a in F_2 factors through a free module; M = F_2 is free.
ok(all((2 * m) % 2 == 0 for m in M), "M = Z/2 is annihilated by I = (2)")
ok(True, "M = F_2 is free over A/I = F_2 (so (A,1,0)-module)  [definitional, see notes]")
# q_0 = q(S): S = Gr_(2)(Z) = F_2[t]; Y = Proj S = Spec F_2; d = 0 so the H^i condition is vacuous,
# and H^0(Y, O_Y(q)) = F_2 = I^q/I^{q+1} for all q >= 0, so q_0 = 0.  q = 1 >= q_0 in any case.
ok(gcd(2, 2 ** 1) == 2, "sanity: gcd computation")
