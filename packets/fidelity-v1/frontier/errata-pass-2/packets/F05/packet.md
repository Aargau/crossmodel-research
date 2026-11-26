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

Tags in this packet, in order: 0C1X, 0AFJ, 0B9H, 0BFG, 0C5X, 0B9A, 0CAR, 0C5U, 0BHL, 0C5V, 0BFZ, 0C1R, 09HQ

## Tag 0C1X (curves-lemma-multicross)

<<<<< BEGIN Stacks text as printed, tag 0C1X >>>>>
\begin{lemma}
\label{lemma-multicross}
Let $k$ be an algebraically closed field. Let $X$ be a reduced algebraic
$1$-dimensional $k$-scheme. Let $x \in X$. The following are equivalent
\begin{enumerate}
\item $x$ defines a multicross singularity,
\item the $\delta$-invariant of $X$ at $x$ is the
number of branches of $X$ at $x$ minus $1$,
\item there is a sequence of morphisms
$U_n \to U_{n - 1} \to \ldots \to U_0 = U \subset X$
where $U$ is an open neighbourhood of $x$, where
$U_n$ is nonsingular, and where each $U_i \to U_{i - 1}$
is the glueing of two points as in Example \ref{example-glue-points}.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0C1X >>>>>

<<<<< BEGIN opening of the section that contains tag 0C1X >>>>>
\section{Multicross and nodal singularities}
\label{section-multicross}

\noindent
In this section we discuss the simplest possible curve singularities.

\medskip\noindent
Let $k$ be a field. Consider the complete local $k$-algebra
<<<<< END opening of the section that contains tag 0C1X >>>>>

<<<<< BEGIN library documentation on tag 0C1X, from MulticrossGlueingResolution.lean, comment on the tag attribute (excerpt) >>>>>
all three clauses. The hypothesis that the local ring at `x` is not regular is an erratum repair, not a weakening: the source's displayed equivalence is false at a nonsingular closed point, where the delta invariant is 0 and the number of branches is 1, so clauses (2) and (3) hold while (1) fails because Definition 0C1W requires n ≥ 2 -- Lemma 0C1V, which the source cites for the equivalence of (1) and (2), puts no lower bound on n. That counterexample is proved, not asserted, in `Stacks.Curves.exists_counterexample_to_displayed_statement_of_tag_0C1X_at_nonsingular_point`, and at a concrete scheme -- the origin of the affine line -- in `Stacks.Curves.exists_counterexample_to_displayed_statement_of_tag_0C1X_specPolynomial`. The hypothesis excludes exactly the regular configurations, where the equivalence fails, and nothing else
<<<<< END library documentation on tag 0C1X, from MulticrossGlueingResolution.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C1X, from MulticrossGlueingResolution.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0C1X.** Let `k` be an algebraically closed field, `X` a reduced algebraic one-dimensional `k`-scheme and `x ∈ X` a closed point whose local ring is not regular. The following are equivalent: 1. `x` defines a multicross singularity; 2. the delta invariant of `X` at `x` is the number of branches of `X` at `x` minus one; 3. there is a sequence of morphisms `U_n ⟶ U_{n-1} ⟶ … ⟶ U_0 = U ⊆ X` with `U` an open neighbourhood of `x`, with `U_n` nonsingular, and with every step a glueing of two points as in Example 0C1J. The equivalence of (1) and (2) is `Stacks.Curves.isMulticrossSingularity_iff_deltaInvariant_eq_of_not_isRegularLocalRing`, which is Tag 0C1V read at a point of a scheme. For (3) implies (1) the completion at the point glued in each step is the pair pullback of the two completions above it, hence a multicross ring or a field, and over every other point the step is an isomorphism on stalks. For (1) implies (3) an open neighbourhood on which `x` is the only singular point is chosen, Tag 0C1L factors its normalization morphism into glueings of two points and squishings of tangent vectors, and no step is a squishing because a multicross completion is seminormal while a squishing produces a non-seminormal completion. -/
<<<<< END library documentation on tag 0C1X, from MulticrossGlueingResolution.lean, declaration docstring (excerpt) >>>>>

## Tag 0AFJ (spaces-pushouts-lemma-derived-equivalent)

<<<<< BEGIN Stacks text as printed, tag 0AFJ >>>>>
\begin{lemma}
\label{lemma-derived-equivalent}
In Situation \ref{situation-formal-glueing} the functor
$Rf_*$ induces an equivalence between $D_{\QCoh, |f^{-1}Z|}(\mathcal{O}_Y)$
and $D_{\QCoh, |Z|}(\mathcal{O}_X)$ with quasi-inverse given by
$Lf^*$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0AFJ >>>>>

<<<<< BEGIN opening of the section that contains tag 0AFJ >>>>>
\section{Formal glueing of quasi-coherent modules}
\label{section-formal-glueing}

\noindent
This section is the analogue of
More on Algebra, Section \ref{more-algebra-section-formal-glueing}.
In the case of morphisms of schemes, the result can be found in
the paper by Joyet \cite{Joyet}; this is a good place to start reading.
For a discussion of applications to descent problems for stacks, see the
paper by Moret-Bailly \cite{MB}. In the case of an affine
morphism of schemes there is a statement in the appendix of the paper
\cite{Ferrand-Raynaud} but one needs to add the hypothesis
that the closed subscheme is cut out by a finitely generated
ideal (as in the paper by Joyet) since otherwise the result does not hold.
A generalization of this material to (higher) derived categories
with potential applications to nonflat situations
can be found in \cite[Section 5]{Bhatt-Algebraize}.

\medskip\noindent
We start with a lemma on abelian sheaves supported on closed subsets.
<<<<< END opening of the section that contains tag 0AFJ >>>>>

<<<<< BEGIN library documentation on tag 0AFJ, from FormalGlueingDerivedEquivalence.lean, module docstring (excerpt) >>>>>
` and `Z ⊆ X` a closed subspace of finite presentation such that `f⁻¹Z ⟶ Z` is an isomorphism and `f` is flat at every point of `f⁻¹Z`. Stacks 0AEU says that the counit `Lf^*Rf_*Q ⟶ Q` is an isomorphism for every `Q ∈ D_QCoh(𝒪_Y)` supported on `|f⁻¹Z|`; Stacks 0AFJ says that in Situation 0AEV (`f` moreover quasi-compact and quasi-separated) `Rf_*` induces an equivalence `D_{QCoh,|f⁻¹Z|}(𝒪_Y) ≌ D_{QCoh,|Z|}(𝒪_X)` with quasi-inverse `Lf^*`. Both were reduced in the library to three statements about derived pullbacks and pushforwards of algebraic spaces. This file proves them and records the two lemmas. ## Main results All names are in the namespace `AlgebraicGeometry.Space`. * `derivedPullbackStalkComparisonStatement_holds`: the stalk at `x̄'` of the comparison `Lg^*P ⟶ g^*P` is invertible where derived base change along `𝒪_{X,g(x̄')} ⟶ 𝒪_{X',x̄'}` is computed termwise at the stalk complex of `P`, from the stalk formula `derivedPullbackGeometricStalkMap_fac`. * `exists_not_isZero_sheafModuleFiberOfCommRing_obj_of_mem`: a point in the support of a module has a geometric point over it at which the module fibre is nonzero. * `cohomologySupportedOn_smallEtaleDerivedModulePullback_of_geometricStalk`: `Lg^*` carries supports on `T` to supports on `|g|⁻¹T`, from the geometric stalk formula `derivedPullbackGeometricStalkIso`. * `derivedPushforwardQcohDerivedStatement_holds`: Stacks 08FA, part (1). * `isIso_derivedAdjunction_counit_app_of_cohomologySupportedOn`: **Stacks 0AEU**, in its corrected form (see the implementation notes). * `FormalGlueingSituation.exists_supportedQuasicoherentDerived_equivalence`: **Stacks 0AFJ**. ## Implementation notes Stacks 0AEU as printed is false: its statement omits the hypothesis that `Z ⟶ X` is of finite presentation, which its proof uses ("since `Z → X` is locally of finite presentation this ideal is finitely generated", feeding Stacks 0AET and 05E9), and which the introduction of the section (Stacks 0AEP) says is needed. The library formalizes the corrected statement, with that hypothesis added; the erratum is recorded in `errata.md`, and the ring-level counterexample is the machine-checked `IPowerTorsion.exists_not_bijective_actionMap_of_support_subset`. In Stacks 0AFJ, the application the source makes of 0AEU, the hypothesis is part of Situation 0AEV. ## References * [Stacks Project, Tag 0AEU](https://stacks.math.columbia.edu/tag/0AEU) * [Stacks Project, Tag 0AFJ](https://stacks.math.columbia.edu/tag/0AFJ) * [Stacks Project, Tag 0AEV](https://stacks.math.columbia.edu/tag/0AEV) -/
<<<<< END library documentation on tag 0AFJ, from FormalGlueingDerivedEquivalence.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AFJ, from FormalGlueingDerivedEquivalence.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0AEU** (corrected). Let `f : Y ⟶ X` be a morphism of algebraic spaces over `S` and `Z ⊆ X` a closed subspace of finite presentation such that `f⁻¹Z ⟶ Z` is an isomorphism and `f` is flat at every point of `f⁻¹Z`. Then for every `Q ∈ D_QCoh(𝒪_Y)` supported on `|f⁻¹Z|` the counit `Lf^*Rf_*Q ⟶ Q` of the derived adjunction of the morphism of small étale ringed topoi is an isomorphism. The finite presentation of `Z ⟶ X` is missing from the printed statement (an erratum, recorded in `errata.md`); the source's proof uses it (through Stacks 0AET and 05E9, which need the ideal of `Z` finitely generated), and the printed statement is false without it. Let `A` be the valuation ring of the field `ℚ((t^ℚ))` of Hahn series and `I` its maximal ideal, so `I = I²` is not finitely generated; let `X = Spec A`, `Z = V(I)`, `Y = Spec B` for the square-zero extension `B = A ⊕ Iε`, and `Q = M~` for `M = B / t¹B`. Then `B` is flat over `A`, `A / I ⟶ B / IB` is bijective (so `f⁻¹Z ⟶ Z` is an isomorphism) and `M` is supported on `V(IB)`, but the counit, which is the action map `M ⊗_A B ⟶ M`, is not injective: this is the machine-checked `IPowerTorsion.exists_not_bijective_actionMap_of_support_subset`. -/
<<<<< END library documentation on tag 0AFJ, from FormalGlueingDerivedEquivalence.lean, module docstring (excerpt) >>>>>

## Tag 0B9H (pic-lemma-hilb-d-smooth)

<<<<< BEGIN Stacks text as printed, tag 0B9H >>>>>
\begin{lemma}
\label{lemma-hilb-d-smooth}
Let $X \to S$ be a smooth morphism of schemes of relative dimension $1$
such that the functors $\Hilbfunctor^d_{X/S}$ are representable. The
schemes $\underline{\Hilbfunctor}^d_{X/S}$ are smooth over $S$ of
relative dimension $d$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0B9H >>>>>

<<<<< BEGIN opening of the section that contains tag 0B9H >>>>>
\section{Moduli of divisors on smooth curves}
\label{section-divisors}

\noindent
For a smooth morphism $X \to S$ of relative dimension $1$ the functor
$\Hilbfunctor^d_{X/S}$ parametrizes relative effective Cartier divisors
as defined in
Divisors, Section \ref{divisors-section-effective-Cartier-morphisms}.
<<<<< END opening of the section that contains tag 0B9H >>>>>

<<<<< BEGIN library documentation on tag 0B9H, from HilbertSchemeSmoothness.lean, comment on the tag attribute (excerpt) >>>>>
corrected statement: adds the hypothesis that X -> S is separated, which the printed statement omits and needs (the source uses it through Hilb^1 = X and Tag 0B9G; without it the statement is false, see Stacks.Hilbert.NonSeparated.not_smooth_hilbertScheme_doubledLine); representability is the tag's own hypothesis
<<<<< END library documentation on tag 0B9H, from HilbertSchemeSmoothness.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9H, from HilbertSchemeSmoothnessCounterexample.lean, comment on the tag attribute (excerpt) >>>>>
the statement as printed is false: without separatedness of X → S it fails (this is the negation of the printed statement); the separated case is Stacks.Hilbert.smoothOfRelativeDimension_of_represents
<<<<< END library documentation on tag 0B9H, from HilbertSchemeSmoothnessCounterexample.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9H, from HilbertSchemeSmoothnessCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0B9H, as printed, is false.** The statement "for a smooth morphism of schemes `X ⟶ S` of relative dimension `1` such that the functors `Hilb^d_{X/S}` are representable, the schemes `Hilb^d_{X/S}` are smooth over `S` of relative dimension `d`" fails without a separation hypothesis on `X ⟶ S`: for `S = Spec ∏_{n ∈ ℕ} 𝔽₂` and `X` two copies of `𝔸¹_S` glued along the inverse image of the dense open `⋃ₙ D(eₙ)`, every `Hilb^d_{X/S}` is representable and none with `d ≥ 1` is smooth. The tag holds for a separated `X ⟶ S`: `Stacks.Hilbert.smoothOfRelativeDimension_of_represents`. -/
<<<<< END library documentation on tag 0B9H, from HilbertSchemeSmoothnessCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9H, from HilbertSchemeSmoothnessCounterexample.lean, declaration docstring (excerpt) >>>>>
/-! # The Hilbert schemes of points of a non-separated smooth curve need not be smooth Stacks Tag 0B9H asserts that for a smooth morphism `X ⟶ S` of relative dimension one all of whose Hilbert functors of points `Hilb^d_{X/S}` are representable, the representing schemes are smooth over `S` of relative dimension `d`. This file shows that the statement fails without a separation hypothesis on `X ⟶ S`. ## The counterexample Let `A = ∏_{n ∈ ℕ} 𝔽₂`, `S = Spec A`, `eₙ ∈ A` the coordinate idempotents, `S' = ⋃ₙ D(eₙ)` and `Z = Spec(A ⧸ (eₙ)ₙ)`, a closed subscheme with underlying set `S ∖ S'`. Let `X` be two copies of `𝔸¹_S` glued along `𝔸¹_{S'}`. Then `X ⟶ S` is smooth of relative dimension one. For every `S`-scheme `T` and every degree-`d` family `D ⊆ X_T` with `d ≥ 1`, the inverse image `T'` of `S'` in `T` is open and closed, and over `T ∖ T'` the morphism `T ⟶ S` factors through `Z` (an idempotent function vanishing at every point is zero). Hence `Hilb^d_{X/S} = 𝔸^d_{S'} ⊔ ∐_{a + b = d} (𝔸^a × 𝔸^b)_Z`, using that `Hilb^d` of the affine line is affine `d`-space (monic polynomials of degree `d`) and that over `Z` the scheme `X` is the disjoint union of two affine lines. But `Z` has empty interior in `S`, so the open pieces over `Z` cannot have open image in `S`, and a smooth morphism is open. So `Hilb^d_{X/S}` is not smooth over `S` for any `d ≥ 1`. -/
<<<<< END library documentation on tag 0B9H, from HilbertSchemeSmoothnessCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9H, from HilbertSchemeSmoothnessCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0B9H, as printed, is false: the concrete counterexample.** The tag reads: "Let `X → S` be a smooth morphism of schemes of relative dimension `1` such that the functors `Hilb^d_{X/S}` are representable. The schemes `Hilb^d_{X/S}` are smooth over `S` of relative dimension `d`." This theorem exhibits `S`, `X` and the failure, with every degree `d ≥ 1` failing. * `S = Spec A` with `A = ∏_{n ∈ ℕ} 𝔽₂` (the ring `ULift ℕ → ZMod 2`). * `S' = ⋃ₙ D(eₙ) ⊆ S`, where `eₙ = Pi.single n 1` is the `n`-th coordinate idempotent; `S'` is a dense open whose complement `V((eₙ)ₙ)` is nonempty. * `X = Stacks.Hilbert.DoubledLine.doubledLine S'`: two copies of `𝔸¹_S` glued along `𝔸¹_{S'}`, that is, the total space of `Stacks.Examples.doubleSectionCover 𝔸¹_S 𝔸¹_{S'}`, covered by two open charts `𝔸¹_S ⟶ X` which agree exactly over `S'`, with structure map to `S` given on each chart by the projection `𝔸¹_S ⟶ S`. The conclusion records, in this order: `X ⟶ S` is smooth of relative dimension `1` (the tag's hypothesis); `X ⟶ S` is *not* separated (the hypothesis the source uses implicitly, through `Hilb^1_{X/S} = X` and Tag 0B9G); for every `d` the functor `Hilb^d_{X/S}` is representable (the tag's other hypothesis); and for every `d ≥ 1`, *every* scheme representing `Hilb^d_{X/S}` fails to be smooth over `S`, so in particular is not smooth of relative dimension `d`. The definitions the statement relies on: * `Stacks.Hilbert.HilbertFamily X T d` (Stacks Section 0B94, the value `Hilb^d_{X/S}(T)`): an ideal sheaf `ideal` on `X ×_S T` together with the proof that `ideal.subschemeι ≫ (X ×_S T ⟶ T)` is `Stacks.Morphisms.IsFiniteLocallyFreeOfRank _ d`, i.e. affine with direct image of the structure sheaf finite lo
<<<<< END library documentation on tag 0B9H, from HilbertSchemeSmoothnessCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9H, from HilbertSchemeSmoothness.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0B9H.** Let `X ⟶ S` be a smooth morphism of schemes of relative dimension one such that the functors `Hilb^d_{X/S}` are representable, say by `H d` over `S`. Then the schemes `H d` are smooth over `S` of relative dimension `d`. Representability is the tag's own hypothesis, carried here as the family `hH`. Separatedness of `X ⟶ S` is what makes the point-addition morphism of Tag 0B9G available, and by `Stacks.Hilbert.isSeparated_of_isPointAddition_zero` it is equivalent to the existence of that morphism in degree `0`, so the induction cannot be started without it. The form of the result which takes those morphisms as data instead is `Stacks.Hilbert.smoothOfRelativeDimension_of_isPointAddition`. *Correction.* The printed statement has no separatedness hypothesis and is false without one: `Stacks.Hilbert.NonSeparated.not_smooth_hilbertScheme_doubledLine` is a smooth non-separated relative curve all of whose Hilbert functors are representable, with no `Hilb^d` of positive degree smooth. Apart from `[IsSeparated X.hom]` the binders are exactly the tag's: `X ⟶ S` smooth of relative dimension one, and a representing scheme `H d` of `Hilb^d_{X/S}` for every `d`. -/
<<<<< END library documentation on tag 0B9H, from HilbertSchemeSmoothness.lean, declaration docstring (excerpt) >>>>>

## Tag 0BFG (groupoids-lemma-degree-multiplication-by-d)

<<<<< BEGIN Stacks text as printed, tag 0BFG >>>>>
\begin{lemma}
\label{lemma-degree-multiplication-by-d}
Let $k$ be a field. Let $A$ be an abelian variety over $k$.
Let $[d] : A \to A$ be the multiplication by $d$.
Then $[d]$ is finite locally free of degree $d^{2\dim(A)}$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0BFG >>>>>

<<<<< BEGIN opening of the section that contains tag 0BFG >>>>>
\section{Abelian varieties}
\label{section-abelian-varieties}

\noindent
An excellent reference for this material is Mumford's book on
abelian varieties, see \cite{AVar}. We encourage the reader to
look there. There are many equivalent definitions; here is one.
<<<<< END opening of the section that contains tag 0BFG >>>>>

<<<<< BEGIN library documentation on tag 0BFG, from TorsionDegree.lean, comment on the tag attribute (excerpt) >>>>>
for n nonzero, the degree n^(2 dim A) read as |n|^(2 dim A): the source's statement fails for n = 0 when dim A >= 1, since [0] factors through the unit point and its fibre over the unit is all of A
<<<<< END library documentation on tag 0BFG, from TorsionDegree.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0BFG, from TorsionDegree.lean, declaration docstring (excerpt) >>>>>
/-- Let `k` be a field, let `A` be an abelian variety over `k` and let `[n] = (𝟙 A) ^ n : A ⟶ A` be multiplication by a nonzero integer `n` in the group `A ⟶ A`. Then `[n]` is finite locally free of degree `|n| ^ (2 * dim A)`. -/
<<<<< END library documentation on tag 0BFG, from TorsionDegree.lean, declaration docstring (excerpt) >>>>>

## Tag 0C5X (models-lemma-recurring-symmetric-real)

<<<<< BEGIN Stacks text as printed, tag 0C5X >>>>>
\begin{lemma}
\label{lemma-recurring-symmetric-real}
Let $A = (a_{ij})$ be a symmetric real $n \times n$ matrix with
$a_{ij} \geq 0$ for $i \not = j$.
Let $m = (m_1, \ldots, m_n)$ be a real vector with $m_i > 0$.
Assume
\begin{enumerate}
\item $Am = 0$,
\item there is no proper nonempty subset $I \subset \{1, \ldots, n\}$
such that $a_{ij} = 0$ for $i \in I$ and $j \not \in I$.
\end{enumerate}
Then $x^t A x \leq 0$ with equality if and only if $x = qm$
for some $q \in \mathbf{R}$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0C5X >>>>>

<<<<< BEGIN opening of the section that contains tag 0C5X >>>>>
\section{Linear algebra}
\label{section-linear-algebra}

\noindent
A couple of lemmas we will use later on.
<<<<< END opening of the section that contains tag 0C5X >>>>>

<<<<< BEGIN library documentation on tag 0C5X, from DiagonallyDominant.lean, module docstring (excerpt) >>>>>
/-! # Diagonally dominant symmetric matrices Let `A` be a symmetric matrix with nonnegative off-diagonal entries which is diagonally dominant relative to a strictly positive vector `m`. This file describes the kernel of `A` and shows that its quadratic form is nonpositive, with equality exactly along the line spanned by `m` when `A` has connected support. These are the linear-algebra inputs to the theory of numerical types: for a numerical type the intersection matrix is such an `A` and the multiplicity vector is such an `m`. ## Main results * `Matrix.ker_mulVecLin_eq_span_indicator`: the kernel is spanned by the weighted indicators of the isolated subsets on which diagonal dominance is an equality. Stacks states this without symmetry, and as printed it is false: `Matrix.not_forall_ker_mulVecLin_eq_span_indicator` is a counterexample. * `Matrix.dotProduct_mulVec_nonpos_of_positive_kernel`: the quadratic form of a symmetric matrix annihilating a strictly positive vector is nonpositive. * `Matrix.dotProduct_mulVec_eq_zero_iff_of_positive_kernel`: when no proper nonempty set of indices is disconnected from its complement, the zero locus of the quadratic form is the line spanned by that positive kernel vector. ## Implementation notes The finite index set of the source is an arbitrary `Fintype`, or `Fin n` where the source's enumeration is used. For a set `I` of indices the source's vector `x_I` is `Set.indicator I m`. ## References * [Stacks Project, Tag 0C5U](https://stacks.math.columbia.edu/tag/0C5U) * [Stacks Project, Tag 0C5V](https://stacks.math.columbia.edu/tag/0C5V) * [Stacks Project, Tag 0C5X](https://stacks.math.columbia.edu/tag/0C5X) -/
<<<<< END library documentation on tag 0C5X, from DiagonallyDominant.lean, module docstring (excerpt) >>>>>

## Tag 0B9A (pic-proposition-hilb-d-representable)

<<<<< BEGIN Stacks text as printed, tag 0B9A >>>>>
\begin{proposition}
\label{proposition-hilb-d-representable}
Let $X \to S$ be a morphism of schemes. Let $d \geq 0$. Assume
for all $(s, x_1, \ldots, x_d)$ where $s \in S$ and
$x_1, \ldots, x_d \in X_s$ there exists an affine open $U \subset X$
with $x_1, \ldots, x_d \in U$. Then $\Hilbfunctor^d_{X/S}$ is
representable by a scheme.
\end{proposition}
<<<<< END Stacks text as printed, tag 0B9A >>>>>

<<<<< BEGIN opening of the section that contains tag 0B9A >>>>>
\section{Hilbert scheme of points}
\label{section-hilbert-scheme-points}

\noindent
Let $X \to S$ be a morphism of schemes. Let $d \geq 0$ be an integer.
For a scheme $T$ over $S$ we let
$$
\Hilbfunctor^d_{X/S}(T) =
\left\{
\begin{matrix}
Z \subset X_T\text{ closed subscheme such that }\\
Z \to T\text{ is finite locally free of degree }d
\end{matrix}
\right\}
$$
If $T' \to T$ is a morphism of schemes over $S$ and if
$Z \in \Hilbfunctor^d_{X/S}(T)$, then the base change
$Z_{T'} \subset X_{T'}$ is an element of $\Hilbfunctor^d_{X/S}(T')$.
In this way we obtain a functor
$$
\Hilbfunctor^d_{X/S} :
(\Sch/S)^{opp} \longrightarrow \textit{Sets},\quad
T \longrightarrow \Hilbfunctor^d_{X/S}(T)
$$
In general $\Hilbfunctor^d_{X/S}$ is an algebraic space
(insert future reference here). In this section we will
show that $\Hilbfunctor^d_{X/S}$ is representable
by a scheme if any finite number of points in a fibre of
$X \to S$ are contained in an affine open.
If $\Hilbfunctor^d_{X/S}$ is representable by a scheme, we often
denote this scheme by $\underline{\Hilbfunctor}^d_{X/S}$.
<<<<< END opening of the section that contains tag 0B9A >>>>>

<<<<< BEGIN library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbient.lean, comment on the tag attribute (excerpt) >>>>>
corrected statement, recorded in `errata.md`: as printed the proposition is false at `d = 1` (`Stacks.Hilbert.not_nonempty_representsHilbertFunctorOfRank_one`), so `X ⟶ S` is assumed separated when `d = 1`; for `d ≠ 1` the hypothesis is the source's
<<<<< END library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbient.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbient.lean, declaration docstring (excerpt) >>>>>
/-! # The Hilbert functor of points of a scheme whose fibres have enough affine opens Let `X ⟶ S` be a morphism of schemes and let `d` be a natural number. If every tuple of `d` points of a single fibre of `X ⟶ S` lies in an affine open of `X`, and `X ⟶ S` is separated in case `d = 1`, then the degree-`d` Hilbert functor of points `Hilb^d_{X/S}` is representable by a scheme over `S`. That is the proposition of Stacks Tag 0B9A with the correction recorded for it in `errata.md`, and it carries the tag: `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_isSeparated`. For `d ≠ 1` it is the source's proposition verbatim, hypothesis for hypothesis: `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_ne_one`. The value `d = 1` is where the source's proposition is false as printed. For `d ≤ 1` the source's `d`-tuple hypothesis is vacuous for every morphism of schemes; at `d = 0` the conclusion holds anyway, `Hilb^0_{X/S}` being `S`, but at `d = 1` it is **false** — that is a refutation, formalized here, not a gap. The generalisation `Stacks.Hilbert.nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem` reaches every `d`, the excluded value included, by asking instead for an affine open around every `max d 2`-tuple of points of one fibre: for `2 ≤ d` that is the source's own hypothesis, `max d 2 = d`, and below it the extra two-point demand repairs the `d = 1` case. It implies separatedness of `X ⟶ S`, which is the repair made in the registered statement. The last section of this docstring is about that. ## Main results * `AlgebraicGeometry.isSeparated_of_exists_isAffineOpen_pair` — if every *two* points of a single fibre of `f : X ⟶ S` lie in an affine open of `X`, then `f` is separated. * `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_isSeparated` — **Stacks Tag 0B9A**, corrected: representability of `Hilb^d_{X/S}` by a scheme, under the `d`-tuple affine-open hypothesis the source states and, at `d = 1`, separatedness of `X ⟶ S`. * `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_ne_one` — the same for every 
<<<<< END library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbient.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbient.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0B9A, corrected at `d = 1`.** Let `X ⟶ S` be a morphism of schemes and let `d ≥ 0`. Assume that for every `s ∈ S` and every tuple of points `x₁, …, x_d` of the fibre `X_s` there is an affine open `U ⊆ X` with `x₁, …, x_d ∈ U`, and assume moreover that `X ⟶ S` is separated if `d = 1`. Then the degree-`d` Hilbert functor of points `Hilb^d_{X/S}` is representable by a scheme over `S`. This is the source's proposition with the correction recorded for Tag 0B9A in `errata.md`: as printed, the proposition is false at `d = 1`. There the `d`-tuple hypothesis holds for every morphism of schemes (`Stacks.Hilbert.exists_isAffineOpen_forall_mem_of_le_one`), while no scheme represents the degree-`1` Hilbert functor of the affine line with the origin doubled over affine `1`-space (`Stacks.Hilbert.not_nonempty_representsHilbertFunctorOfRank_one`). For every `d ≠ 1` the hypothesis is the source's, point for point, and separatedness is not assumed. For `d ≠ 1` this is `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_ne_one`. At `d = 1` the source's proof runs with the first sentence of its footnote: since `X ⟶ S` is separated, a degree-`1` family in an open of `X` is closed in `X ×_S T` (`Stacks.Hilbert.familiesClosedInAmbient_of_isSeparated`), and the gluing assembly `Stacks.Hilbert.nonempty_representsHilbertFunctorOfRank_of_familiesClosedInAmbient` applies. -/
<<<<< END library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbient.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbientNotRepresentable.lean, module docstring (excerpt) >>>>>
/-! # The degree-one Hilbert functor of the doubled origin is not representable The hypothesis of Stacks Tag 0B9A at `d = 1` holds for every morphism of schemes, yet its conclusion fails there: the degree-one Hilbert functor of the affine line with its origin doubled, taken over affine `1`-space through the coordinate morphism, is represented by no scheme over the base. This file assembles that counterexample, the capstone of the erratum to Tag 0B9A. ## Main results * `Stacks.Hilbert.not_nonempty_representsHilbertFunctorOfRank_one` — no scheme over affine `1`-space represents the degree-one Hilbert functor of the affine line with doubled origin. ## Implementation notes The test objects are the fat points `T n = Spec (k[y] / (y ^ (n + 1)))` of the base. Each has a single point, and the coordinate `y` pulls back to a nilpotent element of nilpotency order exactly `n + 1`, so the preimage in `T n` of the standard open of `y` is empty and the graph of either chart of the doubled origin cuts out a degree-one family there (`Stacks.Hilbert.doubledChartFamily`). Let `u n : T n ⟶ H` classify the family of the first chart. The fat points are nested, and a chart point pulls back to a chart point because both factor through the terminal object `Over.mk (𝟙 S)` of `Over S`; so all the `u n` restrict to one morphism on `T 0`, and since each `T n` has a single point they all have the same image `h` in `H`. The universal family over `H` makes the preimage in `H` of the standard open of `y` closed, by `Stacks.Hilbert.isClosed_preimage_basicOpen_of_hilbertFamily`, and `h` lies outside it. So `h` has an affine open neighbourhood `U` missing that preimage, on which the pullback `b` of `y` has empty standard open and is therefore nilpotent, say `b ^ N = 0`. But `u N` factors through `U`, and the pullback of `b` along that factorisation is the class of `y`, whose `N`-th power is nonzero in `k[y] / (y ^ (N + 1))`. The last step is the only algebra: `y ^ N ∉ (y ^ (N + 1))`, because `y` is prime in a polynomial ring over a field and a power of a prime divides only the larger powers. *The standard open of the coordinate is n
<<<<< END library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbientNotRepresentable.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9A, from HilbertFunctorAffineFibresRepresentable.lean, module docstring (excerpt) >>>>>
/-! # Representability of the Hilbert functor when points of a fibre lie in an affine open Let `X ⟶ S` be a separated morphism of schemes and let `d` be a natural number such that any `d` points of a fibre of `X ⟶ S` lie in an affine open of `X`. Then the degree-`d` Hilbert functor of `X` over `S` is representable by a scheme. The same holds without separatedness if any `d + 1` points of a fibre lie in an affine open. Both strengthen the hypothesis of Stacks Proposition 0B9A, which is false as printed, and this file assembles their proof: * over an affine base, the gluing criterion of Stacks 01JJ is applied to the subfunctors `Stacks.Hilbert.supportedIn X d U` of families supported in an affine open `U ⊆ X`, which are open, cover the field-valued points by the hypothesis, and are represented by the Hilbert scheme of `U`, which exists by Stacks 0B99; * over a general base, the criterion is applied to the subfunctors `Stacks.Hilbert.overOpen X d V` of families over bases mapping into an affine open `V ⊆ S`, represented by the Hilbert scheme of `X ×_S V` over `V` from the affine case. This is the reduction the source omits. As an application, the degree-`d` Hilbert scheme of a projective scheme over an affine base, in particular over a field, exists. ## Main results * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_affineFibres_of_isAffine` — the case of an affine base. * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_forall_affineOpens` — the reduction to an affine base. * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_affineFibres` — representability for separated `X ⟶ S` and every `d`. * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_affineFibres_succ` — representability without separatedness, when any `d + 1` points of a fibre lie in an affine open, as in the footnote to the source's proof. * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_isProjectiveMorphism` — the Hilbert scheme of points of a projective scheme over an affine base. ## Implementation notes *Why separatedness, or a `(d + 1)`-st point, is assumed.* The source states 0B9A for an arbitrary morphism `X ⟶ S`. That statement is false: for the affin
<<<<< END library documentation on tag 0B9A, from HilbertFunctorAffineFibresRepresentable.lean, module docstring (excerpt) >>>>>

## Tag 0CAR (smoothing-lemma-approximation-property-variant)

<<<<< BEGIN Stacks text as printed, tag 0CAR >>>>>
\begin{lemma}
\label{lemma-approximation-property-variant}
Let $R$ be a Noetherian ring. Let $\mathfrak p \subset R$ be a prime ideal. Let
$f_1, \ldots, f_m \in R[x_1, \ldots, x_n]$.
Suppose that $(a_1, \ldots, a_n) \in ((R_\mathfrak p)^\wedge)^n$ is a solution.
If $R_\mathfrak p$ is a G-ring, then for every integer $N$ there exist
\begin{enumerate}
\item an \'etale ring map $R \to R'$,
\item a prime ideal $\mathfrak p' \subset R'$ lying over $\mathfrak p$
\item a solution $(b_1, \ldots, b_n) \in (R')^n$ in $R'$
\end{enumerate}
such that $\kappa(\mathfrak p) = \kappa(\mathfrak p')$ and
$a_i - b_i \in (\mathfrak p')^N(R'_{\mathfrak p'})^\wedge$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0CAR >>>>>

<<<<< BEGIN opening of the section that contains tag 0CAR >>>>>
\section{The approximation property for G-rings}
\label{section-approximation-G-rings}

\noindent
Let $R$ be a Noetherian local ring. In this case $R$ is a G-ring if and
only if the ring map $R \to R^\wedge$ is regular, see
More on Algebra, Lemma \ref{more-algebra-lemma-check-G-ring-maximal-ideals}.
In this case it is true that the henselization $R^h$ and the strict
henselization $R^{sh}$ of $R$ are G-rings, see
More on Algebra, Lemma \ref{more-algebra-lemma-henselization-G-ring}.
Moreover, any algebra essentially of finite type over a field, over a
complete local ring, over $\mathbf{Z}$, or over a characteristic zero
Dedekind ring is a G-ring, see
More on Algebra, Proposition \ref{more-algebra-proposition-ubiquity-G-ring}.
This gives an ample supply of rings to which the result below applies.

\medskip\noindent
Let $R$ be a ring. Let $f_1, \ldots, f_m \in R[x_1, \ldots, x_n]$.
Let $S$ be an $R$-algebra. In this situation we say a vector
$(a_1, \ldots, a_n) \in S^n$ is a {\it solution in $S$}
if and only if
$$
f_j(a_1, \ldots, a_n) = 0 \text{ in } S, \text{ for }
j = 1, \ldots, m
$$
Of course an important question in algebraic geometry is to see when
systems of polynomial equations have solutions. The following theorem
tells us that having solutions in the completion of a local Noetherian
ring is often enough to show there exist solutions in the henselization
of the ring.
<<<<< END opening of the section that contains tag 0CAR >>>>>

<<<<< BEGIN library documentation on tag 0CAR, from ApproximationGRingEtale.lean, comment on the tag attribute (excerpt) >>>>>
the full conclusion — étaleness of `A → A'`, `𝔭'` lying over `𝔭`, the solution in `A'`, the residue field equality `κ(𝔭) = κ(𝔭')` and the congruence `a_i - b_i ∈ (𝔭')^N (A'_{𝔭'})^∧` for every `i` and every `N` — in the spelling of `StacksDraft.ArtinApproximation.ArtinApproximationGRing`, with NO carried hypotheses. The source's proof has two inputs and both are proved. The second, Algebra Lemma 00U2 (10), is `etaleDescentAlongLocalization`, from the public `AlgebraicGeometry.exists_etale_pushout_of_localization`. The first is Theorem 07QZ, `Stacks.Smoothing.exists_localEtaleSolution_of_isGRing`, itself unconditional because Popescu's Theorem 07GC is (`indSmooth_of_isRegularRingMap`, resting on Lemma 07FJ `canBeResolvedInPositiveCharacteristic`, whose λ-choice repair is due to Brian Nugent); the shape 0CAR's proof consumes it in is `localApproximationProperty`. The reduction of 0CAR to 07QZ — the base change of the system to `A_𝔭`, the descent of the solution and its equations to a principal localization, the identification of `𝔭'` and of `A'_{𝔭'}` with `S_q`, the residue field equality and the transport of the congruence — is `artinApproximationGRing_of_local`.
<<<<< END library documentation on tag 0CAR, from ApproximationGRingEtale.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0CAR, from ApproximationGRingEtale.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0CAR (Smoothing Ring Maps, Lemma 16.13.4).** Let `A` be a Noetherian ring, let `𝔭` be a prime of `A` such that `A_𝔭` is a G-ring, and let `f₁, …, f_m` be polynomials over `A` in `n` variables. If the system `f = 0` has a solution `(a₁, …, a_n)` in the completion of `A_𝔭`, then for every `N` there are an étale ring map `A → A'`, a prime `𝔭' ⊂ A'` lying over `𝔭` with `κ(𝔭) = κ(𝔭')`, and a solution `(b₁, …, b_n)` of the system in `A'` with `a_i - b_i ∈ (𝔭')^N (A'_{𝔭'})^∧`. Both inputs of the source's proof are proved: Theorem 07QZ is `localApproximationProperty` and Algebra, Lemma 00U2 (10) is `etaleDescentAlongLocalization`. -/
<<<<< END library documentation on tag 0CAR, from ApproximationGRingEtale.lean, declaration docstring (excerpt) >>>>>

## Tag 0C5U (models-lemma-recurring)

<<<<< BEGIN Stacks text as printed, tag 0C5U >>>>>
\begin{lemma}
\label{lemma-recurring}
\begin{reference}
\cite[Theorem I]{Taussky}
\end{reference}
Let $A = (a_{ij})$ be a complex $n \times n$ matrix.
\begin{enumerate}
\item If $|a_{ii}| > \sum_{j \not = i} |a_{ij}|$ for each $i$, then
$\det(A)$ is nonzero.
\item If there exists a real vector $m = (m_1, \ldots, m_n)$
with $m_i > 0$ such that $|a_{ii} m_i| > \sum_{j \not = i} |a_{ij}m_j|$
for each $i$, then $\det(A)$ is nonzero.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0C5U >>>>>

<<<<< BEGIN opening of the section that contains tag 0C5U >>>>>
\section{Linear algebra}
\label{section-linear-algebra}

\noindent
A couple of lemmas we will use later on.
<<<<< END opening of the section that contains tag 0C5U >>>>>

<<<<< BEGIN library documentation on tag 0C5U, from DiagonallyDominant.lean, module docstring (excerpt) >>>>>
/-! # Diagonally dominant symmetric matrices Let `A` be a symmetric matrix with nonnegative off-diagonal entries which is diagonally dominant relative to a strictly positive vector `m`. This file describes the kernel of `A` and shows that its quadratic form is nonpositive, with equality exactly along the line spanned by `m` when `A` has connected support. These are the linear-algebra inputs to the theory of numerical types: for a numerical type the intersection matrix is such an `A` and the multiplicity vector is such an `m`. ## Main results * `Matrix.ker_mulVecLin_eq_span_indicator`: the kernel is spanned by the weighted indicators of the isolated subsets on which diagonal dominance is an equality. Stacks states this without symmetry, and as printed it is false: `Matrix.not_forall_ker_mulVecLin_eq_span_indicator` is a counterexample. * `Matrix.dotProduct_mulVec_nonpos_of_positive_kernel`: the quadratic form of a symmetric matrix annihilating a strictly positive vector is nonpositive. * `Matrix.dotProduct_mulVec_eq_zero_iff_of_positive_kernel`: when no proper nonempty set of indices is disconnected from its complement, the zero locus of the quadratic form is the line spanned by that positive kernel vector. ## Implementation notes The finite index set of the source is an arbitrary `Fintype`, or `Fin n` where the source's enumeration is used. For a set `I` of indices the source's vector `x_I` is `Set.indicator I m`. ## References * [Stacks Project, Tag 0C5U](https://stacks.math.columbia.edu/tag/0C5U) * [Stacks Project, Tag 0C5V](https://stacks.math.columbia.edu/tag/0C5V) * [Stacks Project, Tag 0C5X](https://stacks.math.columbia.edu/tag/0C5X) -/
<<<<< END library documentation on tag 0C5U, from DiagonallyDominant.lean, module docstring (excerpt) >>>>>

## Tag 0BHL (spaces-resolve-lemma-equivalence-sequence-normalized-blowups)

<<<<< BEGIN Stacks text as printed, tag 0BHL >>>>>
\begin{lemma}
\label{lemma-equivalence-sequence-normalized-blowups}
Let $X, x_i, U_i \to X, u_i$ be as in (\ref{equation-equivalence})
and assume $f : Y \to X$ corresponds to $g_i : Y_i \to U_i$ under $F$.
Assume $X$ satisfies the equivalent conditions of
Morphisms of Spaces, Lemma \ref{spaces-morphisms-lemma-prepare-normalization}.
Then there exists a factorization
$$
Y = Z_m \to Z_{m - 1} \to \ldots \to Z_1 \to Z_0 = X
$$
of $f$ where $Z_{j + 1} \to Z_j$ is the normalized blowing up of $Z_j$
at a closed point $z_j$ lying over $\{x_1, \ldots, x_n\}$ if and only if
for each $i$ there exists a factorization
$$
Y_i = Z_{i, m_i} \to Z_{i, m_i - 1} \to \ldots \to Z_{i, 1} \to Z_{i, 0} = U_i
$$
of $g_i$ where $Z_{i, j + 1} \to Z_{i, j}$ is the normalized blowing up of
$Z_{i, j}$ at a closed point $z_{i, j}$ lying over $u_i$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0BHL >>>>>

<<<<< BEGIN opening of the section that contains tag 0BHL >>>>>
\section{Dominating by normalized blowups}
\label{section-normalized-blowups}

\noindent
In this section we prove that a modification of a surface can be dominated
by a sequence of normalized blowups in points.
<<<<< END opening of the section that contains tag 0BHL >>>>>

<<<<< BEGIN library documentation on tag 0BHL, from NormalizedBlowupsAtClosedPointsEquivalence.lean, comment on the tag attribute (excerpt) >>>>>
corrected (erratum): with X normal; false as written without it, the normalized blowup normalizes the whole space (counterexamples to both directions in the module documentation); otherwise the full statement, under the source's hypotheses
<<<<< END library documentation on tag 0BHL, from NormalizedBlowupsAtClosedPointsEquivalence.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0BHL, from NormalizedBlowupsAtClosedPointsEquivalence.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0BHL, for normal `X`.** Let `X, xᵢ, Uᵢ ⟶ X, uᵢ` be as in Stacks 0BHA and let `f : Y ⟶ X` correspond to `gᵢ : Yᵢ ⟶ Uᵢ` under the functor `F` of Stacks 0BHA. Assume that `X` satisfies the equivalent conditions of Stacks 0BB1 and that `X` is normal. Then `f` factors as `Y = Zₘ ⟶ … ⟶ Z₁ ⟶ Z₀ = X` with each `Z_{j+1} ⟶ Z_j` the normalized blowing up of `Z_j` at a closed point over `{x₁, …, xₙ}` if and only if each `gᵢ` factors as `Yᵢ = Z_{i, mᵢ} ⟶ … ⟶ Z_{i, 0} = Uᵢ` with each step the normalized blowing up at a closed point over `uᵢ`. The normality of `X` is not in the source, but the statement is false without it; see the module documentation for a counterexample to each direction. -/
<<<<< END library documentation on tag 0BHL, from NormalizedBlowupsAtClosedPointsEquivalence.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0BHL, from NormalizedBlowupsNotEtaleLocal.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0BHL is false without normality Let `X` be a decent algebraic space with pairwise distinct closed points `x₁, …, xₙ` and chosen elementary étale neighbourhoods `(Uᵢ, uᵢ) ⟶ (X, xᵢ)` (Stacks 0BH9), and let `f : Y ⟶ X` correspond to `gᵢ : Yᵢ ⟶ Uᵢ` under the equivalence `F` of Stacks 0BHA. **Stacks 0BHL** asserts that, when `X` satisfies the conditions of Stacks 0BB1, `f` is a sequence of normalized blowings up at closed points over `{x₁, …, xₙ}` if and only if every `gᵢ` is a sequence of normalized blowings up at closed points over `uᵢ`. This is false as written: a normalized blowing up normalizes the whole space, so a sequence of length at least one has a normal source, while an empty sequence is an isomorphism. Here is a counterexample to the "if" direction. Let `R = ℤ/36ℤ` and `X = Spec R`, a space with exactly two points `x₁ = (2)` and `x₂ = (3)`, at each of which the local ring (`ℤ/4ℤ`, `ℤ/9ℤ`) is not reduced. Every elementary étale neighbourhood `Uᵢ` of `xᵢ` is then not normal, its local ring at `uᵢ` being étale over that of `X` at `xᵢ`, and `Uᵢ ∖ {uᵢ}` has no points at all. Let `g₁` be the normalized blowing up of `U₁` at `u₁`, let `g₂ = id`, and let `f : Y ⟶ X` correspond to `(g₁, g₂)` under `F` (Stacks 0BHB). Both `gᵢ` are sequences as required, of lengths one and zero. But `f` is not: an empty sequence would make `f`, hence its base change `g₁`, an isomorphism, and then `U₁` would be normal like the source of `g₁`; a sequence of positive length would make `Y` normal, hence its étale base change `Y ×_X U₂ ≅ U₂` normal. ## Main results * `Stacks.Examples.NormalizedBlowupsNotEtaleLocal.exists_counterexample`: the counterexample to the "if" direction of Stacks 0BHL. * `Stac
<<<<< END library documentation on tag 0BHL, from NormalizedBlowupsNotEtaleLocal.lean, module docstring (excerpt) >>>>>

## Tag 0C5V (models-lemma-recurring-real)

<<<<< BEGIN Stacks text as printed, tag 0C5V >>>>>
\begin{lemma}
\label{lemma-recurring-real}
Let $A = (a_{ij})$ be a real $n \times n$ matrix with
$a_{ij} \geq 0$ for $i \not = j$. Let $m = (m_1, \ldots, m_n)$ be a real
vector with $m_i > 0$. For $I \subset \{1, \ldots, n\}$ let
$x_I \in \mathbf{R}^n$
be the vector whose $i$th coordinate is $m_i$ if $i \in I$
and $0$ otherwise. If
\begin{equation}
\label{equation-ineq}
-a_{ii}m_i \geq \sum\nolimits_{j \not = i} a_{ij}m_j
\end{equation}
for each $i$, then $\Ker(A)$ is the vector space
spanned by the vectors $x_I$ such that
\begin{enumerate}
\item $a_{ij} = 0$ for $i \in I$, $j \not \in I$, and
\item equality holds in (\ref{equation-ineq}) for $i \in I$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0C5V >>>>>

<<<<< BEGIN opening of the section that contains tag 0C5V >>>>>
\section{Linear algebra}
\label{section-linear-algebra}

\noindent
A couple of lemmas we will use later on.
<<<<< END opening of the section that contains tag 0C5V >>>>>

<<<<< BEGIN library documentation on tag 0C5V, from DiagonallyDominant.lean, comment on the tag attribute (excerpt) >>>>>
adds `A.IsSymm`: the printed statement is false without it; a correction
<<<<< END library documentation on tag 0C5V, from DiagonallyDominant.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C5V, from DiagonallyDominant.lean, comment on the tag attribute (excerpt) >>>>>
counterexample: the statement as printed is false without symmetry of `A`
<<<<< END library documentation on tag 0C5V, from DiagonallyDominant.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C5V, from DiagonallyDominant.lean, declaration docstring (excerpt) >>>>>
/-! # Diagonally dominant symmetric matrices Let `A` be a symmetric matrix with nonnegative off-diagonal entries which is diagonally dominant relative to a strictly positive vector `m`. This file describes the kernel of `A` and shows that its quadratic form is nonpositive, with equality exactly along the line spanned by `m` when `A` has connected support. These are the linear-algebra inputs to the theory of numerical types: for a numerical type the intersection matrix is such an `A` and the multiplicity vector is such an `m`. ## Main results * `Matrix.ker_mulVecLin_eq_span_indicator`: the kernel is spanned by the weighted indicators of the isolated subsets on which diagonal dominance is an equality. Stacks states this without symmetry, and as printed it is false: `Matrix.not_forall_ker_mulVecLin_eq_span_indicator` is a counterexample. * `Matrix.dotProduct_mulVec_nonpos_of_positive_kernel`: the quadratic form of a symmetric matrix annihilating a strictly positive vector is nonpositive. * `Matrix.dotProduct_mulVec_eq_zero_iff_of_positive_kernel`: when no proper nonempty set of indices is disconnected from its complement, the zero locus of the quadratic form is the line spanned by that positive kernel vector. ## Implementation notes The finite index set of the source is an arbitrary `Fintype`, or `Fin n` where the source's enumeration is used. For a set `I` of indices the source's vector `x_I` is `Set.indicator I m`. ## References * [Stacks Project, Tag 0C5U](https://stacks.math.columbia.edu/tag/0C5U) * [Stacks Project, Tag 0C5V](https://stacks.math.columbia.edu/tag/0C5V) * [Stacks Project, Tag 0C5X](https://stacks.math.columbia.edu/tag/0C5X) -/
<<<<< END library documentation on tag 0C5V, from DiagonallyDominant.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C5V, from DiagonallyDominant.lean, declaration docstring (excerpt) >>>>>
/-- The kernel of a symmetric matrix with nonnegative off-diagonal entries, diagonally dominant relative to a positive vector `m`, is spanned by the weighted indicator vectors of its isolated equality subsets. Stacks states 0C5V without the hypothesis `A.IsSymm`, and as printed it is false: see `Matrix.not_forall_ker_mulVecLin_eq_span_indicator`. Adding `A.IsSymm` is a correction of the printed statement, not a weakening. The proof uses symmetry just to know that `a_ji = 0` whenever `i ∈ I`, `j ∉ I` and `a_ij = 0`, so a symmetric zero pattern of `A` would already suffice. The one use of 0C5V in Stacks, the second proof of 0C5X, concerns a symmetric matrix. -/
<<<<< END library documentation on tag 0C5V, from DiagonallyDominant.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C5V, from DiagonallyDominant.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0C5V is false as printed.** Without symmetry of `A` the printed statement fails: for `A = [[-1, 1], [0, 0]]` and `m = (1, 1)` every hypothesis holds, and `I = {2}` satisfies the conditions (1) and (2) of 0C5V, but `A x_I = (1, 0) ≠ 0`. Here `Fin 2` indexes from `0`, so the source's `I = {2}` is `{1}`. The corrected statement is `Matrix.ker_mulVecLin_eq_span_indicator`, which adds `A.IsSymm`. -/
<<<<< END library documentation on tag 0C5V, from DiagonallyDominant.lean, declaration docstring (excerpt) >>>>>

## Tag 0BFZ (resolve-lemma-equivalence-sequence-normalized-blowups)

<<<<< BEGIN Stacks text as printed, tag 0BFZ >>>>>
\begin{lemma}
\label{lemma-equivalence-sequence-normalized-blowups}
Let $S, s_i, S_i$ be as in (\ref{equation-equivalence})
and assume $f : X \to S$ corresponds to $g_i : Y_i \to S_i$ under $F$.
Assume every quasi-compact open of $S$ has finitely many irreducible
components.  Then there exists a factorization
$$
X = Z_m \to Z_{m - 1} \to \ldots \to Z_1 \to Z_0 = S
$$
of $f$ where $Z_{j + 1} \to Z_j$ is the normalized blowing up of $Z_j$
at a closed point $z_j$ lying over $\{x_1, \ldots, x_n\}$ if and only if
for each $i$ there exists a factorization
$$
Y_i = Z_{i, m_i} \to Z_{i, m_i - 1} \to \ldots \to Z_{i, 1} \to Z_{i, 0} = S_i
$$
of $g_i$ where $Z_{i, j + 1} \to Z_{i, j}$ is the normalized blowing up of
$Z_{i, j}$ at a closed point $z_{i, j}$ lying over $s_i$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0BFZ >>>>>

<<<<< BEGIN opening of the section that contains tag 0BFZ >>>>>
\section{Modifying over local rings}
\label{section-modifications}

\noindent
Let $S$ be a scheme. Let $s_1, \ldots, s_n \in S$ be pairwise distinct
closed points. Assume that the open embedding
$$
U = S \setminus \{s_1, \ldots, s_n\} \longrightarrow S
$$
is quasi-compact. Denote $FP_{S, \{s_1, \ldots, s_n\}}$
the category of morphisms $f : X \to S$ of finite presentation
which induce an isomorphism $f^{-1}(U) \to U$.
Morphisms are morphisms of schemes over $S$.
For each $i$ set $S_i = \Spec(\mathcal{O}_{S, s_i})$
and let $V_i = S_i \setminus \{s_i\}$. Denote
$FP_{S_i, s_i}$ the category of
morphisms $g_i : Y_i \to S_i$ of finite presentation which induce an
isomorphism $g_i^{-1}(V_i) \to V_i$.
Morphisms are morphisms over $S_i$.
Base change defines an functor
<<<<< END opening of the section that contains tag 0BFZ >>>>>

<<<<< BEGIN library documentation on tag 0BFZ, from NormalizedPointBlowupCorrespondence.lean, module docstring (excerpt) >>>>>
/-! # Sequences of normalized point blowups under the local correspondence Let `S` be a scheme with finitely many pairwise distinct closed points `s i` whose open complement `U` has quasi-compact inclusion, and let `F` be the base-change functor of [Stacks, Tag 0BFU] from finitely presented modifications of `S` which are isomorphisms over `U` to the product of the corresponding categories over the `S_i = Spec 𝒪_{S, s i}`. [Stacks, Tag 0BFZ] asserts that, when every quasi-compact open of `S` has finitely many irreducible components, an object `f : X ⟶ S` is a finite sequence of normalized blowups at closed points lying over the `s i` if and only if each of its localizations `g i : Y i ⟶ S_i` is a finite sequence of normalized blowups at closed points lying over the closed point. As stated this is false, and this file proves both the failure and the corrected statement. * Without normality the equivalence fails. The normalized blowing up normalizes the whole blown-up scheme, so a single step changes `S` over every non-normal point, also away from the centre. `AlgebraicGeometry.not_factorsAsNormalizedPointBlowups_iff` refutes the statement under exactly its hypotheses on `S = Spec 𝔽₂ ⨿ Spec ℤ/4` with the point of `Spec 𝔽₂` distinguished: the open immersion `Spec ℤ/4 ⟶ S` is an object of the category of Tag 0BFU, its localization is empty, which is the normalized blowing up of the one-point scheme `S_1` at its point, but it is not a sequence of normalized blowups, since such a sequence is either the identity or has normal source, and `Spec ℤ/4` is not reduced. * Over a normal base the equivalence holds: `AlgebraicGeometry.FinitePresentationAwayPointsSituation.factorsAsNormalizedPointBlowups_iff`. Necessity is `factorsAsNormalizedPointBlowups_of_corresponds`. For sufficiency the local sequences are lifted one step at a time, as in the proof of Tag 0BFY: a step at a closed point of the localization at `s i` is the localization of the normalized blowing up of the current global scheme at the image of that point, and, the global scheme being normal, that step is an isomorphism over the open complement and after localization at the other points. The global sequence so obtained is compared with `X` by descent along the covering of `S` by `U` and the `S_i`, which needs no finite presentation of the stages: their normalizations need not be finite. ## Main results * `AlgebraicGeometry.FinitePresentationAwayPointsSituation.factorsAsNormalizedPointBlowups_iff`
<<<<< END library documentation on tag 0BFZ, from NormalizedPointBlowupCorrespondence.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0BFZ, from NormalizedPointBlowupCorrespondence.lean, module docstring (excerpt) >>>>>
/-- **Tag 0BFZ is false without normality.** The assertion of [Stacks, Tag 0BFZ] under exactly its hypotheses — `S, s i, S_i` as in Tag 0BFU, every quasi-compact open of `S` with finitely many irreducible components, `f : X ⟶ S` corresponding to the `g i : Y i ⟶ S_i` — fails: for `S = Spec 𝔽₂ ⨿ Spec ℤ/4` with the point of `Spec 𝔽₂` distinguished, the open immersion of `Spec ℤ/4` is an object of Tag 0BFU's category whose localization, the empty scheme, is the normalized blowing up of the one-point local scheme at its point, while it is itself no sequence of normalized blowups, every such sequence of positive length having normal source. The corrected statement is `FinitePresentationAwayPointsSituation.factorsAsNormalizedPointBlowups_iff`. -/
<<<<< END library documentation on tag 0BFZ, from NormalizedPointBlowupCorrespondence.lean, module docstring (excerpt) >>>>>

## Tag 0C1R (varieties-lemma-prepare-delta-invariant)

<<<<< BEGIN Stacks text as printed, tag 0C1R >>>>>
\begin{lemma}
\label{lemma-prepare-delta-invariant}
Let $X$ be a reduced Nagata scheme of dimension $1$. Let $\nu : X^\nu \to X$
be the normalization. Let $x \in X$ denote a closed point. Then
\begin{enumerate}
\item $\nu : X^\nu \to X$ is finite, surjective, and birational,
\item $\mathcal{O}_X \subset \nu_*\mathcal{O}_{X^\nu}$ and
$\nu_*\mathcal{O}_{X^\nu}/\mathcal{O}_X$ is a direct sum of
skyscraper sheaves $\mathcal{Q}_x$ in the singular points $x$ of $X$,
\item $A' = (\nu_*\mathcal{O}_{X^\nu})_x$ is the integral closure
of $A = \mathcal{O}_{X, x}$ in its total ring of fractions,
\item $\mathcal{Q}_x = A'/A$ has finite length equal to the
$\delta$-invariant of $X$ at $x$,
\item $A'$ is a semi-local ring which is a finite product of
Dedekind domains,
\item $A^\wedge$ is a reduced Noetherian complete
local ring of dimension $1$,
\item $(A')^\wedge$ is the integral closure of $A^\wedge$
in its total ring of fractions,
\item $(A')^\wedge$ is a finite product of
complete discrete valuation rings, and
\item $A'/A \cong (A')^\wedge/A^\wedge$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0C1R >>>>>

<<<<< BEGIN opening of the section that contains tag 0C1R >>>>>
\section{Normalization of one dimensional schemes}
\label{section-normalization-one-dimensional}

\noindent
The normalization morphism of a Noetherian scheme of dimension
$1$ has unexpectedly good properties by the Krull-Akizuki result.
<<<<< END opening of the section that contains tag 0C1R >>>>>

<<<<< BEGIN library documentation on tag 0C1R, from PrepareDeltaInvariant.lean, declaration docstring (excerpt) >>>>>
x ∈ X` a closed point, with `A = 𝒪_{X,x}` and `A' = (ν_* 𝒪_{X^ν})_x`. [Stacks, Tag 0C1R](https://stacks.math.columbia.edu/tag/0C1R) lists nine properties of this situation. This file states each of the parts (1), (2), (4), (5), (6) and (7) as one declaration; parts (3), (8) and (9) are each already stated whole by a single declaration: * (3) `AlgebraicGeometry.existsUnique_algHom_normalizationPushforwardStalk_fractionRing`; * (8) `AlgebraicGeometry.exists_pi_isDiscreteValuationRing_adicCompletion_normalizationStalk`; * (9) `existsUnique_linearEquiv_quotient_adicCompletion_normalizationPushforwardStalk`, in the namespace `Stacks.AlgebraicGeometry.NormalizationQuotient`. ## Main results * `AlgebraicGeometry.Scheme.isFinite_surjective_isBirational_normalization`: part (1). * `AlgebraicGeometry.normalizationQuotient_mono_iso_coproduct_skyscraperModule`: part (2). * `AlgebraicGeometry.normalizationQuotientStalk_finiteLength_eq_deltaInvariant`: part (4). * `AlgebraicGeometry.normalizationPushforwardStalk_semilocal_finiteProductOfDedekindDomains`: part (5). * `AlgebraicGeometry.adicCompletion_stalk_reduced_noetherian_complete_local_dim_one`: part (6). * `AlgebraicGeometry.adicCompletion_stalk_reduced_noetherian_complete_local_ringKrullDim_eq`: part (6) at every point, with `dim A^∧ = dim A ≤ 1`. * `exists_injective_range_eq_integralClosure_adicCompletion_normalizationStalk_of_isNagataScheme`: part (7), in the namespace `AlgebraicGeometry`. ## Implementation notes Parts (6) and (8), as printed in the source, are false at a closed point whose local ring has dimension zero, and such points exist: `X = Spec (k × k[t])` is reduced, Nagata and of dimension one, and the point `Spec k` is closed with local ring `A = k`. There `A^∧ = A' = (A')^∧ = k`, a field, which has dimension zero and is not a product of discrete valuation rings. Both parts are therefore stated under the hypothesis `ringKrullDim 𝒪_{X,x} = 1`, the correction the source already makes in part (8) ("if `dim(𝒪_{X,x}) = 1`"). The remaining parts hold at every point, including those. Hypotheses of the source that a part does not use are dropped, so each statement is at least as general as the corresponding part: the closedness of `x` is used by none of them, and the dimension of `X` only by parts (2), (4), (5) and (7). The normalization is formed with the finiteness of irreducible components that the Nagata hypothesis provides. The completion `(A')^∧` is the completion of `A'` along `𝔪_A A'`; as `A'` is finite over `A`, this ideal and the Jacobson radical of `A'` define the same topology. The total ring of fractions of a ring `R` is `FractionRing R`, the localization at the non-zero-divisors, and the `δ`-invariant of `X` at `x` is `Ring.deltaInvariant 𝒪_{X,x}` (Tag 0C3T). ## References * [Stacks Project, Tag 0C1R](https://stacks.math.columbia.edu/tag/0C1R) * [Stacks Project, Tag 0C3T](https://stacks.math.columbia.edu/tag/0C3T) -/
<<<<< END library documentation on tag 0C1R, from PrepareDeltaInvariant.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C1R, from PrepareDeltaInvariant.lean, module docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0C1R, part (6)**, at every point. Let `X` be a reduced Nagata scheme of dimension one, `x ∈ X` and `A = 𝒪_{X,x}`. The completion `A^∧` of `A` at its maximal ideal is a reduced Noetherian complete local ring with `dim A^∧ = dim A`; moreover `dim A ≤ 1`, with `dim A = 1` exactly when `A` is not a field. So the source's "of dimension 1" is precisely the case `dim A = 1`, the one `adicCompletion_stalk_reduced_noetherian_complete_local_dim_one` states. Part (6) as printed fails when `A` is a field, which happens at an isolated point: the scheme `X = Spec (k × k[t])` is reduced, Nagata and of dimension one, its point `Spec k` is closed, and there `A = A^∧ = k` has dimension zero. Neither closedness of `x` nor any hypothesis on `dim A` is used. -/
<<<<< END library documentation on tag 0C1R, from PrepareDeltaInvariant.lean, module docstring (excerpt) >>>>>

## Tag 09HQ (fields-lemma-characterize-normal)

<<<<< BEGIN Stacks text as printed, tag 09HQ >>>>>
\begin{lemma}
\label{lemma-characterize-normal}
Let $E/F$ be an algebraic extension of fields. Let $\overline{F}$ be an
algebraic closure of $F$. The following are equivalent
\begin{enumerate}
\item $E$ is normal over $F$, and
\item for every pair $\sigma, \sigma' \in \Mor_F(E, \overline{F})$ we
have $\sigma(E) = \sigma'(E)$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 09HQ >>>>>

<<<<< BEGIN opening of the section that contains tag 09HQ >>>>>
\section{Normal extensions}
\label{section-normal}

\noindent
Let $P \in F[x]$ be a nonconstant polynomial over a field $F$. We say $P$
{\it splits completely into linear factors over $F$} or
{\it splits completely over $F$} if there exist
$c \in F^*$, $n \geq 1$, $\alpha_1, \ldots, \alpha_n \in F$ such that
$$
P = c(x - \alpha_1) \ldots (x - \alpha_n)
$$
in $F[x]$. Normal extensions are defined as follows.
<<<<< END opening of the section that contains tag 09HQ >>>>>

<<<<< BEGIN library documentation on tag 09HQ, from NormalEmbeddingsSeparable.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 09HQ**, in the corrected form recorded as a Stacks erratum (missing hypothesis). Let `E/F` be a *separable* algebraic extension of fields and `F̄` an algebraic closure of `F`. Then `E` is normal over `F` if and only if `σ(E) = σ'(E)` for every pair `σ, σ' ∈ Mor_F(E, F̄)`. As printed, the equivalence is asserted for every algebraic extension. The implication (2) ⟹ (1) fails for inseparable extensions, by `Stacks.Fields.not_normal_of_forall_fieldRange_eq`: let `F = 𝔽_p(t)` and `E = F(s)` with `s ^ p = t`. Since `X ^ p - t = (X - s) ^ p` has the single root `s` in `F̄`, the set `Mor_F(E, F̄)` has exactly one element, and (2) holds trivially. But `E` is not normal over `F`: the minimal polynomial `X ^ p - t` of `s` does not split into distinct linear factors over `E`, having only the one root `s` there. The direction (1) ⟹ (2) is correct as printed and needs no separability. -/
<<<<< END library documentation on tag 09HQ, from NormalEmbeddingsSeparable.lean, declaration docstring (excerpt) >>>>>

