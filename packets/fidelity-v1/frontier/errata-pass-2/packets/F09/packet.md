# Claimed errors in the Stacks Project: try to defeat each claim

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Below are several tags. For each you get the Stacks statement as printed, the opening of its
section (standing assumptions usually live there), and excerpts of what the library's
documentation says: docstrings, and in places the short comment the library attaches to its
tag attribute. The excerpts are cut from longer text and may begin or end mid-sentence.

Your job is to attack the library's claim, not to agree with it. Things to try on every one:
does a definition or a standing convention of the Stacks Project already exclude the claimed
counterexample? Is the counterexample really an instance of the hypotheses? Does the printed
sentence, read as a mathematician would read it, assert what the library says it asserts? Is
the library's correction the natural one, or a weaker theorem than the source intended? Do the
mathematics yourself where you can; do not fill a gap from memory without saying so.

## Answer format

Start with one line per tag, in the order given, exactly in this form:

    TAG | VERDICT | KIND | CORRECTION | one sentence

VERDICT is about the alleged error. It is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it cannot be decided from what is pasted; say what is missing;
- `not-a-claim`: the excerpts do not actually say the source is wrong about this tag (for
  example they say no correction is needed, or the remark concerns a different tag, or the
  library's own earlier statement).

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

CORRECTION is a separate verdict on what the library proves instead, whatever the first
verdict was. It is one of:

- `natural`: the library's statement, as far as the excerpts describe it, is the right repair
  (or is simply what the source means);
- `weaker`: it is true but gives up more than the fault requires, or more than the source
  intended;
- `wrong`: the library's statement is itself false, or does not repair the fault;
- `unclear`: the excerpts do not say enough to judge it;
- `none`: no corrected statement is involved (use this with `not-a-claim`).

After those lines, give for each tag at most 70 words of reasons: the decisive point, and what
you could not check. Where the verdict is `fails`, name the specific error in the library's
claim. Keep the whole answer under about 1,500 words. Do not forecast and do not propose
procedure.

Tags in this packet, in order: 0FUU, 0G7I, 0GAA, 0FZ4, 0G7U, 0A3H, 0G5J, 0GEU, 0BIH, 0EFI, 0FIF, 0FV4, 0FXE

## Tag 0FUU (derham-lemma-comparison-general)

<<<<< BEGIN Stacks text as printed, tag 0FUU >>>>>
\begin{lemma}
\label{lemma-comparison-general}
With notation as in More on Morphisms, Lemma \ref{more-morphisms-lemma-blowup}
for $a \geq 0$ we have
\begin{enumerate}
\item the map
$\Omega^a_{X/S} \to b_*\Omega^a_{X'/S}$ is an isomorphism,
\item the map $\Omega^a_{Z/S} \to p_*\Omega^a_{E/S}$ is an isomorphism,
\item the map $Rb_*\Omega^a_{X'/S} \to i_*Rp_*\Omega^a_{E/S}$ is an isomorphism
on cohomology sheaves in degree $\geq 1$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0FUU >>>>>

<<<<< BEGIN opening of the section that contains tag 0FUU >>>>>
\section{Blowing up and de Rham cohomology}
\label{section-blowing-up}

\noindent
Fix a base scheme $S$, a smooth morphism $X \to S$, and a closed subscheme
$Z \subset X$ which is also smooth over $S$. Denote $b : X' \to X$
the blowing up of $X$ along $Z$. Denote $E \subset X'$ the exceptional
divisor. Picture
<<<<< END opening of the section that contains tag 0FUU >>>>>

<<<<< BEGIN library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, comment on the tag attribute (excerpt) >>>>>
corrected form, clause (1): Ω^a_{X/S} ⟶ b_*Ω^a_{X'/S} is an isomorphism for every a ≥ 0, for f smooth and i a closed immersion of a scheme smooth over S whose image has EMPTY INTERIOR in X. The interior hypothesis is a correction: as stated (any closed immersion of S-smooth schemes) the clause is false when Z contains a nonempty open of X — for S = X = Z = Spec k the blowup is empty and 𝒪_X ⟶ 0 is not an isomorphism (counterexample Stacks.DeRham.exists_smooth_not_isIso_formsDirectImage, untagged). The blowup is AlgebraicGeometry.blowUpToBase i.ker
<<<<< END library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, comment on the tag attribute (excerpt) >>>>>
corrected form, clause (2): Ω^a_{Z/S} ⟶ p_*Ω^a_{E/S} is an isomorphism for every a ≥ 0, for f smooth and i a closed immersion of a scheme smooth over S whose image has EMPTY INTERIOR in X; E is the exceptional divisor of AlgebraicGeometry.blowUpToBase i.ker and p is AlgebraicGeometry.exceptionalDivisorToCentre i. The interior hypothesis is a correction: as stated the clause is false when Z contains a nonempty open of X — for S = X = Z = Spec k, E is empty and 𝒪_Z ⟶ 0 is not an isomorphism (counterexample Stacks.DeRham.exists_smooth_not_isIso_formsDirectImageComparison_blowUpToBase, untagged)
<<<<< END library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, declaration docstring (excerpt) >>>>>
/-- **[Stacks, Tag 0FUU], clause (1), in corrected form.** Let `f : X ⟶ S` be smooth, let `i : Z ⟶ X` be a closed immersion with `Z` smooth over `S` and with image of empty interior in `X`, and let `b : X' ⟶ X` be the blowing up of `X` along `Z`. Then for every `a ≥ 0` the canonical map `Ω^a_{X/S} ⟶ b_*Ω^a_{X'/S}` is an isomorphism. The hypothesis on the interior is a correction of the source. The source states the clause for every closed immersion of schemes smooth over `S`, and it is false when `Z` contains a non-empty open subset of `X`: for `S = X = Z = Spec k` the blowup is empty, and `𝒪_X ⟶ 0` is not an isomorphism (`Stacks.DeRham.exists_smooth_not_isIso_formsDirectImage`). The proof is the source's: the étale-local reduction to the coordinate model ([Stacks, Tag 0FUE]), with clause (1) of [Stacks, Tag 0FUR] there. Empty interior is exactly what makes the codimension `n ≥ 1` on every chart. -/
<<<<< END library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, declaration docstring (excerpt) >>>>>
/-- **[Stacks, Tag 0FUU], clause (2), in corrected form.** Let `f : X ⟶ S` be smooth, let `i : Z ⟶ X` be a closed immersion with `Z` smooth over `S` and with image of empty interior in `X`, let `E` be the exceptional divisor of the blowing up of `X` along `Z`, and let `p : E ⟶ Z` be its structure morphism. Then for every `a ≥ 0` the canonical map `Ω^a_{Z/S} ⟶ p_*Ω^a_{E/S}` is an isomorphism. As in clause (1), the hypothesis on the interior corrects the source: for `S = X = Z = Spec k` the exceptional divisor is empty and `𝒪_Z ⟶ 0` is not an isomorphism (`Stacks.DeRham.exists_smooth_not_isIso_formsDirectImageComparison_blowUpToBase`). The proof is the étale-local reduction of the source to clause (2) of [Stacks, Tag 0FUR], on the exceptional divisor of the coordinate model. -/
<<<<< END library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, module docstring (excerpt) >>>>>
with `Z` smooth over `S`, and let `b : X' ⟶ X` be the blowing up of `X` along `Z`. This file carries the étale-local reduction of [Stacks, Tag 0FUU] to the coordinate model of Section 50.16, following the source's proof. The charts are `Stacks.DeRham.BlowupEtaleChart`, which come from [Stacks, Tag 0FUE]. Invertibility of a map of modules is local on the target. On a chart the situation is the étale base change of the coordinate model, so the comparison maps transfer by `Stacks.DeRham.isIso_formsDirectImageComparison_of_isPullback`. Off the centre the blowing-up morphism is an isomorphism. ## Main results * `Stacks.DeRham.BlowupEtaleChart.isIso_formsDirectImageComparison_restrict`: clause (1) on a chart, from clause (1) for the coordinate model. * `Stacks.DeRham.isIso_formsDirectImageComparison_blowUpToBase_of_coordinate`: clause (1) for a centre with empty interior, from clause (1) of [Stacks, Tag 0FUR] for every coordinate model with `1 ≤ n`. * `Stacks.DeRham.isIso_formsDirectImageComparison_blowUpToBase`: **[Stacks, Tag 0FUU], clause (1)**, corrected: for a centre with empty interior. * `Stacks.DeRham.BlowupEtaleChart.isPullback_exceptionalOverCentreMap`: on a chart, the part of the exceptional divisor over the centre is the base change of the coordinate exceptional divisor. * `Stacks.DeRham.isIso_formsDirectImageComparison_exceptionalDivisorToCentre`: **[Stacks, Tag 0FUU], clause (2)**, corrected: for a centre with empty interior. ## The correction Clauses (1) and (2) are false as stated when the centre contains a non-empty open subset of `X`. The counterexample is `Stacks.DeRham.exists_smooth_not_isIso_formsDirectImageComparison_blowUpToBase` in `StacksFrontier.AlgebraicGeometry.DeRham.BlowupFormsDirectImageCodimensionZero`. Both clauses are proved under the hypothesis `interior (Set.range i.base) = ∅`. Clause (3) needs no correction. ## References * [Stacks Project, Tag 0FUU](https://stacks.math.columbia.edu/tag/0FUU) * [Stacks Project, Tag 0FUR](https://stacks.math.columbia.edu/tag/0FUR) * [Stacks Project, Tag 0FUE](https://stacks.math.columbia.edu/tag/0FUE) -/
<<<<< END library documentation on tag 0FUU, from BlowupSmoothCentreForms.lean, module docstring (excerpt) >>>>>

## Tag 0G7I (perfect-remark-support-c-equations)

<<<<< BEGIN Stacks text as printed, tag 0G7I >>>>>
\begin{remark}
\label{remark-support-c-equations}
Let $X$ be a scheme. Let $f_1, \ldots, f_c \in \Gamma(X, \mathcal{O}_X)$.
Denote $Z \subset X$ the closed subscheme cut out by $f_1, \ldots, f_c$.
For $0 \leq p < c$ and $1 \leq i_0 < \ldots < i_p \leq c$ we denote
$U_{i_0 \ldots i_p} \subset X$ the open subscheme where
$f_{i_0} \ldots f_{i_p}$ is invertible. For any $\mathcal{O}_X$-module
$\mathcal{F}$ we set
$$
\mathcal{F}_{i_0 \ldots i_p} =
(U_{i_0 \ldots i_p} \to X)_*(\mathcal{F}|_{U_{i_0 \ldots i_p}})
$$
In this situation the {\it extended alternating {\v C}ech complex}
is the complex of $\mathcal{O}_X$-modules
\begin{equation}
\label{equation-extended-alternating}
0 \to \mathcal{F} \to
\bigoplus\nolimits_{i_0} \mathcal{F}_{i_0} \to
\ldots \to
\bigoplus\nolimits_{i_0 < \ldots < i_p} \mathcal{F}_{i_0 \ldots i_p} \to
\ldots \to \mathcal{F}_{1 \ldots c} \to 0
\end{equation}
where $\mathcal{F}$ is put in degree $0$. The maps are constructed as
follows. Given
$1 \leq i_0 < \ldots < i_{p + 1} \leq c$ and $0 \leq j \leq p + 1$ we
have the canonical map
$$
\mathcal{F}_{i_0 \ldots \hat i_j \ldots i_{p + 1}} \to
\mathcal{F}_{i_0 \ldots i_p}
$$
coming from the inclusion
$U_{i_0 \ldots i_p} \subset U_{i_0 \ldots \hat i_j \ldots i_{p + 1}}$.
The differentials in the extended alternating complex use these
canonical maps with sign $(-1)^j$.
\end{remark}
<<<<< END Stacks text as printed, tag 0G7I >>>>>

<<<<< BEGIN opening of the section that contains tag 0G7I >>>>>
\section{Cohomology with support in a closed subset}
\label{section-cohomology-support}

\noindent
We elaborate on the material in Cohomology, Sections
\ref{cohomology-section-cohomology-support} and
\ref{cohomology-section-cohomology-support-bis} for schemes
and quasi-coherent modules.
<<<<< END opening of the section that contains tag 0G7I >>>>>

<<<<< BEGIN library documentation on tag 0G7I, from OpenDirectImagePullback.lean, module docstring (excerpt) >>>>>
/-! # The termwise Čech base change of Tag 0G7U is invertible on quasi-coherent modules Let `g : X' ⟶ X` be a morphism of schemes, `f₁, …, f_c ∈ Γ(X, 𝒪_X)` and `f'ᵢ = g^♯(fᵢ)`. The comparison `(ℱ')^• = g^*ℱ^•` of the two extended alternating Čech complexes that [Stacks, Tag 0G7U] asserts is built in `StacksFrontier/AlgebraicGeometry/Perfect/SupportClosedSubset/CechBaseChange.lean`: `Stacks.Perfect.CechBaseChange.restrictedModuleBaseChange` termwise, `prodTermBaseChange` at the product terms and `cplxBaseChange` as the map of complexes. This file contributes the one thing that chain does not state: those comparisons are **isomorphisms** when `ℱ` is quasi-coherent — termwise, at the product terms, and as a map of complexes. That is the hypothesis under which the *first* diagram of [Stacks, Tag 0G7U] is asserted — the second needs only the map — so it is an input to assertion (1). The complex-level statement is the load-bearing one: it is what makes the remark's `(ℱ')^• = g^*ℱ^•` an identification rather than a comparison, and so what lets the first diagram's top arrow be the [Stacks, Tag 0G78] map in degree `c` rather than a Čech-level stand-in. ## Main results * `Stacks.Perfect.CechBaseChange.isIso_restrictedModuleBaseChange` — termwise. * `Stacks.Perfect.CechBaseChange.isIso_prodTermBaseChange` — at the product terms. * `Stacks.Perfect.CechBaseChange.isIso_cplxBaseChange` — the comparison of complexes `g^*(ℱ^•) ⟶ (g^*ℱ)^•` is an isomorphism, which is the corrected form of the note `(ℱ')^• = g^*ℱ^•` of [Stacks, Tag 0G7U]. The note is stated there for an arbitrary `𝒪_X`-module and is false in that generality: `Stacks.Perfect.CechBaseChangeCounterexample.not_isIso_cplxBaseChange_f_one` (`CechBaseChangeCounterexample.lean`) gives a non-quasi-coherent `ℱ` for which the comparison is not an isomorphism in degree `1`, and for which the two complexes are not isomorphic at all (`isEmpty_iso_cplx`). ## Implementation notes No flatness of `g` is needed, and that is the point: [Stacks, Tag 0G7U] assumes none, so every `isIso_baseChangeNatTrans_of_flat` in the repository is unusable here, and the two unconditional results — `Stacks.AlgebraicGeometry.AffineBaseChange.isIso_baseChangeNatTrans_restrictSquare` and `Stacks.AlgebraicGeometry.PushforwardRegularity.OpenBaseChange.isIso_baseChangeNatTrans_pullback` — are the transpose orientation, with the open immersion the morphism one pulls *back* along. What applies instead is [Stacks, Tag 02KG] assertion 3 for an **affine** right-hand morphism, which holds over an arbitrary base: `Stacks.AlgebraicGeometry.AffineBaseChangeLocality.isIso_baseChangeNatTrans`. Its hypotheses are all available here. The square is cartesian by `AlgebraicGeometry.isPullback_morphismRestrict`, whose orientation matches `Stacks.Perfect.OpenPushRestrictBaseChange.restrictSquare` on the nose — the two are proofs of the same equation, so they are the same term. The right-hand morphism is affine because a principal-open intersection is the principal open of the product of the equations, which is `Stacks.Perfect.CechDerivedSupport.isAffineHom_equationsOpen_ι`. And the coefficient module stays quasi-coherent under restr
<<<<< END library documentation on tag 0G7I, from OpenDirectImagePullback.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0G7I, from OpenDirectImagePullback.lean, module docstring (excerpt) >>>>>
/-- **The comparison of the two extended alternating Čech complexes is an isomorphism for quasi-coherent `ℱ`.** This is the corrected form of the note `(ℱ')^• = g^*ℱ^•` of [Stacks, Tag 0G7U], as an isomorphism of complexes rather than only a morphism — which is what the remark's first diagram needs, and what lets its top arrow be identified with the [Stacks, Tag 0G78] map in degree `c` rather than with a Čech-level comparison. The remark states the note for an arbitrary `𝒪_X`-module `ℱ`, and in that generality it is false: `Stacks.Perfect.CechBaseChangeCounterexample.not_isIso_cplxBaseChange_f_one` takes `k` a field, `g : 𝔸¹_k ⟶ 𝔸²_k` the diagonal, the single equation `x`, and `ℱ` the extension by zero of `𝒪` from `D(y)`, and shows that this comparison is not an isomorphism in degree `1` (`Stacks.Perfect.CechBaseChangeCounterexample.isEmpty_iso_cplx`: the two complexes are not isomorphic by any isomorphism). The quasi-coherence hypothesis is therefore needed here; it is the hypothesis under which the remark's first diagram is asserted. A morphism of complexes is invertible as soon as every component is (`HomologicalComplex.Hom.isIso_of_components`); here the degree-`0` component is the identity and the rest is `isIso_prodTermBaseChange`. No flatness on `g`. -/
<<<<< END library documentation on tag 0G7I, from OpenDirectImagePullback.lean, module docstring (excerpt) >>>>>

## Tag 0GAA (local-cohomology-lemma-vanishing-coh-almost-projective)

<<<<< BEGIN Stacks text as printed, tag 0GAA >>>>>
\begin{lemma}
\label{lemma-vanishing-coh-almost-projective}
With $q_0 = q(S)$ and $d = d(S)$ as above, suppose we have
integers $n \geq c \geq 0$, an $(A, n, c)$-module $M$,
an index $i \in \{0, 1, \ldots, d\}$, and an integer $q$.
Then we distinguish the following cases
\begin{enumerate}
\item In the case $i = d \geq 1$ and $q \geq q_0$ we have
$H^d(X, p^*M(q)) = 0$.
\item In the case $i = d - 1 \geq 1$ and $q \geq q_0$ we have
$H^{d - 1}(X, p^*M(q)) = 0$.
\item In the case $d - 1 > i > 0$ and $q \geq q_0 + (d - 1 - i)c$
the map
$H^i(X, p^*M(q)) \to H^i(X, p^*M(q - (d - 1 - i)c))$
is zero.
\item In the case $i = 0$, $d \in \{0, 1\}$, and $q \geq q_0$, there
is a surjection
$$
I^qM \longrightarrow H^0(X, p^*M(q))
$$
\item In the case $i = 0$, $d > 1$, and $q \geq q_0 + (d - 1)c$ the map
$$
H^0(X, p^*M(q)) \to H^0(X, p^*M(q - (d - 1)c))
$$
has image contained in the image of the canonical map
$I^{q - (d - 1)c}M \to H^0(X, p^*M(q - (d - 1)c))$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0GAA >>>>>

<<<<< BEGIN opening of the section that contains tag 0GAA >>>>>
\section{A bit of uniformity, III}
\label{section-uniform}

\noindent
In this section we fix a Noetherian ring $A$ and an ideal $I \subset A$.
Our goal is to prove Lemma \ref{lemma-bound-two-term-complex} which we will
use in a later chapter to solve a lifting problem, see
Algebraization of Formal Spaces, Lemma
\ref{restricted-lemma-get-morphism-general-better}.

\medskip\noindent
Throughout this section we denote
$$
p : X \to \Spec(A)
$$
the blowing up of $\Spec(A)$ in the ideal $I$. In other words, $X$ is the
$\text{Proj}$ of the Rees algebra $\bigoplus_{n \geq 0} I^n$. We also consider
the fibre product
$$
\xymatrix{
Y \ar[r] \ar[d] & X \ar[d]^p \\
\Spec(A/I) \ar[r] & \Spec(A)
}
$$
Then $Y$ is the exceptional divisor of the blowup and hence
an effective Cartier divisor on $X$ such that
$\mathcal{O}_X(-1) = \mathcal{O}_X(Y)$. Since taking $\text{Proj}$
commutes with base change we have
$$
Y = \text{Proj}(\bigoplus\nolimits_{n \geq 0} I^n/I^{n + 1}) = \text{Proj}(S)
$$
where $S = \text{Gr}_I(A) = \bigoplus_{n \geq 0} I^n/I^{n + 1}$.

\medskip\noindent
We denote
$d = d(S) = d(\text{Gr}_I(A)) = d(\bigoplus_{n \geq 0} I^n/I^{n + 1})$
the maximum of the dimensions of the fibres of $p$
(and we set it equal to $0$ if $X = \emptyset$).
This is well defined. In fact, we have
\begin{enumerate}
\item $d \leq t - 1$ if $I = (a_1, \ldots, a_t)$ since then
$X \subset \mathbf{P}^{t - 1}_A$, and
\item $d$ is also the maximal dimension of the fibres of
$\text{Proj}(S) \to \Spec(S_0)$ provided that $Y$
is nonempty and $d = 0$ if $Y = \emptyset$
(equivalently $S = 0$, equivalently $I = A$).
\end{enumerate}
Hence $d$ only depends on the isomorphism class of $S = \text{Gr}_I(A)$.
Observe that $H^i(X, \mathcal{F}) = 0$ for every coherent
$\mathcal{O}_X$-module $\mathcal{F}$ and $i > d$ by
Cohomology of Schemes, Lemmas
\ref{coherent-lemma-higher-direct-images-zero-above-dimension-fibre} and
\ref{coherent-lemma-quasi-coherence-higher-direct-images-application}.
Of course the same is true
<<<<< END opening of the section that contains tag 0GAA >>>>>

<<<<< BEGIN library documentation on tag 0GAA, from PullbackCohomology.lean, comment on the tag attribute (excerpt) >>>>>
clause (4), surjectivity onto H⁰(X, p^*M(q)) for i = 0, d ≤ 1, q ≥ q₀; corrected: the source is I^q ⊗_A M, not the submodule I^qM, for which this is false
<<<<< END library documentation on tag 0GAA, from PullbackCohomology.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GAA, from PullbackCohomology.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0GAA, clause (4).** For an `(A, n, c)`-module `M`, in the case `i = 0`, `d ∈ {0, 1}` and `q ≥ q₀` the canonical map `I^q ⊗_A M → H⁰(X, p^*M(q))` is surjective. The long exact sequence of `0 → ℱ → p^*K → 𝒢 → 0` makes `H¹(X, p^*K(q)) → H¹(X, 𝒢(q))` surjective, since `H²(X, ℱ(q)) = 0` for `d ≤ 1`; its source vanishes, by clause (1) if `d = 1` and because `d` bounds the fibre dimensions if `d = 0`. So `H¹(X, 𝒢(q)) = 0` and the long exact sequence of `0 → 𝒢 → (𝒪_{Yₙ})^{⊕r} → p^*M → 0` makes `H⁰(X, (𝒪_{Yₙ})^{⊕r}(q)) → H⁰(X, p^*M(q))` surjective; for `q ≥ q₀` the source is `(I^q/I^{q+n})^{⊕r}` by Tag 0GA7(2), and the composite with it factors through `I^q ⊗_A M` by `ANCPresentation.freeTensor_surjective`. The Stacks Project writes the source `I^qM`. Read as the submodule `I^q·M` of `M` the clause is false: for `A = ℤ`, `I = (2)` (so the blowing up is an isomorphism, `d = 0`, `q₀ = 0`), `n = 1`, `c = 0` and `M = A ⧸ I`, at `q = 1` that submodule is `0` while Tag 0GA7(2) gives `H⁰(X, p^*M(1)) = H⁰(X, 𝒪_{Y₁}(1)) = I/I² ≅ ℤ/2`. What the proof produces, and what is formalized, is the surjection out of `I^q ⊗_A M = (I^q/I^{q+n}) ⊗_A M`, which agrees with `I^q/I^{q+n}` for `M = A ⧸ Iⁿ` as Tag 0GA7(2) demands. -/
<<<<< END library documentation on tag 0GAA, from PullbackCohomology.lean, declaration docstring (excerpt) >>>>>

## Tag 0FZ4 (equiv-lemma-split-complex-regular)

<<<<< BEGIN Stacks text as printed, tag 0FZ4 >>>>>
\begin{lemma}
\label{lemma-split-complex-regular}
Let $X$ be a regular Noetherian scheme of dimension $d < \infty$.
Let $K \in D^b_{\textit{Coh}}(\mathcal{O}_X)$ and $a \in \mathbf{Z}$.
If $H^i(K) = 0$ for $a < i < a + d$, then
$K = \tau_{\leq a}K \oplus \tau_{\geq a + d}K$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FZ4 >>>>>

<<<<< BEGIN opening of the section that contains tag 0FZ4 >>>>>
\section{Resolutions and bounds}
\label{section-tricks-smooth}

\noindent
The diagonal of a smooth proper scheme has a nice resolution.
<<<<< END opening of the section that contains tag 0FZ4 >>>>>

<<<<< BEGIN library documentation on tag 0FZ4, from CohomologyGapSplittingRegular.lean, comment on the tag attribute (excerpt) >>>>>
corrected statement, under exactly the source's hypotheses: the source's form `K = τ^{≤ a} K ⊕ τ^{≥ a + d} K` is false at `d = 0` (`not_forall_nonempty_iso_biprod_truncLE_truncGE_of_dim_zero`), so it is concluded for `0 < d`, together with the form `K = τ^{≤ a + d - 1} K ⊕ τ^{≥ a + d} K`, which holds for every `d` and agrees with the source's for `0 < d`
<<<<< END library documentation on tag 0FZ4, from CohomologyGapSplittingRegular.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FZ4, from CohomologyGapSplitting.lean, declaration docstring (excerpt) >>>>>
/-- **[Stacks, Tag 0FZ4].** Let `X` be a regular Noetherian scheme of finite dimension `d`, with `0 < d`. Let `K` be a bounded complex of `𝒪_X`-modules with coherent cohomology and let `a` be an integer such that `H^i(K) = 0` for `a < i < a + d`. Then `K = τ^{≤ a} K ⊕ τ^{≥ a + d} K`. This is `exists_iso_biprod_truncLE_truncGE` together with the identification `τ^{≤ a + d - 1} K = τ^{≤ a} K`, which holds because the gap hypothesis makes `τ^{≤ a + d - 1} K` concentrated in degrees `≤ a`. The `Hom`-vanishing of [Stacks, Tag 0FZ3] part (2) that the splitting consumes is supplied by `AlgebraicGeometry.forall_separatedCohomologyHomVanishing`, so no hypothesis beyond the source's — and `0 < d`, without which the source's statement is false — is assumed. -/
<<<<< END library documentation on tag 0FZ4, from CohomologyGapSplitting.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FZ4, from CohomologyGapSplittingRegular.lean, module docstring (excerpt) >>>>>
/-! # The cohomology-gap splitting on a regular scheme, and its dimension-zero case [Stacks, Tag 0FZ4] says: let `X` be a regular Noetherian scheme of dimension `d < ∞`, let `K ∈ D^b_{Coh}(𝒪_X)` and `a ∈ ℤ`; if `H^i(K) = 0` for `a < i < a + d`, then `K = τ^{≤ a} K ⊕ τ^{≥ a + d} K`. The source's proof begins with `τ^{≤ a} K = τ^{≤ a + d - 1} K`, which holds for `d ≥ 1` but not for `d = 0`, and the statement itself fails at `d = 0`: on the spectrum of a field, a regular Noetherian scheme of dimension `0`, the structure sheaf placed in degree `a` satisfies the empty gap condition, but both `τ^{≤ a}` and `τ^{≥ a}` keep its degree-`a` cohomology, so the claimed sum would have `𝒪_X ⊕ 𝒪_X` where the complex has `𝒪_X`. This file proves that failure, and proves the corrected statement: under exactly the source's hypotheses, `K ≅ τ^{≤ a + d - 1} K ⊕ τ^{≥ a + d} K` for every `d`, and `K ≅ τ^{≤ a} K ⊕ τ^{≥ a + d} K` for `0 < d`. The connecting morphism of the truncation triangle vanishes by [Stacks, Tag 0FZ3] (2), `AlgebraicGeometry.separatedCohomologyHomVanishing`. ## Main results * `AlgebraicGeometry.exists_iso_biprod_truncations_of_isRegular`: [Stacks, Tag 0FZ4], corrected at `d = 0`. * `AlgebraicGeometry.not_nonempty_iso_biprod_self_of_iso_unit`: on a nonempty scheme a module isomorphic to `𝒪_X` is not isomorphic to its own direct square. * `AlgebraicGeometry.not_nonempty_iso_biprod_truncLE_truncGE_singleFunctor_unit`: the structure sheaf in degree `a` is not `τ^{≤ a} ⊕ τ^{≥ a}` of itself. * `AlgebraicGeometry.not_forall_nonempty_iso_biprod_truncLE_truncGE_of_dim_zero`: the statement of Tag 0FZ4 at `d = 0` is false. ## Implementation notes The structure sheaf is handled through a module `M : X.Modules` given with an isomorphism to `SheafOfModules.unit X.ringCatSheaf`, rather than through `SheafOfModules.unit` itself: the latter has type `SheafOfModules X.ringCatSheaf`, at which the biproduct and t-structure instances of `X.Modules` are not found. `HasDerivedCategory.standard` is made a local instance at high priority, so that every derived category here, in the counterexample as in the corrected statement, is the one `AlgebraicGeometry.exists_iso_biprod_truncations` is stated in; the imports also provide other `HasDerivedCategory` instances on `X.Modules`. ## References * [Stacks Project, Tag 0FZ4](https://stacks.math.columbia.edu/tag/0FZ4) * [Stacks Project, Tag 0FZ3](https://stacks.math.columbia.edu/tag/0FZ3) -/
<<<<< END library documentation on tag 0FZ4, from CohomologyGapSplittingRegular.lean, module docstring (excerpt) >>>>>

## Tag 0G7U (perfect-remark-supported-functorial)

<<<<< BEGIN Stacks text as printed, tag 0G7U >>>>>
\begin{remark}
\label{remark-supported-functorial}
Let $g : X' \to X$ be a morphism of schemes. Let
$f_1, \ldots, f_c \in \Gamma(X, \mathcal{O}_X)$.
Set $f'_i = g^\sharp(f_i) \in \Gamma(X', \mathcal{O}_{X'})$.
Denote $Z \subset X$, resp.\ $Z' \subset X'$ the closed
subscheme cut out by $f_1, \ldots, f_c$, resp.\ $f'_1, \ldots, f'_c$.
Then $Z' = Z \times_X X'$. Denote $h : Z' \to Z$ the induced morphism
of schemes.
Let $\mathcal{F}$ be an $\mathcal{O}_X$-module.
Set $\mathcal{F}' = g^*\mathcal{F}$.
In this setting, if $\mathcal{F}$ is quasi-coherent, then the diagram
$$
\xymatrix{
(i')^{-1}\mathcal{O}_{X'} \otimes_{h^{-1}i^{-1}\mathcal{O}_X}
h^{-1}\mathcal{H}^c_Z(\mathcal{F}) \ar[r] &
\mathcal{H}_{Z'}^c(\mathcal{F}') \\
h^*i^*\mathcal{F} \ar[r] \ar[u]_-{c_{f_1, \ldots, f_c}} &
(i')^*\mathcal{F}' \ar[u]^-{c_{f'_1, \ldots, f'_c}}
}
$$
is commutative where the top horizontal arrow is
the map of Cohomology, Remark \ref{cohomology-remark-support-functorial}
on cohomology sheaves in degree $c$. Namely,
denote $\mathcal{F}^\bullet$, resp.\ $(\mathcal{F}')^\bullet$
the extended alternating {\v C}ech complex constructed in
Remark \ref{remark-support-c-equations}
using $\mathcal{F}, f_1, \ldots, f_c$,
resp.\ $\mathcal{F}', f'_1, \ldots, f'_c$.
Note that $(\mathcal{F}')^\bullet = g^*\mathcal{F}^\bullet$.
Then, without assuming $\mathcal{F}$ is quasi-coherent, the diagram
$$
\xymatrix{
i'_* L(g|_{Z'})^* R\mathcal{H}_Z(\mathcal{F}) \ar[r] \ar@{=}[d] &
i'_*R\mathcal{H}_{Z'}(Lg^*\mathcal{F}) \ar[d] \\
Lg^*i_*R\mathcal{H}_Z(\mathcal{F}) &
i'_*R\mathcal{H}_{Z'}(\mathcal{F}') \\
Lg^*(\mathcal{F}^\bullet) \ar[u] \ar[r] &
(\mathcal{F}')^\bullet \ar[u]
}
$$
is commutative where $g|_{Z'} : (Z', (i')^{-1}\mathcal{O}_{X'}) \to
(Z, i^{-1}\mathcal{O}_X)$ is the induced morphism of ringed spaces.
Here the top horizontal arrow is given in
Cohomology, Remark \ref{cohomology-remark-support-functorial}
as is the explanation for the equal sign.
The arrows pointing up are from
Remark \ref{remark-extended-alternating-map-to-support}.
The lower horizontal arrow is the map $Lg^*\mathcal{F}^\bullet
\to g^*\mathcal{F}^\bullet = (\mathcal{F}')^\bullet$ and the arrow
pointing down is induced by
$Lg^*\mathcal{F} \to g^*\mathcal{F} = \mathcal{F}'$.
The diagram commutes because going around the diagram both ways
we obtain two arrows $Lg^*\mathcal{F}^\bullet \to
i'_*R\mathcal{H}_{Z'}(\mathcal{F}')$ whose composition with
$i'_*R\mathcal{H}_{Z'}(\mathcal{F}') \to \mathcal{F}'$
is the canonical map $Lg^*\mathcal{F}^\bullet \to \mathcal{F}'$.
Some details omitted. Now the commutativity of the first diagram
follows by looking at this diagram on cohomology sheaves in degree
$c$ and using that the construction of the map
$i^*\mathcal{F} \to
\Coker(\bigoplus \mathcal{F}_{1 \ldots \hat i \ldots c} \to
\mathcal{F}_{1 \ldots c})$
used in Remark \ref{remark-supported-map-c-equations}
is compatible with pullbacks.
\end{remark}
<<<<< END Stacks text as printed, tag 0G7U >>>>>

<<<<< BEGIN opening of the section that contains tag 0G7U >>>>>
\section{Cohomology with support in a closed subset}
\label{section-cohomology-support}

\noindent
We elaborate on the material in Cohomology, Sections
\ref{cohomology-section-cohomology-support} and
\ref{cohomology-section-cohomology-support-bis} for schemes
and quasi-coherent modules.
<<<<< END opening of the section that contains tag 0G7U >>>>>

<<<<< BEGIN library documentation on tag 0G7U, from OpenDirectImagePullback.lean, declaration docstring (excerpt) >>>>>
/-! # The termwise Čech base change of Tag 0G7U is invertible on quasi-coherent modules Let `g : X' ⟶ X` be a morphism of schemes, `f₁, …, f_c ∈ Γ(X, 𝒪_X)` and `f'ᵢ = g^♯(fᵢ)`. The comparison `(ℱ')^• = g^*ℱ^•` of the two extended alternating Čech complexes that [Stacks, Tag 0G7U] asserts is built in `StacksFrontier/AlgebraicGeometry/Perfect/SupportClosedSubset/CechBaseChange.lean`: `Stacks.Perfect.CechBaseChange.restrictedModuleBaseChange` termwise, `prodTermBaseChange` at the product terms and `cplxBaseChange` as the map of complexes. This file contributes the one thing that chain does not state: those comparisons are **isomorphisms** when `ℱ` is quasi-coherent — termwise, at the product terms, and as a map of complexes. That is the hypothesis under which the *first* diagram of [Stacks, Tag 0G7U] is asserted — the second needs only the map — so it is an input to assertion (1). The complex-level statement is the load-bearing one: it is what makes the remark's `(ℱ')^• = g^*ℱ^•` an identification rather than a comparison, and so what lets the first diagram's top arrow be the [Stacks, Tag 0G78] map in degree `c` rather than a Čech-level stand-in. ## Main results * `Stacks.Perfect.CechBaseChange.isIso_restrictedModuleBaseChange` — termwise. * `Stacks.Perfect.CechBaseChange.isIso_prodTermBaseChange` — at the product terms. * `Stacks.Perfect.CechBaseChange.isIso_cplxBaseChange` — the comparison of complexes `g^*(ℱ^•) ⟶ (g^*ℱ)^•` is an isomorphism, which is the corrected form of the note `(ℱ')^• = g^*ℱ^•` of [Stacks, Tag 0G7U]. The note is stated there for an arbitrary `𝒪_X`-module and is false in that generality: `Stacks.Perfect.CechBaseChangeCounterexample.not_isIso_cplxBaseChange_f_one` (`CechBaseChangeCounterexample.lean`) gives a non-quasi-coherent `ℱ` for which the comparison is not an isomorphism in degree `1`, and for which the two complexes are not isomorphic at all (`isEmpty_iso_cplx`). ## Implementation notes No flatness of `g` is needed, and that is the point: [Stacks, Tag 0G7U] assumes none, so every `isIso_baseChangeNatTrans_of_flat` in the repository is unusable here, and the two unconditional results — `Stacks.AlgebraicGeometry.AffineBaseChange.isIso_baseChangeNatTrans_restrictSquare` and `Stacks.AlgebraicGeometry.PushforwardRegularity.OpenBaseChange.isIso_baseChangeNatTrans_pullback` — are the transpose orientation, with the open immersion the morphism one pulls *back* along. What applies instead is [Stacks, Tag 02KG] assertion 3 for an **affine** right-hand morphism, which holds over an arbitrary base: `Stacks.AlgebraicGeometry.AffineBaseChangeLocality.isIso_baseChangeNatTrans`. Its hypotheses are all available here. The square is cartesian by `AlgebraicGeometry.isPullback_morphismRestrict`, whose orientation matches `Stacks.Perfect.OpenPushRestrictBaseChange.restrictSquare` on the nose — the two are proofs of the same equation, so they are the same term. The right-hand morphism is affine because a principal-open intersection is the principal open of the product of the equations, which is `Stacks.Perfect.CechDerivedSupport.isAffineHom_equationsOpen_ι`. And the coefficient module stays quasi-coherent under restr
<<<<< END library documentation on tag 0G7U, from OpenDirectImagePullback.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0G7U, from OpenDirectImagePullback.lean, module docstring (excerpt) >>>>>
/-- **The comparison of the two extended alternating Čech complexes is an isomorphism for quasi-coherent `ℱ`.** This is the corrected form of the note `(ℱ')^• = g^*ℱ^•` of [Stacks, Tag 0G7U], as an isomorphism of complexes rather than only a morphism — which is what the remark's first diagram needs, and what lets its top arrow be identified with the [Stacks, Tag 0G78] map in degree `c` rather than with a Čech-level comparison. The remark states the note for an arbitrary `𝒪_X`-module `ℱ`, and in that generality it is false: `Stacks.Perfect.CechBaseChangeCounterexample.not_isIso_cplxBaseChange_f_one` takes `k` a field, `g : 𝔸¹_k ⟶ 𝔸²_k` the diagonal, the single equation `x`, and `ℱ` the extension by zero of `𝒪` from `D(y)`, and shows that this comparison is not an isomorphism in degree `1` (`Stacks.Perfect.CechBaseChangeCounterexample.isEmpty_iso_cplx`: the two complexes are not isomorphic by any isomorphism). The quasi-coherence hypothesis is therefore needed here; it is the hypothesis under which the remark's first diagram is asserted. A morphism of complexes is invertible as soon as every component is (`HomologicalComplex.Hom.isIso_of_components`); here the degree-`0` component is the identity and the rest is `isIso_prodTermBaseChange`. No flatness on `g`. -/
<<<<< END library documentation on tag 0G7U, from OpenDirectImagePullback.lean, module docstring (excerpt) >>>>>

## Tag 0A3H (etale-cohomology-lemma-sections-upstairs)

<<<<< BEGIN Stacks text as printed, tag 0A3H >>>>>
\begin{lemma}
\label{lemma-sections-upstairs}
Let $S$ be a scheme. Let $f : T \to S$ be a morphism such that
\begin{enumerate}
\item $f$ is flat and quasi-compact, and
\item the geometric fibres of $f$ are connected.
\end{enumerate}
Let $\mathcal{F}$ be a sheaf on $S_\etale$.
Then $\Gamma(S, \mathcal{F}) = \Gamma(T, f^{-1}_{small}\mathcal{F})$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0A3H >>>>>

<<<<< BEGIN opening of the section that contains tag 0A3H >>>>>
\section{Comparing topologies}
\label{section-compare-topologies}

\noindent
In this section we start studying what happens when you compare
sheaves with respect to different topologies.
<<<<< END opening of the section that contains tag 0A3H >>>>>

<<<<< BEGIN library documentation on tag 0A3H, from FlatSectionsCanonical.lean, module docstring (excerpt) >>>>>
/-! # Global sections under a flat quasi-compact morphism with geometrically connected fibres Let `f : T ⟶ S` be a flat quasi-compact morphism of schemes whose geometric fibres are connected, and let `F` be a sheaf of sets on the small étale site of `S`. Then the canonical map `Γ(S, F) ⟶ Γ(T, f⁻¹F)` is bijective, naturally in `F` [Stacks, Tag 0A3H]. The proof is the source's. A flat quasi-compact morphism with geometrically connected fibres is universally submersive (`Stacks.EtaleCohomology.universally_isQuotientMap_of_flat_quasiCompact`), and for a universally submersive morphism with geometrically connected fibres the canonical comparison of global sections is an isomorphism [Stacks, Tag 0EZK] (`Stacks.EtaleCohomology.isIso_globalSectionsSmallEtaleInverseImage`). ## Main results * `Stacks.EtaleCohomology.isIso_globalSectionsSmallEtaleInverseImage_of_flat_quasiCompact`: the canonical comparison from global sections downstairs to global sections of the inverse image upstairs is an isomorphism. * `Stacks.EtaleCohomology.globalSectionsSmallEtaleInverseImageIso_of_flat_of_quasiCompact`: the resulting natural isomorphism of global-sections functors. ## Implementation notes Both results assume exactly the source's hypotheses: Tag 0EZK is proved in `StacksFrontier.AlgebraicGeometry.EtaleCohomology.SubmersiveSections`. Unlike Tag 0EZK, this tag needs no erratum: flatness and quasi-compactness are stable under base change, so they give universal submersivity outright, and the étale base change at which plain submersivity fails for 0EZK does not arise here. ## References * [Stacks Project, Tag 0A3H](https://stacks.math.columbia.edu/tag/0A3H) * [Stacks Project, Tag 0EZK](https://stacks.math.columbia.edu/tag/0EZK) -/
<<<<< END library documentation on tag 0A3H, from FlatSectionsCanonical.lean, module docstring (excerpt) >>>>>

## Tag 0G5J (derham-lemma-splitting-on-omega-a)

<<<<< BEGIN Stacks text as printed, tag 0G5J >>>>>
\begin{lemma}
\label{lemma-splitting-on-omega-a}
With notation as in More on Morphisms, Lemma \ref{more-morphisms-lemma-blowup}
for $a \geq 0$ there is a unique arrow
$Rb_*\Omega^a_{X'/S} \to \Omega^a_{X/S}$ in $D(\mathcal{O}_X)$
whose composition with $\Omega^a_{X/S} \to Rb_*\Omega^a_{X'/S}$
is the identity on $\Omega^a_{X/S}$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0G5J >>>>>

<<<<< BEGIN opening of the section that contains tag 0G5J >>>>>
\section{Blowing up and de Rham cohomology}
\label{section-blowing-up}

\noindent
Fix a base scheme $S$, a smooth morphism $X \to S$, and a closed subscheme
$Z \subset X$ which is also smooth over $S$. Denote $b : X' \to X$
the blowing up of $X$ along $Z$. Denote $E \subset X'$ the exceptional
divisor. Picture
<<<<< END opening of the section that contains tag 0G5J >>>>>

<<<<< BEGIN library documentation on tag 0G5J, from BlowupFormsRetractionCorrected.lean, comment on the tag attribute (excerpt) >>>>>
corrected form: for f smooth and i : Z ⟶ X a closed immersion of a scheme smooth over S whose image has EMPTY INTERIOR in X, and b = blowUpToBase i.ker, for every a ≥ 0 there is a unique arrow Rb_*Ω^a_{X'/S} ⟶ Ω^a_{X/S} in D(𝒪_X) whose composite with the canonical Ω^a_{X/S} ⟶ Rb_*Ω^a_{X'/S} is the identity. The interior hypothesis is a correction: as stated the lemma is false when Z contains a nonempty open of X — for S = X = Z = Spec k the blowup is empty (Stacks.DeRham.isEmpty_blowUp_bot) and 𝒪_X ⟶ 0 has no retraction (counterexample of 0FUU: Stacks.DeRham.exists_smooth_not_isIso_formsDirectImageComparison_blowUpToBase)
<<<<< END library documentation on tag 0G5J, from BlowupFormsRetractionCorrected.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0G5J, from BlowupFormsRetractionCorrected.lean, declaration docstring (excerpt) >>>>>
/-! # The unique retraction of `Ω^a_{X/S} ⟶ Rb_*Ω^a_{X'/S}`, in corrected form Let `f : X ⟶ S` be smooth, let `i : Z ⟶ X` be a closed immersion with `Z` smooth over `S`, and let `b : X' ⟶ X` be the blowing up of `X` along `Z`. [Stacks, Tag 0G5J] asserts that for `a ≥ 0` the canonical map `Ω^a_{X/S} ⟶ Rb_*Ω^a_{X'/S}` of `D(𝒪_X)` has exactly one retraction. ## The correction As stated, the tag is false when `Z` contains a non-empty open subset of `X`. For `S = X = Z = Spec k` with `f = i = 𝟙` the ideal of the centre is zero and the blowup is empty (`Stacks.DeRham.isEmpty_blowUp_bot`), so `Rb_*Ω^0_{X'/S} = 0` while `Ω^0_{X/S} = 𝒪_X ≠ 0`: the map `𝒪_X ⟶ 0` has no retraction. The counterexample is the one of [Stacks, Tag 0FUU], `Stacks.DeRham.exists_smooth_not_isIso_formsDirectImageComparison_blowUpToBase`, whose degree-zero comparison `𝒪_X ⟶ b_*𝒪_{X'} = 0` is the `H^0` of the map here. The source's proof does not reach this case: its local model (Section 0FUB) has a centre of codimension `n ≥ 1`. The corrected statement adds the single hypothesis that the image of `i` has empty interior in `X`, which is exactly what makes `n ≥ 1` on every étale chart; it is the correction made to [Stacks, Tag 0FUU] clauses (1) and (2). ## Main results * `Stacks.DeRham.existsUnique_blowUpFormsRetraction_blowUpToBase`: if the image of `i` has empty interior, then `Ω^a_{X/S} ⟶ Rb_*Ω^a_{X'/S}` has exactly one retraction. ## References * [Stacks Project, Tag 0G5J](https://stacks.math.columbia.edu/tag/0G5J) * [Stacks Project, Tag 0FUU](https://stacks.math.columbia.edu/tag/0FUU) -/
<<<<< END library documentation on tag 0G5J, from BlowupFormsRetractionCorrected.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0G5J, from BlowupFormsRetractionCorrected.lean, module docstring (excerpt) >>>>>
/-- **[Stacks, Tag 0G5J], in corrected form.** Let `f : X ⟶ S` be smooth, let `i : Z ⟶ X` be a closed immersion with `Z` smooth over `S` and with image of empty interior in `X`, and let `b : X' ⟶ X` be the blowing up of `X` along `Z`. For every `a ≥ 0` there is exactly one arrow `Rb_*Ω^a_{X'/S} ⟶ Ω^a_{X/S}` in `D(𝒪_X)` whose composite with the canonical map `Ω^a_{X/S} ⟶ Rb_*Ω^a_{X'/S}` is the identity. The hypothesis on the interior corrects the source: for `S = X = Z = Spec k` the blowup is empty and `𝒪_X ⟶ 0` has no retraction (`Stacks.DeRham.exists_smooth_not_isIso_formsDirectImageComparison_blowUpToBase`, `Stacks.DeRham.isEmpty_blowUp_bot`). The proof is the source's. Existence: the canonical map followed by `Rb_*` of the second map of [Stacks, Tag 0G5G] is the twist map of [Stacks, Tag 0G5H] for `𝒟 = Σ_c (c - 1)E_c`, an isomorphism. Uniqueness: by [Stacks, Tag 0FUU] (3) the higher direct images are pushed forward from the centre, and [Stacks, Tags 0E7D and 0G5I] kill every map from the cone to `Ω^a_{X/S}`. -/
<<<<< END library documentation on tag 0G5J, from BlowupFormsRetractionCorrected.lean, module docstring (excerpt) >>>>>

## Tag 0GEU (duality-example-iso-on-RSheafHom)

<<<<< BEGIN Stacks text as printed, tag 0GEU >>>>>
\begin{example}
\label{example-iso-on-RSheafHom}
The statement of Lemma \ref{lemma-iso-on-RSheafHom} is not true without
applying the ``coherator'' $DQ_Y$. Indeed, suppose $Y = \Spec(R)$ and
$X = \mathbf{A}^1_R$. Take $L = \mathcal{O}_X$ and $K = \mathcal{O}_Y$.
The left hand side of the arrow is in $D_\QCoh(\mathcal{O}_Y)$ but
the right hand side of the arrow is isomorphic to
$\prod_{n \geq 0} \mathcal{O}_Y$ which is not quasi-coherent.
\end{example}
<<<<< END Stacks text as printed, tag 0GEU >>>>>

<<<<< BEGIN opening of the section that contains tag 0GEU >>>>>
\section{Right adjoint of pushforward}
\label{section-twisted-inverse-image}

\noindent
References for this section and the following are
\cite{Neeman-Grothendieck}, \cite{LN},
\cite{Lipman-notes}, and \cite{Neeman-improvement}.

\medskip\noindent
Let $f : X \to Y$ be a morphism of schemes.
In this section we consider the right adjoint to the functor
$Rf_* : D_\QCoh(\mathcal{O}_X) \to D_\QCoh(\mathcal{O}_Y)$.
In the literature, if this functor exists, then it is sometimes
denoted $f^{\times}$. This notation is not universally accepted and we refrain
from using it. We will not use the notation $f^!$ for such a functor,
as this would clash (for general morphisms $f$) with the notation in
\cite{RD}.
<<<<< END opening of the section that contains tag 0GEU >>>>>

<<<<< BEGIN library documentation on tag 0GEU, from AffineLineUncoheratedTrace.lean, comment on the tag attribute (excerpt) >>>>>
the full example in corrected form: the left side is in D_QCoh, the right side is the product of copies of the structure sheaf, which is quasi-coherent exactly when every t satisfies t^j = t^(j+1) b (false over Z, true over a field), and then no isomorphism exists
<<<<< END library documentation on tag 0GEU, from AffineLineUncoheratedTrace.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GEU, from AffineLineUncoheratedTrace.lean, declaration docstring (excerpt) >>>>>
/-! # The trace map for the affine line is not an isomorphism without the coherator Let `R` be a ring, `Y = Spec R`, `X = 𝐀¹_R = Spec R[x]` and `f : X ⟶ Y` the structure morphism. Take `L = 𝒪_X` and `K = 𝒪_Y` in the sheafy trace map of [Stacks, Tag 0B6H], `Rf_*R𝓗om_{𝒪_X}(L, a(K)) ⟶ R𝓗om_{𝒪_Y}(Rf_*L, K)`. [Stacks, Tag 0GEU] says that the left hand side lies in `D_QCoh(𝒪_Y)`, while the right hand side is isomorphic to `∏_{n ≥ 0} 𝒪_Y`, which is not quasi-coherent; so the statement of [Stacks, Tag 0A9Q] fails without the coherator `DQ_Y`. ## Main results * `Stacks.Duality.AffineLine.derivedPushforward_derivedSheafHom_mem` — the left hand side: for every `M` in `D_QCoh(𝒪_X)`, in particular for `M = a(K)`, `Rf_*R𝓗om_{𝒪_X}(𝒪_X, M)` lies in `D_QCoh(𝒪_Y)`. * `Stacks.Duality.AffineLine.derivedSheafHomIso` — the right hand side: `R𝓗om_{𝒪_Y}(Rf_*𝒪_X, 𝒪_Y) ≅ ∏_{n ≥ 0} 𝒪_Y`, the product placed in degree zero. * `Stacks.Duality.AffineLine.not_mem_derivedSheafHom` and `Stacks.Duality.AffineLine.isEmpty_iso` — when `∏_{n ≥ 0} 𝒪_Y` is not quasi-coherent, the right hand side is not in `D_QCoh(𝒪_Y)`, so it is not isomorphic to the left hand side, and `Stacks.Duality.AffineLine.not_isIso_sheafyTrace` — the trace map is not an isomorphism. * `Stacks.Duality.AffineLine.uncoheratedTrace_example` — **[Stacks, Tag 0GEU]**, in corrected form. ## The statement of the source is false for some rings Tag 0GEU writes `Y = Spec(R)` for an unspecified ring `R`, and asserts that `∏_{n ≥ 0} 𝒪_Y` is not quasi-coherent. That is false for a field `k`: `Spec k` is a point and the product is quasi-coherent (`Stacks.Duality.isQuasicoherent_piStructureSheaf_of_isField`). The two other assertions of the example — the left hand side is in `D_QCoh`, the right hand side is `∏ 𝒪_Y` — hold for every `R`. What holds about the third is `Stacks.Duality.isQuasicoherent_piStructureSheaf_iff`: the product is quasi-coherent exactly when every `t ∈ R` satisfies an equation `t^j = t^{j+1} b`. So the example works precisely for the rings with an element `t` admitting no such equation, for instance `R = ℤ` with `t = 2`, and for those the trace map is not an isomorphism. ## Implementation notes *The derived categories.* Everything is read at `CategoryTheory.HasDerivedCategory.standard`, the model at which `Stacks.SheafOfModules.derivedSheafHom` and `Stacks.Duality.sheafyTrace` are stated. *The left hand side.* It is stated for an arbitrary `M` in `D_QCoh(𝒪_X)` rather than for `a(𝒪_Y)`; `a(𝒪_Y)` is such an object for whatever right adjoint `a` is used, so this is the assertion of the source for every choice of `a`. It holds because `R𝓗om(𝒪_X, M) = M` and `Rf_*` preserves `D_QCoh` along the affine morphism `f`. *The right hand side.* `Rf_*𝒪_X = f_*𝒪_X` because `f` is affine, and `f_*𝒪_X` is the sheaf associated to the `R`-module `R[x]`, which is free on the monomials, so `f_*𝒪_X = ⊕_{n ≥ 0} 𝒪_Y`. Choosing an injective resolution `𝒪_Y → J`, `R𝓗om(⊕_n 𝒪_Y, 𝒪_Y)` is the internal Hom complex `𝓗om^•(⊕_n 𝒪_Y, J) = ∏_n J` (`AlgebraicGeo
<<<<< END library documentation on tag 0GEU, from AffineLineUncoheratedTrace.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GEU, from AffineLineUncoheratedTrace.lean, module docstring (excerpt) >>>>>
/-- **[Stacks, Tag 0GEU].** Let `Y = Spec R`, `X = 𝐀¹_R` and `f : X ⟶ Y` the structure morphism, and take `L = 𝒪_X`, `K = 𝒪_Y` in the trace map `Rf_*R𝓗om_{𝒪_X}(L, a(K)) ⟶ R𝓗om_{𝒪_Y}(Rf_*L, K)`. 1. The left hand side is in `D_QCoh(𝒪_Y)`: this holds for `Rf_*R𝓗om_{𝒪_X}(𝒪_X, M)` for every `M` in `D_QCoh(𝒪_X)`, so for `M = a(K)` whatever the right adjoint `a`. 2. The right hand side is isomorphic to `∏_{n ≥ 0} 𝒪_Y` placed in degree zero. 3. `∏_{n ≥ 0} 𝒪_Y` is quasi-coherent exactly when every `t ∈ R` satisfies an equation `t^j = t^{j+1} b`. 4. So when some `t ∈ R` satisfies no such equation, the right hand side is not in `D_QCoh(𝒪_Y)`, it is not isomorphic to the left hand side, and the trace map is not an isomorphism (`Stacks.Duality.AffineLine.not_isIso_sheafyTrace`). The source asserts in (3) that the product is not quasi-coherent for an arbitrary `R`. That is false for a field (`Stacks.Duality.isQuasicoherent_piStructureSheaf_of_isField`), and (3) is the corrected form: the product fails to be quasi-coherent precisely for the rings with an element `t` admitting no equation `t^j = t^{j+1} b`, such as `ℤ` (`uncoheratedTrace_example_int`). -/
<<<<< END library documentation on tag 0GEU, from AffineLineUncoheratedTrace.lean, module docstring (excerpt) >>>>>

## Tag 0BIH (fields-lemma-trace-and-norm-from-minimal-polynomial)

<<<<< BEGIN Stacks text as printed, tag 0BIH >>>>>
\begin{lemma}
\label{lemma-trace-and-norm-from-minimal-polynomial}
Let $L/K$ be a finite extension of fields. Let $\alpha \in L$ and let
$P = x^d + a_1 x^{d - 1} + \ldots + a_d$
be the minimal polynomial of $\alpha$ over $K$. Then
$$
\text{Norm}_{L/K}(\alpha) = (-1)^{[L : K]} a_d^e
\quad\text{and}\quad
\text{Trace}_{L/K}(\alpha) = - e a_1
$$
where $e d = [L : K]$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0BIH >>>>>

<<<<< BEGIN opening of the section that contains tag 0BIH >>>>>
\section{Trace and norm}
\label{section-trace-pairing}

\noindent
Let $L/K$ be a finite extension of fields. By
Lemma \ref{lemma-vector-space-is-free}
we can choose an isomorphism $L \cong K^{\oplus n}$ of $K$-modules.
Of course $n = [L : K]$ is the degree of the field extension.
Using this isomorphism we get for a $K$-algebra map
$$
L \longrightarrow \text{Mat}(n \times n, K),\quad
\alpha \longmapsto \text{matrix of multiplication by }\alpha
$$
Thus given $\alpha \in L$ we can take the trace and the determinant
of the corresponding matrix. Of course these quantities are independent
of the choice of the basis chosen above. More canonically, simply thinking
of $L$ as a finite dimensional $K$-vector space we have
$\text{Trace}_K(\alpha : L \to L)$ and the determinant
$\det_K(\alpha : L \to L)$.
<<<<< END opening of the section that contains tag 0BIH >>>>>

<<<<< BEGIN library documentation on tag 0BIH, from NormTraceMinpoly.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0BIH**, with the sign of the norm corrected (Stacks erratum, typo): for a finite extension `L/K`, `α ∈ L` with minimal polynomial `P = x^d + a₁ x^{d-1} + … + a_d` over `K`, and `e d = [L : K]`, one has `Norm_{L/K}(α) = (-1)^d a_d^e` and `Trace_{L/K}(α) = - e a₁`. As printed, the sign of the norm is `(-1)^{[L : K]}`. By Tag 0BIG the characteristic polynomial of multiplication by `α` on `L` is `P^e`, so its eigenvalues are the roots of `P`, each repeated `e` times; the product of the roots of `P` is `(-1)^d a_d`, and the determinant is that product with each root taken `e` times, namely `(-1)^d a_d^e`. The exponent `[L : K] = d e` in the source is a slip for `d`; the two signs differ exactly when `d` is odd and `e` is even. The check `K = ℝ`, `L = ℂ`, `α = i` (`d = 2`, `e = 1`, `a_d = 1`, norm `1`) is consistent with both forms. The trace formula is correct as printed. `Stacks.Fields.norm_eq_neg_one_pow_natDegree_mul_constantCoeff_pow` is the registered statement. -/
<<<<< END library documentation on tag 0BIH, from NormTraceMinpoly.lean, declaration docstring (excerpt) >>>>>

## Tag 0EFI (algebraization-lemma-kill-colimit-weak-general)

<<<<< BEGIN Stacks text as printed, tag 0EFI >>>>>
\begin{lemma}
\label{lemma-kill-colimit-weak-general}
Let $I, J$ be ideals of a Noetherian ring. Let $M$ be a finite $A$-module.
Let $s$ and $d$ be integers. With $T$ as in
(\ref{equation-associated-subset}) assume
\begin{enumerate}
\item $A$ has a dualizing complex,
\item if $\mathfrak p \in V(I)$, then no condition,
\item if $\mathfrak p \not \in V(I)$, $\mathfrak p \in T$, then
$\dim((A/\mathfrak p)_\mathfrak q) \leq d$ for some
$\mathfrak q \in V(\mathfrak p) \cap V(J) \cap V(I)$,
\item if $\mathfrak p \not \in V(I)$, $\mathfrak p \not \in T$, then
$$
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) \geq s
\quad\text{or}\quad
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) +
\dim((A/\mathfrak p)_\mathfrak q) > d + s
$$
for all $\mathfrak q \in V(\mathfrak p) \cap V(J) \cap V(I)$.
\end{enumerate}
Then there exists an ideal $J_0 \subset J$ with
$V(J_0) \cap V(I) = V(J) \cap V(I)$ such that for any $J' \subset J_0$ with
$V(J') \cap V(I) = V(J) \cap V(I)$ the map
$$
R\Gamma_{J'}(M) \longrightarrow R\Gamma_{J_0}(M)
$$
induces an isomorphism in cohomology in degrees $\leq s$
and moreover these modules are annihilated by a power of $J_0I$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EFI >>>>>

<<<<< BEGIN opening of the section that contains tag 0EFI >>>>>
\section{Algebraization of local cohomology, I}
\label{section-algebraization-sections-general}

\noindent
Let $A$ be a Noetherian ring and let $I$ and $J$ be two ideals of $A$.
Let $M$ be a finite $A$-module. In this section we study the
cohomology groups of the object
$$
R\Gamma_J(M)^\wedge
\quad\text{of}\quad
D(A)
$$
where ${}^\wedge$ denotes derived $I$-adic completion. Observe that in
Dualizing Complexes, Lemma \ref{dualizing-lemma-completion-local-H0}
we have shown, if $A$ is complete with respect to $I$,
that there is an isomorphism
$$
\colim H^0_Z(M) \longrightarrow H^0(R\Gamma_J(M)^\wedge)
$$
where the (directed) colimit is over the closed subsets $Z = V(J')$
with $J' \subset J$ and $V(J') \cap V(I) = V(J) \cap V(I)$.
The union of these closed subsets is
<<<<< END opening of the section that contains tag 0EFI >>>>>

<<<<< BEGIN library documentation on tag 0EFI, from UniformAnnihilation.lean, comment on the tag attribute (excerpt) >>>>>
corrected statement: the source omits the hypothesis 0 ≤ d ∨ s ≤ 0, without which it is false (Stacks.Algebraization.not_forall_exists_isStabilizingData_of_neg)
<<<<< END library documentation on tag 0EFI, from UniformAnnihilation.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EFI, from UniformAnnihilation.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0EFI**, in its corrected form. Let `I` and `J` be ideals of a Noetherian ring `A`, let `M` be a finite `A`-module, and let `s` and `d` be integers with `0 ≤ d` or `s ≤ 0`. Under hypotheses (1)–(4) of the source — a dualizing complex `omega`, no condition on primes of `V(I)`, the dimension bound on primes of `T ∖ V(I)` and the depth-or-dimension bound on primes outside `T ∪ V(I)`, with `T = associatedSubset I J` as in Stacks 0EFG — there is an ideal `J₀ ≤ J`, and an exponent `n`, such that `V(J₀) ∩ V(I) = V(J) ∩ V(I)`, every further ideal `J' ≤ J₀` with `V(J') ∩ V(I) = V(J) ∩ V(I)` has `RΓ_{J₀}(M) → RΓ_{J'}(M)` an isomorphism on cohomology in degrees `≤ s`, and `(J₀ I) ^ n` annihilates all of those cohomology modules. The source states the lemma for all integers `s` and `d`; that is false, by the counterexample `Stacks.Algebraization.not_forall_exists_isStabilizingData_of_neg` (`s = 1`, `d = -1`), and the hypothesis `0 ≤ d ∨ s ≤ 0` is the correction recorded in the errata. For `0 ≤ d` this is `Stacks.Algebraization.exists_isStabilizingData`, the source's proof; for `s ≤ 0` it is `Stacks.Algebraization.exists_isStabilizingData_of_nonpos`, which needs none of (1)–(4). -/
<<<<< END library documentation on tag 0EFI, from UniformAnnihilation.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EFI, from StabilizationCounterexample.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0EFI is false for a negative `d` Stacks 0EFI says: for ideals `I, J` of a Noetherian ring `A`, a finite module `M` and integers `s` and `d`, hypotheses (1)–(4) of the source give an ideal `J₀ ⊆ J` with `V(J₀) ∩ V(I) = V(J) ∩ V(I)` such that every further `J' ⊆ J₀` with the same intersection has `RΓ_{J'}(M) → RΓ_{J₀}(M)` an isomorphism in degrees `≤ s`, and such that a power of `J₀ I` annihilates those modules. The source places no condition on `d`, and the assertion is false as it stands: its proof of the annihilation clause reads hypothesis (4), a lower bound on `depth + dim` by `d + s`, as the lower bound by `s` that Faltings' annihilator theorem needs, and that step requires `0 ≤ d`. This file exhibits the counterexample, so that `0 ≤ d` is part of the corrected statement rather than a restriction this development chose. ## The example `A` is the localization of `ℚ[x]` at the complement of `(x) ∪ (x - 1)`, a semilocal Dedekind domain whose spectrum is the three primes `0 ⊂ 𝔪₁ = (x)` and `0 ⊂ 𝔪₂ = (x - 1)`; the part of that used below is `Stacks.Algebraization.eq_bot_of_notMem_of_notMem`, that a prime containing neither `x` nor `x - 1` is zero. Take `M = A`, `I = (x(x-1))`, `J = 𝔪₁`, `s = 1` and `d = -1`. Then `V(I) = {𝔪₁, 𝔪₂}` and `V(J) ∩ V(I) = {𝔪₁}`, so `T = {𝔭 : V(𝔭) ∩ V(I) ⊆ V(J) ∩ V(I)}` is `{𝔪₁}`, contained in `V(I)`. * (1) holds: `A` is essentially of finite type over `ℚ`, so Stacks 0A7K gives it a dualizing complex. * (2) is vacuous. * (3) holds because no prime outside `V(I)` lies in `T`: such a prime is the generic point, and `𝔪₂` lies in `V(I)` above it but not in `V(J)`. * (4) holds because a prime outside `V(I)` is strictly smaller than every prime of `V(I)`, so the relative dimension along any specialization in `V(J) ∩ V(I)` is at least `1`, while `d + s = 0`. The conclusion fails. By Faltings' annihilator theorem — an equivalence — the conclusion forces `depth(M_𝔭) + dim((A/𝔭)_𝔮) > s` for every `𝔭 ∉ T ∪ V(I)` and every `𝔮 ∈ V(J)` above it (`Stacks.Algebraization.depth_add_dim_gt_of_isStabilizingData`), and at `𝔭 = 0`, `𝔮 = 𝔪₁` that inequality reads `0 + 1 > 1`. Concretely every admissible `J₀` is a power of `𝔪₁`, so `H¹_{J₀}(A) = A[1/x]/A`, whose annihilator is zero while `J₀ I ≠ 0`. A local ring cannot do this: there `T ⊆ V(I)` forces `I` to be nilpotent and the conclusion degenerates, which is why the companion maximal-ideal statements of `StacksFrontier.AlgebraicGeometry.FormalGeometry.StabilizationMax
<<<<< END library documentation on tag 0EFI, from StabilizationCounterexample.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EFI, from StabilizationCounterexample.lean, module docstring (excerpt) >>>>>
/-- **The `d < 0` case of Stacks 0EFI is false as literally stated.** There are a Noetherian ring `A`, a finite module `M`, ideals `I` and `J` and integers `s` and `d < 0` satisfying hypotheses (1)–(4) of Stacks 0EFI for which no pair `(J₀, n)` has the stabilization property. The witness is `A` the localization of `ℚ[x]` at the complement of `(x) ∪ (x - 1)`, `M = A`, `I = (x(x-1))`, `J = (x)`, `s = 1` and `d = -1`; see `Stacks.Algebraization.exists_stabilizationHypotheses_semilocalLine` for the hypotheses and `Stacks.Algebraization.not_exists_isStabilizingData_semilocalLine` for the failure. This is why the hypothesis `0 ≤ d` of `Stacks.Algebraization.exists_isStabilizingData` cannot be dropped: with it removed, that statement is this one. -/
<<<<< END library documentation on tag 0EFI, from StabilizationCounterexample.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EFI, from StabilizationCounterexample.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0EFI is false as literally stated**, its source placing no condition on the integer `d`: hypotheses (1)–(4) do not imply the existence of a stabilizing pair. The failure is confined to `d < 0`, where hypothesis (3) is an exclusion rather than a bound; see `Stacks.Algebraization.not_forall_exists_isStabilizingData_of_neg` for the located form, and `Stacks.Algebraization.exists_isStabilizingData` for the corrected statement. -/
<<<<< END library documentation on tag 0EFI, from StabilizationCounterexample.lean, module docstring (excerpt) >>>>>

## Tag 0FIF (weil-lemma-cycle-classes)

<<<<< BEGIN Stacks text as printed, tag 0FIF >>>>>
\begin{lemma}
\label{lemma-cycle-classes}
Assume given (D0), (D1), and (D2') satisfying axioms (A1), (A2), (A3), and (A4).
There is a unique rule which assigns to every smooth projective $X$ over $k$
a graded ring homomorphism
$$
\gamma : \CH^*(X) \longrightarrow \bigoplus\nolimits_{i \geq 0} H^{2i}(X)(i)
$$
compatible with pullbacks such that $ch^H(\alpha) = \gamma(ch(\alpha))$
for $\alpha$ in $K_0(\textit{Vect}(X))$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FIF >>>>>

<<<<< BEGIN opening of the section that contains tag 0FIF >>>>>
\section{Weil cohomology theories, III}
\label{section-c1}

\noindent
Let $k$ be a field. Let $F$ be a field of characteristic zero.
Suppose we are given the following data
\begin{enumerate}
\item[(D0)] A $1$-dimensional $F$-vector space $F(1)$.
\item[(D1)] A contravariant functor $H^*(-)$ from the category of smooth
projective schemes over $k$ to the category of graded commutative
$F$-algebras.
\item[(D2')] For every smooth projective scheme $X$ over $k$ a homomorphism
$c_1^H : \Pic(X) \to H^2(X)(1)$ of abelian groups.
\end{enumerate}
We will use the terminology, notation, and conventions regarding
(D0) and (D1) as discussed in Section \ref{section-axioms}.
Given a smooth projective scheme $X$ over $k$ and an invertible
$\mathcal{O}_X$-module $\mathcal{L}$ the cohomology class
$c_1^H(\mathcal{L}) \in H^2(X)(1)$ of (D2')
is sometimes called the {\it first Chern class of $\mathcal{L}$
in cohomology}.

\medskip\noindent
Here is the list of axioms.
\begin{enumerate}
\item[(A1)] $H^*$ is compatible with finite coproducts
\item[(A2)] $c_1^H$ is compatible with pullbacks
\item[(A3)] Let $X$ be a smooth projective scheme over $k$.
Let $\mathcal{E}$ be a locally free $\mathcal{O}_X$-module of rank $r \geq 1$.
Consider the morphism $p : P = \mathbf{P}(\mathcal{E}) \to X$.
Then the map
$$
\bigoplus\nolimits_{i = 0, \ldots, r - 1} H^*(X)(-i)
\longrightarrow H^*(P),\quad
(a_0, \ldots, a_{r - 1}) \longmapsto
\sum c_1^H(\mathcal{O}_P(1))^i \cup p^*(a_i)
$$
is an isomorphism of $F$-vector spaces.
\item[(A4)] Let $i : Y \to X$ be the inclusion of an effective
Cartier divisor over $k$ with both $X$ and $Y$ smooth and projective
over $k$. For $a \in H^*(X)$ with
$i^*a = 0$ we have $a \cup c_1^H(\mathcal{O}_X(Y)) = 0$.
\item[(A5)] $H^*$ is compatible with finite products
\item[(A6)] Let $X$ be a nonempty smooth, projective scheme over $k$
equidimensional of dimension $d$. Then there exists an
$F$-linear map $\lambda : H^{2d}(X)(d) \to F$ such that
$(\text{id} \otimes \lambda) \gamma([
<<<<< END opening of the section that contains tag 0FIF >>>>>

<<<<< BEGIN library documentation on tag 0FIF, from CycleClassMap.lean, comment on the tag attribute (excerpt) >>>>>
uniqueness: the defining equation `γ(ch(α) ∩ [X]) = ch^H(α)` alone determines the rule, the Chern character isomorphism of Tags 0FEY and 0FEM being surjective. As in the existence half the equation is the corrected form of the source's `ch^H(α) = γ(ch(α))` and `γ` is taken on `CH^*(X) ⊗ ℚ`
<<<<< END library documentation on tag 0FIF, from CycleClassMap.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FIF, from ChernClassCycleClassMap.lean, module docstring (excerpt) >>>>>
rule assigning to every smooth projective `X` over `k` a graded ring homomorphism `γ : CH^*(X) ⟶ ⨁_{i ≥ 0} H^{2i}(X)(i)` compatible with pullbacks such that `ch^H(α) = γ(ch(α))` for `α ∈ K₀(Vect(X))`, `ch^H` being the cohomological Chern character of Tag 0FIE. ## The objects Everything is the actual object of the source. * The data and axioms are `Stacks.WeilCohomology.FirstChernClassData` and its four axioms `CoproductAxiom` (A1), `PullbackAxiom` (A2), `ProjectiveBundleAxiom` (A3), `DivisorAxiom` (A4). * `ch^H` is any rule with the properties of Tag 0FIE (`Stacks.WeilCohomology.FirstChernClassData.IsCohomologicalChernCharacter`); Tag 0FIE says there is exactly one. * `CH^*(X) ⊗ 𝐐` is the rational Chow group `CH_*(X) ⊗ 𝐐` of `X` over the field `k` with the intersection product of Chow Homology, Section 0FEX (`Stacks.Chow.smoothRationalChowRing`), whose codimension pieces are `Stacks.Chow.codimensionChowSubmodule`; the Chern character `α ↦ ch(α) ∩ [X]` is the ring isomorphism `Stacks.Chow.rationalChernCharacterAlgEquiv` of Tags 0FEY and 0FEM; pullback along `f : X ⟶ Y` is the Gysin map `f^!` of Chow Homology, Tag 0FF3 (`Stacks.Chow.smoothGysinRingHom`). * `⨁_{i ≥ 0} H^{2i}(X)(i)` is read inside the families `(a_n)_{n ≥ 0}`, `a_n ∈ H^*(X)(n)`, with the cup product `Stacks.WeilCohomology.FirstChernClassData.cupConv`, as in Tag 0FIE: `γ(α)` has only finitely many nonzero components because `γ` is graded and `CH^*(X)` is the direct sum of finitely many `CH^i(X)`. ## The statement as printed, and the statement proved The source writes the defining property as `ch^H(α) = γ(ch(α))`, with `γ` on `CH^*(X)`. What its proof substitutes into `γ` is the class `ch(α) ∩ [X]` of `CH^*(X) ⊗ 𝐐`, and it defines `γ` on `CH^*(X) ⊗ 𝐐`, through the isomorphism `K₀(Vect(X)) ⊗ 𝐐 ≅ CH^*(X) ⊗ 𝐐`. So `γ` is a ring homomorphism on `CH^*(X) ⊗ 𝐐` here, graded in the sense `γ(CH^i(X) ⊗ 𝐐) ⊆ H^{2i}(X)(i)`, and the defining property is `γ(ch(α) ∩ [X]) = ch^H(α)`. ## The proof The source's proof. `γ(α) = ch^H(α')` for the class `α' ∈ K₀(Vect(X)) ⊗ 𝐐` with `ch(α') ∩ [X] = α` (Tags 0FEY, 0FEM): a ring homomorphism, being a composite of two. It is compatible with pullbacks because `ch^H` is (Tag 0FIE) and Chern classes commute with Gysin maps (Chow Homology, Tag 0FF8: `f^!(ch(α') ∩ [Y]) = ch(f^*α') ∩ [X]`). It is graded: for `α ∈ CH^i(X) ⊗ 𝐐`, `ψ²(α') = 2^i α'` (Chow Homology, Section 0FEX, from Tag 0FEN), and `ch^H_n(ψ²(α')) = 2^n ch^H_n(α')` (Tag 0FIA, from Tag 0FEJ), so `ch^H_n(α') = 0` for `n ≠ i`. Uniqueness: the classes `ch(α) ∩ [X]`, `α ∈ K₀(Vect(X))`, span `CH^*(X) ⊗ 𝐐` over `𝐐` (Tag 0FEY), and an additive map into an `F`-vector space is `𝐐`-linear. ## Main definitions * `Stacks.WeilCohomology.FirstChernClassData.IsCohomologicalChernCharacter.rationalLift` — `ch^H` on `K₀(Vect(X)) ⊗ 𝐐`, in coordinates. * `Stacks.WeilCohomology.FirstChernClassData.IsCohomologicalChernCharacter.cycleClassMap` — **the cycle class map `γ`**. ## Main results * `Stacks.WeilCohomology.FirstChernClassData.existsUnique_cycleClassMap` — **Tag 0FIF.** ## References * [Stacks Project, Tag 0FIF](https://stacks.math.columbia.edu/tag/0FIF) * [Stacks Project, Tag 0FIE](https://stacks.math.columbia.edu/tag
<<<<< END library documentation on tag 0FIF, from ChernClassCycleClassMap.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FIF, from CycleClassMap.lean, module docstring (excerpt) >>>>>
FEM), and `γ` is `ch^H` transported along its inverse. Compatibility with pullbacks is inherited from the two maps being transported, and the grading comes from the second Adams operator: a cycle class of codimension `i` corresponds to a `2^i`-eigenvector of `ψ²`, and `ch^H` of such an eigenvector lies in `H^{2i}(X)(i)` by Tag 0FIA. ## Main definitions * `Stacks.WeilCohomology.CycleClassSetup`: the inputs the source's proof consumes — the three contravariant functors `K₀(Vect(-)) ⊗ ℚ`, `CH^*(-) ⊗ ℚ` and `⨁_{i ≥ 0} H^{2i}(-)(i)` with their gradings, the cohomological Chern character of Tag 0FIE, the Chern character isomorphism of Tags 0FEY and 0FEM, and the second Adams operator of Tag 0FEJ with the two eigenvalue statements. * `Stacks.WeilCohomology.IsCycleClassRule`: the three properties of Tag 0FIF's rule — graded, compatible with pullbacks, and `γ(ch(α) ∩ [X]) = ch^H(α)`. * `Stacks.WeilCohomology.CycleClassSetup.cycleClassMap`: **the cycle class map `γ`**, the cohomological Chern character transported along the inverse of the Chern character isomorphism. ## Main results * `Stacks.WeilCohomology.CycleClassSetup.isCycleClassRule_cycleClassMap`: **the existence half of Tag 0FIF.** The transported map has the three properties. * `Stacks.WeilCohomology.eq_of_isCycleClassRule`: **the uniqueness half of Tag 0FIF.** Two rules with those properties are equal — indeed the third property alone determines the rule, since the Chern character isomorphism is surjective. ## The statement as printed, and the statement proved The source writes the defining property as `ch^H(α) = γ(ch(α))`. That does not typecheck as printed: `ch(α)` is a Chern character, and what the proof substitutes into `γ` is the cycle class `ch(α) ∩ [X]`, which lives in `CH^*(X) ⊗ ℚ` and not in `CH^*(X)`. The form proved here is the one the proof defines, `γ(ch(α) ∩ [X]) = ch^H(α)`, with `γ` taken on `CH^*(X) ⊗ ℚ`. Taking `γ` there rather than on `CH^*(X)` is the same choice: the source's rule on `CH^*(X)` is the composition of this one with `CH^*(X) → CH^*(X) ⊗ ℚ`, and the defining equation, which is an equation between classes in `CH^*(X) ⊗ ℚ`, determines the rule exactly where it is stated here. The grading clause is read the same way, `γ(CH^i(X) ⊗ ℚ) ⊆ H^{2i}(X)(i)`. ## The dictionary `𝒞` is the category of smooth projective schemes over `k`, and for an object `X`: * `K X` is `K₀(Vect(X)) ⊗ ℚ` and `kPull` is pullback of finite locally free modules; * `CH X` is `CH^*(X) ⊗ ℚ`, `chPull` is the Gysin pullback `f^!`, and `chGrade X i` is the codimension-`i` part; * `A X` is `⨁_{i ≥ 0} H^{2i}(X)(i)`, a commutative ring because its summands sit in even degrees and a `ℚ`-algebra because `F` has characteristic zero, `aPull` is `f^*`, and `aGrade X i` is `H^{2i}(X)(i)`; * `chH` is the cohomological Chern character `ch^H` of Tag 0FIE and `chH_pull` its compatibility with pullbacks, which is the other half of that tag; * `chCap` is `α ↦ ch(α) ∩ [X]`, an isomorphism by Chow Homology, Tag 0FEY, and a ring isomorphism by Chow Homology, Tag 0FEM; `chCap_pull` is Chow Homology's compatibility of Chern classes with the Gysin maps; * `adams` is the second Adams operator `ψ²` of Chow Homology, Tag 0FE
<<<<< END library documentation on tag 0FIF, from CycleClassMap.lean, module docstring (excerpt) >>>>>

## Tag 0FV4 (more-morphisms-lemma-get-NL)

<<<<< BEGIN Stacks text as printed, tag 0FV4 >>>>>
\begin{lemma}
\label{lemma-get-NL}
Let $f : X \to Y$ be a morphism of schemes which factors
as $f = g \circ i$ with $i$ an immersion and $g : P \to Y$
formally smooth (for example smooth). Then there is a canonical isomorphism
$$
\NL_{X/Y} \cong \left(\mathcal{C}_{X/P} \to i^*\Omega_{P/Y}\right)
$$
in $D(\mathcal{O}_X)$ where the conormal sheaf $\mathcal{C}_{X/P}$
is placed in degree $-1$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FV4 >>>>>

<<<<< BEGIN opening of the section that contains tag 0FV4 >>>>>
\section{The naive cotangent complex}
\label{section-netherlander}

\noindent
This section is the continuation of
Modules, Section \ref{modules-section-netherlander}
which in turn continues the discussion in
Algebra, Section \ref{algebra-section-netherlander}.
<<<<< END opening of the section that contains tag 0FV4 >>>>>

<<<<< BEGIN library documentation on tag 0FV4, from NaiveCotangentPullbackFormallySmooth.lean, comment on the tag attribute (excerpt) >>>>>
the pullback step: H^{-1}(i^*NL_{P/Y}) = 0, the detail the source omits
<<<<< END library documentation on tag 0FV4, from NaiveCotangentPullbackFormallySmooth.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FV4, from NaiveCotangentPullbackFormallySmooth.lean, declaration docstring (excerpt) >>>>>
/-- **The pullback step of [Stacks Project, Tag 0FV4]: the vanishing `H^{-1}(i^*NL_{P/Y}) = 0`.** For a formally smooth morphism of schemes `g : P ⟶ Y` and an arbitrary morphism `i : X ⟶ P` the degree `-1` cohomology sheaf of the termwise pullback along `i` of `NL_{P/Y}` vanishes. This is the step the source records as a small detail omitted, and obtains from local projectivity of `Ω_{P/Y}` — the locally projective clause of [Stacks Project, Tag 0D0L] — through [Stacks Project, Tag 0FUY]. The pullback of sheaves of modules is only right exact, so this does not follow from the vanishing `H^{-1}(NL_{P/Y}) = 0` before pullback; what makes it true is that local projectivity splits the one differential of `NL_{P/Y}` at every stalk, and a split monomorphism stays one under any functor. See the `Route` section of this file. Only this step of 0FV4 is covered; see the `Scope` section of this file. -/
<<<<< END library documentation on tag 0FV4, from NaiveCotangentPullbackFormallySmooth.lean, declaration docstring (excerpt) >>>>>

## Tag 0FXE (derived-lemma-uniqueness-maps-postnikov-systems)

<<<<< BEGIN Stacks text as printed, tag 0FXE >>>>>
\begin{lemma}
\label{lemma-uniqueness-maps-postnikov-systems}
Let $\mathcal{D}$ be a triangulated category. Given a map
(\ref{equation-map-complexes}) assume we are given
Postnikov systems for both complexes. If
\begin{enumerate}
\item $\Hom(X_i[i], Y'_n[n]) = 0$ for $i = 1, \ldots, n$, or
\item $\Hom(Y_n[n], X'_{n - i}[n - i]) = 0$ for $i = 1, \ldots, n$, or
\item $\Hom(X_{j - i}[-i + 1], X'_j) = 0$ and
$\Hom(X_j, X'_{j - i}[-i]) = 0$ for $j \geq i > 0$,
\end{enumerate}
then there exists at most one morphism between these Postnikov systems.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FXE >>>>>

<<<<< BEGIN opening of the section that contains tag 0FXE >>>>>
\section{Postnikov systems}
\label{section-postnikov}

\noindent
A reference for this section is \cite{Orlov-K3}. Let $\mathcal{D}$
be a triangulated category. Let
$$
X_n \to X_{n - 1} \to \ldots \to X_0
$$
be a complex in $\mathcal{D}$. In this section we consider the problem
of constructing a ``totalization'' of this complex.
<<<<< END opening of the section that contains tag 0FXE >>>>>

<<<<< BEGIN library documentation on tag 0FXE, from PostnikovSystems.lean, declaration docstring (excerpt) >>>>>
/-- Let `Xₙ ⟶ ⋯ ⟶ X₀` and `X'ₙ ⟶ ⋯ ⟶ X'₀` be complexes in a pretriangulated category, let `f i : Xᵢ ⟶ X'ᵢ` be a family of morphisms, and let `S`, `S'` be Postnikov systems for the two complexes, with objects `Yᵢ`, `Y'ᵢ`. If 1. every morphism `Xᵢ⟦i⟧ ⟶ Y'ₙ⟦n⟧` with `i ≥ 1` is zero, or 2. every morphism `Yₙ⟦n⟧ ⟶ X'ⱼ⟦j⟧` with `j < n` is zero, or 3. every morphism `Xᵢ⟦i - j + 1⟧ ⟶ X'ⱼ` and every morphism `Xⱼ ⟶ X'ᵢ⟦i - j⟧` with `i < j` is zero, then any two morphisms of Postnikov systems `S ⟶ S'` over `f` — families `g i : Yᵢ ⟶ Y'ᵢ` compatible with the morphisms `Yᵢ ⟶ Xᵢ`, `Xᵢ₊₁ ⟶ Yᵢ` and `Yᵢ ⟶ Yᵢ₊₁⟦1⟧` of the two systems — induce the same morphism `Yₙ ⟶ Y'ₙ` on the totalizations. Under (3) they agree in every component (`PostnikovSystem.subsingleton_hom_of_hom_shift_eq_zero`); under (1) or (2) the intermediate components need not agree (`PostnikovSystem.exists_not_subsingleton_hom` in `StacksFrontier.CategoryTheory.Triangulated.PostnikovSystemsCounterexample`), and the uniqueness of the totalization component is the corrected form of these two cases. -/
<<<<< END library documentation on tag 0FXE, from PostnikovSystems.lean, declaration docstring (excerpt) >>>>>

