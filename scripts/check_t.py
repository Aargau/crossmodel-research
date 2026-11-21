from mpmath import mp, mpf, mpc, exp, pi, sqrt, nsum, inf, nstr
mp.dps = 110
I = mpc(0,1)
def nome(tau): return exp(2*pi*I*tau)
def t_of(tau):
    q = nome(tau); prod = mpf(1); n = 1
    while True:
        term = ((1-q**n)/(1-q**(2*n)))**24
        prod *= term
        if abs(q**n) < mpf(10)**(-mp.dps-5): break
        n += 1
    return prod/q
def E(k, tau):
    q = nome(tau); c = {4:240, 6:-504}[k]; s = mpc(0); n = 1
    while True:
        qn = q**n; s += n**(k-1)*qn/(1-qn)
        if abs(qn) < mpf(10)**(-mp.dps-5): break
        n += 1
    return 1 + c*s
def j(tau):
    e4, e6 = E(4,tau), E(6,tau); return 1728*e4**3/(e4**3-e6**2)
rho = (-1+I*sqrt(3))/2
pts = {'i/2': I/2, 'rho': rho}
def gam(tau, n=1): return tau/(2*n*tau+1)
def digits(z, target): 
    d = abs(z-target); 
    return 'exact to working precision' if d == 0 else f"agrees to ~{int(-mp.log10(d))} digits"
for name, tau in pts.items():
    tv = t_of(tau); tg = t_of(gam(tau))
    target = 8 if name=='i/2' else -256
    print(name, 't =', nstr(tv, 20), '|', digits(tv, target), '| after gamma:', digits(tg, target))
    print('   j(tau) =', nstr(j(tau).real, 25), ' (t+256)^3/t^2 =', (target+256)**3/target**2)
    print('   j(2tau) =', nstr(j(2*tau).real, 25), ' (t+16)^3/t =', (target+16)**3/target)
    print('   nome =', nstr(nome(tau), 15), ' nome after gamma =', nstr(nome(gam(tau)), 15))
print('expected nomes: e^-pi =', nstr(exp(-pi),15), ' i e^{-pi/2} =', nstr(I*exp(-pi/2),15))
print('                -e^{-pi sqrt3} =', nstr(-exp(-pi*sqrt(3)),15), ' -e^{-pi/sqrt3} =', nstr(-exp(-pi/sqrt(3)),15))
# family check: nome(gamma_n tau) == exp(2 pi i/(2n + 1/tau))
ok = all(abs(nome(gam(tau,n)) - exp(2*pi*I/(2*n+1/tau))) < mpf(10)**(-100) for tau in pts.values() for n in range(1,6))
print('f_j(2n) formula matches nome(gamma_n tau) for n=1..5:', ok)
def v(p, n):
    n = abs(n); k = 0
    while n % p == 0: n //= p; k += 1
    return k
print('t difference:', 8-(-256), 'v_11 =', v(11, 264), '| j(2tau) difference:', 1728-54000, 'v_11 =', v(11, 1728-54000))
print('z residues mod 11:', ((8-8)//11) % 11, ((-256-8)//11) % 11)
print('j(tau) values mod 11:', 287496 % 11, 0 % 11, '| j(2tau) values mod 11:', 1728 % 11, 54000 % 11)
print('11 mod 4 =', 11 % 4, ' 11 mod 3 =', 11 % 3)
