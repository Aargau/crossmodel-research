"""Check Stacks 074E (6) "End_B(N) = A" at N = 0, by brute force over F_2.

Modules are right modules (brauer.tex conventions); for A = k = F_2 and A = Mat(2x2, F_2)
we compute B = End_A(N) and End_B(N) as sets of F_2-matrices and compare sizes with A.
Cases: A = F_2 with N = F_2^r, r = 0, 1, 2; A = Mat_2(F_2) with N = 0 and N = F_2^2 (row vectors,
the simple right module). Standard library only.
"""
import itertools

def mats(n):
    for entries in itertools.product((0, 1), repeat=n * n):
        yield tuple(tuple(entries[i * n:(i + 1) * n]) for i in range(n))

def mul(X, Y, n):
    return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(n)) % 2 for j in range(n)) for i in range(n))

def commutant(S, n):
    """all n x n F_2 matrices commuting with every element of S (n = 0 gives the one empty matrix)"""
    return [X for X in mats(n) if all(mul(X, Y, n) == mul(Y, X, n) for Y in S)]

out = []
def rep(name, ok):
    out.append(f"{'ok' if ok else 'FAIL'}  {name}")

# A = F_2 acting on N = F_2^r by scalars. End_A(N) = all r x r matrices. End_B(N) = commutant.
for r in (0, 1, 2):
    B = list(mats(r))
    EB = commutant(B, r)
    sizeA = 2
    if r == 0:
        rep(f"A=F_2, N=0: |End_B(N)| = {len(EB)} != |A| = 2 (claim (6) fails)", len(EB) != sizeA)
    else:
        rep(f"A=F_2, N=F_2^{r}: |End_B(N)| = {len(EB)} == |A| = 2 (claim (6) holds)", len(EB) == sizeA)

# A = Mat_2(F_2) (16 elements), simple right module N = F_2^2 (row vectors, x.a = x a).
A = list(mats(2))
# right action x -> x a is given by the matrix a acting on row vectors; A-linear endomorphisms of N
# are maps phi(x) = x P (as row-vector maps, phi(x a) = phi(x) a) i.e. P commuting with all a.
EndA = commutant(A, 2)
rep(f"A=Mat2(F2), N=F2^2: |End_A(N)| = {len(EndA)} (= 2, the scalars)", len(EndA) == 2)
EB = commutant(EndA, 2)
rep(f"A=Mat2(F2), N=F2^2: |End_B(N)| = {len(EB)} == |A| = 16", len(EB) == 16)
# N = 0
EB0 = commutant(list(mats(0)), 0)
rep(f"A=Mat2(F2), N=0: |End_B(N)| = {len(EB0)} != |A| = 16 (claim (6) fails)", len(EB0) != 16)

for line in out:
    print(line)
print("ALL OK" if all(l.startswith('ok') for l in out) else "SOME FAIL")
