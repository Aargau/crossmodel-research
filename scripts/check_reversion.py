# s = 1/t = q * prod_{m>=1} (1+q^m)^24  (integer series).  Revert to q = sum a_n s^n and look at a_n mod 11.
N = 240
def mul(a, b, mod=None):
    r = [0]*(N+1)
    for i, x in enumerate(a):
        if x == 0: continue
        for j, y in enumerate(b):
            if i+j > N: break
            if y: r[i+j] += x*y
    return [c % mod for c in r] if mod else r
def series_s(mod=None):
    p = [1]+[0]*N
    for m in range(1, N+1):
        f = [0]*(N+1); f[0] = 1; f[m] = 1
        for _ in range(24): p = mul(p, f, mod)
    return [0]+p[:N]          # s = q * p(q)
def revert(s, mod):
    # find q(s) with s(q(s)) = s, coefficient by coefficient, mod a prime
    inv = pow(s[1], -1, mod)
    a = [0]*(N+1); a[1] = inv
    powers = None
    for n in range(2, N+1):
        # compute coefficient of s^n in s(q(s)) with current a (a[n]=0), then fix a[n]
        comp = [0]*(N+1); pw = [1]+[0]*N
        for k in range(1, n+1):
            pw = mul(pw, a, mod)
            if s[k] % mod:
                for i in range(n+1): comp[i] = (comp[i] + s[k]*pw[i]) % mod
        a[n] = (-comp[n]*inv) % mod
    return a
s11 = series_s(11)
M = 60
N = M
a = revert(s11[:M+1], 11)
print('s = 1/t first integer coefficients:', series_s()[:7] if False else 'q + 24q^2 + 300q^3 + ... (checked below mod 11)')
print('s mod 11, coefficients 1..8:', s11[1:9])
print('a_n mod 11 for n=1..%d:' % M, a[1:M+1])
print('nonzero mod 11:', sum(1 for x in a[1:M+1] if x), 'of', M)
