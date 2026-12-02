# Why 1,768 rows are impossible in dimension five

A construction with \(r\) rows in five dimensions can be repeated independently in blocks of five, giving rate at least \(r^{1/5}\). The first integer that would beat the known three-color rate is \(1,768=\lceil\Gamma_{5,3}^5\rceil\). [Exact comparison](four-ap-five-plane-bound.md)

Fix one of the \(r\) rows. Translate the four columns by the negatives of its four entries. This preserves four-term APs, because the translations themselves form an AP, and makes the row \((0,0,0,0)\). On a fixed direction of \(\mathbb F_5^n\), mark the four nonzero positions that belong to each column. There are 16 possible marks across the four columns.

**At most nine of these positions can be marked.** For every leg \(i\in\{0,1,2,3\}\) and slope \(h\in\mathbb F_5^\times\), the scalar progression \(x_j=(j-i)h\) contains the origin in leg \(i\). It cannot be selected: the only selected row using that vertex is the all-zero row. The other three positions must therefore include at least one missing mark.

The scalar assertion already gives the result. Every nonzero ambient vector belongs to exactly one of the \((5^n-1)/4\) directions. Summing the marks over directions counts \(4(r-1)\), whence
\[
r\le 1+\left\lfloor\frac{9(5^n-1)}{16}\right\rfloor.
\]
At \(n=5\) there are 781 directions, so \(4(r-1)\le 7,029\) and \(r\le1,758\).

## Checking the nine-mark assertion by hand

Write \(W=\{1,2,3,4\}=\mathbb F_5^\times\) and let \(C_j\subseteq W\) be the missing positions of leg \(j\). The sixteen forbidden progressions give the following test, with field arithmetic throughout:
\[
\bigcup_{j\ne i}\frac{C_j}{j-i}=W \qquad (i=0,1,2,3).
\]
If at most six positions were missing, we could enlarge the missing sets to a total of exactly six and preserve this condition. Each \(|C_i|\le2\), since the other legs must supply at least four slopes. The size patterns are therefore \(2,2,2,0\) and \(2,2,1,1\). Relabeling positions by \(j\mapsto4+2(j-4)\) cycles the four legs in order \(0,1,3,2\) and preserves the slope-cover test.

For the first pattern take \(C_3=\varnothing\) and write \(A=C_1\). At roots 0, 1 and 2, the other two nonempty sets of slopes must partition \(W\). These three partitions give \(C_2=2A^c,\ C_0=-2A,\ A^c=-A\), respectively. Thus \(C_0=C_2=-2A\). At root 3 the three sets of slopes are \(-A,2A,2A\). Covering \(W\) would require \(2A=A\). Multiplication by 2 is a four-cycle on \(W\), so it cannot preserve a two-element set.

For the second pattern put the two doubletons at \(i,j=(0,1)\) or \((0,3)\) using the leg cycle. Normalize the singleton in the lower of the remaining legs to \(\{1\}\) by scaling the marks, and write \(\{u\}\) for the other. At root \(i\) the two singleton slopes must be distinct. The two remaining slopes determine \(C_j\); root \(j\) likewise determines \(C_i\). The four surviving cases below each fail the test at the indicated singleton root. In the first row, for example, slopes supplied to root 2 are \(\{1,2,4\}\).

| Double legs | \(u\) | \(C_0,C_1,C_2,C_3\) | Root missing a slope | Missing slope |
|---|---:|---|---:|---:|
| \(0,1\) | 1 | \(\{1,3\},\{1,4\},\{1\},\{1\}\) | 2 | 3 |
| \(0,1\) | 3 | \(\{2,3\},\{2,4\},\{1\},\{3\}\) | 2 | 2 |
| \(0,3\) | 1 | \(\{1,2\},\{1\},\{1\},\{1,2\}\) | 1 | 2 |
| \(0,3\) | 4 | \(\{1,3\},\{1\},\{4\},\{2,4\}\) | 1 | 3 |

At least seven of the 16 positions are missing, proving the assertion. Exhaustive enumeration is also short: loop over the \(16^4\) choices of four subsets of \(W\), enforce the slope-cover test at each root, and minimize \(\sum_j |C_j|\). The minimum is seven. The [incidence certificate](four-ap-five-incidence.md) gives a smaller upper bound for the same finite problem.
