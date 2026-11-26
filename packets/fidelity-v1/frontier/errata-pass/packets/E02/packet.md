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

Tags in this packet, in order: 082Q, 08AN, 08E5, 08IE, 08K6, 08RF, 08RG, 08SG, 09CE, 09CF, 09EQ, 09R5, 09RB, 09TU

## Tag 082Q (quot-lemma-q-limit-preserving)

<<<<< BEGIN Stacks text as printed, tag 082Q >>>>>
\begin{lemma}
\label{lemma-q-limit-preserving}
In Situation \ref{situation-q} assume also that
(a) $f$ is quasi-compact and quasi-separated and
(b) $\mathcal{F}$ is of finite presentation.
Then the functor $\text{Q}^{fp}_{\mathcal{F}/X/B}$
is limit preserving in the following sense: If $T = \lim T_i$ is a
directed limit of affine schemes over $B$, then
$\text{Q}^{fp}_{\mathcal{F}/X/B}(T) =
\colim \text{Q}^{fp}_{\mathcal{F}/X/B}(T_i)$.
\end{lemma}
<<<<< END Stacks text as printed, tag 082Q >>>>>

<<<<< BEGIN opening of the section that contains tag 082Q >>>>>
\section{The functor of quotients}
\label{section-functor-quotients}

\noindent
In this section we discuss some generalities regarding the functor
$Q_{\mathcal{F}/X/B}$ defined below.
The notation $\Quotfunctor_{\mathcal{F}/X/B}$ is reserved for a
subfunctor of $\text{Q}_{\mathcal{F}/X/B}$.
We urge the reader to skip this section on a first reading.
<<<<< END opening of the section that contains tag 082Q >>>>>

<<<<< BEGIN library documentation on tag 082Q, from QuotientFunctorLimitPreservingUnconditional.lean, module docstring (excerpt) >>>>>
/-! # The functor of finitely presented quotients is limit preserving (Stacks 082Q, corrected) **Stacks 082Q as written is false.** It asserts that in Situation 082M, if (a) `f : X → B` is quasi-compact and quasi-separated and (b) `F` is of finite presentation, then `Q^{fp}_{F/X/B}` is limit preserving. The proof in the source reduces to an affine chart and then treats `X = Spec(B₀)` as *of finite presentation over* `B = Spec(A₀)` in order to apply Algebra, Lemma 02JO; nothing in (a) provides that. A counterexample to the statement as written: * `k = ℚ`, `B = Spec k[t]`, `B₀ = k[t][y_a : a ∈ k]/((t - a) y_a : a ∈ k)`, `X = Spec B₀`, so `X → B` is affine, hence quasi-compact and quasi-separated, and `F = 𝒪_X` is of finite presentation; * `T = Spec k(t)` is the directed limit of the affine schemes `T_g = Spec k[t]_g`, `g ≠ 0`; * `X_T = Spec k(t)` (every `y_a` dies once `t - a` is inverted), so the identity quotient `F_T → F_T` lies in `Q^{fp}(T)`; * at a stage `T_g`, a quotient `B₀ ⊗ k[t]_g → Q` flat over `k[t]_g` is torsion free, so it kills every `y_a`, and if it pulls back to the identity quotient over `k(t)` it is `B₀ ⊗ k[t]_g → k[t]_g`, whose kernel `(y_a : g(a) ≠ 0)` is not finitely generated: `Q` is not of finite presentation. So the identity quotient is in the image of no stage, and `colim Q^{fp}(T_g) → Q^{fp}(T)` is not surjective. Unqualified names below are in the namespace `AlgebraicGeometry.Space.QuotientSituation`. The formal counterexample is `not_forall_finitePresentationQuotientsFunctor_limitPreserving`, with algebraic core `AlgebraicGeometry.QuotientFunctorCounterexample.not_finitePresentation_quotient`. The source's argument does go through once `f` is also **locally of finite presentation**, which is the hypothesis added here: with `f` of finite presentation (Stacks 03XP (3): locally of finite presentation, quasi-compact and quasi-separated) and `F` of finite presentation, `Q^{fp}_{F/X/B}` is limit preserving. ## Main results * `finitePresentationQuotientsFunctor_limitPreserving_of_isLocallyOfFinitePresentation`: **Stacks 082Q**, corrected. ## Implementation notes The proof follows the source. The change of base to an affine stage `T₀` (Remark 08JW) 
<<<<< END library documentation on tag 082Q, from QuotientFunctorLimitPreservingUnconditional.lean, module docstring (excerpt) >>>>>

## Tag 08AN (spaces-cohomology-lemma-property-higher-rank-cohomological-variant)

<<<<< BEGIN Stacks text as printed, tag 08AN >>>>>
\begin{lemma}
\label{lemma-property-higher-rank-cohomological-variant}
Let $S$ be a scheme. Let $X$ be a Noetherian algebraic space over $S$.
Let $\mathcal{P}$ be a property of coherent sheaves on $X$. Assume
\begin{enumerate}
\item For any short exact sequence of coherent sheaves on $X$
if two out of three have property $\mathcal{P}$ so does the third.
\item If $\mathcal{P}$ holds  for $\mathcal{F}^{\oplus r}$ for
some $r \geq 1$, then it holds for $\mathcal{F}$.
\item For every reduced closed subspace $i : Z \to X$ with
$|Z|$ irreducible there exists a coherent sheaf $\mathcal{G}$ on $X$
whose scheme theoretic support is $Z$ such that $\mathcal{P}$ holds for
$\mathcal{G}$.
\end{enumerate}
Then property $\mathcal{P}$ holds for every coherent sheaf on $X$.
\end{lemma}
<<<<< END Stacks text as printed, tag 08AN >>>>>

<<<<< BEGIN opening of the section that contains tag 08AN >>>>>
\section{Devissage of coherent sheaves}
\label{section-devissage}

\noindent
This section is the analogue of
Cohomology of Schemes, Section \ref{coherent-section-devissage}.
<<<<< END opening of the section that contains tag 08AN >>>>>

<<<<< BEGIN library documentation on tag 08AN, from CoherentDevissageHigherRankNoetherian.lean, declaration docstring (excerpt) >>>>>
dule on `X`. ## Main definitions * `AlgebraicGeometry.Space.ClosedUnderCoherentDirectSumDescent`: hypothesis (2) of Stacks 08AN, that `P` descends from a direct sum of `r ≥ 1` copies of a coherent module to the module. ## Main results * `AlgebraicGeometry.Space.exists_mono_biproduct_idealPushforward_of_schemeTheoreticSupport_eq`: Stacks 07UQ with the direct sum taken outside the direct image: an injection `(i_*I)^{⊕r} ⟶ F` whose cokernel has support strictly smaller than that of `i_*I`. * `AlgebraicGeometry.Space.property_idealPushforward_of_property_of_lt_of_isNoetherian`: for `P` holding on zero modules and satisfying (1), (2) and (3), `P` holds for `i_*I` once it holds for every coherent module of strictly smaller support. * `AlgebraicGeometry.Space.forall_property_idealPushforward_of_isNoetherian`: for `P` holding on zero modules and satisfying (1), (2) and (3), `P` holds for every `i_*I`, which is hypothesis (2) of Stacks 07US. * `AlgebraicGeometry.Space.property_of_integralWitness_and_twoOutOfThree_of_isNoetherian`: the dévissage of Stacks 08AN for a property which holds on zero modules. * `AlgebraicGeometry.Space.forall_isZero_property_of_nonempty`: on an `X` with a point, (1) and (3) force `P` on every zero module. * `AlgebraicGeometry.Space.property_of_integralWitness_and_twoOutOfThree_of_nonempty`: Stacks 08AN for an `X` with a point, with no hypothesis on zero modules. * `AlgebraicGeometry.Space.property_of_isCoherent_of_integralWitness`: **Stacks 08AN**, with the errata's correction: `|X|` nonempty or `P` holding on zero modules. * `AlgebraicGeometry.Space.not_forall_false_of_isEmpty_points`: on an `X` with no points the property `fun _ => False` satisfies (1), (2) and (3) and fails on a coherent module. ## Implementation notes The source's statement does not ask the property to hold on zero modules, and it is false without that for an `X` with no points: there the property `fun _ => False` satisfies (1), (2) and (3), while the zero module is coherent and does not have it. For an `X` with a point, (1) and (3) already force `P` on every zero module, so the hypothesis `hzero` of the main statement only corrects the empty case. ## References * [Stacks Project, Tag 08AN](https://stacks.math.columbia.edu/tag/08AN) * [Stacks Project, Tag 07US](https://stacks.math.columbia.edu/tag/07US) * [Stacks Project, Tag 07UR](https://stacks.math.columbia.edu/tag/07UR) * [Stacks Project, Tag 07UQ](https://stacks.math.columbia.edu/tag/07UQ) * [Stacks Project, Tag 07UH](https://stacks.math.columbia.edu/tag/07UH) -/
<<<<< END library documentation on tag 08AN, from CoherentDevissageHigherRankNoetherian.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08AN, from CoherentDevissageHigherRankNoetherian.lean, module docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 08AN**, corrected as recorded in the errata. Let `X` be a Noetherian algebraic space over a scheme `S` and let `P` be a property of coherent `𝒪_X`-modules such that 1. for a short exact sequence of coherent modules, if two out of three terms have `P` then so does the third; 2. if `P` holds for the direct sum of `r ≥ 1` copies of a coherent module then it holds for that module; 3. for every reduced closed subspace `Z ⊆ X` with `|Z|` irreducible there is a coherent module on `X` whose scheme-theoretic support is `Z` and which has `P`. Then `P` holds for every coherent module on `X`, provided `|X|` is nonempty or `P` holds on zero modules (`h0`). The alternative `h0` is the correction: the source's statement fails on an algebraic space with no points (`AlgebraicGeometry.Space.not_forall_false_of_isEmpty_points`), and on such a space the zero module is the one coherent module, so `P` on zero modules is exactly what is missing there. On a space with a point `h0` holds by its first alternative and the statement is the source's. No result of another tag is carried: Stacks 07UR, the coherence of `i_*I` and Stacks 07UQ are theorems of the library, used through `AlgebraicGeometry.Space.property_of_integralWitness_and_twoOutOfThree_of_isNoetherian`, and on a space with a point `P` on zero modules follows from (1) and (3) by `AlgebraicGeometry.Space.forall_isZero_property_of_nonempty`. -/
<<<<< END library documentation on tag 08AN, from CoherentDevissageHigherRankNoetherian.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08AN, from CoherentDevissageHigherRankNoetherian.lean, module docstring (excerpt) >>>>>
/-- **The dévissage of Stacks 08AN for a property holding on zero modules.** Let `X` be a Noetherian algebraic space over a scheme `S` and let `P` be a property of coherent `𝒪_X`-modules, holding on zero modules, such that 1. for a short exact sequence of coherent modules, if two out of three terms have `P` then so does the third; 2. if `P` holds for the direct sum of `r ≥ 1` copies of a module, for some `r ≥ 1`, then it holds for that module; 3. for every reduced closed subspace `Z ⊆ X` with `|Z|` irreducible there is a coherent module on `X` whose scheme-theoretic support is `Z` and which has `P`. Then `P` holds for every coherent module on `X`. The hypothesis `hzero` is not in the source's list, and the source's statement is false without it when `X` has no points (`AlgebraicGeometry.Space.not_forall_false_of_isEmpty_points`); when `X` has a point it follows from (1) and (3), which is `AlgebraicGeometry.Space.property_of_integralWitness_and_twoOutOfThree_of_nonempty`. -/
<<<<< END library documentation on tag 08AN, from CoherentDevissageHigherRankNoetherian.lean, module docstring (excerpt) >>>>>

## Tag 08E5 (perfect-lemma-pseudo-coherent)

<<<<< BEGIN Stacks text as printed, tag 08E5 >>>>>
\begin{lemma}
\label{lemma-pseudo-coherent}
Let $X$ be a scheme. If $E$ is an $m$-pseudo-coherent
object of $D(\mathcal{O}_X)$, then $H^i(E)$ is a quasi-coherent
$\mathcal{O}_X$-module for $i > m$ and $H^m(E)$ is a quotient
of a quasi-coherent $\mathcal{O}_X$-module.
If $E$ is pseudo-coherent, then $E$ is an object of
$D_\QCoh(\mathcal{O}_X)$.
\end{lemma}
<<<<< END Stacks text as printed, tag 08E5 >>>>>

<<<<< BEGIN opening of the section that contains tag 08E5 >>>>>
\section{Pseudo-coherent and perfect complexes}
\label{section-spell-out}

\noindent
In this section we make the connection between the general
notions defined in
Cohomology, Sections \ref{cohomology-section-strictly-perfect},
\ref{cohomology-section-pseudo-coherent},
\ref{cohomology-section-tor}, and
\ref{cohomology-section-perfect}
and the corresponding notions for complexes of modules in
More on Algebra, Sections
\ref{more-algebra-section-pseudo-coherent},
\ref{more-algebra-section-tor}, and
\ref{more-algebra-section-perfect}.
<<<<< END opening of the section that contains tag 08E5 >>>>>

<<<<< BEGIN library documentation on tag 08E5, from QuasicoherentCohomology.lean, declaration docstring (excerpt) >>>>>
/-- Let `X` be a scheme and let `E` be an `m`-pseudo-coherent object of `D(𝒪_X)`. Then every point of `X` has an open neighbourhood `U` on which `H^m(E)` is a quotient of a quasi-coherent `𝒪_U`-module. **Stacks erratum.** The source states this clause globally — that `H^m(E)` is a quotient of a quasi-coherent module on all of `X` — and that is false; the corrected clause is the local one stated here. The counterexample is on `X = Spec k[x, y]`. With `L = V(x)`, `i : L → X` and `Q = i_* i^{-1}𝒪_X` the pushforward of the *ordinary* inverse image of `𝒪_X`, the function `g = x - y(y-1)` — the equation of the irreducible curve through `p0 = (0, 0)` and `p1 = (0, 1)` — is invertible on `Q` over `U ∩ V`, where `U = X ∖ {p0}` and `V = X ∖ {p1}`. Gluing `Q|_U` to `Q|_V` along `a = g b` gives an `𝒪_X`-module `F` that is locally cyclic, so `F[0]` is `0`-pseudo-coherent, yet every global section of `F` vanishes in the fibre at `p1` by the valuation along `g = 0`; as `X` is affine, no quasi-coherent module surjects onto `F`. Quasi-compactness and quasi-separatedness would not have rescued the global form: `Spec k[x, y]` has both. -/
<<<<< END library documentation on tag 08E5, from QuasicoherentCohomology.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08E5, from QuasicoherentCohomology.lean, declaration docstring (excerpt) >>>>>
/-- Let `X` be a scheme. If `E` is an `m`-pseudo-coherent object of `D(𝒪_X)`, then `H^i(E)` is a quasi-coherent `𝒪_X`-module for `i > m`, and every point of `X` has an open neighbourhood `U` on which `H^m(E)` is a quotient of a quasi-coherent `𝒪_U`-module. If `E` is pseudo-coherent, then `E` is an object of `D_QCoh(𝒪_X)`. The three clauses are `isQuasicoherent_homology_of_isPseudoCoherentFrom`, `exists_local_epi_homology_of_isPseudoCoherentFrom` and `isQuasicoherentDerived_of_isPseudoCoherent`. **Stacks erratum.** The source states the degree-`m` clause globally, that `H^m(E)` is a quotient of a quasi-coherent module on all of `X`; that is false (see the counterexample in the docstring of `exists_local_epi_homology_of_isPseudoCoherentFrom`), and the corrected clause is the local one stated here. -/
<<<<< END library documentation on tag 08E5, from QuasicoherentCohomology.lean, declaration docstring (excerpt) >>>>>

## Tag 08IE (perfect-lemma-base-change-RHom)

<<<<< BEGIN Stacks text as printed, tag 08IE >>>>>
\begin{lemma}
\label{lemma-base-change-RHom}
Let $f : X \to S$ be a quasi-compact and quasi-separated morphism of schemes.
Let $E$ be an object of $D(\mathcal{O}_X)$.
Let $\mathcal{G}^\bullet$ be a complex of
quasi-coherent $\mathcal{O}_X$-modules. If
\begin{enumerate}
\item $E$ is perfect, $\mathcal{G}^\bullet$ is a bounded above,
and $\mathcal{G}^n$ is flat over $S$, or
\item $E$ is pseudo-coherent, $\mathcal{G}^\bullet$ is bounded,
and $\mathcal{G}^n$ is flat over $S$,
\end{enumerate}
then formation of
$$
Rf_*R\SheafHom(E, \mathcal{G}^\bullet)
$$
commutes with arbitrary base change (see proof for precise statement).
\end{lemma}
<<<<< END Stacks text as printed, tag 08IE >>>>>

<<<<< BEGIN opening of the section that contains tag 08IE >>>>>
\section{Cohomology and base change, V}
\label{section-cohomology-base-change}

\noindent
In Section \ref{section-cohomology-and-base-change-perfect}
we saw a base change theorem holds when the morphisms are tor independent.
Even in the affine case there cannot be a base change theorem without such
a condition, see
More on Algebra, Section \ref{more-algebra-section-tor-independence}.
In this section we analyze when one can get a base change result
``one complex at a time''.

\medskip\noindent
To make this work, suppose we have a commutative diagram
$$
\xymatrix{
X' \ar[r]_{g'} \ar[d]_{f'} &
X \ar[d]^f \\
S' \ar[r]^g &
S
}
$$
of schemes (usually we will assume it is cartesian).
Let $K \in D_\QCoh(\mathcal{O}_X)$
and let $L(g')^*K \to K'$ be a map in $D_\QCoh(\mathcal{O}_{X'})$.
For a point $x' \in X'$ set $x = g'(x') \in X$,
$s' = f'(x') \in S'$ and $s = f(x) = g(s')$.
Then we can consider the maps
$$
K_x \otimes_{\mathcal{O}_{S, s}}^\mathbf{L} \mathcal{O}_{S', s'} \to
K_x \otimes_{\mathcal{O}_{X, x}}^\mathbf{L} \mathcal{O}_{X', x'} \to
K'_{x'}
$$
where the first arrow is More on Algebra,
Equation (\ref{more-algebra-equation-comparison-map})
and the second comes from
$(L(g')^*K)_{x'} =
K_x \otimes_{\mathcal{O}_{X, x}}^\mathbf{L} \mathcal{O}_{X', x'}$
and the given map $L(g')^*K \to K'$.
For each $i \in \mathbf{Z}$ we obtain a
$\mathcal{O}_{X, x} \otimes_{\mathcal{O}_{S, s}} \mathcal{O}_{S', s'}$-module
structure on
$H^i(K_x \otimes_{\mathcal{O}_{S, s}}^\mathbf{L} \mathcal{O}_{S', s'})$.
Putting everything together we obtain canonical maps
<<<<< END opening of the section that contains tag 08IE >>>>>

<<<<< BEGIN library documentation on tag 08IE, from SheafHomPseudoCoherentFiniteTorDimensionBaseChange.lean, declaration docstring (excerpt) >>>>>
/-! # Case (2) of Stacks 08IE, corrected: base change of finite Tor dimension Case (2) of [Stacks, Tag 08IE] asserts that for `f : X ⟶ S` quasi-compact and quasi-separated, a pseudo-coherent `E ∈ D(𝒪_X)` and a bounded complex `𝒢^•` of quasi-coherent `𝒪_X`-modules flat over `S`, the canonical map `Lg^*Rf_*R𝓗om(E, 𝒢^•) ⟶ Rf'_*R𝓗om(L(g')^*E, (g')^*𝒢^•)` is an isomorphism for every base change `g : S' ⟶ S`. As stated this is false (`errata.md`, entry **08IE(2)**; the counterexample over `ℤ/4` is `not_forall_isIso_sheafHomFlatBaseChangeMap_of_isPseudoCoherent`, in the namespace `Stacks.Examples.SheafHomCounterexample`). The correction recorded there adds the hypothesis that `g` have finite Tor dimension, and leaves case (1) unchanged. This module proves the corrected case (2), under the hypothesis on `g` read at the stalks: every local ring `𝒪_{S', s'}` has finite Tor dimension over `𝒪_{S, g(s')}`. That is implied by `g` having finite Tor dimension, and also by `g` having locally finite Tor dimension (Stacks 09U9: Tor amplitude is a stalkwise condition), so the statement below is the corrected case (2) and somewhat more. ## The proof It is the source's proof with the correction of the erratum: Stacks 0DJ9 reduces the claim to condition (1) of Stacks 0DJ8 for the comparison `L(g')^*R𝓗om(E, 𝒢^•) ⟶ R𝓗om(L(g')^*E, (g')^*𝒢^•)`, the stalk check of the proof of Stacks 0A1D gives that condition for `L(g')^*𝒢^• ⟶ (g')^*𝒢^•`, and the corrected Stacks 0DJA (3) carries it to the comparison for `R𝓗om`. The corrected 0DJA (3) is proved chart by chart: on a Cartesian affine-open chart `U' = U ×_V V'` the pseudo-coherent `E|_U` is approximated in each degree by a perfect complex (Stacks 08EQ), the comparison for that complex satisfies the condition by Stacks 0DJA (2), and the Tor amplitude of the stalks of `g` bounds the error (`AlgebraicGeometry.isIso_baseChangeCohomologyMap_baseChangeSheafHomComparison_of_approximation`). Stacks 0DJ9 is used in its chartwise form (`AlgebraicGeometry.isIso_derivedBaseChangeComp_of_chartwise`), and the comparison on a chart is identified with the pulled-back comparison by `Stacks.Coh
<<<<< END library documentation on tag 08IE, from SheafHomPseudoCoherentFiniteTorDimensionBaseChange.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08IE, from SheafHomPseudoCoherentFiniteTorDimensionBaseChange.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 08IE, case (2), corrected.** Let `f : X ⟶ S` be a quasi-compact and quasi-separated morphism of schemes, let `E` be a pseudo-coherent object of `D(𝒪_X)` and let `𝒢^•` be a bounded complex of quasi-coherent `𝒪_X`-modules whose terms are flat over `S`. For every cartesian square ``` X' --g'--> X | | f' f v v S' --g---> S ``` in which `g` has finite Tor dimension at the stalks — every local ring `𝒪_{S', s'}` has finite Tor dimension over `𝒪_{S, g(s')}`, the correction of case (2) recorded in `errata.md` (entry **08IE(2)**) — the canonical map `Lg^*Rf_*R𝓗om(E, 𝒢^•) ⟶ Rf'_*R𝓗om(L(g')^*E, (g')^*𝒢^•)` of `AlgebraicGeometry.sheafHomFlatBaseChangeMap`, with the **ordinary** pullback `(g')^*𝒢^•` on the right, is an isomorphism. Without the condition on `g` the statement is false: `not_forall_isIso_sheafHomFlatBaseChangeMap_of_isPseudoCoherent` in `Stacks.Examples.SheafHomCounterexample`. The condition on `g` is the stalkwise form of "`𝒪_{S'}` has finite Tor dimension over `g⁻¹𝒪_S`": it is implied by that condition, and also by its local version (Tor amplitude is a stalkwise condition, Stacks 09U9). -/
<<<<< END library documentation on tag 08IE, from SheafHomPseudoCoherentFiniteTorDimensionBaseChange.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08IE, from SheafHomPseudoCoherentFiniteTorDimensionBaseChange.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 08IE, case (2), corrected, with the condition on `g` on affine opens.** This is `isIso_sheafHomFlatBaseChangeMap_of_isPseudoCoherent_of_hasFiniteTorDimension` with the correction of `errata.md` (entry **08IE(2)**) read on affine opens as the erratum spells it out: for all affine opens `V ⊆ S` and `V' ⊆ g⁻¹(V)` the ring `𝒪_{S'}(V')` has finite Tor dimension over `𝒪_S(V)`. The hypotheses on `f`, `E` and `𝒢^•` are those of the source. -/
<<<<< END library documentation on tag 08IE, from SheafHomPseudoCoherentFiniteTorDimensionBaseChange.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08IE, from SheafHomPseudoCoherentCounterexample.lean, module docstring (excerpt) >>>>>
/-! # Case (2) of Stacks 08IE is false Case (2) of [Stacks, Tag 08IE] asserts that for a quasi-compact and quasi-separated `f : X ⟶ S`, a pseudo-coherent `E ∈ D(𝒪_X)` and a bounded complex `𝒢^•` of quasi-coherent `𝒪_X`-modules flat over `S`, the canonical map `Lg^*Rf_*R𝓗om(E, 𝒢^•) ⟶ Rf'_*R𝓗om(L(g')^*E, (g')^*𝒢^•)` (`AlgebraicGeometry.sheafHomFlatBaseChangeMap`) is an isomorphism for every cartesian square. This file proves that this fails for * `S = X = Spec ℤ/4`, `f = id`, * `E = (ℤ/2)~` (pseudo-coherent, resolved by `⋯ ⟶ ℤ/4 ⟶ ℤ/4 ⟶ ℤ/4`, but not perfect), * `𝒢^• = 𝒪_X` in degree zero (bounded, quasi-coherent, flat over `S`), * `g = g' : Spec ℤ/2 ⟶ Spec ℤ/4`, `X' = S' = Spec ℤ/2`, `f' = id`. The gap in the source is in the proof of [Stacks, Tag 0DJA] (3): `L(g')^*` of the Hom complex `𝓗om^•(P, 𝒢^•)` out of a bounded above complex `P` of finite free modules is computed term by term, but that Hom complex is a bounded *below* complex of `S`-flat modules, which need not be K-flat. The corrected statement (`errata.md`, entry **08IE(2)**), for `g` of finite Tor dimension, is `AlgebraicGeometry.isIso_sheafHomFlatBaseChangeMap_of_isPseudoCoherent_of_hasFiniteTorDimension`. ## Main results * `not_isIso_sheafHomFlatBaseChangeMap`: the map is not an isomorphism for the data above. * `not_forall_isIso_sheafHomFlatBaseChangeMap_of_isPseudoCoherent`: **case (2) of Stacks 08IE, negated**, at the source's hypotheses. ## References * [Stacks Project, Tag 08IE](https://stacks.math.columbia.edu/tag/08IE) * [Stacks Project, Tag 0DJA](https://stacks.math.columbia.edu/tag/0DJA) * [Stacks Project, Tag 0A6H](https://stacks.math.columbia.edu/tag/0A6H) -/
<<<<< END library documentation on tag 08IE, from SheafHomPseudoCoherentCounterexample.lean, module docstring (excerpt) >>>>>

## Tag 08K6 (quot-proposition-hom)

<<<<< BEGIN Stacks text as printed, tag 08K6 >>>>>
\begin{proposition}
\label{proposition-hom}
In Situation \ref{situation-hom} assume that
\begin{enumerate}
\item $f$ is of finite presentation, and
\item $\mathcal{G}$ is a finitely presented $\mathcal{O}_X$-module,
flat over $B$, with support proper over $B$.
\end{enumerate}
Then the functor $\mathit{Hom}(\mathcal{F}, \mathcal{G})$ is
an algebraic space affine over $B$. If $\mathcal{F}$
is of finite presentation, then $\mathit{Hom}(\mathcal{F}, \mathcal{G})$
is of finite presentation over $B$.
\end{proposition}
<<<<< END Stacks text as printed, tag 08K6 >>>>>

<<<<< BEGIN opening of the section that contains tag 08K6 >>>>>
\section{The Hom functor}
\label{section-hom}

\noindent
In this section we study the functor of homomorphisms defined below.
<<<<< END opening of the section that contains tag 08K6 >>>>>

<<<<< BEGIN library documentation on tag 08K6, from RelativeHomSpaceAffine.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 08K6.** In Situation 08JT let `f : X ⟶ B` be of finite presentation and let `G` be an `𝒪_X`-module of finite presentation, flat over `B`, with support proper over `B`. Then `Hom(F, G)` is an algebraic space affine over `B` for every quasi-coherent `F` étale-locally generated by fewer than `μ` sections, `μ` below the cutoff of the site; and if `F` is of finite presentation, then `Hom(F, G)` is an algebraic space affine and of finite presentation over `B`. The bound on `F` in the first assertion corrects the source (Stacks erratum): for an arbitrary quasi-coherent `F` the first assertion is false on every big fppf site, see `AlgebraicGeometry.Space.exists_homSituation_not_isAffineAlgebraicSpaceOverBase`. -/
<<<<< END library documentation on tag 08K6, from RelativeHomSpaceAffine.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08K6, from RelativeHomSpaceAffine.lean, module docstring (excerpt) >>>>>
/-! # The relative Hom space: Stacks 08K6 In Situation 08JT let `f : X ⟶ B` be of finite presentation and `G` a finitely presented `𝒪_X`-module, flat over `B`, with support proper over `B`. Stacks 08K6: `Hom(F, G)` is an algebraic space affine over `B`, and if `F` is of finite presentation it is of finite presentation over `B`. ## Main results * `HomSituation.isAffineAlgebraicSpaceOverBase_and_finitePresentation`: Stacks 08K6, both assertions, the first with the size bound on `F` below. * `HomSituation.isAffineFinitePresentationAlgebraicSpaceOverBase_of_isFinitePresentation`: the second assertion. * `HomSituation.isAffineAlgebraicSpaceOverBase_of_isFinitePresentation`: the first assertion, for `F` étale-locally generated by fewer sections than the cutoff of the site. As printed, for every quasi-coherent `F`, it is false on the size-bounded site. ## Implementation notes "Support proper over `B`" is `AlgebraicGeometry.Space.CoherentSituation.HasProperSupportOver`: `f` is locally of finite type and the support of `G`, a closed subset of `|X|`, is proper over `B` (Stacks 0CZD). The functor `Hom(F, G)` is the one of Stacks 08JT, `AlgebraicGeometry.Space.HomSituation.homFunctor`, formed with `AlgebraicGeometry.Space.modulePushforwardCoherence`: the pseudofunctoriality of the direct images (Stacks 03LU) that makes pullback of homomorphisms functorial in the test scheme. ## References * [Stacks Project, Tag 08K6](https://stacks.math.columbia.edu/tag/08K6) * [Stacks Project, Tag 08JY](https://stacks.math.columbia.edu/tag/08JY) * [Stacks Project, Tag 08JT](https://stacks.math.columbia.edu/tag/08JT) -/
<<<<< END library documentation on tag 08K6, from RelativeHomSpaceAffine.lean, module docstring (excerpt) >>>>>

## Tag 08RF (cotangent-theorem-quillen-spectral-sequence)

<<<<< BEGIN Stacks text as printed, tag 08RF >>>>>
\begin{theorem}[Quillen spectral sequence]
\label{theorem-quillen-spectral-sequence}
Let $A \to B$ be a surjective ring map. Consider the sheaf
$\Omega = \Omega_{\mathcal{O}/A} \otimes_\mathcal{O} \underline{B}$ of
$\underline{B}$-modules on $\mathcal{C}_{B/A}$, see
Section \ref{section-compute-L-pi-shriek}.
Then there is a spectral sequence with $E_1$-page
$$
E_1^{p, q} =
H_{- p - q}(\mathcal{C}_{B/A}, \text{Sym}^p_{\underline{B}}(\Omega))
\Rightarrow \text{Tor}^A_{- p - q}(B, B)
$$
with $d_r$ of bidegree $(r, -r + 1)$.
Moreover, $H_i(\mathcal{C}_{B/A}, \text{Sym}^k_{\underline{B}}(\Omega)) = 0$
for $i < k$.
\end{theorem}
<<<<< END Stacks text as printed, tag 08RF >>>>>

<<<<< BEGIN opening of the section that contains tag 08RF >>>>>
\section{A spectral sequence of Quillen}
\label{section-spectral-sequence}

\noindent
In this section we discuss a spectral sequence relating derived
tensor product to the cotangent complex.
<<<<< END opening of the section that contains tag 08RF >>>>>

<<<<< BEGIN library documentation on tag 08RF, from QuillenSpectralSequence.lean, module docstring (excerpt) >>>>>
rs of `colim` and nothing more; see the section `Where the rest of 08RG stands` of `StacksFrontier.Cotangent.SurjectionSiteConormal`, and `StacksFrontier.Cotangent.SurjectionSiteEdgeMaps` for the five term segment itself. The filtration datum and those two assertions do, however, share their two remaining inputs: `𝒦ⁿ/𝒦ⁿ⁺¹ ≅ Sym^n_{B̲}(Ω)` and the footnote vanishing `H_i(C_{B/A}, 𝒦ⁿ) = 0` for `i < n`. The `E₁`-page display does not need it. The display is the array of entries `E₁^{p,q} = H_{-p-q}(C_{B/A}, Sym^p_{B̲}(Ω))` -- Theorem 08RF's own identification of the first page -- and identifying every one of those entries is `pageOneDisplay_of_surjective` above, proved for a surjective `A → B` and nothing more. What the page adds over the array is the differentials and the abutment, and the remark's claim about the differentials, "with horizontal differential", is Theorem 08RF's own clause that `d_r` has bidegree `(r, -r + 1)`, at `r = 1`: it holds by definition of `CohomologicalSpectralSequence _ 1`, the type carried by `QuillenSpectralSequenceData.sequence`. Nor does the clause `H_k(C_{B/A}, Sym^k(Ω)) = ∧^k_B(I/I²)`: it is a consequence of Remark 08SG rather than of the spectral sequence, and 08SG holds over every commutative ring by Illusie's and Quillen's décalage, `LSym^k(M[1]) = (∧^k M)[k]` (`Stacks.ChaoticSite.nonempty_linearEquiv_leftDerivedColim_symmetricPowerDiagram`). 08SG's own route to it, through the sign-twisted `S_k`-coinvariants of `H_1(C, ℱ)^{⊗ k}`, is a proof erratum, refuted over `ℤ` by `Stacks.ChaoticSite.not_quillenSignedCoinvariants_int`; see `StacksFrontier.Cotangent.SurjectionSiteExteriorConormal`. Since the source spells both the display's diagonal and the five term sequence's middle term as `∧^i_B(I/I²)`, that clause feeds the display here and would feed the five term sequence. What the edge maps and the five term sequence do need is recorded in the section `Where the rest of 08RG stands` of `StacksFrontier.Cotangent.SurjectionSiteConormal`. Two earlier entries on that list have since been struck off: `H^{-2}(L_{B/A})` and `H^{-3}(L_{B/A})` are available for every `i` and every ring map from `CommAlgCat.leftDerivedColimPolynomialCotangentIso`, the remark computing neither of them; and no low-degree analysis of an abutting spectral sequence is required, since the long exact sequence of `colim`'s left derived functors supplies the maps and the exactness directly. `pageOneDisplay_of_surjective` is the one declaration here carrying a `@[stacks 08RG]` attribute, and it states the display clause whole under the remark's own hypotheses. No declaration here carries a `@[stacks 08RF]` attribute: the datum and the filtration are objects, and the results about a datum take it as an argument. The remark's other clauses that are proved outright live in `StacksFrontier.Cotangent.SurjectionSiteConormal`, `StacksFrontier.Cotangent.SurjectionSiteExteriorConormal` and `StacksFrontier.Cotangent.TorQuotientSelf`. ## References * [Stacks Project, Tag 08RF](https://stacks.math.columbia.edu/tag/08RF) * [Stacks Project, Tag 08RG](https://stacks.math.columbia.edu/tag/08RG) * [Stacks Project, Tag 08PF](https://stacks.math.columbia.edu/tag/08PF)
<<<<< END library documentation on tag 08RF, from QuillenSpectralSequence.lean, module docstring (excerpt) >>>>>

## Tag 08RG (cotangent-remark-elucidate-ss)

<<<<< BEGIN Stacks text as printed, tag 08RG >>>>>
\begin{remark}
\label{remark-elucidate-ss}
In the situation of Theorem \ref{theorem-quillen-spectral-sequence}
let $I = \Ker(A \to B)$. Then
$H^{-1}(L_{B/A}) = H_1(\mathcal{C}_{B/A}, \Omega) = I/I^2$, see
Lemma \ref{lemma-surjection}.
Hence $H_k(\mathcal{C}_{B/A}, \text{Sym}^k(\Omega)) = \wedge^k_B(I/I^2)$ by
Remark \ref{remark-first-homology-symmetric-power}. Thus the
$E_1$-page looks like
$$
\begin{matrix}
B \\
0 \\
0 & I/I^2 \\
0 & H^{-2}(L_{B/A}) \\
0 & H^{-3}(L_{B/A}) & \wedge^2(I/I^2) \\
0 & H^{-4}(L_{B/A}) & H_3(\mathcal{C}_{B/A}, \text{Sym}^2(\Omega)) \\
0 & H^{-5}(L_{B/A}) & H_4(\mathcal{C}_{B/A}, \text{Sym}^2(\Omega)) &
\wedge^3(I/I^2)
\end{matrix}
$$
with horizontal differential. Thus we obtain edge maps
$\text{Tor}_i^A(B, B) \to H^{-i}(L_{B/A})$, $i > 0$ and
$\wedge^i_B(I/I^2) \to \text{Tor}_i^A(B, B)$. Finally, we have
$\text{Tor}_1^A(B, B) = I/I^2$ and there is a
five term exact sequence
$$
\text{Tor}_3^A(B, B) \to H^{-3}(L_{B/A}) \to \wedge^2_B(I/I^2) \to
\text{Tor}_2^A(B, B) \to H^{-2}(L_{B/A}) \to 0
$$
of low degree terms.
\end{remark}
<<<<< END Stacks text as printed, tag 08RG >>>>>

<<<<< BEGIN opening of the section that contains tag 08RG >>>>>
\section{A spectral sequence of Quillen}
\label{section-spectral-sequence}

\noindent
In this section we discuss a spectral sequence relating derived
tensor product to the cotangent complex.
<<<<< END opening of the section that contains tag 08RG >>>>>

<<<<< BEGIN library documentation on tag 08RG, from QuillenSpectralSequence.lean, module docstring (excerpt) >>>>>
rs of `colim` and nothing more; see the section `Where the rest of 08RG stands` of `StacksFrontier.Cotangent.SurjectionSiteConormal`, and `StacksFrontier.Cotangent.SurjectionSiteEdgeMaps` for the five term segment itself. The filtration datum and those two assertions do, however, share their two remaining inputs: `𝒦ⁿ/𝒦ⁿ⁺¹ ≅ Sym^n_{B̲}(Ω)` and the footnote vanishing `H_i(C_{B/A}, 𝒦ⁿ) = 0` for `i < n`. The `E₁`-page display does not need it. The display is the array of entries `E₁^{p,q} = H_{-p-q}(C_{B/A}, Sym^p_{B̲}(Ω))` -- Theorem 08RF's own identification of the first page -- and identifying every one of those entries is `pageOneDisplay_of_surjective` above, proved for a surjective `A → B` and nothing more. What the page adds over the array is the differentials and the abutment, and the remark's claim about the differentials, "with horizontal differential", is Theorem 08RF's own clause that `d_r` has bidegree `(r, -r + 1)`, at `r = 1`: it holds by definition of `CohomologicalSpectralSequence _ 1`, the type carried by `QuillenSpectralSequenceData.sequence`. Nor does the clause `H_k(C_{B/A}, Sym^k(Ω)) = ∧^k_B(I/I²)`: it is a consequence of Remark 08SG rather than of the spectral sequence, and 08SG holds over every commutative ring by Illusie's and Quillen's décalage, `LSym^k(M[1]) = (∧^k M)[k]` (`Stacks.ChaoticSite.nonempty_linearEquiv_leftDerivedColim_symmetricPowerDiagram`). 08SG's own route to it, through the sign-twisted `S_k`-coinvariants of `H_1(C, ℱ)^{⊗ k}`, is a proof erratum, refuted over `ℤ` by `Stacks.ChaoticSite.not_quillenSignedCoinvariants_int`; see `StacksFrontier.Cotangent.SurjectionSiteExteriorConormal`. Since the source spells both the display's diagonal and the five term sequence's middle term as `∧^i_B(I/I²)`, that clause feeds the display here and would feed the five term sequence. What the edge maps and the five term sequence do need is recorded in the section `Where the rest of 08RG stands` of `StacksFrontier.Cotangent.SurjectionSiteConormal`. Two earlier entries on that list have since been struck off: `H^{-2}(L_{B/A})` and `H^{-3}(L_{B/A})` are available for every `i` and every ring map from `CommAlgCat.leftDerivedColimPolynomialCotangentIso`, the remark computing neither of them; and no low-degree analysis of an abutting spectral sequence is required, since the long exact sequence of `colim`'s left derived functors supplies the maps and the exactness directly. `pageOneDisplay_of_surjective` is the one declaration here carrying a `@[stacks 08RG]` attribute, and it states the display clause whole under the remark's own hypotheses. No declaration here carries a `@[stacks 08RF]` attribute: the datum and the filtration are objects, and the results about a datum take it as an argument. The remark's other clauses that are proved outright live in `StacksFrontier.Cotangent.SurjectionSiteConormal`, `StacksFrontier.Cotangent.SurjectionSiteExteriorConormal` and `StacksFrontier.Cotangent.TorQuotientSelf`. ## References * [Stacks Project, Tag 08RF](https://stacks.math.columbia.edu/tag/08RF) * [Stacks Project, Tag 08RG](https://stacks.math.columbia.edu/tag/08RG) * [Stacks Project, Tag 08PF](https://stacks.math.columbia.edu/tag/08PF)
<<<<< END library documentation on tag 08RG, from QuillenSpectralSequence.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08RG, from SurjectionSiteConormal.lean, module docstring (excerpt) >>>>>
fore isomorphisms of abelian groups, not of `B`-modules, and the tag attributes are labelled with that caveat. The `B`-module statement `H^{-1}(L_{B/A}) = I/I²` itself is unaffected: it is `CommAlgCat.cotangentComplex_homologyNegOneIso`, Tag 08RA. Tag 08RA produces the conormal module of the presentation `A → B`, `(CommAlgCat.surjectionExtension A B h).Cotangent`, whose underlying ideal lives in a universe-lifted copy of `A`. `CommAlgCat.surjectionConormalAddEquiv` moves it to `Ideal.Cotangent (RingHom.ker (algebraMap A B))`, which is `I/I²` for the remark's own `I` and is the same module in which `RingHom.torOneSelfIsoCotangent` states the remark's `Tor_1^A(B, B) = I/I²`. ### Where the rest of 08RG stands Five of the remark's clauses are in the library: * this one — also at linear coefficients, as `CommAlgCat.leftDerivedColimOneConormalLinearEquiv` in `StacksFrontier.Cotangent.SurjectionSiteExteriorConormal`; * `H_k(C_{B/A}, Sym^k(Ω)) = ∧^k_B(I/I²)`, `CommAlgCat.exteriorPower_conormal_leftDerivedColim_symmetricPower_of_surjective` in the same module, over an arbitrary commutative ring and with no hypothesis beyond surjectivity. That is Remark 08SG applied to `Ω`, and 08SG holds here as an identity over every commutative ring, `2` invertible or not: `Stacks.ChaoticSite.nonempty_linearEquiv_leftDerivedColim_symmetricPowerDiagram`, by Illusie's and Quillen's décalage. 08SG's own route to its identity, through the sign-twisted `S_k`-coinvariants of `H_1(C, ℱ)^{⊗ k}`, is a proof erratum: that step is refuted over `ℤ` by `Stacks.ChaoticSite.not_quillenSignedCoinvariants_int`, at the polynomial site of `ℤ[x] → ℤ` with `k = 2`, where both sides of the clause are `0` while the coinvariants are `ℤ/2`. The route taken avoids it; * the `E₁`-page display, `CommAlgCat.pageOneDisplay_of_surjective` in `StacksFrontier.Cotangent.QuillenSpectralSequence`: every entry of the displayed array `E₁^{p,q} = H_{-p-q}(C_{B/A}, Sym^p_{B̲}(Ω))` is identified, which is what the display says. The zeros strictly above the diagonal are the final clause of Theorem 08RF (`CommAlgCat.isZero_leftDerivedColim_symmetricPower_polynomialCotangent_of_surjective`); the column `p = 0` is `CommAlgCat.leftDerivedColimZeroSymmetricPowerPolynomialCotangentZeroIso` and `CommAlgCat.isZero_leftDerivedColimSucc_symmetricPower_polynomialCotangent_zero` in `StacksFrontier.Cotangent.SurjectionSiteZerothSymmetricPower` (08RF's vanishing is vacuous at `k = 0`, so that column needs its own argument); the column `p = 1` is Tag 08PU at linear coefficients (`CommAlgCat.leftDerivedColimPolynomialCotangentIso`) together with `Sym¹(Ω) = Ω`; and the diagonal `p = k` is the clause above; * `Tor_1^A(B, B) = I/I²`, `RingHom.torOneSelfIsoCotangent` in `StacksFrontier.Cotangent.TorQuotientSelf`; * the remark's **first** family of edge maps `Tor_i^A(B, B) → H^{-i}(L_{B/A})`, `i > 0`, `CommAlgCat.torToCotangentEdge` in `StacksFrontier.Cotangent.SurjectionSiteEdgeMaps`, which carries no hypothesis at all. Both of the remark's remaining assertions are now in the library too: its **second** family of edge maps `∧^i_B(I/I²) → Tor_i^A(B, B)` and the five term exact sequence `Tor_3^A(B, B) → H^{-3}(L_{B/A}) → ∧²_B(I/
<<<<< END library documentation on tag 08RG, from SurjectionSiteConormal.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08RG, from SurjectionSiteExteriorConormal.lean, module docstring (excerpt) >>>>>
 -)` is `L_i` of the colimit over the opposite of the small model of the footnote-restricted site, at linear coefficients, which is Tag 08PF's definition of the homology of a category and the form in which Remark 08SG is available (`Stacks.ChaoticSite.nonempty_linearEquiv_leftDerivedColim_symmetricPowerDiagram`). `Sym^k_{B̲}` is the sectionwise symmetric power, which is the sheaf symmetric power because the topology of `C_{B/A}` is chaotic. `I/I²` is `(CommAlgCat.surjectionExtension A B h).Cotangent`, the conormal module of the presentation of `B` by `A` itself; it is the `B`-module Tag 08RA produces for `H^{-1}(L_{B/A})`, and `CommAlgCat.surjectionConormalAddEquiv` identifies it with `Ideal.Cotangent (RingHom.ker (algebraMap A B))` as an additive group. ### The route taken, and the remark's own route Remark 08SG holds over every commutative ring, `2` invertible or not: `Stacks.ChaoticSite.nonempty_linearEquiv_leftDerivedColim_symmetricPowerDiagram` is that identity, proved by Illusie's and Quillen's décalage. What the deduction below needs of 08SG is exactly that identity, so the clause of 08RG comes out over every `B` and with no hypothesis beyond surjectivity. Remark 08SG's own route to its identity runs through an intermediate step whose verification the source omits — that `H_k(C, Sym^k_{B̲}(ℱ))` is the `S_k`-coinvariants of `H_1(C, ℱ)^{⊗ k}` for the permutation action multiplied by the sign character, `Stacks.ChaoticSite.QuillenSignedCoinvariants`. That step is a proof erratum: it is refuted over `ℤ` by `Stacks.ChaoticSite.not_quillenSignedCoinvariants_int`. The route below avoids it. ### Where the erratum shows up inside 08RG's own instance The witness refuting the coinvariants step is the very instance `ℱ = Ω` that Remark 08RG uses. Take `A = ℤ[x]` and `B = ℤ = A/(x)`, so `I = (x)` and `I/I² ≅ ℤ` is free of rank one (`Ideal.cotangentIntEquivKerEvalZero`), and take `k = 2`. Then `∧²_ℤ(I/I²) = 0`, so the clause below gives `H_2(C_{B/A}, Sym²(Ω)) = 0`, while the sign-twisted `S_2`-coinvariants of `H_1(C_{B/A}, Ω)^{⊗ 2} = ℤ^{⊗ 2}` are `ℤ/2`, the class of `1 ⊗ 1` being detected by `Stacks.SignedTensorPower.mk_tprod_one_ne_zero`. Both sides of the clause agree at `0` and it is the coinvariants description that breaks. The structural reason is that `S_k`-coinvariants is not exact, so the derived symmetric power is not the coinvariants of the derived tensor power: the correct identification is the décalage `LSym^k(M[1]) = (∧^k M)[k]`, from which the naive coinvariants of `H^{-1}(⋯)^{⊗ k}` differ by the higher homology of `S_k`, which at `k = 2` is the `2`-torsion above. ## References * [Stacks Project, Tag 08RG](https://stacks.math.columbia.edu/tag/08RG) * [Stacks Project, Tag 08SG](https://stacks.math.columbia.edu/tag/08SG) * [Stacks Project, Tag 08RA](https://stacks.math.columbia.edu/tag/08RA) -/
<<<<< END library documentation on tag 08RG, from SurjectionSiteExteriorConormal.lean, module docstring (excerpt) >>>>>

## Tag 08SG (cotangent-remark-first-homology-symmetric-power)

<<<<< BEGIN Stacks text as printed, tag 08SG >>>>>
\begin{remark}
\label{remark-first-homology-symmetric-power}
In the situation of Lemma \ref{lemma-vanishing-symmetric-powers}
one can show that
$H_k(\mathcal{C}, \text{Sym}^k(\mathcal{F})) =
\wedge^k_B(H_1(\mathcal{C}, \mathcal{F}))$.
Namely, it can be deduced from the proof that
$H_k(\mathcal{C}, \text{Sym}^k(\mathcal{F}))$ is the $S_k$-coinvariants
of
$$
H^{-k}(L\pi_!(\mathcal{F}) \otimes_B^\mathbf{L}
L\pi_!(\mathcal{F}) \otimes_B^\mathbf{L}
\ldots \otimes_B^\mathbf{L} L\pi_!(\mathcal{F})) =
H_1(\mathcal{C}, \mathcal{F})^{\otimes k}
$$
Thus our claim is that this action is given by the usual action
of $S_k$ on the tensor product multiplied by the sign character.
To prove this one has to work through the sign conventions
in the definition of the total complex associated to a
multi-complex. We omit the verification.
\end{remark}
<<<<< END Stacks text as printed, tag 08SG >>>>>

<<<<< BEGIN opening of the section that contains tag 08SG >>>>>
\section{A spectral sequence of Quillen}
\label{section-spectral-sequence}

\noindent
In this section we discuss a spectral sequence relating derived
tensor product to the cotangent complex.
<<<<< END opening of the section that contains tag 08SG >>>>>

<<<<< BEGIN library documentation on tag 08SG, from SymmetricPowerDecalage.lean, module docstring (excerpt) >>>>>
/-! # The homology of a symmetric power is an exterior power Let `C` be a small category with the chaotic topology, `B` a commutative ring and `F` a flat `B̲`-module on `C` — a diagram `F : Cᵒᵖ ⥤ ModuleCat B`, every presheaf being a sheaf for the chaotic topology — with `H_0(C, F) = 0`, and let `U_•` be a point resolution as in Tag 08Q9. Remark 08SG asserts `H_k(C, Sym^k_{B̲}(F)) = ∧^k_B(H_1(C, F))`, and this file proves it over an arbitrary commutative ring `B`. ## Main results * `Stacks.ChaoticSite.nonempty_linearEquiv_leftDerivedColim_symmetricPowerDiagram`: the identity above. ## Implementation notes The route is décalage, not the remark's own argument. The remark deduces the identity from the statement that `H_k(C, Sym^k_{B̲}(F))` is the `S_k`-coinvariants of `H_1(C, F)^{⊗ k}` for the permutation action multiplied by the sign character. That intermediate step is a *proof* erratum: it is false for the coefficient ring `ℤ`, which is the theorem `Stacks.ChaoticSite.not_quillenSignedCoinvariants_int` of `StacksFrontier.Cotangent.QuillenSignedCoinvariantsErratum`, refuted at the polynomial site of the surjection `ℤ[x] → ℤ`, `x ↦ 0`, with `k = 2`: there the sign-twisted coinvariants of `ℤ^{⊗ 2}` are nonzero, `Stacks.SignedTensorPower.mk_tprod_one_ne_zero`, while `∧²_ℤ ℤ = 0`. The identity itself holds over every `B`, and the proof used here is Illusie's and Quillen's décalage, carried out by hand at the level of simplicial modules. Concretely, by the module half of Tag 08Q9 the homology `H_l(C, -)` is the homology of the Moore complex of the evaluation on `U_•`, so everything reduces to a statement about the simplicial `B`-module `Y = F(U_•)`: degreewise flat, with `H_0(Y) = 0`. Let `D` be its reduced décalage. Then `D` is degreewise flat and simplicially null-homotopic, and `D → Y` is degreewise surjective because `H_0(Y) = 0`; let `W` be its kernel, so that `H_0(W) = H_1(Y)`. The relative Koszul complex of `W ⊆ D`, `0 → ∧^k W → ∧^{k-1}W ⊗ Sym^1 D → ⋯ → ∧^1 W ⊗ Sym^{k-1}D → ∧^0 W ⊗ Sym^k D → Sym^k Y → 0`, is exact because `D/W = Y` is flat, and every term but the two ends carries a factor `Sym^q D` with `q ≥ 1`, which inherits the null homotopy of `D` and therefore has acyclic Moore complex. Dimension shifting `k` times along that resolution gives `H_k(Sym^k Y) = H_0(∧^k W) = ∧^k(H_0 W) = ∧^k(H_1(Y))`, which is the remark. The core of the argument is `Stacks.ChaoticSite.nonempty_linearEquiv_homology_symPow`. ## References * [Stacks Project, Tag 08SG](https://stacks.math.columbia.edu/tag/08SG) * [Stacks Project, Tag 08RD](https://stacks.math.col
<<<<< END library documentation on tag 08SG, from SymmetricPowerDecalage.lean, module docstring (excerpt) >>>>>

## Tag 09CE (cotangent-definition-biderivation)

<<<<< BEGIN Stacks text as printed, tag 09CE >>>>>
\begin{definition}
\label{definition-biderivation}
Let $A \to B$ be a ring map. Let $M$ be a $(B, B)$-bimodule
over $A$. An {\it $A$-biderivation} is an $A$-linear map $\lambda : B \to M$
such that $\lambda(xy) = x\lambda(y) + \lambda(x)y$.
\end{definition}
<<<<< END Stacks text as printed, tag 09CE >>>>>

<<<<< BEGIN opening of the section that contains tag 09CE >>>>>
\section{Comparison with Lichtenbaum-Schlessinger}
\label{section-compare-higher}

\noindent
Let $A \to B$ be a ring map. In \cite{Lichtenbaum-Schlessinger}
there is a fairly explicit determination of $\tau_{\geq -2}L_{B/A}$
which is often used in calculations of versal deformation spaces of
singularities. The construction follows.
Choose a polynomial algebra $P$ over $A$
and a surjection $P \to B$ with kernel $I$. Choose generators
$f_t$, $t \in T$ for $I$ which induces a surjection
$F = \bigoplus_{t \in T} P \to I$ with $F$ a free $P$-module.
Let $Rel \subset F$ be the kernel of $F \to I$, in other words
$Rel$ is the set of relations among the $f_t$. Let $TrivRel \subset Rel$
be the submodule of trivial relations, i.e., the submodule of $Rel$
generated by the elements $(\ldots, f_{t'}, 0, \ldots, 0, -f_t, 0, \ldots)$.
Consider the complex of $B$-modules
<<<<< END opening of the section that contains tag 09CE >>>>>

<<<<< BEGIN library documentation on tag 09CE, from Biderivation.lean, module docstring (excerpt) >>>>>
ty of the polynomial variables forces on a family of prescribed values. ## Main results * `Biderivation.leibniz`: the defining Leibniz rule. * `Biderivation.ext_mvPolynomial`: a biderivation of a polynomial algebra is determined by its values on the variables. * `Biderivation.existsUnique_mvPolynomial`: the existence and uniqueness of a biderivation of `A[S]` with prescribed compatible values on the variables. * `Biderivation.existsUnique_mvPolynomial_iff`: compatibility is also necessary. ## Implementation notes The right `B`-action is represented in Mathlib as a left action of `Bᵐᵒᵖ`. The two `IsScalarTower` assumptions say that both `B`-actions extend the given `A`-module structure, while `SMulCommClass` says that they commute. The definition is stated for semirings and additive commutative monoids, since additive inverses play no role; the rings of the source are a specialization. The source states the existence and uniqueness of a biderivation of `A[S]` with arbitrary prescribed values on the variables. For a bimodule whose two actions differ that is **false**: commutativity of the variables forces the equations of `Biderivation.IsCompatibleOnVars` on the values, and `Biderivation.existsUnique_mvPolynomial_iff` shows they are exactly the obstruction. `Biderivation.existsUnique_mvPolynomial_of_op_smul_eq` recovers the source's unrestricted assertion when the two actions agree, which is the case in which the source applies it. The falsity of the existence half is a Stacks erratum, and the refutation is machine-checked in `StacksFrontier.Cotangent.BiderivationErratum`: the counterexample takes `P = k[x, y]` acting on `M = k` by evaluation at `(1, 0)` on the left and at `(0, 0)` on the right, with prescribed values `m x = 0` and `m y = 1`, for which the Leibniz rule forces `D (x * y) = 1` and `D (y * x) = 0` although `x * y = y * x`. The theorem is `Biderivation.not_exists_biderivation_erratum`; the negation of the source's assertion read as a statement about all prescribed values is `Biderivation.not_forall_existsUnique_mvPolynomial_erratumModule`. Everything in the present file is the corrected statement, which that counterexample does not touch. The biderivation is built by prescribing its value on a word `s₁ ⋯ sₙ` in the variables by iterating the Leibniz rule, checking that the value is invariant under permuting the word — this is where compatibility enters, through the transposition case — and then reading a monomial as the word given by its exponents. ## References * [Stacks Project, Tag 09CE](https://stacks.math.columbia.edu/tag/09CE) * [Stacks Project, Tag 09CF](https://stacks.math.columbia.edu/tag/09CF) -/
<<<<< END library documentation on tag 09CE, from Biderivation.lean, module docstring (excerpt) >>>>>

## Tag 09CF (cotangent-lemma-polynomial-ring-unique)

<<<<< BEGIN Stacks text as printed, tag 09CF >>>>>
\begin{lemma}
\label{lemma-polynomial-ring-unique}
Let $P = A[S]$ be a polynomial ring over $A$. Let $M$ be a $(P, P)$-bimodule
over $A$. Given $m_s \in M$ for $s \in S$, there exists a unique
$A$-biderivation $\lambda : P \to M$ mapping $s$ to $m_s$ for $s \in S$.
\end{lemma}
<<<<< END Stacks text as printed, tag 09CF >>>>>

<<<<< BEGIN opening of the section that contains tag 09CF >>>>>
\section{Comparison with Lichtenbaum-Schlessinger}
\label{section-compare-higher}

\noindent
Let $A \to B$ be a ring map. In \cite{Lichtenbaum-Schlessinger}
there is a fairly explicit determination of $\tau_{\geq -2}L_{B/A}$
which is often used in calculations of versal deformation spaces of
singularities. The construction follows.
Choose a polynomial algebra $P$ over $A$
and a surjection $P \to B$ with kernel $I$. Choose generators
$f_t$, $t \in T$ for $I$ which induces a surjection
$F = \bigoplus_{t \in T} P \to I$ with $F$ a free $P$-module.
Let $Rel \subset F$ be the kernel of $F \to I$, in other words
$Rel$ is the set of relations among the $f_t$. Let $TrivRel \subset Rel$
be the submodule of trivial relations, i.e., the submodule of $Rel$
generated by the elements $(\ldots, f_{t'}, 0, \ldots, 0, -f_t, 0, \ldots)$.
Consider the complex of $B$-modules
<<<<< END opening of the section that contains tag 09CF >>>>>

<<<<< BEGIN library documentation on tag 09CF, from Biderivation.lean, declaration docstring (excerpt) >>>>>
ty of the polynomial variables forces on a family of prescribed values. ## Main results * `Biderivation.leibniz`: the defining Leibniz rule. * `Biderivation.ext_mvPolynomial`: a biderivation of a polynomial algebra is determined by its values on the variables. * `Biderivation.existsUnique_mvPolynomial`: the existence and uniqueness of a biderivation of `A[S]` with prescribed compatible values on the variables. * `Biderivation.existsUnique_mvPolynomial_iff`: compatibility is also necessary. ## Implementation notes The right `B`-action is represented in Mathlib as a left action of `Bᵐᵒᵖ`. The two `IsScalarTower` assumptions say that both `B`-actions extend the given `A`-module structure, while `SMulCommClass` says that they commute. The definition is stated for semirings and additive commutative monoids, since additive inverses play no role; the rings of the source are a specialization. The source states the existence and uniqueness of a biderivation of `A[S]` with arbitrary prescribed values on the variables. For a bimodule whose two actions differ that is **false**: commutativity of the variables forces the equations of `Biderivation.IsCompatibleOnVars` on the values, and `Biderivation.existsUnique_mvPolynomial_iff` shows they are exactly the obstruction. `Biderivation.existsUnique_mvPolynomial_of_op_smul_eq` recovers the source's unrestricted assertion when the two actions agree, which is the case in which the source applies it. The falsity of the existence half is a Stacks erratum, and the refutation is machine-checked in `StacksFrontier.Cotangent.BiderivationErratum`: the counterexample takes `P = k[x, y]` acting on `M = k` by evaluation at `(1, 0)` on the left and at `(0, 0)` on the right, with prescribed values `m x = 0` and `m y = 1`, for which the Leibniz rule forces `D (x * y) = 1` and `D (y * x) = 0` although `x * y = y * x`. The theorem is `Biderivation.not_exists_biderivation_erratum`; the negation of the source's assertion read as a statement about all prescribed values is `Biderivation.not_forall_existsUnique_mvPolynomial_erratumModule`. Everything in the present file is the corrected statement, which that counterexample does not touch. The biderivation is built by prescribing its value on a word `s₁ ⋯ sₙ` in the variables by iterating the Leibniz rule, checking that the value is invariant under permuting the word — this is where compatibility enters, through the transposition case — and then reading a monomial as the word given by its exponents. ## References * [Stacks Project, Tag 09CE](https://stacks.math.columbia.edu/tag/09CE) * [Stacks Project, Tag 09CF](https://stacks.math.columbia.edu/tag/09CF) -/
<<<<< END library documentation on tag 09CF, from Biderivation.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09CF, from Biderivation.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 09CF.** Let `P = A[S]` be a polynomial ring over `A` and let `M` be a `(P, P)` bimodule over `A`. Given `m s ∈ M` for `s ∈ S` satisfying the compatibility equations that commutativity of the variables forces, there is a unique `A`-biderivation `P → M` sending `X s` to `m s`. This is the corrected form of the tag. The source prescribes the values `m s` with no condition at all, and the existence half of that unrestricted claim is false: it is a Stacks erratum, refuted by `Biderivation.not_exists_biderivation_erratum` in `StacksFrontier.Cotangent.BiderivationErratum`, which exhibits `k[x, y]` acting on `k` by evaluation at `(1, 0)` on the left and at `(0, 0)` on the right and prescribed values `0` and `1` admitting no biderivation. Uniqueness is unaffected, and by `Biderivation.existsUnique_mvPolynomial_iff` the compatibility hypothesis below is not merely sufficient but exactly the obstruction. -/
<<<<< END library documentation on tag 09CF, from Biderivation.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09CF, from Biderivation.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 09CF.** The equations that commutativity of the polynomial variables forces on the values of a biderivation of `A[S]`: the Leibniz rule applied to the two readings of `X s * X t = X t * X s`. For a bimodule whose two actions agree they hold automatically. The source imposes no such condition; that omission is a Stacks erratum, and these equations really can fail, as `Biderivation.not_isCompatibleOnVars_erratumValues` shows for the counterexample of `StacksFrontier.Cotangent.BiderivationErratum`. -/
<<<<< END library documentation on tag 09CF, from Biderivation.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09CF, from Biderivation.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 09CF**, in the case the source applies it: when the two actions of the polynomial ring on `M` agree, the compatibility equations hold for every family of prescribed values, and the source's unrestricted assertion is recovered. This hypothesis cannot be dropped: stated for an arbitrary bimodule the source's assertion is a Stacks erratum, refuted by `Biderivation.not_forall_existsUnique_mvPolynomial_erratumModule` in `StacksFrontier.Cotangent.BiderivationErratum`, whose bimodule is a copy of `k` carrying the two different actions evaluation at `(1, 0)` and evaluation at `(0, 0)`. -/
<<<<< END library documentation on tag 09CF, from Biderivation.lean, declaration docstring (excerpt) >>>>>

## Tag 09EQ (more-algebra-lemma-formally-smooth-goes-up)

<<<<< BEGIN Stacks text as printed, tag 09EQ >>>>>
\begin{lemma}
\label{lemma-formally-smooth-goes-up}
Let $A \to B$ be an extension of discrete valuation rings with fraction fields
$K \subset L$. Assume that $A \to B$ is formally smooth in the
$\mathfrak m_B$-adic topology. Then for any finite extension $K_1/K$
we have $L_1 = L \otimes_K K_1$, $B_1 = B \otimes_A A_1$, and each extension
$(A_1)_{\mathfrak m_i} \subset (B_1)_{\mathfrak m_{ij}}$ (see
Remark \ref{remark-construction}) is formally smooth in the
$\mathfrak m_{ij}$-adic topology.
\end{lemma}
<<<<< END Stacks text as printed, tag 09EQ >>>>>

<<<<< BEGIN opening of the section that contains tag 09EQ >>>>>
\section{Abhyankar's lemma and tame ramification}
\label{section-abhyankar-tame}

\noindent
In this section we prove what we think is the most general version of
Abhyankar's lemma for discrete valuation rings. After doing so, we apply
this to prove some results about tamely ramified extensions of the
fraction field of a discrete valuation ring.
<<<<< END opening of the section that contains tag 09EQ >>>>>

<<<<< BEGIN library documentation on tag 09EQ, from FiniteFractionFieldExtensionCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **The equalities of Tag 09EQ fail as printed.** There are an extension `A → B` of discrete valuation rings, formally smooth for the `𝔪_B`-adic topology, and a finite extension `K₁ / K` of the fraction field of `A`, such that neither `L ⊗_K K₁` nor `B ⊗_A A₁` is reduced, where `L` is the fraction field of `B` and `A₁` the integral closure of `A` in `K₁`. Since `L₁ = (L ⊗_K K₁)_red` and its subring `B₁` are reduced, neither `L₁ = L ⊗_K K₁` nor `B₁ = B ⊗_A A₁` holds. The witness is `A → A^` for the characteristic-two discrete valuation ring of Tag 00PB, with `K₁ = K(√a)` for an `a ∈ A` that is a square in `A^` but not in `K`. -/
<<<<< END library documentation on tag 09EQ, from FiniteFractionFieldExtensionCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09EQ, from FiniteFractionFieldExtension.lean, module docstring (excerpt) >>>>>
/-! # Formal smoothness after a finite fraction-field extension If `A → B` is formally smooth for the maximal-ideal-adic topology, then after a finite extension `K₁ / K` the integral closure `B₁` of `B` in the reduced compositum is the reduced tensor product `(B ⊗_A A₁)_red`, and every extension of discrete valuation rings obtained by localizing at a maximal ideal of `B₁` is again formally smooth. ## Main results * `IsDiscreteValuationRing.formallySmooth_localizations_after_finite_fraction_field_extension`: after a finite fraction-field extension the integral closure is the reduced tensor product and all the induced local extensions are formally smooth. ## Implementation notes The equalities of the sources are represented by algebra equivalences together with the compatibility equations that pin down both canonical maps, so that applications do not have to rebuild the comparison data separately. The result is the corrected form of Tag 09EQ. The printed equalities `L₁ = L ⊗_K K₁` and `B₁ = B ⊗_A A₁` are false in general: `FiniteFractionFieldExtensionCounterexample` of `StacksFrontier.RingTheory.DiscreteValuationRing.Abhyankar` gives `A → A^` for the non-excellent discrete valuation ring of Tag 00PB and a purely inseparable `K₁ / K` of degree two, for which neither `L ⊗_K K₁` nor `B ⊗_A A₁` is reduced (see `errata.md`). Since `L₁` and `B₁` are reduced, each equality forces `L ⊗_K K₁` to be reduced, and conversely both equalities hold when it is; so the reducedness of `L ⊗_K K₁` is exactly what they need. The rest of the source statement, formal smoothness of every local extension `(A₁)_{𝔪_i} → (B₁)_{𝔪_ij}`, and the identification `B₁ = (B ⊗_A A₁)_red`, hold for every finite `K₁ / K`. ## References * [The Stacks Project, Tag 09EQ](https://stacks.math.columbia.edu/tag/09EQ) -/
<<<<< END library documentation on tag 09EQ, from FiniteFractionFieldExtension.lean, module docstring (excerpt) >>>>>

## Tag 09R5 (examples-lemma-no-good-representatif-compact-object)

<<<<< BEGIN Stacks text as printed, tag 09R5 >>>>>
\begin{lemma}
\label{lemma-no-good-representatif-compact-object}
There exists a differential graded algebra $(A, \text{d})$ and
a compact object $E$ of $D(A, \text{d})$ such that $E$ cannot
be represented by a finite and graded projective differential
graded $A$-module.
\end{lemma}
<<<<< END Stacks text as printed, tag 09R5 >>>>>

<<<<< BEGIN opening of the section that contains tag 09R5 >>>>>
\section{An interesting compact object}
\label{section-interesting-compact}


\noindent
Let $R$ be a ring. Let $(A, \text{d})$ be a differential graded $R$-algebra.
If $A = R$, then we know that every compact object of $D(A, \text{d}) = D(R)$
is represented by a finite complex of finite projective modules. In other
words, compact objects are perfect, see
More on Algebra, Proposition \ref{more-algebra-proposition-perfect-is-compact}.
The analogue in the language of differential graded modules would
be the question: ``Is every compact object of $D(A, \text{d})$ represented
by a differential graded $A$-module $P$ which is finite and
graded projective?''

\medskip\noindent
For general differential graded algebras, this is not true. Namely,
let $k$ be a field of characteristic $2$
(so we don't have to worry about signs).
Let $A = k[x, y]/(y^2)$
with
\begin{enumerate}
\item $x$ of degree $0$
\item $y$ of degree $-1$,
\item $\text{d}(x) = 0$, and
\item $\text{d}(y) = x^2 + x$.
\end{enumerate}
Then $x : A \to A$ is a projector in $K(A, \text{d})$.
Hence we see that
$$
A = \Ker(x) \oplus \Im(1 - x)
$$
in $K(A, \text{d})$, see
Differential Graded Algebra, Lemma \ref{dga-lemma-homotopy-direct-sums} and
Derived Categories, Lemma
\ref{derived-lemma-projectors-have-images-triangulated}.
It is clear that $A$ is a compact object of $D(A, \text{d})$.
Then $\Ker(x)$ is a compact object of $D(A, \text{d})$
as follows from
Derived Categories, Lemma \ref{derived-lemma-compact-objects-subcategory}.

\medskip\noindent
Next, suppose that $M$ is a differential graded (right) $A$-module
representing $\Ker(x)$ and suppose that $M$ is finite and
projective as a graded $A$-module. Because every finite graded projective
module over $k[x, y]/(y^2)$ is graded free, we see that $M$ is
finite free as a graded $k[x, y]/(y^2)$-module (i.e., when we forget
the differential). We set $N = M/M(x^2 + x)$.
Consider the exact sequence
$$
0 \to M \xrightarrow{x^2 + x} M \to N \to 0
$$
Since $x^2 + x$ is of de
<<<<< END opening of the section that contains tag 09R5 >>>>>

<<<<< BEGIN library documentation on tag 09R5, from CompactObjectNoFiniteProjectiveModel.lean, module docstring (excerpt) >>>>>
 k` — gives a finite free `k × k`-module, whose dimension over `k` is even. That reduction does not change homology, because the kernel of the reduction is acyclic, and the homology of the total differential of `P` is its degree-zero cohomology, since `P` represents `E` and `E` has cohomology only in degree zero. So the dimension of `H⁰(P)` would be even, whereas `H⁰(E) = k` is one-dimensional. ## A mistake in the Stacks Project, pending review The second half of this file is **not** a formalization of a tag. It is the machine-checked refutation of the implication (1) ⟹ (2) of [Stacks, Tag 09RB], read literally. That implication is **a mistake in the Stacks Project, pending review**: it is **contradicted by the source's own [Stacks, Tag 09R5]**, whose compact object over the bounded algebra of §09R4 has no finite graded-projective representative at all. No step of the refutation is left on paper. What the source's proof does establish is proved in `StacksFrontier/Algebra/DifferentialGraded/Module/CompactFiniteFree.lean`, where the tag is registered on the corrected equivalence `DifferentialGradedModule.isCompactObject_tfae_exists_retract`: `DifferentialGradedModule.exists_retract_isFiniteFreeAsGradedModule_of_isCompactObject` says that a compact object is a **direct summand** in `D(A, d)` of the image of a module which is **finite free** as a graded module and satisfies `Hom_{K(A, d)} = Hom_{D(A, d)}`, with no boundedness hypothesis. The example below is consistent with that corrected form — its `E = Ker(x)` is a direct summand of the regular module, which is finite free — and refutes only the literal reading, with "represented by" in place of "direct summand" and "finite projective" in place of "finite free". The converse implication (2) ⟹ (1) is true and is proved in `StacksFrontier/Algebra/DifferentialGraded/Module/CompactFiniteProjective.lean`. The source's own reasoning is followed. §09R4 says "it is clear that `A` is a compact object of `D(A, d)`", which is `DifferentialGradedModule.isCompactObject_q_regularModule_arbitraryUniverse`; it exhibits `A = Ker(x) ⊕ Im(1 - x)` in `K(A, d)` and concludes "`Ker(x)` is a compact object as follows from [Stacks, Tag 09QH]", which is `DifferentialGradedModule.isCompactObject_of_retract_q_regularModule`; and the algebra above is concentrated in degrees `0` and `-1` (`Stacks.Examples.charTwoDualNumberDGAlgebra_grading_eq_bot`), so it satisfies Tag 09RB's hypothesis "`Aⁿ = 0` for `|n| ≫ 0`" with `c = 2`. Tag 09RB's (1) ⟹ (2), applied to that bounded algebra and that compact object, contradicts Tag 09R5. Two readings of the literal implication are refuted, with the same witness. * `Stacks.Examples.not_forall_exists_finite_gradedProjective_of_isCompactObject` is (1) ⟹ (2) itself, with hypothesis (1) read as `IsCompactObject.{w}` for a universe `w` that is a parameter of the theorem. `IsCompactObject.{w}` tests the canonical map `⨁ᵢ Hom(E, Fᵢ) → Hom(E, ∐ᵢ Fᵢ)` on families indexed by `I : Type w`, whereas the source quantifies over arbitrary index sets; since `w` is arbitrary, the implication is refuted at *every* reading of that quantifier, and the witness is compact at all of them at once. * `Stacks.Exam
<<<<< END library documentation on tag 09R5, from CompactObjectNoFiniteProjectiveModel.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09R5, from CompactObjectNoFiniteProjectiveModel.lean, module docstring (excerpt) >>>>>
/-- **A bounded differential graded algebra carrying a retract of its own regular module that is not representable by a finite graded-projective differential graded module.** *This is a statement about the Stacks Project, not a formalization of one of its tags.* The implication (1) ⟹ (2) of [Stacks, Tag 09RB], read literally, is **a mistake in the Stacks Project, pending review**: it is **contradicted by the source's own [Stacks, Tag 09R5]**. What the source's proof does establish is `DifferentialGradedModule.exists_retract_isFiniteFreeAsGradedModule_of_isCompactObject`, one half of the corrected equivalence registered under the tag: a compact object is a *direct summand* of (the image of) a module which is *finite free* as a graded module and satisfies `Hom_{K(A, d)} = Hom_{D(A, d)}`. The witness below is consistent with that corrected form and contradicts only the literal one. This statement is the machine-checked half of the argument. The other half is on paper, and is the source's own: * §09R4 says of `A = k[x, y]/(y²)` that "it is clear that `A` is a compact object of `D(A, d)`"; * it exhibits `A = Ker(x) ⊕ Im(1 - x)` in `K(A, d)`, so `E = Ker(x)` is a direct summand of `A`, and concludes "`Ker(x)` is a compact object as follows from [Stacks, Tag 09QH]"; * that algebra is concentrated in degrees `0` and `-1` (`Stacks.Examples.charTwoDualNumberDGAlgebra_grading_eq_bot`), so it satisfies Tag 09RB's hypothesis "`Aⁿ = 0` for `|n| ≫ 0`" with `c = 2`; * and [Stacks, Tag 09R5] says `E` has no finite graded-projective model. Tag 09RB's implication (1) ⟹ (2) applied to that bounded `A` and that compact `E` contradicts the last point. The statement refuted below is the specialisation of (1) ⟹ (2) along the first two points: its hypothesis is that `E` is a *retract of the image of the regular module*, which the source's own reasoning says implies compactness. **Why the hypothesis is universe-free, and what that buys.** `IsCompactObject.{w}` (`CategoryTheory/Triangulated/CompactObjects.lean`) tests the canonical map `⨁ᵢ Hom(E, Fᵢ) → Hom(E, ∐ᵢ Fᵢ)` only on families indexed by `I : Type w`, whereas the source quantifies over arbitrary index sets. Source compactness therefore *implies* `IsCompactObject.{0}`, and we have **not** proved the converse; so refuting `IsCompactObject.{0} E → (2)` would refute something formally stronger than the source's claim and would settle nothing about the source. No compactness predicate occurs in the statement below. Being a retract of `Q(A)` is a universe-free condition
<<<<< END library documentation on tag 09R5, from CompactObjectNoFiniteProjectiveModel.lean, module docstring (excerpt) >>>>>

## Tag 09RB (dga-lemma-compact)

<<<<< BEGIN Stacks text as printed, tag 09RB >>>>>
\begin{lemma}
\label{lemma-compact}
Let $(A, \text{d})$ be a differential graded algebra. Assume that $A^n = 0$
for $|n| \gg 0$. Let $E$ be an object of $D(A, \text{d})$.
The following are equivalent
\begin{enumerate}
\item $E$ is a compact object, and
\item $E$ can be represented by a differential graded $A$-module $P$
which is finite projective as a graded $A$-module and satisfies
$\Hom_{K(A, \text{d})}(P, M) = \Hom_{D(A, \text{d})}(P, M)$
for every differential graded $A$-module $M$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 09RB >>>>>

<<<<< BEGIN opening of the section that contains tag 09RB >>>>>
\section{Characterizing compact objects}
\label{section-compact}

\noindent
Compact objects of additive categories are defined in
Derived Categories, Definition \ref{derived-definition-compact-object}.
In this section we characterize compact objects of the derived
category of a differential graded algebra.
<<<<< END opening of the section that contains tag 09RB >>>>>

<<<<< BEGIN library documentation on tag 09RB, from CompactFiniteFree.lean, declaration docstring (excerpt) >>>>>
/-- **[Stacks, Tag 09RB], corrected.** *"Let `(A, d)` be a differential graded algebra. Assume that `A^n = 0` for `|n| ≫ 0`. Let `E` be an object of `D(A, d)`. The following are equivalent: (1) `E` is a compact object, and (2) `E` can be represented by a differential graded `A`-module `P` which is finite projective as a graded `A`-module and satisfies `Hom_{K(A, d)}(P, M) = Hom_{D(A, d)}(P, M)` for every differential graded `A`-module `M`."* As printed, (1) ⟹ (2) is false: it is contradicted by the source's own [Stacks, Tag 09R5], over the bounded algebra `A = k[x, y]/(y²)` of Tag 09R4, and the refutation is `Stacks.Examples.not_forall_exists_finite_gradedProjective_of_isCompactObject` in `StacksFrontier/Examples/Algebra/CompactObjectNoFiniteProjectiveModel.lean` (recorded in `errata.md`, entry 09RB). The correction is to replace "can be represented by" in (2) by "is a direct summand in `D(A, d)` of (the image of)". With that change the statement holds, and the graded module may moreover be taken finite free. So the following are equivalent, for every differential graded algebra (the boundedness of `A` is not needed in any direction, and is dropped, which makes the statement more general): 1. `E` is a compact object; 2. `E` is a direct summand in `D(A, d)` of the image of a differential graded `A`-module `P` which is finite free as a graded `A`-module (`DifferentialGradedModule.IsFiniteFreeAsGradedModule`) and satisfies `Hom_{K(A, d)}(P, M) = Hom_{D(A, d)}(P, M)` for every `M`; 3. `E` is a direct summand in `D(A, d)` of the image of a differential graded `A`-module `P` which is finite (`DifferentialGradedModule.IsFinite`, Tag 09R1) and projective as a graded `A`-module (`Stacks.DifferentialGraded.DGModule.IsProjectiveAsGradedModule`, Tag 09K0) and satisfies `Hom_{K(A, d)}(P, M) = Hom_{D(A, d)}(P, M)` for every `M`. The condition `Hom_{K(A, d)}(P, M) = Hom_{D(A, d)}(P, M)` is read as: the localization functor is bijective on morphisms from the class of `P` to the class of `M` (Tag 09R0). Condition (3) is the source's condition (2) with "represented by" corrected to "a direct summand of"; the second conjunct is
<<<<< END library documentation on tag 09RB, from CompactFiniteFree.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RB, from CompactFiniteFree.lean, declaration docstring (excerpt) >>>>>
/-! # Compact objects are direct summands of finite free models Let `(A, d)` be a differential graded algebra over a commutative ring `R`. [Stacks, Tag 09RB] asserts that, when `A` lives in only finitely many degrees, a compact object `E` of `D(A, d)` can be *represented by* a differential graded `A`-module `P` which is *finite projective* as a graded `A`-module and satisfies `Hom_{K(A, d)}(P, M) = Hom_{D(A, d)}(P, M)` for every differential graded `A`-module `M`. That implication, (1) ⟹ (2) of the tag, is **false**: it is contradicted by the source's own [Stacks, Tag 09R5], and the refutation is machine-checked in `StacksFrontier/Examples/Algebra/CompactObjectNoFiniteProjectiveModel.lean`. This file proves the statement the source's proof does establish, unconditionally, and registers the tag on the resulting corrected equivalence: a compact object is a **direct summand** in `D(A, d)` of the image of a differential graded `A`-module `P` which is **finite free** as a graded `A`-module and satisfies the condition of [Stacks, Tag 09R0]. The two differences from the literal statement — direct summand rather than representative, finite free rather than finite projective — are exactly what the argument of [Stacks, Tag 09R3] delivers, and the counterexample is consistent with them: its compact object `Ker(x)` is a direct summand of the regular module, which is finite free. ## Errata: Tag 09RB's implication (1) ⟹ (2) The literal implication (1) ⟹ (2) of [Stacks, Tag 09RB] is **a mistake in the Stacks Project, pending review**, and it is **contradicted by the source's own [Stacks, Tag 09R5]**. A reader who arrives at `DifferentialGradedModule.exists_retract_isFiniteFreeAsGradedModule_of_isCompactObject` below and wonders why it is weaker than the sentence the tag states is seeing the consequence of that: the tag's sentence is false, and what is registered is the statement the source's own proof establishes. *What 09RB says.* Let `(A, d)` be a differential graded algebra with `A^n = 0` for `|n| ≫ 0` and let `E` be an object of `D(A, d)`. The tag asserts the equivalence of (1) `E` is a compact object, and (2) `E` can be represented by a differential graded `A`-module `P` which is finite projective as a graded `A`-module and satisfies `Hom_{K(A, d)}(P, M) = Hom_{D(A, d)}(P, M)` for every differential graded `A`-module `M`. *What refutes the literal reading.* The algebra of [Stacks, Tag 09R4] is `A = k[x, y]/(y²)` over a field `k` of characteristic `2` — here `k = ZMod 2` — with `x` of degree `0`, `y` of degree `-1`, `d x = 0` and `d y = x² + x`. It is concentrated in degrees `0` and `-1`, so it satisfies 09RB's boundedness hypothesis with `c = 2`, and its compact object `Ker(x)` has no finite graded-projective model at all; that is [Stacks, Tag 09R5]. Over that algebra, 09RB's (1) ⟹ (2) asserts precisely the model 09R5 denies. The machine-checked refutation is `Stacks.Examples.not_forall_exists_finite_gradedProjective_of_isCompactObject` (`StacksFrontier/Examples/Algebra/CompactObjectNoFiniteProjectiveModel.lean`), whose compactness hypothesis is `
<<<<< END library documentation on tag 09RB, from CompactFiniteFree.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RB, from CompactFiniteFree.lean, module docstring (excerpt) >>>>>
/-- **The converse of the corrected implication of [Stacks, Tag 09RB].** A direct summand in `D(A, d)` of the image of a module which is finite free as a graded module and computes its derived morphisms is a compact object. This is the source's own (2) ⟹ (1), with condition (2) read in the corrected form: finite freeness enters only through the finiteness it implies (`DifferentialGradedModule.isCompactObject_q_of_isFinite`, Tag 09R1), and a retract of a compact object is compact (Tag 09QH). It is one half of `DifferentialGradedModule.isCompactObject_iff_exists_retract_isFiniteFreeAsGradedModule`, and enters the registered `DifferentialGradedModule.isCompactObject_tfae_exists_retract`. -/
<<<<< END library documentation on tag 09RB, from CompactFiniteFree.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RB, from CompactFiniteFree.lean, module docstring (excerpt) >>>>>
/-- **The implication (1) ⟹ (2) of [Stacks, Tag 09RB], in the corrected form that the source's own proof establishes.** A compact object `E` of `D(A, d)` is a *direct summand* in `D(A, d)` of the image of a differential graded `A`-module `P` which is *finite free* as a graded `A`-module and satisfies `Hom_{K(A, d)}(P, M) = Hom_{D(A, d)}(P, M)` for every differential graded `A`-module `M`. The literal statement of the source — that `E` can be *represented by* such a `P`, with *finite projective* in place of finite free — is **false**, and is **a mistake in the Stacks Project, pending review**: it is contradicted by the source's own [Stacks, Tag 09R5], whose compact object over the bounded algebra `A = k[x, y]/(y²)` of Tag 09R4 has no finite graded-projective representative at all. That refutation is `Stacks.Examples.not_forall_exists_finite_gradedProjective_of_isCompactObject`, in `StacksFrontier/Examples/Algebra/CompactObjectNoFiniteProjectiveModel.lean`. The two differences below are exactly what the argument of Tag 09R3 delivers, and the counterexample is consistent with them: there `E = Ker(x)` *is* a direct summand of the regular module, which is finite free. The statement is **unconditional**: the boundedness hypothesis "`A^n = 0` for `|n| ≫ 0`" of the source is not assumed and is not used anywhere in the proof, which is part of why the literal statement cannot be rescued by it. The proof composes the two implications the chapter already has. [Stacks, Tag 09R3], `DifferentialGradedModule.isCompactObject_iff_exists_retract_hasFiniteCellFiltration`, makes `E` a retract of the image of a module `P` with a finite cell filtration; such a `P` is finite free as a graded module, because its filtration is built out of finitely many fini
<<<<< END library documentation on tag 09RB, from CompactFiniteFree.lean, module docstring (excerpt) >>>>>

## Tag 09TU (quot-proposition-quot)

<<<<< BEGIN Stacks text as printed, tag 09TU >>>>>
\begin{proposition}
\label{proposition-quot}
Let $S$ be a scheme. Let $f : X \to B$ be a morphism of algebraic
spaces over $S$. Let $\mathcal{F}$ be a quasi-coherent sheaf
on $X$. If $f$ is of finite presentation and separated, then
$\Quotfunctor_{\mathcal{F}/X/B}$
is an algebraic space. If $\mathcal{F}$ is of finite presentation,
then $\Quotfunctor_{\mathcal{F}/X/B} \to B$ is locally of finite presentation.
\end{proposition}
<<<<< END Stacks text as printed, tag 09TU >>>>>

<<<<< BEGIN opening of the section that contains tag 09TU >>>>>
\section{The Quot functor}
\label{section-quot}

\noindent
In this section we prove the Quot functor is an algebraic space.
<<<<< END opening of the section that contains tag 09TU >>>>>

<<<<< BEGIN library documentation on tag 09TU, from QuotFunctorAlgebraicSpaceSeparated.lean, module docstring (excerpt) >>>>>
/-! # Quot functor of a separated morphism of finite presentation is an algebraic space (Stacks 09TU) Let `f : X ⟶ B` be a morphism of algebraic spaces over a scheme `S` of a big fppf site which is of finite presentation, and let `F` be a quasi-coherent `𝒪_X`-module: the standing data `AlgebraicGeometry.Space.QuotSituation` of Stacks 09TR. Stacks 09TU asserts: 1. if `f` is separated, then `Quot_{F/X/B}` is an algebraic space; 2. if moreover `F` is of finite presentation, then `Quot_{F/X/B} ⟶ B` is locally of finite presentation. A section of the Quot presheaf over a scheme of the site is recorded by a subobject, so it lives one universe above the site; the statement is about the models `AlgebraicGeometry.Space.QuotSitePresheafModel` of the Quot presheaf in the universe of the site, one of which always exists (`AlgebraicGeometry.Space.QuotSituation.exists_quotSitePresheafModel`, with no size hypothesis: the sets of quotients are small), and any two of which are isomorphic over `B`. ## The size condition in the first assertion On the size-bounded site the first assertion for an *arbitrary* quasi-coherent `F` is false. Over the spectrum of a separably closed field of the site, with `X = B = S`, `f = 𝟙` and `F` free of rank the cutoff of the site plus one, the Quot functor has at least `2 ^ cutoff` points over `S`, while an algebraic space of the site has fewer than `cutoff`. The source avoids this because its set-theoretic conventions let the big site grow with the data (`errata.md`, entry 09TU(1)). The first assertion is therefore proved for `F` étale-locally generated by fewer than `μ` sections for some `μ` below the cutoff of the site. Every `F` of finite type satisfies this condition (`AlgebraicGeometry.Space.exists_isEtaleLocallyGeneratedBelow_lt_cutoff_of_isFiniteTypeOnSite`), and so does every `F` the source applies 09TU to. The second assertion carries no such condition, since an `F` of finite presentation is of finite type. ## The proof This is the source's proof. `Coh_{X/B}` is an algebraic stack (Stacks 09DS). The 1-morphism `Quot_{F/X/B} ⟶ Coh_{X/B}` sending `F_T ⟶ Q` to `Q` is representable by algebraic spaces: its fibre over `(T, 𝒢)` is the open subspace (Stacks 09TP) of surjections inside the relative Hom space `Hom(F_T, 𝒢)` (Stacks 08K6). Hence the stack in setoids `Quot_{F/X/B}` is algebraic (Stacks 05UM), and its sheaf is an algebraic space (Stacks 04SZ). Grothendieck's existence theorem for algebraic spaces (Stacks 0CXB), which the algebraicity of `Coh_{X/B}` consumes, is `AlgebraicGeometry.Space.InverseSystemExistenceSituation.exists_flat_algebraization`. ## Main results * `AlgebraicGeometry.Space.QuotSituation.isAlgebraicSpace_and_isLocallyOfFinitePresentation_quot`: **Stacks 09TU**, both assertions. * `AlgebraicGeometry.Space.QuotSituation.isAlgebraicSpace_quot_of_isFiniteTypeOnSite`: the first assertion for `F` of finite type. ## References * [Stacks Project, Tag 09TU](https://stacks.math.columbia.edu/tag/09TU) * [Stacks Project, Tag 09DS](https://stacks.math.columbia.edu/tag/09DS) * [Stacks Project, Tag 08K6](https://stacks.math.columbia.edu/tag/08K6) * [Stacks Project, Tag 0CXB](https://stacks.math.columbia.edu/tag
<<<<< END library documentation on tag 09TU, from QuotFunctorAlgebraicSpaceSeparated.lean, module docstring (excerpt) >>>>>

