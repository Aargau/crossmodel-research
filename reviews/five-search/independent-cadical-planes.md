# Independent SAT replay of the two rooted-plane exclusions

On 1 December 2026 a separate encoding using CaDiCaL 1.9.5, exposed as cadical195 by python-sat 1.9.dev25, returned UNSAT in every case.

| Plane condition | CNF variables | Clauses | Case count | Result |
|---|---:|---:|---:|---|
| 48 noncentral slots, six rays with eight each | 8,429 | 31,553 | 2,207 | Every case UNSAT |
| 47 noncentral slots, one seven-slot ray, no nonradial progression | 6,318 | 25,029 | 14,912 | Every case UNSAT |

The local assignment variables describe four sets of 25 points. They include the origin in every leg and omit at least one point on each affine line of each leg. There is a Boolean variable for each permitted progression, equivalent to the conjunction of its four selected vertices. At most one supported progression can pass through a selected leg-vertex. In the 47-slot formula a negative clause forbids each progression with independent start and step. A binary decision diagram encodes the precise allowed scalar patterns on each ray.

The 732 eight-slot and 2,592 seven-slot radial masks reduce to 184 and 648 masks, respectively, under the independent basis-vector scalings. The checker partitions the resulting 33,856 and 119,232 ordered pairs into disjoint orbits and checks that none remain. For equal occupancies it allows exchanging the two basis rays. Its 2,207 representatives cover the complete eight/eight pair domain. The original construction team's search reported 2,227 cases using its own representative selection.

Twelve worker processes ran 719 chunks in 210.87 seconds elapsed. Each completed its unrestricted SAT calls under the selected pair assignments. The CNF and assumption lists of the [reproduction script](../../scripts/check_four_ap_five_sat.py) were compared directly with those used in the run and matched exactly. The SHA-256 hashes of the Python representations of the clause lists are \(\mathtt{8be2745177c31c3e05e70bacec1cf60188aba598c5c6e17c050990c9ac926d5b}\) at 48 and \(\mathtt{ca4a1e20b4bcae709d7fac7e7a02bfcac0936d0abba2846de3707587acb0a409}\) at 47.

~~~console
python scripts/check_four_ap_five_sat.py --workers 12
~~~

This replay checks the two finite plane claims in [the construction team's report](astra-construction.md). Its coverage relies on the explicit orbit partition and the CNF encoding. The UNSAT decisions use the solver; a separately checked propositional proof trace was not generated.
