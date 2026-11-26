## Q1. The claim

The library identifies a gap in **07FH itself**. After choosing an approximating ring \(A\) by 07FG, the proof asks for global elements of \(\Lambda\) mapping into \(A\) with prescribed differential and parameter properties. The library constructs \(A\) to admit those choices and proves all three printed conclusions.

## Q2. The readers

**Reader A.** `correct` that the complaint concerns the proof, that the library proves the full statement, and that failure for one member does not exclude a suitable member. `wrong` to locate the disputed choice in both proofs. The two instructions to choose global elements occur in 07FH, and 07FG’s statement promises neither choice. The claim about missing proofs was `correct` for item 1. With the full packet, 07FH’s proof is present and 07FG’s proof is absent. `correct` that the library’s interpretation of “essentially smooth” is reasonable here. The map constructed is even étale. `cannot check` from the excerpts whether Stacks defines the term elsewhere.

**Reader B.** `correct` that a later stage can work, that the repair retains the finite-subset condition and all three conclusions, and that it imposes no residue-field restriction. The absence claim was `correct` for item 1. Items 2 and 3 now supply both texts B requested. For both readers, `undecided` is `wrong` on the full packet, while `proof-gap` and `natural` are `correct`.

## Q3. The decision

Choosing \(A\) containing \(E\) is justified by filteredness. The first unsupported sentence begins “Pick \(\lambda_1,\ldots,\lambda_t\in\Lambda\)”. Lemma 07E6 **assumes** the differential-basis condition. The second is “Thus we can choose further elements” mapping into \(A\) and giving fibre parameters. Each inference can fail.

In both examples take \(k=\mathbf F_p\) and \(\Lambda=k[x,y]\), Noetherian and geometrically regular since it remains a polynomial ring after field extension. Both residue fields below are finitely generated, so 07E1 gives the finiteness required by 07FG. The section opening imposes no inseparability hypothesis.

- **Differentials.** Take the prime \(\mathfrak q=(0)\), \(n=1\), \(B=\bar\Lambda=k(x,y)\), \(t=x/y\), \(A=k(t)\), and \(E=\{t\}\). The field \(A\) is Artinian local and essentially of finite type, \(B\) is flat over it, and both maximal ideals vanish. But \(k[x,y]\cap k(t)=k\). Indeed, substituting \(x=ty\) gives a polynomial in \(y\) over \(k(t)\) whose constant coefficient belongs to \(k\); since \(y\) is transcendental over \(k(t)\), that coefficient is the whole polynomial whenever its value lies in \(k(t)\). Thus every eligible global element has differential zero, whereas \(\Omega_{A/k}=A\,dt\).
- **Parameters.** Take the prime \(\mathfrak q=(x)\), \(n=2\), and \(B=k(y)[x]/(x^2)\). Put \(\epsilon=x/y\), \(A=k[\epsilon]\subset B\), and \(E=\{\epsilon\}\). This dual-number algebra is Artinian local of finite type, \(\epsilon B=xB\), and \(B=A\otimes_k k(y)\) is free over \(A\). Its stage residue field is \(k\), so the first basis is empty and the fibre is \(\Lambda_{(x)}\). A global polynomial reduces to \(g_0(y)+xg_1(y)\). Membership in \(A\) requires \(g_0\in k\) and \(yg_1\in k\), forcing \(g_1=0\). Every eligible element of \((x)\) therefore vanishes modulo \(x^2\), whereas a parameter must survive there.

In each case \(A\subset B\) itself gives a two-member filtered family satisfying 07FG, since \(B\) too is essentially of finite type. The printed **conclusion** holds in both examples with \(\varphi\) the identity and \(D=B\).

## Q4. The correction

`natural`. The global-stage result in item 4 supplies the missing control. For a coefficient-field lift \(\sigma(f)=a/s\) in \(B\), write \(\alpha=\bar s\ne0\) in the residue field. For a \(p\)-power \(P\ge n\), Frobenius kills the nilpotent difference \(s-\sigma(\alpha)\). Thus \(s^P\) and \(as^{P-1}\) map to coefficient-field elements with residues \(\alpha^P\) and \(f\alpha^P\), whose ratio recovers \(f\).

The resulting stage contains \(E\), global elements whose residues generate its field, and global generators of \(\mathfrak q\Lambda_{\mathfrak q}\). The residue generators supply a differential basis by taking a subset. After 07E6, the global ideal generators supply fibre parameters by taking a basis modulo the square of the fibre maximal ideal. Appending these parameters preserves flatness by the local flatness criterion and gives clause (1). The localized map then factors through the stage. The residue extension is finite separable by finite generation and vanishing relative differentials, and faithfully flat descent, 07DT and 00U6 give the étale first arrow. This uses the global-stage result as stated in item 4; its Lean proof is not pasted.

07FH | stands | proof-gap | natural | The printed proof assumes global representatives that a 07FG stage can lack, and constructing a suitable stage proves the full statement.