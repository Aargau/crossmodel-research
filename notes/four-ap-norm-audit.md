# Four-colored progression matchings from quadratic norms

Referee reconstruction, 1 December 2026. The construction and claimed rate were proposed by Claude Mythos 5.2. The proof below makes the losses explicit and gives an independent check of the rate. The companion comparison proves a stronger lower bound at the prime five.

## Statement

For a prime $p\ge5$, let $M_p(m)$ be the largest number of rows $(x_{i,0},\ldots,x_{i,3})$ in $\mathbb F_p^m$ such that each row is an arithmetic progression, the entries in each individual column are distinct, and a progression formed by picking one entry from each column always uses just one row. Its exponential growth rate exists by Cartesian products and the bound $M_p(m)\le p^m$. Write

$
\Gamma_{p,k}=\min_{0<t\le1}(1+t+\cdots+t^{p-1})t^{-(p-1)/k}.
$

**Theorem.** For each fixed prime $p\ge5$,
$
M_p(m)\ \ge\ (\sqrt{p\Gamma_{p,4}})^m\exp(-O_p(\sqrt m)).
$

More explicitly, if $q=p^h$ and a four-colored sum-free family of size $s$ is available in the additive group of $\mathbb F_q$, then
$
M_p(2h)\ \ge\ \frac{(q-1)^2(q+1)}{6q^2}\,s .
$
The finite inequality is a transfer from any such family. Its proof requires no hypothesis about how the input family was constructed.

## 1. Prescribe the four norm values

Lovász and Sauermann give a family in $(\mathbb Z/p\mathbb Z)^h$ of size $s\ge\Gamma_{p,4}^{h-O_p(\sqrt h)}$. For an input with rows $(y_{i,0},\ldots,y_{i,3})$, the equation $\sum_{j=0}^3y_{i_j,j}=0$ holds exactly when all four row indices agree. Each column is injective, since a repeated entry could be substituted into an existing solution. Use an additive isomorphism with $\mathbb F_q$. Divide the four columns by $1,-3,3,-1$, respectively. Now the only solutions to $u_0-3u_1+3u_2-u_3=0$ are the original rows. Each row is the evaluation at $0,1,2,3$ of a unique polynomial $\alpha+\beta j+\gamma j^2$. The coefficients $3$ and $2$ are invertible under the prime assumption. [Lovász and Sauermann, Theorem 1.3, p. 2](https://arxiv.org/pdf/1804.08837#page=2)

Add the evaluations of the **same** uniformly random quadratic with three independent uniform coefficients to all rows. This translates each column bijectively, preserves the single equation, and makes the coefficient triple of each individual row uniform in $\mathbb F_q^3$. Keep the rows with $\alpha\ne0$ and nonsquare discriminant $\Delta=\beta^2-4\alpha\gamma$. Here nonsquare excludes zero. For fixed $\alpha\ne0$ and $\beta$, $\Delta$ is uniform as $\gamma$ varies. Thus each row survives with probability $(q-1)^2/(2q^2)$. Linearity of expectation gives one shift retaining at least this fraction.

## 2. Lift one row, and eliminate the conjugate solutions

Set $E=\mathbb F_{q^2}$. Write $\bar z=z^q$, $\operatorname{Tr}(z)=z+\bar z$, and $N(z)=z\bar z$. For each retained row, choose either root $z$ of
$
Z^2-(\beta/\alpha)Z+\gamma/\alpha=0.
$
Its discriminant is $\Delta/\alpha^2$, so the two roots are distinct elements $z,\bar z\in E\setminus\mathbb F_q$. For every $x$ in the shell $N(x)=\alpha$ the row $(x(1+jz))_{j=0}^3$ is an arithmetic progression, and its four norms are $\alpha+\beta j+\gamma j^2$. The shell has $q+1$ points since $N:E^\times\to\mathbb F_q^\times$ is surjective with kernel of order $q+1$. Each $1+jz$ is nonzero, so every column within this orientation is injective.

Conversely, for a progression $x+jd$ with those norms one has $N(x)=\alpha\ne0$. Comparing coefficients of $N(x+jd)=\alpha[1+j\operatorname{Tr}(d/x)+j^2N(d/x)]$ shows that $d/x$ must be $z$ or $\bar z$. This uses equality of two polynomials of degree at most two at three distinct points. These are exactly the two possible orientations.

Let $v=(1+\bar z)/(1+z)$. It has norm one and $v\ne1$. On the shell join $x$ to $vx$ by an undirected edge. This graph has maximum degree two. A greedy independent set $I$ has size at least $(q+1)/3$, since choosing a vertex deletes at most three vertices. Use just the rows $(x(1+jz))_{j=0}^3$ with $x\in I$. A conjugate-orientation edge starting at $x\in I$ would have second entry $x(1+\bar z)=(vx)(1+z)$, forcing $vx\in I$. The independent-set choice excludes it.

## 3. The union is an induced matching

Take any progression across the four selected columns. Its norms satisfy the single finite-difference equation because the norm of an affine-linear function of $j$ is quadratic. The base family forces all four norms to come from the same row index. Distinct base rows have disjoint norm shells in each fixed column. Section 2 therefore applies within that one row, forces the chosen orientation, and determines the whole progression from its first vertex. This proves both injectivity and the absence of extra progressions after taking the union.

Multiplying the retained number of base rows by $(q+1)/3$ gives the finite inequality. Substituting the Lovász–Sauermann bound proves the claimed asymptotic formula as a lower bound, first for $m=2h$. Appending a zero coordinate to all four columns handles odd dimensions, absorbing a constant depending on $p$.

Every faithful weighting of the four-progression relation restricts on the four selected vertex sets to a diagonal with $M_p(m)$ nonzero entries when a maximum matching is used. Partition rank is monotone under restriction and equals the number of entries of such a diagonal over any coefficient field. Thus each matching bound in this note and the companion note is also a lower bound for the minimum faithful partition rank. For tensors prescribed only on pairwise distinct inputs in dimension $m+1$, tag column $j$ by the additional coordinate $j$. All four tagged inputs are distinct and their tags form an AP, so the same diagonal restriction works and the exponential lower rate $\sqrt{p\Gamma_{p,4}}$ holds for every prime $p\ge5$. Karingula and Lovett use this tag restriction for slice rank in their proof of Corollary 4. [Karingula and Lovett, §1.3](https://arxiv.org/html/2609.27044v1#S1.SS3)

## The exponent at five and the finite checks

For $p=5$, the objective for $\Gamma_{5,4}$ is $t^{-1}+1+t+t^2+t^3$. Its unique positive critical point solves $3t^4+2t^3+t^2-1=0$. Exact rational bisection and outward rounding give
$
4.378605513761 < \sqrt{5\Gamma_{5,4}} < 4.378605513762 .
$
The three-decimal value $4.379$ rounds upward. The rigorous expression for the asymptotic lower bound is $\sqrt{5\Gamma_{5,4}}$.

Run the standard-library checker from the repository root.

    python scripts/check_four_ap_norm.py

It constructs four examples, enumerates progressions and tests equality of the surviving edge set with the intended rows. At $p=5,h=2$ it exhausts all $625^2=390625$ progressions over $\mathbb F_{625}$. Each of the 7200 admissible norm profiles has 52 lifts before pruning. The four base rows in that test produce 46 retained rows and exactly 46 progressions on the four resulting vertex sets. At $(p,h)=(5,1),(7,1),(11,1)$ the retained matchings have sizes 5, 8 and 11. Finite enumeration checks the implementation and field arithmetic. The rate follows from the proof.

## Prior-art check at five

**Finding.** The search found no source explicitly stating this numerical four-color rate over $\mathbb F_5^m$, or the quadratic norm transfer above. A separate GPT Astra derivation using previously published three-color methods and an added fourth-coordinate collision estimate gives the stronger bound $\Gamma_{5,3}=4.4615777657\ldots$ for the same four-color object. Claude Mythos 5.2 accepted the stronger prime-five proof in private review on 1 December 2026. The norm transfer still gives a lower bound for every prime $p\ge5$ from any four-colored sum-free input. The literature search leaves publication priority open. [Proof of the comparison](four-ap-three-color-comparison.md)

The primary-source search on 1 December 2026 covered four-colored AP matchings, tricolored sum-free families with prescribed or distinct completions, induced matchings of arithmetic-progression hypergraphs and tensors, additive matchings and arithmetic removal for systems, Latin transversals, and ordinary progression-free lower bounds that would also give four-colored rows. The following comparisons record what the closest sources prove.

| Source | Comparison |
| --- | --- |
| [Kleinberg–Sawin–Speyer, §4, especially Lemmas 9–12](https://arxiv.org/pdf/1607.00047#page=5) | Hashing and isolation of three-colored sum-free triples. A triple in AP coordinates has a unique fourth completion, but different triples may have the same completion. Controlling these collisions is the added argument in the companion proof. |
| [Lovász–Sauermann, Theorem 1.3](https://arxiv.org/pdf/1804.08837#page=2) | A matching for one equation in four variables. Used for the norm profiles above. The original four progression entries must satisfy two equations. |
| [Mimura–Tokushige, Definition 4.2](https://arxiv.org/pdf/1909.10509#page=13) | Their term *multicolored $T$-free set* describes exactly this matching for a system $T$. Corollary C gives an upper bound under an additional parameter condition. |
| [Führer–Taranchuk, equation (6) and Corollary 6.1](https://arxiv.org/pdf/2403.18611#page=7) | Uses extension-field norms along affine lines, a direct antecedent of the norm identity. Their one-set four-progression construction at $p=5$ gives the base $5^{5/6}$ by products. The four-colored profile lift above also uses a sum-free family and removes conjugate orientations. [Corollary 6.1](https://arxiv.org/pdf/2403.18611#page=14) |
| [Lin–Wolf, *On subsets of finite vector spaces containing no k-term progressions*](https://www.sciencedirect.com/science/article/pii/S0195669809002455) | A one-set construction, which supplies four-colored constant rows. Its prime-five four-term base $15749^{1/8}$ is smaller. [Wolf's numerical specialization](https://www.ricam.oeaw.ac.at/specsem/specsem2013/workshop4/slides/wolf.pdf#page=77) |
| [Fox–Lovász–Sauermann, arithmetic k-cycle removal](https://arxiv.org/pdf/1709.04440#page=2) and [Král’, Serra and Vena, removal for systems](https://arxiv.org/abs/0809.1846) | The first treats additive cycles satisfying one sum equation. The latter provides qualitative removal for linear systems. Neither statement gives this four-progression construction. |
| [Arunachalam–Vrana–Zuiddam, Theorem 1.3](https://arxiv.org/pdf/1905.03148#page=3) | Their higher-order theorem needs a tight support. On the full original AP relation uniform $(a,d)$ gives pairwise independent leg values, so the variance of a sum of separate real digit labels is the sum of their variances. An identically zero sum would make all labels constant. Applying the theorem to a different support requires an additional reduction. |

The inquiry concerns induced matchings under coordinate selection in the original four AP slots. Lower bounds for linear subrank after arbitrary changes of basis, and Latin transversals allowing additional mixed solutions, answer different questions. This is a bounded literature check. Analytically deriving a stronger consequence of an existing proof does not establish when others first knew it.
