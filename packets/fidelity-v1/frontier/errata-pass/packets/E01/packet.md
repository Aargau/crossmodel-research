# Claimed errors in the Stacks Project: try to defeat each claim

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Below are several tags. For each you get the Stacks statement as printed, the opening of its
section (standing assumptions usually live there), and excerpts of what the library's
documentation says. The excerpts are cut from longer text and may begin or end mid-sentence.

Your job is to attack the library's claim, not to agree with it. Things to try on every one:
does a definition or a standing convention of the Stacks Project already exclude the claimed
counterexample? Is the counterexample really an instance of the hypotheses? Does the printed
sentence, read as a mathematician would read it, assert what the library says it asserts? Is
the library's correction the natural one, or a weaker theorem than the source intended? Do the
mathematics yourself where you can; do not fill a gap from memory without saying so.

## Answer format

Start with one line per tag, in the order given, exactly in this form:

    TAG | VERDICT | KIND | one sentence

VERDICT is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it cannot be decided from what is pasted; say what is missing;
- `not-a-claim`: the excerpts do not actually say the source is wrong about this tag (for
  example they say no correction is needed, or the remark concerns a different tag, or the
  library's own earlier statement).

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

After those lines, give for each tag at most 70 words of reasons: the decisive point, and what
you could not check. Keep the whole answer under about 1,400 words. Do not forecast and do not
propose procedure.

Tags in this packet, in order: 00YD, 01SX, 03VM, 04CY, 04G8, 053V, 05HX, 05HZ, 06ZA, 06ZG, 06ZH, 07IM, 07LJ, 07MH

## Tag 00YD (sites-remark-improve-proposition-points-limits)

<<<<< BEGIN Stacks text as printed, tag 00YD >>>>>
\begin{remark}
\label{remark-improve-proposition-points-limits}
In fact, let $\mathcal{C}$ be a site. Assume $\mathcal{C}$ has a final object
$X$  and fibre products. Let $p = u: \mathcal{C} \to \textit{Sets}$ be a
functor such that
\begin{enumerate}
\item $u(X) = \{*\}$ a singleton, and
\item for every pair of morphisms $U \to W$ and $V \to W$ with
the same target the map
$u(U \times_W V) \to u(U) \times_{u(W)} u(V)$ is surjective.
\item for every covering $\{U_i \to U\}$ the map
$\coprod u(U_i) \to u(U)$ is surjective.
\end{enumerate}
Then, in general, $p$ is {\bf not} a point of $\mathcal{C}$.
An example is the category $\mathcal{C}$ with two objects $\{U, X\}$
and exactly one non-identity arrow, namely $U \to X$. We endow $\mathcal{C}$
with the trivial topology, i.e., the only coverings are $\{U \to U\}$ and
$\{X \to X\}$. A sheaf $\mathcal{F}$ is the same thing as a presheaf and
consists of a triple $(A, B, A \to B)$: namely $A = \mathcal{F}(X)$,
$B = \mathcal{F}(U)$ and $A \to B$ is the restriction mapping corresponding
to $U \to X$. Note that $U \times_X U = U$ so fibre products exist.
Consider the functor $u = p$ with $u(X) = \{*\}$ and $u(U) = \{*_1, *_2\}$.
This satisfies (1), (2), and (3), but the corresponding stalk functor
(\ref{equation-stalk}) is the functor
$$
(A, B, A \to B) \longmapsto B \amalg_A B
$$
which isn't exact. Namely, consider
$(\emptyset, \{1\}, \emptyset \to \{1\}) \to (\{1\}, \{1\}, \{1\} \to \{1\})$
which is an injective map of sheaves, but is transformed into the noninjective
map of sets
$$
\{1\} \amalg \{1\} \longrightarrow \{1\} \amalg_{\{1\}} \{1\}
$$
by the stalk functor.
\end{remark}
<<<<< END Stacks text as printed, tag 00YD >>>>>

<<<<< BEGIN opening of the section that contains tag 00YD >>>>>
\section{Constructing points}
\label{section-construct-points}

\noindent
In this section we give criteria for when a functor
from a site to the category of sets defines a point of that site.
<<<<< END opening of the section that contains tag 00YD >>>>>

<<<<< BEGIN library documentation on tag 00YD, from WeakPullbacksNotPoint.lean, module docstring (excerpt) >>>>>
/-! # Weakly left exact functors to sets need not be points Stacks Remark 00YD: let `C` be a site with a final object `X` and fibre products, and let `u : C ⥤ Set` be a functor such that 1. `u(X) = {*}` is a singleton, 2. for every pair `U → W ← V` the map `u(U ×_W V) → u(U) ×_{u(W)} u(V)` is surjective, 3. for every covering `{U_i → U}` the map `∐ u(U_i) → u(U)` is surjective. Then in general `u` is not a point of `C`. The example given in the source does not satisfy (2) (see `StacksFrontier/CategoryTheory/Sites/Point/NonExactStalkCounterexample.lean` and `errata.md`). Here is a correct example. The site is the skeleton of the category of finite sets, with the trivial topology `⊥` (only the maximal sieve covers, so every presheaf is a sheaf), and `u` sends a finite set `S` to the set of nonempty subsets of `S`, a map acting by direct image. * (1) holds since a one-point set has exactly one nonempty subset. * (2) holds since for nonempty `A ⊆ U`, `B ⊆ V` with `f(A) = g(B)` the set `{(a, b) ∈ U ×_W V | a ∈ A, b ∈ B}` projects onto `A` and onto `B`. * (3) is automatic for the trivial topology. The comparison map in (2) is not injective: for `U = V = {0, 1}` over the point, the diagonal and the whole of `U × U` are two subsets with the same two projections. Hence `u` does not commute with fibre products, and so `u` is not a point: there is no point of the site (Mathlib's `GrothendieckTopology.Point`, Stacks 00Y5) with fiber functor `u`, and the stalk functor `Sh(C) ⥤ Set`, `F ↦ F_p = colim_{(U, x)} F(U)`, is not left exact, since by Stacks 00Y6 its composite with the Yoneda embedding is `u`. ## Main results * `nonemptySubsets_pullbackComparison_surjective` and `nonemptySubsets_pullbackComparison_not_injective`: the nonempty-subsets functor on sets satisfies (2), and its comparison maps are not injective. * `exists_site_weakly_left_exact_not_point`: Stacks Remark 00YD. -/
<<<<< END library documentation on tag 00YD, from WeakPullbacksNotPoint.lean, module docstring (excerpt) >>>>>

## Tag 01SX (morphisms-lemma-properties-local)

<<<<< BEGIN Stacks text as printed, tag 01SX >>>>>
\begin{lemma}
\label{lemma-properties-local}
The following properties of a ring map $R \to A$ are local.
\begin{enumerate}
\item (Isomorphism on local rings.)
For every prime $\mathfrak q$ of $A$ lying over $\mathfrak p \subset R$
the ring map $R \to A$ induces an isomorphism
$R_{\mathfrak p} \to A_{\mathfrak q}$.
\item (Open immersion.)
For every prime $\mathfrak q$ of $A$ there exists an $f \in R$,
$\varphi(f) \not \in \mathfrak q$ such that the ring map $\varphi : R \to A$
induces an isomorphism $R_f \to A_f$.
\item (Reduced fibres.)
For every prime $\mathfrak p$ of $R$ the fibre ring
$A \otimes_R \kappa(\mathfrak p)$ is reduced.
\item (Fibres of dimension at most $n$.)
For every prime $\mathfrak p$ of $R$ the fibre ring
$A \otimes_R \kappa(\mathfrak p)$ has Krull dimension at most $n$.
\item (Locally Noetherian on the target.)
The ring map $R \to A$ has the property that $A$ is Noetherian.
\item Add more here as needed\footnote{But only those properties
that are not already dealt with separately elsewhere.}.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 01SX >>>>>

<<<<< BEGIN opening of the section that contains tag 01SX >>>>>
\section{Types of morphisms defined by properties of ring maps}
\label{section-properties-ring-maps}

\noindent
In this section we study what properties of ring maps
allow one to define local properties of morphisms of schemes.
<<<<< END opening of the section that contains tag 01SX >>>>>

<<<<< BEGIN library documentation on tag 01SX, from LocalIso.lean, declaration docstring (excerpt) >>>>>
/-! # Local isomorphisms of rings form a local property of ring maps A ring map `φ : R → A` is a *local isomorphism*, Mathlib's `Algebra.IsLocalIso`, if every prime `𝔮` of `A` lies in a principal open `D(a)` of `Spec A`, `a ∉ 𝔮`, on which the composite `R → A → A_a` is a localization of `R` away from some `f ∈ R`; that is, `R_f → A_a` is an isomorphism. This property is local in the sense of `RingHom.StacksPropertyIsLocal`. This is the corrected form of part (2) (open immersion) of Stacks Tag 01SX. As printed, part (2) asks for the same element `f ∈ R` on both sides, `R_f → A_f`; that criterion is `RingHom.IsOpenImmersion`, and it is not local (`RingHom.not_stacksPropertyIsLocal_isOpenImmersion`). Allowing the localization of `A` to be at an element `a ∈ A ∖ 𝔮` gives the property here, which says that `Spec A → Spec R` is a local isomorphism, and which is local. The error and its correction are recorded in `errata.md`, entry 01SX(2). ## Main results * `RingHom.isLocalIso_stableUnderComposition`: local isomorphisms compose. * `RingHom.isLocalIso_isStableUnderBaseChange`: local isomorphisms are stable under base change. * `RingHom.stacksPropertyIsLocal_isLocalIso`: being a local isomorphism is a local property of ring maps. ## Implementation notes Composition and base change for the algebra formulation are Mathlib's `Algebra.IsLocalIso.trans` and the tensor-product instance in `Mathlib.RingTheory.LocalIso`, and descent along a principal cover of the target is `Algebra.IsLocalIso.of_span_eq_top`. This file transports them to the ring-map formulation used by `RingHom.StacksPropertyIsLocal`. ## References * [Stacks Project, Tag 01SR](https://stacks.math.columbia.edu/tag/01SR) * [Stacks Project, Tag 01SX](https://stacks.math.columbia.edu/tag/01SX) -/
<<<<< END library documentation on tag 01SX, from LocalIso.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 01SX, from AffineOpenImmersionNotLocal.lean, module docstring (excerpt) >>>>>
ime of `k × k` is a unit, and localizing at a unit would make `k` and `k × k` isomorphic. The other two locality conditions do hold, so the failure is confined to the third: condition (1)(a) follows from stability under base change and condition (1)(b) from stability under composition together with the criterion for a principal localization map. ## Main results * `RingHom.isOpenImmersion_of_bijective` states that a bijective ring map satisfies the criterion. * `RingHom.isOpenImmersion_algebraMap_away` states that a principal localization map satisfies the criterion. * `RingHom.isOpenImmersion_localizationAwayPreserves` is locality condition (1)(a). * `RingHom.isOpenImmersion_compPrincipalLocalizations` is locality condition (1)(b). * `RingHom.not_ofLocalizationFiniteSpanTarget_isOpenImmersion` states that the criterion does not descend from a finite principal open cover of the target, which is locality condition (1)(c). * `RingHom.not_stacksPropertyIsLocal_isOpenImmersion` states that the criterion is not a local property of ring maps. ## Implementation notes The witness field is `ULift (ZMod 2)`, chosen so that the statement is refuted in every universe. Nothing about the field is used beyond its having no idempotents other than `0` and `1`. Geometrically the failure is the standard one: an open immersion of affine schemes is not detected on a cover of the source, `Spec (k × k) → Spec k` being a local isomorphism without being injective. Consequently part (2) of Tag 01SX is false as stated. The tag is carried here on the refutation `RingHom.not_stacksPropertyIsLocal_isOpenImmersion` and on the three locality conditions separately: the two that hold and the one that fails. The corrected form of part (2), in which the localization of the target is taken at an element of the target, is the local isomorphism property `Algebra.IsLocalIso`, and `RingHom.stacksPropertyIsLocal_isLocalIso` (in `StacksFrontier.AlgebraicGeometry.Morphisms.RingMapProperty.LocalIso`) proves it local. ## References * [Stacks Project, Tag 01SR](https://stacks.math.columbia.edu/tag/01SR) * [Stacks Project, Tag 01SX](https://stacks.math.columbia.edu/tag/01SX) -/
<<<<< END library documentation on tag 01SX, from AffineOpenImmersionNotLocal.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 01SX, from LocalIso.lean, module docstring (excerpt) >>>>>
/-- Stacks Tag 01SX, part (2) in corrected form: being a local isomorphism (every prime `𝔮` of `A` has some `a ∈ A ∖ 𝔮` and `f ∈ R` with `R_f → A_a` an isomorphism) is a local property of ring maps. -/
<<<<< END library documentation on tag 01SX, from LocalIso.lean, module docstring (excerpt) >>>>>

## Tag 03VM (trace-proposition-curve-kpi1)

<<<<< BEGIN Stacks text as printed, tag 03VM >>>>>
\begin{proposition}
\label{proposition-curve-kpi1}
Let $X/k$ as before but $X_{\overline{k}}\neq \mathbf{P}^1_{\overline{k}}$
The functors
$
(M, \rho)\mapsto H_c^{2-i}(X_{\overline{k}}, \mathcal{F}_\rho)
$
are the left derived functor of
$(M, \rho)\mapsto H_c^2(X_{\overline{k}}, \mathcal{F}_\rho)$
so
$$
H_c^{2-i}(X_{\overline{k}}, \mathcal{F}_\rho) =
H_i(\pi_1(X_{\overline{k}}, \overline \eta), M)(-1)
$$
Moreover, there is a derived version, namely
$$
R\Gamma_c(X_{\overline{k}}, \mathcal{F}_\rho)
=
LH_0(\pi_1(X_{\overline{k}}, \overline \eta), M(-1))
=
M(-1)
\otimes_{\Lambda[[\pi_1(X_{\overline{k}}, \overline \eta)]]}^\mathbf{L}
\Lambda
$$
in $D(\Lambda[[\widehat{\mathbf{Z}}]])$.
Similarly, the functors
$(M, \rho)\mapsto H^i(X_{\overline{k}}, \mathcal{F}_\rho)$
are the right derived functor of
$(M, \rho)\mapsto M^{\pi_1(X_{\overline{k}}, \overline \eta)}$
so
$$
H^i(X_{\overline{k}}, \mathcal{F}_\rho) =
H^i(\pi_1(X_{\overline{k}}, \overline \eta), M)
$$
Moreover, in this case there is a derived version too.
\end{proposition}
<<<<< END Stacks text as printed, tag 03VM >>>>>

<<<<< BEGIN opening of the section that contains tag 03VM >>>>>
\section{Cohomology of curves, revisited}
\label{section-cohomology-curves-revisited}

\noindent
Let $k$ be a field, $X$ be geometrically connected, smooth curve over $k$.
We have the fundamental short exact sequence
$$
1 \to
\pi_1(X_{\overline{k}}, \overline \eta) \to
\pi_1(X, \overline\eta) \to
\text{Gal}(k^{^{sep}}/k) \to 1
$$
If $\Lambda$ is a finite ring with $\#\Lambda\in k^*$ and $M$ a finite
$\Lambda$-module, and we are given
$$
\rho : \pi_1(X, \overline\eta) \to \text{Aut}_{\Lambda}(M)
$$
continuous, then $\mathcal{F}_\rho$ denotes the associated sheaf on
$X_\etale$.
<<<<< END opening of the section that contains tag 03VM >>>>>

<<<<< BEGIN library documentation on tag 03VM, from DerivedVersionsAlgClosure.lean, module docstring (excerpt) >>>>>
/-! # The derived versions of Tag 03VM over an arbitrary field Let `k` be any field, `k̄` an algebraic closure of `k`, `X` a geometrically connected smooth curve over `k` with `X_{k̄} ≇ ℙ¹_{k̄}`, and `Λ` a finite ring with `#Λ ∈ k^*`. [Stacks, Tag 03VM] asserts two "derived versions" in which the Galois group `Gal(k^{sep}/k) = Aut(k̄/k)` acts: * `RΓ_c(X_{k̄}, ℱ_ρ) = LH₀(π₁(X_{k̄}, η̄), M(-1))` in `D(Λ[[Aut(k̄/k)]])` (the shift `[-2]` is implicit in the source, see `errata.md`), and * `RΓ(X_{k̄}, ℱ_ρ) = RH⁰(π₁(X_{k̄}, η̄), M)` in the derived category of discrete `Λ`-modules with a continuous action of `Aut(k̄/k)`. The main declarations of `CompactSupportDerivedHomologyIso` and `GeometricDerivedGaloisInvariants` prove them when `k̄` is separable over `k` (e.g. `k` perfect, in particular finite). This file removes that hypothesis by passing to the relative perfect closure `k'` of `k` in `k̄` (`StacksFrontier/AlgebraicGeometry/EtaleCohomology/Trace/PerfectClosureCurveModel.lean`): * `X' = X ×_k k'` is a geometrically connected smooth curve over the perfect field `k'`, over which `k̄` is separable; * nothing the statements see changes: `X'_{k̄} = X_{k̄}` (so the étale cohomology of `X_{k̄}` and the geometric fundamental group are those of `X'_{k̄}`), `Aut(k̄/k') = Aut(k̄/k)` as topological groups (`perfectClosureAlgEquivContinuousMulEquiv`), and the action of `σ` on `X_{k̄}` through `id_X × Spec σ` is the action on `X'_{k̄}` through `id_{X'} × Spec σ`; * a representation `ρ` of `π₁(X, η̄)` is read on `X'` by restriction along `π₁(X', η̄') ⟶ π₁(X, η̄)` (`AlgebraicGeometry.perfectClosureModelRes`), and the sheaf it gives on `X'` is the inverse image of `ℱ_ρ` (Tag 0DV6, `AlgebraicGeometry.representationSheafPullbackIso`). Forgetting the Galois action, the étale sides are the objects defined directly from `X` over `k` and `ℱ_ρ`: `RΓ_c(X_{k̄}, ℱ_ρ)` and `RΓ(X_{k̄}, ℱ_ρ|_{X_{k̄}})` (`AlgebraicGeometry.perfectClosureCompactSupportForgetIso`, `AlgebraicGeometry.perfectClosureGaloisDerivedSectionsForgetIso` in `StacksFrontier/AlgebraicGeometry/EtaleCohomology/Trace/DerivedVersionsAlgClosureComparison.lean`). On the group side, `π₁(X') ≅ π₁(X)` an
<<<<< END library documentation on tag 03VM, from DerivedVersionsAlgClosure.lean, module docstring (excerpt) >>>>>

## Tag 04CY (spaces-more-morphisms-lemma-etale-on-top)

<<<<< BEGIN Stacks text as printed, tag 04CY >>>>>
\begin{lemma}
\label{lemma-etale-on-top}
Let $S$ be a scheme contained in $\Sch_{fppf}$.
Let $F, G, H : (\Sch/S)_{fppf}^{opp} \to \textit{Sets}$.
Let $a : F \to G$, $b : G \to H$ be transformations of functors.
Assume that $a$ is representable, surjective, and \'etale.
\begin{enumerate}
\item If $b$ is formally smooth, then $b \circ a$ is formally smooth.
\item If $b$ is formally \'etale, then $b \circ a$ is formally \'etale.
\item If $b$ is formally unramified, then $b \circ a$ is formally unramified.
\end{enumerate}
Conversely, consider a solid commutative diagram
$$
\xymatrix{
G \ar[d]_b & T \ar[d]^i \ar[l] \\
H & T' \ar[l] \ar@{-->}[lu]
}
$$
with $T'$ an affine scheme over $S$
and $i : T \to T'$ a closed immersion defined by an ideal of square zero.
\begin{enumerate}
\item[(4)] If $b \circ a$ is formally smooth, then for every $t \in T$
there exists an \'etale morphism of affines $U' \to T'$ and a morphism
$U' \to G$ such that
$$
\xymatrix{
G \ar[d]_b & T \ar[l] & T \times_{T'} U' \ar[d] \ar[l]\\
H & T' \ar[l] & U' \ar[llu] \ar[l]
}
$$
commutes and $t$ is in the image of $U' \to T'$.
\item[(5)] If $b \circ a$ is formally unramified, then there exists at most
one dotted arrow in the diagram above, i.e., $b$ is formally unramified.
\item[(6)] If $b \circ a$ is formally \'etale, then there exists exactly one
dotted arrow in the diagram above, i.e., $b$ is formally \'etale.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 04CY >>>>>

<<<<< BEGIN opening of the section that contains tag 04CY >>>>>
\section{Formally smooth, \'etale, unramified transformations}
\label{section-formally-smooth-etale-unramified}

\noindent
Recall that a ring map $R \to A$ is called
{\it formally smooth}, resp.\ {\it formally \'etale},
resp.\ {\it formally unramified}
(see Algebra, Definition \ref{algebra-definition-formally-smooth},
resp.\ Definition \ref{algebra-definition-formally-etale},
resp.\ Definition \ref{algebra-definition-formally-unramified})
if for every commutative solid diagram
$$
\xymatrix{
A \ar[r] \ar@{-->}[rd] & B/I \\
R \ar[r] \ar[u] & B \ar[u]
}
$$
where $I \subset B$ is an ideal of square zero, there
exists a, resp.\ exists a unique, resp.\ exists at most one dotted
arrow which makes the diagram commute. This motivates
the following analogue for morphisms of algebraic spaces, and more
generally functors.
<<<<< END opening of the section that contains tag 04CY >>>>>

<<<<< BEGIN library documentation on tag 04CY, from UnramifiedEtaleDescent.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 04CY**, the corrected part (5) of the tag. In a representable, surjective, étale situation, a formally unramified composite forces the second transformation to be formally unramified as soon as the intermediate presheaf is separated for the étale topology. Separatedness is the whole of what is used, and it is exactly the step the tag's own proof takes: having identified two sections of `G` after pullback along an étale covering, that proof concludes "hence `f = g` as `W' → T'` is an étale covering". It cannot be dropped: the tag states this part for arbitrary set-valued functors, and in that generality it is false. The counterexample is `AlgebraicGeometry.Space.DoubledSection.exists_not_formallyUnramified_of_comp`, which doubles the sections of the functor of points of the thickening that factor through neither the étale cover nor the thickened object. This is an erratum to the source statement. An intermediate presheaf which is an algebraic space over `S` is separated for the étale topology, so `AlgebraicGeometry.Space.formallyUnramified_of_formallyUnramified_comp` is the special case of this result at such a presheaf, as is `AlgebraicGeometry.Space.formallyUnramified_of_comp`, which asks the full sheaf condition. -/
<<<<< END library documentation on tag 04CY, from UnramifiedEtaleDescent.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 04CY, from UnramifiedEtaleDescent.lean, declaration docstring (excerpt) >>>>>
/-! # Descent of formal unramifiedness and formal étaleness along a surjective étale transformation Let `F ⟶ G ⟶ H` be transformations of set-valued presheaves on the big fppf site over a scheme, with the first transformation representable, surjective and étale. Formal unramifiedness of the composite then descends to the second transformation as soon as `G` is separated for the étale topology, and formal étaleness descends as soon as `G` is a sheaf for the étale topology and `H` is separated for it. Those two are the hypotheses of the corrected parts (5) and (6) of [Stacks Project, Tag 04CY], whose own statements quantify over arbitrary set-valued functors and are false in that generality; this is an erratum to the source. ## Main results * `AlgebraicGeometry.Space.mem_etaleTopology_over_of_etale_of_jointlySurjective`: a jointly surjective family of étale morphisms into a test object generates a covering sieve for the étale topology on the slice. * `AlgebraicGeometry.Space.eq_of_common_square_zero_lift`: two sections of the intermediate presheaf with a common lift to the source presheaf and a common image in the target presheaf agree. * `AlgebraicGeometry.Space.formallyUnramified_of_comp_of_isSeparated`: **Stacks 04CY**, the corrected part (5). * `AlgebraicGeometry.Space.formallyUnramified_of_comp`: the corollary of the previous result that asks the intermediate presheaf for the full sheaf condition instead of separatedness (Stacks 04CY, `descend_formally_unramified`). * `AlgebraicGeometry.Space.formallyEtale_of_comp_of_isSeparated`: **Stacks 04CY**, the corrected part (6). * `AlgebraicGeometry.Space.formallyEtale_of_comp`: the corollary of the previous result that asks the target presheaf for the full sheaf condition instead of separatedness (Stacks 04CY, `descend_formally_etale`). ## Implementation notes Both descents are local statements glued by the sheaf condition on the slice over the base scheme, and the covering family in both cases is the affine étale cover of the thickening produced by `AlgebraicGeometry.Space.exists_affine_etale_cover_lift`. The uniqueness statement is the easier of the two: it needs only separatedness of `G`, since the two sections become equal over each member of the cover. The existence statement glues the local sections produced by `AlgebraicGeometry.Space.exists_etale_affine_local_lift`, which requires compatibility on pairwise fibre p
<<<<< END library documentation on tag 04CY, from UnramifiedEtaleDescent.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 04CY, from UnramifiedEtaleDescent.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 04CY**, the corrected part (6) of the tag. In a representable, surjective, étale situation, a formally étale composite forces the second transformation to be formally étale as soon as the intermediate presheaf is a sheaf for the étale topology and the target presheaf is separated for it. Separatedness is all that the target presheaf contributes, and it is all the tag's own proof asks of it: `H` enters only to compare two sections of `H` that already agree over an étale covering. The intermediate presheaf genuinely needs the full sheaf condition, since the proof glues the étale-local solutions produced by part (4) — "hence we may glue the local solutions to get assertion (6)" in the tag. The tag states this part for arbitrary set-valued functors, and in that generality it is false: the situation of `AlgebraicGeometry.Space.DoubledSection.exists_not_formallyUnramified_of_comp` has a formally étale composite and a second transformation that is not formally étale. This is an erratum to the source statement. -/
<<<<< END library documentation on tag 04CY, from UnramifiedEtaleDescent.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 04CY, from DescentFormallyUnramifiedNeedsSeparatedRational.lean, declaration docstring (excerpt) >>>>>
/-! # Parts (5) and (6) of Stacks 04CY are false as written `AlgebraicGeometry.Space.DoubledSection.exists_not_formallyUnramified_of_comp` turns a square-zero closed immersion of affines `i : T ⟶ T'` with no retraction, together with an étale surjection `π : X ⟶ T'` with no section, into a representable, surjective, étale situation `F ⟶ G ⟶ H` whose composite is formally étale while `G ⟶ H` is not formally unramified. This file supplies such data over `ℚ`, so the refutation depends on no input. Let `S = T = Spec ℚ`, let `T' = Spec ℚ[ε]` with `i` cut out by `ε`, and let `X = Spec (ℚ[ε] ⊗_ℚ K)` with `K = ℚ[x]/(x² + 1)`, the map `π` being the base change of `Spec K ⟶ Spec ℚ`. Then: * `i` is a square-zero closed immersion with no retraction: a retraction would make the ring map `ℚ[ε] ⟶ ℚ`, `ε ↦ 0`, injective; * `π` is étale, because `K` is the standard étale algebra of `x² + 1` (its derivative `2x` is a unit in `K`), and surjective, because `K` is a nonzero free `ℚ`-module, so `ℚ[ε] ⊗_ℚ K` is faithfully flat over `ℚ[ε]`; * there is no morphism `T' ⟶ X` at all: one would give a ring map `K ⟶ ℚ[ε] ⟶ ℚ`, that is, a square root of `-1` in `ℚ`. ## Main results * `AlgebraicGeometry.Space.DoubledSection.Rational.exists_not_formallyUnramified_of_comp`: a representable, surjective, étale situation on a big fppf site over `Spec ℚ` whose composite is formally étale, hence formally unramified, while its second transformation is neither. * `AlgebraicGeometry.Space.DoubledSection.Rational.not_forall_descend`: **parts (5) and (6) of Stacks 04CY, as written, are false**, stated as the negations of the two universal statements. ## Implementation notes The example lives in universe `0`, the universe of `ℚ`. That suffices to refute the 
<<<<< END library documentation on tag 04CY, from DescentFormallyUnramifiedNeedsSeparatedRational.lean, declaration docstring (excerpt) >>>>>

## Tag 04G8 (spaces-more-morphisms-lemma-formally-unramified)

<<<<< BEGIN Stacks text as printed, tag 04G8 >>>>>
\begin{lemma}
\label{lemma-formally-unramified}
Let $S$ be a scheme. Let $f : X \to Y$ be a morphism of algebraic spaces over
$S$. The following are equivalent:
\begin{enumerate}
\item $f$ is formally unramified,
\item for every diagram
$$
\xymatrix{
U \ar[d] \ar[r]_\psi & V \ar[d] \\
X \ar[r]^f & Y
}
$$
where $U$ and $V$ are schemes and the vertical arrows are \'etale
the morphism of schemes $\psi$ is formally unramified (as in
More on Morphisms,
Definition \ref{more-morphisms-definition-formally-unramified}), and
\item for one such diagram with surjective vertical arrows the morphism
$\psi$ is formally unramified.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 04G8 >>>>>

<<<<< BEGIN opening of the section that contains tag 04G8 >>>>>
\section{Formally unramified morphisms}
\label{section-formally-unramified}

\noindent
In this section we work out what it means that a morphism of algebraic spaces
is formally unramified.
<<<<< END opening of the section that contains tag 04G8 >>>>>

<<<<< BEGIN library documentation on tag 04G8, from FormallyUnramifiedEtaleDescent.lean, module docstring (excerpt) >>>>>
/-! # Descending formal unramifiedness along a surjective étale transformation Let `p : F ⟶ G` and `q : G ⟶ H` be transformations of set-valued functors on the big fppf site of `S` with `p` representable, surjective and étale. If the composite `p ≫ q` is formally unramified in the sense of [Stacks Project, Tag 049S], then so is `q`. This is the descent direction of [Stacks Project, Tag 04CY], its part (5), proved here for a middle functor which is an algebraic space and by a route of this library's own rather than the source's. Part (5) of that tag is an erratum: the tag states it for arbitrary set-valued functors and in that generality it is false, and its corrected statement asks the middle functor to be separated for the étale topology. The corrected statement is `AlgebraicGeometry.Space.formallyUnramified_of_comp_of_isSeparated`, which carries the tag as that corrected part. An algebraic space is separated for the étale topology, so the statement proved here is a special case of that one — reached, as the implementation notes explain, through a hypothesis of a different kind. With it the three conditions of [Stacks Project, Tag 04G8] become equivalent unconditionally, and the equivalence of conditions (1) and (3) of [Stacks Project, Tag 04GA] follows. ## Main definitions There are no new definitions. ## Main results * `AlgebraicGeometry.Space.exists_factorization_of_isOpenImmersion`: a morphism of the big fppf site over `S` whose image lies in the image of an open immersion of the site factors through it. * `AlgebraicGeometry.Space.eq_of_formallyUnramified_comp` is the content of the descent: two sections of the middle functor over the thickened test object which agree on the test object and after `q` are equal. * `AlgebraicGeometry.Space.formallyUnramified_of_formallyUnramified_comp` is the corrected part (5) of [Stacks Project, Tag 04CY] for a middle functor which is an algebraic space. * `AlgebraicGeometry.Space.formallyUnramified_of_surjectiveEtaleChart` is the implication (3) ⟹ (1) of [Stacks Project, Tag 04G8], which together with the two implications already proved in `StacksFrontier/AlgebraicGeometry/Spaces/FormallyUnramifiedEtaleCharts.lean` makes all three conditions of that tag equivalent. * `AlgebraicGeome
<<<<< END library documentation on tag 04G8, from FormallyUnramifiedEtaleDescent.lean, module docstring (excerpt) >>>>>

## Tag 053V (more-morphisms-remark-full-specialization-sequence)

<<<<< BEGIN Stacks text as printed, tag 053V >>>>>
\begin{remark}
\label{remark-full-specialization-sequence}
The proof of
Lemma \ref{lemma-closed-point-nearby-fibre}
actually shows that there exists a sequence of specializations
$$
x \leadsto x_1 \leadsto x_2 \leadsto \ldots \leadsto x_d \leadsto x'
$$
where all $x_i$ are in the fibre $X_s$, each specialization is
immediate, and $x_d$ is a closed point of $X_s$. The integer
$d = \text{trdeg}_{\kappa(s)}(\kappa(x)) = \dim(\overline{\{x\}})$
where the closure is taken in $X_s$. Moreover, the points
$x_i$ can be chosen to avoid any closed subset of $X_s$ which
does not contain the point $x$.
\end{remark}
<<<<< END Stacks text as printed, tag 053V >>>>>

<<<<< BEGIN opening of the section that contains tag 053V >>>>>
\section{Closed points in fibres}
\label{section-closed-points-fibres}

\noindent
Some of the material in this section is taken from the preprint
\cite{Osserman-Payne}.
<<<<< END opening of the section that contains tag 053V >>>>>

<<<<< BEGIN library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>
/-! # The chain inside a fibre reaches a prescribed fibrewise closed specialization Let `f : X ⟶ S` be locally of finite type, let `x ⤳ x'` be a specialization in `X` with `x'` closed in its own fibre, and set `s = f x`. Writing `d = trdeg_{κ(s)}(κ(x))`, there is a chain `x = x₀ ⤳ x₁ ⤳ ⋯ ⤳ x_d ⤳ x'` whose first `d` steps are *immediate* specializations inside the fibre `X_s`, whose last term `x_d` is a closed point of `X_s`, and which avoids any prescribed closed subset of `X_s` not containing `x`. What is new here is the final link `x_d ⤳ x'` to the prescribed point of Stacks 053U. All of that together is false in exactly one configuration, a nontrivial specialization inside a single fibre, where `x'` is itself a closed point of `X_s` and the closed set to be avoided may be taken to be `{x'}`. So the remark is stated here at the hypotheses of the tag and no others, as an equivalence — `AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber_iff`: every assertion of the remark holds if and only if `x = x'` or `f x ≠ f x'`. Its reverse implication is the content of the remark, its forward implication the refutation of the printed statement, and both are proved here. The defect is inherited from Stacks 053U, which `AlgebraicGeometry.closure_closedPoints_between_fiber_eq_iff` states with the same range of validity. The two identities `d = dim(closure of x in X_s)` and `d = trdeg_{κ(s)}(κ(x))` are `AlgebraicGeometry.natTrdegFiber_eq_topologicalKrullDim_closure` and `AlgebraicGeometry.natTrdegFiber_eq_toNat_trdeg_residueField` in `StacksFrontier.AlgebraicGeometry.Morphisms.Fibres.SpecializationChainInFibre`, which also has the chain without the final link. The final link is what needed Stacks 053U, and it is what the proof supplies here. The density conclusion of Stacks 053U, `AlgebraicGeometry.closure_closedPoints_between_fiber_eq` in `StacksFrontier.AlgebraicGeometry.Morphisms.Fibres.ClosedPointsBetweenInFibres`, says that the points of `X_s` closed in `X_s` and lying between `x` and `x'` are dense in the closure of `x` in `X_s`. Applied to the open complement of the closed set to be avoided — which contains `x`, hence meets that closure — it produces one such point `y` outside that set. It remains to walk from `x` down to `y` specifically, rather than to some closed point, and that is possible because the residue-field transcendence degree is a dimension function on a scheme locally of finite type over a field: it drops by exactly one along an immediate specialization, so from `x ⤳ y` with `y` of degree zero one extracts a chain of exactly `d` immediate steps ending at `y`. As in `SpecializationChainInFibre`, the avoidance clause is obtained by running the whole argument inside the open subscheme complementary to the prescribed closed set; residue fields, hence transcendence degrees, are un
<<<<< END library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>
/-- **Stacks 053V.** Let `f : X ⟶ S` be locally of finite type, let `x ⤳ x'` with `x'` closed in its own fibre and `x = x'` or `f x ≠ f x'`, and let `W` be a closed subset of the fibre `X_{f x}` not containing `x`. Then there is a chain `x = c 0 ⤳ c 1 ⤳ ⋯ ⤳ c d` of `d = natTrdegFiber f x` immediate specializations inside `X_{f x}`, avoiding `W`, whose last term is a closed point of `X_{f x}` which specializes to `x'`. **This is every assertion of Stacks 053V at once**, and the hypothesis `x = x'` or `f x ≠ f x'` cannot be dropped, because the remark as printed is false without it. Suppose `f x = f x'` and `x ≠ x'`, and take `W = {x'}`: it is closed in `X_{f x}` because `x'` is closed in its own fibre, which is `X_{f x}`, and it does not contain `x`. The conclusion would give a closed point `x_d` of `X_{f x}` with `x_d ⤳ x'` and `x_d ∉ W`; but `x'` lies in `X_{f x}` and `{x_d}` is closed there, so `x_d ⤳ x'` forces `x' = x_d`, contradicting `x_d ∉ W`. The generic point of `A¹` over a field, specializing to a closed point, is such a configuration. Because that refutation is available, the remark is registered at the hypotheses of the tag instead, as the equivalence `AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber_iff`, of which this theorem is the reverse implication. -/
<<<<< END library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>
/-- **Stacks 053U as printed implies that every point of every fibre of every morphism locally of finite type is closed in that fibre.** The fibre `X_s` is a Jacobson space, so some point `x'` of it is closed there and `x ⤳ x'` (`AlgebraicGeometry.closure_closedPoints_specializing_fiber_eq`, the tag with the condition `x₁ ⤳ x'` dropped, which is true). That `x'` lies in the *same* fibre as `x`, and for such a pair the conclusion of the tag forces `x` to be closed in its fibre (`AlgebraicGeometry.isClosed_asFiber_of_closure_closedPoints_between_fiber_eq`). The consequence is absurd — it says every morphism locally of finite type has discrete fibres, so for instance that no variety of positive dimension exists — which is why Stacks 053U is recorded here as a suspected erratum rather than as an unproved tag. The hypothesis `x = x'` or `f x ≠ f x'` carried by `AlgebraicGeometry.closure_closedPoints_between_fiber_eq` is exactly what blocks this argument, `x'` there being in another fibre. -/
<<<<< END library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>
/-! ### Stacks 053U as printed -/
<<<<< END library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>

## Tag 05HX (flat-definition-complete-devissage-algebra)

<<<<< BEGIN Stacks text as printed, tag 05HX >>>>>
\begin{definition}
\label{definition-complete-devissage-algebra}
Let $R \to S$ be a finite type ring map.
Let $\mathfrak r$ be a prime of $R$.
Let $N$ be a finite $S$-module.
A {\it complete d\'evissage of $N/S/R$ over $\mathfrak r$}
is given by $R$-algebra maps
$$
\xymatrix{
& A_1 & & A_2 & & ... & & A_n \\
S \ar[ru] & & B_1 \ar[lu] \ar[ru] & & ... \ar[lu] \ar[ru] & &
... \ar[lu] \ar[ru] & & B_n \ar[lu]
}
$$
finite $A_i$-modules $M_i$ and $B_i$-module maps
$\alpha_i : B_i^{\oplus r_i} \to M_i$ such that
\begin{enumerate}
\item $S \to A_1$ is surjective and of finite presentation,
\item $B_i \to A_{i + 1}$ is surjective and of finite presentation,
\item $B_i \to A_i$ is finite,
\item $R \to B_i$ is smooth with geometrically irreducible fibres,
\item $N \cong M_1$ as $S$-modules,
\item $\Coker(\alpha_i) \cong M_{i + 1}$ as $B_i$-modules,
\item $\alpha_i : \kappa(\mathfrak p_i)^{\oplus r_i}
\to M_i \otimes_{B_i} \kappa(\mathfrak p_i)$ is an isomorphism
where $\mathfrak p_i = \mathfrak rB_i$, and
\item $\Coker(\alpha_n) = 0$.
\end{enumerate}
In this situation we say that
$(A_i, B_i, M_i, \alpha_i)_{i = 1, \ldots, n}$
is a complete d\'evissage of $N/S/R$ over $\mathfrak r$.
\end{definition}
<<<<< END Stacks text as printed, tag 05HX >>>>>

<<<<< BEGIN opening of the section that contains tag 05HX >>>>>
\section{Translation into algebra}
\label{section-translation}

\noindent
It may be useful to spell out algebraically what it means to have a
complete d\'evissage. We introduce the following notion (which is not
that useful so we give it an impossibly long name).
<<<<< END opening of the section that contains tag 05HX >>>>>

<<<<< BEGIN library documentation on tag 05HX, from CompleteDevissage.lean, module docstring (excerpt) >>>>>
alar extension; its source and target are canonically the finite direct sum of residue fields and `Mᵢ ⊗[Bᵢ] κ(rBᵢ)`. The ideal `rBᵢ` is recorded as prime so that its residue field can be formed. This is a consequence of smoothness and geometric irreducibility of the fibre and is proof data rather than an additional mathematical condition. Vanishing of the final cokernel is expressed as surjectivity of the final map. For a dévissage at `q` the prime of the base is canonically `q.under R`, so it is not carried as redundant data. The fibre ring is Mathlib's `(q.under R).Fiber Bᵢ = κ(q.under R) ⊗[R] Bᵢ`, and the fibre module is presented canonically as this ring tensored with `Mᵢ` over `Bᵢ`; by associativity of tensor products this is the source's `Mᵢ ⊗[R] κ(q.under R)`. The point of the fibre corresponding to `qᵢ` is supplied by `PrimeSpectrum.primesOverOrderIsoFiber`. Support is taken over the fibre ring, not over `Bᵢ` by restriction of scalars. The `Bᵢ`-algebra structure on the fibre ring is `Algebra.TensorProduct.rightAlgebra`, and the fibre ring acts on the fibre module by multiplication on its first tensor factor. The proof that this point belongs to the module's support is recorded so that the pointed local dimension can be formed. The transition contraction uses the map `Bᵢ → Aᵢ₊₁`. The empty dévissage is a separate constructor of `Module.CompleteDevissageAt` and requires the original module to be zero. It has no stage primes and imposes no support condition. Stacks 05HZ as printed has no empty case: its dévissages have stages `1, …, n` with `n ≥ 1`, and condition (4) places the first stage prime in the support of the fibre module, which forces `q` into the support of `N`. So upstream no complete dévissage at `q` of `N` exists when `N_q = 0`, and the existence results Stacks 05I1 and 05HR need `N_q ≠ 0` as printed. Admitting the empty dévissage of the zero module is the repository's convention for that case (recorded in `errata.md`); the nonempty case retains every condition of Stacks 05HZ. ## References * [Stacks Project, Tag 05HX](https://stacks.math.columbia.edu/tag/05HX) * [Stacks Project, Tag 05HZ](https://stacks.math.columbia.edu/tag/05HZ) -/
<<<<< END library documentation on tag 05HX, from CompleteDevissage.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 05HX, from CompleteDevissage.lean, module docstring (excerpt) >>>>>
/-- A **complete dévissage at `q`** is either the empty dévissage of the zero module, or a nonempty dévissage with the prime and dimension conditions of Stacks 05HZ. The empty case is the repository's convention for `N = 0`; Stacks 05HZ as printed has no empty case. -/
<<<<< END library documentation on tag 05HX, from CompleteDevissage.lean, module docstring (excerpt) >>>>>

## Tag 05HZ (flat-definition-complete-devissage-at-x-algebra)

<<<<< BEGIN Stacks text as printed, tag 05HZ >>>>>
\begin{definition}
\label{definition-complete-devissage-at-x-algebra}
Let $R \to S$ be a finite type ring map.
Let $\mathfrak q$ be a prime of $S$ lying over the prime $\mathfrak r$ of $R$.
Let $N$ be a finite $S$-module.
A {\it complete d\'evissage of $N/S/R$ at $\mathfrak q$} is given by a
complete d\'evissage $(A_i, B_i, M_i, \alpha_i)_{i = 1, \ldots, n}$
of $N/S/R$ over $\mathfrak r$ and prime ideals $\mathfrak q_i \subset B_i$
lying over $\mathfrak r$ such that
\begin{enumerate}
\item $\kappa(\mathfrak r) \subset \kappa(\mathfrak q_i)$ is purely
transcendental,
\item there is a unique prime $\mathfrak q'_i \subset A_i$
lying over $\mathfrak q_i \subset B_i$,
\item $\mathfrak q = \mathfrak q'_1 \cap S$ and
$\mathfrak q_i = \mathfrak q'_{i + 1} \cap A_i$,
\item $R \to B_i$ has relative dimension
$\dim_{\mathfrak q_i}(\text{Supp}(M_i \otimes_R \kappa(\mathfrak r)))$.
\end{enumerate}
\end{definition}
<<<<< END Stacks text as printed, tag 05HZ >>>>>

<<<<< BEGIN opening of the section that contains tag 05HZ >>>>>
\section{Translation into algebra}
\label{section-translation}

\noindent
It may be useful to spell out algebraically what it means to have a
complete d\'evissage. We introduce the following notion (which is not
that useful so we give it an impossibly long name).
<<<<< END opening of the section that contains tag 05HZ >>>>>

<<<<< BEGIN library documentation on tag 05HZ, from CompleteDevissage.lean, module docstring (excerpt) >>>>>
alar extension; its source and target are canonically the finite direct sum of residue fields and `Mᵢ ⊗[Bᵢ] κ(rBᵢ)`. The ideal `rBᵢ` is recorded as prime so that its residue field can be formed. This is a consequence of smoothness and geometric irreducibility of the fibre and is proof data rather than an additional mathematical condition. Vanishing of the final cokernel is expressed as surjectivity of the final map. For a dévissage at `q` the prime of the base is canonically `q.under R`, so it is not carried as redundant data. The fibre ring is Mathlib's `(q.under R).Fiber Bᵢ = κ(q.under R) ⊗[R] Bᵢ`, and the fibre module is presented canonically as this ring tensored with `Mᵢ` over `Bᵢ`; by associativity of tensor products this is the source's `Mᵢ ⊗[R] κ(q.under R)`. The point of the fibre corresponding to `qᵢ` is supplied by `PrimeSpectrum.primesOverOrderIsoFiber`. Support is taken over the fibre ring, not over `Bᵢ` by restriction of scalars. The `Bᵢ`-algebra structure on the fibre ring is `Algebra.TensorProduct.rightAlgebra`, and the fibre ring acts on the fibre module by multiplication on its first tensor factor. The proof that this point belongs to the module's support is recorded so that the pointed local dimension can be formed. The transition contraction uses the map `Bᵢ → Aᵢ₊₁`. The empty dévissage is a separate constructor of `Module.CompleteDevissageAt` and requires the original module to be zero. It has no stage primes and imposes no support condition. Stacks 05HZ as printed has no empty case: its dévissages have stages `1, …, n` with `n ≥ 1`, and condition (4) places the first stage prime in the support of the fibre module, which forces `q` into the support of `N`. So upstream no complete dévissage at `q` of `N` exists when `N_q = 0`, and the existence results Stacks 05I1 and 05HR need `N_q ≠ 0` as printed. Admitting the empty dévissage of the zero module is the repository's convention for that case (recorded in `errata.md`); the nonempty case retains every condition of Stacks 05HZ. ## References * [Stacks Project, Tag 05HX](https://stacks.math.columbia.edu/tag/05HX) * [Stacks Project, Tag 05HZ](https://stacks.math.columbia.edu/tag/05HZ) -/
<<<<< END library documentation on tag 05HZ, from CompleteDevissage.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 05HZ, from CompleteDevissage.lean, module docstring (excerpt) >>>>>
/-- A **complete dévissage at `q`** is either the empty dévissage of the zero module, or a nonempty dévissage with the prime and dimension conditions of Stacks 05HZ. The empty case is the repository's convention for `N = 0`; Stacks 05HZ as printed has no empty case. -/
<<<<< END library documentation on tag 05HZ, from CompleteDevissage.lean, module docstring (excerpt) >>>>>

## Tag 06ZA (adequate-lemma-tangent-injective)

<<<<< BEGIN Stacks text as printed, tag 06ZA >>>>>
\begin{lemma}
\label{lemma-tangent-injective}
Let $A$ be a ring. Let $I$ be an injective object of the category
of module-valued functors. Then for any $B \in \Ob(\textit{Alg}_A)$
and short exact sequence
$0 \to N_1 \to N \to N_2 \to 0$
of $B$-modules the sequence
$$
TI(B, N_1) \to TI(B, N) \to TI(B, N_2) \to 0
$$
is exact.
\end{lemma}
<<<<< END Stacks text as printed, tag 06ZA >>>>>

<<<<< BEGIN opening of the section that contains tag 06ZA >>>>>
\section{Higher exts of adequate functors}
\label{section-higher-ext}

\noindent
Let $A$ be a ring. In
Lemma \ref{lemma-extension-adequate}
we have seen that any extension of adequate functors in the category
of module-valued functors on $\textit{Alg}_A$ is adequate. In this
section we show that the same remains true for higher ext groups.
<<<<< END opening of the section that contains tag 06ZA >>>>>

<<<<< BEGIN library documentation on tag 06ZA, from InjectiveTangentSurjective.lean, declaration docstring (excerpt) >>>>>
/-! # Tag 06ZA, corrected: the tangent functor of an injective functor is surjective at the end **Stacks erratum.** [Stacks, Tag 06ZA] asserts that for an injective object `I` of the category of module-valued functors on `Alg_A`, every `A`-algebra `B` and every short exact sequence `0 → N₁ → N → N₂ → 0` of `B`-modules, the sequence of tangent modules `TI(B, N₁) → TI(B, N) → TI(B, N₂) → 0` is exact. **That is false as the source states it.** Exactness at the middle term `TI(B, N)` fails. The counterexample is formalized in `StacksFrontier/Examples/Algebra/InjectiveTangentNotRightExact.lean`. Take a field `k`, the algebra `C = k[ε]/(ε²)` and the injective `C`-module `J = Hom_k(C, k)`, and let `I(D) = ∏_{α : D →ₐ C} J` with `D` acting on the `α`-component through `α`. Then `I` is right adjoint to evaluation at `C`, hence injective, and for finite-dimensional `V` the tangent module `TI(k, V)` is the set of functions `V^* → J` vanishing at `0`. Apply this to `0 → k → k² → k → 0`, the inclusion of the first coordinate followed by the projection to the second: the two tangent maps are `g ↦ ((a, b) ↦ g a)` and `h ↦ (b ↦ h (0, b))`. For `0 ≠ j ∈ J` the function with `h (1, 0) = j` and `h = 0` elsewhere lies in the kernel of the second map but not in the image of the first, since every element of that image takes equal values at `(1, 0)` and `(1, 1)`. So the tangent sequence is not exact in the middle. What survives is exactness at `TI(B, N₂)`, that is, surjectivity of `TI(B, N) → TI(B, N₂)`, and that is what this file proves. The argument is the one part of the source's proof that is unaffected, and it never forms the coequalizer that the counterexample denies: for `R : Cᵒᵖ ⥤ RingCat` the free presheaf of modules on the Yoneda presheaf of an object corepresents evaluation there, a mo
<<<<< END library documentation on tag 06ZA, from InjectiveTangentSurjective.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 06ZA, from InjectiveTangentNotRightExact.lean, module docstring (excerpt) >>>>>
/-! # An injective module-valued functor whose tangent functor is not right exact **Stacks erratum.** [Stacks, Tag 06ZA] asserts that for an injective object `I` of the category of module-valued functors on `Alg_A`, every `A`-algebra `B` and every short exact sequence `0 → N₁ → N → N₂ → 0` of `B`-modules, the sequence of tangent modules `TI(B, N₁) → TI(B, N) → TI(B, N₂) → 0` is exact. **This file refutes that assertion**: it builds a ring, an injective module-valued functor over it and a short exact sequence for which the tangent sequence is not exact at its middle term `TI(B, N)`. ## The counterexample Let `k` be a field, `C = k[ε]/(ε²)` and `J = Hom_k(C, k)`, an injective `C`-module. Put `I(D) = ∏_{α : D →ₐ[k] C} J`, with `D` acting on the `α`-component through `α`. Evaluation at `C` followed by `k`-duality is left adjoint to `I`, and a monomorphism of module-valued functors is injective at every algebra, so `I` is an *injective* object of the category of module-valued functors. For finite-dimensional `V` the tangent module is `TI(k, V) = {h : V^* → J | h 0 = 0}`. Apply this to `0 → k → k² → k → 0`, the inclusion of the first coordinate followed by the projection to the second. The two tangent maps are `g ↦ ((a, b) ↦ g a)` and `h ↦ (b ↦ h (0, b))`. Choose `0 ≠ j ∈ J` and let `h` be the function with `h (1, 0) = j` and `h = 0` elsewhere. Then `h` is killed by the second map, but it is not in the image of the first, because every element of that image takes equal values at `(1, 0)` and `(1, 1)`. So the tangent sequence is **not exact in the middle**. The formalization takes `k = ℚ`; nothing in the argument depends on the field, and `ℚ` is the field over which the square-zero vocabulary of `StacksFrontier/Algebra/Module/Adequate/TangentEqualizerCounterexample.le
<<<<< END library documentation on tag 06ZA, from InjectiveTangentNotRightExact.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 06ZA, from InjectiveTangentNotRightExact.lean, module docstring (excerpt) >>>>>
/-- **Tag 06ZA is false as stated. Stacks erratum.** The source asserts that for every ring `A`, every injective object `I` of the category of module-valued functors on `Alg_A`, every `A`-algebra `B` and every short exact sequence of `B`-modules, the tangent sequence `TI(B, N₁) → TI(B, N) → TI(B, N₂) → 0` is exact. This is the negation of that assertion: there is a ring `A` and an injective object `I` for which some short exact sequence of modules over some `A`-algebra `B` is not carried by `TI(B, -)` to a right exact sequence. The witness is `AdequateFunctor.coinducedDualNum`, the functor `I(D) = ∏_{α : D →ₐ C} J` for `C = ℚ[ε]/(ε²)` and `J = Hom_ℚ(C, ℚ)`, injective by `AdequateFunctor.injective_coinduced`, together with `0 → ℚ → ℚ² → ℚ → 0`; exactness fails at the middle term by `AdequateFunctor.not_hasRightExactTangentFunctor_coinducedDualNum`. The corrected statement, surjectivity at `TI(B, N₂)`, is `AdequateFunctor.epi_tangentFunctorAt_map_of_injective`. -/
<<<<< END library documentation on tag 06ZA, from InjectiveTangentNotRightExact.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 06ZA, from InjectiveTangentNotRightExact.lean, module docstring (excerpt) >>>>>
/-- The counterexample satisfies the corrected form of Tag 06ZA: for the injective functor coinduced from `ℚ[ε]`, every short exact sequence of modules does give a surjection onto the last tangent module, even though by `AdequateFunctor.not_hasRightExactTangentFunctor_coinducedDualNum` the tangent sequence is not exact at its middle term. -/
<<<<< END library documentation on tag 06ZA, from InjectiveTangentNotRightExact.lean, module docstring (excerpt) >>>>>

## Tag 06ZG (adequate-lemma-ext-group-zero-key)

<<<<< BEGIN Stacks text as printed, tag 06ZG >>>>>
\begin{lemma}
\label{lemma-ext-group-zero-key}
Let $A$ be a ring. Let $M$, $P$ be $A$-modules with $P$ of finite
presentation. Then
$\Ext^i_\mathcal{P}(\underline{P}, \underline{M}) = 0$
for $i > 0$ where $\mathcal{P}$ is the category of module-valued
functors on $\textit{Alg}_A$.
\end{lemma}
<<<<< END Stacks text as printed, tag 06ZG >>>>>

<<<<< BEGIN opening of the section that contains tag 06ZG >>>>>
\section{Higher exts of adequate functors}
\label{section-higher-ext}

\noindent
Let $A$ be a ring. In
Lemma \ref{lemma-extension-adequate}
we have seen that any extension of adequate functors in the category
of module-valued functors on $\textit{Alg}_A$ is adequate. In this
section we show that the same remains true for higher ext groups.
<<<<< END opening of the section that contains tag 06ZG >>>>>

<<<<< BEGIN library documentation on tag 06ZG, from FinitelyPresentedExtAll.lean, module docstring (excerpt) >>>>>
/-! # Tag 06ZG in every positive degree Let `A` be a ring, let `𝒫` be the category of module-valued functors on the commutative `A`-algebras, and let `X̲` denote `B ↦ B ⊗[A] X`. For `A`-modules `M` and `P` with `P` of finite presentation, `Ext^i_𝒫(P̲, M̲) = 0` for every `i > 0`. The proof given in the Stacks Project goes through Tag 06ZA, which is false as stated (`StacksFrontier/Examples/Algebra/InjectiveTangentNotRightExact.lean`; its proof step fails by `AdequateFunctor.TangentEqualizer.free_not_equalizer`). This file uses a different argument. A linearly adequate functor `L` is `φ_N^* V` for a finitely presented `A`-module `N` (`AdequateFunctor.exists_iso_linearPairPullback`), where `V` is the tautological functor `(C, V) ↦ V` on pairs and `φ_N : D ↦ (D, Hom_A(N, D))`. The exact adjunction `φ_N^* ⊣ ψ_N^*` then identifies `Ext^n_𝒫(L, M̲)` with `Ext^n(V, ψ_N^* M̲)`, where `ψ_N^* M̲` is `(C, V) ↦ Sym_C(V ⊗_A N) ⊗_A M` (`AdequateFunctor.extMap_pairsPushforwardAdjunction_bijective`). Scaling by the dual numbers shows that every class `ξ` there satisfies `ξ = ξ ∘ Π`, where `Π` is the weight-one projection (`AdequateFunctor.ext_comp_pairsWeightOneProjection`). `Π` factors through `ψ_A^* (N ⊗ M)̲` (`AdequateFunctor.pairsWeightOneOut_comp_in`), and the higher `Ext` out of `V` into that functor vanish because `φ_A^* V ≅ O` is projective. So `Ext^{n+1}_𝒫(L, M̲) = 0`, and the double dimension shift `AdequateFunctor.subsingleton_zExt_moduleExtension_of_linearlyAdequate` gives Tag 06ZG in every degree. ## Main results * `AdequateFunctor.projective_linearPairPullback_unit`: `φ_A^* V` is projective. * `AdequateFunctor.subsingleton_ext_tautological_symPairExtension_unit`: `Ext^{n+1}(V, ψ_A^* G̲) = 0`. * `AdequateFunctor.subsingleton_ext_isLinearlyAdequate_moduleExtension`: `Ext^{n+1}_𝒫(L, M̲) = 0` for `L` linearly adequate. * `AdequateFunctor.subsingleton_zExt_moduleExtension_of_finitePresentation`: Tag 06ZG. ## References * [Stacks Project, Tag 06ZG](https://stacks.math.columbia.edu/tag/06ZG) -/
<<<<< END library documentation on tag 06ZG, from FinitelyPresentedExtAll.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 06ZG, from FinitelyPresentedExtTwo.lean, module docstring (excerpt) >>>>>
is the `j`-th column of the transpose, hence zero in the cokernel. Reading off its `N`-component then says that the tuple defining the given morphism is a transpose image, and that is a factorisation through `d`. ## Main results * `AdequateFunctor.exists_factor_of_vanishing_on_kernel` — the image-side companion of Tag 06V0: a morphism out of `Aᵐ̲` which kills every section killed by `d̲` factors through `d`. With `AdequateFunctor.image_ι_comp_map_eq` this extends every `φ : im d̲ ⟶ M̲` to `Aⁿ̲`. * `AdequateFunctor.subsingleton_ext_one_moduleExtension`, `AdequateFunctor.subsingleton_ext_two_moduleExtension_large` — the vanishing in degrees `1` and `2` for Mathlib's natural-number-graded `Ext`, at an arbitrary `HasExt` universe. * `AdequateFunctor.subsingleton_zExt_moduleExtension_one`, `AdequateFunctor.subsingleton_zExt_moduleExtension_two_large` — the same two for the integer-graded `CategoryTheory.Abelian.zExt` of this library, which is how [Stacks, Tag 06ZG] is phrased here. Each carries the tag with a note naming the degree it covers. ## Relation to Tag 06ZG Tag 06ZG asserts the vanishing for every `i > 0`. The degrees `1` and `2` are registered, each with a note naming the degree it covers. The degrees `≥ 3` are not proved here, and the source's argument for them is not available in this library: it needs property `(*)` of [Stacks, Tag 06ZF] for the terms of an injective resolution of `M̲`, which is the content of [Stacks, Tag 06ZA], and the middle-exactness half of that tag is false. The refutation is `AdequateFunctor.not_forall_hasRightExactTangentFunctor_of_injective` in `StacksFrontier.Examples.Algebra.InjectiveTangentNotRightExact`; the corrected form of Tag 06ZA, surjectivity only, is `AdequateFunctor.epi_tangentFunctorAt_map_of_injective`, and the module documentation of `StacksFrontier.AlgebraicGeometry.Adequate.HigherExtsAdequate.ModuleFunctorAtBase` records why the surviving half does not help. Dimension shifting along the two sequences above locates what is missing. Both `Aⁿ̲` and `Aᵐ̲` are projective, so the two contravariant long exact sequences give, for `i ≥ 3`, surjections `Ext^{i-1}_𝒫(im d̲, M̲) ↠ Ext^i_𝒫(P̲, M̲)` and `Ext^{i-2}_𝒫(ker d̲, M̲) ↠ Ext^{i-1}_𝒫(im d̲, M̲)`. So the positive-degree vanishing `Ext^j_𝒫(ker d̲, M̲) = 0` for `j ≥ 1` — that is, [Stacks, Tag 06ZH] for a linearly adequate functor — implies the degrees `≥ 3` of this tag. Its degree `j = 1` IS available: by Remark 06V7 of the source every extension of a linearly adequate functor by an adequate one splits, and that is proved at a free module universe as `AdequateFunctor.exists_retraction_of_shortExact_large` in `StacksFrontier.Algebra.Module.Adequate.Splitting06V7Large`, so degree `3` of this tag is assembly work rather than a gap. The degrees `j ≥ 2` of that statement are what nothing in this library proves, and they are the whole of what is missing. ### The circle Four tags of Stacks 46.4 and 46.9 rest on that one statement, and in this library they are mutually equivalent rather than successively weaker, so none of them can be used to reach another: * degrees `≥ 3` of Tag 06ZG are **isomorphic** to Tag 06ZH for a linearly adequate functor. Both middle 
<<<<< END library documentation on tag 06ZG, from FinitelyPresentedExtTwo.lean, module docstring (excerpt) >>>>>

## Tag 06ZH (adequate-lemma-ext-group-zero)

<<<<< BEGIN Stacks text as printed, tag 06ZH >>>>>
\begin{lemma}
\label{lemma-ext-group-zero}
Let $A$ be a ring. Let $M$ be an $A$-module. Let $L$ be a linearly
adequate functor on $\textit{Alg}_A$. Then
$\Ext^i_\mathcal{P}(L, \underline{M}) = 0$
for $i > 0$ where $\mathcal{P}$ is the category of module-valued
functors on $\textit{Alg}_A$.
\end{lemma}
<<<<< END Stacks text as printed, tag 06ZH >>>>>

<<<<< BEGIN opening of the section that contains tag 06ZH >>>>>
\section{Higher exts of adequate functors}
\label{section-higher-ext}

\noindent
Let $A$ be a ring. In
Lemma \ref{lemma-extension-adequate}
we have seen that any extension of adequate functors in the category
of module-valued functors on $\textit{Alg}_A$ is adequate. In this
section we show that the same remains true for higher ext groups.
<<<<< END opening of the section that contains tag 06ZH >>>>>

<<<<< BEGIN library documentation on tag 06ZH, from FinitelyPresentedExtAll.lean, module docstring (excerpt) >>>>>
/-! # Tag 06ZG in every positive degree Let `A` be a ring, let `𝒫` be the category of module-valued functors on the commutative `A`-algebras, and let `X̲` denote `B ↦ B ⊗[A] X`. For `A`-modules `M` and `P` with `P` of finite presentation, `Ext^i_𝒫(P̲, M̲) = 0` for every `i > 0`. The proof given in the Stacks Project goes through Tag 06ZA, which is false as stated (`StacksFrontier/Examples/Algebra/InjectiveTangentNotRightExact.lean`; its proof step fails by `AdequateFunctor.TangentEqualizer.free_not_equalizer`). This file uses a different argument. A linearly adequate functor `L` is `φ_N^* V` for a finitely presented `A`-module `N` (`AdequateFunctor.exists_iso_linearPairPullback`), where `V` is the tautological functor `(C, V) ↦ V` on pairs and `φ_N : D ↦ (D, Hom_A(N, D))`. The exact adjunction `φ_N^* ⊣ ψ_N^*` then identifies `Ext^n_𝒫(L, M̲)` with `Ext^n(V, ψ_N^* M̲)`, where `ψ_N^* M̲` is `(C, V) ↦ Sym_C(V ⊗_A N) ⊗_A M` (`AdequateFunctor.extMap_pairsPushforwardAdjunction_bijective`). Scaling by the dual numbers shows that every class `ξ` there satisfies `ξ = ξ ∘ Π`, where `Π` is the weight-one projection (`AdequateFunctor.ext_comp_pairsWeightOneProjection`). `Π` factors through `ψ_A^* (N ⊗ M)̲` (`AdequateFunctor.pairsWeightOneOut_comp_in`), and the higher `Ext` out of `V` into that functor vanish because `φ_A^* V ≅ O` is projective. So `Ext^{n+1}_𝒫(L, M̲) = 0`, and the double dimension shift `AdequateFunctor.subsingleton_zExt_moduleExtension_of_linearlyAdequate` gives Tag 06ZG in every degree. ## Main results * `AdequateFunctor.projective_linearPairPullback_unit`: `φ_A^* V` is projective. * `AdequateFunctor.subsingleton_ext_tautological_symPairExtension_unit`: `Ext^{n+1}(V, ψ_A^* G̲) = 0`. * `AdequateFunctor.subsingleton_ext_isLinearlyAdequate_moduleExtension`: `Ext^{n+1}_𝒫(L, M̲) = 0` for `L` linearly adequate. * `AdequateFunctor.subsingleton_zExt_moduleExtension_of_finitePresentation`: Tag 06ZG. ## References * [Stacks Project, Tag 06ZG](https://stacks.math.columbia.edu/tag/06ZG) -/
<<<<< END library documentation on tag 06ZH, from FinitelyPresentedExtAll.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 06ZH, from LinearlyAdequate.lean, module docstring (excerpt) >>>>>
 Universe. The degree-two statement pins the module universe to the algebra universe, so it has no free `w`, and the consumers apply this tag at a strictly larger module universe: `AdequateFunctor.rightAcyclic_moduleExtension` instantiates it at `max (u + 1) (v + 1) w`. The two shapes agree only when `w ≤ max u v`. No bridge closes the gap, because the target `M` is an arbitrary module of the larger universe rather than a small one. The degrees that are missing are not a weaker fact than this tag. For `f` a map of finite free `A`-modules, `L = ker f̲` and `P = coker f`, the two short exact sequences used in the proof below are flanked by projective objects, so the degree shift along them is an isomorphism `Ext^i(L, M̲) ≅ Ext^{i + 2}(P̲, M̲)` for `i ≥ 1`. Hence Tag 06ZG in degrees `≥ 3` and this tag in degrees `≥ 1` have the same content, and neither can be obtained from the other half of the section. The same identification is recorded from the other side in the module documentation of `StacksFrontier.AlgebraicGeometry.Adequate.HigherExtsAdequate.ModuleFunctorAtBase`. The source's route to Tag 06ZG is closed in this library. It derives Tag 06ZG from property `(*)` for the injective objects of an injective resolution of `M̲`, which is the middle-exactness conjunct of Tag 06ZA, and that conjunct is false: `AdequateFunctor.not_forall_hasRightExactTangentFunctor_of_injective` refutes it, with the module-valued functor coinduced from `ℚ[ε]` as the witness. Tag 06ZA survives as an erratum with its surjectivity conjunct only, `AdequateFunctor.epi_tangentFunctorAt_map_of_injective`, and that half does not suffice. ## References * [Stacks Project, Tag 06ZH](https://stacks.math.columbia.edu/tag/06ZH) * [Stacks Project, Tag 06ZG](https://stacks.math.columbia.edu/tag/06ZG) -/
<<<<< END library documentation on tag 06ZH, from LinearlyAdequate.lean, module docstring (excerpt) >>>>>

## Tag 07IM (crystalline-remark-structure-morphism)

<<<<< BEGIN Stacks text as printed, tag 07IM >>>>>
\begin{remark}[Structure morphism]
\label{remark-structure-morphism}
In Situation \ref{situation-global}.
Consider the closed subscheme $S_0 = V(\mathcal{I}) \subset S$.
If we assume that $p$ is locally nilpotent on $S_0$ (which is always
the case in practice) then we obtain a situation as in
Definition \ref{definition-divided-power-thickening-X} with $S_0$ instead
of $X$. Hence we get a site $\text{Cris}(S_0/S)$. If $f : X \to S_0$
is the structure morphism of $X$ over $S$, then we get a
commutative diagram of topoi
$$
\xymatrix{
(X/S)_{\text{cris}}
\ar[r]_{f_{\text{cris}}} \ar[d]_{u_{X/S}} &
(S_0/S)_{\text{cris}} \ar[d]^{u_{S_0/S}} \\
\Sh(X_{Zar}) \ar[r]^{f_{small}} & \Sh(S_{0, Zar}) \ar[rd] \\
& & \Sh(S_{Zar})
}
$$
see Remark \ref{remark-functoriality-cris}. We think of the composition
$(X/S)_{\text{cris}} \to \Sh(S_{Zar})$ as the structure morphism of the
crystalline site. Even if $p$ is not locally nilpotent on $S_0$
the structure morphism
$$
\tau_{X/S} : (X/S)_{\text{cris}} \longrightarrow \Sh(S_{Zar})
$$
is defined as we can take the lower route through the diagram above.
\end{remark}
<<<<< END Stacks text as printed, tag 07IM >>>>>

<<<<< BEGIN opening of the section that contains tag 07IM >>>>>
\section{The crystalline site}
\label{section-site}

\noindent
Since (\ref{equation-forget}) commutes with products and fibre
products, we see that looking at those $(U, T, \delta)$ such that
$U \to X$ is an open immersion defines a full
subcategory preserved under fibre products (and more generally
finite nonempty limits). Hence the following
definition makes sense.
<<<<< END opening of the section that contains tag 07IM >>>>>

<<<<< BEGIN library documentation on tag 07IM, from StructureMorphism.lean, module docstring (excerpt) >>>>>
X` over `S` induces the morphism of small crystalline topoi `f_cris : (X/S)_cris ⟶ (S₀/S)_cris` of [Stacks, Tag 07IK]. That is the top arrow of the diagram of [Stacks, Tag 07IM]. This file supplies the arrows of that diagram that the library does not already have, and its lower route. The lower route runs `u_{X/S}` of [Stacks, Tag 07IL] into the small Zariski topos of `X`, then the small Zariski morphisms along `X ⟶ S₀` and `S₀ ⟶ S`; those two compose to the one along `X ⟶ S`, so the lower route is the structure morphism `τ_{X/S} : (X/S)_cris ⟶ Sh(S_Zar)`, which is therefore defined whether or not `p` is locally nilpotent on `S₀`. ## Change of divided power base: the compatibility of [Stacks, Tag 07MH] [Stacks, Tag 07MH] asserts that the morphisms of the section "satisfy numerous compatibilities", and gives as its example a commutative square whose horizontal arrows are `f_cris` of [Stacks, Tag 07IK] and the Zariski morphism along `(S, I, γ) ⟶ (S', I', γ')`, and whose vertical arrows are the structure morphisms of [Stacks, Tag 07IM]. (The displayed diagram of the remark writes the *big* Zariski topoi `Sh((Sch/S)_Zar)` for the two targets, inherited verbatim from the big crystalline remark [Stacks, Tag 07MG]; the structure morphism of the small crystalline site is `τ_{X/S} : (X/S)_cris ⟶ Sh(S_Zar)`, so the small Zariski topoi are what the vertical arrows of this section's diagram can land in, and that is the reading taken here; the printed big corners are a typo, recorded in `errata.md`.) The remark's square itself, with `f_cris = π_Y ∘ f_CRIS ∘ i_X` on top, is proved downstream, as a square of ringed topoi, by `Crystalline.GlobalCrystallineSituation.SmallSite.structureSquareTwoIso` of `SmallSite/BaseChangeSquareRinged07MS.lean`, on top of the comparison square of [Stacks, Tag 07IK] (`SmallSite/CrisZariskiSquareIso.lean`). This file has three ingredients and variants of it. The first is the *Zariski half*: the square of small Zariski topoi obtained from `X ⟶ Y`, `X ⟶ S`, `Y ⟶ S'` and `S ⟶ S'` commutes, because the two composites `X ⟶ S ⟶ S'` and `X ⟶ Y ⟶ S'` are the same morphism of schemes (`Crystalline.GlobalCrystallineSituation.comp_sourceToBase`); whiskering that with `u_{X/S}` identifies the lower route of the remark's square. The second is a different square, with the big Zariski topoi `Sh((Sch/S)_Zar)` and `Sh((Sch/S')_Zar)` at the bottom, the structure morphism of the big crystalline site read on the small crystalline topos along the inclusion `i_X` of [Stacks, Tag 07IJ] on the left, the *big* crystalline topos `(Y/S')_CRIS` at the top right and `f_CRIS ∘ i_X : (X/S)_cris ⟶ (Y/S')_CRIS` at the top; that square is `changeBaseSmallStructureSquareOfComparison`, and it holds for every `g : X ⟶ Y`, being the square of [Stacks, Tag 07MG] whiskered with `i_X`. ## The upper square of [Stacks, Tag 07IM], and the obstruction (★) The *upper square* of the remark — `u_{S₀/S} ∘ f_cris ≅ f_small ∘ u_{X/S}`, for `f : X ⟶ S₀` the structure morphism — is proved in `StacksFrontier/AlgebraicGeometry/Crystalline/SmallSite/UpperSquare.lean` as `Crystalline.GlobalCrystallineSituation.closedFiberCrisUpperSquare`, at the remark's own hypotheses: local nilpote
<<<<< END library documentation on tag 07IM, from StructureMorphism.lean, module docstring (excerpt) >>>>>

## Tag 07LJ (crystalline-example-torsion)

<<<<< BEGIN Stacks text as printed, tag 07LJ >>>>>
\begin{example}
\label{example-torsion}
Let $A = \mathbf{Z}_p$ with divided power ideal $(p)$ endowed with
its unique divided powers $\gamma$. Let
$C = \mathbf{F}_p[x, y]/(x^2, xy, y^2)$. We choose the presentation
$$
C = P/J = \mathbf{Z}_p[x, y]/(x^2, xy, y^2, p)
$$
Let $D = D_{P, \gamma}(J)^\wedge$ with divided power ideal
$(\bar J, \bar \gamma)$ as in Section \ref{section-quasi-coherent-crystals}.
We will denote $x, y$ also the images of $x$ and $y$ in $D$.
Consider the element
$$
\tau = \bar\gamma_p(x^2)\bar\gamma_p(y^2) - \bar\gamma_p(xy)^2 \in D
$$
We note that $p\tau = 0$ as
$$
p! \bar\gamma_p(x^2) \bar\gamma_p(y^2) =
x^{2p} \bar\gamma_p(y^2) = \bar\gamma_p(x^2y^2) =
x^py^p \bar\gamma_p(xy) = p! \bar\gamma_p(xy)^2
$$
in $D$. We also note that $\text{d}\tau = 0$ in $\Omega_D$ as
\begin{align*}
\text{d}(\bar\gamma_p(x^2) \bar\gamma_p(y^2))
& =
\bar\gamma_{p - 1}(x^2)\bar\gamma_p(y^2)\text{d}x^2 +
\bar\gamma_p(x^2)\bar\gamma_{p - 1}(y^2)\text{d}y^2 \\
& =
2 x \bar\gamma_{p - 1}(x^2)\bar\gamma_p(y^2)\text{d}x +
2 y \bar\gamma_p(x^2)\bar\gamma_{p - 1}(y^2)\text{d}y \\
& =
2/(p - 1)!( x^{2p - 1} \bar\gamma_p(y^2)\text{d}x +
y^{2p - 1} \bar\gamma_p(x^2)\text{d}y ) \\
& =
2/(p - 1)!
(x^{p - 1} \bar\gamma_p(xy^2)\text{d}x +
y^{p - 1} \bar\gamma_p(x^2y)\text{d}y) \\
& =
2/(p - 1)!
(x^{p - 1}y^p \bar\gamma_p(xy)\text{d}x +
x^py^{p - 1} \bar\gamma_p(xy)\text{d}y) \\
& =
2 \bar\gamma_{p - 1}(xy) \bar\gamma_p(xy)(y\text{d}x + x \text{d}y) \\
& = 
\text{d}(\bar\gamma_p(xy)^2)
\end{align*}
Finally, we claim that $\tau \not = 0$ in $D$. To see this it suffices to
produce an object $(B \to \mathbf{F}_p[x, y]/(x^2, xy, y^2), \delta)$
of $\text{Cris}(C/S)$ such that $\tau$ does not map to zero in $B$.
To do this take
$$
B = \mathbf{F}_p[x, y, u, v]/(x^3, x^2y, xy^2, y^3, xu, yu, xv, yv, u^2, v^2)
$$
with the obvious surjection to $C$. Let $K = \Ker(B \to C)$ and
consider the map
$$
\delta_p : K \longrightarrow K,\quad
ax^2 + bxy + cy^2 + du + ev + fuv \longmapsto a^pu + c^pv
$$
One checks this satisfies the assumptions (1), (2), (3) of
Divided Power Algebra, Lemma \ref{dpa-lemma-need-only-gamma-p}
and hence defines a divided power structure. Moreover,
we see that $\tau$ maps to $uv$ which is not zero in $B$.
Set $X = \Spec(C)$ and $S = \Spec(A)$.
We draw the following conclusions
\begin{enumerate}
\item $H^0(\text{Cris}(X/S), \mathcal{O}_{X/S})$ has $p$-torsion, and
\item pulling back by Frobenius $F^* : H^0(\text{Cris}(X/S), \mathcal{O}_{X/S})
\to H^0(\text{Cris}(X/S), \mathcal{O}_{X/S})$ is not injective.
\end{enumerate}
Namely, $\tau$ defines a nonzero torsion element of
$H^0(\text{Cris}(X/S), \mathcal{O}_{X/S})$ by
Proposition \ref{proposition-compute-cohomology-crystal}.
Similarly, $F^*(\tau) = \sigma(\tau)$ where $\sigma : D \to D$ is the
map induced by any lift of Frobenius on $P$. If we choose $\sigma(x) = x^p$
and $\sigma(y) = y^p$, then an easy computation shows that $F^*(\tau) = 0$.
\end{example}
<<<<< END Stacks text as printed, tag 07LJ >>>>>

<<<<< BEGIN opening of the section that contains tag 07LJ >>>>>
\section{Two counter examples}
\label{section-examples}

\noindent
Before we turn to some of the successes of crystalline cohomology,
let us give two examples which explain why crystalline cohomology
does not work very well if the schemes in question are either not
proper over the base, or singular. The first example can be found
in \cite{BO}.
<<<<< END opening of the section that contains tag 07LJ >>>>>

<<<<< BEGIN library documentation on tag 07LJ, from TorsionDegreeZero.lean, module docstring (excerpt) >>>>>
mage of the envelope-level element `envelopeTau` under `D_{P, γ}(J) → D`, so the nonvanishing of `τ` is the statement that this element survives `p`-adic completion. ## The covering set of [Stacks, Tag 07LJ] The example's assertions and where each is proved: * `(p) ⊆ ℤ_[p]` carries exactly one divided power structure: `base_dividedPowers_unique`, here. * `C = P/J = ℤ_[p][x, y]/(p, x², xy, y²)`: `quotientRingEquiv`, here. * `p τ = 0` in `D`: `prime_mul_tau_eq_zero`, here. * `dτ = 0` in `Ω_D`: `completedDifferential_tauForm` of `Examples.TorsionCompletedDeRham`, from the displayed computation `dividedPowerDifferential_tau` here. * `τ ↦ uv`, which is nonzero, in the witness thickening `B`: `toWitnessRing_envelopeTau` of `Examples.TorsionNonvanishing`. * `τ ≠ 0` in `D`: `tau_ne_zero` of `Examples.TorsionNonvanishing`. * `τ` defines a nonzero `p`-torsion element of `H⁰(Cris(X/S), 𝒪_{X/S})`, and conclusion (1): `tauClass_ne_zero_and_prime_smul_eq_zero` and `exists_ne_zero_prime_smul_eq_zero_cohomologyZero` of `Examples.TorsionCrystallineCohomology`. * `F^*(τ) = σ(τ)` for `σ` induced by any lift of Frobenius on `P`, and `F^*(τ) = 0` for `σ(x) = x^p`, `σ(y) = y^p`: `frobeniusPullback_tauClass_eq_envelopeMapOfLift` and `frobeniusPullback_tauClass` of `Examples.TorsionCrystallineCohomology`. * conclusion (2), `F^*` is not injective on `H⁰(Cris(X/S), 𝒪_{X/S})`: `not_injective_frobeniusPullback` of `Examples.TorsionCrystallineCohomology`. Each holds at every prime, as in the source. One erratum is repaired along the way. The divided powers the source puts on `K = ker(B → C)` come from [Stacks, Tag 07GS], `DividedPowers.existsUnique_of_prime_operation`, whose hypothesis (3) reads `δ(k + k') = δ k + ∑_{i + j = p, i, j ≠ 0} k^i k'^j / (i! j!) + δ k'`; for `p = 2` the sum is the single term `k k'`, and taking `k = u`, `k' = v` gives `δ(u + v) = 0` on the left but `δ u + uv + δ v = uv ≠ 0` on the right. So the source's `δ_p` satisfies (3) only for odd `p`, where every term of the sum is a product of at least three elements of `K` and `K³ = 0`. At `p = 2` the cross term `k k'` is itself the polarisation of a quadratic expression in the coefficients of `u` and `v`, and adding that expression to `δ_p` gives an operation satisfying all three hypotheses and still sending `x²` to `u` and `y²` to `v`; this is `DividedPowers.TorsionWitness.dividedPowers`, so the restriction on the prime is removed rather than recorded. `tau_eq_algebraMap_envelopeTau` reduces the nonvanishing question to the envelope before completion. ## References * [Stacks Project, Tag 07LJ](https://stacks.math.columbia.edu/tag/07LJ) * [Stacks Project, Tag 07GM](https://stacks.math.columbia.edu/tag/07GM) * [Stacks Project, Tag 07GS](https://stacks.math.columbia.edu/tag/07GS) * [Stacks Project, Tag 07H8](https://stacks.math.columbia.edu/tag/07H8) * [Stacks Project, Tag 07KD](https://stacks.math.columbia.edu/tag/07KD) * [Stacks Project, Tag 07HZ](https://stacks.math.columbia.edu/tag/07HZ) * [Stacks Project, Proposition 60.21.3, Tag 07LG](https://stacks.math.columbia.edu/tag/07LG) -/
<<<<< END library documentation on tag 07LJ, from TorsionDegreeZero.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 07LJ, from TorsionNonvanishing.lean, module docstring (excerpt) >>>>>
g 07LJ], packaged as a divided power ring. * `Crystalline.TorsionExample.toWitnessRing` is the divided power morphism `D_{P, γ}(J) → B` that the universal property of the divided power envelope produces from the presentation `P → B`. ## Main results * `Crystalline.TorsionExample.toWitnessRing_envelopeTau` — the image of the envelope-level element `γ_p(x²) γ_p(y²) − γ_p(xy)²` in `B` is `u v`. * `Crystalline.TorsionExample.envelopeTau_ne_zero` — that element is nonzero in the envelope. * `Crystalline.TorsionExample.tau_ne_zero` — **`τ ≠ 0` in `D`.** ## Implementation notes Two steps have to be taken care of beyond the universal property. First, `τ` lives in the *completed* envelope `D`, and the morphism produced by the universal property goes out of the envelope itself. The gap is closed without constructing any map out of `D`: the prime `p` is zero in `B`, so if `τ` were zero then `envelopeTau` would lie in `p · D_{P, γ}(J)` — that is what vanishing of the first level of the `p`-adic completion says — and the image of `p · D_{P, γ}(J)` in `B` is zero, contradicting `u v ≠ 0`. Second, `τ` is built from `γ̄_p`, the completed divided powers, while the computation happens with `γ_p` in the envelope; `tau_eq_algebraMap_envelopeTau` of the setup module is exactly the identification needed. ## The prime two The operation `δ_p(a x² + b xy + c y² + d u + e v + f uv) = a^p u + c^p v` that the source puts on `K` satisfies hypothesis (3) of [Stacks, Tag 07GS] only for odd `p`. That is an erratum to the source, and it is repaired rather than inherited: the divided powers used here are `DividedPowers.TorsionWitness.dividedPowers`, which at `p = 2` adds to `δ_p` the quadratic term whose polarisation is the surviving cross term, and which still sends `x²` to `u` and `y²` to `v`. Both statements below therefore hold at every prime, as in the source. ## The covering set of [Stacks, Tag 07LJ] Two of its members live here, `toWitnessRing_envelopeTau` and `tau_ne_zero`. The full table is in the module documentation of `StacksFrontier.AlgebraicGeometry.Crystalline.Examples.TorsionDegreeZero`. ## References * [Stacks Project, Tag 07LJ](https://stacks.math.columbia.edu/tag/07LJ) * [Stacks Project, Tag 07GS](https://stacks.math.columbia.edu/tag/07GS) * [Stacks Project, Tag 07H8](https://stacks.math.columbia.edu/tag/07H8) -/
<<<<< END library documentation on tag 07LJ, from TorsionNonvanishing.lean, module docstring (excerpt) >>>>>

## Tag 07MH (crystalline-remark-compatibilities)

<<<<< BEGIN Stacks text as printed, tag 07MH >>>>>
\begin{remark}[Compatibilities]
\label{remark-compatibilities}
The morphisms defined above satisfy numerous compatibilities. For example,
in the situation of Remark \ref{remark-functoriality-cris}
we obtain a commutative diagram of ringed topoi
$$
\xymatrix{
(X/S)_{\text{cris}} \ar[d] \ar[r] & (Y/S')_{\text{cris}} \ar[d] \\
\Sh((\Sch/S)_{Zar}) \ar[r] & \Sh((\Sch/S')_{Zar})
}
$$
where the vertical arrows are the structure morphisms.
\end{remark}
<<<<< END Stacks text as printed, tag 07MH >>>>>

<<<<< BEGIN opening of the section that contains tag 07MH >>>>>
\section{The crystalline site}
\label{section-site}

\noindent
Since (\ref{equation-forget}) commutes with products and fibre
products, we see that looking at those $(U, T, \delta)$ such that
$U \to X$ is an open immersion defines a full
subcategory preserved under fibre products (and more generally
finite nonempty limits). Hence the following
definition makes sense.
<<<<< END opening of the section that contains tag 07MH >>>>>

<<<<< BEGIN library documentation on tag 07MH, from BaseChangeSquareRinged07MS.lean, declaration docstring (excerpt) >>>>>
/-- **The square of ringed topoi of [Stacks, Tag 07MS] commutes**: the two routes `f_Zar ∘ τ_{X/S}` and `τ_{X'/S'} ∘ f_cris` from `((X/S)_cris, 𝒪_{X/S})` to `(S'_Zar, 𝒪_{S'})` are 2-isomorphic, by `structureSquarePushforwardIso` on direct images, which carries the structure map of one to that of the other: both send a function on an open of `S'` to its pullbacks along the objects of `Cris(X/S)`. This is also the square of [Stacks, Tag 07MH]: in the situation of [Stacks, Tag 07IK] the top arrow is `f_cris = π_{X'} ∘ f_CRIS ∘ i_X` (`crisRingedHomComp`, whose underlying morphism of topoi is `crisMorphism` on the nose) and the vertical arrows are the structure morphisms `τ_{X/S}` and `τ_{X'/S'}` of [Stacks, Tag 07IM]. The remark displays the big Zariski topoi `Sh((Sch/S)_Zar)`, `Sh((Sch/S')_Zar)` as the bottom corners; that is a typo, copied from the big crystalline remark [Stacks, Tag 07MG], for the small Zariski topoi `Sh(S_Zar)`, `Sh(S'_Zar)` in which the structure morphisms of the small crystalline site land, and it is recorded in `errata.md`. -/
<<<<< END library documentation on tag 07MH, from BaseChangeSquareRinged07MS.lean, declaration docstring (excerpt) >>>>>

