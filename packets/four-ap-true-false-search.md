# Can a four-colored matching beat the three-color rate at five?

Give the common brief and one commission below to each of two fresh teams. Freeze their first returns before sharing them. Either team may recruit subagents. A third reader verifies returned artifacts against the common brief. This first round targets a finite witness, a finite obstruction, or an inequality that works in every dimension.

## Common brief

A row in \(G=\mathbb F_5^n\) is \((a,a+d,a+2d,a+3d)\). Within each column, all entries are distinct. Among all ordered progressions in the product of the four column sets, the rows must be the only ones. Rows with \(d=0\) are allowed. Write \(M(n)\) for the maximum number of rows and

\[
\gamma=\min_{0<t\le1}(1+t+t^2+t^3+t^4)t^{-4/3}=4.461577765702\ldots.
\]

Products of matchings give \(L=\lim M(n)^{1/n}=\sup_n M(n)^{1/n}\). Take as input the previously constructed four-color lower bound \(L\ge\gamma\). Thus \(L>\gamma\) is equivalent to the existence of a finite \(n\) and an induced family of \(r>\gamma^n\) rows. \(L=\gamma\) is equivalent to \(M(n)\le\gamma^n\) for every \(n\). A finite-dimensional upper bound can move the search frontier without deciding the second statement.

Any successful witness must contain a mixed compatible triple in **each** of the four three-column projections. Otherwise the three coefficients of the projected equation rescale the columns into a tri-colored sum-free matching. Taking arbitrary powers of the family in the Blasiak et al. bound \(3\gamma^{nt}\) gives \(r\le\gamma^n\). A mixed compatible triple is allowed precisely when its unique fourth completion is missing from the remaining column. [Three-color benchmark and upper bound](https://arxiv.org/abs/1607.00047)

### Exact finite screen

A one-dimensional example illustrates the freedom the construction team is trying to exploit. Take all four columns equal to \(\{0,1,2\}\) and use the three constant rows. Every nonconstant four-term progression in \(\mathbb F_5\) has four distinct points, so the three rows form an induced matching. Yet every three-column projection contains a mixed triple. The four candidate progressions \((3,2,1,0)\), \((1,3,0,2)\), \((0,2,4,1)\), \((0,1,2,3)\) each fail in exactly one position, respectively 0, 1, 2, 3. This attains the one-dimensional upper bound in the table. Its Cartesian powers have base three, which shows how much further a competitive construction must go.

| Dimension | Rows needed | Upper bound proved below |
|---:|---:|---:|
| 1 | 5 | 3 |
| 2 | 20 | 15 |
| 3 | 89 | 75 |
| 4 | 397 | 374 |
| 5 | 1,768 | 1,870 |

For four arbitrary subsets \(B_j\subseteq\mathbb F_5\), put \(k_j=|B_j|\), \(S=\sum_jk_j\), \(U=\sum_jk_j(k_j-1)\), \(V=\sum_{i<j}k_i k_j\). Write \(E\) for the number of ordered \((b,h)\in\mathbb F_5^2\) with \(b+jh\in B_j\) for all \(j\). The following finite inequality holds, including empty subsets and constant progressions.

\[
58E+82S+7U\ \ge\ 22V.
\]

To verify it, enumerate the \(32^3\) choices for the first three subsets. Count their scalar AP triples by fourth completion. For each fourth-set size \(k=0,\dots,5\), the smallest possible \(E\) is the sum of the \(k\) smallest of the five counts. Substitute these six values and check the integer inequality. The accompanying [checker](../scripts/check_four_ap_two_sided.py) implements precisely this enumeration. An independent check can enumerate all \(32^4\) choices directly.

For an induced family of \(r>0\) rows let \(A_j\) be its four columns and \(N=5^n\). Take independent uniform \(\alpha,\delta\in G\) and uniform \(v\in G\setminus\{0\}\), independent of both. Set \(B_j=\{s:\alpha+j\delta+sv\in A_j\}\). For a fixed scalar \((b,h)\), the ambient start and step \((\alpha+bv,\delta+hv)\) are uniform on \(G^2\), even conditionally on \(v\). Exactly \(r\) ambient pairs are allowed. Within a leg, two different fixed scalar positions give a uniformly ordered pair of distinct ambient points because \(v\) is uniform nonzero. Between two distinct legs the two ambient points are independent uniform conditional on \(v\), by invertibility of the two-leg parameter map. Consequently

\[
\mathbb EE=25r/N^2,\quad \mathbb ES=20r/N,\quad
\mathbb EU=80r(r-1)/(N(N-1)),\quad
\mathbb EV=150r^2/N^2.
\]

Substitution and division by \(r\) give

\[
r\le\left\lfloor
\frac{1640N(N-1)-560N+1450(N-1)}
     {3300(N-1)-560N}\right\rfloor.
\]

The leading term of this bound is \((82/137)N\). It removes small dimensions and still has exponential base five. The checker also brackets the minimizing positive root of \(8t^4+5t^3+2t^2-t-4\) by rational bisection to certify every threshold in the table.

## Commission A. Seek a finite witness under \(L>\gamma\)

Start with dimension five and 1,768 rows. A larger construction may be thinned to that target by deleting whole rows. Prefer constructions that deliberately allow mixed triples in all four projections while steering their completions outside the fourth set. Two independent approaches are a structured family using cosets or a recursive block, and local search over column sets or rows that penalizes mixed APs. Multiplying smaller blocks whose individual bases are below \(\gamma\) cannot clear the benchmark. An asymptotic construction with a rigorous strict lower rate is equally decisive.

For a finite witness return a JSON object with integer field \(\mathtt{n}\) and array \(\mathtt{rows}\). Each entry of the array is a pair of length-\(n\) digit arrays \([a,d]\) with digits \(0,\ldots,4\). Include the seed, method, runtime and exact number of rows. To verify any candidate, form the four sets, check column injectivity, then enumerate all pairs from columns zero and one. The latter two entries are \(2x_1-x_0\) and \(3x_1-2x_0\). Count pairs whose completions are in both remaining sets. This count must equal the row count. The checker accepts a file via \(\mathtt{--witness}\) and tests the strict benchmark separately. A near-miss can be useful if accompanied by its actual mixed-edge count.

## Commission B. Seek an obstruction under \(L=\gamma\)

Try for a dimension-uniform upper bound that permits mixed triples, or a verified proof that \(M(5)\le1767\). One possible development is a two-dimensional local-profile inequality extending the scalar screen. Seek dual inequalities with exact coefficients. Another is a structural proof that many mixed triples force an unwanted fourth completion. Show exactly which implication supplies exponential decay if an argument claims the global upper bound. A density cap \(c5^n\) for fixed \(c>0\) has \(n\)-th-root limit five.

An exact finite model has vertex variables \(s_{j,x}\) and edge variables \(y_{a,d}\), all Boolean. Require \(y_{a,d}\) to equal the conjunction of the four \(s_{j,a+jd}\), by four upper inequalities and \(y_{a,d}\ge\sum_j s_{j,a+jd}-3\). At every vertex require \(\sum_{(a,d):a+jd=x} y_{a,d}=s_{j,x}\), and fix \(\sum_{a,d}y_{a,d}=1768\). The degree equations impose injectivity and exclude unused vertices. Thinning justifies the equality target. Dimension five has 12,500 vertex variables and 9,765,625 potential edges. Start with a sparse or analytic relaxation before attempting a monolithic encoding. Validate any symmetry breaking against the whole feasible set. An unsatisfiable symmetry-restricted template excludes only that template.

Return a proof with explicit quantifiers or a machine-checkable certificate, its encoding and an independently replayable verification command. A timeout, lower-dimensional obstruction or poor optimization score has its own narrower interpretation.

## Round size and adjudication

For two independent model families, a four-session design gives each family both assignments. Open one fresh construction session and one fresh obstruction session in each family. Give each session only the common brief and its own commission, with the same search budget per session. If running two sessions initially, assign one family to each direction and reverse the assignments in fresh sessions for a second round. Freeze the first-round artifacts before the reversal. This lets the adjudicator distinguish an idea tied to one model from an idea tied to the direction it was asked to pursue.

Each lead may assign up to two readers in its own session. Record elapsed time, hardware, seeds, explored dimensions and template restrictions. Keep the leads blind to each other's interim claims. After all initial returns are frozen, exchange artifacts for adversarial replay. A valid witness settles the strict side; a valid uniform upper bound settles equality together with the input lower bound. If both sides return only finite evidence, record the certified interval and target the smallest surviving dimension or the identified failure of an inequality.
