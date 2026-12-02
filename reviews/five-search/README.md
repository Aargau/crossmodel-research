# The dimension-five four-progression search

The 1,768-row target in \(\mathbb F_5^5\) is impossible. Four independent lead sessions were commissioned on 1 December 2026: one construction and one obstruction search in each of Astra and Mythos 5.2. Each lead used two subagent roles. The teams received the common definitions and only their own assignment from the [two-sided packet](../../packets/four-ap-true-false-search.md). Interim mathematical results stayed within each competing team. Their original reports preserve the perspective of each search at the time it finished.

| Fresh session | Largest family it delivered | Upper bound in its final report | Decided the target? |
|---|---:|---:|---|
| [Astra, construction](astra-construction.md) | 745 | 1,488 | Yes |
| [Astra, obstruction](astra-obstruction.md) | 745 | 1,555 | Yes |
| [Mythos 5.2, construction](mythos-construction.md) | 499 | 1,827 | Its own interval straddled 1,768 |
| [Mythos 5.2, obstruction](mythos-obstruction.md) | No construction submitted | 1,758 | Yes |

The two 745 entries use the same mathematical construction, independently reached within the blind searches. The bounds measure what these particular sessions established. The exact value of \(M_5(5)\) and the unrestricted asymptotic four-color rate remain open in this work.

## The short proof

Fix a designated row and translate it to zero in all four columns. In each one-dimensional direction through zero, there are sixteen possible nonzero colored vertices. At most nine can be selected: the other positions must block every nonzero progression that would use a zero vertex of the fixed row. Counting over all 781 directions gives \(4(r-1)\le7029\), so \(r\le1758\). The scalar fact can be checked by hand or by enumerating \(2^{16}\) masks. Both obstruction teams found this argument independently. [Hand proof](../../notes/four-ap-five-rooted-lines.md) · [Mythos certificate](mythos-obstruction-check.py)

## A stronger geometric restriction

Astra's obstruction team showed that the four columns of any plane through the rooted row contain at most 49 nonzero colored vertices. If a direction has 9, each of the 156 planes containing it can contribute at most 40 outside that direction. If every direction has at most 8, counting all 781 directions already suffices. This gives \(M_5(5)\le1563\) and, in general, \(M_5(n)\le(5^n+1)/2\) for \(n\ge2\). Two independently implemented exhaustive checks exclude a plane with 50 extras. [Proof and finite checkers](../../notes/four-ap-five-plane-bound.md)

For dimension five, a further projection onto 25 cells gives an exact quadratic optimization bound of 1,559. Astra's obstruction lead tightened this to 1,555 using the distance of the remaining vertices of the relaxation from realizable fiber sizes. The intermediate 1,559 result has a shorter independent replay. [Grid argument](../../notes/four-ap-five-grid-bound.md) · [Obstruction lead's proof and executable certificate](astra-obstruction.md)

## The strongest finite bound

Astra's construction lead excluded exactly 1,489 rows, which suffices by thinning. If a column contains an entire affine line, two ways of sampling parallel fibers yield an expectation inequality that conflicts with an exact scalar count. The [full-line checker](../../scripts/check_four_ap_five_full_line.py) reproduces each of the four positive score minima.

If no column contains an affine line, root at one matched row. A direction then has at most eight extras. A plane cannot have 48 extras. Any plane with 47 must contain another matched row whose translated start and step span that plane. Both assertions were checked by exhaustive finite search. At 1,489 rows, the direction deficits below eight sum to 296. At least 485 directions have zero deficit. Counting incident nearly full planes requires \(485\cdot16=7760\) incidences, while the other 1,488 rows can supply at most \(5\cdot1488=7440\). The [proof](astra-construction.md) supplies both sampling laws and the incidence count.

The [original plane solver](astra-1488-planes.js) was replayed from its search source. The 48-slot test excluded all 2,227 cases. The 47-slot test with nonradial rows forbidden excluded all 14,912 cases. The separate full-line replay and double count complete the two-case proof \(M_5(5)\le1488\).

The [independent CaDiCaL replay](../../scripts/check_four_ap_five_sat.py) uses a separately derived Boolean encoding. It verified coverage of all normalized mask pairs, using exchange of the two selected directions to reduce the 48-slot search to 2,207 cases. All 2,207 of those cases and all 14,912 cases at 47 slots were unsatisfiable. This replay took 211 seconds with 12 local workers.

## Constructed families

The equal-norm set in \(\mathbb F_{125}\times\mathbb F_{25}\) gives 745 constant rows in dimension five. Both norms land in \(\mathbb F_5\). Their zero fibers contribute one point. The fibers at each of the four nonzero values contribute \(31\cdot6\) points. Along any nonconstant affine line, the difference of the two norms is a nonzero polynomial of degree at most three: the cubic leading coefficient is nonzero if the first direction component is nonzero, and otherwise the quadratic leading coefficient is nonzero. Thus the set contains no four points of a nonconstant AP. The generator's 745 rows passed the common verifier over all 555,025 ordered choices from the first two columns. This is the section \(v_1=0,\ v_2=y,\ v_3=-x\) of the zero fiber in Führer and Taranchuk's construction. [Generator](astra-745.py) · [Row verifier](../../scripts/check_four_ap_two_sided.py) · [Führer–Taranchuk, proof of Theorem 1.1](https://arxiv.org/html/2403.18611v2#S2)

The Mythos construction team used iterated row deletion and greedy refill to reach 499 rows. The common verifier independently accepted the saved witness. That team also obtained a partial upper bound of 1,827 within its own blind run. [499 rows](mythos-construction-499.json) · [Construction report](mythos-construction.md) · [Obstruction report](mythos-obstruction.md)

## Independent host checks

The host derived two additional certificates during adjudication. Mixed occupancy moments on randomly translated parallel lines give an upper bound of 1,755. Counting which sampled vertices have a designated incident row strengthens that to 1,715. Both were independently replayed with exact arithmetic and without showing them to the four teams. [Mixed-moment proof](../../notes/four-ap-five-mixed-moments.md) · [Incidence proof](../../notes/four-ap-five-incidence.md) and [its exact checker](../../scripts/check_four_ap_five_incidence.py)
