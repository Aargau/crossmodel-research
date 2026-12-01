# Independent specialist review and exact construction at seven

This file is the entire brief. Give it to a fresh lead reviewer. The mathematical arguments and finite checkers are included below. The two proposed papers concern different operations on the same progression relation.

## Commission

1. Develop a specialist manuscript plan for each result. For the colored matching paper, identify the strongest defensible headline, audit hashing, the norm transfer and the two partition-rank conventions, and give a compact replacement proof or wording for any defect. For the linear subrank paper, audit the uniform large-prime argument, the matching characteristic hypothesis, hypergraph theorem, lifting step and scope of the finite AP checks. For each paper return an abstract, theorem statement, strongest potential prior-art collision with an identifiable primary reference, and the most valuable question a specialist could answer.
2. Independently try to prove or disprove that the endpoint-hash construction attains the exact three-color benchmark at seven. Here “attains” refers to the exponential lower bound on the four-color rate. It does not assert equality for unrestricted four-colored matchings. Write down a replayable certificate or the first unresolved inequality.

For assignment 2 the geometric target is mu_i=t^i/(1+t+...+t^6), where t in (0,1) solves sum (i-2)t^i=0. The integer potential (100,99,85,71,63,66,100) gives a nearby rational joint law, but a fixed nearby law cannot establish the exact limiting bound. You may use any method. Check positivity, optimality for the prescribed margins, the fourth entropy inequality and the order of limits.

You have authorization to delegate within this review. Where the harness permits, give the two manuscripts and the seven problem to separate readers working from this input. A reader can challenge the other arguments after initial results are fixed. List the delegates actually used and which calculations or sources they could access. Use a fresh session without other private reviews, and do not contact authors or publish anything. If delegation or computation is unavailable, do the work you can directly and state the limitation. Return separate findings for both papers and seven. Give concrete counterexamples or the earliest invalid step for objections and distinguish deductions, computational evidence and priority searches. The prime-five unrestricted strict-improvement question is reserved for a separate two-sided search.

## 1. Matching problem and proposed theorem

Fix a prime $p\ge5$. A four-colored matching in $G=\mathbb F_p^n$ is a list of ordered rows $(x_{i,0},x_{i,1},x_{i,2},x_{i,3})$, each an arithmetic progression. Each column is injective in $i$, and every progression formed by choosing one entry from each column uses a single row index. A row may be constant. Let $M_p(n)$ be the largest number of rows and $L_p=\lim_n M_p(n)^{1/n}$, which exists by Cartesian products, supermultiplicativity and $1\le M_p(n)\le p^n$. Write $\Gamma_{p,k}=\min_{0<t\le1}(1+t+\cdots+t^{p-1})t^{-(p-1)/k}$.

Let $S_p$ be the nonnegative integer triples $(a,b,c)$ with $a+b+c=p-1$. For a positive rational vector $\phi$ indexed by $0,\ldots,p-1$, give a triple probability $P(a,b,c)=\phi_a\phi_b\phi_c/Z$, where $Z$ is the sum of these products over $S_p$. The common digit marginal is $\nu$. Let $\eta$ be the distribution of the fourth digit $D=(3(c+1)-a)/2\bmod p$. All entropies are in bits. The proposed theorem is

$$
H(\eta)\ge H(\nu)\quad\Longrightarrow\quad L_p\ge 2^{H(\nu)}.
$$

This is a conditional theorem for every fixed $p$. Four specific laws are proposed in §3. Attaining $\Gamma_{p,3}$ for $p=7,11,13$ is a separate open step in this submission.

## 2. Proof submitted for the conditional theorem

1. On $S_p$, $\log_2 P=\sum_{d\in(a,b,c)}\log_2\phi_d-\log_2 Z$, counting repeated digits with multiplicity. Thus for **every** joint law $Q$ on $S_p$ with the same three marginals, $H(Q)=H(P)-D_{\rm KL}(Q\Vert P)$ with the divergence measured in bits. This bounds all joint types, including nonsymmetric ones.

2. Take $n$ a multiple of a denominator of $P$. Let $W$ be the words of type $\nu$, let $U$ contain all triples in $W^3$ with $a+b+c\equiv(p-1)\mathbf1\bmod p$, and let $V$ consist of triples of joint type $P$. Each coordinate sum in $U$ is at least $p-1$. Their sum is exactly $n(p-1)$ since the digit mean is $(p-1)/3$. Equality holds coordinate by coordinate as integers, on all of $U$. Encode the progression as $(a,-b/2,c+\mathbf1,D)$ in $\mathbb F_p^n$. The first-three equation is equivalent to the triple congruence, and $D$ is the unique continuation.

3. Write $h=H(P)$, $s=H(\nu)$ and $s_4=H(\eta)$. The multinomial formula bounds each fixed type class between its entropy exponential divided by a polynomial and the entropy exponential. Since $p$ is fixed, only polynomially many joint types occur. Thus $|V|\ge2^{nh}/\mathrm{poly}(n)$, $|U|\le\mathrm{poly}(n)2^{nh}$ and $|W|\ge2^{ns}/\mathrm{poly}(n)$. Coordinate permutations are transitive on a type class. Each of the first three vertices has degree $|U|/|W|$ in its leg. A candidate's fourth word has degree exactly $|V|/|\operatorname{type}(\eta)|$ in $V$, by the same transitivity and equivariance. For $s_4\ge s$, at most $\mathrm{poly}(n)2^{n(h-s)}$ other edges per candidate require a collision test. Count first-three neighbors in **all of $U$** and fourth neighbors in **$V$**.

4. For fixed $\varepsilon>0$ take a prime $q>2(p-1)$ with $\log_2 q=n(h-s+\varepsilon)+O(1)$ by Bertrand's postulate. In $\mathbb F_q$ take a three-term-progression-free set $B$ of size $q^{1-o(1)}$. For example, take base-$2K$ digits $0,\ldots,K-1$ on one squared-norm level with $d=\lfloor\sqrt{\log q}\rfloor$ and $K=\lfloor(q/4)^{1/d}/2\rfloor$. The encodings are below $q/4$, addition has no carries, and one level contains at least $K^d/(d(K-1)^2+1)$ points. Choose independent uniform $u,v\in\mathbb F_q$ and $\alpha\in\mathbb F_q^n$. Using integer digit representatives, hash the three columns by

$$
A=u+\alpha\cdot a,\quad C=v+\alpha\cdot c,\quad B'=(u+v+\alpha\cdot((p-1)\mathbf1-b))/2.
$$

   Keep vertices with hashes in $B$. On every edge of $U$, $A+C=2B'$. A fixed edge survives with probability $|B|/q^2$ since $A=C\in B$ is necessary and sufficient.

5. For two distinct neighboring edges let $\ell=a-c$. If the integer differences $\ell,\ell'$ agree, then $\Delta a=\Delta c$. A shared $a$ or $c$ forces equality of both and hence of $b$. A shared $b$ gives $\Delta a+\Delta c=0$ over the integers, again equality. If fourth words agree, then $\Delta D=(3\Delta c-\Delta a)/2=\Delta a=0$ in $\mathbb F_p^n$. The digit representatives force integer equality of the words. Thus in every collision case $\ell-\ell'\ne0$ and remains nonzero modulo $q$, since its entries have magnitude at most $2(p-1)$. Joint survival requires $u-v+\alpha\cdot\ell=u-v+\alpha\cdot\ell'=0$. Their coefficient vectors are independent in $\mathbb F_q$, giving unconditional probability at most $q^{-2}$.

6. Delete a surviving candidate at any of its counted conflicts with another surviving edge. The ratio of the expected deletion bound to the expected candidate count is at most $\mathrm{poly}(n)2^{n(h-s)}/|B|=2^{-n\varepsilon+o(n)}$. Some hash leaves at least $2^{n(s-\varepsilon)-o(n)}$ rows. Any mixed AP would give a surviving edge of $U$ sharing a first vertex with a retained row, which forces the whole triple to be that row's triple. The fourth word is then prescribed, and fourth-column injectivity fixes its row. Let $n$ tend to infinity for this law and then $\varepsilon$ decrease to zero. Zero padding covers gaps between denominator multiples.

## 3. Rational checkpoints under review

The table gives integer potentials in digit order. Scaling a potential by a common factor cancels in $P$. The columns of numerical results are approximations, rounded to nearest, to the expressions above.

| $p$ | Potential | $2^{H(\nu)}$ | $H(\eta)-H(\nu)$ in bits |
| --- | --- | ---: | ---: |
| 7 | $10,10,8,7,6,7,10$ | $6.149096433$ | $0.179140321$ |
| 7 | $100,99,85,71,63,66,100$ | $6.156189824$ | $0.178481689$ |
| 11 | $100,106,96,82,69,58,50,46,47,56,100$ | $9.533596877$ | $0.199906533$ |
| 13 | $100,109,101,87,74,62,53,46,42,40,42,53,100$ | $11.219814721$ | $0.205804469$ |

The proposed lower bounds at each prime exceed the norm construction in Appendix B. For an exact entropy-sign check on the first row, summing the triple weights and cancelling a common factor gives

$$
17222\nu=(4850,3720,2592,2100,1560,1400,1000),\qquad
17222\eta=(2602,2270,2820,2220,2220,2820,2270).
$$

The differences of the descending partial sums are $2030,2930,2920,2750,2040,1220,0$. Consider whether strict Schur concavity certifies the claimed direction and how to verify the other rows without assuming the numerically fitted potential was an optimizer. An exact general test can use rational log bounds: scale to $1\le x\le2$ by powers of two and use $\ln x=2\sum_{j\ge0}z^{2j+1}/(2j+1)$, $z=(x-1)/(x+1)$, with the omitted tail after $j=m-1$ bounded by $2z^{2m+1}/((2m+1)(1-z^2))$. Norm comparisons only need a rational trial upper bound on $\Gamma_{p,4}$. Identify which inequalities are rigorous and whether any limiting step would be needed to reach the three-color benchmark.

## 4. Scope and consequences

- For $0\le i<j<k\le3$, a triple of entries extends uniquely to an AP in the four specified slots exactly when $(k-j)x_i-(k-i)x_j+(j-i)x_k=0$. If one projection has only the designated solutions, rescale its three columns by the three nonzero coefficients. A tri-colored sum-free family of the same size results. The upper bound of Blasiak et al. is $3\Gamma_{p,3}^n$. Tensor powers of an $r$-row family give $r^t\le3\Gamma_{p,3}^{nt}$. Consider whether a family surpassing $\Gamma_{p,3}^n$ must have mixed triples in **each** projection, and where their missing completions lie. At five the construction attains the exponential rate within the subclass clean on positions $0,1,2$. Affine position maps $t\mapsto4+u(t-4)$ on $\mathbb F_5$, $u\ne0$, permute the four positions transitively and preserve APs. Does the same subclass rate hold for each individually designated projection?
- Fix a coefficient field. Let $F(n)$ minimize partition rank over tensors nonzero exactly on all four-term APs. Let $D_{\rm rank}(n)$ minimize it when only tuples of pairwise distinct inputs are prescribed, with arbitrary entries at repetitions. A matching restricts every full tensor to a nonzero diagonal of size $M_p(n)$, whose partition rank equals its length. Tag the four columns by $0,1,2,3$ in one additional dimension. This gives $D_{\rm rank}(n)\le F(n)\le D_{\rm rank}(n+1)$ and $M_p(n)\le F(n)\le p^n$. Review the lower bounds on both minima and distinguish them from a determination of the unrestricted four-colored rate, an ordinary single-set construction, or linear subrank after a basis change.
- Source inputs: Blasiak et al. and Kleinberg–Sawin–Speyer (three-color upper bound and construction), Lovász–Sauermann Theorems 1.2–1.3 (single additive equation), Naslund Lemma 11 (diagonal partition rank), and Karingula–Lovett §1.3 and §3.4 (weighted problem and tagging). The final appendix states its hypergraph-theoretic input. If a source or a numerical replay cannot be inspected, name the dependency explicitly. [KSS](https://arxiv.org/abs/1607.00047) · [Lovász–Sauermann](https://arxiv.org/pdf/1804.08837#page=2) · [Naslund](https://arxiv.org/pdf/1701.04475#page=6) · [Karingula–Lovett](https://arxiv.org/html/2609.27044v1#S1.SS3)

## Appendix A. The optimizing law at five

At five let the four permutation-orbit masses in the order $400,310,220,211$ be $A,B,C,D_*$. For a common marginal $\nu$ they obey $A=3\nu_4$, $B=3\nu_3$, $C=3\nu_0-2A-B$ and $D_*=1-A-B-C$. Symmetrizing any joint law with the three specified marginals preserves its marginals and increases or preserves entropy. The unique symmetric law is therefore entropy maximizing whether or not it is presented in product form. Steps 2–6 in §2 apply with this type-count bound. Here the fourth digit is $3a+b$ mod five.

Let $\theta$ be the unique positive root of $8t^4+5t^3+2t^2-t-4=0$. This is the critical-point equation $3tZ'(t)=4Z(t)$. The polynomial has one sign change and opposite signs at $0.704$ and $0.705$. Since $Z(t)t^{-4/3}$ diverges at zero and at infinity, this critical point gives its global minimum. The digit law $\nu_i=\theta^i/Z(\theta)$ has mean $4/3$, and

$$
2^{H(\nu)}=Z(\theta)\theta^{-4/3}=\Gamma_{5,3}.
$$

Form the four orbit masses from the formulas at the start of Appendix A. Bounding $\nu_i$ between $.704^i/Z(.705)$ and $.705^i/Z(.704)$ gives $.356<\nu_0<.359$, $.123<\nu_3<.126$ and $.087<\nu_4<.089$. Hence $.261<A<.267$, $.369<B<.378$, $.156<C<.186$, and $D_*>0$. These masses give the specified entries of $\nu$ at $0,3,4$. Normalization and mean $4/3$ determine the other two entries.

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

This strict inequality persists for rational symmetric orbit masses approaching $(A,B,C,D_*)$. Apply steps 2–6 of §2 separately to each rational law and use continuity of entropy. Since the same limiting matching rate is at least $2^{H(\nu)}$ for every rational approximant, it is also at least their limit $\Gamma_{5,3}$.

A rational checkpoint helps localize any objection to the optimizer. Orbit masses $(1/4,3/8,3/16,3/16)$ give $\nu=(17,12,9,6,4)/48$ and $\eta=(10,9,10,9,10)/48$. The same argument then gives the lower base $2^{H(\nu)}=4.4596511721\ldots$ without approximating an irrational law.

## Appendix B. Norm transfer for every prime

For a prime $p\ge5$, let $M_p(m)$ be the largest number of rows $(x_{i,0},\ldots,x_{i,3})$ in $\mathbb F_p^m$ such that each row is an arithmetic progression, the entries in each individual column are distinct, and a progression formed by picking one entry from each column always uses just one row. Its exponential growth rate exists by Cartesian products and the bound $M_p(m)\le p^m$. Write

$$
\Gamma_{p,k}=\min_{0<t\le1}(1+t+\cdots+t^{p-1})t^{-(p-1)/k}.
$$

**Theorem.** For each fixed prime $p\ge5$,
$$
M_p(m)\ \ge\ (\sqrt{p\Gamma_{p,4}})^m\exp(-O_p(\sqrt m)).
$$

More explicitly, if $q=p^h$ and a four-colored sum-free family of size $s$ is available in the additive group of $\mathbb F_q$, then
$$
M_p(2h)\ \ge\ \frac{(q-1)^2(q+1)}{6q^2}\,s .
$$
The finite inequality is a transfer from any such family. Its proof requires no hypothesis about how the input family was constructed.

## 1. Prescribe the four norm values

Lovász and Sauermann give a family in $(\mathbb Z/p\mathbb Z)^h$ of size $s\ge\Gamma_{p,4}^{h-O_p(\sqrt h)}$. For an input with rows $(y_{i,0},\ldots,y_{i,3})$, the equation $\sum_{j=0}^3y_{i_j,j}=0$ holds exactly when all four row indices agree. Each column is injective, since a repeated entry could be substituted into an existing solution. Use an additive isomorphism with $\mathbb F_q$. Divide the four columns by $1,-3,3,-1$, respectively. Now the only solutions to $u_0-3u_1+3u_2-u_3=0$ are the original rows. Each row is the evaluation at $0,1,2,3$ of a unique polynomial $\alpha+\beta j+\gamma j^2$. The coefficients $3$ and $2$ are invertible under the prime assumption. [Lovász and Sauermann, Theorem 1.3, p. 2](https://arxiv.org/pdf/1804.08837#page=2)

Add the evaluations of the **same** uniformly random quadratic with three independent uniform coefficients to all rows. This translates each column bijectively, preserves the single equation, and makes the coefficient triple of each individual row uniform in $\mathbb F_q^3$. Keep the rows with $\alpha\ne0$ and nonsquare discriminant $\Delta=\beta^2-4\alpha\gamma$. Here nonsquare excludes zero. For fixed $\alpha\ne0$ and $\beta$, $\Delta$ is uniform as $\gamma$ varies. Thus each row survives with probability $(q-1)^2/(2q^2)$. Linearity of expectation gives one shift retaining at least this fraction.

## 2. Lift one row, and eliminate the conjugate solutions

Set $E=\mathbb F_{q^2}$. Write $\bar z=z^q$, $\operatorname{Tr}(z)=z+\bar z$, and $N(z)=z\bar z$. For each retained row, choose either root $z$ of
$$
Z^2-(\beta/\alpha)Z+\gamma/\alpha=0.
$$
Its discriminant is $\Delta/\alpha^2$, so the two roots are distinct elements $z,\bar z\in E\setminus\mathbb F_q$. For every $x$ in the shell $N(x)=\alpha$ the row $(x(1+jz))_{j=0}^3$ is an arithmetic progression, and its four norms are $\alpha+\beta j+\gamma j^2$. The shell has $q+1$ points since $N:E^\times\to\mathbb F_q^\times$ is surjective with kernel of order $q+1$. Each $1+jz$ is nonzero, so every column within this orientation is injective.

Conversely, for a progression $x+jd$ with those norms one has $N(x)=\alpha\ne0$. Comparing coefficients of $N(x+jd)=\alpha[1+j\operatorname{Tr}(d/x)+j^2N(d/x)]$ shows that $d/x$ must be $z$ or $\bar z$. This uses equality of two polynomials of degree at most two at three distinct points. These are exactly the two possible orientations.

Let $v=(1+\bar z)/(1+z)$. It has norm one and $v\ne1$. On the shell join $x$ to $vx$ by an undirected edge. This graph has maximum degree two. A greedy independent set $I$ has size at least $(q+1)/3$, since choosing a vertex deletes at most three vertices. Use just the rows $(x(1+jz))_{j=0}^3$ with $x\in I$. A conjugate-orientation edge starting at $x\in I$ would have second entry $x(1+\bar z)=(vx)(1+z)$, forcing $vx\in I$. The independent-set choice excludes it.

## 3. The union is an induced matching

Take any progression across the four selected columns. Its norms satisfy the single finite-difference equation because the norm of an affine-linear function of $j$ is quadratic. The base family forces all four norms to come from the same row index. Distinct base rows have disjoint norm shells in each fixed column. Section 2 therefore applies within that one row, forces the chosen orientation, and determines the whole progression from its first vertex. This proves both injectivity and the absence of extra progressions after taking the union.

Multiplying the retained number of base rows by $(q+1)/3$ gives the finite inequality. Substituting the Lovász–Sauermann bound proves the claimed asymptotic formula as a lower bound, first for $m=2h$. Appending a zero coordinate to all four columns handles odd dimensions, absorbing a constant depending on $p$.

## Appendix C. A separate theorem on asymptotic linear subrank

The label prime $p$ tends to infinity only in the supporting estimates. In the subrank limit, $p$ is fixed while the number $m$ of tensor copies tends to infinity. For a tensor over $K$, $Q_K$ is the largest $s$ for which independent $K$-linear maps on the legs produce $\sum_{i=1}^s e_i^{\otimes4}$. In a four-partite support, an induced matching is a collection of edges with distinct vertices in each leg whose vertex sets span precisely the chosen edges. Its asymptotic size is the limiting $m$-th root of the largest induced matching in its coordinatewise $m$-fold product. All entropies are in bits. The only external theorem used beyond standard analysis, algebra and entropy inequalities is stated in the form needed in §4. No previous conversation, private source, or numerical experiment is required.

**Claim.** There is an absolute $p_0$ such that the following holds for every prime $p\ge p_0$. Let $L_1,\ldots,L_4$ be linear forms in two variables over $\mathbb F_p$, any two linearly independent. With coefficients in any field $K$ of characteristic $p$, set

$$
 T_L=\sum_{a,d\in\mathbb F_p} e_{L_1(a,d)}\otimes e_{L_2(a,d)}
                    \otimes e_{L_3(a,d)}\otimes e_{L_4(a,d)}.
$$

Then $\widetilde Q_K(T_L)=p$, where $\widetilde Q_K(T)=\lim_m Q_K(T^{\otimes m})^{1/m}$ and $Q_K$ is subrank under independent linear maps on the legs. In particular the claim applies to $L_i=a+(i-1)d$, the four-term arithmetic progression. All estimates used to take $p$ large are uniform in the four forms.

## 1. A discrete slice and its missing coefficients

Write $n=p-1$. The change of basis with entries $x^i$, for $x\in\mathbb F_p$ and $0\le i\le n$, is invertible by Vandermonde. The transformed entries are moments $M(i)=\sum_{a,d}\prod_jL_j(a,d)^{i_j}$, with $x^0=1$. A monomial survives summing over two independent coordinates only when both exponents are positive multiples of $n$. In particular $M(i)=0$ when $\sum i_j<2n$. Let $S=\{i\in\{0,\ldots,n\}^4:\sum i_j=2n\}$ and $\Phi=\{i\in S:M(i)\ne0\}$. We first work entirely on $\Phi$.

**Lemma.** For every leg and every fixed digit $c$, at most $O(p^{5/3})$ entries of $S$ with that digit are missing from $\Phi$.

Fix the exponent $c$ and choose a second exponent $e$. Take the other two forms as coordinates $X,Y$. After nonzero scalar rescalings the first two forms are $X+AY,X+BY$, with $A,B\ne0$ and $A\ne B$. Put $s=c+e$ and

$$
 f_k=[z^k](1+Az)^c(1+Bz)^e .
$$

If the exponent of $Y$ in the other two legs is $n-k$, their exponent of $X$ is $n-s+k$. On the slice only $X^nY^n$ survives, so this entry vanishes exactly when $f_k=0\bmod p$. The allowed $k$ range from $l=\max(0,s-n)$ to $h=\min(n,s)$. If $l=0$, then $f_l=1$. Otherwise write $1+Az=(1+Bz)+(A-B)z$. At $k=l$ all terms of index $i<l$ contain $\binom{n+l-i}{l-i}=0\bmod p$, and $l\le c$. Hence $f_l=\binom{c}{l}(A-B)^l\ne0$.

Logarithmic differentiation, or direct multiplication after clearing the two linear denominators, gives

$$
 (k+1)f_{k+1}=[Ac+Be-(A+B)k]f_k+AB(s-k+1)f_{k-1}.
$$

For $l<k<h$, the coefficient of $f_{k-1}$ is nonzero since $1\le s-k+1\le n$. This recurrence and $f_l\ne0$ exclude adjacent zeros, including at the right endpoint. If $f_k=f_{k+t}=0$, $k+t\le h$, then $t\ge2$ and $f_{k+1}\ne0$. Iterating expresses
$\big[\prod_{j=2}^{t}(k+j)\big] f_{k+t}/f_{k+1}$
as a polynomial in $e$ of degree $t-1$ with leading coefficient $B^{t-1}$, at parameter values having $f_k=0$. Indeed, start the formal recurrence at values $0,1$. Clearing denominators, the first term raises degree by one; the second multiplies the polynomial two steps back by a quantity at most linear in $e$. None of the cleared factors vanish. Thus at fixed $c,k,t$ at most $t-1$ possible digits $e$ realize the pair.

More explicitly, put $L_j(E)=Ac+BE-(A+B)j$ and let $P_0=1$, $P_1=L_{k+1}(E)$. For $v\ge2$ the cleared recurrence is
$$
P_v=L_{k+v}(E)P_{v-1}+(k+v)AB(c+E-k-v+1)P_{v-2}.
$$
At the two zero positions $P_{t-1}(e)=0$. Its leading coefficient in the indeterminate $E$ is $B^{t-1}$ and $t-1<p$. The candidate roots $e=0,\ldots,p-1$ are distinct residues.

Count consecutive gaps in the zero list for each $e$. Gaps of length at most $b$ contribute at most $p\sum_{t=2}^b(t-1)$ across all $e$. Gaps longer than $b$ contribute at most $p^2/b$, since they are disjoint within each row. Add at most $p$ for the last zero of each row. Take $b=\lfloor p^{1/3}\rfloor$. This proves the lemma with an absolute constant.

## 2. A positive continuum density with uniform marginals

Use coordinates $u_i\in I=[-1/2,1/2]$ with $\sum u_i=0$, and measure $du_1du_2du_3$, eliminating $u_4$. Eliminating any other coordinate gives the same measure. Fixing two coordinates $u,v$ leaves fiber length $1-|u+v|$. Integration in $v$ gives the one-coordinate fiber area $D(u)=3/4-u^2$.

Seek a density $w(u)=\sum_i g(u_i)$ for one smooth even function $g$. Its one-coordinate marginal is

$$
 D(u)g(u)+3\int_I (1-|u-v|)g(v)\,dv.
$$

Let $F(0)=1,\ F'(0)=0,\ (3-t^2)F''(t)=6F(t)$, and $d=F(1)+F'(1)$. Set $D(u)g(u)=F(2u)/d$. This function has second derivative $6g(u)$. The integral in the last display has second derivative $-2g(u)$ in the interior of $I$, so the marginal is affine and, by evenness, constant. Integrating $(Dg)''=6g$ gives $\int_I g=2F'(1)/(3d)$. At $u=1/2$ the marginal equals $F(1)/d+(3/2)\int_I g=1$. Consequently $w$ integrates to one and

$$
 C:=\int w^2=4\int_I g=\frac{8F'(1)}{3(F(1)+F'(1))}.
$$

For an exact bound, write $F(t)=\sum_{j\ge0} c_jt^{2j}$. The first five coefficients are $1,1,2/9,2/45,1/105$, and

$$
 \frac{c_{j+1}}{c_j}=\frac{(2j)(2j-1)+6}{3(2j+1)(2j+2)}\le\frac13\quad(j\ge1).
$$

This gives a convergent positive series on a neighborhood of $[-1,1]$. In particular $g$ has a positive minimum. We have $F(1)\ge34/15$ and $F'(1)\le142/45+9/70$, since the derivative tail from $j=4$ is at most $\frac1{105}\sum_{k\ge0}(8+2k)3^{-k}=9/70$. Substitution yields

$$
 C\le\frac{16552}{10491}<\frac{79}{50}<4^{1/3}.
$$

## 3. Repairing the marginals on the true finite support

Let $A$ be the $4p$-by-$|S|$ incidence matrix with a one for each leg and digit of a slice point. Set $G=p^{-2}AA^\mathsf T$; use $A',G'$ for $\Phi$. Each leg carries the grid $u_t=t/n-1/2$ for $0\le t\le n$. Orthogonality of potential vectors uses the usual dot product divided by $p$. The diagonal block of $G$ is multiplication by
$D_p(t)=p^{-2}\sum_{z=0}^{n}(p-|t+z-n|)$.
The cross-block matrix entries are $(p-|t+z-n|)/p^2$. Thus $D_p(t)\to D(u_t)$ uniformly. The limiting operator $\mathcal G$ on four continuous functions has diagonal $D$ and off-diagonal integral kernel $1-|u+v|$.

The null space $K_p$ of $G$ consists exactly of $f_j(t)=b_j+\lambda u_t$, with common $\lambda$ and $\sum b_j=0$. Indeed $\sum f_j(t_j)=0$ at every point of $S$. Compare two points with entries $(t+1,z)$ and $(t,z+1)$ in any two chosen legs. For any $0\le t,z<n$, the remaining two entries can be chosen with sum $2n-1-t-z$. Hence every forward difference is equal. The affine form and its constant constraint follow. The continuum null space on continuous vectors is the corresponding affine space $K$. The squared slice identity $\langle f,\mathcal G f\rangle=\int(\sum f_j(u_j))^2$ first gives the slice equation pointwise by continuity. On translating the coordinates to $[0,1]$, compare $(x+h,y)$ with $(x,y+h)$, for $0<h\le1,\ x,y\in[0,1-h]$. The remaining coordinates can always sum to $2-h-x-y$. All increments of the same length agree, and continuity gives the common affine slope.

There are $M<\infty$ and $p_1$ such that $\|f\|_\infty\le M\|Gf\|_\infty$ on $K_p^\perp$ for $p\ge p_1$. Otherwise choose increasing $p$ and sup-unit $f_p\perp K_p$ with $Gf_p\to0$ in sup norm. The off-diagonal part of $Gf_p$ has bounded, equi-Lipschitz piecewise linear interpolants, since each kernel entry changes by at most $1/p^2$ per grid step. Each component of $f_p$ is uniformly approximated by minus that off-diagonal contribution divided by $D_p$, and $D_p$ tends uniformly to a continuous strictly positive function. By compactness a subsequence of the interpolants of $f_p$ converges uniformly to a sup-unit $f$. Riemann sums give $\mathcal Gf=0$ and $f\perp K$. This contradiction proves the uniform estimate.

Section 1 gives $\|G'-G\|_{\infty\to\infty}=O(p^{-1/3})$, since each missing point containing a given leg-digit deletes at most four units from the corresponding row of $AA^\mathsf T$. Both matrices annihilate $K_p$ and preserve its orthogonal complement. The previous lower bound therefore gives invertibility of $G'$ on $K_p^\perp$ for all sufficiently large $p$, with inverse norm at most $2M$.

Let $g_p$ sample $g$ on each grid. The vector $\mathbf1-G'g_p$ tends uniformly to zero by the kernel formula, uniform Riemann sums, and the perturbation estimate. It belongs to $K_p^\perp$ since $\mathbf1\perp K_p$. Solve $G'\delta=\mathbf1-G'g_p$ there. Then $\|\delta\|_\infty=o(1)$. The weights

$$
 P_p=p^{-3}A'^\mathsf T(g_p+\delta)
$$

are positive for large $p$ and have marginals $A'P_p=p^{-1}\mathbf1$ exactly. If $c=\sum_{\Phi} P_p(x)^2$, the Gram identity gives $p^3c=p^{-1}\sum_{j,t}(g_p+\delta)_{j,t}\to4\int_I g=C$. The uniform bounds on the removed points make this convergence uniform in the choice of forms.

## 4. Induced matchings and linear subrank

The tight-hypergraph theorem of Christandl, Vrana and Zuiddam, stated directly for induced matchings by Arunachalam, Vrana and Zuiddam, applies to $\Phi$ with integer labels given by its four digits, shifting the last label by $-2n$. Let $h$ be the maximum Shannon entropy in bits on $\Phi$ with all four marginals uniform. Then $h\ge-\log_2 c$. For a collision relation $R\subseteq\Phi^2$ containing at least one off-diagonal pair, all of whose pairs share one fixed leg, let $r$ be the rational rank of its difference vectors. Let $Q$ be any joint law on $R$ with all eight coordinate marginals uniform. The theorem gives log asymptotic induced matching number at least $h-2\max_{R,Q}(H(Q)-h)/r$. [Arunachalam, Vrana and Zuiddam, Theorem 1.3](https://arxiv.org/pdf/1905.03148#page=3) · [Christandl, Vrana and Zuiddam, Theorem 1.2.4](https://arxiv.org/abs/1609.07476)

Every difference has coordinate sum zero and a common zero coordinate, so $r$ is one or two. If $r=2$, the shared uniform coordinate implies $H(Q)\le 2h-\log_2 p$ by conditional subadditivity. If $r=1$, take a primitive integer generator $\nu$ of its rational line. When $\|\nu\|_\infty\ge2$, each fiber along this direction has at most $L=(p+1)/2$ lattice points in the digit cube. Hence $H(Q)\le h+\log_2 L$. Otherwise $\nu=\pm(e_i-e_j)$ for distinct $i,j$. A pair in the relation then has its other two digits fixed. The full slice has at most

$$
 R_0=2\sum_{t=1}^{p-1}t^3+p^3=(p^4+p^2)/2
$$

ordered pairs for this choice of fixed legs. Indeed, at each fixed-pair sum the number of choices for the fixed pair and for each of the two free pairs is the same triangular fiber size. Thus $H(Q)\le\log_2 R_0$. Both rank-one bounds give $2H(Q)\le3h-\log_2 p$ as soon as

$$
 pL^2c\le1,\qquad pR_0^2c^3\le1.
$$

The limits of the two left-hand sides are $C/4$ and $C^3/4$, both strictly below one. For comparison in Shannon units, $3\log_2p-h\le\log_2(p^3c)$. Thus the limiting deficit is bounded above in the limsup sense by $\log_2(16552/10491)<2/3$. The certified separation from $2/3$ exceeds $0.0088$ bits. The marginal repair costs $o(1)$ in this bound, since its exact Gram identity gives $p^3c\to C$ uniformly. This establishes existence of a cutoff without assigning it a numerical value. The theorem now gives induced matching rate $p$ for $\Phi$.

To lift a matching on $\Phi^{\times m}$, group its matched edges by their four total leg degrees across the $m$ copies. Keep the largest class, losing a factor of at most $(mn+1)^4$. Every mixed word formed using its four vertex sets has total degree $2mn$. If its coefficient in the full transformed tensor is nonzero, each copy must have degree at least $2n$, and hence exactly $2n$. Such a word lies in $\Phi^{\times m}$ and so is a matched edge. Coordinate deletions followed by nonzero diagonal scalings thus give a unit tensor in matching characteristic. Taking $m$-th roots proves the claimed lower bound; a one-leg flattening gives the upper bound $p$.

The finite claim is for the AP forms at each of the 24 primes from 5 through 101. The rational checker and its coefficient recurrence follow. Review their identities and scope even if a runtime is unavailable.

**check_four_ap_shared_potential.py**

```python
"""Certify finite AP subrank using exact integer counts and a common leg potential.

Run without arguments for all primes from 5 through 101, or pass individual primes.
Requires SymPy. The recurrence is tested against direct sums in check_four_ap_recurrence.py.
"""
from fractions import Fraction
from itertools import combinations
import sys

from sympy import Matrix, isprime, primerange

from check_four_ap_recurrence import coefficient_row


def support(p):
    n = p - 1
    inverses = [0] + [pow(j, -1, p) for j in range(1, p)]
    # With X=x and Y=x+d the other two forms are 2Y-X and 3Y-2X.
    a, b = -inverses[2] % p, -2 * inverses[3] % p
    for c in range(p):
        for e in range(p):
            for k, value in coefficient_row(p, a, b, c, e, inverses):
                if value:
                    yield n-k, n-c-e+k, c, e


def certify(p):
    if p < 5 or not isprime(p):
        raise ValueError("expected a prime at least five")
    leg_pairs = list(combinations(range(4), 2))
    fibers = [[0] * (p*p) for _ in leg_pairs]
    digits = [[0] * p for _ in range(4)]
    for row in support(p):
        for leg, digit in enumerate(row):
            digits[leg][digit] += 1
        for counts, (i, j) in zip(fibers, leg_pairs):
            counts[row[i]*p + row[j]] += 1

    # For potential u, blocks[i]*u is the vector of unnormalized marginal
    # sums on leg i when each support point x has weight sum_j u[x_j].
    blocks = [Matrix.diag(*counts) for counts in digits]
    for counts, (i, j) in zip(fibers, leg_pairs):
        joint = Matrix(p, p, counts)
        blocks[i] += joint
        blocks[j] += joint.T
    pair_count = max(sum(size * size for size in counts) for counts in fibers)

    # The common centered linear potential sums to zero on each slice point,
    # allowing the last potential entry to be fixed at zero.
    reduced = sum(blocks, Matrix.zeros(p))[:-1, :-1].to_DM()
    rhs = Matrix([4] * (p-1)).to_DM()
    numerator, denominator = reduced.solve_den(rhs, method="rref")
    u = [int(v) for v in numerator.to_Matrix()] + [0]
    denominator = int(denominator)
    if denominator < 0:
        denominator = -denominator
        u = [-v for v in u]

    target = Matrix([denominator] * p)
    if denominator <= 0 or any(block * Matrix(u) != target for block in blocks):
        raise ArithmeticError(f"p={p}: the four marginal identities did not verify")
    norm = 0
    for row in support(p):
        weight = sum(u[t] for t in row)
        if weight < 0:
            raise ArithmeticError(f"p={p}: negative weight at {row}")
        norm += weight * weight
    if norm != 4 * denominator * sum(u):
        raise ArithmeticError(f"p={p}: collision identity did not verify")

    collision = Fraction(norm, (p * denominator)**2)
    short = p * pair_count**2 * collision**3
    long = p * ((p+1)//2)**2 * collision
    coarse = p * ((p**4+p**2)//2)**2 * collision**3
    if short > 1 or long > 1:
        raise ArithmeticError(f"p={p}: insufficient entropy certificate")
    print(f"p={p} support={sum(digits[0])} R={pair_count} "
          f"short={float(short):.9f} long={float(long):.9f} "
          f"full_slice={float(coarse):.9f} PASS", flush=True)


if __name__ == "__main__":
    for prime in map(int, sys.argv[1:] or primerange(5, 102)):
        certify(prime)
```

**check_four_ap_recurrence.py**

```python
"""Compare the 4-AP bottom-slice recurrence with the defining F_p moments."""

from argparse import ArgumentParser
from collections import Counter
from itertools import permutations, product
from math import comb, isqrt


def direct_moments(p):
    points = [tuple((a + s * d) % p for s in range(4))
              for a, d in product(range(p), repeat=2)]
    powers = [[pow(x, i, p) for i in range(p)] for x in range(p)]

    def moment(i, j, k, l):
        return sum(powers[a][i] * powers[b][j] * powers[c][k] * powers[d][l]
                   for a, b, c, d in points) % p

    bottom = {}
    for i, j, k in product(range(p), repeat=3):
        l = 2 * (p - 1) - i - j - k
        if 0 <= l < p:
            bottom[i, j, k, l] = moment(i, j, k, l)
    if p <= 7:
        for exponents in product(range(p), repeat=4):
            if sum(exponents) < 2 * (p - 1):
                assert moment(*exponents) == 0, (p, exponents, "below bottom")
    return bottom


def coefficient_row(p, a, b, c, e, inverses):
    # Coefficients of (1+a*z)^c (1+b*z)^e within the surviving index band.
    low, high = max(0, c + e - p + 1), min(p - 1, c + e)
    value = comb(c, low) * pow(a - b, low, p) % p
    assert value, (p, a, b, c, e, low, "lower endpoint")
    previous = 0  # At low>0 its multiplier is 0 mod p; at low=0 it is f[-1].
    for k in range(low, high + 1):
        yield k, value
        if k < high:
            linear = a*c + b*e - (a + b)*k
            back = a*b*(c + e - k + 1)
            previous, value = value, (linear*value + back*previous)*inverses[k+1] % p


def continuant(p, a, b, c, e, k, gap):
    # (k+2)...(k+gap) f[k+gap]/f[k+1], under the condition f[k]=0.
    previous, current = 0, 1
    for j in range(1, gap):
        i = k + j
        linear = a*c + b*e - (a + b)*i
        back = i*a*b*(c + e - i + 1)
        previous, current = current, (linear*current + back*previous) % p
    return current


def check_prime(p):
    if p < 5 or any(p % i == 0 for i in range(2, isqrt(p) + 1)):
        raise ValueError(f"expected a prime at least 5, got {p}")
    bottom = direct_moments(p)
    inverses = [0] + [pow(i, -1, p) for i in range(1, p)]
    holes = Counter()
    for exponents, value in bottom.items():
        if value == 0:
            holes.update(enumerate(exponents))

    compared = 0
    for x, y, u, v in permutations(range(4)):
        # L_s = ((y-s)X + (s-x)Y)/(y-x), with X=L_x, Y=L_y.
        beta_u = (u - x) * inverses[(y - x) % p] % p
        beta_v = (v - x) * inverses[(y - x) % p] % p
        a = (y - u) * inverses[(u - x) % p] % p
        b = (y - v) * inverses[(v - x) % p] % p
        assert a and b and a != b
        for c in range(p):
            witnesses = Counter()
            for e in range(p):
                scale = pow(beta_u, c, p) * pow(beta_v, e, p)
                indices = [0] * 4
                indices[u], indices[v] = c, e
                zeros = []
                for k, value in coefficient_row(p, a, b, c, e, inverses):
                    indices[x], indices[y] = p - 1 - k, p - 1 - (c + e - k)
                    assert scale*value % p == bottom[tuple(indices)], (p, x, y, u, v, indices)
                    compared += 1
                    if value == 0:
                        for earlier in zeros:
                            gap = k - earlier
                            assert gap > 1
                            assert continuant(p, a, b, c, e, earlier, gap) == 0
                            witnesses[earlier, gap] += 1
                        zeros.append(k)
            assert all(count <= gap-1 for (_, gap), count in witnesses.items())
    assert compared == 24 * len(bottom)
    total_holes = sum(value == 0 for value in bottom.values())
    maximums = [max(holes[i, c] for c in range(p)) for i in range(4)]
    print(f"p={p}: {compared} exact comparisons, {total_holes}/{len(bottom)} bottom "
          f"entries vanish, maximum holes per fixed digit by leg {maximums}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("primes", type=int, nargs="*", default=[5, 7, 11, 13, 17, 19])
    for prime in parser.parse_args().primes:
        check_prime(prime)
```

## Appendix D. Arithmetic verifier for the four new laws

The following standard-library verifier takes the potentials as input data. Check the exact bounds and majorization argument independently of the advertised decimals.

```python
"""Exact certificates for the four rational fourth-coordinate checkpoints.

Run with Python 3 from the repository root. Only the displayed lower endpoints
and the integer potentials are inputs. The upper endpoints are one unit higher
in the ninth decimal place. The search that found the potentials is unnecessary.
"""

from fractions import Fraction as F
from itertools import accumulate


# Integer potential (its scale cancels), lower base, lower entropy margin in bits.
ROWS = (
    ((10, 10, 8, 7, 6, 7, 10), "6.149096432", "0.179140321"),
    ((100, 99, 85, 71, 63, 66, 100), "6.156189823", "0.178481688"),
    ((100, 106, 96, 82, 69, 58, 50, 46, 47, 56, 100),
     "9.533596877", "0.199906533"),
    ((100, 109, 101, 87, 74, 62, 53, 46, 42, 40, 42, 53, 100),
     "11.219814720", "0.205804468"),
)

# Trial t for Gamma_{p,4} and a convenient rigorous upper bound on the norm base.
NORM_TRIALS = {7: ("0.65", "6.025"), 11: ("0.75", "9.301"), 13: ("0.78", "10.936")}
UNIT = F(1, 10**9)


def reduced_log(x):
    """Enclose ln(x) for 1 <= x <= 2 by summing the atanh series."""
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    power = z
    low = F(0)
    for odd in range(1, 40, 2):
        low += 2 * power / odd
        power *= z**2
    high = low + 2 * power / (41 * (1 - z**2))
    # Keep intermediate denominators small, rounding outwards exactly.
    scale = 10**18
    return F(low * scale // 1, scale), F(-(-high * scale // 1), scale)


LN2_LOW, LN2_HIGH = reduced_log(F(2))


def log_bounds(x):
    """Enclose ln(x) for a positive rational x >= 1."""
    assert x >= 1
    exponent = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 2**exponent:
        exponent -= 1
    low, high = reduced_log(x / 2**exponent)
    return low + exponent * LN2_LOW, high + exponent * LN2_HIGH


def entropy_bounds(masses):
    """Natural-log entropy of an integer histogram."""
    total = sum(masses)
    low = high = F(0)
    for mass in masses:
        if mass:
            probability = F(mass, total)
            left, right = log_bounds(1 / probability)
            low += probability * left
            high += probability * right
    return low, high


def digit_masses(phi):
    p = len(phi)
    nu = [0] * p
    eta = [0] * p
    inv_two = pow(2, -1, p)
    for a in range(p):
        for c in range(p - a):
            b = p - 1 - a - c
            weight = phi[a] * phi[b] * phi[c]
            nu[a] += weight
            eta[((3 * (c + 1) - a) * inv_two) % p] += weight
    assert sum(nu) == sum(eta)
    assert 3 * sum(i * w for i, w in enumerate(nu)) == (p - 1) * sum(nu)
    return nu, eta


def nine_places(value):
    scaled = value / UNIT
    assert scaled.denominator == 1
    whole, fraction = divmod(int(scaled), 10**9)
    return f"{whole}.{fraction:09d}"


def check(phi, base_text, margin_text):
    p = len(phi)
    nu, eta = digit_masses(phi)
    # Strict majorization by nu is a separate, integer-only entropy-order proof.
    nu_sums = list(accumulate(sorted(nu, reverse=True)))
    eta_sums = list(accumulate(sorted(eta, reverse=True)))
    assert all(n > e for n, e in zip(nu_sums[:-1], eta_sums[:-1]))

    nu_low, nu_high = entropy_bounds(nu)
    eta_low, eta_high = entropy_bounds(eta)
    base, margin = F(base_text), F(margin_text)
    assert log_bounds(base)[1] < nu_low <= nu_high < log_bounds(base + UNIT)[0]
    assert margin * LN2_HIGH < eta_low - nu_high
    assert eta_high - nu_low < (margin + UNIT) * LN2_LOW

    t, norm_upper = map(F, NORM_TRIALS[p])
    z = sum(t**i for i in range(p))
    # Raising sqrt(p * Z(t) * t^(-(p-1)/4)) to the eighth clears the root.
    assert (p * z)**4 < norm_upper**8 * t**(p - 1)
    assert norm_upper < base
    print(f"p={p}: base in ({base_text}, {nine_places(base + UNIT)}), "
          f"margin in ({margin_text}, {nine_places(margin + UNIT)}) bits, "
          f"norm base < {NORM_TRIALS[p][1]}; strict majorization passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("This certificate uses assertions. Run Python without -O.")
    for row in ROWS:
        check(*row)
```

Please return separate verdicts and, where needed, corrections on the applicable prime, field, and model of restriction.
