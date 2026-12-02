**Frozen result: \(745\le M(5)\le1555\).** In particular, an induced family of 1,768 rows in \(\mathbb F_5^5\) is impossible. The shortest proof already gives \(M(5)\le1758\) with a 16-bit enumeration. The sharper bound uses a two-dimensional restriction and a quotient calculation.

The workspace was read-only, and the shell commands were rejected. I ran the computations in the local JavaScript runtime. No files were written and no network resources were used. The proof, deterministic lower-bound construction, and replay code are below.

## Short certificate deciding 1,768

Fix **any** row \((x_0,x_1,x_2,x_3)\) of an induced family. For each nonzero \(v\), mark the 16 positions
\[
(j,s),\qquad 0\le j<4,\quad 1\le s\le4,
\]
for which \(x_j+sv\in A_j\).

For every \(i\in\{0,1,2,3\}\) and \(h\in\mathbb F_5^\times\), the three positions
\[
\{(j,(j-i)h):j\ne i\}
\]
cannot all be marked. Together with \(x_i\), they would give an ambient progression sharing leg \(i\) with the fixed row. Its step differs from that row’s step by \(hv\), contradicting inducedness and injectivity.

At most **nine** positions can therefore be marked. This entire finite check runs with standard Python:

```python
from collections import Counter

forbidden = [
    sum(1 << (4*j + ((j-i)*h % 5) - 1) for j in range(4) if j != i)
    for i in range(4) for h in range(1, 5)
]
counts = Counter(
    m.bit_count() for m in range(1 << 16)
    if all(m & f != f for f in forbidden)
)
assert [counts[i] for i in range(10)] == [
    1, 16, 120, 544, 1612, 3168, 4016, 3040, 1146, 112
]
assert max(counts) == 9
```

For uniform nonzero \(v\), each position is marked with probability \((r-1)/(N-1)\), where \(N=5^n\). Hence
\[
16(r-1)\le9(N-1).
\]
At \(N=3125\), this gives \(r\le1758\). At the requested \(r=1768\), the two sides are **28,272** and **28,116**. This proof allows mixed compatible triples in every projection.

## How the bound reaches 1,555

### 1. A rooted plane has at most 49 additional occupied positions

Take an arbitrary two-dimensional subspace through the fixed row, using the same subspace in all four legs. It has six projective directions. On each direction, record a 16-bit mask as above. Every scalar progression present must be disjoint in each leg from every other present progression. Enforcing this gives **13,647** possible masks. Their counts by size \(0,\ldots,9\) are
\[
1,\ 16,\ 120,\ 544,\ 1612,\ 3168,\ 4016,\ 3024,\ 1082,\ 64.
\]

If the six masks had total size at least 50, we could delete positions to reach exactly 50 while preserving the rooted row and disjointness. The five possible size profiles are
\[
999995,\quad999986,\quad999977,\quad999887,\quad998888.
\]
Each can be tested in the displayed order. In the first four cases, at most three directions have size below nine. In the last case, exactly two have size nine. An invertible linear map of the plane can send any ordered triple of distinct directions to any other such triple.

There are **480** rank-two progressions relative to the root. Each uses four distinct directions, with 32 progressions on each of the 15 four-direction subsets. The verifier below rejects a partial assignment when completing one of these progressions would reuse a vertex. With all 64 possibilities retained for the first size-nine mask, the numbers reaching depth five were respectively
\[
128,\quad0,\quad0,\quad3232,\quad855328.
\]
**None reached depth six.** The cutoff is sharp for this local test. In the direction order used by the verifier, masks \((1175,3247,639,4603,8958,6943)\) attain 49.

This has a dimension-uniform consequence. Write \(D=(5^n-1)/4\) for the number of directions. If every direction at a root has size at most eight, their sum is at most \(8D\). Otherwise fix a size-nine direction. The planes through it partition all the other directions into groups of five, and each such group has total size at most \(49-9=40\). Thus the sum is at most \(8D+1\).

In particular, **any four column sets in a common \(n\)-dimensional restriction that contain a row and whose present progressions are disjoint have total size at most \(2\cdot5^n+3\)**, for \(n\ge2\). This statement allows unused vertices in the restriction. For an induced family it gives
\[
M(n)\le (5^n+1)/2.
\]
For a four-dimensional restriction containing a row, the total-size cap is **1,253**.

### 2. A five-by-five quotient retains the four leg sizes

By thinning, it suffices to exclude \(r=1556\). Write a row as
\[
(C+kD)_{k=1}^4,\qquad C=a+4d,\quad D=d.
\]
Choose a nonzero linear functional \(\pi:G\to\mathbb F_5\) up to scalar. Let \(y_{ij}\) count rows with \((\pi C,\pi D)=(i,j)\). Write \(K_{k,b}\) for the size of the leg-\(k\) fiber over \(b\), and put
\[
t_{ij}=\sum_{k=1}^4K_{k,i+kj}.
\]
An occupied cell has \(t_{ij}\le1253\) by the four-dimensional restriction bound. Also
\[
F(y)=\sum_{ij}y_{ij}t_{ij}=\sum_{k,b}K_{k,b}^2.
\]
A fixed nonzero difference lies in a random kernel with probability \(624/3124\). Averaging over the 781 kernels, some quotient has deficit
\[
\Gamma(y)=1253r-F(y)\le
B=r\left(1249-\frac{2496(r-1)}{3124}\right)
=10258.4430217\ldots .
\]

On a fixed support, the occupied-cell constraints and \(\sum y=r\) give a bounded polytope. Its Gram matrix has diagonal 4. Two distinct cells have entry 1 exactly when both their coordinates differ. At a vertex positive on its support of size \(s\), the mass equation and \(s-1\) occupied-cell equalities suffice to determine the vertex. A boundary point can be decomposed again on its smaller support. Consequently every feasible \(y\) is a convex combination of the positive vertices enumerated this way.

The exact enumeration gave **5,624** support types, **70,300** systems, **45,065** nonsingular systems, **2,342** positive solutions, and **1,516** satisfying the remaining occupied-cell bound. The minimum vertex deficit was **7,380**. Just **28** vertices had deficit at most \(B\).

### 3. The 28 vertices are too far from realizable fiber sizes

Identify the four-dimensional kernel with the additive group of \(\mathbb F_{625}\). For four fibers of sizes \(k_j\), an empty progression box makes the following polynomial vanish throughout \(\mathbb F_{625}^2\):
\[
\prod_{j=1}^4\ \prod_{b\notin A_j}(X+jY-b).
\]
When \(\sum k_j=1252\), its degree is 1248. If its top homogeneous part has nonzero coefficient on \(X^{624}Y^{624}\) modulo five, this vanishing is impossible. Reduction modulo \(X^{625}-X,Y^{625}-Y\) leaves that coefficient unchanged. The resulting existence test is monotone under enlarging any fiber.

For any quotient, the vertex bound \(\Gamma\ge7380\) gives
\[
\sum_{k,b}(K_{k,b}-r/5)^2\le 1253r-7380-4r^2/5.
\]
In particular every fiber size is in \([230,395]\). Within this box the verifier computes all minimal-size tests at total 1252 and takes their upward closure. Above total 1253, the complement is covered by **9,086** coordinatewise maximal tuples. Thus at every cell either its four sizes sum to at most 1253, or they are bounded coordinatewise by one of those tuples. This uses the polynomial for empty cells and the plane bound for occupied cells.

For a convex decomposition into vertices \(v\), there is an exact identity
\[
\Gamma(y)=\mathbb E_v\!\left[\Gamma(v)+\|K(v)-K(y)\|_2^2\right].
\]
Changing a particular fiber size by \(d\) contributes at least \(5d^2/4\) to the squared distance across that leg, since the other four changes sum to \(-d\). This gives the following conservative, rounded-down distance bounds using a single cell for each vertex and labeling.

| Vertex deficit | Lower bound on squared distance |
|---:|---:|
| 7,380 | 3,322 |
| 9,397.2 | 1,243 |
| 9,481.25 | 881 |
| 10,069.6 | 365 |
| 10,153.65 | 602 |
| \(10,181\tfrac23\) | 722 |

Every row of the table exceeds \(B\) after adding the two columns. Vertices already above \(B\) need no distance correction. This contradicts the averaging identity and proves **\(M(5)\le1555\)**.

The support enumeration and polynomial coefficient tests ran in integer arithmetic. The final distance scan used numerical ratios of the exact vertex coordinates, with more than 100 units of separation at the closest comparison. The replay below uses integer cross-multiplication for that comparison as well. I did not run the assembled listing as a file after the freeze.

## Deterministic 745-row construction

Take all constant rows on
\[
A=\{(u,v)\in\mathbb F_{125}\times\mathbb F_{25}:
             N_{125/5}(u)=N_{25/5}(v)\}.
\]
Its size is \(1+4\cdot31\cdot6=745\). Along an affine line moving in the \(u\) coordinate, the defining difference of norms has degree three with nonzero leading coefficient. Along a line moving only in \(v\), it has degree two with nonzero leading coefficient. Hence no line contains four points of \(A\), and the constant rows are induced.

Here is the coordinate generator, using \(X^3+X+1\) and \(X^2-2\) for the two extensions:

```python
from itertools import product

def witness_rows():
    for a, b, c, d, e in product(range(5), repeat=5):
        n3 = a**3 + c**3 - b**3 - 2*a*a*c + a*c*c + a*b*b + 3*a*b*c - b*c*c
        if (n3 - d*d + 2*e*e) % 5 == 0:
            x = (a, b, c, d, e)
            yield (x, x, x, x)

assert len(list(witness_rows())) == 745
```

An independent line enumeration gave the histogram **[123900, 206125, 98580, 59520, 0, 0]** for occupancies zero through five, accounting for all **488,125** affine lines.

## Contributions and limits

- The **structural delegate** independently found the nine-position bound, supplied a hand proof of it, constructed the 745-point norm example, and checked its line histogram. I independently reproduced that histogram.
- The **local-profile delegate** enumerated all \(32^4\) scalar boxes, retaining 653,580 with disjoint progressions. Their scalar inequalities reached 1,683. They then developed the quotient support-vertex calculation and an independent refinement to 1,556.
- I obtained the sharp rooted-plane cutoff of 49, replayed its exclusion without first-mask symmetry reduction, and combined the quotient calculation with the unequal-fiber polynomial and distance test to exclude 1,556. The same distance test at **1,555** left surviving cases. The refinements underway at the freeze do not establish their exclusion.
- The higher-dimensional consequence is the density bound \(M(n)\le(5^n+1)/2\). Its \(n\)-th root tends to five. **The search does not decide whether \(L=\gamma\).**

<details>
<summary>Replay the plane and dimension-five upper certificates with Node.js</summary>

Save the following as `verify.js` and run `node verify.js`. It uses no packages. The first stage alone verifies the higher-dimensional density bound.

```javascript
"use strict";
const assert = v => { if (!v) throw Error("certificate failed"); };
const pop = x => x ? 1 + pop(x & (x-1)) : 0;
const ap = (a,d) => [0,1,2,3].map(j => (a+j*d)%5);

function plane() {
  const states = Array.from({length:17},()=>[]);
  for (let m=0;m<65536;m++) {
    let used=0, ok=true;
    for(let a=0;a<5;a++) for(let d=0;d<5;d++) if(a||d) {
      let p=ap(a,d), b=0;
      p.forEach((x,j)=>{if(x)b|=1<<(4*j+x-1)});
      if((m&b)===b) {
        if(p.includes(0)||(used&b))ok=false;
        used|=b;
      }
    }
    if(ok)states[pop(m)].push([m,used]);
  }
  assert(!states.slice(10).some(a=>a.length));
  const rays=[[1,0],[0,1],[1,1],[1,2],[1,3],[1,4]], ix=[];
  rays.forEach(([x,y],i)=>{
    for(let s=1;s<5;s++)ix[(s*x)%5+5*((s*y)%5)]=[i,s];
  });
  const blocks=new Map();
  for(let a=0;a<25;a++)for(let d=0;d<25;d++) {
    if(((a%5)*(d/5|0)-(d%5)*(a/5|0))%5===0)continue;
    let X=ap(a%5,d%5),Y=ap(a/5|0,d/5|0),v=Array(6).fill(0);
    X.forEach((x,j)=>{let [i,s]=ix[x+5*Y[j]];v[i]=1<<(4*j+s-1)});
    let key=v.map((b,i)=>b?i:"").join("");
    if(!blocks.has(key))blocks.set(key,[]);
    blocks.get(key).push(v);
  }
  const tables=Array.from({length:6},()=>Array.from({length:6},()=>[]));
  for(let [key,rows] of blocks)for(let ch of key){
    assert(rows.length===32);
    let i=+ch,J=[...key].map(Number).filter(j=>j!==i);
    let F=J.map(j=>{
      let w=new Int32Array(65536),single=Array(16).fill(0);
      rows.forEach((v,n)=>single[31-Math.clz32(v[j])]|=1<<n);
      for(let m=1;m<65536;m++)
        w[m]=w[m&(m-1)]|single[31-Math.clz32(m&-m)];
      return w;
    });
    let b=new Uint16Array(1024);
    for(let q=0;q<4;q++)for(let m=1;m<256;m++)
      b[256*q+m]=b[256*q+(m&(m-1))]|rows[8*q+31-Math.clz32(m&-m)][i];
    for(let t=Math.max(...J)+1;t<=i;t++)tables[t][i].push([...J,...F,b]);
  }
  const img=(b,x)=>b[x&255]|b[256+(x>>>8&255)]|
                     b[512+(x>>>16&255)]|b[768+(x>>>24)];
  const maximum=new Uint8Array(65536),cache=new Map();
  for(let s=0;s<=9;s++)for(let [m] of states[s])maximum[m]=s;
  for(let i=0;i<16;i++)for(let m=0;m<65536;m++)if(m&(1<<i))
    maximum[m]=Math.max(maximum[m],maximum[m^(1<<i)]);
  for(let profile of ["999995","999986","999977","999887","998888"]){
    let size=[...profile].map(Number),m=[],u=[],nodes=Array(7).fill(0);
    function visit(t){
      nodes[t]++; assert(t<6);
      let arr=states[size[t]],bad=0;
      for(let i=t;i<6;i++){
        let ban=0,hit=0;
        for(let [a,b,c,A,B,C,I] of tables[t][i]){
          let z=A[m[a]]&B[m[b]]&C[m[c]],q=img(I,z);
          ban|=img(I,z&(A[u[a]]|B[u[b]]|C[u[c]]))|(q&hit);
          hit|=q;
        }
        if(maximum[65535^ban]<size[i])return;
        if(i===t){
          let key=size[t]*65536+ban;
          if(!cache.has(key))cache.set(key,states[size[t]].filter(p=>!(p[0]&ban)));
          arr=cache.get(key);bad=hit;
        }
      }
      for(let [x,y] of arr)if(!(y&bad)){m[t]=x;u[t]=y;visit(t+1);}
    }
    visit(0);console.log(profile,nodes[5],nodes[6]);
  }
}
plane();

const R=1556n, C=1253n, Bnum=R*(1249n*3124n-2496n*(R-1n));
function perms(a){
  return a.length?a.flatMap(x=>perms(a.filter(y=>y!==x)).map(p=>[x,...p])):[[]];
}
function solve(A){
  let n=A.length,last=1n;
  for(let j=0;j<n-1;j++){
    if(!A[j][j]){
      let k=j+1;while(k<n&&!A[k][j])k++;
      if(k===n)return null;
      [A[k],A[j]]=[A[j],A[k]];
    }
    let p=A[j][j];
    for(let i=j+1;i<n;i++)for(let k=j+1;k<=n;k++)
      A[i][k]=(p*A[i][k]-A[i][j]*A[j][k])/last;
    last=p;
  }
  let D=A[n-1][n-1];if(!D)return null;if(D<0n)D=-D;
  let x=[];
  for(let i=n-1;i>=0;i--){
    let t=D*A[i][n];for(let j=i+1;j<n;j++)t-=A[i][j]*x[j];
    x[i]=t/A[i][i];
  }
  return [D,x];
}
function nearVertices(){
  let seen=new Set(),near=[],counts=[0,0,0,0,0];
  let maps=perms([0,1,2,3,4]).map(p=>Array.from({length:32},(_,m)=>
    p.reduce((s,j,i)=>s+((m>>i&1)<<j),0)));
  const code=a=>a.reduce((s,m)=>32*s+m,0);
  function test(m){
    if(seen.has(code(m)))return;counts[0]++;
    for(let p of maps)seen.add(code(m.map(z=>p[z]).sort((a,b)=>a-b)));
    let E=[];m.forEach((z,i)=>{for(let j=0;j<5;j++)if(z>>j&1)E.push([i,j])});
    let n=E.length,G=E.map(([i,j],a)=>E.map(([k,l],b)=>
      a===b?4n:BigInt(i!==k&&j!==l)));
    for(let h=0;h<n;h++){
      counts[1]++;
      let A=G.map((g,i)=>i===h?[...Array(n).fill(1n),R]:[...g,C]);
      let sol=solve(A);if(!sol)continue;counts[2]++;
      let [D,x]=sol;if(x.some(v=>v<=0n))continue;counts[3]++;
      let slack=C*D-G[h].reduce((s,g,i)=>s+g*x[i],0n);
      if(slack<0n)continue;counts[4]++;
      let a=x[h]*slack;
      assert(a>=7380n*D*D);
      if(3124n*a<=Bnum*D*D)near.push({E,D,x,a});
    }
  }
  function gen(m,lo){
    if(m.length===5){test(m);return;}
    for(let i=lo;i<32;i++)gen([...m,i],i);
  }
  gen([],0);assert(near.length===28);
  console.log("grid",counts,"near",near.length);return near;
}
const near=nearVertices();

// Digit polynomials for the central coefficient in characteristic five.
const digit=[];
for(let n=0;n<625;n++){
  let f=[1],t=n;
  for(let j=1;j<=4;j++){
    let h=t%5;t=(t-h)/5;
    for(let i=0;i<h;i++){
      let g=Array(f.length+1).fill(0);
      f.forEach((v,k)=>{g[k]=(g[k]+j*v)%5;g[k+1]=v});
      f=g;
    }
  }
  digit[n]=f;
}
function central(a,b,c,d){
  let v=[1,0,0,0];
  for(let t=0;t<4;t++){
    let f=digit[a%5+5*(b%5)+25*(c%5)+125*(d%5)];
    a=a/5|0;b=b/5|0;c=c/5|0;d=d/5|0;
    let z=[0,0,0,0];
    for(let i=0;i<4;i++)if(v[i])for(let j=4-i;j<f.length;j+=5){
      let k=(j+i-4)/5;z[k]=(z[k]+v[i]*f[j])%5;
    }
    v=z;
  }
  return v[0];
}
function frontier(){
  let lo=230,hi=395,w=hi-lo+1,w2=w*w;
  let last=new Uint8Array(w**3),now=new Uint8Array(w**3),out=[];
  function scan(S,fn){
    for(let a=lo;a<=hi;a++)for(let b=lo;b<=hi;b++){
      let l=Math.max(lo,S-a-b-hi),h=Math.min(hi,S-a-b-lo);
      let p=(a-lo)*w2+(b-lo)*w+l-lo;
      for(let c=l;c<=h;c++,p++)fn(a,b,c,S-a-b-c,p);
    }
  }
  for(let S=1252;S<=4*hi+1;S++){
    now.fill(1);let any=false;
    scan(S,(a,b,c,d,p)=>{
      let forced=S===1252?central(625-a,625-b,625-c,625-d):
        (a>lo&&last[p-w2])||(b>lo&&last[p-w])||
        (c>lo&&last[p-1])||(d>lo&&last[p]);
      if(!forced){now[p]=0;any=true;}
    });
    if(S>=1255)scan(S-1,(a,b,c,d,p)=>{
      if(!last[p]&&(a===hi||now[p+w2])&&(b===hi||now[p+w])&&
         (c===hi||now[p+1])&&(d===hi||now[p]))out.push([a,b,c,d].map(BigInt));
    });
    [last,now]=[now,last];if(!any)break;
  }
  assert(out.length===9086);return out;
}
const front=frontier();
const labels=perms([2,3,4]).map(p=>[0,1,...p]);
for(let {E,D,x,a} of near){
  let H=Bnum*D*D-3124n*a;
  // Independent affine changes of the two grid axes normalize labels 0 and 1.
  for(let f of labels)for(let g of labels){
    let K=Array.from({length:4},()=>Array(5).fill(0n));
    E.forEach(([i,j],l)=>{
      for(let k=1;k<=4;k++)K[k-1][(f[i]+k*g[j])%5]+=x[l];
    });
    let separated=false;
    for(let i=0;i<5&&!separated;i++)for(let j=0;j<5&&!separated;j++){
      let z=K.map((b,k)=>b[(i+(k+1)*j)%5]);
      let excess=z.reduce((s,q)=>s+q,0n)-C*D;
      if(excess<=0n||5n*3124n*excess**2n<=16n*H)continue;
      separated=front.every(p=>{
        let sq=0n;
        for(let k=0;k<4;k++){let u=z[k]-D*p[k];if(u>0n)sq+=u*u;}
        return 5n*3124n*sq>4n*H;
      });
    }
    assert(separated);
  }
}
console.log("M(5) <= 1555");
```

</details>