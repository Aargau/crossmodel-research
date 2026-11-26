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

Tags in this packet, in order: 0A3H, 0AAH, 0AFD, 0AFJ, 0AVS, 0AW0, 0AYG, 0B5J, 0B61, 0BBJ, 0BMA, 0C2N, 0C6R, 0C6S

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

## Tag 0AAH (algebra-definition-module-CM)

<<<<< BEGIN Stacks text as printed, tag 0AAH >>>>>
\begin{definition}
\label{definition-module-CM}
Let $R$ be a Noetherian ring. Let $M$ be a finite $R$-module.
We say $M$ is {\it Cohen-Macaulay} if $M_\mathfrak p$ is a Cohen-Macaulay
module over $R_\mathfrak p$ for all primes $\mathfrak p$ of $R$.
\end{definition}
<<<<< END Stacks text as printed, tag 0AAH >>>>>

<<<<< BEGIN opening of the section that contains tag 0AAH >>>>>
\section{Cohen-Macaulay modules}
\label{section-CM}

\noindent
Here we show that Cohen-Macaulay modules have good properties. We postpone
using Ext groups to establish the connection with duality and so on.
<<<<< END opening of the section that contains tag 0AAH >>>>>

<<<<< BEGIN library documentation on tag 0AAH, from RegularSequenceExtension.lean, declaration docstring (excerpt) >>>>>
/-! # Cohen-Macaulay modules This file develops Stacks project section 10.103 (`00N2`), *Cohen-Macaulay modules*. Throughout the local part, `R` is a Noetherian local ring with maximal ideal `m` and `M` is a finite (i.e. finitely generated) `R`-module. We write `Supp M` for `Module.support R M`, `dim (Supp M)` for `Module.supportDim R M = krullDim (Supp M)`, and `depth M` for `Module.depthSup R m M`. ## Definitions The defining notion of the section, Stacks `00N3` (`M` is Cohen-Macaulay if `dim (Supp M) = depth M`), is `IsCohenMacaulayModule`, from `StacksFrontier.RingTheory.CohenMacaulay.Defs` (with `Module.depthSup` from `StacksFrontier.RingTheory.Depth.Defs.Defs`). * `IsMaximalCohenMacaulayModule` : the equation `depthSup M = dim R`, which is Stacks `00NF` (`Module.IsMaximalCohenMacaulay`) for `M ≠ 0` (`isMaximalCohenMacaulayModule_iff_isMaximalCohenMacaulay`) but differs from it at `M = 0`. * `IsLocallyCohenMacaulayModule` : Stacks `0AAH`, the notion for a Noetherian ring that need not be local: `M_p` is a Cohen-Macaulay `R_p`-module for every prime `p` in `Supp M`. The source says "for all primes"; see the declaration's docstring for why that wording is an erratum. ## Main results * `isCohenMacaulayModule_iff_supportDim_eq_depth` and `IsCohenMacaulayModule.supportDim_eq_depth` : the `dim (Supp M) = depth M` orientation of the definition, together with `IsCohenMacaulayModule.nontrivial` and the bridge `IsCohenMacaulayModule.isCohenMacaulay` to the local-ring spelling `IsCohenMacaulay` of Stacks Tag 00N6, which carries `[Nontrivial M]` as an instance hypothesis. * `depthSup_le_supportDim` : `depthSup M ≤ dim (Supp M)` for a Noetherian local ring, the `Module.depthSup` reading of Stacks `00LK`. The `Module.depth` reading, in full generality, is `Module.depth_le_supportDim` in `StacksFrontier.RingTheory.Depth.Dimension`. * `isSMulRegular_and_isCohenMacaulayModule_quotSMulTop_of_supportDim_drop` : Stacks `00N5`. * `isCohenMacaulayModule_iff_isCohenMacaulayModule_quotSMulTop` : Stacks `0C6G`. * `coheight_eq_supportDim_of_mem_associatedPrimes_of_isCohenMacaulayModule` : Stacks `0BUS`. ## Implementation notes * `dim (Supp M ∩ V(g))` of the Stacks text is rendered as `Module.supportDim R (QuotSMulTop g M)`. These agree because `Supp (M/gM) = Supp M ∩ V(g)` for finite `M` (`Module.support_quotSMulTop`), and the quotient form is the one all the ambient draft lemmas are stated in. * `dim (R/p)` of the Stacks text is rendered as `Order.coheight p` in `PrimeSpectrum R`. * Support dimensions live in `WithBot ℕ∞` and depths in `ℕ∞`. Because every finite module over a Noetherian local ring has finite support dimension and depth, the arguments below extract natural numbers (via `exists_supportDim_eq_natCast` and `depth_ne_top`) before doing arithmetic, which avoids reasoning about `⊥` and `⊤`. ## References Stacks project, tags `00N3`, `00N5
<<<<< END library documentation on tag 0AAH, from RegularSequenceExtension.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AAH, from RegularSequenceExtension.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0AAH.** Let `R` be a Noetherian ring, not necessarily local, and let `M` be a finite `R`-module. Then `M` is *Cohen-Macaulay* if `M_p` is a Cohen-Macaulay `R_p`-module for every prime `p` in the support of `M`. The name records that this is a condition imposed at the points of `Spec R`; the Stacks project calls it simply "Cohen-Macaulay", which in this repository is already the name of the local notion `IsCohenMacaulayModule`. **Erratum in the source.** Stacks 0AAH literally reads "for all primes `p` of `R`". Taken literally that wording is mathematically inconsistent, because at a prime `p ∉ Supp M` the localization `M_p` is the zero module, and the zero module is *not* Cohen-Macaulay: with `IsCohenMacaulayModule R M ↔ depthSup R 𝔪 M = (krullDim (Module.support R M) : WithBot ℕ∞)`, the right-hand side is `⊥` for the zero module (its support is empty) while the left-hand side is a coercion from `ℕ∞` and so is never `⊥`. A literal all-primes reading would therefore be satisfied by no module except those of full support, which is plainly not the notion 0AAH intends. This definition quantifies over `Module.support R M` deliberately, which is the intended content of 0AAH. The restriction is a correction of the source's wording, not a narrowing of the formalization: the class of modules defined here is exactly the class 0AAH describes. -/
<<<<< END library documentation on tag 0AAH, from RegularSequenceExtension.lean, module docstring (excerpt) >>>>>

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

<<<<< BEGIN library documentation on tag 0AFD, from HomStackSeparatedTargetCriterionUnconditional.lean, module docstring (excerpt) >>>>>
) needs. * **The Hom-stack of the example is not algebraic.** If `Mor 𝒴 𝒵` were algebraic, every formal object of it would be effective by Stacks 07X8 of this library, `Deformation.Artin.FormalObject.isEffective_of_isAlgebraicStack_of_isFiberedInGroupoids`; the input `hξ` is a formal object of `Mor 𝒴 𝒵` that is not effective. Nothing among the inputs asserts that the criterion fails, that `𝒵` is separated, or that any Hom-stack is non-algebraic. This library defines the Hom-stack `Mor_S(X, 𝒵)` from an object `X` of the site (`AlgebraicGeometry.Stack.homStack`, whose instance `Mor_S(X, [S/A])` is the subject of Stacks 0AFB and Stacks 0AFC in `StacksFrontier.Examples.Stacks.NonAlgebraicHomStack.Main`), but no Hom-stack `Mor_S(𝒴, 𝒵)` of two algebraic stacks. The criterion is therefore stated for an arbitrary assignment `Mor` of a based category over the site to a pair of algebraic stacks, and the input `hξ` is what pins that assignment to the source's example; for `Mor_S(X, [S/A])` such a non-effective formal object is produced by the proof of Stacks 0AFB, `Stacks.Examples.NonAlgebraicHomStack.Situation.exists_not_restriction_homStackClassifyingStack`, from the identification of the fibre categories of the Hom-stack with groupoids of fppf `A₀`-torsors. See the module documentation of `StacksFrontier.Examples.Stacks.NonAlgebraicHomStack`. The bibliographic content of the remark — that Stacks 0AFC contradicts [Theorem 1.1, AokiHomStacks], that the same problem is mentioned in the Erratum, and that it is the Erratum which goes on to assert the separated-target criterion — is not formalized. Only the mathematical assertion the remark makes about that criterion is, and the citation is recorded here. ## Which separatedness The source's *separated* is unqualified, which is the absolute notion of Stacks 050D part (7), and that is the notion used here: it makes the refuted criterion weaker and so the refutation stronger than it would be with separatedness over the base. Reaching the absolute notion from the one over the base needs separatedness of the algebraic stack of the base scheme of the site, which holds because `S = Spec k⟦t⟧` is affine (`AlgebraicGeometry.Stack.isAbsolutelySeparated_schemeStack_of_isAffine`). ## References * [Stacks Project, Tag 0AFC](https://stacks.math.columbia.edu/tag/0AFC) * [Stacks Project, Tag 0AFD](https://stacks.math.columbia.edu/tag/0AFD) * [Stacks Project, Tag 050D](https://stacks.math.columbia.edu/tag/050D) * [Stacks Project, Tag 07X8](https://stacks.math.columbia.edu/tag/07X8) * [Stacks Project, Tag 0DTY](https://stacks.math.columbia.edu/tag/0DTY) -/
<<<<< END library documentation on tag 0AFD, from HomStackSeparatedTargetCriterionUnconditional.lean, module docstring (excerpt) >>>>>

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

## Tag 0AVS (divisors-lemma-isom-depth-2-torsion-free)

<<<<< BEGIN Stacks text as printed, tag 0AVS >>>>>
\begin{lemma}
\label{lemma-isom-depth-2-torsion-free}
Let $X$ be an integral locally Noetherian scheme. Let
$\varphi : \mathcal{F} \to \mathcal{G}$ be a map of
quasi-coherent $\mathcal{O}_X$-modules. Assume $\mathcal{F}$ is coherent,
$\mathcal{G}$ is torsion free, and that for every $x \in X$ one of the
following happens
\begin{enumerate}
\item $\mathcal{F}_x \to \mathcal{G}_x$ is an isomorphism, or
\item $\text{depth}(\mathcal{F}_x) \geq 2$.
\end{enumerate}
Then $\varphi$ is an isomorphism.
\end{lemma}
<<<<< END Stacks text as printed, tag 0AVS >>>>>

<<<<< BEGIN opening of the section that contains tag 0AVS >>>>>
\section{Torsion free modules}
\label{section-torsion-free}

\noindent
This section is the analogue of
More on Algebra, Section \ref{more-algebra-section-torsion-flat}
for quasi-coherent modules.
<<<<< END opening of the section that contains tag 0AVS >>>>>

<<<<< BEGIN library documentation on tag 0AVS, from Reflexive.lean, module docstring (excerpt) >>>>>
/-! # An isomorphism criterion for a map to a torsion-free sheaf Let `F ⟶ G` be a map of quasi-coherent modules on an integral locally Noetherian scheme, with `F` coherent and `G` torsion free. If at every point the map on stalks is an isomorphism, or the stalk of `F` has depth at least two and the point is not associated to `G`, then the map is an isomorphism. This is Tag 0AVS, with alternative (2) in the form Tag 0AV8 gives it. ## Main results * `AlgebraicGeometry.isIso_of_stalk_isIso_or_depth_two_and_not_associated_of_isTorsionFree` carries Tag 0AVS. * `AlgebraicGeometry.isIso_of_stalk_isIso_or_depth_two_of_isTorsionFree` is the form in which the generic point is handled by a hypothesis on the map rather than by the clause on associated points, and `AlgebraicGeometry.isIso_of_stalk_isIso_or_depth_two_of_isTorsionFree_of_nontrivial_genericStalk` is that form with the generic-point condition replaced by `F_η ≠ 0`, which implies it. * `AlgebraicGeometry.exists_counterexample_to_displayed_statement_of_tag_0AVS` and `AlgebraicGeometry.exists_counterexample_to_displayed_statement_of_tag_0AVS_specInt` are the counterexample to the statement of Tag 0AVS as displayed, the second on `Spec ℤ` with `G = 𝒪_X`. ## Implementation notes The stalk map is the morphism of additive groups induced by the sheaf map, and the source stalk carries its canonical module structure over the local ring. The point of the proof is that a torsion-free quasi-coherent sheaf on an integral scheme has no associated point other than the generic point: that is `eq_genericPoint_of_isAssociatedPoint_of_isTorsionFree` below, with `associatedPrime_eq_bot_of_isTorsionFree` as its algebraic form. So at every point other than the generic one the clause `x ∉ Ass(G)` of alternative (2) of `isIso_of_stalk_isIso_or_depth_two_and_not_associated` (Tag 0AVM) holds of itself, which is why the theorem carrying Tag 0AVS asks for it only at the generic point, and the criterion of that theorem then applies. **The form of alternative (2).** Tag 0AVS is proved in the source by "a translation of More on Algebra, Lemma 0AV9 into the language of schemes", Tag 0AV9 by "a special case of Lemma 0AV8", and the alternative (2) of Tag 0AV8 reads `depth(M_p) ≥ 2` **and** `p ∉ Ass(N)`. That clause is the one the theorem here uses, and it cannot be dropped: alternative (2) of Tag 0AVS as displayed, taken alone, holds vacuously on the zero sheaf, since the depth of the zero module along any ideal is `⊤` by `Module.depth_eq_top_of_subsingleton` (`StacksFrontier/RingTheory/Depth/Defs/Defs.lean:80`), the convention Tag 00LI fixes ("if `IM = M` we set `depth_I(M) = ∞`"). So for `F = 0` and `G` any nonzero torsion-free sheaf — say `𝒪_X` on `Spec ℤ` — `F` is coherent, `G` is torsion free, every source stalk has depth `⊤`, and `0 ⟶ G` is not an iso
<<<<< END library documentation on tag 0AVS, from Reflexive.lean, module docstring (excerpt) >>>>>

## Tag 0AW0 (dualizing-lemma-divide-by-torsion)

<<<<< BEGIN Stacks text as printed, tag 0AW0 >>>>>
\begin{lemma}
\label{lemma-divide-by-torsion}
Let $A$ be a ring and let $I \subset A$ be a finitely generated ideal.
Let $M$ be an $A$-module. Let $Z = V(I)$.
Then $H^0_I(M) = H^0_Z(M)$. Let $N$ be the common value and
set $M' = M/N$. Then
\begin{enumerate}
\item $H^0_I(M') = 0$ and $H^p_I(M) = H^p_I(M')$ and $H^p_I(N) = 0$
for all $p > 0$,
\item $H^0_Z(M') = 0$ and $H^p_Z(M) = H^p_Z(M')$ and $H^p_Z(N) = 0$
for all $p > 0$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0AW0 >>>>>

<<<<< BEGIN opening of the section that contains tag 0AW0 >>>>>
\section{Depth}
\label{section-depth}

\noindent
In this section we revisit the notion of depth introduced in
Algebra, Section \ref{algebra-section-depth}.
<<<<< END opening of the section that contains tag 0AW0 >>>>>

<<<<< BEGIN library documentation on tag 0AW0, from TorsionQuotientCounterexample.lean, declaration docstring (excerpt) >>>>>
 Let `A` be a ring, `I ⊆ A` a finitely generated ideal and `N` an `I`-power-torsion `A`-module. Part (1) of [Stacks, Tag 0AW0] asserts, for every such `A`, that `H^p_I(N) = 0` for all `p > 0`, where `H^p_I` is the cohomology of the derived `I`-power-torsion functor `RΓ_I : D(A) ⥤ D(I^∞-torsion)` of [Stacks, Tag 0A6L]. This file proves that this vanishing forces the comparison maps `Extⁿ_{I^∞-torsion}(M, N) ⟶ Extⁿ_A(M, N)` to be bijective for every `I`-power-torsion `M` and every `n`, and deduces from part (3) of [Stacks, Tag 0A6P] that the higher-degree assertions of part (1) of Tag 0AW0 are false for a suitable principal ideal of a non-Noetherian ring. Over a Noetherian ring they hold: that is the corrected form, `Stacks.Duality.localCohomology_divide_by_torsion`. ## Main results * `Stacks.Duality.bijective_mapExt_of_isZero_idealLocalCohomology` — if `H^p_I(N) = 0` for all `p > 0`, the inclusion of `I`-power-torsion modules is bijective on `Extⁿ(M, N)` for all torsion `M` and all `n`. * `Stacks.Duality.exists_not_isZero_idealLocalCohomology_primaryComponent` — the clause `H^p_I(N) = 0` (`p > 0`, `N = M[I^∞]`) of part (1) of Tag 0AW0 fails for some ring. * `Stacks.Duality.exists_not_isIso_idealLocalCohomology_map_mkQ` — the clause `H^p_I(M) = H^p_I(M/M[I^∞])` (`p > 0`) of part (1) of Tag 0AW0 fails for some ring. * `Stacks.Duality.localCohomology_divide_by_torsion_corrected_and_counterexample` — the whole of Tag 0AW0 as corrected, together with the two counterexamples to the printed form. ## Implementation notes The argument: the vanishing and the degree-zero identification `H^0_I(N) = N[I^∞] = N` make the counit `ι(RΓ_I(N)) ⟶ N` of the adjunction `ι ⊣ RΓ_I` an isomorphism, since it is one on every cohomology module. The triangle identity then makes the unit `N ⟶ RΓ_I(ι N)` an isomorphism, the derived inclusion `ι` reflecting isomorphisms, and so `ι` is bijective on morphisms into `N`, hence, after shifting, on `Hom(M, N[n]) = Extⁿ(M, N)`. Part (3) of Tag 0A6P, `Dualizing.exists_not_surjective_mapExt_two_powerTorsionModule`, gives torsion modules `M`, `N` over the square-zero extension `ℤ ⋉ (ℚ/ℤ)` with the ideal `(2)` for which this fails in degree two. ## References * [Stacks Project, Tag 0AW0](https://stacks.math.columbia.edu/tag/0AW0) * [Stacks Project, Tag 0A6L](https://stacks.math.columbia.edu/tag/0A6L) * [Stacks Project, Tag 0A6P](https://stacks.math.columbia.edu/tag/0A6P) * [Stacks Project, Tag 0955](https://stacks.math.columbia.edu/tag/0955) -/
<<<<< END library documentation on tag 0AW0, from TorsionQuotientCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AW0, from TorsionQuotient.lean, declaration docstring (excerpt) >>>>>
primaryComponent`, `Stacks.Duality.supportLocalCohomology_quotient_map_higher` — two of the three assertions of part (2); the first is an alias of `Stacks.Duality.supportLocalCohomology_torsion_higher`, which carries the tag for that clause. The remaining one, the degree-zero vanishing, is `Stacks.Duality.supportLocalCohomology_quotient_zero`. * `Stacks.Duality.localCohomology_divide_by_torsion` — **the whole of Stacks 0AW0**: the conjunction of the preamble with the three assertions of part (1) and the three of part (2), carrying the Noetherian hypothesis discussed below. The eight declarations it conjoins are the seven above and `Stacks.Duality.supportLocalCohomology_quotient_zero`; the tag for each clause is carried by that declaration (for the alias, by the theorem it names), and the five that do not need the Noetherian hypothesis continue to be stated without it. ## Implementation notes The source states the equalities `H^p_I(M) = H^p_I(M')` and `H^p_Z(M) = H^p_Z(M')`; these are recorded as the statement that the map induced by the quotient map `M ⟶ M'` is an isomorphism, which is the content of the long exact sequence argument the source gives. The two degree-zero statements and all of part (2) hold over an arbitrary ring with `I` finitely generated. The two higher-degree statements of part (1) carry the additional hypothesis that `A` is Noetherian, which the source does not have. **This is an error in the Stacks Project** (entry 0AW0(1) of `errata.md`). The hypothesis cannot be dropped: without it the source's assertion is false, by the argument below, which reduces it to a statement that part (3) of [Stacks, Tag 0A6P] refutes. The counterexample is formalized in `StacksFrontier.RingTheory.Dualizing.TorsionQuotientCounterexample`, as `Stacks.Duality.exists_not_isZero_idealLocalCohomology_primaryComponent` and `Stacks.Duality.exists_not_isIso_idealLocalCohomology_map_mkQ`; the corrected statement together with the counterexample is `Stacks.Duality.localCohomology_divide_by_torsion_corrected_and_counterexample` there. `RΓ_I` is the right adjoint of the inclusion `D(I^∞-torsion) ⟶ D(A)` of [Stacks, Tag 0A6L], so `H^p_I(N) = 0` for all `p > 0` and an `I`-power-torsion module `N` says exactly that the counit `RΓ_I(N) ⟶ N` is invertible — the degree-zero clause below already identifies `H^0_I(N)` with `N` compatibly with the map to `N`. This is the module case of part (1) of [Stacks, Tag 0955], stated there for Noetherian rings only and in the library — tagged, and for every object with `I`-power-torsion cohomology — as `Dualizing.TorsionCounit.isIso_derivedPowerTorsionCounit_app`, which is what the proofs below appeal to. Invertibility of that counit forces the unit `N ⟶ RΓ_I(N)` of `D(I^∞-torsion)` to be invertible as well — the triangle identity exhibits it as the inverse of the counit, and the inclusion is conservative — and hence forces `Ext²_{D(I^∞-torsion)}(M, N) ⟶ Ext²_A(M, N)` to be bijective for every `I`-power-torsion `M`, since the triangle identity identifies that composite of the unit with the adjunction isomorphism as the map induced by the inclusion. Part (3) of [Stacks, Tag 0A6P] says that this map is not surjective in gener
<<<<< END library documentation on tag 0AW0, from TorsionQuotient.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AW0, from TorsionQuotientCounterexample.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0AW0, corrected, with the counterexample to the printed form.** Let `A` be a ring, `I ⊆ A` a finitely generated ideal, `M` an `A`-module and `Z = V(I)`. Then `H^0_I(M) = H^0_Z(M)`, the common value `N` being the `I`-power-torsion submodule `M[I^∞]` (both identifications compatible with the canonical maps down to `M`), and, writing `M' = M/N`, 1. `H^0_I(M') = 0`, and, when `A` is Noetherian, `H^p_I(M) = H^p_I(M')` and `H^p_I(N) = 0` for all `p > 0`; 2. `H^0_Z(M') = 0`, `H^p_Z(M) = H^p_Z(M')` and `H^p_Z(N) = 0` for all `p > 0`. The source states the two positive-degree assertions of part (1) for every ring. They fail in that generality: the last two conjuncts exhibit a ring, a principal ideal, a module and a positive degree for which `H^p_I(M[I^∞]) ≠ 0`, and likewise one for which the quotient map `M ⟶ M/M[I^∞]` is not an isomorphism on `H^p_I`. Everything else is stated, and holds, over an arbitrary ring. -/
<<<<< END library documentation on tag 0AW0, from TorsionQuotientCounterexample.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AW0, from TorsionQuotient.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0AW0, the preamble and both parts.** Let `A` be a ring, let `I ⊆ A` be a finitely generated ideal, let `M` be an `A`-module and let `Z = V(I)`. Then `H^0_I(M) = H^0_Z(M)`; the common value `N` is the `I`-power-torsion submodule `M[I^∞]`, both identifications being compatible with the canonical maps down to `M`; and, writing `M' = M/N`, 1. `H^0_I(M') = 0`, `H^p_I(M) = H^p_I(M')` and `H^p_I(N) = 0` for all `p > 0`; 2. `H^0_Z(M') = 0`, `H^p_Z(M) = H^p_Z(M')` and `H^p_Z(N) = 0` for all `p > 0`. The two higher-degree clauses of part (1) carry the hypothesis that `A` is Noetherian, which the source does not have, so this conjunction carries it too. That hypothesis cannot be dropped: part (3) of [Stacks, Tag 0A6P] refutes those two clauses for a finitely generated ideal of a non-Noetherian ring, by the argument in the module docstring. Everything else here — the preamble and the whole of part (2) — holds over an arbitrary ring, and is stated that way by the eight declarations this conjoins, each of which carries the tag for its own clause; they are listed in the module docstring and in that of `StacksFrontier.AlgebraicGeometry.Duality.DivideByTorsion`. The same statement over an arbitrary ring, with the Noetherian hypothesis attached to those two clauses alone, conjoined with the counterexamples to them, is `Stacks.Duality.localCohomology_divide_by_torsion_corrected_and_counterexample`. -/
<<<<< END library documentation on tag 0AW0, from TorsionQuotient.lean, module docstring (excerpt) >>>>>

## Tag 0AYG (spaces-morphisms-lemma-normalization-generic)

<<<<< BEGIN Stacks text as printed, tag 0AYG >>>>>
\begin{lemma}
\label{lemma-normalization-generic}
Let $S$ be a scheme. Let $f : Y \to X$ be a quasi-compact and quasi-separated
morphism of schemes. Let $X' \to X$ be the normalization of $X$ in $Y$.
If $x' \in |X'|$ is a point of codimension $0$
(Properties of Spaces, Definition
\ref{spaces-properties-definition-dimension-local-ring}), then
$x'$ is the image of some $y \in |Y|$ of codimension $0$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0AYG >>>>>

<<<<< BEGIN opening of the section that contains tag 0AYG >>>>>
\section{Relative normalization of algebraic spaces}
\label{section-normalization-X-in-Y}

\noindent
This section is the analogue of
Morphisms, Section \ref{morphisms-section-normalization-X-in-Y}.
<<<<< END opening of the section that contains tag 0AYG >>>>>

<<<<< BEGIN library documentation on tag 0AYG, from NormalizationInQcqsCodimensionZero.lean, module docstring (excerpt) >>>>>
/-! # Codimension-zero points of the normalization of an algebraic space in another Let `f : Y ⟶ X` be a quasi-compact and quasi-separated morphism of algebraic spaces over `S` and let `Y ⟶ X' ⟶ X` be the normalization of `X` in `Y` (Stacks 0822). Stacks 0AYG says that every point `x'` of `|X'|` of codimension `0` (Stacks 04NA) is the image of a point of `|Y|` of codimension `0`. This file proves it at exactly these hypotheses. ## Main results * `AlgebraicGeometry.Space.closure_range_pointsMap_eq_univ_of_isRelativeNormalization`: the morphism to the normalization has dense image when it is quasi-compact. * `AlgebraicGeometry.Space.exists_localRingDimension_eq_zero_pointsMap_toNormalizationInQcqs`: **Stacks 0AYG.** ## Implementation notes The printed statement of Stacks 0AYG says "morphism of schemes", but the lemma sits in the section on relative normalization of algebraic spaces, refers to `|X'|`, `|Y|` and to the codimension of points of algebraic spaces (Stacks 04NA), and its proof uses an étale chart of `Y`; the scheme case is Stacks 0AXP. The word is read as "algebraic spaces", as recorded in `errata.md`. Codimension `0` is `AlgebraicGeometry.Space.localRingDimension B S hS x = 0`, the dimension of the local ring of Stacks 04NA. The source reduces to an affine `X` by Stacks 0ABP and argues with the minimal primes of the integral closure `A'`. The proof here works on an affine étale chart `W ⟶ X'` at `x'` instead. The morphism `f' : Y ⟶ X'` is quasi-compact and its image is dense: the scheme-theoretic image of `f'` is a closed subspace through which `f` factors integrally, so the universal property of the normalization (Stacks 0823) makes it all of `X'`. The preimage of a dense set under the open map `|W| → |X'|` is dense, so for an affine étale surjective chart `V` of the quasi-compact space `Y ×_{X'} W` the morphism of affine schemes `V ⟶ W` is dominant. The point of `W` above `x'` is the generic point of an irreducible component (Stacks 0BAQ), hence the image of a generic point `v₀` of `V`, and the image `y` of `v₀` in `Y` has codimension `0`, `V ⟶ Y` being étale. ## References * [Stacks Project, Tag 0AYG](https://stacks.math.columbia.edu/tag/0AYG) * [Stacks Project, Tag 0AXP](https://stacks.math.columbia.edu/tag/0AXP) * [Stacks Project, Tag 0823](https://stacks.math.columbia.edu/tag/0823) * [Stacks Project, Tag 04NA](https://stacks.math.columbia.edu/tag/04NA) * [Stacks Project, Tag 0BAQ](https://stack
<<<<< END library documentation on tag 0AYG, from NormalizationInQcqsCodimensionZero.lean, module docstring (excerpt) >>>>>

## Tag 0B5J (constructions-lemma-d-uple)

<<<<< BEGIN Stacks text as printed, tag 0B5J >>>>>
\begin{lemma}
\label{lemma-d-uple}
Let $S$ be a graded ring. Let $d \geq 1$. Set $S' = S^{(d)}$ with notation
as in Algebra, Section \ref{algebra-section-graded}. Set
$X = \text{Proj}(S)$ and $X' = \text{Proj}(S')$. There is a canonical
isomorphism $i : X \to X'$ of schemes such that
\begin{enumerate}
\item for any graded $S$-module $M$ setting $M' = M^{(d)}$,
we have a canonical isomorphism $\widetilde{M} \to i^*\widetilde{M'}$,
\item we have canonical isomorphisms
$\mathcal{O}_{X}(nd) \to i^*\mathcal{O}_{X'}(n)$
\end{enumerate}
and these isomorphisms are compatible with the multiplication maps
of Lemma \ref{lemma-widetilde-tensor} and hence with the maps
(\ref{equation-multiply}),
(\ref{equation-multiply-on-sheaf}),
(\ref{equation-global-sections}),
(\ref{equation-global-sections-module}),
(\ref{equation-multiply-more-generally}), and
(\ref{equation-global-sections-more-generally}) (see proof for precise
statements.
\end{lemma}
<<<<< END Stacks text as printed, tag 0B5J >>>>>

<<<<< BEGIN opening of the section that contains tag 0B5J >>>>>
\section{Functoriality of Proj}
\label{section-functoriality-proj}

\noindent
A graded ring map $\psi : A \to B$ does not always give rise to a morphism of
associated projective homogeneous spectra. The reason is that
the inverse image $\psi^{-1}(\mathfrak q)$
of a homogeneous prime $\mathfrak q \subset B$ may
contain the irrelevant prime $A_{+}$ even if $\mathfrak q$ does not
contain $B_{+}$.
The correct result is stated as follows.
<<<<< END opening of the section that contains tag 0B5J >>>>>

<<<<< BEGIN library documentation on tag 0B5J, from ProjVeroneseStatement.lean, module docstring (excerpt) >>>>>
precise form the source leaves to its proof and then omits. Each is the square in which the isomorphisms of (1) and (2) carry the map on `X'` to the map on `X`: * (01MO) `𝒪_X(nd) ⊗ 𝒪_X(md) ⟶ 𝒪_X((n+m)d)` against `𝒪_{X'}(n) ⊗ 𝒪_{X'}(m) ⟶ 𝒪_{X'}(n+m)`, through (2) and Tag 01CD (`veroneseTwistMulCompatibility`); * (03GJ) `𝒪_X(nd) ⊗ ℱ(md) ⟶ ℱ((n+m)d)` against `𝒪_{X'}(n) ⊗ ℱ'(m) ⟶ ℱ'(n+m)` for every `𝒪_{X'}`-module `ℱ'` and `ℱ = i^*ℱ'`, through (2), its transport `veroneseTwistedModuleIso : ℱ(md) ≅ i^*(ℱ'(m))` and Tag 01CD (`veroneseTwistSheafMulCompatibility`); * (01MP) the graded ring map `S → ⨁ₙ Γ(X, 𝒪_X(n))` in degree `nd` against `S' → ⨁ₙ Γ(X', 𝒪_{X'}(n))` in degree `n`, through (2) on global sections (`veroneseGlobalSectionsRingMapCompatibility`); * (03GK) the products of global sections of `𝒪(nd)` and `ℱ(md)`, which define the module structure of Tag 03GK, against those of `𝒪'(n)` and `ℱ'(m)` (`veroneseMultiplyHomogeneousSectionsCompatibility`, for all integers `n`; for `n ≥ 0` these are the products of Tag 03GK by `multiplyHomogeneousSections_eq_prime`); * (01MQ) `M̃ ⊗ 𝒪_X(nd) ⟶ M(nd)~` against `M'~ ⊗ 𝒪_{X'}(n) ⟶ M'(n)~`, through (1) for `M` and for `M(nd)` (followed by `M(nd)' = M'(n)`), (2) and Tag 01CD (`veroneseModuleTwistCompatibility`); * (01MR) the graded module map `M → ⨁ₙ Γ(X, M(n)~)` in degree `nd` against `M' → ⨁ₙ Γ(X', M'(n)~)` in degree `n`, through `M(nd)~ ≅ i^*(M'(n)~)`, for a module in any universe (`veroneseGlobalSectionsModuleMapCompatibilityAny`). ## An erratum in the source's proof The source argues conjunct 5 from the assertion that `M' ⊗_{S'} N' = (M ⊗_S N)⁽ᵈ⁾` "as can be verified directly from the definitions". That is false: `Stacks.Veronese.not_injective_veroneseTensorMap` proves that the comparison `c = Stacks.Veronese.veroneseTensorMap` — the very map along the lower edge of conjunct 5 — is not injective at `S = k[x, y]`, `d = 2`, `M = N = S(1)`, killing the nonzero element `x ⊗ y - y ⊗ x` of degree zero (in that degree `c` is the multiplication `S₁ ⊗_k S₁ ⟶ S₂`, `Stacks.Veronese.not_injective_multiplicationDegreeOne`); so the square the source draws does not even typecheck as drawn. The square does commute with the canonical comparison `c : M' ⊗_{S'} N' ⟶ (M ⊗_S N)'` inserted along its lower edge: over every standard open `D₊(f) = i⁻¹ D₊(f ᵈ)` both of its composites send `m / f^(pd) ⊗ n / f^(qd)` to `c(m ⊗ n) / (f ᵈ)^(p+q)`. That is how conjunct 5 is stated here, and `Stacks.Veronese.veroneseLocalizedModuleFun_veroneseTensorMap_mk` is the identity of fractions that makes it work. The defect is in the source's argument, not in its statement. ## Universes The graded ring lives in `Type u` and a graded module in `Type v`, independently. For a module in `Type v` the associated sheaves on `Proj S` and on `Proj S'` have their sections in `Type (max u v)`, and the pullback `i^*` of conjunct 3 is `SheafOfModules.pullback.{max u v}`, the left adjoint of the pushforward of such sheaves along `i` (`AlgebraicGeometry.Scheme.Hom.pushforward_isRightAdjoint_anyUniverse`); at `v = u` it is `AlgebraicGeometry.Scheme.Modules.pullback` by definition. The compatibility with Tag 01MR is likewise stated for modules in any universe, a
<<<<< END library documentation on tag 0B5J, from ProjVeroneseStatement.lean, module docstring (excerpt) >>>>>

## Tag 0B61 (intersection-remark-quasi-projective)

<<<<< BEGIN Stacks text as printed, tag 0B61 >>>>>
\begin{remark}
\label{remark-quasi-projective}
Lemma \ref{lemma-moving-move} and
Theorem \ref{theorem-well-defined}
also hold for nonsingular quasi-projective varieties with
the same proof. The only change is that one needs to prove the following
version of the moving Lemma \ref{lemma-moving}: Let  $X \subset \mathbf{P}^N$
be a closed subvariety. Let $n = \dim(X)$ and $0 \leq d, d' < n$. Let
$X^{reg} \subset X$ be the open subset of nonsingular points. Let
$Z \subset X^{reg}$ be a closed subvariety of dimension $d$ and
$T_i \subset X^{reg}$, $i \in I$ be a finite collection of closed subvarieties
of dimension $d'$. Then there exists a subvariety $C \subset \mathbf{P}^N$
such that $C$ intersects $X$ properly and such that
$$
(C \cdot X)|_{X^{reg}} = Z + \sum\nolimits_{j \in J} m_j Z_j
$$
where $Z_j \subset X^{reg}$ are irreducible of dimension $d$, distinct
from $Z$, and
$$
\dim(Z_j \cap T_i) \leq \dim(Z \cap T_i)
$$
with strict inequality if $Z$ does not intersect $T_i$ properly in $X^{reg}$.
\end{remark}
<<<<< END Stacks text as printed, tag 0B61 >>>>>

<<<<< BEGIN opening of the section that contains tag 0B61 >>>>>
\section{Intersection products and rational equivalence}
\label{section-intersections-and-rational-equivalence}

\noindent
With definitions as above we show that the intersection product
is well defined modulo rational equivalence. We first deal with a
special case.
<<<<< END opening of the section that contains tag 0B61 >>>>>

<<<<< BEGIN library documentation on tag 0B61, from KeyLemma.lean, declaration docstring (excerpt) >>>>>
gle `d'` being the constant family. **The first clause departs from the source's text, because the source's clause is false.** The source asks for `dim (Z_j ∩ T_i) ≤ dim (Z ∩ T_i)` outright. When `Z ∩ T_i = ∅` this demands `Z_j ∩ T_i = ∅` for every `j`, and that fails already for the projective Lemma 0B0E, where `U = X = X^{reg}`. Take `X ⊆ 𝐏^3` a nonsingular quadric surface (`n = 2`) and `Z`, `T_1` two distinct lines of one ruling (`d = d' = 1`), so that `Z ∩ T_1 = ∅`. A `C` as in the conclusion must be a surface: if `dim C ≤ 1` then `C ∩ X` is finite and `Z` does not occur in `C · X`, and if `C = 𝐏^3` then `C · X` has no component of dimension `1`. A surface `C` meets the line `T_1`, and every component of `C ∩ X` through such a point has dimension exactly `1`, so it occurs in `C · X` with a positive multiplicity and meets `T_1`; it is neither `Z` nor any admissible `Z_j`. The argument is written out in full in the implementation notes of this module. The disjunction is what condition (4) of the source's proof gives, and its first disjunct is the source's inequality whenever `Z ∩ T_i` is nonempty, by Tag 0AZP; in the empty case the second disjunct `dim (Z_j ∩ T_i) + n ≤ d + d' i` is what holds. The second clause is as the source has it, and is vacuous exactly in the empty case. The statement on `X^{reg}` itself, with the source's inequality whenever `Z ∩ T_i` is nonempty and proper intersection when it is empty, is `exists_intersectProperly_cycleComap_regularLocus_eq`; the erratum is recorded in `errata.md`. -/
<<<<< END library documentation on tag 0B61, from KeyLemma.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B61, from RegularLocusMoving.lean, declaration docstring (excerpt) >>>>>
/-! # Remark 0B61: the moving lemma on the nonsingular locus Let `X ⊆ 𝐏^N` be a closed subvariety of dimension `n` over an algebraically closed field and let `X^{reg} ⊆ X` be the open subset of nonsingular points. Remark 0B61 asks for the following version of the moving lemma 0B0E: for a closed subvariety `Z ⊆ X^{reg}` of dimension `d < n` and finitely many closed subvarieties `T_i ⊆ X^{reg}` of dimension `d' < n`, there is a subvariety `C ⊆ 𝐏^N` intersecting `X` properly with `(C · X)|_{X^{reg}} = Z + ∑ m_j Z_j`, the `Z_j ⊆ X^{reg}` irreducible of dimension `d` and distinct from `Z`, with `dim (Z_j ∩ T_i) ≤ dim (Z ∩ T_i)`, and strict inequality when `Z` does not intersect `T_i` properly in `X^{reg}`. This file states that version on `X^{reg}` itself, given as an open subscheme of `X` whose underlying set is the regular locus (such an open exists: a scheme of finite type over a field is J-2, so its regular locus is open, `exists_opens_coe_eq_regularLocus`). The non-strict clause is proved as the source states it whenever `Z ∩ T_i` is nonempty; when `Z ∩ T_i` is empty the source's inequality, read with `dim ∅ = -∞` (Tag 0055), would force `Z_j ∩ T_i = ∅`, which is false (the quadric-surface counterexample in the implementation notes of `StacksFrontier.AlgebraicGeometry.Intersection.MovingLemma.KeyLemma`, and `errata.md`), and what is proved there is that every `Z_j` intersects `T_i` properly. ## Main results * `Stacks.Intersection.add_topologicalKrullDim_le_add_topologicalKrullDim_inter`: Tag 0AZP for a nonempty intersection of two closed subvarieties, read on the intersection itself. * `AlgebraicGeometry.ProjectiveSpaceOfModule.exists_opens_coe_eq_regularLocus`: the nonsingular locus of a closed subvariety of `𝐏(V)` is open. * `AlgebraicGeometry.ProjectiveSpaceOfModule.exists_intersectProperly_cycleComap_regularLocus_eq`: **Remark 0B61**, the moving lemma on `X^{reg}`. ## References * [Stacks Project, Remark 0B61](https://stacks.math.columbia.edu/tag/0B61) * [Stacks Project, Tag 0B0E](https://stacks.math.columbia.edu/tag/0B0E) * [Stacks Project, Tag 0AZP](https://stacks.math.columbia.edu/tag/0AZP) -/
<<<<< END library documentation on tag 0B61, from RegularLocusMoving.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B61, from RegularLocusMoving.lean, module docstring (excerpt) >>>>>
lying set is the regular locus; it exists by `exists_opens_coe_eq_regularLocus`). Let `0 ≤ d, d' < n`, let `Z ⊆ X^{reg}` be a closed subvariety of dimension `d` and let `T_i ⊆ X^{reg}`, `i ∈ ι`, be finitely many closed subvarieties of dimension `d'`. Then there is a closed subvariety `C ⊆ 𝐏(V)` whose prime cycle intersects that of `X` properly, with `(C · X)|_{X^{reg}} = [Z] + ∑ m_j [Z_j]` in the Tor-formula intersection product of Section 0B08 (restriction to `X^{reg}` being the coefficientwise inverse image `Stacks.Chow.cycleComap` along `X^{reg} ⟶ X ⟶ 𝐏(V)`, and `C · X` being supported on `C ∩ X`), where the `Z_j ⊆ X^{reg}` are irreducible closed of dimension `d`, distinct from `Z`, with nonzero multiplicities, and, inside `X^{reg}`, * `dim (Z_j ∩ T_i) ≤ dim (Z ∩ T_i)` whenever `Z ∩ T_i` is nonempty; * `Z_j` intersects `T_i` properly, `dim (Z_j ∩ T_i) + n ≤ d + d'`, whenever `Z ∩ T_i` is empty; * `dim (Z_j ∩ T_i) < dim (Z ∩ T_i)` whenever `Z` does not intersect `T_i` properly. The source states the first clause without the nonemptiness guard. With `dim ∅ = -∞` (Tag 0055) that would force `Z_j ∩ T_i = ∅` whenever `Z ∩ T_i = ∅`, and this is false: for `X ⊆ 𝐏^3` a nonsingular quadric surface (so `X^{reg} = X`) and `Z`, `T_1` two distinct lines of one ruling, every surface `C` meets `T_1` and some component of `C ∩ X` other than `Z` through such a point occurs in `C · X`; see the implementation notes of `StacksFrontier.AlgebraicGeometry.Intersection.MovingLemma.KeyLemma` and `errata.md`. In that empty case the second clause is what holds. The strict clause is vacuous exactly when `Z ∩ T_i` is empty. The proof is `exists_intersectProperly_cycleComap_torFormulaCycleIntersectionProduct_eq` on the open subscheme `X^{reg}`, whose first clause `dim (Z_j ∩ T_i) ≤ dim (Z ∩ T_i) ∨ dim (Z_j ∩ T_i) + n ≤ d + d'` gives the two guarded clauses: the second disjunct gives the first clause by Tag 0AZP on the nonsingular variety `X^{reg}`, which bounds `d + d' ≤ n + dim (Z ∩ T_i)` when `Z ∩ T_i` is nonempty, and the first disjunct gives the second clause when `Z ∩ T_i` is empty, since then `Z_j ∩ T_i` is empty too. -/
<<<<< END library documentation on tag 0B61, from RegularLocusMoving.lean, module docstring (excerpt) >>>>>

## Tag 0BBJ (more-algebra-lemma-blowup-module)

<<<<< BEGIN Stacks text as printed, tag 0BBJ >>>>>
\begin{lemma}
\label{lemma-blowup-module}
Let $R$ be a ring. Let $M$ be a finite $R$-module. Let $f \in R$
be an element such that $M_f$ is finite locally free of rank $r$.
Then there exists a finitely generated ideal $I \subset R$ with
$V(f) = V(I)$ such that for all $a \in I$ with $R' = R[\frac{I}{a}]$
the strict transform
$$
M' = (M \otimes_R R')/a\text{-power torsion}
$$
is locally free of rank $r$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0BBJ >>>>>

<<<<< BEGIN opening of the section that contains tag 0BBJ >>>>>
\section{Blowing up and flatness}
\label{section-blowup-flat}

\noindent
In this section we begin our discussion of results of the form: ``After a
blowup the strict transform becomes flat''. More results of this type may
be found in Divisors, Section \ref{divisors-section-blowup-flat} and
More on Flatness, Section \ref{flat-section-blowup-flat}.
<<<<< END opening of the section that contains tag 0BBJ >>>>>

<<<<< BEGIN library documentation on tag 0BBJ, from Blowup.lean, module docstring (excerpt) >>>>>
/-! ### Tag 053I: weak flattening by blowing up — the statement Stacks Tag 053I says that for a local domain `(R, 𝔪)` with fraction field `K`, a finite type `R`-algebra `S`, a finite `S`-module `M`, and any valuation ring `A ⊆ K` dominating `R`, one can choose an affine blowup chart on which the strict transforms of `S` and `M` become flat and finitely presented. The conclusion is recorded here as the predicate `Stacks053IConclusion`, and it is **not yet a theorem**: no declaration in this repository carries the `053I` tag, and 053I is still a gap in the chapter-15 tracker. The predicate is kept because it pins the target — it elaborates, so every typeclass the statement needs is available — and because the two documented deviations from the source are visible in it. Those deviations are: * the source conclusion is unsatisfiable when `R` is a field, so the hypothesis `𝔪 ≠ 0` is required; `Stacks.AffineBlowup.no_admissiblePair_of_maximalIdeal_eq_bot` records the degenerate case; * clause (4) is stated over the chart `R[I/a]` rather than over `R`. The source says "over `R`", but its proof concludes with Tag 02JO(3), whose conclusion is flatness over the *stage* ring, and the over-`R` reading is false — the errata entry gives a counterexample valid for every admissible chart. Clauses (1)–(3) are phrased on the `Blowup I a` chart by `IsAdmissibleBlowupChart`, the same chart that clause (4) uses, so the statement is about one model of `R[I/a]` throughout. That this agrees with the vocabulary of Tag 052M — in which the directed-system machinery for the eventual proof is written — is the content of `isAdmissiblePair_iff_isAdmissibleBlowupChart` below, which rests on the chart bridge `Stacks.AffineBlowup.blowupEquivAffineBlowupAlgebra`. -/
<<<<< END library documentation on tag 0BBJ, from Blowup.lean, module docstring (excerpt) >>>>>

## Tag 0BMA (pione-lemma-local-purity)

<<<<< BEGIN Stacks text as printed, tag 0BMA >>>>>
\begin{lemma}
\label{lemma-local-purity}
Let $(A, \mathfrak m)$ be a regular local ring of dimension $d \geq 2$.
Set $X = \Spec(A)$ and $U = X \setminus \{\mathfrak m\}$. Then
\begin{enumerate}
\item the functor $\textit{F\'Et}_X \to \textit{F\'Et}_U$
is essentially surjective, i.e., purity holds for $A$,
\item any finite $A \to B$ with $B$ normal which
induces a finite \'etale morphism on punctured spectra is \'etale.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0BMA >>>>>

<<<<< BEGIN opening of the section that contains tag 0BMA >>>>>
\section{Purity of branch locus}
\label{section-purity}

\noindent
We will use the discriminant of a finite locally free morphism. See
Discriminants, Section \ref{discriminant-section-discriminant}.
<<<<< END opening of the section that contains tag 0BMA >>>>>

<<<<< BEGIN library documentation on tag 0BMA, from PurityClauseTwoCounterexample.lean, module docstring (excerpt) >>>>>
/-! # Clause (2) of [Stacks, Tag 0BMA] is false as literally stated Clause (2) of [Stacks, Tag 0BMA] reads: let `(A, 𝔪)` be a regular local ring of dimension `d ≥ 2`; then any finite `A → B` with `B` normal which induces a finite étale morphism on punctured spectra is étale. As stated this is false, for every such `A`: the residue field `B = A ⧸ 𝔪` is a finite `A`-algebra and a field, hence a normal ring; its spectrum is the single point lying over `𝔪`, so its preimage of the punctured spectrum `U` is empty and `Spec B ×_X U → U` is (vacuously) finite étale; but `A` is a domain with `𝔪 ≠ 0`, so `A ⧸ 𝔪` is not torsion-free, hence not flat, hence not étale over `A`. The statements below use exactly the spelling of the corrected clause (2), `Stacks.PurityDimensionTwo.etale_of_isNormalRing_of_two_le_ringKrullDim`: `A` regular local with `2 ≤ ringKrullDim A`, `B` with `Module.Finite A B` and `IsNormalRing B`, étaleness over the punctured spectrum as `Etale (Spec.map (CommRingCat.ofHom (algebraMap A B)) ∣_ Stacks.puncturedSpectrum A)`, and the conclusion `Algebra.Etale A B`. That declaration adds the hypothesis `Module.IsTorsionFree A B`, which is the one `A ⧸ 𝔪` violates. ## Main results * `Stacks.PurityDimensionTwo.quotient_maximalIdeal_counterexample_clauseTwo` — for every regular local ring `A` of dimension at least two, `A ⧸ 𝔪` satisfies all hypotheses of the literal clause (2) (finite, normal, empty preimage of the punctured spectrum, étale there) and is not étale over `A`. * `Stacks.PurityDimensionTwo.not_forall_etale_of_isNormalRing_of_two_le_ringKrullDim` — the literal clause (2) fails for every regular local ring `A` of dimension at least two. ## References * [Stacks Project, Tag 0BMA](https://stacks.math.col
<<<<< END library documentation on tag 0BMA, from PurityClauseTwoCounterexample.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0BMA, from PurityRegularDimensionTwo.lean, module docstring (excerpt) >>>>>
 lifts from a hypersurface section) applied to `A ⧸ fA` for `f ∈ 𝔪 ∖ 𝔪²`. That step is available in this library as `AlgebraicGeometry.LocalLefschetzSituation.exists_finiteEtale_extension_of_three_le_depth`, whose own attribute records that it takes the unrestricted [Stacks, Tag 0BLS] as a named hypothesis. The induction itself is run, with [Stacks, Tag 0BLS] as its one hypothesis, in `StacksFrontier/AlgebraicGeometry/FundamentalGroup/PurityBranchLocus/PurityRegularLocal.lean`; the tag 0BMA registrations stay on the unconditional dimension-two results here and in `RegularDimensionTwo`. ## Implementation notes **Purity** is `AlgebraicGeometry.HasPurity`, the predicate of `StacksFrontier/AlgebraicGeometry/FundamentalGroup/PurityBranchLocus/ExtendFiniteEtale.lean`: the restriction functor `FÉt_{Spec A} ⟶ FÉt_U` is essentially surjective. That is verbatim the source's definition of "purity holds for `(A, 𝔪)`", given in the introduction to the section "Purity in local case, I" ([Stacks, Tag 0BM7]). **The dimension hypothesis** is `ringKrullDim A = 2`, matching the base case of the source's induction. Dimension at least two is essential: purity is false for a discrete valuation ring, whose punctured spectrum is the spectrum of its fraction field, and for a field, whose punctured spectrum is empty. **Torsion-freeness.** The second clause, as this library states it, carries the extra hypothesis `Module.IsTorsionFree A B` — see the module docstring of `RegularDimensionTwo`, where the counterexample to the literal statement of the source's clause (2) is recorded. Clause (1) needs no such repair, and none is made: torsion-freeness of `Γ(V, 𝒪_V)` over `A` is *proved*, for every finite étale `V ⟶ U`, by `AlgebraicGeometry.NormalPurity.globalSections_finite_normal_torsionFree_etale`. ## References * [Stacks Project, Tag 0BMA](https://stacks.math.columbia.edu/tag/0BMA) * [Stacks Project, Tag 0BM9](https://stacks.math.columbia.edu/tag/0BM9) * [Stacks Project, Tag 0BM7](https://stacks.math.columbia.edu/tag/0BM7) * [Stacks Project, Tag 0567](https://stacks.math.columbia.edu/tag/0567) -/
<<<<< END library documentation on tag 0BMA, from PurityRegularDimensionTwo.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0BMA, from PurityRegularLocal.lean, module docstring (excerpt) >>>>>
/-! # Clause (2) of purity for a regular local ring of any dimension at least two Let `A` be a regular local ring of dimension `d ≥ 2`. Clause (1) of [Stacks, Tag 0BMA] says that purity holds for `A`: every finite étale cover of the punctured spectrum of `A` extends to a finite étale cover of `Spec A`. That is `AlgebraicGeometry.purityAtRegularLocalRings`, the predicate `AlgebraicGeometry.PurityAtRegularLocalRings`. This file derives clause (2) of the tag from it, for the same `d`, by the source's own route through [Stacks, Tag 0BM9]. ## Main results * `Stacks.PurityDimensionTwo.etale_of_isNormalRing_of_two_le_ringKrullDim` — clause (2) of the tag for every `d ≥ 2`, derived from clause (1) through [Stacks, Tag 0BM9] as the source does. ## What is and is not proved Clause (2) is proved for every `d ≥ 2`. It is stated with one hypothesis the source omits, `Module.IsTorsionFree A B`. That is a repair: clause (2) as literally stated in the source is false, and the counterexample — the residue field `A ⧸ 𝔪` — is recorded in the module docstring of `StacksFrontier/AlgebraicGeometry/FundamentalGroup/PurityBranchLocus/RegularDimensionTwo.lean` and in the docstring of the theorem below, together with the reason the two weaker repairs do not suffice. ## References * [Stacks Project, Tag 0BMA](https://stacks.math.columbia.edu/tag/0BMA) * [Stacks Project, Tag 0BM9](https://stacks.math.columbia.edu/tag/0BM9) -/
<<<<< END library documentation on tag 0BMA, from PurityRegularLocal.lean, module docstring (excerpt) >>>>>

## Tag 0C2N (resolve-lemma-contract-when-quasi-projective)

<<<<< BEGIN Stacks text as printed, tag 0C2N >>>>>
\begin{lemma}
\label{lemma-contract-when-quasi-projective}
Let $S$ be a Noetherian scheme. Let $f : X \to S$ be a morphism of finite type.
Let $E \subset X$ be an exceptional curve of the first kind which is in a
fibre of $f$.
\begin{enumerate}
\item If $X$ is projective over $S$, then there exists a contraction
$X \to X'$ of $E$ and $X'$ is projective over $S$.
\item If $X$ is quasi-projective over $S$, then there exists a contraction
$X \to X'$ of $E$ and $X'$ is quasi-projective over $S$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0C2N >>>>>

<<<<< BEGIN opening of the section that contains tag 0C2N >>>>>
\section{Contracting exceptional curves}
\label{section-minus-one}

\noindent
Let $X$ be a Noetherian scheme. Let $E \subset X$ be a closed
subscheme with the following properties
\begin{enumerate}
\item $E$ is an effective Cartier divisor on $X$,
\item there exists a field $k$ and an isomorphism $\mathbf{P}^1_k \to E$
of schemes,
\item the normal sheaf $\mathcal{N}_{E/X}$ pulls back to
$\mathcal{O}_{\mathbf{P}^1}(-1)$.
\end{enumerate}
Such a closed subscheme is called an {\it exceptional curve of the first kind}.

\medskip\noindent
Let $X'$ be a Noetherian scheme and let $x \in X'$ be a closed point
such that $\mathcal{O}_{X', x}$ is regular of dimension $2$. Let
$b : X \to X'$ be the blowing up of $X'$ at $x$. In this case the
exceptional fibre $E \subset X$ is an exceptional curve of the first
kind. This follows from Lemma \ref{lemma-blowup}.

\medskip\noindent
Question: Is every exceptional curve of the first kind obtained
as the fibre of a blowing up as above? In other words, does there
always exist a proper morphism of schemes $X \to X'$ such that
$E$ maps to a closed point $x \in X'$, such that $\mathcal{O}_{X', x}$
is regular of dimension $2$, and such that $X$ is the blowing up
of $X'$ at $x$. If true we say {\it there exists a contraction of $E$}.
<<<<< END opening of the section that contains tag 0C2N >>>>>

<<<<< BEGIN library documentation on tag 0C2N, from QuasiProjectiveContraction.lean, module docstring (excerpt) >>>>>
/-! # Contracting an exceptional curve in a quasi-projective scheme **[Stacks, Tag 0C2N] (2).** Let `S` be a Noetherian scheme, `f : X ⟶ S` a morphism of finite type and `E ⊆ X` an exceptional curve of the first kind lying in a fibre of `f`. If `X` is quasi-projective over `S`, there is a contraction `b : X ⟶ X'` of `E`, and `X'` is quasi-projective over `S`. ## The proof, and a gap in the source's The source writes `X` as an open subscheme of a scheme `X̄` projective over `S`, applies part (1) to `X̄` and restricts. This presumes that `E` is closed in `X̄`, which holds exactly when the point `s ∈ S` under `E` is closed: the closure of `E` in `X̄` is proper over `S`, so its image is closed. When `s` is not closed in `S` the curve is not closed in any compactification, and part (1) does not apply. This happens: for a discrete valuation ring `A` with fraction field `K`, the blowup of `𝐏²_K` in a `K`-point is quasi-projective and of finite type over `Spec A`, and its exceptional curve lies over the generic point. The proof here therefore works locally around `s`, where the point is closed, and handles the neighbourhoods of the specializations of `s` separately. * The point `s` is closed in some open neighbourhood, by Chevalley's theorem: the image `{s}` of `E` is constructible. * Over an affine open `U ∋ s` in which `s` is closed, `E` is closed in the preimage of `U` in a projective compactification `X̄` of `X` (it is proper over the closed point, `AlgebraicGeometry.isClosed_range_subschemeι_comp_of_iso_projectiveLineProj`), so [Stacks, Tag 0C2M] contracts it there, with an ample module of class `ℒ̄(nE)`, where `ℒ̄` is ample relative to `X̄ ⟶ S`. Restricting to the preimage of `U` in `X` gives a contraction of `E` in `f⁻¹(U)` with an ample module of class `ℒ(nE)`, `ℒ = ℒ̄|_X`. * The glueing engine `AlgebraicGeometry.exists_contraction_of_ample_chart` produces the contraction `b : X ⟶ X'`, the structure morphism `g`, and an invertible `ℒ'` which is ample over every affine open inside `U` and off the contracted point `v` over every affine open. * Over
<<<<< END library documentation on tag 0C2N, from QuasiProjectiveContraction.lean, module docstring (excerpt) >>>>>

## Tag 0C6R (more-morphisms-lemma-picard-group-first-order-thickening)

<<<<< BEGIN Stacks text as printed, tag 0C6R >>>>>
\begin{lemma}
\label{lemma-picard-group-first-order-thickening}
Let $X \subset X'$ be a first order thickening
with ideal sheaf $\mathcal{I}$. Then there is a canonical
exact sequence
$$
\xymatrix{
0 \ar[r] &
H^0(X, \mathcal{I}) \ar[r] &
H^0(X', \mathcal{O}_{X'}^*) \ar[r] &
H^0(X, \mathcal{O}^*_X) \ar `r[d] `d[l] `l[llld] `d[dll] [dll] \\
& H^1(X, \mathcal{I}) \ar[r] &
\Pic(X') \ar[r] &
\Pic(X) \ar `r[d] `d[l] `l[llld] `d[dll] [dll] \\
& H^2(X, \mathcal{I}) \ar[r] & \ldots \ar[r] & \ldots
}
$$
of abelian groups.
\end{lemma}
<<<<< END Stacks text as printed, tag 0C6R >>>>>

<<<<< BEGIN opening of the section that contains tag 0C6R >>>>>
\section{Picard groups of thickenings}
\label{section-picard-group-thickening}

\noindent
Some material on Picard groups of thickenings.
<<<<< END opening of the section that contains tag 0C6R >>>>>

<<<<< BEGIN library documentation on tag 0C6R, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>
/-! # Torsion in the Picard group of an arbitrary thickening Let `i : X ⟶ X'` be a thickening of schemes and let `n` be an integer invertible in `𝒪_X`. Restriction of invertible modules along `i` is then a bijection from the `n`-torsion of `Pic(X')` onto the `n`-torsion of `Pic(X)` if and only if every invertible global function on `X` is an `n`-th power times the restriction of an invertible global function on `X'`. The mechanism is the short exact sequence of sheaves of abelian groups `0 ⟶ 𝒦 ⟶ 𝒪_{X'}^* ⟶ i_* 𝒪_X^* ⟶ 0` on `X'`, where `𝒦` is the kernel of restriction of units; over an affine open `U` of `X'` the group `𝒦(U)` is the group of units of `Γ(X', U)` congruent to `1` modulo the ideal of `X`, which is a locally nilpotent ideal because the thickening is surjective. Raising to the `n`th power is therefore bijective on `𝒦(U)` by [Stacks, Tag 0CAP], so multiplication by `n` is an automorphism of `𝒦` and hence of `H^k(X', 𝒦)` in every degree. The long exact cohomology sequence then gives the bijection on torsion, the first Leray edge map `H¹(X', i_* 𝒪_X^*) ⟶ H¹(X, 𝒪_X^*)` being invertible because `i` is a closed immersion, and the identification of first cohomology of the sheaf of units with the Picard group being natural in the scheme. ## Main results * `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_of_globalUnitsPowerLift`: [Stacks, Tag 0C6S] in its corrected form (an erratum; see the implementation notes), assuming `Stacks.Thickenings.GlobalUnitsPowerLift`. This is what carries the tag here. * `Stacks.Thickenings.surjOn_schemePullbackClass_zsmulTorsion_of_isThickening`: the surjectivity half, with no hypothesis beyond the original statement's. * `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_iff`: the bijection of [Stacks, Tag 0C6S] for an arbitrary thickening, as an equivalence with the condition `Stacks.Thickenings.GlobalUnitsPowerLift` on invertible global functions. The tag as originally printed asserts the bijection with no such condition; see the implementation notes. * `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_of_isThickening`: its sufficiency half under the stronger hypothesis that global units lift along the thickening. * `Stacks.Thickenings.unitsKernelShortComplex_shortExact`: the short exact sequence of sheaves of [Stacks, Tag 0C6R] for an arbitrary thickening, with `(1 + ℐ)^*` presented as the kernel of restriction of units. * `Stacks.Thickenings.bijOn_cohomologyUnitsRestriction_zsmulTorsion_iff`: the same equivalence, in the spelling of first cohomology of the sheaves of units. * `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_iff_cohomology`: that the two spellings are the same statement. ## Implementation notes **[Stacks, Tag 0C6S] is false as originally printed, and `Stacks.Thickenings.GlobalUnitsPowerLift` is the correction: it is proved here to be exactly equivalent to the tag's conclusion, and a thickening violating it is exhibited in `StacksFrontier/Examples/Scheme/TwistedDoubledLineUnits.lean`. The tag is registered on the corrected statement, which assume
<<<<< END library documentation on tag 0C6R, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C6R, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0C6S** in its corrected form (an erratum to the printed statement). For a thickening `i : X ⟶ X'` and an integer `n` invertible in `𝒪_X`, assuming every invertible global function on `X` is an `n`-th power times the restriction of an invertible global function on `X'`, restriction of invertible modules is a bijection `Pic(X')[n] → Pic(X)[n]`. The original statement omitted that assumption and is refuted by `Stacks.Examples.TwistedDoubledLine.not_forall_bijOn_schemePullbackClass_zsmulTorsion`; the assumption is not merely sufficient but necessary, by `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_iff`. -/
<<<<< END library documentation on tag 0C6R, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C6R, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>
/-- The correction to [Stacks, Tag 0C6S]: the bijection the tag asserts, as an equivalence with the hypothesis the source's argument needs, which is therefore also necessary. For a thickening `i : X ⟶ X'` and an integer `n` invertible in `𝒪_X`, restriction of invertible modules is a bijection `Pic(X')[n] → Pic(X)[n]` if and only if every invertible global function on `X` is an `n`-th power times the restriction of an invertible global function on `X'`. See the implementation notes: the tag as originally stated carries no such hypothesis, that condition is exactly what the exact sequence of [Stacks, Tag 0C6R] makes equivalent to it, and a thickening violating the condition exists. The corrected statement of the tag assumes `Stacks.Thickenings.GlobalUnitsPowerLift`, and it is registered on `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_of_globalUnitsPowerLift` below. -/
<<<<< END library documentation on tag 0C6R, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C6R, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0C6S**, the half of it that is true as stated: the surjectivity of restriction on `n`-torsion, for an arbitrary thickening and with no hypothesis beyond the source's, so that every `n`-torsion class on `X` is the restriction of an `n`-torsion class on `X'`. This is the surjectivity half alone, and it needs no hypothesis beyond the source's. Injectivity is equivalent to `Stacks.Thickenings.GlobalUnitsPowerLift` by `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_iff`, and the corrected statement of the tag, which assumes it, is `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_of_globalUnitsPowerLift`. -/
<<<<< END library documentation on tag 0C6R, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>

## Tag 0C6S (more-morphisms-lemma-torsion-pic-thickening)

<<<<< BEGIN Stacks text as printed, tag 0C6S >>>>>
\begin{lemma}
\label{lemma-torsion-pic-thickening}
Let $X \subset X'$ be a thickening. Let $n$ be an integer
invertible in $\mathcal{O}_X$. Then the map
$\Pic(X')[n] \to \Pic(X)[n]$ is bijective.
\end{lemma}
<<<<< END Stacks text as printed, tag 0C6S >>>>>

<<<<< BEGIN opening of the section that contains tag 0C6S >>>>>
\section{Picard groups of thickenings}
\label{section-picard-group-thickening}

\noindent
Some material on Picard groups of thickenings.
<<<<< END opening of the section that contains tag 0C6S >>>>>

<<<<< BEGIN library documentation on tag 0C6S, from PicardTorsionGeneral.lean, declaration docstring (excerpt) >>>>>
/-! # Torsion in the Picard group of an arbitrary thickening Let `i : X ⟶ X'` be a thickening of schemes and let `n` be an integer invertible in `𝒪_X`. Restriction of invertible modules along `i` is then a bijection from the `n`-torsion of `Pic(X')` onto the `n`-torsion of `Pic(X)` if and only if every invertible global function on `X` is an `n`-th power times the restriction of an invertible global function on `X'`. The mechanism is the short exact sequence of sheaves of abelian groups `0 ⟶ 𝒦 ⟶ 𝒪_{X'}^* ⟶ i_* 𝒪_X^* ⟶ 0` on `X'`, where `𝒦` is the kernel of restriction of units; over an affine open `U` of `X'` the group `𝒦(U)` is the group of units of `Γ(X', U)` congruent to `1` modulo the ideal of `X`, which is a locally nilpotent ideal because the thickening is surjective. Raising to the `n`th power is therefore bijective on `𝒦(U)` by [Stacks, Tag 0CAP], so multiplication by `n` is an automorphism of `𝒦` and hence of `H^k(X', 𝒦)` in every degree. The long exact cohomology sequence then gives the bijection on torsion, the first Leray edge map `H¹(X', i_* 𝒪_X^*) ⟶ H¹(X, 𝒪_X^*)` being invertible because `i` is a closed immersion, and the identification of first cohomology of the sheaf of units with the Picard group being natural in the scheme. ## Main results * `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_of_globalUnitsPowerLift`: [Stacks, Tag 0C6S] in its corrected form (an erratum; see the implementation notes), assuming `Stacks.Thickenings.GlobalUnitsPowerLift`. This is what carries the tag here. * `Stacks.Thickenings.surjOn_schemePullbackClass_zsmulTorsion_of_isThickening`: the surjectivity half, with no hypothesis beyond the original statement's. * `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_iff`: the bijection of [Stacks, Tag 0C6S] for an arbitrary thickening, as an equivalence with the condition `Stacks.Thickenings.GlobalUnitsPowerLift` on invertible global functions. The tag as originally printed asserts the bijection with no such condition; see the implementation notes. * `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_of_isThickening`: its sufficiency half under the stronger hypothesis that global units lift along the thickening. * `Stacks.Thickenings.unitsKernelShortComplex_shortExact`: the short exact sequence of sheaves of [Stacks, Tag 0C6R] for an arbitrary thickening, with `(1 + ℐ)^*` presented as the kernel of restriction of units. * `Stacks.Thickenings.bijOn_cohomologyUnitsRestriction_zsmulTorsion_iff`: the same equivalence, in the spelling of first cohomology of the sheaves of units. * `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_iff_cohomology`: that the two spellings are the same statement. ## Implementation notes **[Stacks, Tag 0C6S] is false as originally printed, and `Stacks.Thickenings.GlobalUnitsPowerLift` is the correction: it is proved here to be exactly equivalent to the tag's conclusion, and a thickening violating it is exhibited in `StacksFrontier/Examples/Scheme/TwistedDoubledLineUnits.lean`. The tag is registered on the corrected statement, which assume
<<<<< END library documentation on tag 0C6S, from PicardTorsionGeneral.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C6S, from PicardTorsionGeneral.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0C6S** in its corrected form (an erratum to the printed statement). For a thickening `i : X ⟶ X'` and an integer `n` invertible in `𝒪_X`, assuming every invertible global function on `X` is an `n`-th power times the restriction of an invertible global function on `X'`, restriction of invertible modules is a bijection `Pic(X')[n] → Pic(X)[n]`. The original statement omitted that assumption and is refuted by `Stacks.Examples.TwistedDoubledLine.not_forall_bijOn_schemePullbackClass_zsmulTorsion`; the assumption is not merely sufficient but necessary, by `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_iff`. -/
<<<<< END library documentation on tag 0C6S, from PicardTorsionGeneral.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C6S, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>
/-- The correction to [Stacks, Tag 0C6S]: the bijection the tag asserts, as an equivalence with the hypothesis the source's argument needs, which is therefore also necessary. For a thickening `i : X ⟶ X'` and an integer `n` invertible in `𝒪_X`, restriction of invertible modules is a bijection `Pic(X')[n] → Pic(X)[n]` if and only if every invertible global function on `X` is an `n`-th power times the restriction of an invertible global function on `X'`. See the implementation notes: the tag as originally stated carries no such hypothesis, that condition is exactly what the exact sequence of [Stacks, Tag 0C6R] makes equivalent to it, and a thickening violating the condition exists. The corrected statement of the tag assumes `Stacks.Thickenings.GlobalUnitsPowerLift`, and it is registered on `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_of_globalUnitsPowerLift` below. -/
<<<<< END library documentation on tag 0C6S, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0C6S, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0C6S**, the half of it that is true as stated: the surjectivity of restriction on `n`-torsion, for an arbitrary thickening and with no hypothesis beyond the source's, so that every `n`-torsion class on `X` is the restriction of an `n`-torsion class on `X'`. This is the surjectivity half alone, and it needs no hypothesis beyond the source's. Injectivity is equivalent to `Stacks.Thickenings.GlobalUnitsPowerLift` by `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_iff`, and the corrected statement of the tag, which assumes it, is `Stacks.Thickenings.bijOn_schemePullbackClass_zsmulTorsion_of_globalUnitsPowerLift`. -/
<<<<< END library documentation on tag 0C6S, from PicardTorsionGeneral.lean, module docstring (excerpt) >>>>>

