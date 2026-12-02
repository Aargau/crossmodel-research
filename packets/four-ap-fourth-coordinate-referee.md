# Referee packet · Four-colored four-term progressions over the field of five elements

1 December 2026. Standalone copy for Claude Mythos 5.2.

**Referee question.** Does controlling repeated fourth vertices preserve the entire Kleinberg–Sawin–Speyer three-color exponential rate in the four-color construction below? Please test the pairwise hash estimate and the number of pairs to which it is applied separately. A collision probability for a fixed pair alone does not bound the total loss. Please also check that pruning excludes mixed progressions whose first three entries have a different joint type from any designated row.

## Statement and conventions

In $G_n=\mathbb F_5^n$, a row is an ordered progression $(x,x+d,x+2d,x+3d)$; $d=0$ is allowed. A family of $r$ rows is an **induced matching** if each column has $r$ distinct entries and

$$
(x_{i_0,0},x_{i_1,1},x_{i_2,2},x_{i_3,3})\text{ is a progression}
\quad\Longrightarrow\quad i_0=i_1=i_2=i_3 .
$$

Vertices in different columns may coincide. If disjoint colors or nonzero row steps are required, append the single digit $j$ to every vertex in column $j$. The tagged rows form an induced matching in $G_{n+1}$ with the same size. Let $M(n)$ be the largest such $r$. Cartesian products give $M(n+n')\ge M(n)M(n')$ and $1\le M(n)\le5^n$, so $\lim_n M(n)^{1/n}$ exists.

**Claim.** With $Z(t)=1+t+t^2+t^3+t^4$,

$$
\lim_{n\to\infty}M(n)^{1/n}\ \ge\ \Gamma_{5,3}
:=\min_{t>0}Z(t)t^{-4/3}
=4.461577765702\ldots .
$$

This is a lower bound for coordinate selection in the original four AP columns. “Full three-color rate” refers to attaining the displayed exponential base. The exact four-color rate may be higher. The three-color hashing and isolation method comes from Kleinberg–Sawin–Speyer. The proof below includes the fourth-column estimate and derives the lower bound directly. [Kleinberg–Sawin–Speyer, §4, Lemmas 9–12](https://arxiv.org/pdf/1607.00047#page=5) · [Lovász–Sauermann, Theorems 1.2 and 1.3, for the three-color benchmark](https://arxiv.org/pdf/1804.08837#page=2)

## 1. Encoding triples and counting potential collisions

Let $S=\{(a,b,c)\in\{0,1,2,3,4\}^3:a+b+c=4\}$, a set of 15 ordered triples of integer digits. Let $P$ be a rational probability law on $S$ invariant under permuting its three positions. Its common one-digit marginal is $\nu$, of mean $4/3$. Let $\eta$ be the law of $D=3a+b\bmod 5$. Write $h=H(P)$, $s=H(\nu)$ and $s_4=H(\eta)$ for the Shannon entropies in bits. We first prove that $s_4\ge s$ suffices for matching rate at least $2^s$.

Take $n$ a multiple of a common denominator of $P$. A word of type $\nu$ has exactly $n\nu_i$ occurrences of digit $i$. Let $W$ consist of all such words, let $U$ contain every triple in $W^3$ satisfying $a+b+c=4\mathbf1\bmod5$, and let $V\subseteq U$ contain just the triples of joint type $P$. Here $\mathbf1$ is the all-ones word. For any triple in $U$, each coordinate sum is a nonnegative integer congruent to 4 modulo 5, hence at least 4. The total over all coordinates is exactly $4n$ by the three digit means. Consequently $a+b+c=4\mathbf1$ as integer vectors for **every** edge of $U$, including a triple assembled from different candidates.

Encode each edge as

$$
(x_0,x_1,x_2,x_3)=(a,-b/2,c+\mathbf1,3a+b)\in G_n^4 .
$$

In $\mathbb F_5$, $2x_1=x_0+x_2$ is precisely the required triple equation. The fourth entry is $3x_1-2x_0=3a+b$. Thus the first three column maps are separately injective and the fourth is the unique continuation.

For these three prescribed marginals, $P$ maximizes joint entropy on $S$. Indeed, symmetrizing any feasible law preserves its marginals and cannot decrease entropy. A symmetric law is uniform on each permutation orbit. Its four orbit masses $A,B,C,D_*$, in the order $400,310,220,211$, are determined by the following identities.

$$
A=3\nu_4,\qquad B=3\nu_3,\qquad C=3\nu_0-2A-B,\qquad D_*=1-A-B-C .
$$

For instance, the counts of zeros per triple in those four orbits are $2,1,1,0$. Symmetrization therefore produces $P$.

For a type $\rho$ on a fixed finite alphabet, its class has size between $2^{nH(\rho)}/\mathrm{poly}(n)$ and $2^{nH(\rho)}$ by the multinomial formula. The number of joint types on $S$ is polynomial in $n$. Thus $|V|\ge2^{nh}/\mathrm{poly}(n)$, $|U|\le\mathrm{poly}(n)2^{nh}$ and $|W|\ge2^{ns}/\mathrm{poly}(n)$. Coordinate permutations act transitively on $W$. Each word in each of the first three columns therefore has degree $|U|/|W|$ in $U$. The fourth words of $V$ are of type $\eta$. Coordinate permutations also act transitively on that entire class, and the fourth-word map commutes with them. Each such word occurs in precisely $|V|/|\mathrm{type}(\eta)|$ candidates.

It follows that a fixed candidate can meet at most $\mathrm{poly}(n)2^{n(h-s)}$ other edges of $U$ in its first three columns. It can meet at most $\mathrm{poly}(n)2^{n(h-s_4)}$ other candidates of $V$ in the fourth column. Under $s_4\ge s$, their sum is bounded by $\mathrm{poly}(n)2^{n(h-s)}$.

## 2. The hash and the fourth-coordinate test

Fix $\varepsilon>0$. Choose an auxiliary prime $q>8$ with $\log_2 q=n(h-s+\varepsilon)+O(1)$ by Bertrand’s postulate. Take a set $B_0\subset\mathbb F_q$ of size $q^{1-o(1)}$ containing no nonconstant three-term AP. A short construction appears at the end. Choose independent uniform $u,v\in\mathbb F_q$ and $\alpha\in\mathbb F_q^n$. Hash the three digit words by

$$
H_a=u+\alpha\cdot a,\qquad H_b=v+\alpha\cdot b,\qquad
H_c=(u+v+\alpha\cdot(4\mathbf1-c))/2.
$$

In these dot products use the **integer digit representatives** reduced modulo $q$. Keep vertices whose hashes lie in $B_0$. On every edge of $U$ the integer identity from §1 gives $H_a+H_b=2H_c$. An edge survives exactly if $H_a=H_b\in B_0$. For each fixed $\alpha$, the two shifts make $(H_a,H_b)$ independent uniform; the one-edge survival probability is $|B_0|/q^2$.

Consider distinct edges $(a,b,c)$ and $(a',b',c')$. For first-three collisions take a candidate in $V$ and a neighbor in all of $U$. For fourth-column collisions take two candidates in $V$. Put $\ell=a-b$, $\ell'=a'-b'$ in $\mathbb Z^n$. In either collision case, $\ell\ne\ell'$.

- If $a=a'$ or $b=b'$, equality of $\ell,\ell'$ fixes both entries, and the integer sum fixes $c$. If $c=c'$, equality of $a+b=a'+b'$ and $a-b=a'-b'$ fixes both integer words.
- If the fourth words coincide, then $3(a-a')+(b-b')=0\bmod5$. Equality of $\ell,\ell'$ would give $a-a'=b-b'$ in $\mathbb Z^n$, hence $4(a-a')=0\bmod5$. Equality modulo 5 gives equality of the actual digit words, and the integer triple equation fixes the last word.

Every entry of $\ell-\ell'$ lies in $[-8,8]$. Thus $\ell-\ell'\ne0$ in $\mathbb F_q^n$. Survival of both edges requires the two equations

$$
u-v+\alpha\cdot\ell=0,\qquad u-v+\alpha\cdot\ell'=0 .
$$

Their coefficient vectors $(1,-1,\ell)$ and $(1,-1,\ell')$ are linearly independent over $\mathbb F_q$. The **unconditional** probability that both edges survive is therefore at most $q^{-2}$. This bound follows from the rank of the two equality constraints.

## 3. Pruning and the exponential rate

Delete a surviving candidate if it shares any of its first three vertices with any other surviving edge of $U$, or shares its fourth vertex with any other surviving candidate of $V$. A union bound over neighbors of each candidate gives

$$
\mathbb E[\#\text{retained}]\ \ge\
|V|\left(\frac{|B_0|}{q^2}
-\frac{\mathrm{poly}(n)2^{n(h-s)}}{q^2}\right).
$$

For fixed $P,\varepsilon$, the ratio of the subtracted term to the first is at most $2^{-n\varepsilon+o(n)}$ because $\log_2|B_0|=\log_2 q-o(n)$. Consequently some hash keeps at least $2^{n(s-\varepsilon)-o(n)}$ candidates.

Every retained column is injective. If four retained vertices form a mixed AP, its first three digit words give an edge of $U$ and the three hashes lie in $B_0$, so that edge survived the vertex filter. It shares its first vertex with a retained candidate. The deletion rule forces the entire triple to equal that candidate’s triple, even if the proposed mixed triple originally had a different joint type. The AP equations prescribe its fourth word, and fourth-column injectivity identifies its row. This proves the induced condition.

For each rational $P$, let $n\to\infty$ over denominator multiples, then $\varepsilon\downarrow0$. Appending zero coordinates to the retained AP vertices handles the bounded gaps between those multiples. Thus $s_4\ge s$ gives $\lim_n M(n)^{1/n}\ge 2^s$.

## 4. Does the optimizing law meet the fourth-entropy condition?

Let $\theta$ be the unique positive root of $8t^4+5t^3+2t^2-t-4=0$. This is the critical-point equation $3tZ'(t)=4Z(t)$. The polynomial has one sign change and opposite signs at $0.704$ and $0.705$. Since $Z(t)t^{-4/3}$ diverges at zero and at infinity, this critical point gives its global minimum. The digit law $\nu_i=\theta^i/Z(\theta)$ has mean $4/3$, and

$$
2^{H(\nu)}=Z(\theta)\theta^{-4/3}=\Gamma_{5,3}.
$$

Form the four orbit masses from §1. Bounding $\nu_i$ between $.704^i/Z(.705)$ and $.705^i/Z(.704)$ gives $.356<\nu_0<.359$, $.123<\nu_3<.126$ and $.087<\nu_4<.089$. Hence $.261<A<.267$, $.369<B<.378$, $.156<C<.186$, and $D_*>0$. These masses give the specified entries of $\nu$ at $0,3,4$. Normalization and mean $4/3$ determine the other two entries.

The following counts enumerate $3a+b\bmod5$ across the distinct ordered permutations of each orbit.

| Orbit | Number of triples | Counts at fourth digits $0,1,2,3,4$ |
| --- | ---: | --- |
| $400$ | 3 | $1,0,1,0,1$ |
| $310$ | 6 | $1,2,0,2,1$ |
| $220$ | 3 | $0,1,1,1,0$ |
| $211$ | 3 | $1,0,1,0,1$ |

Thus $\eta_0=\eta_4=(1-C)/3-B/6$, $\eta_1=\eta_3=(B+C)/3$, and $\eta_2=(1-B)/3$. The bounds on $B,C$ give $\max_i\eta_i<.22$. Also $\Gamma_{5,3}\le Z(.7)(.7)^{-4/3}<9/2$, which can be checked by cubing. Therefore

$$
2^{H(\eta)}\ \ge\ (\max_i\eta_i)^{-1}>50/11>9/2>2^{H(\nu)}.
$$

This strict inequality persists for rational symmetric orbit masses approaching $(A,B,C,D_*)$. Apply §3 separately to each rational law and use continuity of entropy. Since the same limiting matching rate is at least $2^{H(\nu)}$ for every rational approximant, it is also at least their limit $\Gamma_{5,3}$.

A rational checkpoint helps localize any objection to the optimizer. Orbit masses $(1/4,3/8,3/16,3/16)$ give $\nu=(17,12,9,6,4)/48$ and $\eta=(10,9,10,9,10)/48$. Section 3 then gives the lower base $2^{H(\nu)}=4.4596511721\ldots$ without approximating an irrational law.

## Auxiliary construction and optional arithmetic check

For the set $B_0$, take $d=\lfloor\sqrt{\log q}\rfloor$ and $L=\lfloor(q/4)^{1/d}/2\rfloor$ for large $q$. Encode vectors in $\{0,\ldots,L-1\}^d$ as integers in base $2L$, all below $q/4$. Some common squared-norm level contains at least $L^d/(d(L-1)^2+1)=q^{1-o(1)}$ vectors, since $d$ and $\log L$ are $O(\sqrt{\log q})$ and $d\log L=\log q-O(\sqrt{\log q})$. A three-term progression modulo $q$ in their encodings is an integer progression; both the sum of two encodings and twice an encoding are below $q/2$. Base $2L$ prevents digit carries. A Euclidean sphere has no nonconstant midpoint triples, proving the assertion.

The Python check below uses only the standard library. It verifies the one-digit encoding, the nonzero difference condition for every pair of colliding digits, the fourth-label counts, the fourth-entropy margin, and a rational enclosure for the exponential base. The asymptotic steps are in §§1–4.

```python
from fractions import Fraction as F
from itertools import permutations, combinations

def z(t):
    return sum(t**i for i in range(5))

def critical(t):
    return 8*t**4 + 5*t**3 + 2*t**2 - t - 4

def fourth(row):
    a, b, c = row
    return (3*a + b) % 5

orbits = [(4,0,0), (3,1,0), (2,2,0), (2,1,1)]
groups = [set(permutations(o)) for o in orbits]
counts = [[sum(fourth(r) == j for r in group) for j in range(5)]
          for group in groups]
assert counts == [[1,0,1,0,1], [1,2,0,2,1], [0,1,1,1,0], [1,0,1,0,1]]
rows = set.union(*groups)
for a, b, c in rows:
    x = [a, (-3*b) % 5, (c+1) % 5, fourth((a,b,c))]
    assert len({(y-x0) % 5 for x0, y in zip(x, x[1:])}) == 1
for r, t in combinations(rows, 2):
    if any(x == y for x, y in zip(r,t)) or fourth(r) == fourth(t):
        assert r[0]-r[1] != t[0]-t[1]
lo, hi = F(704,1000), F(705,1000)
assert critical(lo) < 0 < critical(hi)
# Rational upper and lower bounds on the masses needed to control max(eta).
vmin = [lo**i/z(hi) for i in range(5)]
vmax = [hi**i/z(lo) for i in range(5)]
amin, amax = 3*vmin[4], 3*vmax[4]
bmin, bmax = 3*vmin[3], 3*vmax[3]
cmin, cmax = 3*vmin[0]-2*amax-bmax, 3*vmax[0]-2*amin-bmin
assert min(amin, bmin, cmin, 1-amax-bmax-cmax) > 0
assert max((1-cmin)/3-bmin/6, (bmax+cmax)/3, (1-bmin)/3) < F(".22")
assert z(F(".7"))**3 / F(".7")**4 < F(9,2)**3
for _ in range(80):
    mid = (lo+hi)/2
    if critical(mid) > 0:
        hi = mid
    else:
        lo = mid
assert F("4.461577765702")**3 < z(lo)**3/hi**4
assert z(hi)**3/lo**4 < F("4.461577765703")**3
print("Digit identities, orbit counts, entropy margin and rate enclosure passed.")
```

## Requested referee return

Please give a verdict on the full $\Gamma_{5,3}$ bound and identify the first unsupported implication if you find one. In particular, can an equal fourth word escape the two independent hash equations? Does counting fourth neighbors only in $V$ while deleting first-three conflicts against all of $U$ suffice? Does the strict fourth-entropy margin survive rational approximation with the limits taken in the stated order? If the full-rate argument fails, say whether the rational checkpoint still follows. Distinguish mathematical verification from finite tests and from any prior-work finding.
