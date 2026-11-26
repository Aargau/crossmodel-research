**Q1. The claim.** The documentation says that **0EJA itself** has a false sufficiency direction. The library retains necessity as printed and proves the equivalence when \(A/I\) is catenary and the \(I\)-adically completed local rings at the dimension-one test points are universally catenary with Cohen–Macaulay formal fibres.

**Q2. The readers.**

- **A — correct** about the omissions from the original packet. Items 2–4 now supply 0EJ3, 0EKW and 0EIY(5), though they still omit the construction of \(A''\). **Correct** about the role of \(\delta\), by 0EKW and 0EIY(5).
- **A — correct as a conditional** about maximal-ideal-adic completion. A complete Noetherian local ring is excellent. Applying that observation here would be **wrong** because the completion is along \(I\). **Correct** that the library leaves the sufficiency of (3) alone open.
- **B — correct** that the section supplies no dualizing-complex assumption, that noncatenarity prevents invoking 0EIY(5), and that a counterexample must pass every dimension-one test and fail a full inequality. **Correct** that neither computation for \(A''\) is pasted. **Correct** about the added proof inputs, with one qualification: 0EHW literally assumes a dualizing complex; (4) supplies properties used for the comparison. **Correct** about the reported open question.
- Both readers’ **undecided** is understandable as an assessment of the excerpts. It is **wrong** as a final decision on the mathematics.

**Q3. The decision.** Here is an independent counterexample. Let \(K=\mathbf Q(t_1,t_2,\ldots)\), and semilocalize \(K[x,u,v,w]\) at the primes
\[
n=(x,u),\qquad l=(x-1,u,v,w)
\]
to obtain \(D\). Identify the residue fields \(K(v,w)\cong K\) by reindexing transcendence bases. Let \(R\subset D\) consist of elements with matching residues. It is a local domain with maximal ideal \(m=nD\cap lD\). Modulo \(m\) the inclusion is the diagonal field in a product of two copies, so \(D\) is module-finite over \(R\). Eakin–Nagata gives Noetherianity. Away from \(m\) the rings agree since \(mD\subset R\).

Put \(Q=(x)D\cap R\) and \(P=(x-1)D\cap R\). Each divisor meets only its respective maximal ideal. Reduction maps \(R\) onto each divisor ring since one can adjust the residue at the other maximal ideal. Thus \(R/Q\) is regular local of dimension one and \(R/P\) regular local of dimension three.

I use from memory the flag bound in the omitted definition of the Stacks distance: a saturated flag from the generic point to the closed point bounds the generic point’s distance by its length. Here \(0\subset Q\subset m\) is such a flag since \(R_Q=D_{(x)}\) and \(\dim R/Q=1\). Hence \(\delta(0)\le2\), and specialization stability, 0EIY(2), gives **\(\delta(P)\le2\)** even though \(\dim R/P=3\).

Take \(A=R[T]_{(m,T)}\), \(\mathfrak a=(m,T)A\), \(I=(T)\), and the formal completion of \(\widetilde{A/PA}|_U\). This gives the required coherent system on the punctured spectrum of a Noetherian local ring. The principal ideal has cohomological dimension exactly one since \(A[1/T]/A\ne0\). Here \(Y=\operatorname{Spec}R\).

At a dimension-one test point \(r\), the completed module is zero unless \(r\supset P\), in which case it is
\[
C=(R/P)_{r/P}[[T]].
\]
This is regular local of dimension three: \(r/P\) has height two in the three-dimensional regular local ring \(R/P\). At every prime in the support, depth plus quotient dimension is therefore \(\operatorname{ht}\bar p+\dim C/\bar p=3\). Off the support depth is infinite. Every test passes.

At \(y=P\), take \(p=PR_P[[T]]\), which avoids \(T\). The quotient is \(\kappa(P)[[T]]\), of dimension one, and the localized module is the residue field, of depth zero. The 0EKW sum is \(0+1+\delta(P)\le3\), violating the strict bound.

Thus the printed sentence identifying \(\delta(y)\) with closure dimension actually fails. Necessity survives because 0EIY(1),(3) give \(\delta=1\) at every test point. I could not check the library’s particular \(A''\) from its docstrings.

**Q4. The correction.** The repair is natural. It preserves full necessity and supplies hypotheses for both problematic proof steps, including the completion comparison. The example does not establish that (4) is indispensable.

0EJA | stands | missing-hypothesis | natural | Every dimension-one test can pass while the full distance-weighted inequality fails.