**Q1. The claim.** The fuller module documentation explicitly says that “the equality clause of Stacks 0DS4 is false” without quasi-compactness of \(f\), and gives a counterexample with target \(\mathbb A^1\). The library proves \(\dim\mathcal T\leq\dim\mathcal Z+\dim_t(\mathcal T_{f(t)})\) everywhere, with equality on a nonempty open, for quasi-compact \(f\). Its earlier declarations without quasi-compactness assume the corresponding pointwise statements.

**Q2. The readers.**

- **Reader A — `correct`** on the verdict, the missing hypothesis, the chart kernels and their intersection, the dimensions \(1\) and \(2\), and the conclusion that the inequality holds but equality fails everywhere.
- **Reader A — `wrong`** literally on “every fibre has dimension 1.” Only the fibre over the origin is nonempty. The assertion needed for 0DS4 is `correct` at every source point \(t\).
- **Reader A — `correct`** that the cut excerpts direct the two-variable example at the inequality in 0DS6 and attach the explicit infinite-dimensional erratum to 0DS6. “Only implicitly” is accurate for those excerpts. **`wrong`** as an account of the full documentation is the suggestion that the library merely restricts \(f\) for 0DS4 without expressly identifying an error there.
- **Reader B — `correct`** on the attribution of the infinite-dimensional objection to 0DS6 and on every step of the two-variable computation, including the qualification “the fibre over the origin.” **`wrong`** on `not-a-claim`. Item 4 names 0DS4, identifies its failing clause, and says 0DS6 inherits the error.

**Q3. The decision.** Take \(k\) algebraically closed. For \(n\geq1\), glue the charts
\[
U_n=\operatorname{Spec}k[x,\epsilon,\delta]/
(x\epsilon,x\delta,(\epsilon,\delta)^{n+1})
\]
along their common \(D(x)=\operatorname{Spec}k[x,x^{-1}]\) by the identity. The assignments \(u\mapsto\epsilon,\ v\mapsto\delta\) agree there and define \(f:T\to\mathbb A^2_k\).

These are schemes, hence algebraic stacks. Both are locally Noetherian, Jacobson and pseudo-catenary. Here I use the standard facts that finite-type algebras over a field are Noetherian, Jacobson and universally catenary, so the displayed affine charts give the requisite universally catenary smooth cover. Each chart is of finite type over \(k[u,v]\), so \(f\) is locally of finite type. The target is affine and quasi-separated. Each chart reduces to a line, and the common punctured line is irreducible and dense in every chart. Thus \(T\) is irreducible of dimension one. The chart cover has no finite subcover, since each origin belongs to just one chart. Consequently \(f\) is not quasi-compact. The printed lemma imposes no such hypothesis.

On \(U_n\) the kernel from \(k[u,v]\) is exactly \((u,v)^{n+1}\), as one sees by setting \(x=0\) and obtaining the truncated polynomial ring. A target ideal cuts out a closed subscheme through which \(f\) factors precisely when it vanishes on every chart. The intersection of the kernels is zero, so \(\mathcal Z=\mathbb A^2_k\). Yet the nilpotence of \(\epsilon,\delta\) sends every point to the origin. Its fibre has charts \(\operatorname{Spec}k[x]\), and every neighbourhood of every fibre point contains a nonempty open of such a line. Hence the fibre dimension at each point is one under the printed neighbourhood convention. The inequality is \(1\geq-1\), and equality holds nowhere. With just \(\epsilon\), the library’s 0DS4 example gives the same failure with \(1-1=0\).

The faulty use of “we are always free to replace \(\mathcal T\) by a non-empty open substack” occurs when the proof continues to treat the restricted map as scheme-theoretically dominant. One may seek equality on an open while keeping the original \(\mathcal Z\) fixed. But restricting to \(U_n\) changes the image from the whole plane to the zero-dimensional subscheme cut out by \((u,v)^{n+1}\). Tags 050Y and 050X establish quasi-compactness of the restricted map only.

**Q4. The correction.** Quasi-compactness is a natural sufficient correction. For a quasi-compact morphism the scheme-theoretic image has underlying space the closure of the point-set image, ruling out the discrepancy above. The additive formulation also avoids undefined subtraction at infinite dimension. The pasted docstrings establish what the library claims to prove. They do not include the Lean proof terms for independent verification.

0DS4 | stands | missing-hypothesis | The library explicitly identifies the missing quasi-compactness hypothesis, and the thickened-origins example violates generic equality at every source point.