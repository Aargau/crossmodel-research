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

Tags in this packet, in order: 0CA9, 0CD1, 0CMC, 0CZM, 0CZN, 0DIR, 0DLR, 0DMY, 0DS4, 0DX5, 0DZ2, 0E1T, 0E30, 0EGZ

## Tag 0CA9 (models-remark-compare-contractions)

<<<<< BEGIN Stacks text as printed, tag 0CA9 >>>>>
\begin{remark}
\label{remark-compare-contractions}
Let $f : X \to X'$ be as in Lemma \ref{lemma-blowdown-regular-model}.
Let $n, m_i, a_{ij}, w_i, g_i$ be the numerical type associated to $X$ and
let $n', m'_i, a'_{ij}, w'_i, g'_i$ be the numerical type associated to $X'$.
It is clear from Lemma \ref{lemma-blowdown-regular-model} and
Remark \ref{remark-genus-change}
that this agrees with the contraction of numerical types in
Lemma \ref{lemma-contract}
except for the value of $w'_i$.
In the geometric situation $w'_i$ is some positive integer
dividing both $w_i$ and $w_n$. In the numerical case
we chose $w'_i$ to be the largest possible integer dividing
$w_i$ such that $g'_i$ (as given by the formula) is an integer.
This works well in the numerical setting
in that it helps compare the Picard groups
of the numerical types, see Lemma \ref{lemma-contract-picard-group}
(although only injectivity is every used in the following and this
injectivity works as well for smaller $w'_i$).
\end{remark}
<<<<< END Stacks text as printed, tag 0CA9 >>>>>

<<<<< BEGIN opening of the section that contains tag 0CA9 >>>>>
\section{Blowing down exceptional curves}
\label{section-contract}

\noindent
The following lemma tells us what happens with the intersection
numbers when we contract an exceptional curve of the first kind
in a regular proper model. We put this here mostly to compare with
the numerical contractions introduced in Lemma \ref{lemma-contract}.
We will compare the geometric and numerical contractions in
Remark \ref{remark-compare-contractions}.
<<<<< END opening of the section that contains tag 0CA9 >>>>>

<<<<< BEGIN library documentation on tag 0CA9, from ContractExceptionalComponentNumericalType.lean, module docstring (excerpt) >>>>>
/-! # Geometric and numerical contractions of a numerical type Let `f : X ⟶ X'` contract an exceptional curve of the first kind `C_n` in the special fibre of a regular proper model, and let `T`, `T'` be the numerical types associated to `X` and `X'`. This file compares `T'` with the contraction of `T` of [Stacks, Tag 0C77], as in [Stacks, Tag 0CA9]: they agree in every datum except the weights; the geometric weight `w'ᵢ` divides `wᵢ`, and divides `wₙ` when `Cᵢ` meets `Cₙ`; the numerical weight is the largest divisor of `wᵢ` for which the genus formula is an integer, hence is at least the geometric one; and the injectivity of the map of Picard groups of [Stacks, Tag 0C7J] holds for every choice of smaller weights. The source states that `w'ᵢ` divides `wₙ` for every `i`; for a component missing `Cₙ` the contraction is an isomorphism near `Cᵢ`, so `w'ᵢ = wᵢ`, which need not divide `wₙ`. The divisibility `w'ᵢ ∣ wₙ` is therefore stated for the components meeting `Cₙ`, where the maps `κᵢ ← κ'ᵢ → κₙ` of [Stacks, Tag 0C6C] (2) exist (see `errata.md`). ## Main results * `Stacks.Models.RegularProperModelSituation.associatedNumericalType_contraction_comparison` — [Stacks, Tag 0CA9]. ## References * [Stacks Project, Tag 0CA9](https://stacks.math.columbia.edu/tag/0CA9) * [Stacks Project, Tag 0C77](https://stacks.math.columbia.edu/tag/0C77) * [Stacks Project, Tag 0C7J](https://stacks.math.columbia.edu/tag/0C7J) -/
<<<<< END library documentation on tag 0CA9, from ContractExceptionalComponentNumericalType.lean, module docstring (excerpt) >>>>>

## Tag 0CD1 (curves-example-inseparable)

<<<<< BEGIN Stacks text as printed, tag 0CD1 >>>>>
\begin{example}
\label{example-inseparable}
This example will show that the genus can change under a
purely inseparable morphism of nonsingular projective curves.
Let $k$ be a field of characteristic $3$. Assume there exists
an element $a \in k$ which is not a $3$rd power. For example
$k = \mathbf{F}_3(a)$ would work. Let $X$ be the plane curve
with homogeneous equation
$$
F = T_1^2T_0 - T_2^3 + aT_0^3
$$
as in Section \ref{section-plane-curves}.
On the affine piece $D_+(T_0)$ using coordinates $x = T_1/T_0$
and $y = T_2/T_0$ we obtain $x^2 - y^3 + a = 0$ which defines
a nonsingular affine curve. Moreover, the point at infinity
$(0 : 1: 0)$ is a smooth point. Hence $X$ is a nonsingular projective
curve of genus $1$ (Lemma \ref{lemma-genus-plane-curve}).
On the other hand, consider the morphism
$f : X \to \mathbf{P}^1_k$ which on $D_+(T_0)$ sends $(x, y)$ to
$x \in \mathbf{A}^1_k \subset \mathbf{P}^1_k$.
Then $f$ is a morphism of proper nonsingular curves over $k$
inducing an inseparable function field extension of degree $p = 3$
but the genus of $X$ is $1$ and the genus of $\mathbf{P}^1_k$ is $0$.
\end{example}
<<<<< END Stacks text as printed, tag 0CD1 >>>>>

<<<<< BEGIN opening of the section that contains tag 0CD1 >>>>>
\section{Inseparable maps}
\label{section-inseparable}

\noindent
Some remarks on the behaviour of the genus under inseparable maps.
<<<<< END opening of the section that contains tag 0CD1 >>>>>

<<<<< BEGIN library documentation on tag 0CD1, from InseparableGenusChange.lean, module docstring (excerpt) >>>>>
/-! # The genus changes under a purely inseparable morphism [Stacks, Tag 0CD1] is the example showing that **the genus is not preserved by a purely inseparable morphism of nonsingular projective curves**. Let `k` be a field of characteristic three containing an element `a` which is not a cube — the source suggests `k = 𝐅₃(a)` — and let `X ⊆ 𝐏²_k` be the plane curve ``` F = T₁² T₀ - T₂³ + a T₀³ . ``` On `D₊(T₀)`, in the coordinates `x = T₁/T₀` and `y = T₂/T₀`, this is `x² - y³ + a = 0`, a nonsingular affine curve; the point at infinity `(0 : 1 : 0)` is smooth as well, so `X` is a nonsingular projective curve, of genus `1` by the degree formula of [Stacks, Tag 0BYD]. The projection `f : X ⟶ 𝐏¹_k` sending `(x, y)` to `x` is then a morphism of proper nonsingular curves over `k` inducing an **inseparable extension of function fields of degree `p = 3`**, while the genus of `X` is `1` and the genus of `𝐏¹_k` is `0`. (The source originally projected to the `y` coordinate; the 2022 erratum corrects this to the `x` coordinate, and that is the morphism formalized here — the degree-three inseparable extension is `k(x) ⊆ k(x)(y)` with `y³ = x² + a`.) ## What is proved here Both genus values are **proved**, not assumed, and the example assumes no input beyond its own data. The statements below take the curve itself as input: a scheme `Z`, a closed immersion into `𝐏²_k`, and the hypotheses that `Z` is nonempty, equidimensional of dimension one, without embedded points, and cut out by `F`. That input is **constructed**, not merely hypothesised, in `StacksFrontier/AlgebraicGeometry/Curves/InseparableGenusChangeCurve.lean` and `StacksFrontier/AlgebraicGeometry/Curves/InseparableGenusChangeCurveDimension.lean`, at `Z = Proj (k[T₀, T₁, T₂] ⧸ (F))`; all six hypotheses are discharged there. The example in one statement, at that curve and for the projection `f` and the extension of function fields it induces, is `Stacks.Curves.InseparableGenus.planeCubicProjection_inseparable_genus_change`, in `StacksFrontier/AlgebraicGeometry/Curves/InseparableGenusChangeProperCurves.lean`. * `genus X = 1` is the plane-curve genus formula of [Stacks, Tag 0BYD], `AlgebraicGeometry.ProjectiveSpectrum.Proj.genus_planeCurve`, applied to `Z` with the equation `F` of degree three: `(3 - 1)(3 - 2)/2 = 1`. Packaging `Z` and `F` as the plane-curve data that formula takes is `planeCubicData`. * `genus 𝐏¹_k = 0` is `Stacks.Curves.genus_projToSpecCoeff_one`, which reads the vanishing `H¹(𝐏¹_k, 𝒪) = 0` of [Stacks, Tag 01XT] into the definition of the genus. Everything else is proved: that the equation is homogeneous of degree three and irreducible, so that `X` really is a curve over `k` by [
<<<<< END library documentation on tag 0CD1, from InseparableGenusChange.lean, module docstring (excerpt) >>>>>

## Tag 0CMC (spaces-limits-lemma-reach-point-closure-Noetherian)

<<<<< BEGIN Stacks text as printed, tag 0CMC >>>>>
\begin{lemma}
\label{lemma-reach-point-closure-Noetherian}
Let $S$ be a scheme. Let $f : X \to Y$ be a morphism of algebraic spaces
over $S$. Assume $f$ finite type and $Y$ locally Noetherian.
Let $y \in |Y|$ be a point in the closure of the image of $|f|$.
Then there exists a commutative diagram
$$
\xymatrix{
\Spec(K) \ar[r] \ar[d] & X \ar[d]^f \\
\Spec(A) \ar[r] & Y
}
$$
where $A$ is a discrete valuation ring and $K$ is its field of fractions
mapping the closed point of $\Spec(A)$ to $y$. Moreover, we can assume
that the point $x \in |X|$ corresponding to $\Spec(K) \to X$ is a
codimension $0$ point\footnote{See discussion in
Properties of Spaces, Section \ref{spaces-properties-section-generic-points}.}
and that $K$ is the residue field of a point
on a scheme \'etale over $X$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0CMC >>>>>

<<<<< BEGIN opening of the section that contains tag 0CMC >>>>>
\section{Noetherian valuative criterion}
\label{section-Noetherian-valuative-criterion}

\noindent
We have already proved some results in Cohomology of Spaces, Section
\ref{spaces-cohomology-section-Noetherian-valuative-criterion}.
The corresponding section for schemes is
Limits, Section \ref{limits-section-Noetherian-valuative-criterion}.

\medskip\noindent
Many of the results in this section can (and perhaps should)
be proved by appealing to the following lemma, although we have not
always done so.
<<<<< END opening of the section that contains tag 0CMC >>>>>

<<<<< BEGIN library documentation on tag 0CMC, from NoetherianValuativeCriterion.lean, declaration docstring (excerpt) >>>>>
 : K.siteObject ⟶ valuationObject B S hS A A_contained s) (g : yoneda.obj (valuationObject B S hS A A_contained s) ⟶ Y), j.left.1 = Scheme.Spec.map (CommRingCat.ofHom (algebraMap A K.carrier)).op ∧ yoneda.map j ≫ g = yonedaEquiv.symm K.value ≫ f ∧ pointsMap B S hS (yoneda.obj (valuationObject B S hS A A_contained s)) g ((schemePointRepresentative B S hS (valuationObject B S hS A A_contained s) (⟨IsLocalRing.maximalIdeal A, inferInstance⟩ : PrimeSpectrum A)).class B S hS (yoneda.obj (valuationObject B S hS A A_contained s))) = y ∧ localRingDimension B S hS (K.class B S hS X) = 0 ∧ ∃ (U : BigFppfOver B S hS) (a : yoneda.obj U ⟶ X) (u : (BigFppfOver.toScheme B S hS).obj U) (e : K.carrier ≃+* ((BigFppfOver.toScheme B S hS).obj U).residueField u) (t : K.siteObject ⟶ U), IsEtale B S hS a ∧ t.left.1 = Scheme.Spec.map (CommRingCat.ofHom e.symm.toRingHom).op ≫ ((BigFppfOver.toScheme B S hS).obj U).fromSpecResidueField u ∧ a.app (Opposite.op K.siteObject) t = K.value ``` The witness is the identity of `X = Y = S = Spec k` for `k` the algebraic closure of `ℚ`: every residue field of a scheme étale over `Spec k` is algebraically closed, being a separable extension of `k`, while the fraction field of a discrete valuation ring is not, since a uniformizer has no square root in it. The same proof gives the stronger `AlgebraicGeometry.Space.not_forall_exists_etale_residueFieldEquiv`, in which `K` is only asked to be abstractly isomorphic to such a residue field. This theorem is therefore the corrected form of Stacks 0CMC, recorded in `errata.md`. The fault is inherited from the scheme case, Stacks 0CM2, to which the source's proof reduces: its proof applies Stacks 00PH to the image `R` of the local ring at `y` in the residue field at the chosen generic point, and 00PH needs `R` not to be a field, which is the case exactly when that generic point does not lie over `y`. The guard `f x ≠ y` suffices for the residue-field clause but is not necessary: for the affine line over a field `k` mapping to `Spec k`, the generic point lies over the only point `y`, and its residue field `k(t)` is the fraction field of `k[t]` localized at `(t)`, a discrete valuation ring over `k`. -/
<<<<< END library documentation on tag 0CMC, from NoetherianValuativeCriterion.lean, declaration docstring (excerpt) >>>>>

## Tag 0CZM (more-algebra-lemma-blowup-fitting-ideal)

<<<<< BEGIN Stacks text as printed, tag 0CZM >>>>>
\begin{lemma}
\label{lemma-blowup-fitting-ideal}
Let $R$ be a ring. Let $M$ be a finite $R$-module.
Let $k \geq 0$ and $I = \text{Fit}_k(M)$. For every $a \in I$
with $R' = R[\frac{I}{a}]$ the strict transform
$$
M' = (M \otimes_R R')/a\text{-power torsion}
$$
has $\text{Fit}_k(M') = R'$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0CZM >>>>>

<<<<< BEGIN opening of the section that contains tag 0CZM >>>>>
\section{Blowing up and flatness}
\label{section-blowup-flat}

\noindent
In this section we begin our discussion of results of the form: ``After a
blowup the strict transform becomes flat''. More results of this type may
be found in Divisors, Section \ref{divisors-section-blowup-flat} and
More on Flatness, Section \ref{flat-section-blowup-flat}.
<<<<< END opening of the section that contains tag 0CZM >>>>>

<<<<< BEGIN library documentation on tag 0CZM, from Blowup.lean, module docstring (excerpt) >>>>>
/-! ### Tag 053I: weak flattening by blowing up — the statement Stacks Tag 053I says that for a local domain `(R, 𝔪)` with fraction field `K`, a finite type `R`-algebra `S`, a finite `S`-module `M`, and any valuation ring `A ⊆ K` dominating `R`, one can choose an affine blowup chart on which the strict transforms of `S` and `M` become flat and finitely presented. The conclusion is recorded here as the predicate `Stacks053IConclusion`, and it is **not yet a theorem**: no declaration in this repository carries the `053I` tag, and 053I is still a gap in the chapter-15 tracker. The predicate is kept because it pins the target — it elaborates, so every typeclass the statement needs is available — and because the two documented deviations from the source are visible in it. Those deviations are: * the source conclusion is unsatisfiable when `R` is a field, so the hypothesis `𝔪 ≠ 0` is required; `Stacks.AffineBlowup.no_admissiblePair_of_maximalIdeal_eq_bot` records the degenerate case; * clause (4) is stated over the chart `R[I/a]` rather than over `R`. The source says "over `R`", but its proof concludes with Tag 02JO(3), whose conclusion is flatness over the *stage* ring, and the over-`R` reading is false — the errata entry gives a counterexample valid for every admissible chart. Clauses (1)–(3) are phrased on the `Blowup I a` chart by `IsAdmissibleBlowupChart`, the same chart that clause (4) uses, so the statement is about one model of `R[I/a]` throughout. That this agrees with the vocabulary of Tag 052M — in which the directed-system machinery for the eventual proof is written — is the content of `isAdmissiblePair_iff_isAdmissibleBlowupChart` below, which rests on the chart bridge `Stacks.AffineBlowup.blowupEquivAffineBlowupAlgebra`. -/
<<<<< END library documentation on tag 0CZM, from Blowup.lean, module docstring (excerpt) >>>>>

## Tag 0CZN (more-algebra-lemma-blowup-fitting-ideal-locally-free)

<<<<< BEGIN Stacks text as printed, tag 0CZN >>>>>
\begin{lemma}
\label{lemma-blowup-fitting-ideal-locally-free}
Let $R$ be a ring. Let $M$ be a finite $R$-module.
Let $k \geq 0$ and $I = \text{Fit}_k(M)$. Assume that
$M_\mathfrak p$ is free of rank $k$ for every
$\mathfrak p \not \in V(I)$. Then for every $a \in I$
with $R' = R[\frac{I}{a}]$ the strict transform
$$
M' = (M \otimes_R R')/a\text{-power torsion}
$$
is locally free of rank $k$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0CZN >>>>>

<<<<< BEGIN opening of the section that contains tag 0CZN >>>>>
\section{Blowing up and flatness}
\label{section-blowup-flat}

\noindent
In this section we begin our discussion of results of the form: ``After a
blowup the strict transform becomes flat''. More results of this type may
be found in Divisors, Section \ref{divisors-section-blowup-flat} and
More on Flatness, Section \ref{flat-section-blowup-flat}.
<<<<< END opening of the section that contains tag 0CZN >>>>>

<<<<< BEGIN library documentation on tag 0CZN, from Blowup.lean, module docstring (excerpt) >>>>>
/-! ### Tag 053I: weak flattening by blowing up — the statement Stacks Tag 053I says that for a local domain `(R, 𝔪)` with fraction field `K`, a finite type `R`-algebra `S`, a finite `S`-module `M`, and any valuation ring `A ⊆ K` dominating `R`, one can choose an affine blowup chart on which the strict transforms of `S` and `M` become flat and finitely presented. The conclusion is recorded here as the predicate `Stacks053IConclusion`, and it is **not yet a theorem**: no declaration in this repository carries the `053I` tag, and 053I is still a gap in the chapter-15 tracker. The predicate is kept because it pins the target — it elaborates, so every typeclass the statement needs is available — and because the two documented deviations from the source are visible in it. Those deviations are: * the source conclusion is unsatisfiable when `R` is a field, so the hypothesis `𝔪 ≠ 0` is required; `Stacks.AffineBlowup.no_admissiblePair_of_maximalIdeal_eq_bot` records the degenerate case; * clause (4) is stated over the chart `R[I/a]` rather than over `R`. The source says "over `R`", but its proof concludes with Tag 02JO(3), whose conclusion is flatness over the *stage* ring, and the over-`R` reading is false — the errata entry gives a counterexample valid for every admissible chart. Clauses (1)–(3) are phrased on the `Blowup I a` chart by `IsAdmissibleBlowupChart`, the same chart that clause (4) uses, so the statement is about one model of `R[I/a]` throughout. That this agrees with the vocabulary of Tag 052M — in which the directed-system machinery for the eventual proof is written — is the content of `isAdmissiblePair_iff_isAdmissibleBlowupChart` below, which rests on the chart bridge `Stacks.AffineBlowup.blowupEquivAffineBlowupAlgebra`. -/
<<<<< END library documentation on tag 0CZN, from Blowup.lean, module docstring (excerpt) >>>>>

## Tag 0DIR (spaces-flat-remark-correct-generality)

<<<<< BEGIN Stacks text as printed, tag 0DIR >>>>>
\begin{remark}
\label{remark-correct-generality}
The result in this section can be generalized. It is probably correct
if we only assume $X \to \Spec(A)$ to be separated, of finite presentation,
and $K_n$ pseudo-coherent relative to $A_n$ supported on a closed
subset of $X_n$ proper over $A_n$. The outcome will be a $K$ which
is pseudo-coherent relative to $A$ supported on a closed subset
proper over $A$. If we ever need this, we will
formulate a precise statement and prove it here.
\end{remark}
<<<<< END Stacks text as printed, tag 0DIR >>>>>

<<<<< BEGIN opening of the section that contains tag 0DIR >>>>>
\section{Grothendieck's Existence Theorem, bis}
\label{section-existence-derived}

\noindent
In this section we prove an analogue for Grothendieck's existence theorem
in the derived category, following the method used in
Section \ref{section-existence} for quasi-coherent modules.
This section is the analogue of
More on Flatness, Section \ref{flat-section-existence-derived}
for algebraic spaces. The classical case (for algebraic spaces)
is discussed in More on Morphisms of Spaces, Section
\ref{spaces-more-morphisms-section-existence-proper}.
We will work in the following situation.
<<<<< END opening of the section that contains tag 0DIR >>>>>

<<<<< BEGIN library documentation on tag 0DIR, from DerivedExistenceNotFlat.lean, declaration docstring (excerpt) >>>>>
 it. Let `A = lim Aₙ` with `A₀ ⟶ ⋯` surjective with locally nilpotent kernels, each `Aₙ` Noetherian, and `f ∈ A` vanishing in `A₀`, the kernel of `A ⟶ A₀` nilpotent and `A/(f)` not a pseudo-coherent `A`-module. Then `X = Spec A/(f)` (a closed subscheme of `Spec A` of finite presentation) and `Kₙ = 𝒪_{Xₙ}` satisfy every hypothesis of 0DIR, but there is no `K ∈ D_QCoh(𝒪_X)` pseudo-coherent relative to `A` with `Lj₀^* K ≅ 𝒪_{X₀}`: * `X₀ = Spec A₀`, since `X ⟶ Spec A` is a monomorphism through which `Spec A₀ ⟶ Spec A` factors; * affine base change of `RΓ` along `Spec A₀ ⟶ Spec B` gives `RΓ(X, K) ⊗^L_B A₀ ≅ A₀[0]`, so `RΓ(X, K) ≅ B[0]` (Stacks 09AR along the nilpotent surjection `B ⟶ A₀`); * relative pseudo-coherence on the identity charts makes `B` a pseudo-coherent `A`-module. The data `Aₙ = 𝔽₂ ⊕ 𝔽₂ⁿ`, `f = (0, (1, 1, …))` of `StacksFrontier/Examples/Algebra/SquareZeroQuotientNotPseudoCoherent.lean` satisfy these conditions. The flat proof breaks because `Ljₙ^*` is `- ⊗^L_B Bₙ`, not `- ⊗^L_A Aₙ`. ## Main results In the namespace `Stacks.Examples.DerivedExistenceNotFlat`: * `relativeDerivedExistenceSystem`: the system `X = Spec A/(f)`, `Kₙ = 𝒪_{Xₙ}`. * `isRelativelyPseudoCoherent_structureObject`: `𝒪_X` is pseudo-coherent relative to a locally Noetherian representable base. * `not_exists_isRelativelyPseudoCoherent_stageZero_iso`: no pseudo-coherent lift exists. * `not_forall_exists_isRelativelyPseudoCoherent_stageDerivedPullback_iso`: **the generalization proposed in Stacks 0DIR is false without flatness.** ## References * [Stacks Project, Tag 0DIR](https://stacks.math.columbia.edu/tag/0DIR) * [Stacks Project, Tag 0DIQ](https://stacks.math.columbia.edu/tag/0DIQ) * [Stacks Project, Tag 09AR](https://stacks.math.columbia.edu/tag/09AR) * [Stacks Project, Tag 067F](https://stacks.math.columbia.edu/tag/067F) -/
<<<<< END library documentation on tag 0DIR, from DerivedExistenceNotFlat.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DIR, from DerivedExistenceNotFlat.lean, module docstring (excerpt) >>>>>
/-- **The generalization of the derived existence theorem proposed in Stacks 0DIR is false without flatness.** There is a system satisfying all of its hypotheses — `Aₙ = 𝔽₂ ⊕ 𝔽₂ⁿ`, `X = Spec A/(f)` closed in `Spec A`, `Kₙ = 𝒪_{Xₙ}` — admitting no `K ∈ D_QCoh(𝒪_X)` pseudo-coherent relative to `A` with `Ljₙ^* K ≅ Kₙ` for every `n` (not even for `n = 0`, and with no compatibility asked of the isomorphisms). -/
<<<<< END library documentation on tag 0DIR, from DerivedExistenceNotFlat.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DIR, from DerivedExistenceSupportNotProper.lean, module docstring (excerpt) >>>>>
over `Aₙ`, the outcome being a `K` pseudo-coherent relative to `A` with `Ljₙ^* K ≅ Kₙ`, *supported on a closed subset of `|X|` proper over `A`*. The last clause is false, even for `X` flat over `A`, and this file proves it. Let `A = ℤ_2 = lim ℤ/2^{n+1}`, `ϖ = 2`, `X = 𝔸¹_A = Spec A[x]` (separated, flat and of finite presentation over `A`) and `E = ⊕ᵢ 𝒪_X/(x - ϖ^{i+1})[2i]`, the associated object of the staircase complex of the `x - ϖ^{i+1}` (`Stacks.Examples.StaircaseComplex.staircase`), and `Kₙ = Ljₙ^* E`, so that `Liₙ^* Kₙ₊₁ ≅ Kₙ` canonically. On `Xₙ ≅ 𝔸¹_{Aₙ}`, `Kₙ` is the staircase complex of the `x - ϖ^{i+1}` over `Aₙ[x]`, whose cohomology is killed by `x^{n+1}` (`ϖ^{n+1} = 0` in `Aₙ`); so `Kₙ` is supported on `Zₙ = V(x)`, finite over `Aₙ`. But no `K` with `Ljₙ^* K ≅ Kₙ` for every `n`, pseudo-coherent relative to `A`, is supported on a closed `T ⊆ |X|` proper over `A`: * `T ≠ |X|`, the image of `V(ϖx - 1)` in `Spec A` missing the closed point (`not_isProperOver_univ`), so a nonzero `c ∈ A[x]` vanishes on `T`; * `M = RΓ(X, K)` is pseudo-coherent over the Noetherian ring `A[x]`, so each `Hʲ(M)` is finite, supported on `V(c)`, hence killed by a power of `c`; * `M ⊗^L Aₙ[x] ≅ RΓ(Xₙ, Kₙ)` is the staircase complex over `Aₙ[x]`, whose `H^{-2i}` contains `Aₙ[x]/(x - ϖ^{i+1})`, and the Tor sequence along `A[x] → Aₙ[x] = A[x]/(ϖ^{n+1})` makes `c^{2N}` kill it: `c(ϖ^{i+1})^{2N} = 0` in every `Aₙ`, so `c(ϖ^{i+1}) = 0` for every `i`, and `c = 0`. See the entry 0DIR(support of K) in `errata.md`. ## Main results In the namespace `Stacks.Examples.DerivedExistenceSupportNotProper`: * `supportedSystem`: the system, a `AlgebraicGeometry.Space.SupportedDerivedExistenceSystem`. * `not_isProperOver_univ`: `|𝔸¹_A|` is not proper over `Spec A`. * `not_exists_isRelativelyPseudoCoherent_isProperOver_cohomologySupportedOn`: no lift of the system is supported on a closed subset proper over `A`. * `not_forall_exists_isRelativelyPseudoCoherent_isProperOver_cohomologySupportedOn`: **the support clause proposed in Stacks 0DIR is false.** ## References * [Stacks Project, Tag 0DIR](https://stacks.math.columbia.edu/tag/0DIR) * [Stacks Project, Tag 0DIQ](https://stacks.math.columbia.edu/tag/0DIQ) * [Stacks Project, Tag 08GF](https://stacks.math.columbia.edu/tag/08GF) -/
<<<<< END library documentation on tag 0DIR, from DerivedExistenceSupportNotProper.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DIR, from DerivedExistenceSupported.lean, module docstring (excerpt) >>>>>
`Kₙ ∈ D(𝒪_{Xₙ})` be pseudo-coherent (equivalently, `Xₙ` being flat and of finite presentation over `Aₙ`, pseudo-coherent relative to `Aₙ`, Stacks 0DII), supported on a closed subset `Zₙ ⊆ |Xₙ|` proper over `Aₙ`, with isomorphisms `Liₙ^* Kₙ₊₁ ≅ Kₙ`. Then there is `K ∈ D(𝒪_X)`, pseudo-coherent relative to `A`, with isomorphisms `Ljₙ^* K ≅ Kₙ` compatible with the given ones. This is the generalization of Stacks 0DIQ proposed in Stacks 0DIR, for `X` flat over `A`. The proof is the source's proof of 0DIQ. Properness of `X` enters that proof only through the pseudo-coherence of `Mₙ = RΓ(Xₙ, Lpₙ^*E ⊗^L Kₙ)` for perfect `E`; here it comes from the supports: `Lpₙ^*E ⊗^L Kₙ` is pseudo-coherent and supported on `Zₙ`, which lies in a closed subspace `Wₙ ⊆ Xₙ` of finite presentation proper over `Aₙ`; approximation by perfect complexes supported on `|Wₙ|` (Stacks 08HP) reduces the claim to perfect objects supported on `|Wₙ|`, whose direct images are pseudo-coherent by Noetherian approximation. ## On the support of `K` The source also asserts that `K` is supported on a closed subset of `|X|` proper over `A`. That assertion fails: over `A = ℤ_p`, `Aₙ = ℤ/pⁿ`, `X = 𝔸¹_A = Spec A[x]`, the system `Kₙ = ⊕_{i ≥ 0} 𝒪_{Xₙ}/(x - pⁱ)[i]` satisfies every hypothesis (each `Kₙ` is supported on `V(x) ⊆ Xₙ`, finite over `Aₙ`), but every pseudo-coherent `K` with `Ljₙ^* K ≅ Kₙ` compatibly is `⊕ 𝒪_X/(x - pⁱ)[i]`, whose support is not contained in any closed subset proper over `A`. See the entry for 0DIR in `errata.md`. The theorem here states the remaining conclusions. ## Main definitions * `AlgebraicGeometry.Space.SupportedDerivedExistenceSystem`: the data of the generalization. ## Main results * `AlgebraicGeometry.Space.SupportedDerivedExistenceSystem.stageSectionsPseudoCoherent`: the `Mₙ` are pseudo-coherent. * `…SupportedDerivedExistenceSystem.exists_isRelativelyPseudoCoherent_stageDerivedPullback_iso`: the generalized existence theorem. ## References * [Stacks Project, Tag 0DIR](https://stacks.math.columbia.edu/tag/0DIR) * [Stacks Project, Tag 0DIQ](https://stacks.math.columbia.edu/tag/0DIQ) * [Stacks Project, Tag 0DII](https://stacks.math.columbia.edu/tag/0DII) * [Stacks Project, Tag 08HP](https://stacks.math.columbia.edu/tag/08HP) -/
<<<<< END library documentation on tag 0DIR, from DerivedExistenceSupported.lean, module docstring (excerpt) >>>>>

## Tag 0DLR (spaces-flat-theorem-finite-type-flat)

<<<<< BEGIN Stacks text as printed, tag 0DLR >>>>>
\begin{theorem}
\label{theorem-finite-type-flat}
Let $S$ be a scheme.
Let $f : X \to Y$ be a morphism of algebraic spaces over $S$.
Let $\mathcal{F}$ be a quasi-coherent $\mathcal{O}_X$-module.
Assume
\begin{enumerate}
\item $X \to Y$ is locally of finite presentation,
\item $\mathcal{F}$ is an $\mathcal{O}_X$-module of finite type, and
\item the set of weakly associated points of $Y$ is locally finite in $Y$.
\end{enumerate}
Then $U = \{x \in |X| : \mathcal{F}\text{ flat at }x\text{ over }Y\}$
is open in $X$ and $\mathcal{F}|_U$ is an $\mathcal{O}_U$-module
of finite presentation and flat over $Y$.
\end{theorem}
<<<<< END Stacks text as printed, tag 0DLR >>>>>

<<<<< BEGIN opening of the section that contains tag 0DLR >>>>>
\section{Flat finite type modules}
\label{section-finite-type-flat}

\noindent
Please compare with
More on Flatness, Sections
\ref{flat-section-finite-type-flat-I},
\ref{flat-section-finite-type-flat-II}, and
\ref{flat-section-finite-type-flat-III}.
Most of these results have immediate consequences
of algebraic spaces by \'etale localization.
<<<<< END opening of the section that contains tag 0DLR >>>>>

<<<<< BEGIN library documentation on tag 0DLR, from ChartRestrictionFromSite.lean, declaration docstring (excerpt) >>>>>
ion `AlgebraicGeometry.Space.restrictToChart` to every étale scheme chart is so. For such a module, the relative flat locus of a morphism locally of finite presentation is open. ## Main results * `AlgebraicGeometry.Space.isQuasicoherentOnCharts_of_isQuasicoherentOnSite`: a module quasi-coherent on the small étale site is quasi-coherent on charts. * `AlgebraicGeometry.Space.moduleFinite_sections_chartRestrictionSheaf`: the sections of the chart restriction of a quasi-coherent module of finite type over an affine Zariski open of the chart's scheme form a finite module over the functions on that open. * `AlgebraicGeometry.Space.isFiniteType_restrictToChart` and `AlgebraicGeometry.Space.isFiniteTypeOnCharts_of_isFiniteTypeOnSite`: a quasi-coherent module of finite type on the small étale site is of finite type on charts. * `AlgebraicGeometry.Space.isOpen_flatLocus_of_isFiniteTypeOnSite` and `AlgebraicGeometry.Space.isOpenSubspace_flatLocusOpenSubspace_of_isFiniteTypeOnSite`: for a module quasi-coherent of finite type on the small étale site, the relative flat locus is open and cuts out an open subspace of the source. * `AlgebraicGeometry.Space.isOpen_flatLocus_of_isSurjectiveChart` and `AlgebraicGeometry.Space.isOpenSubspace_flatLocusOpenSubspace_of_isSurjectiveChart`: the same two, with the local finiteness of the weakly associated points of the target read on one surjective étale scheme chart. This is Stacks 0DLR at its erratum: with condition (3) read on the point space `|Y|` the statement is false (`Stacks.Examples.NonOpenFlatLocusWeaklyAssociated.exists_not_isOpen_flatLocus`). ## References * [Stacks Project, Tag 03DL](https://stacks.math.columbia.edu/tag/03DL) * [Stacks Project, Tag 03DX](https://stacks.math.columbia.edu/tag/03DX) * [Stacks Project, Tag 01XZ](https://stacks.math.columbia.edu/tag/01XZ) * [Stacks Project, Tag 0DLR](https://stacks.math.columbia.edu/tag/0DLR) -/
<<<<< END library documentation on tag 0DLR, from ChartRestrictionFromSite.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DLR, from ChartRestrictionFromSite.lean, declaration docstring (excerpt) >>>>>
/-- For a morphism `f : X ⟶ Y` of algebraic spaces locally of finite presentation and a module which is quasi-coherent and of finite type on the small étale site of `X`, the relative flat locus is open in the point space of `X` as soon as the weakly associated points of the scheme of one surjective étale chart of `Y` are locally finite there. Condition (3) of the source asks that the weakly associated points of `Y` be locally finite in `|Y|`; the source's proof reads it as local finiteness on a surjective étale scheme chart, which can be stronger when `Y` is not decent. With (3) on `|Y|` the statement is false: `Stacks.Examples.NonOpenFlatLocusWeaklyAssociated.exists_not_isOpen_flatLocus` exhibits a target with two weakly associated points over which the flat locus is not open. The chart reading is therefore the correction of the statement, recorded in `errata.md`. -/
<<<<< END library documentation on tag 0DLR, from ChartRestrictionFromSite.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DLR, from ChartRestrictionFromSite.lean, declaration docstring (excerpt) >>>>>
/-- For a morphism `f : X ⟶ Y` of algebraic spaces locally of finite presentation and a module which is quasi-coherent and of finite type on the small étale site of `X`, the relative flat locus cuts out an open subspace of `X` as soon as the weakly associated points of the scheme of one surjective étale chart of `Y` are locally finite there. Condition (3) of the source asks that the weakly associated points of `Y` be locally finite in `|Y|`; the source's proof reads it as local finiteness on a surjective étale scheme chart, which can be stronger when `Y` is not decent. With (3) on `|Y|` the statement is false: `Stacks.Examples.NonOpenFlatLocusWeaklyAssociated.exists_not_isOpen_flatLocus` exhibits a target with two weakly associated points over which the flat locus is not open. The chart reading is therefore the correction of the statement, recorded in `errata.md`. -/
<<<<< END library documentation on tag 0DLR, from ChartRestrictionFromSite.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DLR, from FlatFiniteTypeModuleOnFlatLocus.lean, declaration docstring (excerpt) >>>>>
n an algebraic space is in this development. What makes that possible is the identification of the restriction of `F|_U` to a chart of `U` with the restriction of `F` to the same chart read as a chart of `X`, `AlgebraicGeometry.Space.restrictToChartEtaleSourceIso` of `StacksFrontier/AlgebraicGeometry/Spaces/EtaleSourceChartRestriction.lean`, together with Stacks 05VU: a chart of `U` has every point of its scheme in the relative flat locus, by `AlgebraicGeometry.Space.isFlatOverAtOnChartDiagram_iff_mem_flatLocus` of `StacksFrontier/AlgebraicGeometry/Spaces/FlatFiniteTypeModuleFibre.lean`, so the scheme-level theorem Stacks 05IK applies to the whole of that scheme and not merely to an open part of it. ## Main definitions * `AlgebraicGeometry.Space.flatLocusSpace`, `AlgebraicGeometry.Space.flatLocusSpaceι` and `AlgebraicGeometry.Space.flatLocusRestrict`: the locus `U` as an algebraic space, its open immersion into `X`, and the module `F|_U`. Each takes the open-subspace half of Stacks 0DLR itself, rather than the conditions on `f` and `F` from which it follows, so that no reading of those conditions is built into the objects. ## Main results * `AlgebraicGeometry.Space.isFinitePresentationOnCharts_flatLocusRestrict` and `AlgebraicGeometry.Space.isFlatOver_flatLocusRestrict`: **the two assertions of Stacks 0DLR about the module on `U`**, that `F|_U` is an `𝒪_U`-module of finite presentation and that it is flat over `Y`. Both are stated at the correction of the source recorded in `errata.md`: condition (3) is read on one surjective étale scheme chart of the target, as the source's proof reads it, since on `|Y|` the statement is false; the every-chart reading the finite presentation proof consumes is derived from it by `AlgebraicGeometry.Space.hasLocallyFiniteWeaklyAssociatedPointsOnCharts_of_isSurjectiveChart`. * `AlgebraicGeometry.Space.isOpen_preimage_flatLocus`: the preimage of `U` in a source chart is open, being the relative flat locus of that chart by Stacks 05VU. * `AlgebraicGeometry.Space.isFinitePresentation_restrict_preimage_flatLocus` and `AlgebraicGeometry.Space.isFlatOver_restrict_preimage_flatLocus`: the same two assertions read on a chart of `X`, the module being restricted to the preimage of `U` there. ## Implementation notes The conditions on the module are the source's own, read on the small étale site: quasi-coherence is `SheafOfModules.IsQuasicoherentOnSite`, which is what Stacks 05VU consumes through Stacks 05VP, and finite type is `SheafOfModules.IsFiniteTypeOnSite`. The chartwise readings that the scheme-level theorem Stacks 05IK consumes are *derived* from those, by `AlgebraicGeometry.Space.isQuasicoherentOnCharts_of_isQuasicoherentOnSite` and `AlgebraicGeometry.Space.isFiniteTypeOnCharts_of_isFiniteTypeOnSite` of `StacksFrontier/AlgebraicGeometry/Spaces/ChartRestrictionFromSite.lean`, so neither is asked for here. The source's condition (3) is that the weakly associated points of `Y` be locally finite in `|Y|`, and the proof of Stacks 0DLR reads it on one *surjective* étale scheme chart of `Y`. The two readings can differ when `Y` is not decent, and with the first the statement is false (`Stacks.Examples.NonOpenFlatLocusWea
<<<<< END library documentation on tag 0DLR, from FlatFiniteTypeModuleOnFlatLocus.lean, declaration docstring (excerpt) >>>>>

## Tag 0DMY (spaces-over-fields-lemma-proper-geometrically-reduced-global-sections)

<<<<< BEGIN Stacks text as printed, tag 0DMY >>>>>
\begin{lemma}
\label{lemma-proper-geometrically-reduced-global-sections}
Let $k$ be a field. Let $X$ be a proper algebraic space over $k$.
\begin{enumerate}
\item $A = H^0(X, \mathcal{O}_X)$ is a finite dimensional $k$-algebra,
\item $A = \prod_{i = 1, \ldots, n} A_i$ is a product of Artinian
local $k$-algebras, one factor for each connected component of $|X|$,
\item if $X$ is reduced, then $A = \prod_{i = 1, \ldots, n} k_i$
is a product of fields, each a finite extension of $k$,
\item if $X$ is geometrically reduced, then $k_i$ is finite separable
over $k$,
\item if $X$ is geometrically connected, then $A$ is geometrically
irreducible over $k$,
\item if $X$ is geometrically irreducible, then $A$ is geometrically
irreducible over $k$,
\item if $X$ is geometrically reduced and connected, then $A = k$, and
\item if $X$ is geometrically integral, then $A = k$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DMY >>>>>

<<<<< BEGIN opening of the section that contains tag 0DMY >>>>>
\section{Geometrically integral algebraic spaces}
\label{section-geometrically-integral}

\noindent
Recall that integral algebraic spaces are by definition decent, see
Section \ref{section-integral-spaces}.
<<<<< END opening of the section that contains tag 0DMY >>>>>

<<<<< BEGIN library documentation on tag 0DMY, from ProperGlobalFunctionsGeometric.lean, declaration docstring (excerpt) >>>>>
/-! # Global functions of a proper algebraic space over a field: the geometric clauses Let `k` be a field, let `X` be a proper algebraic space over `k`, and let `A = H⁰(X, 𝒪_X) = AlgebraicGeometry.Space.globalFunctions` be its ring of global regular functions. This file states parts (4) to (8) of Tag 0DMY: * (4) if `X` is geometrically reduced, then each factor `k_i` of `A` is a finite separable field extension of `k`; * (5) if `X` is geometrically connected, then `A` is geometrically irreducible over `k`; * (6) if `X` is geometrically irreducible, then `A` is geometrically irreducible over `k`; * (7) if `X` is geometrically reduced and geometrically connected, then `A = k`; * (8) if `X` is geometrically integral, then `A = k`. ## Main results All in the namespace `AlgebraicGeometry.Space`: * `isSeparable_componentFunctions_of_isProper`: **Tag 0DMY, part (4)**. * `irreducibleSpace_primeSpectrum_globalFunctions_tensorProduct_of_isGeometricallyConnected`: **Tag 0DMY, part (5)**. * `irreducibleSpace_primeSpectrum_globalFunctions_tensorProduct_of_isGeometricallyIrreducible`: **Tag 0DMY, part (6)**. * `bijective_baseToGlobalFunctions_of_isGeometricallyConnected`: **Tag 0DMY, part (7)**, in its corrected form. * `bijective_baseToGlobalFunctions_of_isGeometricallyIntegral`: **Tag 0DMY, part (8)**. ## Implementation notes **Hypotheses.** Each statement assumes exactly what the corresponding clause of the source does: `X` an algebraic space over `Spec k` with a proper structure morphism `f`, plus the geometric hypothesis of the clause. Finite dimensionality of `A`, part (1) of the tag, is ``AlgebraicGeometry.Space.moduleFinite_globalFunctions_of_isProper``, and the descent arguments of `StacksFrontier.AlgebraicGeometry.Spaces.ProperGlobalFunctionsDescent`, `StacksFrontier.AlgebraicGeometry.Spaces.ProperGlobalFunctionsIrreducible` and `StacksFrontier.AlgebraicGeometry.Spaces.ProperGlobalFunctionsSeparable` do the rest. **Part (7) reads "geometrically reduced and geometrically connected".** The source writes "geometrically reduced and connected", and its proof uses part (5), whose hypothesis is geometric connectedness; with mere connectedness the clause is false, as `X = Spec ℚ(i)` over `k = ℚ` shows — proper, geometrically reduced and connected, with `A = ℚ(i) ≠ ℚ`. **The factors in part (4).** The splitting `A = ∏ k_i` is part (2) of the tag, recorded as `AlgebraicGeometry.Space.ComponentwiseArtinianFactorization`, whose equivalence is pinned to be simultaneous restriction to the connected components and whose factors carry the `k`-algebra structures that restriction induces. Part (4) is asserted for every such factorization and every factor. **Geometric irreducibility of `A`.** In parts (5) and (6) it is written as the source's definition (Tag 037L) reads, irreducibility of `Spec (A ⊗_k K)` for every field extension `K/k`, with `K` in an arbitrary universe; `A` li
<<<<< END library documentation on tag 0DMY, from ProperGlobalFunctionsGeometric.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DMY, from ProperGlobalFunctionsGeometric.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0DMY, part (7), in its corrected form.** For a proper geometrically reduced and geometrically connected algebraic space `X` over a field `k`, the canonical homomorphism `k ⟶ H⁰(X, 𝒪_X)` is bijective: `A = k`. The source prints "geometrically reduced and connected". With mere connectedness the clause is false: `X = Spec ℚ(i)` over `k = ℚ` is proper, geometrically reduced and connected, yet `A = ℚ(i) ≠ ℚ`. The source's proof uses geometric irreducibility of `A`, which it obtains from part (5), whose hypothesis is geometric connectedness; this is the hypothesis stated here, and the wording of the scheme version, Tag 0BUG (7). Recorded in `errata.md`. -/
<<<<< END library documentation on tag 0DMY, from ProperGlobalFunctionsGeometric.lean, declaration docstring (excerpt) >>>>>

## Tag 0DS4 (stacks-geometry-lemma-dims-of-images)

<<<<< BEGIN Stacks text as printed, tag 0DS4 >>>>>
\begin{lemma}
\label{lemma-dims-of-images}
Let $f: \mathcal{T} \to \mathcal{X}$ be a locally of finite type
morphism of Jacobson, pseudo-catenary, and locally Noetherian
algebraic stacks,
whose source is irreducible and whose target is quasi-separated,
and let $\mathcal{Z} \hookrightarrow \mathcal{X}$ denote the scheme-theoretic
image of $\mathcal{T}$.
Then for all $t \in |T|$,
we have that
$\dim_t( \mathcal{T}_{f(t)}) \geq \dim \mathcal{T}  - \dim \mathcal{Z}$,
and there is a non-empty (equivalently, dense)
open subset of $|\mathcal{T}|$ over which equality holds.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DS4 >>>>>

<<<<< BEGIN opening of the section that contains tag 0DS4 >>>>>
\section{Dimension theory of algebraic stacks}
\label{section-dimension-of-algebraic-stacks}

\noindent
The main results on the dimension theory of algebraic stacks in the
literature that we are aware of are those of \cite{Osserman}, which
makes a study of the notions of codimension and relative dimension. We
make a more detailed examination of the notion of the dimension of an
algebraic stack at a point, and prove various results
relating the dimension of the fibres of a morphism at a point in the source
to the dimension of its source and target.  We also prove a result
(Lemma \ref{lemma-dimension-formula} below) which
allow us (under suitable hypotheses) to compute the dimension of
an algebraic stack at a point in terms of a versal ring.

\medskip\noindent
While we haven't always tried to optimise our results, we have
largely tried to avoid making unnecessary hypotheses.  However, in some
of our results, in which we compare certain properties of an algebraic
stack to the properties of a versal ring to this
stack at a point, we have restricted our attention
to the case of algebraic stacks that are locally finitely presented
over a locally Noetherian scheme base, all of whose local rings are
$G$-rings. This gives us the convenience of having Artin approximation
available to compare the geometry of the versal ring to the geometry
of the stack itself.  However, this restrictive hypothesis
may not be necessary for the truth
of all of the various statements that we prove.
Since it is satisfied in the applications that we have in mind,
though, we have been content to make it when it helps.

\medskip\noindent
If $X$ is a scheme, then we define the dimension $\dim(X)$ of $X$
to be the Krull dimension of the
topological space underlying $X$,
while if $x$ is a point of $X$,
then we define the dimension $\dim_x (X)$ of $X$ at $x$ to be the
minimum of the dimensions of the open subsets $U$ of $X$ containing
$x$, see
Properties, Definition \ref{properties-definition-dimension}.
<<<<< END opening of the section that contains tag 0DS4 >>>>>

<<<<< BEGIN library documentation on tag 0DS4, from DimensionSchemeTheoreticImage.lean, module docstring (excerpt) >>>>>
ion` is the dimension of Stacks 0AFP of the closed substack cut out by a property of the objects of a locally Noetherian algebraic stack. ## Main results * `AlgebraicGeometry.Stack.AlgebraicStacks.isImmersion_of_isClosedImmersion`: a closed immersion of algebraic stacks is an immersion. * `AlgebraicGeometry.Stack.isLocallyNoetherianStack_of_isClosedSubstack`: a closed substack of a locally Noetherian algebraic stack is locally Noetherian, so it has a dimension. * `AlgebraicGeometry.Stack.dimension_eq_dimensionAtPoint_of_isConstant`: a stack whose dimension at a point does not depend on the point has that value as its dimension. * `AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension` and `AlgebraicGeometry.Stack.xor_relativeDimension_pos_and_lt_dimension_eq`: the order-theoretic steps of the two conclusions of **Stacks 0DS6**, from the two conclusions of Stacks 0DS4 and the non-negativity of Stacks 0DS5 as inputs. * `exists_isOpen_dimension_eq_add_relativeStackDimensionAt_of_isQuasiCompactMorphism` and `dimension_le_closedSubstackDimension_add_relativeStackDimensionAt_of_isQuasiCompactMorphism`: the content of **Stacks 0DS4** for a quasi-compact `f`. * `AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension_of_isQuasiCompactMorphism`: **Stacks 0DS6**, the inequality `dim(𝒵) ≤ dim(𝒯)`, under the hypotheses of the source. * `closedSubstackDimension_le_dimension_and_xor_relativeDimension_pos_of_ne_top`: **Stacks 0DS6**, the exactly-one clause, for `dim(𝒯)` finite (erratum: false as written when `dim(𝒯) = dim(𝒵) = ∞`, by `AlgebraicGeometry.Stack.not_forall_xor_relativeDimension_pos`). * `AlgebraicGeometry.Stack.dimension_le_closedSubstackDimension_add_relativeStackDimensionAt` and `AlgebraicGeometry.Stack.exists_isOpen_dimension_eq_add_relativeStackDimensionAt`: **Stacks 0DS4**, the inequality and the generic equality. ## Implementation notes What Stacks 0DS4 contributes to the two statements of Stacks 0DS6 is the passage from the dimension `dim(𝒯)` of Stacks 0AFP to the dimension `dim_t(𝒯)` of Stacks 0AFN at a point: on an irreducible stack the latter does not depend on the point, by Stacks 0DRX, and so the supremum defining the former is attained at every point. That passage is `AlgebraicGeometry.Stack.dimension_eq_dimensionAtPoint_of_isConstant`, and it is all that the two statements of Stacks 0DS4 below prove: the constancy of Stacks 0DRX and the form that the inequality and the generic equality take at the points of `𝒯` are their hypotheses. The pointwise form is what the source's own argument produces, by comparing a smooth chart of `f` with a smooth chart of a scheme theoretically dominant open of `𝒳` and reducing to the statement for a dominant morphism of irreducible locally Noetherian schemes; none of that reduction is available. The statements of Stacks 0DS6 are earlier than those of Stacks 0DS4 and keep their own hypotheses. There the relative dimension of Stacks 0DRL is an abstract function `|𝒯| → EInt`, and the two conclusions of Stacks 0DS4 and the non-negativity of Stacks 0DS5 (which rests on Stacks 0AFM) are hypotheses on it, named for the tag that supplies each; the conclusions are those of Stacks 0DS6 itself, unwe
<<<<< END library documentation on tag 0DS4, from DimensionSchemeTheoreticImage.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DS4, from DimensionSchemeTheoreticImage.lean, module docstring (excerpt) >>>>>
pothesis, either `𝒯` and `𝒵` have the same dimension, or the fibre dimension is positive at every finite type point and `dim(𝒵) < dim(𝒯)`, and not both. * `closedSubstackDimension_le_dimension_and_xor_relativeDimension_pos_of_ne_top`: **Stacks 0DS6**, for `dim(𝒯)` finite: `dim(𝒵) ≤ dim(𝒯)`, exactly one of the two alternatives holds, and the first forces `dim(𝒵) < dim(𝒯)`. * `AlgebraicGeometry.Stack.exists_isFiniteTypePoint_mem_of_isOpen`: a nonempty open subset of the points of a Jacobson algebraic stack contains a finite type point. * `AlgebraicGeometry.Stack.dimensionAtPoint_ne_bot`: the dimension of Stacks 0AFN at a point is never `-∞`. #### Implementation notes The source's proof combines two facts. The fibre dimension `dim_t(𝒯_{f(t)})` is non-negative because `f` is quasi-DM (Remark Stacks 0DS5), which is `AlgebraicGeometry.Stack.zero_le_relativeStackDimensionAt`. And Stacks 0DS4 gives `dim(𝒯) ≤ dim(𝒵) + dim_t(𝒯_{f(t)})` at every point with equality on a nonempty open subset of `|𝒯|`; under the hypotheses here, quasi-compactness of `f` included, that is `dimension_le_closedSubstackDimension_add_relativeStackDimensionAt_of_isQuasiCompactMorphism` together with `exists_isOpen_dimension_eq_add_relativeStackDimensionAt_of_isQuasiCompactMorphism`. The order-theoretic deduction of the two conclusions from these is `AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension` and `AlgebraicGeometry.Stack.xor_relativeDimension_pos_and_lt_dimension_eq`. Quasi-compactness of `f` cannot be dropped. Let `T` be the affine line over a field `k` with infinitely many origins, the `n`-th origin chart being `Spec k[x, ε, δ]/(xε, xδ, (ε, δ)^(n+1))`, and let `f : T ⟶ 𝔸²` be given by `(ε, δ)`. Every other hypothesis holds, `f` being a morphism of schemes and hence quasi-DM, but the scheme theoretic image of `f` is all of `𝔸²`, so `dim(𝒵) = 2 > 1 = dim(T)`. The registered statement asks moreover that `dim(𝒯)` be finite. The source's subtractions `dim 𝒯 - dim 𝒵` presuppose it, and when `dim(𝒯) = dim(𝒵) = ∞` the two alternatives can hold at once (see the docstring of the registered declaration); the statement holding with no finiteness hypothesis is the weaker exclusive alternative above. The scheme theoretic image is a property `P` of the objects of `𝒳` cutting out a closed substack, and `hP : AlgebraicGeometry.Stack.IsSchemeTheoreticImage f P` says that it is the image; its dimension is `AlgebraicGeometry.Stack.closedSubstackDimension`, at the proof `hP.isAlgebraicStack` that the substack it cuts out is algebraic. #### References * [Stacks Project, Tag 0CMI](https://stacks.math.columbia.edu/tag/0CMI) * [Stacks Project, Tag 0DRL](https://stacks.math.columbia.edu/tag/0DRL) * [Stacks Project, Tag 0DS4](https://stacks.math.columbia.edu/tag/0DS4) * [Stacks Project, Tag 0DS5](https://stacks.math.columbia.edu/tag/0DS5) * [Stacks Project, Tag 0DS6](https://stacks.math.columbia.edu/tag/0DS6) -/
<<<<< END library documentation on tag 0DS4, from DimensionSchemeTheoreticImage.lean, module docstring (excerpt) >>>>>

## Tag 0DX5 (local-cohomology-lemma-make-S2-along-Z)

<<<<< BEGIN Stacks text as printed, tag 0DX5 >>>>>
\begin{lemma}
\label{lemma-make-S2-along-Z}
Let $X$ be a Noetherian scheme. Let $Z \subset X$ be a closed subscheme.
Let $\mathcal{F}$ be a coherent $\mathcal{O}_X$-module. Assume
$X$ is universally catenary and the formal fibres of local rings have $(S_1)$.
Then there exists a unique map $\mathcal{F} \to \mathcal{F}''$
of coherent $\mathcal{O}_X$-modules such that
\begin{enumerate}
\item $\mathcal{F}_x \to \mathcal{F}''_x$
is an isomorphism for $x \in X \setminus Z$,
\item $\mathcal{F}_x \to \mathcal{F}''_x$ is surjective and
$\text{depth}_{\mathcal{O}_{X, x}}(\mathcal{F}''_x) = 1$
for $x \in Z$ such that there exists an immediate specialization
$x' \leadsto x$ with $x' \not \in Z$ and $x' \in \text{Ass}(\mathcal{F})$,
\item $\text{depth}_{\mathcal{O}_{X, x}}(\mathcal{F}''_x) \geq 2$
for the remaining $x \in Z$.
\end{enumerate}
If $f : Y \to X$ is a Cohen-Macaulay morphism with $Y$ Noetherian,
then $f^*\mathcal{F} \to f^*\mathcal{F}''$ satisfies the same properties
with respect to $f^{-1}(Z) \subset Y$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DX5 >>>>>

<<<<< BEGIN opening of the section that contains tag 0DX5 >>>>>
\section{Improving coherent modules}
\label{section-improve}

\noindent
Similar constructions can be found in \cite{EGA} and more recently in
\cite{Kollar-local-global-hulls} and \cite{Kollar-variants}.
<<<<< END opening of the section that contains tag 0DX5 >>>>>

<<<<< BEGIN library documentation on tag 0DX5, from CorrectedImprovement.lean, declaration docstring (excerpt) >>>>>
/-! # The corrected form of [Stacks, Tag 0DX5] [Stacks, Tag 0DX5] asserts: for `X` Noetherian, universally catenary, with `(S₁)` formal fibres of its local rings, `Z ⊆ X` closed and `F` coherent, there is a unique map `F → F''` of coherent modules such that 1. `F_x → F''_x` is an isomorphism for `x ∉ Z`; 2. `F_x → F''_x` is surjective and `depth(F''_x) = 1` at every `x ∈ Z` *reached from outside* `Z` — an immediate specialization `x' ⤳ x` with `x' ∉ Z`, `x' ∈ Ass(F)` exists; 3. `depth(F''_x) ≥ 2` at the remaining `x ∈ Z`; and its pullback along a Cohen–Macaulay morphism `Y → X` with `Y` Noetherian has the same properties along the inverse image of `Z`. In this library these conditions are `AlgebraicGeometry.IsImprovement`. ## The existence clause is false **The existence assertion is false at the source's own hypotheses.** The refutation is the theorem `Stacks.ImprovementCounterexample.not_exists_isImprovement_cexSheaf` of `ImprovementExistenceCounterexample.lean` in this directory: `X = Spec k[u, v, w]`, `Z = V(u, v)`, `F = (u, v)~ ⊕ (k[u, v, w]/(u, w))~`, with all five hypotheses of the source machine-checked in that file. The point `(u, v, w)` is reached from `(u, w)`, so condition (2) forces `F''` to agree there, and hence at its generalization `(u, v)`, with the depth-one quotient `F'` of [Stacks, Tag 0DX3]; but `(u, v)` is not reached, `F'_{(u,v)}` is the maximal ideal of a two-dimensional regular local ring, of depth one, and condition (3) asks for depth two. The obstruction is general. At a point `x ∈ Z` which *generalizes* a reached point `z` (`AlgebraicGeometry.GeneralizesReached`), any map satisfying condition (2) at `z` is, at `x`, the localization of an isomorphism `F'
<<<<< END library documentation on tag 0DX5, from CorrectedImprovement.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DX5, from CorrectedImprovement.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0DX5, corrected form: the conditions corrected so that existence holds.** The existence clause of the source is false (`Stacks.ImprovementCounterexample.not_exists_isImprovement_cexSheaf`). Let `X` be a Noetherian, universally catenary scheme whose local rings have `(S₁)` formal fibres, `Z ⊆ X` closed and `F` coherent. Then there is a map `F ⟶ G` satisfying the corrected conditions `AlgebraicGeometry.IsCorrectedImprovement` along `Z` — the source's (1), (2) and (3), except that at the points of `Z` which generalize a point as in (2) without being one, (3) is replaced by surjectivity on stalks and depth at least one — and any two such maps are isomorphic by a unique isomorphism under `F`. This is the theorem the source's construction proves once its closed subset is chosen as the closure of the bad locus. Its pullback along a Cohen–Macaulay morphism is `AlgebraicGeometry.correctedImprovement_pullback`; the source's own conditions, whose existence is characterized by `AlgebraicGeometry.exists_isImprovement_iff_two_le_depth_depthOneQuotient`, are the primary corrected form, for the reason given in the module docstring. -/
<<<<< END library documentation on tag 0DX5, from CorrectedImprovement.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DX5, from CorrectedImprovement.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0DX5, corrected form of the existence clause.** The existence clause of the source is false: `Stacks.ImprovementCounterexample.not_exists_isImprovement_cexSheaf` of `ImprovementExistenceCounterexample.lean` refutes it for `X = Spec k[u, v, w]`, `Z = V(u, v)`, `F = (u, v)~ ⊕ (k[u, v, w]/(u, w))~`, with every hypothesis of the source witnessed. Let `X` be a Noetherian, universally catenary scheme whose local rings have `(S₁)` formal fibres, `Z ⊆ X` closed and `F` coherent, and let `F'` be the depth-one quotient of `F` along `Z` ([Stacks, Tag 0DX3]). Then a map `F ⟶ F''` of coherent modules satisfying conditions (1), (2) and (3) of the source exists **if and only if** `depth(F'_x) ≥ 2` at every point `x ∈ Z` which generalizes a point as in (2) without being one. In the counterexample this fails at `(u, v)`. The other assertions of the source hold as stated: uniqueness is `AlgebraicGeometry.improvement_unique` and the Cohen–Macaulay pullback is `AlgebraicGeometry.isImprovement_pullback`, so this is [Stacks, Tag 0DX5] with only its existence assertion corrected. The criterion is equivalent to the disjointness criterion of `AlgebraicGeometry.existsUnique_improvement_of_disjoint_closure_lowDepthNotReached`, and is stated pointwise. For the forward direction an improvement satisfies the corrected conditions (`AlgebraicGeometry.isCorrectedImprovement_of_isImprovement`), so it is isomorphic to the map of `AlgebraicGeometry.exists_isCorrectedImprovement_and_depth_eq`, whose target has the depth of `F'` at the points in question, and condition (3) bounds that depth below by two. Conversely, under the criterion that map satisfies condition (3) there as well. -/
<<<<< END library documentation on tag 0DX5, from CorrectedImprovement.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DX5, from CorrectedImprovement.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0DX5, the whole lemma in corrected form.** Let `X` be a Noetherian, universally catenary scheme whose local rings have `(S₁)` formal fibres, `Z ⊆ X` closed and `F` a coherent `𝒪_X`-module, and let `F'` be the depth-one quotient of `F` along `Z` ([Stacks, Tag 0DX3]). For maps `F ⟶ F''` satisfying conditions (1), (2) and (3) of the source (`AlgebraicGeometry.IsImprovement`, which includes coherence of `F''`): * **existence**, corrected: such a map exists if and only if `depth(F'_x) ≥ 2` at every point `x ∈ Z` which generalizes a point as in (2) without being one. The source asserts existence unconditionally, which is false: `Stacks.ImprovementCounterexample.not_exists_isImprovement_cexSheaf` refutes it at the source's hypotheses, and the criterion fails there at `(u, v)`; * **uniqueness**, as printed: any two such maps are isomorphic by a unique isomorphism under `F`; * **the pullback**, as printed: for a Cohen–Macaulay morphism `f : Y ⟶ X` with `Y` Noetherian, `f^*F ⟶ f^*F''` satisfies (1), (2) and (3) with respect to `f^{-1}(Z) ⊆ Y`. The three parts are `AlgebraicGeometry.exists_isImprovement_iff_two_le_depth_depthOneQuotient`, `AlgebraicGeometry.improvement_unique` and `AlgebraicGeometry.isImprovement_pullback`. The correction is the one recorded for 0DX5 in `errata.md`. -/
<<<<< END library documentation on tag 0DX5, from CorrectedImprovement.lean, declaration docstring (excerpt) >>>>>

## Tag 0DZ2 (examples-defos-lemma-lift-equivalence-module)

<<<<< BEGIN Stacks text as printed, tag 0DZ2 >>>>>
\begin{lemma}
\label{lemma-lift-equivalence-module}
Consider a commutative diagram of Noetherian rings
$$
\xymatrix{
A' \ar[d] \ar[r] &
P' \ar[d] \ar[r] &
Q' \ar[d] \\
A \ar[r] &
P \ar[r] &
Q
}
$$
with cartesian squares, with flat horizontal arrows, and with
surjective vertical arrows whose kernels are nilpotent.
Let $J' \subset P'$ be an ideal such that $P'/J' = Q'/J'Q'$.
Let $M$ be an $A$-flat $P$-module.
Assume for all $g \in J'$ there exists an $A'$-flat $(P')_g$-module
lifting $M_g$. Then the following are equivalent
\begin{enumerate}
\item $M$ has an $A'$-flat lift to a $P'$-module, and
\item $M \otimes_P Q$ has an $A'$-flat lift to a $Q'$-module.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DZ2 >>>>>

<<<<< BEGIN opening of the section that contains tag 0DZ2 >>>>>
\section{Deformations of completions}
\label{section-compare}

\noindent
In this section we compare the deformation problem posed
by an algebra and its completion.
We first discuss ``liftability''.
<<<<< END opening of the section that contains tag 0DZ2 >>>>>

<<<<< BEGIN library documentation on tag 0DZ2, from FlatModuleLiftBaseChangeAbstract.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0DZ2, corrected (Stacks erratum).** Let `A' → P' → Q'` lie over `A → P → Q`, with `A' → A`, `P' → P`, `Q' → Q` surjective, `ker(P' → P) = I·P'` and `ker(Q' → Q) = I·Q'` for `I = ker(A' → A)` (the two squares are cocartesian), `A' → P'`, `P' → Q'`, `P → Q` flat and `P` Noetherian. Let `J' ⊂ P'` be an ideal with `P'/J' = Q'/J'Q'`, let `M` be a `P`-module, finite over `P` and flat over `A`, and let `N ≅ Q ⊗_P M`. If `M_g` has an `A'`-flat lift to `(P')_g` for every `g ∈ J'` and `I² = 0`, then `M` has an `A'`-flat lift to a `P'`-module if and only if `N` has an `A'`-flat lift to a `Q'`-module. Stacks 0DZ2 as printed asks `I` to be nilpotent and does not ask `M` to be finite, and in that form the implication (2) ⇒ (1) is false: `Deformation.Examples.ArtinSchreier.not_flatModuleLiftBaseChangeStatementFaithful` is a counterexample with `I³ = 0`, `I² ≠ 0` and `M` cyclic, satisfying every hypothesis of the source. The two hypotheses added here are the correction recorded in `errata.md`: `I² = 0` is sharp by that counterexample, and finiteness of `M` is what the source's own proof uses ("here we use that `P` is Noetherian and `M` finite", at Stacks 0A6A). The implication (1) ⇒ (2) holds at the source's hypotheses with no addition, as `Deformation.HasFlatModuleLift.baseChange`. The proof is the source's proof with its induction step removed: it transports to this shape the form proved in `StacksFrontier.Deformation.FlatModuleLiftLocalization`, which allows `I` to be nilpotent provided the thickening `P' → P` is square-zero. -/
<<<<< END library documentation on tag 0DZ2, from FlatModuleLiftBaseChangeAbstract.lean, declaration docstring (excerpt) >>>>>

## Tag 0E1T (more-algebra-lemma-more-relative-pseudo-coherent-is-moot)

<<<<< BEGIN Stacks text as printed, tag 0E1T >>>>>
\begin{lemma}
\label{lemma-more-relative-pseudo-coherent-is-moot}
Let $R \to B \to A$ be ring maps with $\varphi : B \to A$ surjective and
$R \to B$ and $R \to A$ flat and of finite presentation. For $K \in D(A)$
denote $\varphi_*K \in D(B)$ the restriction.
The following are equivalent
\begin{enumerate}
\item $K$ is pseudo-coherent,
\item $K$ is pseudo-coherent relative to $R$,
\item $K$ is pseudo-coherent relative to $A$,
\item $\varphi_*K$ is pseudo-coherent,
\item $\varphi_*K$ is pseudo-coherent relative to $R$.
\end{enumerate}
Similar holds for $m$-pseudo-coherence.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E1T >>>>>

<<<<< BEGIN opening of the section that contains tag 0E1T >>>>>
\section{Pseudo-coherent and perfect ring maps}
\label{section-pseudo-coherent-perfect-ring-map}

\noindent
We can define these types of ring maps as follows.
<<<<< END opening of the section that contains tag 0E1T >>>>>

<<<<< BEGIN library documentation on tag 0E1T, from Surjection.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0E1T.** Let `R → B → A` be ring maps with `B → A` surjective and `B`, `A` flat and of finite presentation over `R`, and let `K ∈ D(A)` with restriction `Kₑ ∈ D(B)`. Then `K` is pseudo-coherent, `K` is pseudo-coherent relative to `R`, `K` is pseudo-coherent relative to `B`, `Kₑ` is pseudo-coherent, and `Kₑ` is pseudo-coherent relative to `R` are equivalent; the same holds for `m`-pseudo-coherence. Item (3) is printed "relative to `A`" in the source, a typo for "relative to `B`" (the proof derives (3) ⇔ (4) from the definition using that `B → A` is surjective); see `errata.md`. -/
<<<<< END library documentation on tag 0E1T, from Surjection.lean, declaration docstring (excerpt) >>>>>

## Tag 0E30 (duality-lemma-relative-dualizing-composition)

<<<<< BEGIN Stacks text as printed, tag 0E30 >>>>>
\begin{lemma}
\label{lemma-relative-dualizing-composition}
Let $f : Y \to X$ and $X \to S$ be morphisms of schemes
which are flat and of finite presentation.
Let $(K, \xi)$ and $(M, \eta)$
be a relative dualizing complex for $X \to S$ and $Y \to X$.
Set $E = M \otimes_{\mathcal{O}_Y}^\mathbf{L} Lf^*K$.
Then $(E, \zeta)$ is a relative dualizing complex for $Y \to S$ for
a suitable $\zeta$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E30 >>>>>

<<<<< BEGIN opening of the section that contains tag 0E30 >>>>>
\section{Relative dualizing complexes}
\label{section-relative-dualizing-complexes}

\noindent
For a proper, flat morphism of finite presentation we have a
rigid relative dualizing complex, see
Remark \ref{remark-relative-dualizing-complex} and
Lemma \ref{lemma-van-den-bergh}. For a separated and finite type
morphism $f : X \to Y$ of Noetherian schemes, we can consider
$f^!\mathcal{O}_Y$. In this section we define relative dualizing complexes
for morphisms which are flat and locally of finite presentation
(but not necessarily quasi-separated or quasi-compact) between
schemes (not necessarily locally Noetherian).
We show such complexes exist, are unique up to unique
isomorphism, and agree with the cases mentioned above.
Before reading this section, please read
Dualizing Complexes, Section
\ref{dualizing-section-relative-dualizing-complexes}.
<<<<< END opening of the section that contains tag 0E30 >>>>>

<<<<< BEGIN library documentation on tag 0E30, from RelativeDualizingComplexComposite.lean, module docstring (excerpt) >>>>>
tacks 0E2T). Then `E = M ⊗ᴸ_{𝒪_Y} Lf^*K` is the first component of a relative dualizing complex `(E, ζ)` for `f ≫ g` (Stacks 0E30), on the diagonal open `W' ⊆ Y ×_S Y` built from those of `g` and `f` in `StacksFrontier.AlgebraicGeometry.Duality.RelativeDualizingComplexCompositeDiagonal`. ## The proof * `E` is `S`-perfect: `AlgebraicGeometry.Scheme.Hom.isPerfectRelativeTo_comp_derivedTensor_of_stalkBound` together with the pointwise bound `AlgebraicGeometry.Scheme.Hom.relativeStalkTensorBound` (the stalk of `M ⊗ᴸ Lf^*K` is `M_y ⊗ᴸ_{𝒪_{X,x}} K_x`, and Stacks 0B66). * `R ℰom(𝒪_V, L pr₁^*E|_{W'}) ≅ L pr₁^*M|_V` (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.nonempty_compExactSupport_iso_of_isIso_diagonal`), from the invertibility of the diagonal of Stacks 0BYS at `(L pr₁^*M|_{W'}, L(f × f)^* L pr₁^*K|_W, δ_*𝒪_V)`. That diagonal is invertible by the relative form of Stacks 0ATN (3) (`isIso_derivedTensorHomDiagonal_derivedPullback_of_locallyHasRelativeTorAmplitudeGE` in `Stacks.Cohomology.DerivedInternalHomPullback`), because `L pr₁^*M|_{W'}` has locally bounded Tor amplitude over `𝒪_W` along `f × f` (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.exists_hasTorAmplitudeOver_compProd`). * Then `R ℰom(𝒪_Y, L pr₁^*E|_{W'}) ≅ 𝒪_Y[0]` by Stacks 0E2I and `η` (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.nonempty_comp_diagonalExactSupport_iso`), and such an isomorphism is induced by a map `ζ : Δ_*𝒪_Y ⟶ L pr₁^*E|_{W'}` (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.exists_isIso_diagonalAction`). ## A gap in the source's proof The source applies Stacks 0E2N on `Y ×_S Y` with tensor factor `Lq^*M`. Stacks 0E2N asks the tensor factor to have Tor amplitude bounded below over `𝒪_{Y ×_S Y}`, and `Lq^*M` need not: for `X = S = Spec k` and `Y = Spec B` with `B` Artinian and not Gorenstein, `M = ω_B`, the module `ω_B ⊗_k B` has infinite Tor dimension over `B ⊗_k B`, since `ω_B` has infinite projective dimension over `B`. What is true, and what the proof here uses, is that `Lq^*M` has Tor amplitude bounded below relative to `f × f`, over `𝒪_{X ×_S X}`; with that hypothesis the diagonal of Stacks 0BYS is still invertible. This is the sheaf-level form of the argument of the algebraic version, Stacks 0E2H, run over `A ⊗_R A` (see `StacksFrontier.RingTheory.Dualizing.RelativeCompositionTorAmplitude`). ## Main results * `AlgebraicGeometry.Scheme.Hom.IsRelativeDualizingComplex.comp`: Stacks 0E30. ## References * [Stacks Project, Lemma 48.28.11 (Tag 0E30)](https://stacks.math.columbia.edu/tag/0E30) * [Stacks Project, Tag 0E2H](https://stacks.math.columbia.edu/tag/0E2H) * [Stacks Project, Tag 0E2N](https://stacks.math.columbia.edu/tag/0E2N) -/
<<<<< END library documentation on tag 0E30, from RelativeDualizingComplexComposite.lean, module docstring (excerpt) >>>>>

## Tag 0EGZ (more-algebra-remark-awkward)

<<<<< BEGIN Stacks text as printed, tag 0EGZ >>>>>
\begin{remark}
\label{remark-awkward}
The awkwardness in the statement of Lemma \ref{lemma-dejong-kollar-kovacs}
is partly due to the fact that there are no
obvious maps between the modules $\Ext^i_{A_n}(M_n, N_n)$
for varying $n$. What we may conclude from the
lemma is that there exists a $c \geq 0$ such that
for $m \gg n \gg 0$ there are (canonical) maps
$$
I^c\Ext^i_{A_n}(M_m, N_m)/I^n\Ext^i_{A_n}(M_m, N_m) \to
\Ext^i_{A_n}(M_n, N_n)/\Ext^i_{A_n}(M_n, N_n)[I^c]
$$
whose kernel and cokernel are annihilated by $I^c$.
This is the (weak) sense in which we get a system of modules.
\end{remark}
<<<<< END Stacks text as printed, tag 0EGZ >>>>>

<<<<< BEGIN opening of the section that contains tag 0EGZ >>>>>
\section{Systems of modules}
\label{section-systems}

\noindent
Let $I$ be an ideal of a Noetherian ring $A$. In this section
we add to our knowledge of the relationship between finite modules
over $A$ and systems of finite $A/I^n$-modules.
<<<<< END opening of the section that contains tag 0EGZ >>>>>

<<<<< BEGIN library documentation on tag 0EGZ, from Comparison.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0EGZ.** There are powers `I ^ c` and `I ^ d` such that, for `m ≫ n ≫ 0`, canonical maps from `I ^ c Ext_{A_m}^i(M_m,N_m) / I ^ n Ext_{A_m}^i(M_m,N_m)` to `Ext_{A_n}^i(M_n,N_n) / Ext_{A_n}^i(M_n,N_n)[I ^ c]` have kernel and cokernel annihilated by `I ^ d`. The displayed factorization characterizes these maps in terms of mutually inverse representatives of the isomorphism of Tag 0EGY. This is the corrected form of the remark. As printed, Stacks asks for one exponent `c` that both defines the maps and annihilates their kernels and cokernels; that is false, for any choice of maps (see `errata.md`): for `A = k[x, y, z]`, `I = (x, y, z)`, `M = A / (x)`, `N = A / (x²)` and `i = 0` it is refuted by `ExtComparisonCounterexample.not_exists_extOfAdicQuotients_comparison_one_exponent`. Here the maps live on `I ^ c`-multiples with `c` the total delay of the two representatives, and their kernels and cokernels are annihilated by a possibly larger power `I ^ d`. -/
<<<<< END library documentation on tag 0EGZ, from Comparison.lean, declaration docstring (excerpt) >>>>>

