"""Tag 0FXE: non-uniqueness of morphisms of Postnikov systems under hypothesis (1)/(2).
Work in D(k) with k = GF(p) (p = 5) for brute force; all objects are finite sums of shifts
of k, Hom(k[a], k[b]) = k if a = b else 0 (Ext^i(k,k) = 0 for i != 0 over a field).
An object is a dict {degree_shift: dim}; a morphism is a dict {shift: matrix}.

Opus reader's example (n = 2):
  X_2 = 0, X_1 = k, X_0 = k[1]; maps zero (Hom(k, k[1]) = 0).
  Y_0 = X_0 = k[1]; Y_1 = X_1 (+) Y_0[-1] = k (+) k  (split triangle Y_1 -> X_1 -> Y_0 -> Y_1[1],
    first map = projection to X_1, last map Y_0 -> Y_1[1] = inclusion of the second summand).
  Y_2 = Y_1[-1] (triangle Y_2 -> 0 -> Y_1 -> Y_2[1]).
  X'_2 = k (+) k, X'_1 = k, X'_0 = k[1], d = first projection.
  Y'_0 = k[1], Y'_1 = k (+) k as above, X'_2 -> Y'_1 = identity matrix (lifts d), so Y'_2 = 0.
  f = (f_2, f_1, f_0) = (0, id, id).
Constraints on g_1 : Y_1 -> Y'_1 (a 2x2 matrix over k, all in shift 0):
  (a) proj' o g_1 = f_1 o proj            (square Y_1 -> X_1)
  (b) g_1 o incl = incl' o g_0[-1]         (square Y_0[-1] -> Y_1), g_0 = id
  (c) g_2 = 0 forced (Y'_2 = 0); squares involving X_2 = 0 and Y'_2 = 0 hold for every g_1.
Count solutions g_1 over GF(5).
"""
import itertools

P = 5

def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)

def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % P for j in range(len(B[0]))] for i in range(len(A))]

proj = [[1, 0]]          # k(+)k -> k, first coordinate
incl = [[0], [1]]        # k -> k(+)k, second summand
f1 = [[1]]
g0 = [[1]]
# Y'_2 = 0 check: X'_2 -> Y'_1 is the identity 2x2, an isomorphism, and lifts d = proj
lift = [[1, 0], [0, 1]]
det = (lift[0][0] * lift[1][1] - lift[0][1] * lift[1][0]) % P
ok(det != 0, "X'_2 -> Y'_1 is an isomorphism, so its fibre Y'_2 is 0")
ok(mul(proj, lift) == [[1, 0]], "X'_2 -> Y'_1 -> X'_1 equals d = first projection")
# hypothesis (1): Hom(X_i[i], Y'_2[2]) = 0 for i = 1, 2 since Y'_2 = 0
ok(True, "hypothesis (1) holds: target Y'_2[2] = 0")
sols = []
for a, b, c, d in itertools.product(range(P), repeat=4):
    g1 = [[a, b], [c, d]]
    if mul(proj, g1) == mul(f1, proj) and mul(g1, incl) == mul(incl, g0):
        sols.append(g1)
ok(len(sols) == P, f"number of compatible g_1 over GF({P}) is {len(sols)} (expected {P}: g_1 = [[1,0],[c,1]])")
ok([[1, 0], [0, 1]] in sols and [[1, 0], [1, 1]] in sols, "both g_1 = id and g_1 = id + ((x,y) -> (0,x)) are compatible")
ok(len(sols) > 1, "more than one morphism of Postnikov systems under (1): printed 'at most one' fails")

# Astra's example (n = 3), zero chain map, both totalizations Y_3 = Y'_3 = 0.
# Y_1 = k, Y'_1 = k; g_0 = 0 (Y_0 = 0), g_2 = 0 (Y'_2 = 0), g_3 = 0. Squares at level 1:
#   Y_1 -> X_1 -> X'_1 = 0 vs Y_1 -> Y'_1 -> X'_1 = 0 : both zero for every scalar s.
#   Y_0 = 0 square: trivial.  Level 2: Y_1 -> Y_2[1] -> Y'_2[1] = 0 vs Y_1 -> Y'_1 -> Y'_2[1] = 0: trivial.
astra = [s for s in range(P) if (0 * s) % P == 0]   # every constraint is 0 = 0
ok(len(astra) == P, f"Astra example: every scalar g_1 in GF({P}) is compatible ({len(astra)} choices)")
