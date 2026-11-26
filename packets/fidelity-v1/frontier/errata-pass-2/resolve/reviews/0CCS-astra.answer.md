**Q1. The claim.** The library says that 0CCS itself is false at \(r=d=0\), where equality need not force genus zero. It proves \(r\le d\) for every linear series in the printed range and proves the genus-zero conclusion when \(r=d>0\).

**Q2. The readers.**

- **Reader A — `correct`.** Tag 0CCN confirms A’s recalled definition, including \(d,r\ge 0\) and \(\dim_k V=r+1\). Thus \((\mathcal O_X,k\cdot1)\) is a \(\mathfrak g^0_0\) on every curve satisfying the lemma’s hypotheses, and an elliptic curve contradicts the equality clause. A’s conditional is also `correct`. Had the definition required \(d\ge1\), the zero-degree objection would fail. The definition was absent from the readers’ original packet.
- **Reader B — `correct` on the example.** The sheaf has degree zero, the series has projective dimension zero, and the underlying elliptic curve has genus one. The section \(1\) generates \(\mathcal O_X\) everywhere, so the series is base-point-free as well. B is also `correct` that the section opening alone leaves the parameter range unstated and that admitting \((0,0)\) decides the issue.
- **Reader B — `wrong` to retain `undecided` on the full material.** Item 3 supplies the definition B wanted. Tag 0CCN expressly admits zero for both parameters, and the classical discussion in 0CCT imposes no further condition on that definition. B identified the relevant parameter question and correctly judged the positive-degree correction natural.

**Q3. The decision.** For a concrete example, take \(k=\mathbb C\) and \(X\) the plane cubic \(x^3+y^3+z^3=0\). Its partial derivatives have no common projective zero, so it is smooth. A reducible plane cubic would be singular where its components meet. Thus \(X\) is an integral projective curve, in particular proper of dimension one. From
\[
0\longrightarrow\mathcal O_{\mathbf P^2}(-3)\longrightarrow
\mathcal O_{\mathbf P^2}\longrightarrow\mathcal O_X\longrightarrow0
\]
and the standard cohomology of line bundles on \(\mathbf P^2\) (used here beyond the pasted results), the constants map \(\mathbb C\to H^0(X,\mathcal O_X)\) is an isomorphism and \(H^1(X,\mathcal O_X)\cong H^2(\mathbf P^2,\mathcal O(-3))\cong\mathbb C\). Its genus by 0BY7 is therefore one.

Take \(\mathcal L=\mathcal O_X\) and \(V=\mathbb C\cdot1\). The section \(1\) has empty zero divisor, so \(d=0\), and \(\dim V=1\) gives \(r=0\). Every printed hypothesis holds. The inequality reads \(0\le0\), while the equality conclusion would give \(H^1(X,\mathcal O_X)=0\).

The proof fails at “Since \(\mathcal L\) is ample”. Tag 0B5X requires strictly positive degree. In the example every tensor power is again \(\mathcal O_X\), so its \(H^1\) stays one-dimensional. The earlier restriction map is indeed surjective: its target is zero because the divisor is empty.

**Q4. The correction.** The repair is natural. At positive degree, 0B5X gives ampleness, the printed doubling argument preserves equality for powers \(2^m\), and 0B5T(4) gives the required vanishing for a sufficiently large such power. At degree zero, the trivial series exists on every curve under consideration, so equality gives no genus restriction. The excerpts document the Lean statements but do not include their proof terms for independent checking.

0CCS | stands | edge-case | natural | Tag 0CCN admits the trivial degree-zero series on a genus-one curve, so only the genus-zero implication needs the positive-degree hypothesis.