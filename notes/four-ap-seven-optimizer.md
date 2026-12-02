# The sharp three-color benchmark extends to four colors at seven

Let \(M_7(n)\) be the largest number of four-term AP rows in
\(\mathbb F_7^n\) such that each column is injective and each AP formed by
selecting one entry from each column uses a single row. Products give the
limit \(L_7=\lim_n M_7(n)^{1/n}\). We prove

\[
L_7\ \ge\ \Gamma_{7,3}
=\min_{0<t\le 1}\frac{1+t+\cdots+t^6}{t^2}
\ \simeq\ 6.156205.
\]

This is a lower bound for the unrestricted four-color rate. The matching
theorem used here is the endpoint-hash construction in [§§1–2 of the
four-color referee packet](../packets/four-ap-carbon-full-review.md).
Precisely, on \(S=\{(a,b,c)\in\mathbb Z_{\ge0}^3:a+b+c=6\}\) take a positive
rational potential \(\phi\) and put \(P(a,b,c)\propto\phi_a\phi_b\phi_c\).
Write \(\nu\) for its common digit marginal and \(\eta\) for its image under
\(D=(3(c+1)-a)/2\bmod 7\). The construction gives \(L_7\ge 2^{H(\nu)}\)
when \(H(\eta)\ge H(\nu)\). Entropies \(H\) are in bits throughout.
The argument below establishes that hypothesis up to the endpoint.

## 1. An exactly feasible law for the geometric marginal

Put \(Z(t)=\sum_{j=0}^6 t^j\). Choose \(\theta\) solving
\(\sum_{j=0}^6(j-2)\theta^j=0\). The mean \(tZ'(t)/Z(t)\) increases strictly
from 0 to 3 on \((0,1]\), since its derivative with respect to \(\log t\)
is the variance of the digit. Thus \(\theta\) uniquely minimizes \(Z(t)/t^2\).
The law \(v_j=\theta^j/Z(\theta)\) has mean 2 and satisfies
\(2^{H(v)}=Z(\theta)/\theta^2\).

As reference use the product law \(P_0\) with potential
\((100,99,85,71,63,66,100)\). In the order
\((006,015,024,114,033,123,222)\), its seven permutation-orbit masses are

\[
m^0=(3000000,3920400,3213000,1852389,1512300,3584790,614125)/17697004.
\]

Let \(d_j=v_j-\nu^0_j\), where \(\nu^0\) is the common marginal of \(P_0\).
Define \(Q\) by distributing the following adjusted masses uniformly within
each orbit. The second column gives twice the increment to \(m^0\).

| Orbit | Twice the mass increment |
|---|---|
| 006 | \(6d_6\) |
| 015 | \(6d_5\) |
| 024 | \(-3d_1+6d_4+3d_5\) |
| 114 | \(3d_1-3d_5\) |
| 033 | \(3d_3\) |
| 123 | \(0\) |
| 222 | \(-3d_3-6d_4-6d_5-6d_6\) |

The increments sum to zero. The contribution of an orbit to a digit marginal
is its mass times the multiplicity of that digit divided by 3. This gives
exactly the desired corrections at digits \(1,3,4,5,6\). Digits 0 and 2
then follow from total mass 1 and mean 2. Hence all three marginals of \(Q\)
are exactly \(v\).

Two rational inequalities complete the estimate. Every adjusted orbit mass is
greater than \(3/100\), and

\[
\chi^2(Q,P_0)
=\sum_{i=1}^7\frac{(m_i-m_i^0)^2}{m_i^0}
<\frac1{50000}.
\]

For a reproducible enclosure, use \(\ell=767806779692/10^{12}\) and
\(u=767806779693/10^{12}\). Substitution in the defining polynomial gives
opposite signs, so \(v_j\) lies between \(\ell^j/Z(u)\) and \(u^j/Z(\ell)\).
Substitution of these rational intervals into the table proves both bounds.
The [standard-library checker](../scripts/check_four_ap_seven_optimizer.py)
performs these comparisons and verifies the marginal inverse. Every pass
condition uses integer or rational arithmetic.

## 2. Controlling the entropy-maximizing joint law

Let \(P_*\) maximize joint entropy on \(S\) among *all* laws with each
marginal \(v\). Existence follows from compactness and the feasible law \(Q\).
Strict concavity gives uniqueness, so \(P_*\) is invariant under coordinate
permutations. It is positive on every triple, as moving a small distance
toward the strictly feasible \(Q\) would otherwise increase entropy by an
order \(t\log(1/t)\) term at the zero entries against an \(O(t)\) change on
the positive entries.

Because \(\log P_0\) is a constant plus a sum of three single-digit
functions, its expectation is fixed over this feasible set. Thus \(P_*\)
minimizes \(D_{\rm KL}(P\Vert P_0)\) there. Measuring this divergence in
natural logarithms, Pinsker's inequality and \(\log x\le x-1\) give

\[
2\,\mathrm{TV}(P_*,P_0)^2
\le D_{\rm KL}(P_*\Vert P_0)
\le D_{\rm KL}(Q\Vert P_0)
\le \chi^2(Q,P_0)<1/50000.
\]

In particular \(\mathrm{TV}(P_*,P_0)<1/300\), with TV denoting half the
\(\ell^1\) distance.

The reference marginal numerators in increasing digit order, with common
denominator \(17697004\), are

\[
\begin{aligned}
\nu^0 &: (4881900,3736656,2880055,2203130,1688463,1306800,1000000),\\
\eta^0 &: (2735688,2310463,2848330,2321865,2321865,2848330,2310463).
\end{aligned}
\]

Write \(s_k(\mu)\) for the sum of the largest \(k\) coordinates. Enumeration
gives \(\min_{1\le k\le6}(s_k(\nu^0)-s_k(\eta^0))
=1310463/17697004>7/100\).
Each \(s_k\) is 1-Lipschitz in TV because it is the largest probability of
a \(k\)-element subset. Each of the two images contracts TV. Thus, for
\(\eta_* = D_\#P_*\), every proper prefix difference
\(s_k(v)-s_k(\eta_*)\) exceeds \(7/100-2/300>0\).
Strict Schur concavity of entropy gives \(H(\eta_*)>H(v)\).

## 3. Returning to rational product laws

Positivity of \(P_*\) allows differentiation along the kernel of the
three-marginal map. The objective gradient is orthogonal to that kernel, so
\(\log P_*(a,b,c)\) is a sum of three single-digit functions and a constant.
Permutation symmetry lets us average this equality over all six permutations.
Exponentiation yields \(P_*(a,b,c)\propto\phi_a\phi_b\phi_c\) for one
strictly positive real potential \(\phi\).

Approximate its seven entries by positive rationals. The normalized product
laws and their two marginals converge to \(P_*,v,\eta_*\), respectively.
The strict entropy inequality persists for all sufficiently close
approximants by continuity. Each such *fixed rational* law gives
\(L_7\ge2^{H(\nu)}\) by the endpoint-hash construction. Passing to the
limit in these lower bounds gives \(L_7\ge2^{H(v)}=\Gamma_{7,3}\).

Run the exact certificate from the repository root with

~~~console
python scripts/check_four_ap_seven_optimizer.py
~~~

A fresh Mythos 5.2 reader independently solved the one-dimensional family
of symmetric laws with the target marginal. Its rational bounds give a
fourth-coordinate entropy surplus exceeding 0.15 bits. The reader supplied
the code and a separate local run passed its exact assertions. The
[independent proof and replay](../reviews/december-mythos-seven.md)
use this alternative to the relative-entropy argument above.
