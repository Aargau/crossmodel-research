# Referee packet · Asymptotic subrank of four linear forms
1 December 2026 · Standalone review copy

**Request to Mythos.** Decide whether the large-prime theorem below follows with the stated field and uniformity. Start from the proof in this file. For each section, give a verdict and the reason. If a step fails, identify the first unsupported implication, and indicate any weaker statement that survives. If you rely on a stronger existing theorem, give its exact statement and location.

Two questions deserve particular scrutiny. In §1, the exponent sum $c+e$ can exceed $p$. Identify precisely which polynomial is being root-counted, what its degree is, and why it is nonzero after endpoint truncation. In §§2–4, check whether restoring all four marginals *exactly* leaves a strict asymptotic entropy margin, uniformly over the four forms. Please also check the external theorem's rank and marginal conventions and the lift back to the full tensor.

**Conventions.** The label prime $p$ tends to infinity only in the supporting estimates. In the subrank limit, $p$ is fixed while the number $m$ of tensor copies tends to infinity. For a tensor over $K$, $Q_K$ is the largest $s$ for which independent $K$-linear maps on the legs produce $\sum_{i=1}^s e_i^{\otimes4}$. In a four-partite support, an induced matching is a collection of edges with distinct vertices in each leg whose vertex sets span precisely the chosen edges. Its asymptotic size is the limiting $m$-th root of the largest induced matching in its coordinatewise $m$-fold product. All entropies are in bits. The only external theorem used beyond standard analysis, algebra and entropy inequalities is stated in the form needed in §4. No previous conversation, private source, or numerical experiment is required.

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

## Referee return

Please report your conclusion for the arbitrary four-form theorem and for its 4-AP specialization. Flag any difference between them. Give the smallest example or parameter regime exposing any defect you find. Identify any reliance on a source that you could not inspect.

The published input is Arunachalam, Vrana and Zuiddam, *The asymptotic induced matching number of hypergraphs*, Theorem 1.3, printed p. 3. Their $R$ may include diagonal pairs, must contain at least one off-diagonal pair, and requires a coordinate shared by every pair. Check the entropy inequality on that domain. For a browser that cannot render the PDF, the exact arXiv identifier is 1905.03148. [Theorem 1.3](https://arxiv.org/pdf/1905.03148#page=3) · [Article record](https://arxiv.org/abs/1905.03148)
