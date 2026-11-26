**Q1. The claim.** The library says that 0EJA itself has a false “if” direction. It proves necessity as printed and recovers the equivalence when \(A/I\) is catenary and the \(I\)-adically completed local rings at the dimension-one test points are universally catenary with Cohen–Macaulay formal fibres.

**Q2. The readers.**

- **Reader A — correct** about what item 1 lacked. It named the counterexample but omitted its construction, the definition 0EJ3 and the text of 0EIY(5). **Correct** about the role of \(\delta\). At coheight one, 0EIY(1),(3) already give \(0<\delta\le1\), so 0EKW proves necessity. Part (5) gives equality with coheight everywhere under catenarity. **Correct** that a Noetherian maximal-ideal-adically complete local ring is excellent and hence satisfies (4). Applying that observation here would be **wrong** because section III explicitly specifies \(I\)-adic completion. **Correct** that the library leaves open whether (3) alone suffices.
- **Reader B — correct** that the section opening supplies no dualizing-complex assumption, that noncatenarity blocks the cited 0EIY(5), and that a counterexample must pass every dimension-one test and fail a full inequality. **Correct** that item 1 omitted those computations and that minimality of (4) is left open. **Correct** that the added assumptions match the two proof steps, with one qualification: 0EHW as printed assumes a dualizing complex. Condition (4) supplies the formal-fibre and dimension properties used in the comparison.
- Both readers’ `undecided` assessments were understandable on item 1 and are **wrong** on the full record.

**Q3. The decision.** Use the primes named in item 4, taking contractions and quotient images when passing to the pinch and to \(A''\). The residue fields can be identified by reindexing the countable transcendence basis. The pinch is local because an element with nonzero common residue has its inverse in the pinch. It is Noetherian by the module-finite descent theorem: modulo the common conductor the extension is the diagonal \(K\subset K\times K\), so \(B\) is module-finite over the pinch. Off the closed point, inverting a conductor element identifies the two rings.

Thus \(A''\) is Noetherian local, \(x_1\) has zero residue at both pinched points, and \(I=(x_1)\subset\mathfrak a=\mathfrak m\). The sheaves \(\mathcal O_U/I^{n+1}\) form a compatible coherent system with completed stalk equal to the completed local ring. The principal Čech complex gives \(\mathrm{cd}\le1\). On the local domain \(D=A''/Q_0''\), \(x_1\) is a nonzero nonunit, so \(1/x_1\) gives a nonzero class in \(D[1/x_1]/D\). Hence \(\mathrm{cd}=1\).

In \(Y=V(W)\), use the zigzag whose successive generic primes are
\[
\mathfrak m,\ V,\ V,\ W,\ P,\ P.
\]
The step from \(V\) to the closed point has codimension one since \(V\) lies only below \(\mathfrak n\). The intervals \(W\subset V\) and \(W\subset P\) have heights one and two. Thus \(c=(1,1,0)\), \(b=(0,2)\), and the weight is \(2+\max(0,-1,0)=2\). Yet \(P\) has coheight \(6-3=3\) on its sole branch. The proof’s sentence identifying \(\delta(P)\) with closure dimension is therefore false here.

At \(P\in U\cap Y\) the local ring is \(R_P/(x_1Q_0)\), since \((x_1)\cap Q_0=x_1Q_0\). In its \(x_1\)-adic completion \(S\), the ideal \(J=Q_0S\) is killed by \(x_1\). By exactness of Noetherian completion, \(S/J\) is the completed DVR with uniformizer \(x_1\). Thus \(J\) is prime, \(S_J\) is its quotient’s fraction field, and \(V(J,x_1)\) is the closed point alone. Clause (2) of 0EJ3 requires \(0+\delta(P)>2\), which fails.

Finally take any \(y'\in U\cap Y\) of closure dimension one. If its prime omits \(x_4\) or \(x_5\) upstairs, \(x_1Q_0=0\) forces \(x_1=0\) locally, so the test is vacuous. Otherwise its prime \(q\supset P\) lies only below \(\mathfrak m_1\) and has height five. In the completed stalk, quotienting by \(Q_0\) gives the \(x_1\)-adic completion of \(R_q/Q_0\), regular local of dimension three since it has the same maximal-ideal completion. At every prime avoiding \(x_1\), localization kills \(Q_0\). Depth plus quotient dimension is therefore height plus coheight in that regular local quotient, namely \(3>2\).

**Q4. The correction.** The repair is natural. It preserves unconditional necessity and supplies the hypotheses for the two comparisons in the converse. The material does not establish that (4) is indispensable.

0EJA | stands | false-statement | natural | Every dimension-one test passes, while the depth-zero prime at \(P\) violates the required inequality.