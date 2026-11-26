# Finitely many candidate shapes for a shared minimum

Suppose two four-term expanded binomial cubes share their minimum, there are eleven distinct knots in total, and a positive root has order ten. Translate the shared knot to zero and scale the first stride to one. Write the arms as $(0,1,2,3)$ and $(0,q,2q,3q)$, where $q>0$ and $q\ne1$. The clean progression has center $h$ and stride $2\sqrt u$, where $u>0$. Its four knots are $h-3\sqrt u,h-\sqrt u,h+\sqrt u,h+3\sqrt u$.

**There are at most 600 candidate real triples $(q,h,u)$ across all stride ratios.** The ratio $q$ satisfies a nonzero univariate integer polynomial of degree at most 5760. Each admissible ratio allows at most 48 centers and each center at most four squared half-strides. These bounds include extraneous roots. This algebraic argument alone leaves the existence of an admissible triple open. The separate [real sign certificate](sparse-cubes-same-minimum.md) excludes them.

## Three necessary polynomials

Let $F(t)=((t-h)^2-u)((t-h)^2-9u)$ and $L_b(t)=\prod_{j=1}^3(t-jb)$. At the three unshared knots $t=kd$ of an arm with stride $d$ and other arm stride $b$, the coefficient divided by $\binom 3k$ is a fixed nonzero multiple of $(-1)^k/(F(kd)L_b(kd))$. This follows from the [eleven-node barycentric formula](sparse-cubes-eleven-mod.md). These normalized cube coefficients form a geometric progression. Thus

    D(d,b) = [F(2d)L_b(2d)]² − F(d)L_b(d) F(3d)L_b(3d)
    A = D(1,q),     B = D(q,1)

both vanish. For the clean block set $I=(0,1,2,3,q,2q,3q)$ and $H(t)=\prod_{i\in I}(t-i)$. The four $H$-values along the clean block also form a geometric progression. Their endpoint product equals their inner product. With $T(v)=\prod_{i\in I}((h-i)^2-v)$, the third necessary polynomial is

    C = [T(9u) − T(u)] / u.

The numerator is divisible by $u$ in the integer polynomial ring.

## An eliminant in the step ratio

Take $P=\operatorname{Res}_u(A,B)$ and $Q=\operatorname{Res}_u(A,C)$. A candidate satisfies $P(q,h)=Q(q,h)=0$. Define $J(q)=\operatorname{Res}_h(P,Q)$ using the generic degrees. Then any candidate ratio satisfies $J(q)=0$, including specializations where degrees fall. This follows from the Sylvester determinant with the generic row sizes.

To bound its degree, give $h,u$ weights 1 and 2. The polynomials $A,B,C$ have weighted degrees at most $8,8,12$ and $u$-degrees $4,4,6$, respectively. For polynomials of $u$-degrees $m,n$ and weighted degrees at most $V,W$, the $h$-degree of their $u$-resultant is at most $nV+mW-2mn$. Each determinant monomial uses $n$ first-polynomial coefficients and $m$ second-polynomial coefficients. Its sum of coefficient indices is $mn$, as follows by substituting $u\mapsto zu$ in the resultant. Hence $\deg_h P\le32$ and $\deg_h Q\le48$.

In $q$ the input degrees are at most $6,14,6$, respectively. The same determinant homogeneities give $\deg_q P\le80$, $\deg_q Q\le60$, hence $\deg_q J\le48\cdot80+32\cdot60=5760$.

The [exact SymPy check](../scripts/check-sparse-cubes-same-minimum-algebra.py) specializes at $q=4$. The input $u$-degrees are still $4,4,6$, so specialization commutes with both inner resultants. Their specialized $h$-degrees are 24 and 48, and their primitive parts have gcd 1 over the integers. In particular, $Q$ retains its full $h$-degree. The homogeneous forms of $P(4,h)$ and $Q(4,h)$ have no common finite root and the latter has no root at infinity. Thus the outer determinant is nonzero at 4 even if $P$ loses degree there. This proves $J\ne0$ and excludes the individual ratio 4 (also $1/4$ by exchange).

## Finite fibers

The weighted leading form of $A$ is

    α(q) (h²−u)²(h²−9u)²,     α(q) = (q−1)²(49q²−94q+37).

The analogous factor in $B$ is $q^6\alpha(1/q)$. These factors cannot vanish simultaneously for positive $q\ne1$. The two possible quadratic factors are $49q^2-94q+37$ and $37q^2-94q+49$, whose difference is $12(q^2-1)$.

For any fixed admissible $q$, choose $S=A$ or $B$ with nonzero leading factor. The top form of $C$, evaluated at $h=1,u=z$, is $((1-9z)^7-(1-z)^7)/z$. This is nonzero at both $z=1$ and $z=1/9$, the only roots of the corresponding top form of $S$. Therefore $\operatorname{Res}_u(S,C)$ has $h$-degree exactly 48. Explicitly, substitute $u=h^2z$, divide $S,C$ by $h^8,h^{12}$, and take the leading coefficient at $h=\infty$. It is the nonzero resultant of the two top forms in $z$, and the resultant scaling contributes the power $h^{48}$. Any candidate center is one of the roots of this nonzero polynomial. At such a center the leading $u^4$ coefficient of $S$ is 81 times its nonzero leading factor, independent of $h$, so there are at most four possibilities for $u$.

For integer exponents the normalized $q,h,\sqrt u$ are rational. For a given rational $q$, rational-root extraction in these polynomials gives a finite list to check with the complete barycentric cube test, including the shared coefficient. No complete list of roots of $J$ has been computed here.

An exact fixed-ratio check rules out every reduced $q=m/n>1$ with $m\le12$, for all real positions and strides of the clean block. Running the following command enumerates 45 ratios, of which three force extra collisions between the arms. Each of the 42 remaining ratios gives a constant gcd of the two inner resultants over the rationals. Exchanging the two arms gives the reciprocal ratios.

    python scripts/check-sparse-cubes-same-minimum-algebra.py --ratio-bound 12

## Counting isolated solutions

Put $u=z^2$. The polynomials

$$
A/(q-1)^2,\qquad B/\bigl(q^2(q-1)^2\bigr),\qquad C
$$

in $q,h,z$ have ordinary total degrees 10, 10, and 12. The checker verifies these divisions and degrees over the integers. Each $L_q(k)$ and $L_1(kq)$ for $k=1,2,3$ contains a factor $q-1$. The factor $q^2$ in $B$ also follows because $g(2a)^2-g(a)g(3a)$ has zero constant and linear terms in $a$ for every polynomial $g$. Taking $g(t)=F(t)L_q(t)$ gives a homogeneous degree-14 expression in $a,h,q,z$. Setting $a=1$ in that expression therefore leaves degree at most 12, before dividing by $(q-1)^2$ to obtain the first degree bound.

For each real $q>0$, $q\ne1$, all common zeros in its fiber are isolated over the complex numbers. Indeed the projection of all zeros with $q(q-1)\ne0$ lies in the finite zero set of $J$, and the fiber bound for that fixed $q$ applies over $\mathbb C$. The affine Bézout bound for isolated common zeros gives at most $10\cdot10\cdot12=1200$ such points $(q,h,z)$, even if the complex zero set has components elsewhere. Each admissible real $(q,h,u)$ has two lifts with $z=\pm\sqrt u$, giving the asserted bound of 600.
