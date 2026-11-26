from itertools import combinations, product
from fractions import Fraction as F
from math import gcd
from functools import reduce
from collections import Counter,defaultdict
import sys
sys.path.insert(0,'scripts')
import check_sparse_cube_eleven_overlaps as solver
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
def verify_cells(order,nodes):
    rows=[sub(nodes[y],nodes[x]) for x,y in zip(order,order[1:])]
    feasible=fm_strict(rows)
    cells=solver.open_simplices(order,nodes)
    assert feasible==bool(cells),order
    if not feasible: return None
    tetra=[t for t in cells if len(t)==4]
    face_cells={frozenset(c) for c in cells}
    section=sub(nodes[order[-1]],nodes[order[0]])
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
    return cells,(len(cells),len(tetra),sum(len(ss)==1 for ss in incid.values()),sum(len(ss)>1 for ss in incid.values()))
from math import comb,prod
def ab_nodes(i,j,q):
    va=[n-i for n in range(4)];vb=[(n-j)*q for n in range(4)]
    va.pop(i);vb.pop(j)
    X={'O':0,**dict(zip('123',va)),**dict(zip('abc',vb))}
    return ''.join(sorted(X,key=X.get)) if len(set(X.values()))==7 else None
universal=sorted({F(k,l) for k,l in product(range(1,4),repeat=2)})
P=[F(0)]+universal
probe=universal+[(x+y)/2 for x,y in zip(P,P[1:])]+[F(7)]
def gname(s,i):
    return s[:i]+'O'+s[i:]
def predict(arm,missing,rank):
    pure=tuple(t for t in range(4) if t!=missing)
    a=next(k for k in pure if k+1 in pure)
    sign=lambda t: (-1)**rank[arm[t]]
    ratio=sign(a)*sign(a+1)
    initial=sign(a)*ratio**a
    if any(sign(k)!=initial*ratio**k for k in pure):return None
    return initial*ratio**(missing or 0)
def screen(o,A,B,i,j):
    R={k:n for n,k in enumerate(o)}
    sa=predict(A,i,R);sb=predict(B,j,R);sc=predict('KLMN',None,R)
    if None in (sa,sb,sc) or (-1)**R['O'] not in (sa,sb):return False
    for arm,k in ((A,i),(B,j),('KLMN',None)):
        pure=[v for v,t in enumerate(arm) if v!=k]
        for l,m,r in zip(pure,pure[1:],pure[2:]):
            if not (set(o[R[arm[l]]:R[arm[r]]+1])-set(arm)):return False
    return True
def verify_weights(i,j,nodes,arms,forms,rays):
    v=tuple(sum((2*k+1)*r[c] for k,r in enumerate(rays)) for c in range(4))
    knots={name:dot(row,v) for name,row in nodes.items()}
    assert len(set(knots.values()))==11
    weights={n:F(1,prod(x-y for k,y in knots.items() if k!=n)) for n,x in knots.items()}
    residual=[]
    shares=[]
    for arm,missing in zip(arms,(i,j,None)):
        g=[weights[x]/comb(3,k) for k,x in enumerate(arm)]
        pure=[k for k in range(4) if k!=missing]
        for l,m,r in zip(pure,pure[1:],pure[2:]):
            residual.append(1-g[m]**(r-l)/(g[l]**(r-m)*g[r]**(m-l)))
        if missing!=None:
            az=next(a for a in pure if a+1 in pure)
            ratio=g[az+1]/g[az]
            # Choose the same adjacent pair used by the sheet, independently proved by midpoint reflection.
            az=next(a for a in pure if 2*a-missing in pure and abs(missing-a)==1)
            yy=2*az-missing
            shares.append(g[az]**2/(g[yy]*g[missing]))
            assert missing==2*az-yy and abs(az-yy)==1
    residual.append((sum(shares)-1)/shares[0])
    for f,x in zip(forms,residual,strict=True):
        parts=[c*prod(dot(row,v) for row in factors) for c,factors in f]
        assert F(sum(parts),parts[0])==x
for i,j in ((0,1),(0,2),(1,1),(1,2)):
    nodes,arms,ratios=solver.geometry(i,j)
    A,B=gname('123',i),gname('abc',j)
    assert arms==(A,B,'KLMN') and ab_nodes(i,j,F(1)) is None
    orders_ab={o for q in probe if (i!=j or q>1) and (o:=ab_nodes(i,j,q))}
    assert orders_ab==set(ab_nodes(i,j,q) for q in ratios) and len(orders_ab)==len(ratios)
    assert ab_nodes(i,j,F(1)) is None
    orders=set()
    for ab in orders_ab:
        for s in combinations(range(11),7):
            p,c=iter(ab),iter('KLMN')
            full=''.join(next(p) if x in s else next(c) for x in range(11))
            if screen(full,A,B,i,j): orders.add(full)
    assert orders==set(solver.candidate_orders(i,j,nodes,arms,ratios))
    records=[];count=0
    forms=solver.equations(i,j,nodes,arms)
    for order in sorted(orders):
        result=verify_cells(order,nodes)
        if result:
            cells,stats=result;records.append(stats)
            for cell in cells:
                verify_weights(i,j,nodes,arms,forms,cell);count+=5
    actual_walls=[str(q) for q in universal if not ab_nodes(i,j,q)]
    print('pattern',str(i)+str(j),'all positive walls',actual_walls,'chambers/shuffles/candidates/feasible',len(orders_ab),330*len(orders_ab),len(orders),len(records),'cells/tetra/exterior faces/internal faces',*map(sum,zip(*records)),'direct residual tests',count,flush=True)
equal=[str(i)+str(j) for i,j in product(range(4),repeat=2) if ab_nodes(i,j,F(1))]
assert equal==['03','30']
print('Equal gaps preserve exactly one shared knot only for',equal)
