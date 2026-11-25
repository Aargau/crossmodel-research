## Q1. The claim

The library says 0G8C itself omits the factor \((-1)^{qc}\). With the Gysin map of 0G8A and the ordinary sheaf cup product followed by wedge, it proves \(\gamma^{p,q}(\alpha|_Z)=(-1)^{qc}\alpha\cup\gamma^{0,0}(1)\).

## Q2. The readers

**Reader A.** `correct` about the tensor-shift sign and the resulting signed identity. The Leibniz rule fixes how the sign changes with degree, and the source fixes its normalization. `correct` that the verdict depends on conventions whose texts the first packet omitted. `correct` about a line in \(\mathbf P^2\), taking \(p=1\) and the hyperplane class as below. “Fails for \(qc\) odd” is `correct` as a claim of failure in general. A universal reading is `wrong`, since for odd \(qc\) the two sides agree exactly when twice the cup product vanishes.

**Reader B.** `correct` about the tensor sign and the need to compare the Gysin edge map with the cup product. `correct` about the elliptic-curve example. Over a characteristic-zero field, \(E\times\mathbf P^1\) is smooth and \(E\times\{0\}\) is a finitely presented effective Cartier divisor, hence Koszul regular with conormal rank one. Its class is pulled back from the point class \(\pm[dt/t]\) on \(\mathbf P^1\), by the divisor calculation below. For \(p=0,q=1\), Künneth identifies the product with \(\pm a\otimes[dt/t]\ne0\) for \(0\ne a\in H^1(E,\mathcal O_E)\). `correct` that the source comparison was absent from the first packet. `wrong` that the net sign remains undecidable with the present material.

## Q3. The decision

Item (2) goes wrong at “the constructions … match.” Use the source’s description of cup product by tensoring morphisms. On \(Z\), write \(\mathbf1=i^{-1}\mathcal O_X\) and represent the two classes by
\[
x:\mathbf1[-q]\longrightarrow K=i^{-1}\Omega^p_{X/S},
\qquad b:\mathbf1\longrightarrow F=\mathcal H_Z^c(\Omega^c_{X/S}).
\]
In 0G88 the tensor is \(x\otimes b\). In 0G76 it is \(x\otimes b[-c]\), since \(R\mathcal H_Z(\Omega^c)=F[-c]\).

To compare the latter with \((x\otimes b)[-c]\), apply the source’s isomorphism \((M\otimes N)[-c]\to M\otimes N[-c]\) to the domain and codomain. In the domain the first factor \(\mathbf1[-q]\) has degree \(q\), giving \((-1)^{qc}\). In the codomain \(K\) is flat and concentrated in degree zero, giving \(+1\). The cup-product footnote gives \(+1\) for the direct identification \(\mathbf1[-q-c]=\mathbf1[-q]\otimes\mathbf1[-c]\). The supported wedge is determined by its action in degree \(c\), the coefficient pairing of 0G88. Thus precisely one factor \((-1)^{qc}\) survives. Remark 0G8A reindexes cohomology without a sign, and 0G77 preserves the cup product on forgetting support.

For an explicit failure, take \(S=\operatorname{Spec}k\) with \(\operatorname{char}k\ne2\), \(X=\mathbf P^2_k\), and \(Z=(X_0=0)\). The plane is smooth, and the line is cut out locally by one nonzerodivisor, so the immersion is finitely presented and Koszul regular with invertible conormal. The vanishing in 0G8A follows. Set \(p=q=c=1\) and \(\alpha=h=\gamma^{0,0}(1)\).

Here the local Koszul formula referenced in 0G86 is not displayed in the paste. Its divisor computation uses the conormal generator \(t\bmod t^2\mapsto dt\) and the resolution \(R\xrightarrow{t}R\), giving the local cohomology fraction \(dt/t\). For \(t_i=X_0/X_i\), differences of these lifts represent \(h\) by \(\pm d\log(X_j/X_i)\) with one common sign. On the triple overlap, writing \(u=X_1/X_0,\ v=X_2/X_0\), its cup square is represented by
\[
d\log u\wedge d\log(v/u)=\frac{du\wedge dv}{uv}.
\]
In \(\Omega^2\simeq\mathcal O(-3)\) this is the monomial \(1/(X_0X_1X_2)\). Every monomial from a double overlap has at least one nonnegative exponent, so this class is nonzero. The printed left side is therefore \(-h^2\) and the right side is \(h^2\), distinct in characteristic different from two.

## Q4. The correction

The signed identity is the natural correction under the printed conventions and retains all the printed hypotheses. The Lean proof body was not supplied for independent checking.

0G8C | stands | false-statement | Item (2) loses the second-factor shift sign, and the nonzero hyperplane cup square on the projective plane detects it.