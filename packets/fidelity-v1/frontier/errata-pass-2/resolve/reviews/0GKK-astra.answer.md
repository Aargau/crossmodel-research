**Q1. The claim.** The declaration docstrings call the sign a “Correction to the source” for **0GKK itself**. The library proves the displayed triangle with first map \((\iota_U,-\iota_V)\) and second map \((\epsilon_U,\epsilon_V)\), the pair of counits, first for abelian sheaves and then for every coefficient ring \(\Lambda\).

**Q2. The readers.**

- **Reader A — correct** that the lemma asserts existence and that “with obvious notation” identifies the open immersions and restrictions without prescribing component signs. **Correct** that the printed proof also leaves the arrows unlabelled. **Wrong** if “the library’s theorem is the printed statement” means the two statements specify exactly the same data. The documented theorem identifies two maps and thereby proves the printed assertion. “The printed proof is not pasted” was **correct** about the packet A received. Item 2 now supplies it.
- **Reader B — correct** that the signed maps give an exact sequence on the overlap, that taking both components positive in both maps gives multiplication by two there, and that the printed arrows permit the signed choice. **Correct** also about the library’s reading, with one qualification. Its computation is conditional on choosing the positive diagonal and the sum. Calling the sign a correction treats that choice as prescribed by the source. **Correct** that the signed sequence yields the triangle for arbitrary \(\Lambda\).

**Q3. The decision.** The proof sentence at issue is “This can be seen by looking at stalks.” Write \(W=U\cap V\) and take the two comparison maps from the \(W\)-term to the \(U\)- and \(V\)-terms, negating the second. Follow these by the pair of counits. At a geometric point of \(W\), with stalk \(M\), the sequence becomes
\[
0\longrightarrow M\xrightarrow{s\mapsto(s,-s)}M\oplus M
 \xrightarrow{(a,b)\mapsto a+b}M\longrightarrow0.
\]
The first map identifies \(M\) with the kernel of addition, and \(m\mapsto(m,0)\) splits addition. At a point in exactly one open, extension by zero kills the overlap term and the absent summand, leaving the identity \(M\to M\). The cover exhausts the points, so the stalk check proves exactness. These maps are natural and \(\Lambda\)-linear. Applying the sequence degreewise to a complex representing \(K\) gives a short exact sequence of complexes and hence the asserted distinguished triangle.

For the unsigned computation, take \(X=\operatorname{Spec}\mathbf C\), \(U=V=X\), \(\Lambda=\mathbf Z\), and \(K=\underline{\mathbf Z}[0]\). Equal opens satisfy the cover hypothesis. The positive diagonal followed by addition sends \(1\) to \(2\) on the stalk, so those particular maps cannot start a distinguished triangle. The signed maps above work on the very same example. Neither the lemma nor the proof specifies the positive diagonal, and the supplied section opening imposes no such convention.

**Q4. The correction.** The library gives a natural explicit choice of maps at the full stated generality. Its sign explains how the printed stalk argument works. Only docstrings were supplied, so the Lean implementation itself could not be checked.

0GKK | fails | reading | natural | The printed arrows permit the signed Mayer–Vietoris maps, and the stalk calculation proves the asserted triangle.