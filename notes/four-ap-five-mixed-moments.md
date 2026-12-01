# Four-colored four-term progression matchings in dimension five have at most 1,755 rows

Let \(G=\mathbb F_5^5\), \(N=|G|=3125\). Consider \(r\) rows of the form \((a,a+d,a+2d,a+3d)\), allowing \(d=0\). Each of the four columns is injective, and the selected column sets \(A_0,\ldots,A_3\) span exactly the designated rows. Write \(M_5(5)\) for the maximum possible \(r\).

**Theorem.** \(M_5(5)\le1755\). In particular, the 1,768 rows needed to beat \(\Gamma_{5,3}^5\) cannot occur in dimension five.

Deleting whole rows preserves all the conditions. It suffices to rule out exactly \(r=1756\). We use a scalar restriction in which two distinct column occupancies are conditionally independent. Test functions of one occupancy can therefore be multiplied by the centered occupancy of another without changing the expected certificate value.

## An exact scalar inequality

For four arbitrary subsets \(B_j\subseteq\mathbb F_5\), let
\[
E=\#\{(b,h)\in\mathbb F_5^2:b+jh\in B_j\text{ for }j=0,1,2,3\}.
\]
Include \(h=0\). Index the column sizes in the order \(c=(0,1,3,2)\), writing \(k_i=|B_{c_i}|\) for \(i\in\mathbb Z/4\mathbb Z\). Put \(S=\sum_i k_i\) and \(U=\sum_i k_i(k_i-1)\). Define the three integer functions \(w_s(k)\) by the table.

| \(s\) | \(k=0\) | \(1\) | \(2\) | \(3\) | \(4\) | \(5\) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 118 | 71 | 116 | 147 | 431 | 0 |
| 2 | −33 | −6 | −40 | 109 | 415 | 0 |
| 3 | −110 | −50 | 0 | 136 | 385 | 0 |

The finite inequality used in the proof is
\[
625(700E-101S+33U)-
\sum_{s=1}^3\sum_{i=0}^3w_s(k_i)(625k_{i+s}-1756)\ \ge\ -186253 .
\tag{1}
\]
The minimum on the left is exactly \(-186253\). The standard-library checker verifies this by enumerating **all** \(32^4=1,048,576\) ordered subset quadruples. It represents the 25 ordered scalar start-step pairs as bits. For each of the \(6^4\) ordered size profiles it retains the minimum number of surviving bits. This preserves the minimum of (1), since \(E\) has positive coefficient and all other terms depend only on the profile. The weights were found by a linear program and rounded. The proof uses only integer enumeration and the displayed weights.

## Lifting the inequality

Choose independent uniform \(\alpha,\delta\in G\) and an independent uniform \(v\in G\setminus\{0\}\). Define
\[
B_j=\{t\in\mathbb F_5:\alpha+j\delta+tv\in A_j\}.
\]
Conditionally on \(v\), the line origins of any two distinct legs are independent uniform points of \(G\), because the two corresponding linear forms in \(\alpha,\delta\) are invertible as a pair. Thus the two sets on those legs are independent conditionally on \(v\). Every leg has \(\mathbb E[k_j\mid v]=5r/N=r/625\) for every \(v\). Consequently, for distinct \(i,j\) and every real function \(w\) on the six possible occupancies,
\[
\mathbb E\big[w(k_i)(625k_j-r)\big]=0.
\tag{2}
\]
This identity retains information about how many points each individual column places on a line. Equation (1) uses it separately at cyclic distances one, two and three.

The other expectations are
\[
\mathbb E S=20r/N,\qquad
\mathbb E U=80r(r-1)/(N(N-1)),\qquad
\mathbb E E=25r/N^2.
\]
For the middle formula two distinct fixed scalar positions on the same leg give uniformly distributed distinct ambient points. Their difference is a nonzero multiple of the uniform nonzero \(v\), and their first point is independent of \(v\). For the last formula each scalar start-step pair \((b,h)\) gives a uniform ambient pair \((\alpha+bv,\delta+hv)\) conditionally on \(v\). Exactly \(r\) ambient pairs yield progressions in the selected four columns.

Take expectation in (1) and use (2) at \(r=1756\). Inequality (1) gives
\[
\mathbb E E\ \ge\ \frac{101\,(20r/N)-33\,\big(80r(r-1)/(N(N-1))\big)-186253/625}{700}
=\frac{163781}{31062500}.
\]
Inducedness instead gives \(\mathbb E E=1756/390625\). The former exceeds the latter by \(603597/776562500>0\), a contradiction. Thinning proves the theorem.

## Reproduction and scope

Run \(\mathtt{python\ scripts/check\_four\_ap\_five\_mixed\_moments.py}\) from the repository root. The [checker](../scripts/check_four_ap_five_mixed_moments.py) has no solver or package dependency. The [common search brief](../packets/four-ap-true-false-search.md) gives the exact benchmark comparison and the preceding bound of 1,870.

The certificate was found by the Codex adjudication process while the four competing search sessions were running independently. Their inputs and results were kept separate. This theorem concerns finite dimension five. The exact value of \(M_5(5)\) and the unrestricted asymptotic rate are separate questions.
