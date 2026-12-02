**Frozen result: \(745\le M(5)\le1488\).** The requested 1,768-row witness is impossible. The exclusion of 1,768 has a short proof using only a 16-bit scalar check. The stronger upper bound of 1,488 also uses two finite plane checks and an integer certificate. All bounds apply to arbitrary induced families, including families with nonconstant rows and different columns.

## Short proof excluding 1,768

Fix a row and translate its four entries to zero, separately in their respective columns. Fix a one-dimensional subspace \(\langle v\rangle\). The four restricted columns now contain zero, and there are 16 other possible occupied slots, four in each column.

For every pivot \(j\in\{0,1,2,3\}\) and \(h\in\mathbb F_5^\times\), the three slots
\[
\bigl(k,(k-j)h\bigr),\qquad k\ne j,
\]
cannot all be occupied. Together with the pivot zero they would give a second progression sharing an entry with the designated row.

The following exhaustive check has only \(2^{16}\) cases.

```python
from itertools import product

forbidden = []
for j, h in product(range(4), range(1, 5)):
    forbidden.append(sum(
        1 << (4*k + ((k-j)*h % 5) - 1)
        for k in range(4) if k != j
    ))

hist = [0]*17
for mask in range(1 << 16):
    if all(mask & t != t for t in forbidden):
        hist[mask.bit_count()] += 1

assert hist == [1,16,120,544,1612,3168,4016,3040,1146,112] + [0]*7
```

Thus at most nine slots are occupied in each direction. The 781 directions partition the nonzero points of \(\mathbb F_5^5\). Summing over them counts exactly \(4(r-1)\) slots, so
\[
4(r-1)\le9\cdot781=7029,\qquad \boxed{r\le1758}.
\]
This already decides the commission’s target. My scalar-slice enumeration and the local-search delegate’s pivot-mask enumeration obtained this bound independently.

## Stronger unrestricted bound

By deleting whole rows, it suffices to exclude **exactly \(r=1489\)**. Write \(Q=625\) for the number of parallel lines in a fixed direction and \(\mu=r/Q\).

### Case 1. No column contains a full affine line

Fix a row as before. Let \(s_\ell\) count its occupied noncentral slots in direction \(\ell\). Checking the scalar masks with the full matching condition and at most four points per column gives \(s_\ell\le8\). There are 732 admissible masks of size eight and 2,592 of size seven.

I completed the following two plane checks in \(\mathbb F_5^2\). A plane contains six directions through the designated row. A *nonradial progression* has linearly independent start and step after translating that row to zero.

| Finite claim | Symmetry-reduced cases | Satisfiable | Solver conflicts |
|---|---:|---:|---:|
| An induced plane slice with no full affine line has 48 occupied noncentral slots | 2,227 | 0 | 2,594,129 |
| Such a slice has 47 occupied noncentral slots and no nonradial progression | 14,912 | 0 | 4,270,758 |

Set \(d_\ell=8-s_\ell\). At \(r=1489\) the total deficit is
\[
D=\sum_\ell d_\ell=8\cdot781-4\cdot1488=296.
\]
Consequently at least \(781-296=485\) directions have deficit zero. For a plane \(P\) through the origin, write \(d(P)=\sum_{\ell\subset P}d_\ell\). The first plane check gives \(d(P)\ge1\). The second says that any plane with \(d(P)=1\) contains a nonradial progression. Each such progression is another family row and its start and step span a unique plane. There are therefore at most 1,488 such planes.

Fix a zero-deficit direction \(\ell\). The 156 planes through \(\ell\) partition the other directions into groups of five. Hence
\[
\sum_{P\supset\ell}(2-d(P))=312-D=16.
\]
Sum this over all zero-deficit directions. Only planes of deficit one contribute positively, and each has exactly five zero-deficit directions. This would require
\[
485\cdot16=7760\ \le\ 5\cdot1488=7440,
\]
a contradiction.

**Exact plane-check recipe.** The following is a compact alternative encoding of the two checks. It uses OR-Tools CP-SAT for replay. I ran an in-memory JavaScript solver with symmetry reduction for the counts above. The encoding gives the same two infeasibility questions without requiring the symmetry reduction.

```python
from itertools import product
from ortools.sat.python import cp_model

def plane_check(slots):
    P = list(product(range(5), repeat=2))
    zero = (0, 0)
    dirs = [(1, s) for s in range(5)] + [(0, 1)]

    def add(a, t, v):
        return tuple((x+t*y) % 5 for x, y in zip(a, v))

    m = cp_model.CpModel()
    x = {(j,p): m.NewBoolVar(f"x{j}_{p}") for j in range(4) for p in P}
    incident = {(j,p): [] for j in range(4) for p in P}

    for j in range(4):
        m.Add(x[j,zero] == 1)
        for v in dirs:
            reps = [(0,b) for b in range(5)] if v[0] else [(b,0) for b in range(5)]
            for a in reps:
                m.Add(sum(x[j,add(a,t,v)] for t in range(5)) <= 4)

    for a, d in product(P, repeat=2):
        row = [add(a,j,d) for j in range(4)]
        y = m.NewBoolVar(f"y{a}_{d}")
        m.Add(sum(x[j,p] for j,p in enumerate(row)) <= 3+y)
        for j,p in enumerate(row):
            incident[j,p].append(y)
        if slots == 47 and (a[0]*d[1]-a[1]*d[0]) % 5:
            m.Add(y == 0)

    for ys in incident.values():
        m.Add(sum(ys) <= 1)
    m.Add(sum(x.values()) == slots + 4)
    assert cp_model.CpSolver().Solve(m) == cp_model.INFEASIBLE

plane_check(48)
plane_check(47)
```

For the actual split search, 48 requires six size-eight radial masks. At 47 exactly one mask has size seven. I normalized two independent directions using ambient linear transformations. On the scalar column indices I used the fractional linear transformations preserving \(\{0,1,2,3\}\), with the corresponding column scalings. These give 32 mask actions including common nonzero scaling. In the 47 check I fixed the deficient direction first and a least remaining mask orbit second.

### Case 2. Some column contains a full affine line

Here is the finite certificate for this case. It uses only scalar subsets. Fix a direction containing a full line. Let \(F\) be the group of columns that contain a full line in this direction, let \(h=|F|\), and let \(B\) denote the other columns.

Use two sampling experiments.

- In \(R\), choose a uniform family row and take its four parallel fibres. Write \(k_i\) for their sizes and \(e\) for the number of rows in this scalar block.
- In \(P\), choose a uniform pivot column in \(F\), fix one full fibre in that column, and choose a uniform quotient step. Delete the pivot from the list \(F\) when evaluating the \(P\) score. Each other column then samples a uniform fibre. Also \(\mathbb E_P e=5/Q\), because exactly five rows use the pivot fibre.

Use the following integer weights. The entries of \(u,v\) are indexed by positive fibre size, beginning at one. Set their value at zero to zero.

| \(h\) | \(A\) | \(b\) | \(u\) | \(v\) | \(w\) | \((c_{F3},c_{F5},c_{B3})\) |
|---:|---:|---:|---|---|---:|---|
| 1 | 500 | 67 | unused | \((-98,-82,-77,-62)\) | −79 | \((-3,-7,0)\) |
| 2 | 500 | 64 | \((-57,-44,-40,-31,-25)\) | \((-91,-79,-74,-62)\) | 0 | \((-1,-6,0)\) |
| 3 | 1000 | 128 | \((-71,-57,-52,-41,-33)\) | \((-182,-155,-146,-124)\) | 0 | \((0,-10,-1)\) |
| 4 | 5000 | 638 | \((-255,-207,-191,-156,-124)\) | unused | 0 | \((0,-51,0)\) |

The \(P\) score is
\[
A+b(e-5/Q)+h\sum_{i\in F\setminus\{\mathrm{pivot}\}}k_i u(k_i)
                  +\sum_{i\in B}k_i v(k_i).
\]
The \(R\) score starts at
\[
-A-\mu\left((h-1)\sum_{i\in F}u(k_i)+\sum_{i\in B}v(k_i)\right).
\]
For \(h=1\), add \(w(1-\mu/k_i)\) for the sole \(F\) column. For every size \(k\in\{3,5\}\) occurring in \(R\), add the corresponding table coefficient times
\[
k\,{\bf1}_{e=1}+{\bf1}_{k=3,\ e=3}-1.
\]

The sum of the expected scores is at most zero. The \(u,v\) terms cancel because the \(R\) fibre-size distribution is the size-biased uniform-fibre distribution. For \(h=1\), \(\mathbb E_R(\mu/k_i)\) is the fraction of nonempty fibres, at most one. For the remaining corrections, the rows using a fibre partition into blocks of size \(e\). The scalar enumeration gives \(e\le3\), and \(e=3\) requires all four sizes to be three. A size-five fibre therefore has at least one singleton block. A size-three fibre either has a singleton or is one triple block. This makes the expected correction nonpositive with the displayed coefficients.

Yet **both scores are strictly positive on every admissible scalar configuration**. To replay this last check, enumerate the \(32^4\) quadruples of five-bit sets. Enumerate the 25 scalar progressions, discarding a quadruple if two supported progressions share any column entry. For each designation of \(F\), require sizes at most four outside \(F\). Test \(R\) whenever \(e>0\), and test \(P\) for every size-five pivot in \(F\). At \(\mu=1489/625\), the minimum over both scores for \(h=1,2,3,4\), respectively, was
\[
3.464,\qquad1.488,\qquad3.4608,\qquad2.896.
\]
These are terminating rationals. The check can use integer arithmetic by multiplying scores by \(60Q\). This contradiction completes the upper bound of **1,488**.

## Verified 745-row construction

Identify the space with \(\mathbb F_{125}\times\mathbb F_{25}\). Take constant rows on
\[
A=\{(x,y):N_{125/5}(x)=N_{25/5}(y)\}.
\]
The zero norms give one point. Each of the four nonzero norm values has 31 preimages in the first field and six in the second, so \(|A|=745\).

On any affine line whose first coordinate varies, the difference of the norms is a cubic with nonzero leading coefficient. If only the second coordinate varies, it is a quadratic with nonzero leading coefficient. Thus a line meets \(A\) at most three times. This proves inducedness.

The following deterministic generator emits the requested witness JSON. It uses Python’s standard library, with \(T^3+T+1\) for the cubic field and \(U^2=2\) for the quadratic field.

```python
import json
from itertools import product

def mul(x, y):
    p = [0]*5
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            p[i+j] += a*b
    for i in (4, 3):
        p[i-2] -= p[i]
        p[i-3] -= p[i]
    return tuple(a % 5 for a in p[:3])

rows = []
for x in product(range(5), repeat=3):
    z = (1,0,0)
    for _ in range(31):
        z = mul(z, x)
    assert z[1:] == (0,0)
    for u, v in product(range(5), repeat=2):
        if (u*u - 2*v*v) % 5 == z[0]:
            rows.append([list(x) + [u,v], [0]*5])

assert len(rows) == 745
print(json.dumps({"n": 5, "rows": rows}, separators=(",", ":")))
```

There is no random seed. My in-memory JavaScript replay generated the set in 9 ms and completed its pair and affine-line checks in 0.926 s. The direct check found **745 full progressions among 555,025 ordered pairs**. The line histogram for occupancies zero through five was
\[
(123900,\ 206125,\ 98580,\ 59520,\ 0,\ 0),
\]
covering all **488,125** affine lines. Each of the four three-column projections has **119,040 mixed compatible triples**. Each three-secant contributes two.

## Search record and scope

- **Local-search delegate.** Found a 462-row product by tabu search, then found the 745-row norm construction and directly verified all four mixed-triple counts. A further 100 seeded runs made two million recoloring moves toward a 750-point norm-shell construction. The best candidate still violated 25 affine-line constraints.
- **Structured-construction delegate.** Independently verified the norm construction and exhausted the 81 possible row orbits under the product of the two norm-one groups. Among 55,218 feasible orbit families, including different columns and nonconstant rows, the maximum was 745. A broader shear search tested 2,300 one-hole cases. None improved 745.
- **My search.** Used rooted scalar and plane slices for unrestricted upper bounds. A proposed refinement excluding all 46-slot planes failed. I found a valid 46-slot configuration with column sizes \(15,15,10,10\). Whether every 47-slot induced plane is impossible was unresolved at the freeze. The reported bound uses only the completed plane checks in the table.

There is also a higher-dimensional corollary. The nine-slot proof gives \(M(n)\le1+\lfloor9(5^n-1)/16\rfloor\) for every \(n\). A further completed scalar check gives **\(M(n)\le(5^n+1)/2\) for \(n\ge4\)**. For the latter, write \(Q=5^{n-1}\), \(\mu=r/Q\), and let \(K_i\) be uniform fibre sizes in a fixed direction. Rooted scalar occupancy gives \(\sum_i\mathbb E K_i^2\le13\mu\). At a full pivot the other three sizes satisfy the scalar inequality
\[
2\sum k_i^2-19\sum k_i+90+9e\ge0.
\]
Averaging this and using \(K^2\ge5K-6\) for the pivot column gives \(41r\le102Q+45\). This implies the stated half-density bound for \(Q\ge125\). Without a full line the rooted eight-slot bound gives it directly. These estimates still have exponential base five, so the search leaves **\(L>\gamma\) versus \(L=\gamma\) open**.

The workspace was read-only and the shell launch was rejected. I did not write a `deliverables` directory or run the supplied Python checker. The generator, certificates, and replay encoding are included above.