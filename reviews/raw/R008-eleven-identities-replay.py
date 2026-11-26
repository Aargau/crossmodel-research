from fractions import Fraction as F
from math import gcd,comb
from collections import Counter
import sys
sys.path.insert(0,'scripts')
import check_sparse_cube_eleven_overlaps as s
def multiply(*monomials):
    c=F(1); pw=Counter()
    for x,y in monomials: c*=x;pw.update(y)
    return c,{a:b for a,b in pw.items() if b}
def power(m,n):return m[0]**n,{a:k*n for a,k in m[1].items() if k*n}
def lin(a,b):
    d=tuple(x-y for x,y in zip(a,b));j=next(i for i,k in enumerate(d) if k)
    unit=gcd(*d)*(1 if d[j]>0 else -1)
    return F(unit),{tuple(x//unit for x in d):1}
def monomial(t): return (F(t[0]),dict(Counter(t[1])))
U=(F(1),{}); M=(F(-1),{})
passed=0
for i,j in ((0,1),(0,2),(1,1),(1,2)):
    nodes,arms,_=s.geometry(i,j)
    expect={}
    for arm,k,coord in ((arms[0],i,0),(arms[1],j,1)):
        for h,key in enumerate(arm):expect[key]=tuple(h-k if v==coord else 0 for v in range(4))
    for h,key in enumerate(arms[2]): expect[key]=(0,0,1,h)
    assert nodes==expect
    w={x:power(multiply(*(lin(v,z) for y,z in nodes.items() if x!=y)),-1) for x,v in nodes.items()}
    eq=[]; shares=[]
    for arm,missing in zip(arms,(i,j,None)):
        g=[multiply(w[k],(F(1,comb(3,n)),{})) for n,k in enumerate(arm)]
        pure=[k for k in range(4) if k!=missing]
        for a,b,c in zip(pure,pure[1:],pure[2:]):
            eq.append((U,multiply(M,power(g[b],c-a),power(g[a],b-c),power(g[c],a-b))))
        if missing is not None:
            mid=next(k for k in pure if abs(k-missing)==1 and 2*k-missing in pure)
            far=2*mid-missing
            shares.append(multiply(power(g[mid],2),power(g[far],-1),power(g[missing],-1)))
    eq.append((U,multiply(shares[1],power(shares[0],-1)),multiply(M,power(shares[0],-1))))
    for calc,wanted in zip(s.equations(i,j,nodes,arms),eq,strict=True):
        a=power(monomial(calc[0]),-1)
        assert tuple(multiply(monomial(term),a) for term in calc)==wanted
        passed+=1
print('exact factor-by-factor symbolic agreement of every signed term for',passed,'normalized residuals')
