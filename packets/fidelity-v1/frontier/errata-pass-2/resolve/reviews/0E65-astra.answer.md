**Q1. The claim.** The library says that 0E65 itself is false as printed because distinct bridge components can meet after field extension. Under the same hypotheses and for every \(K/k\), it proves that \(C_K\) is the scheme-theoretic union of the reduced irreducible components lying over \(C\), each a rational bridge of \(X_K\).

**Q2. The readers.**

- **Reader A — `correct`** on the cubic’s reducedness, global functions and two real-scheme singular points, one with residue field \(\mathbf C\). The assertions about the conic’s irreducibility, cohomology and intersection degree are also `correct`, as computed below.
- **Reader A — `correct`** that the complex cubic is a triangle, that each of the two conic lines is a bridge, and that their intersection defeats disjointness. The reducedness argument is `correct` for every \(K/\mathbf R\) in this example. The conic remains a hypersurface, hence Cohen–Macaulay, and is smooth away from its vertex, hence generically reduced. These properties imply reducedness. A’s verdict and assessment of the correction are `correct`.
- **Reader A — `correct`** that the definition was absent from the readers’ initial excerpts. Whether A checked it from memory is `cannot check`. Item 3 supplies the definition verbatim.
- **Reader B — `correct`** on integrality, arithmetic genus, intersection degree, and the connected reducible complex fibre. B’s conditional argument against disjointness is `correct`, and 0E3M supplies exactly its premise. The observation that geometric integrality would exclude the example is `correct`, as is the judgment that the referenced Example is decisive.
- **Reader B — `correct`** about the omission from the initial packet, but `wrong` on `undecided` and `unclear` as answers on the full material. The proposed kind `false-statement` is `correct`.

**Q3. The decision.** Write \(q=T_0^2+T_1^2\) and \(L=V(T_2)\). The polynomial \(q\) is irreducible over \(\mathbf R\), so \(C=V(q)\) is integral. The product \(T_2q\) is squarefree, so \(X\) is a reduced projective curve with components \(C,L\). In particular \(X\) is proper of dimension one, and the scheme-theoretic closure \(X'\) of \(X\setminus C\) is the nonempty reduced line \(L\).

For a plane curve \(D\) of degree \(d\), use
\[
0\longrightarrow\mathcal O_{\mathbf P^2}(-d)\longrightarrow
\mathcal O_{\mathbf P^2}\longrightarrow\mathcal O_D\longrightarrow0.
\]
Projective-space cohomology gives \(H^1(\mathbf P^2,\mathcal O(-d))=0\) for \(d=2,3\) and \(H^2(\mathbf P^2,\mathcal O(-2))=0\). Thus \(H^0(X,\mathcal O_X)=H^0(C,\mathcal O_C)=\mathbf R\) and \(H^1(C,\mathcal O_C)=0\). On \(L\), the intersection lies in the chart \(T_1\ne0\), where its ring is \(\mathbf R[u]/(u^2+1)\cong\mathbf C\). Its degree over the conic’s global-function field is two.

Over \(\mathbf C\), the factors \(T_2,T_0+iT_1,T_0-iT_1\) define three lines with distinct pairwise transverse intersections. Hence all geometric singularities are ordinary nodes. Over \(\mathbf R\) they give the nonsplit node \([0:0:1]\) and the degree-two point on \(L\). This verifies every hypothesis of 0E65 and every bridge condition in 0E3M.

Each conic line over \(\mathbf C\) is a \(\mathbf P^1\) meeting its complement in two distinct reduced points, so each is a bridge. Their union is connected because they meet at \([0:0:1]\). A disjoint decomposition would therefore have just one summand, whereas this reducible union cannot itself be an integral component.

The printed proof fails at the final **“as desired.”** Its constant-field decomposition and cohomology calculation hold here. Since \(k'=\mathbf R\) and \(K=\mathbf C\), there is only one factor \(K'_1=\mathbf C\), giving \(C_1=C_{\mathbf C}\). Genus zero and the computed intersection degree do not establish the required integrality of \(C_1\).

**Q4. The correction.** The union form is natural. It retains every hypothesis and the bridge conclusion for each component, while allowing the intersection forced by this example. Geometric integrality over \(k'\) recovers the disjoint form under an additional hypothesis. The pasted documentation identifies the Lean results, but their proof terms are unavailable for inspection.

0E65 | stands | false-statement | natural | The real conic satisfies the printed bridge definition, and its two complex bridge components meet at the vertex.