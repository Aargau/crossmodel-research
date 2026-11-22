# Sign test of the referee's boxed identity in the simplest case.
# U = A^1, trivial sheaf, pi = id, so V = H^1_c(A^1) = 0 and D = k.
# Y: sum a_i x_i + sum x_i x_{i+1} = c in A^k over F_p.
# Claim under test: for a good section, (-1)^(k-1) (p*#Y - p^k) = Tr(Frob | K), a power sum with
# positive multiplicities. Sections are classified smooth/singular by brute force (the critical
# locus is an affine subspace defined over F_p on which the equation is constant).
import itertools, random
from collections import defaultdict
random.seed(11)
for k in (2, 3, 4, 5, 6):
    for p in (3, 5, 7):
        if p**k > 130000: continue
        res = defaultdict(set)
        for _ in range(12):
            a = [random.randrange(p) for _ in range(k)]; c = random.randrange(p)
            N = 0; singular = False
            for x in itertools.product(range(p), repeat=k):
                if (sum(a[i]*x[i] for i in range(k)) + sum(x[i]*x[i+1] for i in range(k-1)) - c) % p: continue
                N += 1
                if all((a[i] + (x[i-1] if i else 0) + (x[i+1] if i < k-1 else 0)) % p == 0 for i in range(k)):
                    singular = True
            res['singular' if singular else 'smooth'].add((-1)**(k-1) * (p*N - p**k))
        print('k=%d p=%d  smooth:' % (k, p), sorted(res['smooth']), ' singular:', sorted(res['singular']))

# Odd k: the quadratic part has a one-dimensional kernel spanned by v = (1,0,-1,0,1,...).
# Split the smooth sections by whether the linear part is transverse to it (a.v != 0).
print('--- odd k, smooth sections split by a.v')
random.seed(5)
for k in (3, 5):
    v = [(1 if (i//2) % 2 == 0 else -1) if i % 2 == 0 else 0 for i in range(k)]
    for p in (3, 5, 7):
        if p**k > 130000: continue
        res = defaultdict(set)
        for _ in range(30):
            a = [random.randrange(p) for _ in range(k)]; c = random.randrange(p)
            N = 0; singular = False
            for x in itertools.product(range(p), repeat=k):
                if (sum(a[i]*x[i] for i in range(k)) + sum(x[i]*x[i+1] for i in range(k-1)) - c) % p: continue
                N += 1
                if all((a[i] + (x[i-1] if i else 0) + (x[i+1] if i < k-1 else 0)) % p == 0 for i in range(k)):
                    singular = True
            if singular: continue
            key = 'a.v != 0' if sum(a[i]*v[i] for i in range(k)) % p else 'a.v == 0'
            res[key].add((-1)**(k-1) * (p*N - p**k))
        print('k=%d p=%d ' % (k, p), {kk: sorted(vv) for kk, vv in sorted(res.items())})
