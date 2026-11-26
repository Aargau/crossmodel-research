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

Tags in this packet, in order: 0AFD, 07FT, 05UY, 0378, 07EV, 07FH, 07FJ, 06AC, 07IE, 074E, 06UM, 07ID, 05ZT, 053I

## Tag 0AFD (examples-remark-contradict-aoki)

<<<<< BEGIN Stacks text as printed, tag 0AFD >>>>>
\begin{remark}
\label{remark-contradict-aoki}
Proposition \ref{proposition-nonalghomstack} contradicts
\cite[Theorem 1.1]{AokiHomStacks}. The problem is the non-effectivity
of formal objects for $\underline{\Mor}_S(X, [S/A])$. The same problem
is mentioned in the Erratum \cite{AokiHomStacksErr} to
\cite{AokiHomStacks}. Unfortunately, the Erratum goes on
to assert that $\underline{\Mor}_S(\mathcal{Y}, \mathcal{Z})$
is algebraic if $\mathcal{Z}$ is separated, which also contradicts
Proposition \ref{proposition-nonalghomstack} as $[S/A]$ is separated.
\end{remark}
<<<<< END Stacks text as printed, tag 0AFD >>>>>

<<<<< BEGIN opening of the section that contains tag 0AFD >>>>>
\section{An example of a non-algebraic Hom-stack}
\label{section-non-algebraic-hom-stack}

\noindent
Let $\mathcal{Y}, \mathcal{Z}$ be algebraic stacks over a scheme $S$.
The {\it Hom-stack} $\underline{\Mor}_S(\mathcal{Y}, \mathcal{Z})$
is the stack in groupoids over $S$ whose category of sections over
a scheme $T$ is given by the category
$$
\Mor_T(\mathcal{Y} \times_S T, \mathcal{Z} \times_S T)
$$
whose objects are $1$-morphisms and whose morphisms are $2$-morphisms.
We omit the proof this is indeed a stack in groupoids over
$(\Sch/S)_{fppf}$ (insert future reference here). Of course, in
general the Hom-stack will not be algebraic. In this section we
give an example where it is not true and where $\mathcal{Y}$ is
representable by a proper flat scheme over $S$ and $\mathcal{Z}$
is smooth and proper over $S$.

\medskip\noindent
Let $k$ be an algebraically closed field which is not the algebraic
closure of a finite field. Let $S = \Spec(k[[t]])$
and $S_n = \Spec(k[t]/(t^n)) \subset S$. Let $f : X \to S$ be a map
satisfying the following
\begin{enumerate}
\item $f$ is projective and flat, and its fibres are geometrically
connected curves,
\item the fibre $X_0 = X \times_S S_0$ is a nodal curve with smooth
irreducible components whose dual graph has a loop consisting of
rational curves,
\item $X$ is a regular scheme.
\end{enumerate}
To make such a surface $X$ we can take for example
$$
X\quad :\quad T_0T_1T_2 - t(T_0^3 + T_1^3 + T_2^3) = 0
$$
in $\mathbf{P}^2_{k[[t]]}$. Let $A_0$ be a non-zero abelian variety over $k$
for example an elliptic curve.  Let $A = A_0 \times_{\Spec(k)} S$ be the
constant abelian scheme\footnote{An abelian scheme over a base $S$ is
a flat proper group scheme of finite presentation over $S$ all of
whose fibres are abelian varieties.}
over $S$ associated to $A_0$. We will show that the
stack $\mathcal{X} = \underline{\Mor}_S(X, [S/A]))$ is not algebraic.

\medskip\noindent
Recall that $[S/A]$ is on the one hand the quotient stack of $A$ acting
<<<<< END opening of the section that contains tag 0AFD >>>>>

<<<<< BEGIN library documentation on tag 0AFD, from HomStackSeparatedTargetCriterionUnconditional.lean, comment on the tag attribute (excerpt) >>>>>
the mathematical assertion of the remark and not its bibliography: the criterion the Erratum asserts -- that a Hom-stack is algebraic as soon as its target is separated -- is false, because the target [S/A] of a Hom-stack with a non-effective formal object is separated. Separatedness of [S/A] is derived from Stacks 0DTY part (6) read at the groupoid of the trivial action and from separatedness of the stack of the affine base Spec k[[t]]; A is any group algebraic space over S that is proper, flat and locally of finite presentation, the clauses of the source's abelian scheme that the remark uses. Non-algebraicity is derived from Stacks 07X8 of this library. The Hom-stack Mor_S(X, [S/A]) is not defined in this library, so Mor is an arbitrary assignment and the source's Lemma 0AFB for it -- a formal object of Mor Y Z that is not effective -- is the input hξ (0AFB and 0AFC: item C6003). The bibliographic claims about AokiHomStacks and its Erratum are cited in the docstring only
<<<<< END library documentation on tag 0AFD, from HomStackSeparatedTargetCriterionUnconditional.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AFD, from HomStackSeparatedTargetCriterionUnconditional.lean, module docstring (excerpt) >>>>>
) needs. * **The Hom-stack of the example is not algebraic.** If `Mor 𝒴 𝒵` were algebraic, every formal object of it would be effective by Stacks 07X8 of this library, `Deformation.Artin.FormalObject.isEffective_of_isAlgebraicStack_of_isFiberedInGroupoids`; the input `hξ` is a formal object of `Mor 𝒴 𝒵` that is not effective. Nothing among the inputs asserts that the criterion fails, that `𝒵` is separated, or that any Hom-stack is non-algebraic. This library defines the Hom-stack `Mor_S(X, 𝒵)` from an object `X` of the site (`AlgebraicGeometry.Stack.homStack`, whose instance `Mor_S(X, [S/A])` is the subject of Stacks 0AFB and Stacks 0AFC in `StacksFrontier.Examples.Stacks.NonAlgebraicHomStack.Main`), but no Hom-stack `Mor_S(𝒴, 𝒵)` of two algebraic stacks. The criterion is therefore stated for an arbitrary assignment `Mor` of a based category over the site to a pair of algebraic stacks, and the input `hξ` is what pins that assignment to the source's example; for `Mor_S(X, [S/A])` such a non-effective formal object is produced by the proof of Stacks 0AFB, `Stacks.Examples.NonAlgebraicHomStack.Situation.exists_not_restriction_homStackClassifyingStack`, from the identification of the fibre categories of the Hom-stack with groupoids of fppf `A₀`-torsors. See the module documentation of `StacksFrontier.Examples.Stacks.NonAlgebraicHomStack`. The bibliographic content of the remark — that Stacks 0AFC contradicts [Theorem 1.1, AokiHomStacks], that the same problem is mentioned in the Erratum, and that it is the Erratum which goes on to assert the separated-target criterion — is not formalized. Only the mathematical assertion the remark makes about that criterion is, and the citation is recorded here. ## Which separatedness The source's *separated* is unqualified, which is the absolute notion of Stacks 050D part (7), and that is the notion used here: it makes the refuted criterion weaker and so the refutation stronger than it would be with separatedness over the base. Reaching the absolute notion from the one over the base needs separatedness of the algebraic stack of the base scheme of the site, which holds because `S = Spec k⟦t⟧` is affine (`AlgebraicGeometry.Stack.isAbsolutelySeparated_schemeStack_of_isAffine`). ## References * [Stacks Project, Tag 0AFC](https://stacks.math.columbia.edu/tag/0AFC) * [Stacks Project, Tag 0AFD](https://stacks.math.columbia.edu/tag/0AFD) * [Stacks Project, Tag 050D](https://stacks.math.columbia.edu/tag/050D) * [Stacks Project, Tag 07X8](https://stacks.math.columbia.edu/tag/07X8) * [Stacks Project, Tag 0DTY](https://stacks.math.columbia.edu/tag/0DTY) -/
<<<<< END library documentation on tag 0AFD, from HomStackSeparatedTargetCriterionUnconditional.lean, module docstring (excerpt) >>>>>

## Tag 07FT (smoothing-item-NP)

<<<<< BEGIN Stacks text as printed, tag 07FT (the tag is the one item labelled item-NP of this list) >>>>>
\begin{proof}
The lemma is proven by the following steps in the given order.
We will justify each of these steps below.
\begin{enumerate}
\item
\label{item-power}
Pick an integer $N > 0$ such that
$\mathfrak q^N\Lambda_\mathfrak q \subset H_{A/k}\Lambda_\mathfrak q$.
\item
\label{item-generators}
Pick generators $a_1, \ldots, a_t \in A$ of the ideal $H_{A/R}$.
\item
\label{item-dimension}
Set $d = \dim(\Lambda_\mathfrak q)$.
\item
\label{item-standardizer}
Set $B = A[x_1, \ldots, x_d, z_{ij}]/(x_i^{2N} - \sum z_{ij}a_j)$.
\item
\label{item-elkik}
Consider $B$ as a $k[x_1, \ldots, x_d]$-algebra and let
$B \to C$ be as in
Lemma \ref{lemma-improve-presentation}.
We also obtain a section $C \to B$.
\item
\label{item-strictly-standard}
Choose $c > 0$ such that each $x_i^c$
is strictly standard in $C$ over $k[x_1, \ldots, x_d]$.
\item
\label{item-set-n}
Set $n = N + dc$ and $e = 8c$.
\item
\label{item-set-E}
Let $E \subset \Lambda_\mathfrak q/\mathfrak q^n\Lambda_\mathfrak q$
be the images of generators of $A$ as a $k$-algebra.
\item
\label{item-NP}
Choose an integer $m$ and a $k$-algebra map
$\varphi : k[y_1, \ldots, y_m] \to \Lambda$
and a factorization by local Artinian rings
$$
k[y_1, \ldots, y_m]_\mathfrak p/\mathfrak p^n k[y_1, \ldots, y_m]_\mathfrak p
\to D \to
\Lambda_\mathfrak q/\mathfrak q^n\Lambda_\mathfrak q
$$
such that the first arrow is essentially smooth, the second is flat,
$E$ is contained in $D$, with $\mathfrak p = \varphi^{-1}(\mathfrak q)$
the map $k[y_1, \ldots, y_m]_\mathfrak p \to \Lambda_\mathfrak q$ is
flat, and $\mathfrak p \Lambda_\mathfrak q = \mathfrak q \Lambda_\mathfrak q$.
\item
\label{item-choose-pii}
Choose $\pi_1, \ldots, \pi_d \in \mathfrak p$ which map to a
regular system of parameters of $k[y_1, \ldots, y_m]_\mathfrak p$.
\item
\label{item-set-R}
Let $R = k[y_1, \ldots, y_m, t_1, \ldots, t_m]$ and $\gamma_i = \pi_i t_i$.
\item
\label{item-modify-pii}
If necessary modify the choice of $\pi_i$ such that
for $i = 1, \ldots, d$ we have 
$$
\text{Ann}_{R/(\gamma_1^e, \ldots, \gamma_{i - 1}^e)R}(\gamma_i)
=
\text{Ann}_{R/(\gamma_1^e, \ldots, \gamma_{i - 1}^e)R}(\gamma_i^2)
$$
\item
\label{item-choose-deltai}
There exist $\delta_1, \ldots, \delta_d \in \Lambda$,
$\delta_i \not \in \mathfrak q$ and a factorization
$D \to D' \to \Lambda_\mathfrak q/\mathfrak q^n\Lambda_\mathfrak q$
with $D'$ local Artinian, $D \to D'$ essentially smooth, the map
$D' \to \Lambda_\mathfrak q/\mathfrak q^n\Lambda_\mathfrak q$
flat such that, with $\pi_i' = \delta_i \pi_i$, we have for
$i = 1, \ldots, d$
\begin{enumerate}
\item $(\pi_i')^{2N} = \sum a_j\lambda_{ij}$ in $\Lambda$ where
$\lambda_{ij} \bmod \mathfrak q^n\Lambda_\mathfrak q$ is an element of $D'$,
\item $\text{Ann}_{\Lambda/({\pi'}_1^e, \ldots, {\pi'}_{i - 1}^e)}({\pi'}_i) =
\text{Ann}_{\Lambda/({\pi'}_1^e, \ldots, {\pi'}_{i - 1}^e)}({\pi'}_i^2)$,
\item $\delta_i \bmod \mathfrak q^n\Lambda_\mathfrak q$ is an element of $D'$.
\end{enumerate}
<<<<< END Stacks text as printed, tag 07FT (the tag is the one item labelled item-NP of this list) >>>>>

<<<<< BEGIN opening of the section that contains tag 07FT >>>>>
\section{Inseparable residue fields}
\label{section-inseparable}

\noindent
In this section we explain how to solve a local problem in the case
of an inseparable residue field extension.
<<<<< END opening of the section that contains tag 07FT >>>>>

<<<<< BEGIN library documentation on tag 07FT, from ArtinianApproximationGeneral.lean, comment on the tag attribute (excerpt) >>>>>
The lemma in full generality: for every field k of characteristic p > 0, every Noetherian geometrically regular k-algebra Λ, every prime 𝔮 of Λ, every n ≥ 1 and every finite subset E of Λ_𝔮/𝔮^nΛ_𝔮, there are m and a k-algebra map φ : k[y_1, …, y_m] → Λ such that, with 𝔭 = φ⁻¹(𝔮), the induced local map k[y]_𝔭 → Λ_𝔮 is flat with 𝔭Λ_𝔮 = 𝔮Λ_𝔮, and the induced map k[y]_𝔭/𝔭^n → Λ_𝔮/𝔮^nΛ_𝔮 factors through a local Artinian subring D containing E by an essentially smooth map followed by a flat one. The three clauses of Stacks 07FH that this consumes are proved in `Stacks.Smoothing.exists_mvPolynomial_factorization_mem_isEssentiallySmooth_flat_of_charP`; the λ-choice of the source's proof of 07FH is not justified by its text and is false for a general member of the directed family of 07FG, and the repair is due to Brian Nugent.
<<<<< END library documentation on tag 07FT, from ArtinianApproximationGeneral.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 07FT, from ArtinianApproximationGeneral.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 07FT in full generality**, the predicate `Stacks.Smoothing.HasArtinianApproximationData` proved: for every field `k` of characteristic `p > 0`, every Noetherian geometrically regular `k`-algebra `Λ`, every prime `𝔮` of `Λ`, every `n ≥ 1` and every finite subset `E` of `Λ_𝔮/𝔮^nΛ_𝔮`, the Artinian approximation data exist. This was item (9) of the proof of Stacks 07FJ, carried as a hypothesis there and in `Stacks.Smoothing.TwistedQuotientResolution`. The λ-choice of Stacks 07FH, on which it turns, is not justified by the source's text; **the repair implemented here is due to Brian Nugent**. This is the only declaration carrying `@[stacks 07FT]`: the special case `Stacks.Smoothing.exists_mvPolynomial_localArtinianFactorization_mem`, which assumes in addition that the residue field `κ(𝔮)` is essentially of finite type over `k`, is untagged. -/
<<<<< END library documentation on tag 07FT, from ArtinianApproximationGeneral.lean, declaration docstring (excerpt) >>>>>

## Tag 05UY (sites-lemma-skyscraper-functor-exact)

<<<<< BEGIN Stacks text as printed, tag 05UY >>>>>
\begin{lemma}
\label{lemma-skyscraper-functor-exact}
Let $\mathcal{C}$ be a site. Let
$p : \Sh(pt) \to \Sh(\mathcal{C})$ be a point of
the topos associated to $\mathcal{C}$.
The functor $p_* : \textit{Sets} \to \Sh(\mathcal{C})$
has the following properties: It commutes with arbitrary limits,
it is left exact, it is faithful, it transforms surjections into surjections,
it commutes with coequalizers, it reflects injections, it reflects
surjections, and it reflects isomorphisms.
\end{lemma}
<<<<< END Stacks text as printed, tag 05UY >>>>>

<<<<< BEGIN opening of the section that contains tag 05UY >>>>>
\section{Points}
\label{section-points}
<<<<< END opening of the section that contains tag 05UY >>>>>

<<<<< BEGIN library documentation on tag 05UY, from Topos.lean, comment on the tag attribute (excerpt) >>>>>
transforms surjections into surjections. The other claim of the same sentence of the source — that `p_*` commutes with coequalizers — is FALSE and is not claimed anywhere in this file; see `Point.subsingleton_fiber_of_preservesCoequalizers`
<<<<< END library documentation on tag 05UY, from Topos.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 05UY, from ToposCoequalizer.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 05UY, the coequalizer clause in its corrected form.** The pushforward `p_*` of a point of a topos commutes with the coequalizer of `f, g : R ⇉ E` whenever the relation `{(f r, g r)}` on `E` is an equivalence relation, i.e. it carries the quotient `E → E / ~` by an equivalence relation to a coequalizer in `Sh(C)`. The clause "commutes with coequalizers" of Stacks 05UY is false for arbitrary pairs (`GrothendieckTopology.Point.not_preservesCoequalizers_pushforward_pointOfTopos_pointBot`), and this is the statement that survives (see `errata.md`, 05UY). The quotient by an equivalence relation is a split coequalizer (`Types.isSplitCoequalizerOfEquivalence`), and split coequalizers are preserved by every functor (Mathlib's `IsSplitCoequalizer.map`). -/
<<<<< END library documentation on tag 05UY, from ToposCoequalizer.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 05UY, from ToposCoequalizer.lean, declaration docstring (excerpt) >>>>>
/-! # The coequalizer clause of Stacks 05UY Stacks 05UY asserts that the pushforward `p_* : Set ⥤ Sh(C)` of a point `p` of a topos commutes with coequalizers. That clause is false (see `errata.md`, 05UY); the other seven properties of `p_*` listed in 05UY are the theorems `PointOfTopos.*_pushforward` of `StacksFrontier/CategoryTheory/Sites/Point/Topos.lean`. ## Main results * `PointOfTopos.preservesColimit_pushforward_of_equivalence`: the corrected clause. For every point `p` of every topos, `p_*` commutes with the coequalizer of `f, g : R ⇉ E` whenever the relation `{(f r, g r)}` is an equivalence relation on `E`. * `GrothendieckTopology.Point.not_preservesCoequalizers_pushforward_pointOfTopos_pointBot`: the clause as stated fails, for the point of the topos of presheaves on `WalkingParallelPair` attached to the object `zero`. The corrected clause rests on `Types.isSplitCoequalizerOfEquivalence`: the quotient of a set by an equivalence relation is a *split* coequalizer, and split coequalizers are preserved by every functor (Mathlib's `IsSplitCoequalizer.map`). The counterexample transports `Point.subsingleton_fiber_of_preservesCoequalizers` across `Sh(C, ⊥) ≌ PSh(C)` (`sheafBotEquivalence`). ## References * [Stacks Project, Tag 05UY](https://stacks.math.columbia.edu/tag/05UY) -/
<<<<< END library documentation on tag 05UY, from ToposCoequalizer.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 05UY, from Topos.lean, module docstring (excerpt) >>>>>
f the site (Stacks 00YA (1)). * `CategoryTheory.GrothendieckTopology.Point.sheafFiberComparison`: the canonical comparison from the stalk functor, sending a germ represented by `(U, x, σ)` to the image of `x` under the map induced by `σ : h_U^# ⟶ F` (Stacks 00YA (2)). ## Main results * `PointOfTopos.exists_sitePoint_fiber_eq`: the functor `U ↦ p⁻¹(h_U^#)` is, on the nose, the fiber functor of a site point (Stacks 00YA (2)). * `PointOfTopos.isIso_sheafFiberComparison`: the canonical comparison identifies the reconstructed stalk functor with `p.inverseImage` (Stacks 00YA (2)). * `PointOfTopos.isIso_conjugate_sheafFiberComparison`: the adjoint mate of that comparison identifies `p.pushforward` with the reconstructed skyscraper functor (Stacks 00YA (2)). ### Stacks 05UY Stacks 05UY lists eight properties of `p_* : Set ⥤ Sh(C)` for `p` a point of the topos `Sh(C)`. Seven of them are proved here, for an arbitrary point of an arbitrary topos, in the form `PointOfTopos.*_pushforward`: 1. it commutes with arbitrary limits (`preservesLimitsOfSize_pushforward`); 2. it is left exact (`preservesFiniteLimits_pushforward`); 3. it is faithful (`faithful_pushforward`); 4. it transforms surjections into surjections (`preservesEpimorphisms_pushforward`); 5. it reflects injections (`reflectsMonomorphisms_pushforward`); 6. it reflects surjections (`reflectsEpimorphisms_pushforward`); 7. it reflects isomorphisms (`reflectsIsomorphisms_pushforward`). The eighth, "it commutes with coequalizers", is false as stated (`Point.not_preservesCoequalizers_pushforward_pointOfTopos_pointBot`, below); its corrected form, that `p_*` commutes with the coequalizer of a pair which is an equivalence relation on its target, is `preservesColimit_pushforward_of_equivalence`. Both are in `StacksFrontier/CategoryTheory/Sites/Point/ToposCoequalizer.lean`. As in `StacksFrontier/CategoryTheory/Sites/Subtopos/ClosedImmersion.lean`, "injection", "surjection" and "isomorphism" of sheaves are rendered as monomorphism, epimorphism and isomorphism. ## Implementation notes In Stacks 00YA (2), equality of points of the topos is expressed by the canonical comparison isomorphism of inverse image functors and its adjoint mate on pushforwards. The comparison is defined for any functor on sheaves and any natural transformation on the fiber functors; `sheafFiberComparison_toPresheafFiber` gives its formula on germs. For a topos point and an isomorphism of fiber functors, the comparison and its mate are isomorphisms. Thus the identifications respect the given adjunctions, rather than merely identifying their underlying functors independently. The reconstruction uses `Sheaf.sheafifiedYoneda`, whose sheaves take values in `Type (max u v)` for a category with object universe `u` and morphism universe `v`. Thus both universes of the site remain arbitrary, and the category of elements of the reconstructed fiber is small in the universe of sets. No smallness restriction is added to the forward construction. The comparison is built first on the composite `sheafToPresheaf J _ ⋙ Φ.presheafFiber`, as `Point.presheafFiberComparison`, and only then transported to `Φ.sheafFiber`, which is that composite by definition
<<<<< END library documentation on tag 05UY, from Topos.lean, module docstring (excerpt) >>>>>

## Tag 0378 (topology-lemma-connected-fibres-connected-components)

<<<<< BEGIN Stacks text as printed, tag 0378 >>>>>
\begin{lemma}
\label{lemma-connected-fibres-connected-components}
Let $f : X \to Y$ be a continuous map of topological spaces.
Assume that
(a) $f$ is open,
(b) all fibres of $f$ are connected.
Then $f$ induces a bijection between the sets of connected
components of $X$ and $Y$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0378 >>>>>

<<<<< BEGIN opening of the section that contains tag 0378 >>>>>
\section{Connected components}
\label{section-connected-components}
<<<<< END opening of the section that contains tag 0378 >>>>>

<<<<< BEGIN library documentation on tag 0378, from OpenConnectedFibresCounterexample.lean, module docstring (excerpt) >>>>>
/-! # Open maps with connected fibres and connected components [Stacks Project, Tag 0378], corrected per `errata.md` (entry 0378, missing hypothesis). Let `f : X → Y` be a continuous map which is open *and closed* and whose fibres are connected. Then `f` induces a bijection between the sets of connected components of `X` and of `Y`. As printed, the tag assumes only that `f` is open. That statement is refuted by `Stacks.Topology.not_bijective_connectedComponentsMap_hyperbola`: let `X ⊆ ℝ²` be the union of the hyperbola `x * y = 1` and the line `x = 0`, with the subspace topology, let `Y = ℝ` and let `f` be the first projection. The fibre over `x ≠ 0` is the single point `(x, 1/x)` and the fibre over `0` is the line, so every fibre is connected (in particular nonempty). The map `f` is open, being the restriction to `X` of the open projection `ℝ² → ℝ`. But `X` has three connected components, the two branches of the hyperbola and the line, while `ℝ` has one. The source's proof takes a connected component `T` of `Y` and shows that `f⁻¹(T)` is connected by pushing a decomposition into two closed-and-open pieces down to `T`; the images of the pieces are open, and the argument needs them to be closed as well. ## Main results * `Stacks.Topology.bijective_connectedComponentsMap_of_isOpenMap_of_isClosedMap`: the corrected statement. * `Stacks.Topology.not_bijective_connectedComponentsMap_hyperbola`: the counterexample to the printed one. -/
<<<<< END library documentation on tag 0378, from OpenConnectedFibresCounterexample.lean, module docstring (excerpt) >>>>>

## Tag 07EV (more-algebra-lemma-cotangent-complex-symmetric-algebra)

<<<<< BEGIN Stacks text as printed, tag 07EV >>>>>
\begin{lemma}
\label{lemma-cotangent-complex-symmetric-algebra}
Let $A$ be a ring. Let $0 \to K \to A^{\oplus m} \to M \to 0$
be a sequence of $A$-modules. Consider the $A$-algebra
$C = \text{Sym}^*_A(M)$ with its presentation
$\alpha : A[y_1, \ldots, y_m] \to C$
coming from the surjection $A^{\oplus m} \to M$. Then
$$
\NL(\alpha) =
(K \otimes_A C \to \bigoplus\nolimits_{j = 1, \ldots, m} C \text{d}y_j)
$$
(see Algebra, Section \ref{algebra-section-netherlander})
in particular $\Omega_{C/A} = M \otimes_A C$.
\end{lemma}
<<<<< END Stacks text as printed, tag 07EV >>>>>

<<<<< BEGIN opening of the section that contains tag 07EV >>>>>
\section{Lifting}
\label{section-lifting}

\noindent
In this section we collection some lemmas concerning lifting
statements of the following kind: If $A$ is a ring and $I \subset A$
is an ideal, and $\overline{\xi}$ is some kind of structure over
$A/I$, then we can lift $\overline{\xi}$ to a similar kind of structure
$\xi$ over $A$ or over some \'etale extension of $A$. Here are some types
of structure for which we have already proved some results:
\begin{enumerate}
\item idempotents, see
Algebra, Lemmas \ref{algebra-lemma-lift-idempotents} and
\ref{algebra-lemma-lift-idempotents-noncommutative},
\item projective modules, see
Algebra, Lemmas \ref{algebra-lemma-lift-projective-module} and
\ref{algebra-lemma-lift-finite-projective-module},
\item finite stably free modules, see Lemma \ref{lemma-lift-stably-free},
\item basis elements, see
Algebra, Lemmas \ref{algebra-lemma-local-artinian-basis-when-flat} and
\ref{algebra-lemma-lift-basis},
\item ring maps, i.e., proving certain algebras are formally smooth, see
Algebra, Lemma \ref{algebra-lemma-polynomial-ring-formally-smooth},
Proposition \ref{algebra-proposition-smooth-formally-smooth}, and
Lemma \ref{algebra-lemma-smooth-strong-lift},
\item syntomic ring maps, see
Algebra, Lemma \ref{algebra-lemma-lift-syntomic},
\item smooth ring maps, see
Algebra, Lemma \ref{algebra-lemma-lift-smooth},
\item \'etale ring maps, see
Algebra, Lemma \ref{algebra-lemma-lift-etale},
\item factoring polynomials, see
Algebra, Lemma \ref{algebra-lemma-factor-mod-lift-etale}, and
\item Algebra, Section \ref{algebra-section-henselian} discusses henselian
local rings.
\end{enumerate}
The interested reader will find more results of this nature in
Smoothing Ring Maps, Section \ref{smoothing-section-presentations}
in particular
Smoothing Ring Maps, Proposition \ref{smoothing-proposition-lift-smooth}.

\medskip\noindent
Let $A$ be a ring and let $I \subset A$ be an ideal. Let $\overline{\xi}$
be some kind of structure over $A/I$. In the followin
<<<<< END opening of the section that contains tag 07EV >>>>>

<<<<< BEGIN library documentation on tag 07EV, from SymmetricAlgebra.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 07EV is false as printed.** The lemma asserts that for an exact sequence `0 → K → Aᵐ → M → 0` and `C = Sym_A(M)` presented by `α : A[y_1, …, y_m] → C`, the conormal module `J/J²` of `α` is `K ⊗_A C`, with `1 ⊗ k` corresponding to the class of the linear relation `∑ i(k)_j y_j`. This fails for `A = ℤ`, `K = ℤ²`, `i = 2`, `M = (ℤ/2)²`: the element `y₂ ⊗ e₁ - y₁ ⊗ e₂` of `C ⊗ K` is nonzero but goes to the class of `y₂ · 2y₁ - y₁ · 2y₂ = 0`. So no `C`-linear isomorphism `C ⊗[A] K ≃ P.Cotangent` sends `1 ⊗ₜ k` to that class. The correct statement is `cotangentComplex_of_isSymmetricAlgebra`, where the canonical map is surjective. -/
<<<<< END library documentation on tag 07EV, from SymmetricAlgebra.lean, declaration docstring (excerpt) >>>>>

## Tag 07FH (smoothing-lemma-solution-modulo)

<<<<< BEGIN Stacks text as printed, tag 07FH >>>>>
\begin{lemma}
\label{lemma-solution-modulo}
Let $k$ be a field of characteristic $p > 0$.
Let $\Lambda$ be a Noetherian geometrically regular $k$-algebra.
Let $\mathfrak q \subset \Lambda$ be a prime ideal.
Let $n \geq 1$ be an integer and let
$E \subset \Lambda_\mathfrak q/\mathfrak q^n\Lambda_\mathfrak q$
be a finite subset.
Then we can find $m \geq 0$ and
$\varphi : k[y_1, \ldots, y_m] \to \Lambda$ with the following properties
\begin{enumerate}
\item setting $\mathfrak p = \varphi^{-1}(\mathfrak q)$ we have
$\mathfrak q\Lambda_\mathfrak q = \mathfrak p \Lambda_\mathfrak q$
and $k[y_1, \ldots, y_m]_\mathfrak p \to \Lambda_\mathfrak q$ is flat,
\item there is a factorization by homomorphisms of local Artinian rings
$$
k[y_1, \ldots, y_m]_\mathfrak p/\mathfrak p^n k[y_1, \ldots, y_m]_\mathfrak p
\to D \to
\Lambda_\mathfrak q/\mathfrak q^n\Lambda_\mathfrak q
$$
where the first arrow is essentially smooth and the second is flat,
\item $E$ is contained in $D$ modulo $\mathfrak q^n\Lambda_\mathfrak q$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 07FH >>>>>

<<<<< BEGIN opening of the section that contains tag 07FH >>>>>
\section{Inseparable residue fields}
\label{section-inseparable}

\noindent
In this section we explain how to solve a local problem in the case
of an inseparable residue field extension.
<<<<< END opening of the section that contains tag 07FH >>>>>

<<<<< BEGIN library documentation on tag 07FH, from GlobalStage.lean, comment on the tag attribute (excerpt) >>>>>
All three clauses, in the generality of the tag: no hypothesis on κ(𝔮) beyond the tag's own (Λ Noetherian and geometrically regular over a field k of characteristic p, 𝔮 a prime, n ≥ 1, E a finite subset of Λ_𝔮/𝔮^nΛ_𝔮). Clause (1) is the ideal identity 𝔭Λ_𝔮 = 𝔮Λ_𝔮 together with flatness of k[y]_𝔭 → Λ_𝔮; clause (2) is the factorization of k[y]_𝔭/𝔭^n → Λ_𝔮/𝔮^nΛ_𝔮 through a local Artinian subring D by an essentially smooth map followed by a flat one; clause (3) is E ⊆ D. `Essentially smooth' is RingHom.IsEssentiallySmooth: essentially of finite presentation (Tag 00QM (2)) and formally smooth; the Stacks Project never defines the term. The λ-choice of the source's proof is not justified by its text and is false for a general member of the directed family of 07FG; the repair implemented here is due to Brian Nugent and is described in the module docstring and in `exists_global_stage_primePowerQuotient`.
<<<<< END library documentation on tag 07FH, from GlobalStage.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 07FH, from GlobalStage.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 07FH, all three clauses, in the generality of the tag.** Let `k` be a field of characteristic `p > 0`, let `Λ` be a Noetherian geometrically regular `k`-algebra, let `𝔮` be a prime of `Λ`, let `n ≥ 1` and let `E` be a finite subset of `Λ̄ = Λ_𝔮/𝔮^nΛ_𝔮`. Then there are `m ≥ 0` and a `k`-algebra map `φ : k[y_1, …, y_m] → Λ` such that, with `𝔭 = φ^{-1}(𝔮)`: * `𝔭 Λ_𝔮 = 𝔮 Λ_𝔮` and the induced local map `g : k[y_1, …, y_m]_𝔭 → Λ_𝔮` is flat — clause (1); * the map `u : k[y_1, …, y_m]_𝔭/𝔭^n → Λ̄` induced by `g` factors through a local Artinian subring `D` of `Λ̄` as an essentially smooth map `a` followed by the inclusion of `D`, which is flat — clause (2); * `E ⊆ D` — clause (3). No hypothesis is placed on `κ(𝔮)`. **The proof of clause (3) is Brian Nugent's**: see `exists_global_stage_primePowerQuotient` for his repair of the λ-choice, which the source's text leaves unjustified and which is false for a general member of the directed family of Stacks 07FG (two counterexamples are recorded in the implementation notes, the second of them his). The two ingredients are that the generating family of `𝔪_Λ̄` used to build the approximating subalgebra `D` is kept GLOBAL — chosen in `𝔮 ⊆ Λ` once and for all, so that `exists_stage` still grants freeness and the fibre's regular parameters can be extracted from it as a subfamily by Nakayama — and that the coefficient field is pushed up to one generated by residues of global elements `s^P`, `a·s^{P-1}` whose images lie in `σ(F)`, where `σ(f) = q(a)/q(s)` is an exact relation in `Λ̄` and `P` is a `p`-power at least `n`. The pair `s^P`, `a·s^{P-1}` generates what neither member does: their residues are `α^P` and `f·α^P`, of ratio `f`. -/
<<<<< END library documentation on tag 07FH, from GlobalStage.lean, declaration docstring (excerpt) >>>>>

## Tag 07FJ (smoothing-lemma-resolve-general)

<<<<< BEGIN Stacks text as printed, tag 07FJ >>>>>
\begin{lemma}
\label{lemma-resolve-general}
Let $k \to A \to \Lambda \supset \mathfrak q$ be as in
Situation \ref{situation-local} where
\begin{enumerate}
\item $k$ is a field of characteristic $p > 0$,
\item $\Lambda$ is Noetherian and geometrically regular over $k$,
\item $\mathfrak q$ is minimal over $\mathfrak h_A$.
\end{enumerate}
Then $k \to A \to \Lambda \supset \mathfrak q$ can be resolved.
\end{lemma}
<<<<< END Stacks text as printed, tag 07FJ >>>>>

<<<<< BEGIN opening of the section that contains tag 07FJ >>>>>
\section{Inseparable residue fields}
\label{section-inseparable}

\noindent
In this section we explain how to solve a local problem in the case
of an inseparable residue field extension.
<<<<< END opening of the section that contains tag 07FJ >>>>>

<<<<< BEGIN library documentation on tag 07FJ, from TwistedQuotientClosure.lean, comment on the tag attribute (excerpt) >>>>>
the lemma in full generality, with NO carried hypotheses: the whole of Situation 07F7 over a field of characteristic `p > 0`, with `𝔮` minimal over `𝔥_A`, and the conclusion `CanBeResolved k A Λ 𝔮`. Its two inputs are both proved in this library. The first is item (9), Stacks 07FT, `hasArtinianApproximationData`; the second is items (22)-(26), Stacks 07G6-07GA, `twistedQuotientLocallyResolvable`. The λ-choice in the source's proof of Stacks 07FH, on which 07FT turns, is not justified by the source's text and is false for a general member of the directed family of 07FG; the repair is due to BRIAN NUGENT, and is implemented in `exists_global_stage_primePowerQuotient`.
<<<<< END library documentation on tag 07FJ, from TwistedQuotientClosure.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 07FJ, from TwistedQuotientClosure.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 07FJ.** Let `k → A → Λ ⊃ 𝔮` be as in Situation 07F7 with `k` of characteristic `p > 0`, `A` of finite presentation over `k`, `Λ` Noetherian and geometrically regular over `k`, and `𝔮` minimal over `𝔥_A`. Then the chain can be resolved at `𝔮`. This is `Stacks.Smoothing.canBeResolvedInPositiveCharacteristic_of_locallyResolvable` with both of its hypotheses discharged: item (9), Stacks 07FT, by `Stacks.Smoothing.hasArtinianApproximationData`, and items (22)–(26) by `Stacks.Smoothing.twistedQuotientLocallyResolvable` above. Every one of the twenty-six items of the source's proof is therefore proved. -/
<<<<< END library documentation on tag 07FJ, from TwistedQuotientClosure.lean, declaration docstring (excerpt) >>>>>

## Tag 06AC (limits-lemma-descend-finite-locally-free)

<<<<< BEGIN Stacks text as printed, tag 06AC >>>>>
\begin{lemma}
\label{lemma-descend-finite-locally-free}
Notation and assumptions as in Situation \ref{situation-descent-property}.
If
\begin{enumerate}
\item $f$ is finite locally free (of degree $d$),
\item $f_0$ is locally of finite presentation,
\end{enumerate}
then $f_i$ is finite locally free (of degree $d$) for some $i \geq 0$.
\end{lemma}
<<<<< END Stacks text as printed, tag 06AC >>>>>

<<<<< BEGIN opening of the section that contains tag 06AC >>>>>
\section{Descending properties of morphisms}
\label{section-descent-of-properties}

\noindent
This section is the analogue of
Section \ref{section-descent}
for properties of morphisms over $S$.
We will work in the following situation.
<<<<< END opening of the section that contains tag 06AC >>>>>

<<<<< BEGIN library documentation on tag 06AC, from FiniteLocallyFree.lean, comment on the tag attribute (excerpt) >>>>>
the plain statement; the degree-d refinement is exists_isFiniteLocallyFreeOfRank_baseChange_of_isLimit. Carries the essential smallness of the index category, a hypothesis of the inputs without which the statement is false and which the source, having no universe hierarchy, states implicitly by indexing on a directed set
<<<<< END library documentation on tag 06AC, from FiniteLocallyFree.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 06AC, from FiniteLocallyFree.lean, declaration docstring (excerpt) >>>>>
/-- A morphism over a stage of a cofiltered inverse system of quasi-compact and quasi-separated schemes with affine transition morphisms, essentially small in the universe of the schemes, which is locally of finite presentation and whose base change to the limit is finite locally free, is finite locally free after base change to some later stage. -/
<<<<< END library documentation on tag 06AC, from FiniteLocallyFree.lean, declaration docstring (excerpt) >>>>>

## Tag 07IE (crystalline-remark-big-structure-morphism)

<<<<< BEGIN Stacks text as printed, tag 07IE >>>>>
\begin{remark}[Structure morphism]
\label{remark-big-structure-morphism}
In Situation \ref{situation-global}.
Consider the closed subscheme $S_0 = V(\mathcal{I}) \subset S$.
If we assume that $p$ is locally nilpotent on $S_0$ (which is always
the case in practice) then we obtain a situation as in
Definition \ref{definition-divided-power-thickening-X} with $S_0$ instead
of $X$. Hence we get a site $\text{CRIS}(S_0/S)$. If $f : X \to S_0$ is
the structure morphism of $X$ over $S$, then we get a commutative diagram
of morphisms of ringed topoi
$$
\xymatrix{
(X/S)_{\text{CRIS}}
\ar[r]_{f_{\text{CRIS}}} \ar[d]_{U_{X/S}} &
(S_0/S)_{\text{CRIS}} \ar[d]^{U_{S_0/S}} \\
\Sh((\Sch/X)_{Zar}) \ar[r]^{f_{big}} & \Sh((\Sch/S_0)_{Zar}) \ar[rd] \\
& & \Sh((\Sch/S)_{Zar})
}
$$
by Remark \ref{remark-functoriality-big-cris}. We think of the composition
$(X/S)_{\text{CRIS}} \to \Sh((\Sch/S)_{Zar})$ as the structure morphism of
the big crystalline site. Even if $p$ is not locally nilpotent on $S_0$
the structure morphism
$$
(X/S)_{\text{CRIS}} \longrightarrow \Sh((\Sch/S)_{Zar})
$$
is defined as we can take the lower route through the diagram above. Thus it
is the morphism of topoi corresponding to the cocontinuous
functor $\text{CRIS}(X/S) \to (\Sch/S)_{Zar}$ given by the rule
$(U, T, \delta)/S \mapsto U/S$, see
Sites, Section \ref{sites-section-cocontinuous-morphism-topoi}.
\end{remark}
<<<<< END Stacks text as printed, tag 07IE >>>>>

<<<<< BEGIN opening of the section that contains tag 07IE >>>>>
\section{The big crystalline site}
\label{section-big-site}

\noindent
We first define the big site. Given a divided power scheme
$(S, \mathcal{I}, \gamma)$ we say $(T, \mathcal{J}, \delta)$ is
a divided power scheme over $(S, \mathcal{I}, \gamma)$ if
$T$ comes endowed with a morphism $T \to S$ of divided power
schemes. Similarly, we say a divided power thickening $(U, T, \delta)$
is a divided power thickening over $(S, \mathcal{I}, \gamma)$
if $T$ comes endowed with a morphism $T \to S$ of divided power
schemes.
<<<<< END opening of the section that contains tag 07IE >>>>>

<<<<< BEGIN library documentation on tag 07IE, from StructureMorphism.lean, module docstring (excerpt) >>>>>
rget` and `Crystalline.GlobalCrystallineSituation.changeBase_comp_structureFunctor` record. [Stacks, Tag 07IE] and [Stacks, Tag 07MG] say *ringed* topoi. With the structure sheaf `𝒪_{X/S}` on the crystalline side **that is an error in the source**, which is why the squares in this file are squares of topoi; their ringed forms, for the structure sheaf `\underline{𝐆_a}` under which the assertion does hold, are recorded in the two files named below. A morphism of ringed topoi `((X/S)_CRIS, 𝒪_{X/S}) ⟶ (Sh((Sch/S)_Zar), 𝒪)` would need `τ^{-1} 𝒪 ⟶ 𝒪_{X/S}`, and the canonical comparison runs the other way: it is the surjection `𝒪_{X/S} ↠ \underline{𝐆_a} = τ^{-1}𝒪` with kernel `J_{X/S}` that the source itself displays in its section on the structure sheaf. A map in the required direction would be a canonical splitting of a divided power thickening, and there is none: with `S = Spec 𝐙_p`, `I = (p)`, `X = Spec 𝐅_p`, the object `(Spec 𝐅_p, Spec 𝐙/p², δ)` and `V = 𝐀¹_S`, the `S`-automorphism `t ↦ t + p` of `V` fixes the map `U → V` given by `t ↦ 0`, so naturality together with multiplicativity would force `p = 0` in `𝐙/p²`. The Stacks Project has acknowledged this on [Stacks, Tag 07IM] — Berthelot's *Cohomologie cristalline* III, Remarque 3.2.5 is cited in the comments there, and the body of 07IM now reads "commutative diagram of topoi" — but the correction was not propagated to 07IE or 07MG, which still carry the stale wording. So the squares recorded here, as squares of topoi, are the corrected statements of those two tags and not a weakening of them. The diagrams of [Stacks, Tag 07IE] and [Stacks, Tag 07MG] are diagrams of *ringed* topoi. The ring structures are not carried in this file, but they are not missing from the library: both the big crystalline topos and the big Zariski topos are equipped with a sheaf of rings, and the big crystalline structure sheaf is a sheaf, not merely a presheaf, of rings. The big crystalline structure sheaf `𝒪_{X/S}` is a sheaf of rings, `Crystalline.GlobalCrystallineSituation.crystallineStructureSheaf` of [Stacks, Tag 07IX], and is a sheaf of commutative rings too, `Crystalline.GlobalCrystallineSituation.structureSheaf_isSheaf`; and the big Zariski topos of a scheme is a ringed topos, `AlgebraicGeometry.zariskiOverRingedTopos`. The ringed form of the diagram of [Stacks, Tag 07IE] -- its corners as ringed topoi, and `U_{X/S}` and the structure morphism as morphisms of ringed topoi -- is `StacksFrontier.AlgebraicGeometry.Crystalline.BigSite.RingedStructureMorphism`, which imports this file, and the ringed form of the square of [Stacks, Tag 07MG] -- `f_CRIS` as a morphism of ringed topoi and the square commuting as a diagram of ringed topoi -- is `Crystalline.GlobalCrystallineSituation.changeBaseStructureSquareRinged` in `StacksFrontier.AlgebraicGeometry.Crystalline.BigSite.RingedChangeBase`. Note that the structure sheaf they put on `(X/S)_CRIS` is `U_{X/S}⁻¹𝒪`, the sheaf `\underline{𝐆_a} : (U, T, δ) ↦ Γ(U, 𝒪_U)` of [Stacks, Tag 07IN], and not `𝒪_{X/S}`; the reason is recorded in the first of them. ## References * [Stacks Project, Tag 03L5](https://stacks.math.columbia.edu/tag/03L5) * [Stacks Project, Tag 07ID](https://
<<<<< END library documentation on tag 07IE, from StructureMorphism.lean, module docstring (excerpt) >>>>>

## Tag 074E (brauer-lemma-simple-module-unique)

<<<<< BEGIN Stacks text as printed, tag 074E >>>>>
\begin{lemma}
\label{lemma-simple-module-unique}
Let $A$ be a finite simple $k$-algebra.
\begin{enumerate}
\item There exists exactly one simple $A$-module $M$ up to isomorphism.
\item Any finite $A$-module is a direct sum of copies of a simple module.
\item Two finite $A$-modules are isomorphic if and only if they
have the same dimension over $k$.
\item If $A = \text{Mat}(n \times n, K)$ with $K$ a finite skew field
extension of $k$, then $M = K^{\oplus n}$ is a simple $A$-module and
$\text{End}_A(M) = K^{op}$.
\item If $M$ is a simple $A$-module, then $L = \text{End}_A(M)$
is a skew field finite over $k$ acting on the left on $M$, we have
$A = \text{End}_L(M)$, and the centers of $A$ and $L$ agree.
Also $[A : k] [L : k] = \dim_k(M)^2$.
\item For a finite $A$-module $N$ the algebra $B = \text{End}_A(N)$ is a
matrix algebra over the skew field $L$ of (5). Moreover $\text{End}_B(N) = A$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 074E >>>>>

<<<<< BEGIN opening of the section that contains tag 074E >>>>>
\section{Lemmas on algebras}
\label{section-lemmas}

\noindent
Let $A$ be a $k$-algebra. Let $B \subset A$ be a subalgebra.
The {\it centralizer of $B$ in $A$} is the subalgebra
$$
C  = \{y \in A \mid xy = yx \text{ for all }x \in B\}.
$$
It is a $k$-algebra.
<<<<< END opening of the section that contains tag 074E >>>>>

<<<<< BEGIN library documentation on tag 074E, from SimpleAlgebra.lean, comment on the tag attribute (excerpt) >>>>>
(6): `A ≃ End_B(N)` for `N ≠ 0`; the zero module is excluded, see errata.md
<<<<< END library documentation on tag 074E, from SimpleAlgebra.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 074E, from SimpleAlgebra.lean, declaration docstring (excerpt) >>>>>
/-- Stacks 074E (6): for a nonzero finite `A`-module `N` and `B = Module.End A N`, the natural map `A → Module.End B N` is a bijective `k`-algebra map. -/
<<<<< END library documentation on tag 074E, from SimpleAlgebra.lean, declaration docstring (excerpt) >>>>>

## Tag 06UM (sites-section-pullback)

<<<<< BEGIN Stacks text as printed, tag 06UM (the tag is a whole section) >>>>>
\section{Pullback maps}
\label{section-pullback}

\noindent
It sometimes happens that a site $\mathcal{C}$ does
not have a final object. In this case we define the
global section functor as follows.

\begin{definition}
\label{definition-global-sections}
The {\it global sections} of a presheaf of sets $\mathcal{F}$ over a
site $\mathcal{C}$ is the set
$$
\Gamma(\mathcal{C}, \mathcal{F}) =
\Mor_{\textit{PSh}(\mathcal{C})}(*, \mathcal{F})
$$
where $*$ is the final object in the category of presheaves on
$\mathcal{C}$, i.e., the presheaf which associates to every object
a singleton.
\end{definition}

\noindent
Of course the same definition applies to sheaves as well.
Here is one way to compute global sections.

\begin{lemma}
\label{lemma-compute-global-sections}
Let $\mathcal{C}$ be a site. Let $a, b : V \to U$ be objects of $\mathcal{C}$
such that
$$
\xymatrix{
h_V^\# \ar@<1ex>[r] \ar@<-1ex>[r] & h_U^\# \ar[r] & {*}
}
$$
is a coequalizer in $\Sh(\mathcal{C})$. Then
$\Gamma(\mathcal{C}, \mathcal{F})$ is the equalizer of
$a^*, b^* : \mathcal{F}(U) \to \mathcal{F}(V)$.
\end{lemma}

\begin{proof}
Since $\Mor_{\Sh(\mathcal{C})}(h_U^\#, \mathcal{F}) = \mathcal{F}(U)$
this is clear from the definitions.
\end{proof}

\noindent
Now, let $f : \Sh(\mathcal{D}) \to \Sh(\mathcal{C})$ be a morphism of topoi.
Then for any sheaf $\mathcal{F}$ on $\mathcal{C}$ there is a pullback map
$$
f^{-1} :
\Gamma(\mathcal{C}, \mathcal{F})
\longrightarrow
\Gamma(\mathcal{D}, f^{-1}\mathcal{F})
$$
Namely, as $f^{-1}$ is exact it transforms $*$ into $*$. Hence a global
section $s$ of $\mathcal{F}$ over $\mathcal{C}$, which is a map
of sheaves $s : * \to \mathcal{F}$, can be pulled back to
$f^{-1}s : * = f^{-1}* \to f^{-1}\mathcal{F}$.

\medskip\noindent
We can generalize this a bit by considering a pair of sheaves
$\mathcal{F}$, $\mathcal{G}$ on $\mathcal{C}$, $\mathcal{D}$
together with a map $f^{-1}\mathcal{F} \to \mathcal{G}$. Then we
compose the construction above with the obvious map
$\Gamma(\mathcal{D}, f^{-1}\mathcal{F}) \to \Gamma(\mathcal{D}, \mathcal{G})$
to get a map
$$
\Gamma(\mathcal{C}, \mathcal{F})
\longrightarrow
\Gamma(\mathcal{D}, \mathcal{G})
$$
This map is sometimes also called a pullback map.

\medskip\noindent
A slightly more general construction which occurs frequently in nature
is the following. Suppose that we have a commutative diagram of
morphisms of topoi
$$
\xymatrix{
\Sh(\mathcal{D}) \ar[rd]_h \ar[rr]_f & &
\Sh(\mathcal{C}) \ar[ld]^g \\
& \Sh(\mathcal{B})
}
$$
Next, suppose that we have a sheaf $\mathcal{F}$ on $\mathcal{C}$.
Then there is a {\it pullback map}
$$
f^{-1} : g_*\mathcal{F} \longrightarrow h_*f^{-1}\mathcal{F}
$$
Namely, it is just the map coming from the identification
$g_*f_*f^{-1}\mathcal{F} = h_*f^{-1}\mathcal{F}$ together with
$g_*$ applied to the canonical map $\mathcal{F} \to f_*f^{-1}\mathcal{F}$.
If $g$ is the identity, then this map on global sections agrees 
with the pullback map above.

\medskip\noindent
In the situation of the previous paragraph, suppose
we have a pair of sheaves $\mathcal{F}$, $\mathcal{G}$
on $\mathcal{C}$, $\mathcal{D}$ together with a map
$f^{-1}\mathcal{F} \to \mathcal{G}$, then we compose
the pullback map above with $h_*$ applied to
$f^{-1}\mathcal{F} \to \mathcal{G}$
to get a map
$$
g_*\mathcal{F} \longrightarrow h_*\mathcal{G}
$$
Restricting to sections over an object of $\mathcal{B}$ one recovers
the ``pullback map'' on global sections discussed above (with suitable
choices of sites).

\medskip\noindent
An even more general situation is where we have a commutative diagram of topoi
$$
\xymatrix{
\Sh(\mathcal{D}) \ar[d]_h \ar[r]_f &
\Sh(\mathcal{C}) \ar[d]^g \\
\Sh(\mathcal{B}) \ar[r]^e & \Sh(\mathcal{A})
}
$$
and a sheaf $\mathcal{G}$ on $\mathcal{C}$. Then there is a
{\it base change map}
$$
e^{-1}g_*\mathcal{G} \longrightarrow h_*f^{-1}\mathcal{G}.
$$
Namely, this map is adjoint to a map
$g_*\mathcal{G} \to e_*h_*f^{-1}\mathcal{G} = (e \circ h)_*f^{-1}\mathcal{G}$
which is the pullback map just described.

\begin{remark}
\label{remark-compose-base-change}
Consider a commutative diagram
$$
\xymatrix{
\Sh(\mathcal{B}') \ar[r]_k \ar[d]_{f'} &
\Sh(\mathcal{B}) \ar[d]^f \\
\Sh(\mathcal{C}') \ar[r]^l \ar[d]_{g'} &
\Sh(\mathcal{C}) \ar[d]^g \\
\Sh(\mathcal{D}') \ar[r]^m &
\Sh(\mathcal{D})
}
$$
of topoi. Then the base change maps for the two squares compose to give the
base change map for the outer rectangle. More precisely, the composition
\begin{align*}
m^{-1} \circ (g \circ f)_*
& =
m^{-1} \circ g_* \circ f_* \\
& \to g'_* \circ l^{-1} \circ f_* \\
& \to g'_* \circ f'_* \circ k^{-1} \\
& = (g' \circ f')_* \circ k^{-1}
\end{align*}
is the base change map for the rectangle. We omit the verification.
\end{remark}

\begin{remark}
\label{remark-compose-base-change-horizontal}
Consider a commutative diagram
$$
\xymatrix{
\Sh(\mathcal{C}'') \ar[r]_{g'} \ar[d]_{f''} &
\Sh(\mathcal{C}') \ar[r]_g \ar[d]_{f'} &
\Sh(\mathcal{C}) \ar[d]^f \\
\Sh(\mathcal{D}'') \ar[r]^{h'} &
\Sh(\mathcal{D}') \ar[r]^h &
\Sh(\mathcal{D})
}
$$
of ringed topoi. Then the base change maps
for the two squares compose to give the base
change map for the outer rectangle. More precisely,
the composition
\begin{align*}
(h \circ h')^{-1} \circ f_*
& =
(h')^{-1} \circ h^{-1} \circ f_* \\
& \to (h')^{-1} \circ f'_* \circ g^{-1} \\
& \to f''_* \circ (g')^{-1} \circ g^{-1} \\
& = f''_* \circ (g \circ g')^{-1}
\end{align*}
is the base change map for the rectangle. We omit the verification.
\end{remark}
<<<<< END Stacks text as printed, tag 06UM (the tag is a whole section) >>>>>

<<<<< BEGIN opening of the section that contains tag 06UM >>>>>
(the tag is the section itself; see above)
<<<<< END opening of the section that contains tag 06UM >>>>>

<<<<< BEGIN library documentation on tag 06UM, from QuasicoherentTensorPushforward.lean, module docstring (excerpt) >>>>>
/-! # The quasi-coherent direct image of the structure sheaf of a 2-fibre product Let `a : 𝒴 ⟶ 𝒳` and `b : 𝒵 ⟶ 𝒳` be 1-morphisms of algebraic stacks over `S`, each representable by schemes, quasi-compact, quasi-separated and flat, let `𝒫 = 𝒴 ×_𝒳 𝒵` and let `f : 𝒫 ⟶ 𝒳` be the projection. **Stacks 0GRN** says `a_{QCoh, *}𝒪_𝒴 ⊗_{𝒪_𝒳} b_{QCoh, *}𝒪_𝒵 = f_{QCoh, *}𝒪_𝒫` in `QCoh(𝒪_𝒳)`, the tensor product being the monoidal product of `AlgebraicGeometry.FibredSite.monoidalCategoryQuasicoherentModules` and the three direct images being the functor `f_{QCoh, *}` of **Stacks 077A**, written as the composite `Q ∘ f_* ∘ i`. As printed, Stacks 0GRN is false (`AlgebraicGeometry.Stack.AlgebraicStacks.not_forall_nonempty_tensorPushforwardUnits_iso`), and the invertibility statements here are conditional on the invertibility of `μ` after a functor reflecting isomorphisms. The canonical map `μ : a_{QCoh, *}𝒪_𝒴 ⊗ b_{QCoh, *}𝒪_𝒵 ⟶ f_{QCoh, *}𝒪_𝒫` is the tensor product of the relative pullback maps of **Stacks 06UM** along the two legs `𝒫 ⟶ 𝒴` and `𝒫 ⟶ 𝒵`, read in `QCoh(𝒪_𝒳)` through the coherator `Q` of **Stacks 0778**, followed by the relative cup product of **Remark 0GQR** carried through `Q`. ## Main definitions * `AlgebraicGeometry.Stack.locallyQuasicoherentStructurePullbackMap`: for a factorization `𝒫 ⟶ 𝒲 ⟶ 𝒳` of algebraic stacks, the relative pullback map `w_*𝒪_𝒲 ⟶ f_*𝒪_𝒫` on `LQCoh^fbc(𝒪_𝒳)`. * `AlgebraicGeometry.Stack.quasicoherentRelativePullbackMap`: the same map read in `QCoh(𝒪_𝒳)` through the coherator `Q` of **Lemma 0778**, i.e. `w_{QCoh, *}𝒪_𝒲 ⟶ f_{QCoh, *}𝒪_𝒫`. * `AlgebraicGeometry.Stack.quasicoherentTensorPushforwardMap`: the canonical map `μ`. ## Main results * `AlgebraicGeometry.Stack.quasicoherentTensorPushforwardMap_eq_coheratorCupProduct`: `μ` is the comparison of **Remark 0GQR** attached to the naive relative cup product precomposed with the two relative pullback maps on `LQCoh^fbc(𝒪_𝒳)`. * `AlgebraicGeometry.Stack.map_quasicoherentTensorPushforwardMap_comp_counit`: the diagram of **Remark 0GQR** at `μ` commutes. * `AlgebraicGeometry.Stack.isIso_quasicoherentTensorPushforwardMap` and `AlgebraicGeometry.Stack.quasicoherentTensorPushforwardIso`: `μ` is an isomorphism, and hence `a_{QCoh, *}𝒪_𝒴 ⊗ b_{QCoh, *}𝒪_𝒵 ≅ f_{QCoh, *}𝒪_𝒫`, provided `μ` becomes invertible under a functor ref
<<<<< END library documentation on tag 06UM, from QuasicoherentTensorPushforward.lean, module docstring (excerpt) >>>>>

## Tag 07ID (crystalline-remark-compare-big-zariski)

<<<<< BEGIN Stacks text as printed, tag 07ID >>>>>
\begin{remark}[Comparison with Zariski site]
\label{remark-compare-big-zariski}
In Situation \ref{situation-global}.
The functor (\ref{equation-forget}) is cocontinuous (details omitted) and
commutes with products and fibred products
(Lemma \ref{lemma-divided-power-thickening-fibre-products}).
Hence we obtain a morphism of topoi
$$
U_{X/S} : (X/S)_{\text{CRIS}} \longrightarrow \Sh((\Sch/X)_{Zar})
$$
from the big crystalline topos of $X/S$ to the big Zariski topos of $X$.
See Sites, Section \ref{sites-section-cocontinuous-morphism-topoi}.
\end{remark}
<<<<< END Stacks text as printed, tag 07ID >>>>>

<<<<< BEGIN opening of the section that contains tag 07ID >>>>>
\section{The big crystalline site}
\label{section-big-site}

\noindent
We first define the big site. Given a divided power scheme
$(S, \mathcal{I}, \gamma)$ we say $(T, \mathcal{J}, \delta)$ is
a divided power scheme over $(S, \mathcal{I}, \gamma)$ if
$T$ comes endowed with a morphism $T \to S$ of divided power
schemes. Similarly, we say a divided power thickening $(U, T, \delta)$
is a divided power thickening over $(S, \mathcal{I}, \gamma)$
if $T$ comes endowed with a morphism $T \to S$ of divided power
schemes.
<<<<< END opening of the section that contains tag 07ID >>>>>

<<<<< BEGIN library documentation on tag 07ID, from StructureMorphism.lean, module docstring (excerpt) >>>>>
rget` and `Crystalline.GlobalCrystallineSituation.changeBase_comp_structureFunctor` record. [Stacks, Tag 07IE] and [Stacks, Tag 07MG] say *ringed* topoi. With the structure sheaf `𝒪_{X/S}` on the crystalline side **that is an error in the source**, which is why the squares in this file are squares of topoi; their ringed forms, for the structure sheaf `\underline{𝐆_a}` under which the assertion does hold, are recorded in the two files named below. A morphism of ringed topoi `((X/S)_CRIS, 𝒪_{X/S}) ⟶ (Sh((Sch/S)_Zar), 𝒪)` would need `τ^{-1} 𝒪 ⟶ 𝒪_{X/S}`, and the canonical comparison runs the other way: it is the surjection `𝒪_{X/S} ↠ \underline{𝐆_a} = τ^{-1}𝒪` with kernel `J_{X/S}` that the source itself displays in its section on the structure sheaf. A map in the required direction would be a canonical splitting of a divided power thickening, and there is none: with `S = Spec 𝐙_p`, `I = (p)`, `X = Spec 𝐅_p`, the object `(Spec 𝐅_p, Spec 𝐙/p², δ)` and `V = 𝐀¹_S`, the `S`-automorphism `t ↦ t + p` of `V` fixes the map `U → V` given by `t ↦ 0`, so naturality together with multiplicativity would force `p = 0` in `𝐙/p²`. The Stacks Project has acknowledged this on [Stacks, Tag 07IM] — Berthelot's *Cohomologie cristalline* III, Remarque 3.2.5 is cited in the comments there, and the body of 07IM now reads "commutative diagram of topoi" — but the correction was not propagated to 07IE or 07MG, which still carry the stale wording. So the squares recorded here, as squares of topoi, are the corrected statements of those two tags and not a weakening of them. The diagrams of [Stacks, Tag 07IE] and [Stacks, Tag 07MG] are diagrams of *ringed* topoi. The ring structures are not carried in this file, but they are not missing from the library: both the big crystalline topos and the big Zariski topos are equipped with a sheaf of rings, and the big crystalline structure sheaf is a sheaf, not merely a presheaf, of rings. The big crystalline structure sheaf `𝒪_{X/S}` is a sheaf of rings, `Crystalline.GlobalCrystallineSituation.crystallineStructureSheaf` of [Stacks, Tag 07IX], and is a sheaf of commutative rings too, `Crystalline.GlobalCrystallineSituation.structureSheaf_isSheaf`; and the big Zariski topos of a scheme is a ringed topos, `AlgebraicGeometry.zariskiOverRingedTopos`. The ringed form of the diagram of [Stacks, Tag 07IE] -- its corners as ringed topoi, and `U_{X/S}` and the structure morphism as morphisms of ringed topoi -- is `StacksFrontier.AlgebraicGeometry.Crystalline.BigSite.RingedStructureMorphism`, which imports this file, and the ringed form of the square of [Stacks, Tag 07MG] -- `f_CRIS` as a morphism of ringed topoi and the square commuting as a diagram of ringed topoi -- is `Crystalline.GlobalCrystallineSituation.changeBaseStructureSquareRinged` in `StacksFrontier.AlgebraicGeometry.Crystalline.BigSite.RingedChangeBase`. Note that the structure sheaf they put on `(X/S)_CRIS` is `U_{X/S}⁻¹𝒪`, the sheaf `\underline{𝐆_a} : (U, T, δ) ↦ Γ(U, 𝒪_U)` of [Stacks, Tag 07IN], and not `𝒪_{X/S}`; the reason is recorded in the first of them. ## References * [Stacks Project, Tag 03L5](https://stacks.math.columbia.edu/tag/03L5) * [Stacks Project, Tag 07ID](https://
<<<<< END library documentation on tag 07ID, from StructureMorphism.lean, module docstring (excerpt) >>>>>

## Tag 05ZT (spaces-more-morphisms-lemma-first-order-thickening)

<<<<< BEGIN Stacks text as printed, tag 05ZT >>>>>
\begin{lemma}
\label{lemma-first-order-thickening}
Let $S$ be a scheme.
Let $f : X \to B$ be a morphism of algebraic spaces over $S$.
Consider a short exact sequence
$$
0 \to \mathcal{I} \to \mathcal{A} \to \mathcal{O}_X \to 0
$$
of sheaves on $X_\etale$ where $\mathcal{A}$ is a sheaf of
$f^{-1}\mathcal{O}_B$-algebras, $\mathcal{A} \to \mathcal{O}_X$ is a surjection
of sheaves of $f^{-1}\mathcal{O}_B$-algebras, and $\mathcal{I}$ is its kernel.
If
\begin{enumerate}
\item $\mathcal{I}$ is an ideal of square zero in $\mathcal{A}$, and
\item $\mathcal{I}$ is quasi-coherent as an $\mathcal{O}_X$-module
\end{enumerate}
then there exists a first order thickening
$X \subset X'$ over $B$ and an isomorphism
$\mathcal{O}_{X'} \to \mathcal{A}$ of $f^{-1}\mathcal{O}_B$-algebras
compatible with the surjections to $\mathcal{O}_X$.
\end{lemma}
<<<<< END Stacks text as printed, tag 05ZT >>>>>

<<<<< BEGIN opening of the section that contains tag 05ZT >>>>>
\section{Thickenings}
\label{section-thickenings}

\noindent
The following terminology may not be completely standard, but it is convenient.
<<<<< END opening of the section that contains tag 05ZT >>>>>

<<<<< BEGIN library documentation on tag 05ZT, from SquareZeroExtensionEnlargedRealization.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 05ZT, corrected: a square-zero extension of the étale structure sheaf by a quasi-coherent module is realized by a first-order thickening after enlarging the big fppf site.** *Why the enlargement.* On a big fppf site `B` of a fixed cutoff `κ` the statement is false. Take `X = Y = S = Spec k` for a field `k` of size below `κ` and `𝒜 = 𝒪_X ⊕ ℐ` the trivial square-zero extension by the free module `ℐ = 𝒪_X^{(κ)}` of rank `κ`, which is quasi-coherent. A first-order thickening `X ⊂ X'` realizing it is a thickening of an affine scheme, hence an affine scheme (Stacks 07VT), `X' = Spec R` with `R ⟶ k` surjective with kernel `ℐ(X) = k^{(κ)}`, so `#R ≥ κ`. But `X'` is an algebraic space for `B`, so it has an étale chart from an object of `B`; a nonempty affine open `U` of it is an object of `B`, of size below `κ`, and it maps onto the one-point space `X'`. So `R ⟶ Γ(U, 𝒪_U)` is faithfully flat, hence injective, and `#R ≤ #Γ(U, 𝒪_U) < κ`: a contradiction. *What is proved.* There is a big fppf site `B'` containing `B` (the realization uses a site containing the thickenings of the two presenting charts of a charted presentation of `f`), with the transport of `X`, `Y`, `f` and `E` to `B'` (`AlgebraicGeometry.Space.siteTransport`), and a realization of the transported extension on `B'`. This is the Stacks statement read with the universe of schemes allowed to grow, which is how the Stacks project uses it. -/
<<<<< END library documentation on tag 05ZT, from SquareZeroExtensionEnlargedRealization.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 05ZT, from SquareZeroExtensionEnlargedRealization.lean, module docstring (excerpt) >>>>>
ealized after enlarging the site Let `f : X ⟶ Y` be a morphism of algebraic spaces over `S` for a big fppf site `B`, and let `0 ⟶ ℐ ⟶ 𝒜 ⟶ 𝒪_X ⟶ 0` be a square-zero extension of `𝒪_X` on `X_ét` by a quasi-coherent `ℐ`, with `𝒜` an `f⁻¹𝒪_Y`-algebra (`AlgebraicGeometry.Space.SquareZeroExtension`). Stacks 05ZT asserts that it is the structure sheaf of a first-order thickening `X ⊂ X'` over `Y`. On a big fppf site of a fixed size this is false (see the docstring of `AlgebraicGeometry.Space.SquareZeroExtension.nonempty_enlargedRealization`); what holds, and is proved here, is the statement after enlarging the big fppf site: there is a big fppf site `B'` containing `B` to which `X`, `Y`, `f` and the extension transport, and on which the transported extension is realized. The proof transports a charted presentation of `f` to a site containing the thickenings of its two presenting charts (`AlgebraicGeometry.SiteEnlargement.transportChartedPresentation`), whose transported thickened charts it then also contains (`AlgebraicGeometry.SiteEnlargement.contains_chartThickening_transportPresentationChart`), and applies the realization on a site containing the thickened charts (`AlgebraicGeometry.Space.SquareZeroExtension.nonempty_realization`). ## Main definitions * `AlgebraicGeometry.Space.SquareZeroExtension.EnlargedRealization`: a realization after enlarging the big fppf site. ## Main results * `AlgebraicGeometry.Space.SquareZeroExtension.nonempty_enlargedRealization`: Stacks 05ZT, in its corrected form. ## References * [Stacks Project, Tag 05ZT](https://stacks.math.columbia.edu/tag/05ZT) -/
<<<<< END library documentation on tag 05ZT, from SquareZeroExtensionEnlargedRealization.lean, module docstring (excerpt) >>>>>

## Tag 053I (more-algebra-lemma-flatten-on-affine-blowup)

<<<<< BEGIN Stacks text as printed, tag 053I >>>>>
\begin{lemma}
\label{lemma-flatten-on-affine-blowup}
Let $(R, \mathfrak m)$ be a local domain with fraction field $K$.
Let $S$ be a finite type $R$-algebra.
Let $M$ be a finite $S$-module.
For every valuation ring $A \subset K$ dominating $R$
there exists an ideal $I \subset \mathfrak m$ and a nonzero
element $a \in I$ such that
\begin{enumerate}
\item $I$ is finitely generated,
\item $A$ has center on $R[\frac{I}{a}]$,
\item the fibre ring of $R \to R[\frac{I}{a}]$ at $\mathfrak m$
is not zero, and
\item the strict transform $S_{I, a}$ of $S$ along $R \to R[\frac{I}{a}]$
is flat and of finite presentation over $R$, and the strict transform
$M_{I, a}$ of $M$ along $R \to R[\frac{I}{a}]$ is flat over $R$ and
finitely presented over $S_{I, a}$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 053I >>>>>

<<<<< BEGIN opening of the section that contains tag 053I >>>>>
\section{Blowing up and flatness}
\label{section-blowup-flat}

\noindent
In this section we begin our discussion of results of the form: ``After a
blowup the strict transform becomes flat''. More results of this type may
be found in Divisors, Section \ref{divisors-section-blowup-flat} and
More on Flatness, Section \ref{flat-section-blowup-flat}.
<<<<< END opening of the section that contains tag 053I >>>>>

<<<<< BEGIN library documentation on tag 053I, from Blowup.lean, module docstring (excerpt) >>>>>
/-! ### Tag 053I: weak flattening by blowing up — the statement Stacks Tag 053I says that for a local domain `(R, 𝔪)` with fraction field `K`, a finite type `R`-algebra `S`, a finite `S`-module `M`, and any valuation ring `A ⊆ K` dominating `R`, one can choose an affine blowup chart on which the strict transforms of `S` and `M` become flat and finitely presented. The conclusion is recorded here as the predicate `Stacks053IConclusion`, and it is **not yet a theorem**: no declaration in this repository carries the `053I` tag, and 053I is still a gap in the chapter-15 tracker. The predicate is kept because it pins the target — it elaborates, so every typeclass the statement needs is available — and because the two documented deviations from the source are visible in it. Those deviations are: * the source conclusion is unsatisfiable when `R` is a field, so the hypothesis `𝔪 ≠ 0` is required; `Stacks.AffineBlowup.no_admissiblePair_of_maximalIdeal_eq_bot` records the degenerate case; * clause (4) is stated over the chart `R[I/a]` rather than over `R`. The source says "over `R`", but its proof concludes with Tag 02JO(3), whose conclusion is flatness over the *stage* ring, and the over-`R` reading is false — the errata entry gives a counterexample valid for every admissible chart. Clauses (1)–(3) are phrased on the `Blowup I a` chart by `IsAdmissibleBlowupChart`, the same chart that clause (4) uses, so the statement is about one model of `R[I/a]` throughout. That this agrees with the vocabulary of Tag 052M — in which the directed-system machinery for the eventual proof is written — is the content of `isAdmissiblePair_iff_isAdmissibleBlowupChart` below, which rests on the chart bridge `Stacks.AffineBlowup.blowupEquivAffineBlowupAlgebra`. -/
<<<<< END library documentation on tag 053I, from Blowup.lean, module docstring (excerpt) >>>>>

