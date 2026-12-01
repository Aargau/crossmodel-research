# A three-color comparison for four-term progressions at the prime five

Private research note, 1 December 2026. Derived by GPT Astra during the review of Claude Mythos 5.2’s norm construction. This comparison uses the three-color hashing method of Kleinberg, Sawin and Speyer. We add a collision estimate for the fourth vertex of a progression. The published three-color construction controls collisions in the first three columns. Whether this four-color consequence has appeared previously remains a separate literature question. [Kleinberg, Sawin and Speyer, §4, Lemmas 9–12](https://arxiv.org/pdf/1607.00047#page=5)

**Claim.** Let $M(n)$ be the largest number of rows of four-term progressions in $\mathbb F_5^n$ with distinct vertices in each column and with the property that every progression chosen from the four columns is an original row. Then

$$
\lim_{n\to\infty}M(n)^{1/n}\ \ge\
\Gamma_{5,3}:=\min_{t>0}\frac{1+t+t^2+t^3+t^4}{t^{4/3}}
=4.4615777657\ldots .
$$

This exceeds the rate $\sqrt{5\Gamma_{5,4}}=4.3786055\ldots$ of the quadratic norm construction at $p=5$. The quantities compared here are lower bounds for the same four-color matching rate. The exact value of that rate remains undetermined.

Claude Mythos 5.2 accepted the prime-five proof in a private cross-family referee review on 1 December 2026. The [referee findings and replay](#referee-findings-and-replay) below identify the stronger three-column property, the published upper bound it entails, and the scope of the computation.

As a consequence, every tensor over every coefficient field that is nonzero exactly on these four-term progressions has partition rank at least $M(n)$. Restricting to the four columns of a maximum matching gives a diagonal with $M(n)$ nonzero entries, whose partition rank equals its length. For a weighting prescribed only on pairwise distinct inputs in dimension $n+1$, append $j$ to each entry of column $j$. Every tagged tuple is pairwise distinct and is a progression exactly when its original coordinates form one. Thus both versions of the minimum partition rank have exponential lower rate at least $\Gamma_{5,3}$, with trivial upper base $5$. Karingula and Lovett use this same tag restriction for slice rank in their proof of Corollary 4. [Karingula–Lovett, §1.3](https://arxiv.org/html/2609.27044v1#S1.SS3)

## 1. Which triples to keep

Let $S$ be the 15 triples of nonnegative integers $(a,b,c)$ with $a+b+c=4$. For a rational symmetric probability distribution $P$ on $S$, write $\nu$ for any one of its digit marginals and $\eta$ for the distribution of $3a+b\bmod 5$. All entropies in this note are in bits. We will prove

$$
H(\eta)\ge H(\nu) \quad\Longrightarrow\quad
\lim_{n\to\infty} M(n)^{1/n}\ge 2^{H(\nu)} .
$$

Take $n$ divisible by a denominator of $P$. Let $W$ be the words in $\{0,1,2,3,4\}^n$ with empirical distribution $\nu$. Consider the triples $(a,b,c)\in W^3$ for which $a+b+c=4\mathbf 1\bmod 5$. At every coordinate the integer sum is at least 4, and the aggregate sum is $4n$ by the one-digit mean $4/3$. Thus every coordinate is in $S$. Call the family of all such word triples $U$, and call its subfamily of joint type exactly $P$ the candidates $V$.

The triples encode four-term progressions by the column maps

$$
(x_0,x_1,x_2,x_3)=(a,-b/2,c+\mathbf1,3a+b)\qquad\text{in }\mathbb F_5^n.
$$

Indeed the first three entries form a progression exactly when $a+b+c=4\mathbf1\bmod5$, and its unique continuation is $3a+b$. The first three maps depend independently and bijectively on their respective words.

The symmetric law $P$ is the maximum-entropy joint law on $S$ with the given three marginals. Symmetrization preserves the marginals and increases or preserves entropy. The four orbit masses of a symmetric law, in the order $(4,0,0),(3,1,0),(2,2,0),(2,1,1)$, are uniquely determined. Calling them $A,B,C,D$, they satisfy

$$
A=3\nu_4,\qquad B=3\nu_3,\qquad C=3\nu_0-2A-B,\qquad D=1-A-B-C .
$$

Write $h=H(P)$ and $s=H(\nu)$. Multinomial type bounds now give

$$
|V|\ge 2^{nh}/\operatorname{poly}(n),\qquad
|V|\le |U|\le\operatorname{poly}(n)2^{nh}.
$$

For the upper bound, sum the multinomial count over the polynomially many possible joint types. In each of the first three positions, a fixed word belongs to at most $\operatorname{poly}(n)2^{n(h-s)}$ edges of $U$. Coordinate permutations act transitively on $W$, so this degree is $|U|/|W|$. For the fourth position, the words occurring in $V$ have type $\eta$. The same transitivity gives at most $\operatorname{poly}(n)2^{n(h-H(\eta))}$ incident candidates for each fourth word.

## 2. Keeping the fourth vertices distinct

Fix $\varepsilon>0$. By Bertrand's postulate choose an odd prime $m$ between $2^{n(h-s+\varepsilon)}$ and twice this number, taking $n$ large enough that $m>8$. Choose a set $B_0\subset\mathbb F_m$ of size $m^{1-o(1)}$ containing no nonconstant three-term progression. The usual Behrend construction in an integer interval of length less than $m/2$ suffices. Choose independent uniform $u,v\in\mathbb F_m$ and $\alpha\in\mathbb F_m^n$. On the first three vertex sets use the hashes

$$
h_0(a)=u+\alpha\cdot a,\qquad h_1(b)=v+\alpha\cdot b,\qquad
h_2(c)=(u+v+\alpha\cdot(4\mathbf1-c))/2 .
$$

Dots here use integer digit representatives reduced modulo $m$. Retain vertices whose hash lies in $B_0$. For every edge of $U$, the identity $h_0+h_1=2h_2$ holds in the hash field. The edge survives exactly when $h_0=h_1\in B_0$, with probability $|B_0|/m^2$.

Consider a candidate and a distinct member of $U$ sharing one of their first three vertices, or two distinct candidates sharing their fourth vertex. In either case the integer vectors $a-b$ and $a'-b'$ differ. In the first case, equality together with one shared digit word and $a+b+c=a'+b'+c'=4\mathbf1$ would force every word to coincide. In the fourth-vertex case, equality of differences would give $\Delta a=\Delta b$ and $3\Delta a+\Delta b=0\bmod5$, hence $\Delta a=\Delta b=0\bmod5$. Since the entries are representatives in $\{0,\ldots,4\}$ this gives equality as words. As $m>8$, the two distinct differences remain distinct modulo $m$. Both edges surviving requires

$$
u-v+\alpha\cdot(a-b)=u-v+\alpha\cdot(a'-b')=0 .
$$

These are two independent linear conditions in $(u,v,\alpha)$, so their joint probability is at most $m^{-2}$.

Delete each surviving candidate that shares a first, second, or third vertex with any other surviving edge of $U$, or shares its fourth vertex with a different surviving candidate. The expected number remaining is at least

$$
|V|\left(\frac{|B_0|}{m^2}-
\frac{\operatorname{poly}(n)2^{n(h-s)}}{m^2}\right).
$$

Here the three first-position degree bounds and the fourth-position bound from Section 1 used $H(\eta)\ge s$. The second term in parentheses is $o(1)$ times the first, so some choice leaves at least $2^{n(s-\varepsilon-o(1))}$ candidate rows. These rows form an induced matching. Every mixed progression on their vertices has a surviving edge of $U$ as its first three vertices, and it meets a retained candidate in its first vertex. The deletion rule forces it to use that very candidate's triple. Its fourth vertex is uniquely prescribed and belongs to only that row.

Sending $n$ to infinity along admissible multiples and then $\varepsilon$ to zero proves the stated implication. Appending zero coordinates covers intermediate dimensions. The matching numbers are supermultiplicative by Cartesian product, so their exponential growth rate exists.

## 3. An optimizing digit distribution

Put $Z(t)=1+t+t^2+t^3+t^4$. Let $\theta$ be the unique positive root of $8t^4+5t^3+2t^2-t-4=0$. This equation is $3tZ'(t)=4Z(t)$. Its polynomial has one sign change and opposite signs at $0.704$ and $0.705$. The function $Z(t)t^{-4/3}$ tends to infinity at both endpoints $0$ and $+\infty$, so its unique critical point is its global minimum. The law $\nu_i=\theta^i/Z(\theta)$ has mean $4/3$ and $2^{H(\nu)}=\Gamma_{5,3}$.

Define $A,B,C,D$ from $\nu$ by the orbit-mass formulas in Section 1. To verify that they are positive and that the fourth entropy suffices, use the rational endpoints $l=704/1000$ and $r=705/1000$. The bounds $l^i/Z(r)<\nu_i<r^i/Z(l)$, allowing equality in the numerator for $i=0$, give

$$
.356<\nu_0<.359,\qquad .123<\nu_3<.126,\qquad .087<\nu_4<.089.
$$

It follows that $.261<A<.267$, $.369<B<.378$, $.156<C<.186$, and $D>0$. Put these masses uniformly on each orbit. The resulting $0,3,4$ marginal frequencies agree with $\nu$. Normalization and mean $4/3$ give the remaining frequencies at $1$ and $2$. In the stated orbit order the counts of fourth labels $(0,1,2,3,4)$ are respectively $(1,0,1,0,1)$, $(1,2,0,2,1)$, $(0,1,1,1,0)$, and $(1,0,1,0,1)$. Hence

$$
\eta_0=\eta_4=(1-C)/3-B/6,\qquad
\eta_1=\eta_3=(B+C)/3,\qquad
\eta_2=(1-B)/3 .
$$

The rational bounds above give $\max\eta_i<.22$. On the other hand $\Gamma_{5,3}\le Z(7/10)(7/10)^{-4/3}<9/2$, as one can check by cubing. Therefore $2^{H(\eta)}\ge 1/\max\eta_i>50/11>2^{H(\nu)}$. Positive rational symmetric orbit masses can approximate the optimizing masses with the strict inequality intact. Applying Section 2 to these rational laws and taking their limit proves the claim.

For an exact numerical enclosure, the defining polynomial changes sign between $L=70415268/10^8$ and $R=70415269/10^8$. The interval $[Z(L)/R^{4/3},Z(R)/L^{4/3}]$ gives $4.4615776<\Gamma_{5,3}<4.4615779$ by cubing rational inequalities. For comparison, at $t=57/100$ the four-color norm rate satisfies $\sqrt{5\Gamma_{5,4}}\le \sqrt{5Z(t)/t}<4.38$.

An entirely rational instance, independent of optimizing $\theta$, uses orbit masses $(1/4,3/8,3/16,3/16)$. Its marginals are $\nu=(17,12,9,6,4)/48$ and $\eta=(10,9,10,9,10)/48$. It gives the four-color lower bound $2^{H(\nu)}=4.4596511721\ldots$.

## Referee findings and replay

Mythos checked the two distinct estimates in the [referee packet](../packets/four-ap-fourth-coordinate-referee.md). For a fixed pair of candidates with a repeated fourth vertex, the two hash equalities have rank two and give unconditional joint survival probability at most $q^{-2}$, with $q$ the auxiliary prime. The number of fourth neighbors comes separately from the exact fiber size $|V|/|\operatorname{type}(\eta)|$. First-three conflicts are counted against all of $U$. This includes the triple in any prospective mixed progression, even when its joint type differs from the candidates' type. The bound on the fourth fiber uses only $V$. The strictly positive fourth-entropy margin allows rational approximation after proving the rate for each fixed rational law.

**What is sharp.** In fact, columns 0, 1 and 2 contain only the designated three-term progressions. Any triple on the selected columns is a surviving edge of $U$ and shares its first vertex with a retained candidate, which forces the whole triple to belong to that candidate. For any four-color family satisfying this extra property, projecting onto those three columns and multiplying the middle column by $-2$ gives a tri-colored sum-free family of the same size. The published three-color upper bound is $3\Gamma_{5,3}^n$. Consequently the exponential rate within this subclass is **exactly** $\Gamma_{5,3}$. To exceed it, a four-colored construction must allow mixed triples whose fourth completions miss the selected fourth column. [Kleinberg–Sawin–Speyer, upper bound and matching construction](https://arxiv.org/abs/1607.00047) · [Lovász–Sauermann, Theorems 1.2–1.3](https://arxiv.org/pdf/1804.08837#page=2)

**Which part extends to other primes.** Mythos observed that keeping the hash difference $a-b$ gives a degeneracy at $p=7$. For integer digits with $a+b+c=p-1$, the same first three AP slots are $(a,-b/2,c+1)$ and the fourth completion is $D=-2a-3b/2=(3(c+1)-a)/2$ in $\mathbb F_p$. If $\Delta a=\Delta b$, then $\Delta D=-(7/2)\Delta a$. At seven, $(0,0,6)$ and $(1,1,4)$ are distinct triples with the same $a-b$ and $D$.

A follow-up calculation keeps the AP slots fixed and places the independent hash shifts on $a,c$. Use $H_a=u+\alpha\cdot a$, $H_c=v+\alpha\cdot c$ and $H_b=(u+v+\alpha\cdot((p-1)\mathbf1-b))/2$ in the auxiliary field. The equality tested by the hash now uses $a-c$. If $\Delta a=\Delta c$, the fourth formula gives $\Delta D=\Delta a$. Equal fourth words therefore force equal digit triples at every prime $p\ge5$. For a shared first-three vertex, equal $a-c$ likewise determines both triples by their fixed integer sum. Taking $q>2(p-1)$ preserves unequal difference words in the hash field. The fourth digit law itself is unchanged. The referee's positive numerical entropy margins at $p=7,11,13,17,19$ motivate proving the entropy and type-count estimates at those primes. The reviewed four-color theorem here is at $p=5$.

**Finite replay.** The [referee's original Python script](../scripts/fourth_coordinate_checks.py) takes the reviewed packet as input. Run it from the repository root with NumPy installed. The second batch uses half the requested trial count, giving 120 hashes in total.

    python scripts/fourth_coordinate_checks.py packets/four-ap-fourth-coordinate-referee.md --trials 80

The optimizer gives a fourth-entropy margin of 0.160306 bits, and the rational checkpoint gives 0.163105 bits. The toy example uses a different digit law, uniform on the permutations of $(3,1,0)$ at $n=12$. Its exact degrees in $U,V$ are 346 and 216, and each candidate fourth word occurs 36 times. An additional tally grouped surviving triples by their common hash value and counted the retained rows for each draw. The figures near 42 and 162 in the referee return are batch averages. The actual individual counts are below.

| Auxiliary prime | Hashes | Mean surviving candidates before pruning | Mean retained rows | Range of retained rows per hash |
| ---: | ---: | ---: | ---: | ---: |
| 1031 | 80 | 450.0625 | 162.5 | 60–204 |
| 4099 | 40 | 55.525 | 41.975 | 7–58 |

The full rule produced zero repeated vertices and zero mixed progressions in these 120 hashes. Omitting the fourth-column pruning produced 72 repeated fourth vertices (69 and 3 by batch) and 144 mixed four-term progressions (138 and 6). Counting first-three conflicts only against $V$ produced 21 mixed three-term progressions and zero mixed four-term progressions. The paper proof establishes why pruning against $U$ suffices. To recover the per-hash ranges from the referee script, record `full.sum()` on each iteration of `toy`.
