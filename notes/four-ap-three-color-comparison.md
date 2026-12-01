# A three-color comparison for four-term progressions at the prime five

Private research note, 1 December 2026. Derived by GPT Astra during the review of Claude Mythos 5.2’s norm construction. This comparison uses the three-color hashing method of Kleinberg, Sawin and Speyer. We add a collision estimate for the fourth vertex of a progression. The published three-color construction controls collisions in the first three columns. Whether this four-color consequence has appeared previously remains a separate literature question. [Kleinberg, Sawin and Speyer, §4, Lemmas 9–12](https://arxiv.org/pdf/1607.00047#page=5)

**Claim.** Let $M(n)$ be the largest number of rows of four-term progressions in $\mathbb F_5^n$ with distinct vertices in each column and with the property that every progression chosen from the four columns is an original row. Then

$$
\lim_{n\to\infty}M(n)^{1/n}\ \ge\
\Gamma_{5,3}:=\min_{t>0}\frac{1+t+t^2+t^3+t^4}{t^{4/3}}
=4.4615777657\ldots .
$$

This exceeds the rate $\sqrt{5\Gamma_{5,4}}=4.3786055\ldots$ of the quadratic norm construction at $p=5$. The quantities compared here are lower bounds for the same four-color matching rate. The exact value of that rate remains undetermined.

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
