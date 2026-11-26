from itertools import product
from math import prod,comb
def direct(p,i,j):
    clean=possible=matches=0
    for q,r,s in product(range(1,p),range(1,p),range(p)):
        a=tuple((k-i)%p for k in range(4))
        b=tuple((q*(k-j))%p for k in range(4))
        c=tuple((s+r*k)%p for k in range(4))
        e=set(a+b+c)
        if len(e)!=11:continue
        clean+=1
        w={x:pow(prod(x-y for y in e-{x}),-1,p) for x in e}
        def fits(arm,skip):
            # Try every possible field ratio, independently of the C++ recovery.
            out=[]
            for ratio in range(1,p):
                idx=next(k for k in range(4) if k!=skip)
                u=w[arm[idx]]*pow(comb(3,idx)*ratio**idx,-1,p)%p
                terms=[u*comb(3,k)*ratio**k%p for k in range(4)]
                if all(w[arm[k]]==terms[k] for k in range(4) if k!=skip):
                    out.append(terms[skip] if skip is not None else 1)
            return out
        if not fits(c,None):continue
        possible+=1
        if any((u+v)%p==w[0] for u,v in product(fits(a,i),fits(b,j))):matches+=1
    return p,i,j,clean,possible,matches
if __name__=='__main__':
    for i,j in ((0,0),(0,1),(0,2),(0,3),(1,1),(1,2)):
        print(*direct(17,i,j))
