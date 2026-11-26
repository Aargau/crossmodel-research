from itertools import combinations, product
from fractions import Fraction as F
from math import gcd
from functools import reduce
from collections import Counter,defaultdict
import sys
sys.path.insert(0,'scripts')
import check_sparse_cube_same_minimum as m
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def prim(v):
    n=gcd(*v)
    return tuple(x//n for x in v) if n else v
def fm_strict(rows):
    for _ in range(4):
        pos=[r for r in rows if r[-1]>0]
        neg=[r for r in rows if r[-1]<0]
        rows={prim(r[:-1]) for r in rows if r[-1]==0} | {prim(tuple(a[-1]*bi-b[-1]*ai for ai,bi in zip(a[:-1],b[:-1]))) for a in pos for b in neg}
        if any(not any(r) for r in rows): return False
    return True
def det(rows):
    if not rows: return 1
    return sum(((-1)**j)*a*det([r[:j]+r[j+1:] for r in rows[1:]]) for j,a in enumerate(rows[0]))
def own_possible(order,arm,shared):
    ranks=[order.index(k) for k in arm]
    return {u for u,s in product((1,-1),repeat=2) if all(u*s**i==(-1)**p for i,p in enumerate(ranks) if not(shared and i==0))}
def preliminary(order):
    a,b,c=m.ARMS
    a_sign,b_sign,c_sign=[own_possible(order,g,g[0]=='O') for g in (a,b,c)]
    if any(not x for x in (a_sign,b_sign,c_sign)): return False
    if (-1)**order.index('O') not in a_sign|b_sign: return False
    for g in (a,b,c):
        for x,y,z in zip(g,g[1:],g[2:]):
            if x=='O': continue
            if not (set(order[order.index(x)+1:order.index(z)])-set(g)): return False
    return True
def geometry(order):
    rows=[sub(m.NODES[y],m.NODES[x]) for x,y in zip(order,order[1:])]
    feasible=fm_strict(rows)
    cells=m.open_simplices(order)
    assert feasible==bool(cells),order
    if not feasible: return None
    tetra=[t for t in cells if len(t)==4]
    face_cells={frozenset(c) for c in cells}
    section=sub(m.NODES[order[-1]],m.NODES[order[0]])
    incid=defaultdict(list)
    for t in tetra:
        assert det(t)!=0
        assert all(dot(section,v)>0 and all(dot(a,v)>=0 for a in rows) for v in t)
        for k in range(1,5):
            for face in combinations(t,k):
                inside=all(any(dot(a,v)>0 for v in face) for a in rows)
                assert inside==(frozenset(face) in face_cells),(order,face)
        for i,v in enumerate(t):
            f=tuple(x for j,x in enumerate(t) if j!=i)
            incid[f].append(det(list(f)+[v]))
    for f,ss in incid.items():
        if len(ss)==1:
            assert any(all(dot(a,v)==0 for v in f) for a in rows),(order,f,ss)
        else:
            assert len(ss)==2 and ss[0]*ss[1]<0,(order,f,ss)
    assert set().union(*[set(frozenset(x) for k in range(1,5) for x in combinations(t,k)) for t in tetra])>=face_cells
    return len(cells),len(tetra),sum(len(ss)==1 for ss in incid.values()),sum(len(ss)>1 for ss in incid.values())
four=set()
for q in (F(6,5),F(5,3),F(8,3),F(9,2)):
    bx={'O':0,**{k:i+1 for i,k in enumerate('123')},**{k:(i+1)*q for i,k in enumerate('abc')}}
    base=''.join(sorted(bx,key=bx.get))
    for loc in combinations(range(11),7):
        left=iter(base);right=iter('KLMN')
        four.add(''.join(next(left) if i in loc else next(right) for i in range(11)))
orders=set(filter(preliminary,four))
assert orders==set(m.candidate_orders())
summary=[res for o in orders if (res:=geometry(o))]
print('all placements',len(four),'retained',len(orders),'exact strict Fourier-Motzkin feasible',len(summary),'relative open cells/tetra/exterior triangle incidences/internal triangles',tuple(map(sum,zip(*summary))),flush=True)

from fractions import Fraction as F
from itertools import product,permutations
from math import comb,factorial,prod
import sys
sys.path.insert(0,'scripts')
import check_sparse_cube_same_minimum as m
eq=m.constraints()
def check_weights(rays):
    weights=tuple(2**j for j in range(len(rays)))
    v=tuple(sum(t*r[i] for t,r in zip(weights,rays)) for i in range(4))
    knots={k:m.dot(p,v) for k,p in m.NODES.items()}
    assert len(set(knots.values()))==11
    w={k:F(1,prod(x-y for g,y in knots.items() if g!=k)) for k,x in knots.items()}
    raw=[]
    for arm in m.ARMS:
        g=[w[t]/comb(3,j) for j,t in enumerate(arm)]
        for j in ((2,) if arm[0]=='O' else (1,2)):
            raw.append(1-g[j]**2/(g[j-1]*g[j+1]))
    A,B=[w[t[1]]**2/(3*w[t[2]]*w['O']) for t in m.ARMS[:2]]
    raw.append((A+B-1)/A)
    for i,form in enumerate(eq):
        vals=[z*prod(m.dot(r,v) for r in factors) for z,factors in form]
        assert F(sum(vals),vals[0])==raw[i],(i,values,raw[i])
def decomp(flat,dim): return tuple(flat>>6*i&63 for i in range(dim))
def poly_eval(p,v):
    return sum(c*prod(q**e for q,e in zip(v,decomp(k,len(v)))) for k,c in p.items())
def b_eval(table,t):
    d,v=table
    bs=[[comb(w,k)*x**k*(1-x)**(w-k) for k in range(w+1)] for w,x in zip(d,t)]
    return sum(c*prod(z) for c,z in zip(v,(tuple(reversed(a)) for a in product(*reversed(bs)))))
def check_basis(rays,idx):
    p=m.coefficients(eq[idx],rays)
    dim=len(rays)
    if not p: return 0,0
    exp=[decomp(k,dim) for k in p]
    assert len({sum(e) for e in exp})==1
    cnt=0
    for perm in list(permutations(range(dim)))[::max(1,factorial(dim)//3)]:
        lo=[min(sum(e[y] for y in perm[i+1:]) for e in exp) for i in range(dim-1)]
        table=m.bernstein(p,perm)
        for point in ((F(1),)*(dim-1),tuple(F(1,2) if i%2==0 else F(1) for i in range(dim-1)),tuple(F(i+1,i+3) for i in range(dim-1))):
            norm=[1]*dim
            for i in range(1,dim): norm[perm[i]]=norm[perm[i-1]]*point[i-1]
            exact=sum(c*prod(t**e for t,e in zip(norm,decomp(k,dim))) for k,c in p.items())*prod(factorial(d) for d in table[0])/prod(t**e for t,e in zip(point,lo))
            assert b_eval(table,point)==exact,(rays,idx,perm)
            cnt+=1
        for ax in range(dim-1):
            left,right=m.halve(table,ax)
            p_left=[F(1) if i==ax else F(2,3) for i in range(dim-1)]
            p_right=[F(0) if i==ax else F(2,3) for i in range(dim-1)]
            p_mid=[F(1,2) if i==ax else F(2,3) for i in range(dim-1)]
            assert b_eval(left,p_left)==b_eval(right,p_right)==b_eval(table,p_mid)*2**table[0][ax]
            cnt+=1
    return 1,cnt
ns=nw=nb=nc=0
for order in m.candidate_orders():
    cells=m.open_simplices(order)
    for rays in cells:
        check_weights(rays)
        nw+=1
    if cells:
        ns+=1
        r=cells[(ns*5)%len(cells)]
        n,c=check_basis(r,ns%5);nb+=n;nc+=c
        print(order,nw,nb,nc,flush=True)
print('weights checked across',nw,'cells;',nb,'representative cell/equation basis tables sampled;',nc,'point and split equalities')

from functools import lru_cache
from itertools import product
from math import comb,prod,factorial
from pathlib import Path
import sys
sys.path.insert(0,'scripts')
import check_sparse_cube_same_minimum as m
eq=m.constraints(); actual_pack=m.coefficients
nforms=ncas=0; maxdepth=0
def packed(form,rays):
    global nforms
    out=actual_pack(form,rays); nforms+=1
    w=(2,3,5,7)[:len(rays)]
    coords=tuple(sum(c*r[i] for c,r in zip(w,rays)) for i in range(4))
    expect=sum(s*prod(m.dot(row,coords) for row in factors) for s,factors in form)
    assert expect==sum(c*prod(q**((k>>(i*6))%64) for i,q in enumerate(w)) for k,c in out.items())
    return out
@lru_cache(None)
def left_matrix(n):
    return [[(j,comb(i,j)*2**(n-i)) for j in range(i+1)] for i in range(n+1)]
@lru_cache(None)
def right_matrix(n):
    return [[(j,comb(n-i,j-i)*2**i) for j in range(i,n+1)] for i in range(n+1)]
@lru_cache(None)
def basis_matrix(n):
    return [[(j,comb(i,j)*factorial(n)//comb(n,j)) for j in range(i+1)] for i in range(n+1)]
def transform(table,dims,axis,matrix):
    stride=prod(v+1 for v in dims[:axis]); d=dims[axis]; sz=stride*(d+1)
    out=[None]*len(table)
    for pos in range(0,len(table),sz):
        for l in range(stride):
            block=table[pos+l:pos+l+sz:stride]
            for i,row in enumerate(matrix):
                out[pos+l+stride*i]=sum(block[j]*a for j,a in row)
    return out
def converted(p,perm):
    if not p: return (),[]
    terms={}
    for k,c in p.items():
        e=tuple((k//(64**i))%64 for i in perm)
        pp=tuple(sum(e[i:]) for i in range(1,len(e)))
        assert pp not in terms
        terms[pp]=c
    axes=list(zip(*terms))
    lo=[min(g) for g in axes]
    d=tuple(max(g)-min(g) for g in axes)
    val=[terms.get(tuple(x+y for x,y in zip(reversed(i),lo)),0) for i in product(*(range(n+1) for n in reversed(d)))]
    for j,n in enumerate(d):
        val=transform(val,d,j,basis_matrix(n))
    return d,val
def split(poly,j):
    d,v=poly
    if not v: return poly,poly
    return (d,transform(v,d,j,left_matrix(d[j]))),(d,transform(v,d,j,right_matrix(d[j])))
@lru_cache(None)
def required(d,op):
    return sorted(set(sum(x*prod(n+1 for n in d[:j]) for j,x in enumerate(k)) for k in product(*[(n,) if o else (0,n) for n,o in zip(d,op)])))
def strict(d,v,op):
    if not v:return False
    c=required(d,op); orientation=1 if v[c[0]]>0 else -1
    return all(orientation*v[i]>0 for i in c) and all(orientation*b>=0 for b in v)
def box(forms,op,depth=0):
    global maxdepth
    maxdepth=max(depth,maxdepth)
    if any(strict(d,v,op) for d,v in forms):return 1
    assert depth<15
    j=depth%len(op); a,b=zip(*(split(poly,j) for poly in forms))
    return box(a,op,depth+1)+box(b,op[:j]+(False,)+op[j+1:],depth+1)
m.coefficients=packed;m.bernstein=converted;m.strictly_one_sign=strict;m.verify_box=box
frozen=Path('adjudications/eleven-same-minimum.txt').read_text().splitlines()
rows=[]
for o in m.candidate_orders():
    cells=m.open_simplices(o)
    if cells:
        a,b,c=m.verify_order(cells,eq)
        row=' '.join(map(str,(o,len(cells),a,b,c)))
        rows.append(row);assert row==frozen[len(rows)-1],(row,frozen[len(rows)-1])
        print(row,flush=True)
assert len(rows)==22
print('all frozen transcript rows matched with alternate exact basis, direct signed corner test, binomial subdivision. Maximum split depth',maxdepth,'packed residual evaluations',nforms,flush=True)
