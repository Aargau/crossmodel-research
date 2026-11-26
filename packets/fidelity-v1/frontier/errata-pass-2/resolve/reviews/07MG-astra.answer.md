### Q1. The claim

The library explicitly says that **07MG itself** is wrong to call the square ringed when the crystalline corners carry \(\mathcal O_{X/S}\) and \(\mathcal O_{Y/S'}\). It proves that the square commutes as a square of topoi, and gives a ringed version using the sheaf \((U,T,\delta)\mapsto\Gamma(U,\mathcal O_U)\) at the crystalline corners.

### Q2. The readers

- **Reader A — correct** that the definition of the vertical arrows decides the issue, and that the \(U\)-projection requires an impossible unital map \(\mathbf F_p\to\mathbf Z/p^2\). **Correct** also about the hypothetical \(T\)-projection. Its pullback of the big Zariski structure sheaf evaluates to \(\Gamma(T,\mathcal O_T)\), and 07IC preserves \(T\), so the resulting square is ringed.
- **Reader A — correct** that the original reader packet omitted the source texts of 07IE and 07IM. The verdict `undecided` and assessment `unclear` are **wrong** on the full packet. The last sentence of 07IE explicitly selects \(U\). The pasted 07IM confirms its current wording, “diagram of topoi.” Its revision history and the reported acknowledgment **cannot be checked** from the excerpts.
- **Reader B — correct** on the \(U\)-projection, the direction and values of the required ring map, the contradiction from preservation of \(1\), and the alternative square using \(T\). The verdict and correction are **correct**. The observation that the earlier definition was only reported is **correct** for the original packet. Item 3 now supplies the definition itself.

### Q3. The decision

07IE defines the structure functor by the rule \((U,T,\delta)/S\mapsto U/S\). The section opening gives \(T\) its divided power morphism to \(S\), which also gives \(U\) its composite map to \(S\). For the printed functor, pulling back the big Zariski structure sheaf gives \(\Gamma(U,\mathcal O_U)\) on a crystalline object. This formula already satisfies sheaf descent, since crystalline open covers restrict to open covers of \(U\) with the corresponding intersections.

Take the identity change of base in 07IC with \(S=S'=\operatorname{Spec}\mathbf Z_p\), \(\mathcal I=(p)\), and \(X=Y=S_0=\operatorname{Spec}\mathbf F_p\), with \(f\) the identity. The base is over \(\mathbf Z_{(p)}\), the scheme diagram commutes, and \(p=0\) on both closed fibres and on \(X,Y\). Use the standard divided powers \(\gamma_n(x)=x^n/n!\) on \((p)\). They descend modulo \(p^2\), since for \(x\in(p^2)\) and \(n\ge1\), \(2n-v_p(n!)\ge2\). Thus \(U=X\hookrightarrow T=\operatorname{Spec}(\mathbf Z/p^2)\) is a divided power thickening over the specified base, with square-zero ideal and \(p^2=0\) on \(T\).

A vertical ringed morphism would induce a unital ring map
\[
h:\Gamma(U,\mathcal O_U)=\mathbf F_p\longrightarrow
\Gamma(T,\mathcal O_T)=\mathbf Z/p^2.
\]
Then \(0=h(p\cdot1)=p\cdot1\ne0\). This rules out even an arbitrary ring map in the required direction. The failed sentence is 07MG’s assertion that “we obtain a commutative diagram of ringed topoi.” Its vertical arrows already fail to exist as ringed morphisms in this example. There is no separate printed proof.

### Q4. The correction

The correction is natural. With the specified arrows, both site composites send an object to the same \(U/S'\), giving the canonical isomorphism of topos composites. Equipping each crystalline corner with the functions on \(U\) also makes that isomorphism compatible with the ring maps.

07MG | stands | false-statement | natural | The printed structure functor selects \(U\), so a vertical ringed morphism would require a unital map from \(\mathbf F_p\) to \(\mathbf Z/p^2\).