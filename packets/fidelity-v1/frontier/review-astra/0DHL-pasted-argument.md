# 0DHL: an argument supplied by Justin, 25 November 2026

Provenance: pasted into the supervisor session by Justin. The first paragraph is his own
statement of the claim. The rest was written by another model; which one was not stated. The
supervisor's check of it is in `FINDINGS.md`, section F, "0DHL to 0DHN, checked again".

## The claim (Justin)

For the Čech nerve \(a:U_\bullet\to X\) of this blowup, the map on degree-two étale cohomology
with constant discrete \(\underline{\mathbf Q}\) coefficients is \(0\to\mathbf Q\). An
isomorphism \(K\to Ra_*a^{-1}K\) would induce an isomorphism on those groups.

## The reply (another model, as pasted)

Yes, that refutes the statement as written, not just the proof.

If $K \to Ra_* a^{-1} K$ were an isomorphism in $D^+(X_{\text{étale}})$ for
$K = \underline{\mathbf{Q}}$, applying $R\Gamma(X_{\text{étale}}, -)$ and using the composition
of derived functors $R\Gamma(X_{\text{étale}}, -) \circ Ra_* \simeq R\Gamma(U_{\text{étale}}, -)$
would yield an isomorphism in every degree:

$$H^q_{\text{ét}}(X, \underline{\mathbf{Q}}) \xrightarrow{\sim} H^q_{\text{ét}}(U_\bullet, a^{-1}\underline{\mathbf{Q}}).$$

Since pullback preserves constant sheaves, $a^{-1}\underline{\mathbf{Q}} = \underline{\mathbf{Q}}_{U_\bullet}$.
Having $0 \to \mathbf{Q}$ in degree $q = 2$ therefore rules out $K \to Ra_* a^{-1}K$ being an
isomorphism, confirming that the omitted torsion hypothesis in Lemma 85.36.3 is genuinely
necessary rather than just an artifact of how Lemma 84.8.2 is stated.

The mechanism matches what happens in the Čech-to-derived spectral sequence
$E_1^{p,q} = H^q_{\text{ét}}(U_p, \underline{\mathbf{Q}}) \Rightarrow H^{p+q}_{\text{ét}}(U_\bullet, \underline{\mathbf{Q}})$.
On a normal connected base $X$, $H^q_{\text{ét}}(X, \underline{\mathbf{Q}}) = 0$ for all $q > 0$,
and the same holds for a smooth blowup $U_0 = \tilde{X}$. When the exceptional divisor $E$ has
$H^1_{\text{ét}}(E, \underline{\mathbf{Q}}) = \mathbf{Q}$ (for instance, a nodal rational curve or
a cycle of $\mathbf{P}^1$'s), the fiber product $U_1 = \Delta \cup_{\Delta_E} (E \times E)$ picks
up $H^1_{\text{ét}}(U_1, \underline{\mathbf{Q}}) = \mathbf{Q}$ via Mayer-Vietoris, and that class
survives to $E_2^{1,1} = \mathbf{Q}$ in $H^2_{\text{ét}}(U_\bullet, \underline{\mathbf{Q}})$
because the alternating differential
$d^1: H^1(U_1, \underline{\mathbf{Q}}) \to H^1(U_2, \underline{\mathbf{Q}})$ vanishes on $(a, -a)$.

## The supervisor's notes on it

Holds. Steps the reply leaves implicit, each checked by hand:

1. $H^1(E \times E, \mathbf{Q}) = \mathbf{Q}^2$, with restriction to the diagonal given by the
   sum. There is no Künneth formula or proper base change to quote for $\mathbf{Q}$
   coefficients on a non-normal scheme. From the normalization
   $\nu : \mathbf{P}^1 \times \mathbf{P}^1 \to E \times E$ and
   $0 \to \mathbf{Q} \to \nu_*\mathbf{Q} \to Q \to 0$: $H^1(E \times E, \mathbf{Q}) = H^0(Q)$,
   which is the functions on the four points over (node, node), modulo constants, subject to
   one linear condition. Two dimensions.
2. Mayer–Vietoris for the closed cover $U_1 = \Delta \cup (E \times E)$ then gives
   $H^1(U_1, \mathbf{Q}) = \ker(\mathbf{Q}^2 \to \mathbf{Q}) = \mathbf{Q}$, spanned by
   $pr_1^*\alpha - pr_2^*\alpha$.
3. $d_1$ of that class is
   $(\alpha_2 - \alpha_3) - (\alpha_1 - \alpha_3) + (\alpha_1 - \alpha_2) = 0$, and
   $E_1^{0,1} = H^1(\tilde X, \mathbf{Q}) = 0$, so $E_2^{1,1} = \mathbf{Q}$.
4. Nothing kills it later: $d_2$ lands in $E_2^{3,0}$, which is zero because every $U_p$ is
   connected, so the row $q = 0$ is $\mathbf{Q} \to \mathbf{Q} \to \cdots$ with maps
   $0, 1, 0, 1, \ldots$ and is exact in positive degrees.

Two remarks. "Smooth blowup" should be "a resolution with regular total space"; in the
library's example one blowup of the closed point suffices. And for the library's $X$, the
vanishing of $H^2(X, \mathbf{Q})$ needs no normality: $X$ is strictly henselian local.
