# Two cheap checks on the referee's verdict.
import itertools, random
# (1) The referee's numerical witness: E: y^2 = x^3 - x over F_3 and F_9.
def count_F3():
    return 1 + sum(1 for x in range(3) for y in range(3) if (y*y - (x**3 - x)) % 3 == 0)
# F_9 = F_3[i], i^2 = -1; elements (a,b) = a + b i
def mul(u, v): return ((u[0]*v[0] - u[1]*v[1]) % 3, (u[0]*v[1] + u[1]*v[0]) % 3)
def sub(u, v): return ((u[0]-v[0]) % 3, (u[1]-v[1]) % 3)
F9 = [(a, b) for a in range(3) for b in range(3)]
def count_F9():
    return 1 + sum(1 for x in F9 for y in F9 if mul(y, y) == sub(mul(x, mul(x, x)), x))
n1, n2 = count_F3(), count_F9()
a1 = 3 + 1 - n1; a2 = 9 + 1 - n2
print('E over F_3, F_9:', n1, n2, '| traces', a1, a2, '| consistent with T^2+3:', a2 == a1*a1 - 2*3)

# (2) Sign test of the boxed identity in the simplest case: U = A^1, trivial sheaf, pi = id.
# Then V = H^1_c(A^1) = 0, so (-1)^(k-1) (Q*#Y - Q^k) must equal Tr(Frob | K): a power sum with
# positive multiplicities. Y: sum a_i x_i + sum x_i x_{i+1} = c in A^k.
random.seed(7)
for k in (2, 3, 4, 5, 6):
    row = []
    for p in (3, 5, 7):
        if p**k > 300000: row.append('-'); continue
        vals = set()
        for _ in range(4):                       # a few random parameters; generic ones agree
            a = [random.randrange(p) for _ in range(k)]; c = random.randrange(p)
            N = sum(1 for x in itertools.product(range(p), repeat=k)
                    if (sum(a[i]*x[i] for i in range(k)) + sum(x[i]*x[i+1] for i in range(k-1)) - c) % p == 0)
            vals.add((-1)**(k-1) * (p*N - p**k))
        row.append(sorted(vals))
    print('k=%d  (-1)^(k-1)(Q*N - Q^k) over p=3,5,7 (set over 4 random hyperplanes):' % k, row)
