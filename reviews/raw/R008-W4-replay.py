"""Run from the coordinator root with python -IB. Reconstruct W4 ratios from raw knots."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod
import sys
sys.path.insert(0, 'scripts')
import check_sparse_cube_aok1l2b3mcn as w4
def heights(ray):
    a,b,s,r=ray
    return {'O':0,'1':a,'2':2*a,'3':3*a,'a':-b,'b':b,'c':2*b,
            'K':s,'L':s+r,'M':s+2*r,'N':s+3*r}
def direct(rays,perm):
    pts=[heights(rays[j]) for j in perm]
    triples=[('O123',(1,2,3)),('aObc',(0,2,3)),('KLMN',(0,1,2)),('KLMN',(1,2,3))]
    out=[]
    for arm,(l,m,r) in triples:
        c=F(1); powers=Counter()
        for label,n in ((arm[m],r-l),(arm[l],m-r),(arm[r],l-m)):
            for other in set(pts[0])-set(arm):
                vals=[v[label]-v[other] for v in pts]
                assert min(vals)>=0 or max(vals)<=0
                vals=list(map(abs,vals)); g=gcd(*vals); assert g>0
                c*=F(g)**n
                start=next(j for j,z in enumerate(vals) if z)
                stop=1+max(j for j,z in enumerate(vals) if z)
                for j in range(start):powers[('x',j)]+=n
                coeff=tuple(x//g for x in vals[start:stop])
                if len(coeff)>1: powers[('p',start,coeff)]+=n
                else: assert coeff==(1,)
        out.append((c,{k:v for k,v in powers.items() if v}))
    return out
def times(rows, vec):
    c=F(1);p=Counter()
    assert len(rows)==len(vec) and all(type(v)==int for v in vec)
    for (u,q),n in zip(rows,vec):
        c*=u**n
        p.update({k:e*n for k,e in q.items()})
    return c,{k:v for k,v in p.items() if v}
def at(key,x):
    if key[0]=='x':return x[key[1]]
    _,start,coeff=key
    return sum(a*prod(x[start:start+j]) for j,a in enumerate(coeff))
def lower(row,lo,hi,sign):
    c,p=row
    top,bottom=(c.numerator,c.denominator) if sign==1 else (c.denominator,c.numerator)
    for k,z in p.items():
        q=sign*z
        if q>0: top*=lo[k]**q
        else: bottom*=hi[k]**(-q)
    assert bottom>0
    return F(top,bottom)
native_charts=w4.ratio_identities; native_box=w4.exclude_box
chart_rows=[];stats=Counter()
def audit_charts(constraints,rays,perm):
    global chart_rows
    units,ids=native_charts(constraints,rays,perm)
    rows=direct(rays,perm)
    keys=[('x',i) for i in range(len(perm)-1)]+[('p',i,c) for i,c in units]
    coord=[[p.get(('x',j),0) for j in range(len(perm)-1)] for c,p in rows]
    # Search routine supplies integer witnesses. Verify the full claimed product for each.
    vecs=w4.circuit_vectors(coord,len(perm)-1)
    chart_rows=[]
    for (c,encoded),v in zip(ids,vecs,strict=True):
        assert len({j for j,e in encoded})==len(encoded)
        expected=times(rows,v)
        assert expected==(c,{keys[j]:e for j,e in encoded})
        chart_rows.append(expected)
    stats['charts using ratios']+=1;stats['symbolic product identities']+=len(ids)
    return units,ids
def audit_box(units,ids,lo,hi):
    assert all(0<=l<h<=1 for l,h in zip(lo,hi))
    keys=set().union(*(set(p) for c,p in chart_rows))
    left={k:at(k,lo) for k in keys};right={k:at(k,hi) for k in keys}
    assert all(0<=left[k]<=right[k] and right[k]>0 for k in keys)
    assert all(left[k]>0 for k in keys if k[0]=='p')
    accepts=any(lower(row,left,right,d)>1 for row in chart_rows for d in (1,-1))
    assert accepts==native_box(units,ids,lo,hi)
    stats['all interval calls']+=1
    if accepts:
        stats['distance terminals']+=1
        if any(x==0 for x in lo):stats['terminals touching open lower']+=1
        if any(x==1 for x in hi):stats['terminals touching tie']+=1
    return accepts
def example():
    rays=[(1,2,0,2),(1,2,1,1),(1,3,0,2),(4,9,0,6)]
    rows=direct(rays,(1,3,0,2))
    coord=[tuple(p.get(('x',i),0) for i in range(3)) for c,p in rows]
    assert coord==[(2,-1,0),(4,-2,0),(2,-1,0),(-1,1,0)]
    mon=times(rows,(0,-1,0,-2))
    lo={k:at(k,(F(0),)*3) for k in mon[1]}
    hi={k:at(k,(F(1,8),)*3) for k in mon[1]}
    b=lower(mon,lo,hi,1)
    assert b>50_000
    print('boundary product lower bound',b,flush=True)
assert __debug__
example()
w4.ratio_identities=audit_charts;w4.exclude_box=audit_box
for o,expected in (('aOK1L2b3McN',55),('aO1Kb2LM3cN',26)):
    stats.clear();assert w4.check(48,o)
    assert stats['distance terminals']==expected
    print('independent interval audit',o,dict(stats),flush=True)
