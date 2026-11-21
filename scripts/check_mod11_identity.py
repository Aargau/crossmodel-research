from mpmath import mp, mpf, mpc, exp, pi, sqrt, nstr
N = 240
# f = s/q = prod (1+q^m)^24, exact integers
f = [1]+[0]*N
for m in range(1, N+1):
    for _ in range(24):
        for i in range(N, m-1, -1): f[i] += f[i-m]
def power(f, alpha, n):           # coefficients 0..n of f^alpha, f[0]=1, exact
    g = [1]+[0]*n
    for k in range(1, n+1):
        tot = sum((alpha*j - (k-j))*f[j]*g[k-j] for j in range(1, k+1))
        assert tot % k == 0; g[k] = tot//k
    return g
a = [0]*(N+1)                     # Lagrange: a_n = (1/n)[q^{n-1}] f^{-n}
for n in range(1, N+1):
    c = power(f, -n, n-1)[n-1]; assert c % n == 0; a[n] = c//n
print('nonzero mod 11: first 60 ->', sum(1 for x in a[1:61] if x % 11), '| first 240 ->', sum(1 for x in a[1:] if x % 11))
p = 11; M = 200
def mul(x, y): 
    r = [0]*(M+1)
    for i, u in enumerate(x):
        if u:
            for j in range(M+1-i): r[i+j] = (r[i+j] + u*y[j]) % p
    return r
def inv(x):
    r = [0]*(M+1); r[0] = pow(x[0], -1, p)
    for k in range(1, M+1): r[k] = (-r[0]*sum(x[j]*r[k-j] for j in range(1, k+1))) % p
    return r
num = [(n+1)*a[n+1] % p for n in range(M+1)]      # Q'(s)
den = [a[n+1] % p for n in range(M+1)]            # Q(s)/s
L = mul(num, inv(den)); L5 = L
for _ in range(4): L5 = mul(L5, L)
lhs = mul(L5, mul([1,9]+[0]*(M-1), [1,9]+[0]*(M-1)))
rhs = mul([1,3]+[0]*(M-1), [1,5]+[0]*(M-1))
print('(sQ\'/Q)^5 (1+9s)^2 == (1+3s)(1+5s) mod 11 through s^%d:' % M, lhs == rhs)
print('residues: 1/8 =', pow(8,-1,11), ' -1/256 =', (-pow(256,-1,11)) % 11, ' roots of numerator:', [s for s in range(11) if (1+3*s)*(1+5*s) % 11 == 0])
# complex identities E4, E6 in terms of theta and t (numerical)
mp.dps = 50; I = mpc(0,1)
def qs(tau): return exp(2*pi*I*tau)
def lam(k, tau):
    q = qs(tau); s = 0; n = 1
    while abs(q**n) > mpf(10)**(-55): s += n**(k-1)*q**n/(1-q**n); n += 1
    return s
E2 = lambda t: 1-24*lam(2,t); E4 = lambda t: 1+240*lam(4,t); E6 = lambda t: 1-504*lam(6,t)
def tt(tau):
    q = qs(tau); pr = 1; n = 1
    while abs(q**n) > mpf(10)**(-55): pr *= ((1-q**n)/(1-q**(2*n)))**24; n += 1
    return pr/q
for tau in (mpc('0.13','0.71'), I/2, (-1+I*sqrt(3))/2):
    th = 2*E2(2*tau)-E2(tau); t = tt(tau)
    print('E4 err', nstr(abs(E4(tau)-th**2*(t+256)/(t+64)), 3), '| E6 err', nstr(abs(E6(tau)-th**3*(t-512)/(t+64)), 3))
# orbit identities
for n in range(0, 5):
    g = lambda tau: tau/(2*n*tau+1)
    t1, t2 = I/2, (-1+I*sqrt(3))/2
    e1 = abs(qs(g(t1))**(1+n*n) - (-1)**n*qs(t1)); e2 = abs(qs(g(t2))**(4*n*n-2*n+1) - qs(t2))
    print('n=%d orbit identity errors:' % n, nstr(e1, 3), nstr(e2, 3))
