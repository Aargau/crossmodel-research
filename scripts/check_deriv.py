from mpmath import mp, mpf, mpc, exp, pi, sqrt, diff, nstr
mp.dps = 60
I = mpc(0,1)
def nome(tau): return exp(2*pi*I*tau)
def t_of(tau):
    q = nome(tau); prod = mpf(1); n = 1
    while True:
        prod *= ((1-q**n)/(1-q**(2*n)))**24
        if abs(q**n) < mpf(10)**(-mp.dps-5): break
        n += 1
    return prod/q
def E2(tau):
    q = nome(tau); s = mpc(0); n = 1
    while True:
        qn = q**n; s += n*qn/(1-qn)
        if abs(qn) < mpf(10)**(-mp.dps-5): break
        n += 1
    return 1 - 24*s
def theta(tau): return 2*E2(2*tau) - E2(tau)      # weight-2 form on Gamma_0(2)
rho = (-1+I*sqrt(3))/2
for name, tau in (('i/2', I/2), ('rho', rho), ('generic', mpc('0.13','0.71'))):
    Dt = diff(t_of, tau)/(2*pi*I)                  # D = (2 pi i)^-1 d/dtau = q d/dq
    lhs, rhs = Dt, -t_of(tau)*theta(tau)
    g = tau/(2*tau+1); aut = (2*tau+1)**2
    print(name, '| D t = -t*theta: rel err', nstr(abs(lhs-rhs)/abs(rhs), 3),
          '| theta(g tau) = (2tau+1)^2 theta(tau): rel err', nstr(abs(theta(g)-aut*theta(tau))/abs(theta(g)), 3),
          '| t(g tau) = t(tau): rel err', nstr(abs(t_of(g)-t_of(tau))/abs(t_of(tau)), 3))
print('theta(i/2)*pi =', nstr(theta(I/2)*pi, 20), ' theta(rho)*pi =', nstr(theta(rho)*pi, 20))
print('E2(i/2)*pi =', nstr(E2(I/2)*pi, 20), ' E2(i)*pi =', nstr(E2(I)*pi, 20), ' E2(rho)*pi =', nstr(E2(rho)*pi, 20), ' 2*sqrt3 =', nstr(2*sqrt(3), 20))
# polynomial identities, exact integer arithmetic
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r
t16 = pmul(pmul([16,1],[16,1]),[16,1]); lhs = t16[:]; lhs[1] -= 1728
rhs = pmul(pmul([-8,1],[-8,1]),[64,1])
print('(t+16)^3 - 1728 t == (t-8)^2 (t+64):', lhs == rhs)
t256 = pmul(pmul([256,1],[256,1]),[256,1])
print('j(tau) numerator (t+256)^3 has a triple zero at t=-256; j(i/2)-j(rho) =', (8+256)**3//64, '= 66^3:', 66**3 == (8+256)**3//64)
def v(p,n):
    n=abs(n);k=0
    while n%p==0: n//=p;k+=1
    return k
print('v_11: t diff', v(11,264), '| j(2tau) diff', v(11,54000-1728), '| j(tau) diff', v(11,287496), '| (t2+64)=', -256+64, 'v_11', v(11,192))
for p in (5,7,11,13,17,19,23):
    print(p, 'legendre(-1)=', pow(p-1,(p-1)//2,p) if True else 0, '(1 means split in Q(i))', '| -3 residue:', pow(p-3,(p-1)//2,p))
