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

Tags in this packet, in order: 0DHL, 0DJA, 07IM, 0EF6, 0E65, 0DKI, 0DNJ, 053Y, 0DPW, 0EFM, 0DNI, 0EH0, 0E7P

## Tag 0DHL (spaces-simplicial-lemma-cohomological-descent-for-ph-hypercovering)

<<<<< BEGIN Stacks text as printed, tag 0DHL >>>>>
\begin{lemma}
\label{lemma-cohomological-descent-for-ph-hypercovering}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
Let $U$ be a simplicial algebraic space over $S$. Let $a : U \to X$
be an augmentation. If $a : U \to X$ is a proper hypercovering of $X$,
then for $K \in D^+(X_\etale)$
$$
K \to Ra_*(a^{-1}K)
$$
is an isomorphism. Here $a : \Sh(U_\etale) \to \Sh(X_\etale)$
is as in Section \ref{section-simplicial-algebraic-spaces}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DHL >>>>>

<<<<< BEGIN opening of the section that contains tag 0DHL >>>>>
\section{Proper hypercoverings of algebraic spaces}
\label{section-proper-hypercovering-spaces}

\noindent
This section is the analogue of Section \ref{section-proper-hypercovering}
for the case of algebraic spaces.
The reader who wishes to do so, can replace ``algebraic space''
everywhere with ``scheme'' and get equally valid results.
This has the advantage of replacing the references to
More on Cohomology of Spaces, Section
\ref{spaces-more-cohomology-section-ph-etale}
with references to
\'Etale Cohomology, Section \ref{etale-cohomology-section-ph-etale}.

\medskip\noindent
We fix a base scheme $S$.
Let $X$ be an algebraic space over $S$ and let $U$ be a simplicial
algebraic space over $S$. Assume we have an augmentation
$$
a : U \to X
$$
See Section \ref{section-simplicial-algebraic-spaces}.
We say that $U$ is a {\it proper hypercovering} of $X$ if
\begin{enumerate}
\item $U_0 \to X$ is proper and surjective,
\item $U_1 \to U_0 \times_X U_0$ is proper and surjective,
\item $U_{n + 1} \to (\text{cosk}_n\text{sk}_n U)_{n + 1}$
is proper and surjective for $n \geq 1$.
\end{enumerate}
The category of algebraic spaces over $S$ has all finite limits, hence the
coskeleta used in the formulation above exist.
$$
\fbox{Principle: Proper hypercoverings can be
used to compute \'etale cohomology.}
$$
The key idea behind the proof of the principle is to compare the
ph and \'etale topologies on the category $\textit{Spaces}/S$.
Namely, the ph topology is stronger than the \'etale topology and we have
(a) a proper surjective map defines a ph covering, and
(b) ph cohomology of sheaves pulled back from the small \'etale site
agrees with \'etale cohomology as we have seen in
More on Cohomology of Spaces, Section
\ref{spaces-more-cohomology-section-ph-etale}.

\medskip\noindent
All results in this section generalize to the case
where $U \to X$ is merely a ``ph hypercovering'', meaning a
hypercovering of $X$ in the site $(\textit{Spaces}/S)_{ph}$
as defined in Section \ref{section-hy
<<<<< END opening of the section that contains tag 0DHL >>>>>

<<<<< BEGIN library documentation on tag 0DHL, from ProperHypercoveringDerivedDescent.lean, comment on the tag attribute (excerpt) >>>>>
for `K` with torsion cohomology sheaves; the torsion hypothesis is required: for `K = ℚ` the statement is false
<<<<< END library documentation on tag 0DHL, from ProperHypercoveringDerivedDescent.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DHL, from ProperHypercoveringDerivedDescent.lean, declaration docstring (excerpt) >>>>>
/-! # Cohomological descent along a proper hypercovering of algebraic spaces Let `S` be a scheme, `X` an algebraic space over `S` and `a : U → X` a proper hypercovering of `X` by a simplicial algebraic space (Section 0DHI), with the morphism of topoi `a : Sh(U_étale) → Sh(X_étale)` of Section 0DE7. This file proves the corrected statements of Stacks 0DHL and Stacks 0DHM: for `K ∈ D⁺(X_étale)` with torsion cohomology sheaves, `K = Ra_*(a⁻¹K)` and `RΓ(X_étale, K) = RΓ(U_étale, a⁻¹K)`. The source states both for every `K ∈ D⁺(X_étale)`. As printed they fail for `K = ℚ`, and their proofs use the torsion hypothesis through Stacks 0DGU; the counterexample (the Čech nerve of the blow-up of a normal surface singularity whose exceptional curve is a nodal cubic) is described in the docstring of `AlgebraicGeometry.Space.isIso_etaleAugmentation_derivedPlusUnit_of_isProperHypercovering`. ## The proof Choose a big ph site `(Spaces/S)_ph` on the algebraic spaces over `S` (`AlgebraicGeometry.BigFppfSite.bigPHSpaceSite`) and consider the commutative diagram of topoi of Tag 0DHJ ``` Sh((Spaces/U)_{ph, total}) --h--> Sh(U_étale) | a_ph | a Sh((Spaces/X)_ph) --h₋₁--> Sh(X_étale) ``` For an abelian sheaf `F` on `X_étale`: * the units of `h`, `a_ph` and `h₋₁` are invertible (Stacks 0DGT, part (1), degreewise, the proof of Tag 0DHK, Stacks 0DA8), so the unit `F → a_* a⁻¹ F` is invertible; * if `F` is torsion, `h₋₁⁻¹ F` is acyclic for `h₋₁,*` (Stacks 0DGT, part (2)), `a_ph⁻¹ h₋₁⁻¹ F` is acyclic for `a_ph,*` (Stacks 0D8N, `U` being a ph hypercovering by Stacks 0DFI) and for `h_*` (Stacks 0DGT, part (2), degreewise), so `a⁻¹ F` is acyclic for `a_*`. This is the computation `Ra_*a⁻¹ = Ra_* Rh_* h⁻¹ a⁻¹ = Rh₋₁,* Ra_{ph,*} a_ph⁻¹ h₋₁⁻¹ = id` of the source on a single torsion sheaf, carried out by `CategoryTheory.Adjunction.isIso_unit_app_of_comp_iso` and `CategoryTheory.Adjunction.isZero_rightDerived_of_comp_iso`. A complex with torsion cohomology sheaves is a complex of torsion sheaves (Stacks 0DD7), and Leray's a
<<<<< END library documentation on tag 0DHL, from ProperHypercoveringDerivedDescent.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DHL, from ProperHypercoveringDerivedDescent.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0DHL**, corrected statement. Let `S` be a scheme, `X` an algebraic space over `S`, `U` a simplicial algebraic space over `S` and `a : U → X` an augmentation. If `a : U → X` is a proper hypercovering of `X`, then for `K ∈ D⁺(X_étale)` with torsion cohomology sheaves the canonical map `K → Ra_*(a⁻¹K)` is an isomorphism, where `a : Sh(U_étale) → Sh(X_étale)` is the morphism of topoi of Section 0DE7. Here `X = A.right`, `U = A.left` and `a = A.hom`; `X_étale` is the spaces-étale site of `X`, the proper hypercovering condition is Section 0DHI (`AlgebraicGeometry.Space.IsProperHypercovering`), and `D⁺` is the bounded below derived category of abelian sheaves. The map is the unit at `K` of the adjunction `a⁻¹ ⊣ Ra_*` on `D⁺`, `a⁻¹` being exact and applied degreewise. The source states this for every `K ∈ D⁺(X_étale)`, and as printed it fails for `K = ℚ`; its proof cites Stacks 0DGU, a statement about complexes with torsion cohomology sheaves. Counterexample: let `k` be an algebraically closed field of characteristic `≠ 2`, let `f = y²z - x³ - x²z + z⁴`, and let `X` be the spectrum of the strict henselization of `k[x, y, z]/(f)` at the origin. The tangent cone of `X` is the nodal cubic `N = V(y²z - x³ - x²z) ⊂ ℙ²`, and the blow-up `π : Y → X` of the closed point is regular, with exceptional curve `E ≅ N` (in the chart `z = 1` its equation is `y² - x³ - x² + z = 0`). Let `U` be the Čech nerve of the proper surjective morphism `π`, a proper hypercovering of `X`. Since `Y ×_X ⋯ ×_X Y = Δ(Y) ∪ E × ⋯ × E`, closed Mayer-Vietoris gives `RΓ(U_étale, ℚ) = fib(RΓ(Y, ℚ) ⊕ ℚ → RΓ(E, ℚ))`. As `Y` is normal and connected, `H¹(Y, ℚ) = 0`, while `H¹(E, ℚ) = ℚ`; hence `H²(U_étale, ℚ) = ℚ`. But `X` is strictly henselian local, so `H²(X_étale, ℚ) = 0`, and `ℚ → Ra_*a⁻¹ℚ` is not an isomorphism. The torsion hypothesis on `K` is the correction. The proof is that of the source: a big ph site `(Spaces/S)_ph` on the algebraic spaces over `S` exists (`AlgebraicGeometry.BigFppfSite.bigPHSpaceSite`), and in it the square of Tag 0DHJ, the comparison of ph and étale cohomology of torsion sheaves (Stacks 0DGT, Stacks 0DGU), and descent along the ph hypercovering `U` of `X` (Stacks 0DA8, Stacks 0D8N) give `Ra_*a⁻¹K = Rh₋₁,* Ra_{ph,*} a_ph⁻¹ h₋₁⁻¹ K = K`; see `AlgebraicGeometry.BigPHSpaceSite.isIso_etaleAugmentation_derivedPlusUnit_of_torsion`. -/
<<<<< END library documentation on tag 0DHL, from ProperHypercoveringDerivedDescent.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DHL, from ProperHypercoveringDerivedDescent.lean, module docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0DHM**, corrected statement. Let `S` be a scheme, `X` an algebraic space over `S`, `U` a simplicial algebraic space over `S` and `a : U → X` an augmentation. If `a : U → X` is a proper hypercovering of `X`, then `RΓ(X_étale, K) = RΓ(U_étale, a⁻¹K)` for `K ∈ D⁺(X_étale)` with torsion cohomology sheaves, where `a : Sh(U_étale) → Sh(X_étale)` is the morphism of topoi of Section 0DE7. The isomorphism is the canonical one: `RΓ(X_étale, -)` of the unit `K → Ra_*a⁻¹K` followed by the factorisation `RΓ(U_étale, -) = RΓ(X_étale, -) ∘ Ra_*` of Cohomology on Sites, Remark 08J6 (`Stacks.LerayPullbackComparison.lerayPullback`), invertible by `isIso_etaleAugmentation_derivedPlusUnit_of_isProperHypercovering` (Stacks 0DHL). As for Stacks 0DHL, the source states this for every `K ∈ D⁺(X_étale)`, and as printed it fails for `K = ℚ`: for the Čech nerve `U` of the blow-up `Y → X` of the strictly henselian surface singularity described at `isIso_etaleAugmentation_derivedPlusUnit_of_isProperHypercovering`, `H²(U_étale, ℚ) = ℚ` while `H²(X_étale, ℚ) = 0`. The torsion hypothesis on `K` is the correction. -/
<<<<< END library documentation on tag 0DHL, from ProperHypercoveringDerivedDescent.lean, module docstring (excerpt) >>>>>

## Tag 0DJA (perfect-lemma-single-complex-base-change-condition-inherited)

<<<<< BEGIN Stacks text as printed, tag 0DJA >>>>>
\begin{lemma}
\label{lemma-single-complex-base-change-condition-inherited}
Let
$$
\xymatrix{
X' \ar[r]_{g'} \ar[d]_{f'} &
X \ar[d]^f \\
S' \ar[r]^g &
S
}
$$
be a cartesian diagram of schemes. Let $K \in D_\QCoh(\mathcal{O}_X)$
and let $L(g')^*K \to K'$ be a map in $D_\QCoh(\mathcal{O}_{X'})$.
If the equivalent conditions of
Lemma \ref{lemma-single-complex-base-change-condition} hold, then
\begin{enumerate}
\item for $E \in D_\QCoh(\mathcal{O}_X)$ the equivalent
conditions of Lemma \ref{lemma-single-complex-base-change-condition} hold
for $L(g')^*(E \otimes^\mathbf{L} K) \to L(g')^*E \otimes^\mathbf{L} K'$,
\item if $E$ in $D(\mathcal{O}_X)$ is perfect the equivalent conditions of
Lemma \ref{lemma-single-complex-base-change-condition} hold for
$L(g')^*R\SheafHom(E, K) \to R\SheafHom(L(g')^*E, K')$, and
\item if $K$ is bounded below and $E$ in $D(\mathcal{O}_X)$
pseudo-coherent the equivalent conditions of
Lemma \ref{lemma-single-complex-base-change-condition} hold for
$L(g')^*R\SheafHom(E, K) \to R\SheafHom(L(g')^*E, K')$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DJA >>>>>

<<<<< BEGIN opening of the section that contains tag 0DJA >>>>>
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
<<<<< END opening of the section that contains tag 0DJA >>>>>

<<<<< BEGIN library documentation on tag 0DJA, from DerivedSheafHomPseudoCoherentTorDimension.lean, declaration docstring (excerpt) >>>>>
/-! # Base change for `R𝓗om` out of a pseudo-coherent object, along `g` of finite Tor dimension Let ``` X' --g'--> X | | f' f v v S' --g---> S ``` be a cartesian square of schemes with `g` of finite Tor dimension, `K ∈ D(𝒪_X)` bounded below, `K' ∈ D(𝒪_{X'})` and `φ : L(g')^*K ⟶ K'` such that the map of Stacks 0DJ7 is an isomorphism at every point of `X'` and in every degree, which is condition (1) of Stacks 0DJ8. Then for every pseudo-coherent `E ∈ D(𝒪_X)` the same holds for the comparison `L(g')^*R𝓗om(E, K) ⟶ R𝓗om(L(g')^*E, K')`. This is Stacks 0DJA (3) with the hypothesis "`g` has finite Tor dimension" added. As printed, with no condition on `g`, part (3) is false: `AlgebraicGeometry.not_pointwiseBaseChangeSheafHomOfPseudoCoherent` is a counterexample over `ℤ/4`, with `g : Spec ℤ/2 ⟶ Spec ℤ/4`, which is not of finite Tor dimension. ## Finite Tor dimension `g` has finite Tor dimension when `𝒪_{S'}` has Tor amplitude in some interval `[a, b]` as a `g⁻¹𝒪_S`-module. Tor amplitude of a sheaf of modules is read at the stalks (Stacks 0DJJ), and the stalk of `g⁻¹𝒪_S` at `s'` is `𝒪_{S, g s'}`; the hypothesis is stated in that form: there are `a ≤ b`-bounds such that every local ring `𝒪_{S', s'}` has Tor amplitude in `[a, b]` over `𝒪_{S, g s'}`. ## The proof The source represents `E_x` by a bounded above complex of finite free modules and computes the source and the target of the map of Stacks 0DJ7. The computation needs, in each degree, only finitely many terms of that complex, and that is where finite Tor dimension enters: the derived base change along `𝒪_{S, s} ⟶ 𝒪_{S', s'}` of an object bounded below by `c` is bounded below by `c + a`. The proof here fixes a point `x'` and a degree `n` and makes that truncation precise: * `K` is bounded below by some `a₁`, so `K'` is bounded below by `a₁ + a` (`AlgebraicGeometry.isGE_of_isIso_baseChangeCohomologyMap`); * on an open `U ∋ g' x'` there is a distinguished triangle `P ⟶ E|_U ⟶ C ⟶ P[1]` with `P` perfect and `C` concentrated in degrees `≤ m`, for `m` far below `n` (`AlgebraicGeometry.exists_isPerfect_distTriang_derivedPullback_ι`); * over the restricted cartesian square `g'⁻¹(U) ⟶ U`, the condition holds for `P` by Stacks 0DJA (2), and passes to `E|_U` in degree `n` because the cones of `R𝓗om(E|_U, K) ⟶ R𝓗om(P, K)` and of its counterpart 
<<<<< END library documentation on tag 0DJA, from DerivedSheafHomPseudoCoherentTorDimension.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DJA, from DerivedSheafHomPseudoCoherentTorDimension.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0DJA (3), corrected: `g` of finite Tor dimension.** For a cartesian square of schemes with `g` of finite Tor dimension (every `𝒪_{S', s'}` of Tor amplitude in a fixed interval `[a, b]` over `𝒪_{S, g s'}`), if the map of Stacks 0DJ7 at `(K, K', φ)` is an isomorphism at every point of `X'` and in every degree and `K` is bounded below, then so is the one at the comparison `L(g')^*R𝓗om(E, K) ⟶ R𝓗om(L(g')^*E, K')`, for every pseudo-coherent `E` in `D(𝒪_X)`. As printed, with no condition on `g`, part (3) is false: `AlgebraicGeometry.not_pointwiseBaseChangeSheafHomOfPseudoCoherent` is a counterexample with `g : Spec ℤ/2 ⟶ Spec ℤ/4`. -/
<<<<< END library documentation on tag 0DJA, from DerivedSheafHomPseudoCoherentTorDimension.lean, module docstring (excerpt) >>>>>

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

## Tag 0EF6 (local-cohomology-lemma-local-cohomology-ss)

<<<<< BEGIN Stacks text as printed, tag 0EF6 >>>>>
\begin{lemma}
\label{lemma-local-cohomology-ss}
Let $A$ be a ring and let $T, T' \subset \Spec(A)$ subsets
stable under specialization. For $K \in D^+(A)$
there is a spectral sequence
$$
E_2^{p, q} = H^p_T(H^p_{T'}(K)) \Rightarrow H^{p + q}_{T \cap T'}(K)
$$
as in Derived Categories, Lemma
\ref{derived-lemma-grothendieck-spectral-sequence}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EF6 >>>>>

<<<<< BEGIN opening of the section that contains tag 0EF6 >>>>>
\section{More general supports}
\label{section-supports}

\noindent
Let $A$ be a Noetherian ring. Let $M$ be an $A$-module.
Let $T \subset \Spec(A)$ be a subset stable under specialization
(Topology, Definition \ref{topology-definition-specialization}).
Let us define
$$
H^0_T(M) = \colim_{Z \subset T} H^0_Z(M)
$$
where the colimit is over the directed partially ordered set of
closed subsets $Z$ of $\Spec(A)$ contained in
$T$\footnote{Since $T$ is stable under specialization
we have $T = \bigcup_{Z \subset T} Z$, see
Topology, Lemma \ref{topology-lemma-stable-specialization}.}.
In other words, an element $m$ of $M$ is in $H^0_T(M) \subset M$
if and only if the support $V(\text{Ann}_R(m))$ of $m$
is contained in $T$.
<<<<< END opening of the section that contains tag 0EF6 >>>>>

<<<<< BEGIN library documentation on tag 0EF6, from SpectralSequence.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0EF6.** The Grothendieck spectral sequence for local cohomology with two supports: for specialization-closed subsets `T` and `T'` of the spectrum of a Noetherian ring and a bounded-below derived object `X`, there is a spectral sequence with second page `H^p_T(H^q_{T'}(X))` converging to `H^{p+q}_{T ∩ T'}(X)`. Two points where this departs from the printed form of the tag. Its hypothesis reads "let `A` be a ring", but `H^0_T` is introduced in that section only for a Noetherian ring, every other statement of the section carries the hypothesis, and the tag's own proof invokes the adjointness of `RΓ_T`, established only over a Noetherian ring (Tags 0EF2, 0EF3, 0EF4). Noetherianity is what the proof below needs too: it is Baer's criterion that makes sections with support in `T` of an injective module injective, and that is the acyclicity input of Tag 015N. Second, the displayed second page of the tag is `H^p_T(H^p_{T'}(K))`, where the inner `p` is a slip — its own abutment `H^{p + q}` exhibits two independent indices — and the Grothendieck form `H^q_{T'}` is the one proved here. -/
<<<<< END library documentation on tag 0EF6, from SpectralSequence.lean, declaration docstring (excerpt) >>>>>

## Tag 0E65 (curves-lemma-rational-bridge-field-extension)

<<<<< BEGIN Stacks text as printed, tag 0E65 >>>>>
\begin{lemma}
\label{lemma-rational-bridge-field-extension}
Let $k$ be a field. Let $X$ be a proper scheme over $k$ having dimension $1$
and $H^0(X, \mathcal{O}_X) = k$. Assume the singularities of $X$ are
at-worst-nodal. Let $C \subset X$ be a rational bridge
(Example \ref{example-rational-bridge}).
For any field extension $K/k$ the base change $C_K \subset X_K$
is a finite disjoint union of rational bridges.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E65 >>>>>

<<<<< BEGIN opening of the section that contains tag 0E65 >>>>>
\section{Contracting rational bridges}
\label{section-contracting-rational-bridges}

\noindent
In this section we discuss the next simplest possible case (after the case
discussed in Section \ref{section-contracting-rational-tails}) of contracting
a scheme to improve positivity properties of its canonical sheaf.
<<<<< END opening of the section that contains tag 0E65 >>>>>

<<<<< BEGIN library documentation on tag 0E65, from BaseChangeUnion.lean, comment on the tag attribute (excerpt) >>>>>
Corrected statement. Stacks asserts that C_K is a finite DISJOINT union of rational bridges; that is false as printed: for the rational bridge C = V(T₀² + T₁²) of X = V(T₂(T₀² + T₁²)) ⊂ P²_ℝ, the base change C_ℂ is two lines meeting in a point, connected and reducible (`Stacks.Curves.DegenerateConic.not_exists_iso_sigma_isRationalBridge_degenerateConic`). Proved here at the tag's own hypotheses, for every field extension K/k, with disjoint union replaced by union: C_K is the scheme-theoretic union of finitely many rational bridges of X_K, the reduced irreducible components of X_K over C.
<<<<< END library documentation on tag 0E65, from BaseChangeUnion.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0E65, from BaseChangeUnion.lean, declaration docstring (excerpt) >>>>>
/-! # Rational bridges after an arbitrary extension of the ground field: the union form Let `X` be a proper one-dimensional scheme over a field `k` with `H⁰(X, 𝒪_X) = k` and at worst nodal singularities, and let `C ⊆ X` be a rational bridge. For an *arbitrary* field extension `K/k` the inverse image of `C` in the base change `X_K` is the scheme-theoretic union of the reduced structures on the irreducible components of `X_K` lying over `C`, and every one of those components is a rational bridge of `X_K`. ## Main results * `AlgebraicGeometry.exists_finset_isRationalBridge_baseChange`: **[Stacks, Tag 0E65], corrected** from a disjoint union to a union (the disjoint form is false as printed), for an arbitrary field extension. * `Stacks.Curves.isRationalBridge_vanishingIdeal_component_baseChange`: an irreducible component of `X_K` lying over a rational bridge is itself a rational bridge. * `Stacks.Curves.finrank_sup_complementaryCurveIdeal_component_eq_two_of_isRationalBridge`: over a separably closed extension `Ω/k` every irreducible component of `C_Ω` has complementary degree two. * `AlgebraicGeometry.genus_toSpecΓ_eq_zero_of_genus_eq_zero` and `AlgebraicGeometry.genus_eq_zero_of_genus_toSpecΓ_eq_zero`: for a proper integral scheme over a field, the genus over the ground field and the genus over the field of global functions vanish together. * `Stacks.Curves.genus_eq_zero_of_support_subset`: a reduced one-dimensional closed subcurve of a genus-zero reduced one-dimensional closed subcurve has genus zero. ## How the descent runs The complementary degree of a component of `C_K` is read off at the algebraic closure `Ω` of `K`. There the bookkeeping identity `Stacks.Curves.sum_finrank_sup_complementaryCurveIdeal_eq` applies to the inverse image of the component, whose own components all have complementary degree two by `Stacks.Curves.finrank_sup_complementaryCurveIdeal_component_eq_two` — the symmetry input of that statement being the conjugacy of the components of `C_Ω` over a separably closed extension, `Stacks.Curves.finrank_sup_complementaryCurveIdeal_eq_of_image_eq` — and the identity then collapses to `deg (Z ∩ X') = 2 h⁰(Z)`. Both sides descend to `K`, the left one by `Stacks.Curves.finrank_structureSheafCohomology_zero_sup_complementaryCurveIdeal_comap` and the right one by `AlgebraicGeometry.finrank_structureSheafCohomology_zero_comap_baseCha
<<<<< END library documentation on tag 0E65, from BaseChangeUnion.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0E65, from BaseChangeUnion.lean, module docstring (excerpt) >>>>>
/-- **[Stacks, Tag 0E65] in the union form.** Let `X` be a proper one-dimensional scheme over a field `k` with `H⁰(X, 𝒪_X) = k` and at worst nodal singularities, and let `C ⊆ X` be a rational bridge. For an arbitrary field extension `K/k` — no normality, separability, algebraicity or finiteness is assumed — the inverse image of `C` in the base change `X_K` is the scheme-theoretic *union* of a finite set of rational bridges of `X_K`, namely of the reduced structures on the irreducible components of `X_K` lying over `C`. The tag asserts a *disjoint* union, which is false as printed: over `k = ℝ` the component `C = V(T₀² + T₁²)` of the plane cubic `X = V(T₂(T₀² + T₁²)) ⊂ P²_ℝ` is a rational bridge, while `C_ℂ = V(T₀ + iT₁) ∪ V(T₀ - iT₁)` is connected and reducible, so it is not a disjoint union of integral schemes; `Stacks.Curves.DegenerateConic.not_exists_iso_sigma_isRationalBridge_degenerateConic` refutes the disjoint conclusion for this conic. This statement is the corrected tag: the same hypotheses, with "finite disjoint union" replaced by "finite union". The disjoint form holds when the bridge is moreover geometrically integral over its field of global functions `k' = Γ(C, 𝒪_C)`, and is `AlgebraicGeometry.exists_iso_sigma_isRationalBridge_baseChange`. The dichotomy behind the repair is this: a rational bridge is either geometrically integral over `k'`, and then `C_K` really is a disjoint union of `[k' ⊗_k K : K]`-many bridges, or it acquires two geometric components, meeting in one point and carrying one point of `C ∩ X'` each. In the second case the two components of `C_K` meet, so no disjoint decomposition exists, while the union form is still correct and is what this statement proves. What makes each component come out with complementary degree exactly two is a symmetry: over a separably closed extension the components of `C_Ω` all have the same image in `X` and are therefore conjugate, so their complementary degrees agree (`Stacks.Curves.finrank_sup_complementaryCurveIdeal_eq_of_image_eq`). The counting identity `Stacks.Curves.sum_finrank_sup_complementaryCurveIdeal_eq` alone does not suffice: it only says that the complementary degrees sum to twice the number of components, which a chain of three components with degrees `(1, 4, 1
<<<<< END library documentation on tag 0E65, from BaseChangeUnion.lean, module docstring (excerpt) >>>>>

## Tag 0DKI (spaces-perfect-lemma-single-complex-base-change-condition-inherited)

<<<<< BEGIN Stacks text as printed, tag 0DKI >>>>>
\begin{lemma}
\label{lemma-single-complex-base-change-condition-inherited}
Let $S$ be a scheme. Let
$$
\xymatrix{
X' \ar[r]_{g'} \ar[d]_{f'} &
X \ar[d]^f \\
S' \ar[r]^g &
S
}
$$
be a cartesian diagram of algebraic spaces over $S$.
Let $K \in D_\QCoh(\mathcal{O}_X)$ and let $L(g')^*K \to K'$
be a map in $D_\QCoh(\mathcal{O}_{X'})$. If the equivalent conditions of
Lemma \ref{lemma-single-complex-base-change-condition} hold, then
\begin{enumerate}
\item for $E \in D_\QCoh(\mathcal{O}_X)$ the equivalent
conditions of Lemma \ref{lemma-single-complex-base-change-condition} hold
for $L(g')^*(E \otimes^\mathbf{L} K) \to L(g')^*E \otimes^\mathbf{L} K'$,
\item if $E$ in $D(\mathcal{O}_X)$ is perfect the equivalent conditions of
Lemma \ref{lemma-single-complex-base-change-condition} hold for
$L(g')^*R\SheafHom(E, K) \to R\SheafHom(L(g')^*E, K')$, and
\item if $K$ is bounded below and $E$ in $D(\mathcal{O}_X)$
pseudo-coherent the equivalent conditions of
Lemma \ref{lemma-single-complex-base-change-condition} hold for
$L(g')^*R\SheafHom(E, K) \to R\SheafHom(L(g')^*E, K')$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DKI >>>>>

<<<<< BEGIN opening of the section that contains tag 0DKI >>>>>
\section{Cohomology and base change, V}
\label{section-cohomology-base-change}

\noindent
This section is the analogue of Derived Categories of Schemes, Section
\ref{perfect-section-cohomology-base-change}. In
Section \ref{section-cohomology-and-base-change-perfect}
we saw a base change theorem holds when the morphisms are tor independent.
Even in the affine case there cannot be a base change theorem without such
a condition, see
More on Algebra, Section \ref{more-algebra-section-tor-independence}.
In this section we analyze when one can get a base change result
``one complex at a time''.

\medskip\noindent
To make this work, let $S$ be a base scheme and
suppose we have a commutative diagram
$$
\xymatrix{
X' \ar[r]_{g'} \ar[d]_{f'} &
X \ar[d]^f \\
Y' \ar[r]^g &
Y
}
$$
of algebraic spaces over $S$ (usually we will assume it is cartesian).
Let $K \in D_\QCoh(\mathcal{O}_X)$
and let $L(g')^*K \to K'$ be a map in $D_\QCoh(\mathcal{O}_{X'})$.
For a geometric point $\overline{x}'$ of $X'$ consider the geometric
points
$\overline{x} = g'(\overline{x}')$,
$\overline{y}' = f'(\overline{x}')$,
$\overline{y} = f(\overline{x}) = g(\overline{y}')$
of $X$, $Y'$, $Y$.
Then we can consider the maps
$$
K_{\overline{x}}
\otimes_{\mathcal{O}_{Y, \overline{y}}}^\mathbf{L}
\mathcal{O}_{Y', \overline{y}'}
\to
K_{\overline{x}}
\otimes_{\mathcal{O}_{X, \overline{x}}}^\mathbf{L}
\mathcal{O}_{X', \overline{x}'} \to
K'_{\overline{x}'}
$$
where the first arrow is More on Algebra,
Equation (\ref{more-algebra-equation-comparison-map})
and the second comes from
$(L(g')^*K)_{\overline{x}'} =
K_{\overline{x}} \otimes_{\mathcal{O}_{X, \overline{x}}}^\mathbf{L}
\mathcal{O}_{X', \overline{x}'}$
and the given map $L(g')^*K \to K'$.
For each $i \in \mathbf{Z}$ we obtain a
$\mathcal{O}_{X, \overline{x}} \otimes_{\mathcal{O}_{Y, \overline{y}}}
\mathcal{O}_{Y', \overline{y}'}$-module structure on
$H^i(K_{\overline{x}}
\otimes_{\mathcal{O}_{Y, \overline{y}}}^\mathbf{L}
\mathcal{O}_{Y', \overline{y}'})$.
Put
<<<<< END opening of the section that contains tag 0DKI >>>>>

<<<<< BEGIN library documentation on tag 0DKI, from GeometricPointwiseBaseChangeTensorSheafHom.lean, comment on the tag attribute (excerpt) >>>>>
(3), corrected: g of finite Tor dimension added; (3) as written is false, see Stacks.Examples.PseudoCoherentSheafHomBaseChange
<<<<< END library documentation on tag 0DKI, from GeometricPointwiseBaseChangeTensorSheafHom.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DKI, from GeometricPointwiseBaseChangeTensorSheafHom.lean, declaration docstring (excerpt) >>>>>
/-! # Stacks 0DKI: the conditions of Stacks 0DKG for tensor products and internal Homs Let `g' ≫ f = f' ≫ g` be a cartesian square of algebraic spaces, `K ∈ D_QCoh(𝒪_X)`, `K' ∈ D_QCoh(𝒪_{X'})` and `φ : L(g')^*K ⟶ K'` satisfying the equivalent conditions of Stacks 0DKG, read as invertibility of the map of Equation 0DKF at every geometric point. Then the conditions hold for 1. `L(g')^*(E ⊗ᴸ K) ⟶ L(g')^*E ⊗ᴸ K'`, for `E ∈ D_QCoh(𝒪_X)`; 2. `L(g')^*R𝓗om(E, K) ⟶ R𝓗om(L(g')^*E, K')`, the map of Stacks 08JF followed by `φ`, for `E` perfect; 3. the same map, for `E` pseudo-coherent and `K` bounded below, **provided `g` has finite Tor dimension** (`AlgebraicGeometry.Space.HasFiniteTorDimension`). All three are read on affine étale quadruples through `AlgebraicGeometry.Space.geometricPointwiseBaseChange_iff_affineChartwiseBaseChange`. ## Stacks 0DKI (3) is false as written Part (3) fails without a condition on `g`. For `A = ℤ/4`, `X = Y = S = Spec A`, `f = id`, `g = g' : Spec ℤ/2 ⟶ S` the closed point, `K = 𝒪_X`, `K' = L(g')^*K`, `φ = 𝟙` and `E = (ℤ/2)^~` (pseudo-coherent), the conditions of Stacks 0DKG hold for `φ`, but not for `L(g')^*R𝓗om(E, K) ⟶ R𝓗om(L(g')^*E, K')`. As `A` is self-injective, `R𝓗om(E, K)` lies in degrees `≤ 0`, while `H^1(R𝓗om(L(g')^*E, K'))` contains `Ext^1_A(ℤ/2, ℤ/2) ≠ 0`. This is formalized as `not_forall_geometricPointwiseBaseChange_sheafHom_of_isPseudoCoherent` in the namespace `Stacks.Examples.PseudoCoherentSheafHomBaseChange`. The proof in the source breaks where it identifies `Hom^•(E_x, K_x) ⊗ᴸ R'` with `Hom^•(E_x, K_x ⊗ᴸ R')` for a bounded above complex of finite free modules `E_x`: the infinite products in the Hom complex commute with `⊗ᴸ R'` only when `R'` has finite Tor dimension. With `g` of finite Tor dimension the statement holds, and no boundedness of `K'` is needed: on every affine étale chart it follows from the conditions for `(K, K', φ)`. ## Main results * `AlgebraicGeometry.Space.geometricPointwiseBaseChange_tensor`: Stacks 0DKI (1). * `AlgebraicGeometry.Space.geometricPointwiseBaseChange_sheafHom_of_isPerfect`: Stacks 0DKI (2). * `AlgebraicGeometry.Space.geometricPointwiseBaseChange_sheafHom_of_isPseudoCoherent`: Stacks 0DKI (3), corrected: `g` of finite Tor dimension. * `AlgebraicGeometry.Space.geometricPointwiseBaseChange_tensor_and_sheafHom`: the three together. ## References * [Stacks Project, Tag 0DKI](https://stacks.math.columbia.edu/tag/0DKI) * [Stacks Project, Tag 0DKG](https://stacks.math.columbia.edu/tag/0DKG) * [Stacks Project, Tag 08JF](https://stacks.math.columbia.edu
<<<<< END library documentation on tag 0DKI, from GeometricPointwiseBaseChangeTensorSheafHom.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DKI, from PseudoCoherentSheafHomBaseChange.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0DKI (3) is false as written.** It is not true that for every cartesian square `g' ≫ f = f' ≫ g` of algebraic spaces, `K ∈ D_QCoh(𝒪_X)` bounded below and `φ : L(g')^*K ⟶ K'` in `D_QCoh(𝒪_{X'})` satisfying the conditions of Stacks 0DKG, and every pseudo-coherent `E`, the conditions of Stacks 0DKG hold for `L(g')^*R𝓗om(E, K) ⟶ R𝓗om(L(g')^*E, K')` (Stacks 08JF followed by `R𝓗om(L(g')^*E, φ)`). The counterexample has `Y = S = Spec ℤ/4` and `g : Spec ℤ/2 ⟶ S`, which has infinite Tor dimension: `not_geometricPointwiseBaseChange_sheafHom_residueObj`. The corrected statement, with `g` of finite Tor dimension, is `AlgebraicGeometry.Space.geometricPointwiseBaseChange_sheafHom_of_isPseudoCoherent`. -/
<<<<< END library documentation on tag 0DKI, from PseudoCoherentSheafHomBaseChange.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DKI, from GeometricPointwiseBaseChangeTensorSheafHom.lean, module docstring (excerpt) >>>>>
/-- **The conditions of Stacks 0DKG pass to the derived internal Hom out of a pseudo-coherent object, for `g` of finite Tor dimension** (Stacks 0DKI (3), corrected). Part (3) of the source has no condition on `g` and is false as written: see `not_forall_geometricPointwiseBaseChange_sheafHom_of_isPseudoCoherent` in the namespace `Stacks.Examples.PseudoCoherentSheafHomBaseChange` (`A = ℤ/4`, `g : Spec ℤ/2 ⟶ Spec A`, where the map of Equation 0DKF fails in degree `1`). The source proof commutes the infinite products of `Hom^•(E_x, K_x)` with `⊗ᴸ R'`, which needs `R'` of finite Tor dimension. No boundedness of `K'` is assumed: on every affine étale chart it follows from the conditions for `(K, K', φ)`. -/
<<<<< END library documentation on tag 0DKI, from GeometricPointwiseBaseChangeTensorSheafHom.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DKI, from PseudoCoherentSheafHomBaseChange.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0DKI (3) is false without a Tor-dimension condition on `g` Stacks 0DKI considers a cartesian square of algebraic spaces `g' ≫ f = f' ≫ g` over `S`, `K ∈ D_QCoh(𝒪_X)` and `L(g')^*K ⟶ K'` in `D_QCoh(𝒪_{X'})` satisfying the equivalent conditions of Stacks 0DKG. Part (3) asserts that if `K` is bounded below and `E` is pseudo-coherent, these conditions hold for `L(g')^*R𝓗om(E, K) ⟶ R𝓗om(L(g')^*E, K')`. This is false. Take `S = X = Y = Spec A` with `A = ℤ/4`, `f = 𝟙`, `g = g' : S' = X' = Spec ℤ/2 ⟶ S` the closed point, `K = 𝒪_X[0]`, `K' = L(g')^*K` with `φ = 𝟙`, and `E = (ℤ/2)^~[0]`. All hypotheses hold: `f = 𝟙` is flat, so the conditions of Stacks 0DKG hold for `(K, K', φ)`; `K` is bounded below; `E` is pseudo-coherent, `ℤ/4` being Noetherian. But the conclusion fails. `A` is self-injective, so `R𝓗om(E, K)` lies in degrees `≤ 0` and `RΓ(X, R𝓗om(E, K)) ⊗ᴸ_A ℤ/2` has no `H¹`. On the other side, `H¹(R𝓗om(L(g')^*E, K'))` receives the nonzero class of `0 ⟶ ℤ/2 ⟶ ℤ/4 ⟶ ℤ/2 ⟶ 0` in `Ext¹_A(ℤ/2, ℤ/2)`. So condition (2) of Stacks 0DKG fails on the identity chart. The proof in the Stacks Project breaks at the computation for a bounded above complex of finite free modules `E_x`. The infinite products in `Hom^•(E_x, K_x)` commute with `⊗ᴸ R'` only when `R'` has finite Tor dimension, and `ℤ/2` has infinite Tor dimension over `ℤ/4`. With `g` of finite Tor dimension the statement holds: `AlgebraicGeometry.Space.geometricPointwiseBaseChange_sheafHom_of_isPseudoCoherent`. ## Main results In the namespace `Stacks.Examples.PseudoCoherentSheafHomBaseChange`: * `not_geometricPointwiseBaseChange_sheafHom_residueObj`: the conclusion of Stacks 0DKI (3) fails for the data above. * `not_forall_geometricPointwis
<<<<< END library documentation on tag 0DKI, from PseudoCoherentSheafHomBaseChange.lean, module docstring (excerpt) >>>>>

## Tag 0DNJ (moduli-lemma-pic-functor-uniqueness-part)

<<<<< BEGIN Stacks text as printed, tag 0DNJ >>>>>
\begin{lemma}
\label{lemma-pic-functor-uniqueness-part}
Assume the geometric fibres of $X \to B$ are integral
in addition to the other assumptions in this section.
Then $\Picardfunctor_{X/B} \to B$ is separated.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DNJ >>>>>

<<<<< BEGIN opening of the section that contains tag 0DNJ >>>>>
\section{Properties of the Picard functor}
\label{section-picard-functor}

\noindent
Let $f : X \to B$ be a morphism of algebraic spaces which is flat,
proper, and of finite presentation such that moreover for every $T/B$
the canonical map
$$
\mathcal{O}_T \longrightarrow f_{T, *}\mathcal{O}_{X_T}
$$
is an isomorphism. Then the Picard functor $\Picardfunctor_{X/B}$ is an
algebraic space, see Quot, Proposition \ref{quot-proposition-pic-functor}.
There is a closed relationship with the Picard stack.
<<<<< END opening of the section that contains tag 0DNJ >>>>>

<<<<< BEGIN library documentation on tag 0DNJ, from PicardFunctorRepresentingSpace.lean, comment on the tag attribute (excerpt) >>>>>
Stated for every algebraic space representing Pic_{X/B}, i.e. with an identification c of its points over B with Pic_{X/B}, since Section 0DMD presupposes that Pic_{X/B} is an algebraic space (Stacks 0D2C); with Pic_{X/B} itself as that space this is the lemma as printed.
<<<<< END library documentation on tag 0DNJ, from PicardFunctorRepresentingSpace.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DNJ, from PicardFunctorRepresentingSpace.lean, declaration docstring (excerpt) >>>>>
/-- Let `f : X ⟶ B` be a flat, proper morphism of finite presentation of algebraic spaces with `𝒪_T ≅ f_{T,*}𝒪_{X_T}` for every scheme `T` over `B`, whose geometric fibres are integral, and let `p : H ⟶ B` be an algebraic space over `B` whose functor of points over `B` is identified (`c`) with the relative Picard functor `Pic_{X/B}`. Then `p` is separated. -/
<<<<< END library documentation on tag 0DNJ, from PicardFunctorRepresentingSpace.lean, declaration docstring (excerpt) >>>>>

## Tag 053Y (topology-lemma-constructible-map-Noetherian)

<<<<< BEGIN Stacks text as printed, tag 053Y >>>>>
\begin{lemma}
\label{lemma-constructible-map-Noetherian}
Let $f : X \to Y$ be a continuous map of Noetherian topological spaces.
If $E \subset Y$ is constructible in $Y$, then $f^{-1}(E)$ is constructible
in $X$.
\end{lemma}
<<<<< END Stacks text as printed, tag 053Y >>>>>

<<<<< BEGIN opening of the section that contains tag 053Y >>>>>
\section{Constructible sets and Noetherian spaces}
\label{section-constructible-Noetherian}
<<<<< END opening of the section that contains tag 053Y >>>>>

<<<<< BEGIN library documentation on tag 053Y, from ConstructiblePreimageQuasiCompact.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 053Y**, corrected statement: let `f : X → Y` be a *quasi-compact* continuous map of Noetherian topological spaces; if `E ⊆ Y` is constructible in `Y`, then `f ⁻¹' E` is constructible in `X`. The printed statement asks only that `f` be continuous. The hypothesis cannot be dropped. A constructible set is a finite union of sets `U ∩ Vᶜ` with `U`, `V` retrocompact open in the ambient space, and for a continuous map the preimage of a retrocompact open set is open but need not be retrocompact in the source; this is why the general lemma, Tag 005I, assumes that inverse images of retrocompact opens are retrocompact. The source's one-line proof ("the definition of a continuous map") gives openness of the preimages and does not address their retrocompactness in `X`. `Stacks.Topology.not_isConstructible_preimage_of_continuous` records a continuous map of Noetherian spaces and a retrocompact open subset of the target whose preimage is not retrocompact, and the tag is registered on `Stacks.Topology.isConstructible_preimage_of_quasiCompact` (erratum recorded in `errata.md`). -/
<<<<< END library documentation on tag 053Y, from ConstructiblePreimageQuasiCompact.lean, declaration docstring (excerpt) >>>>>

## Tag 0DPW (moduli-lemma-complexes-diagonal-affine-fp)

<<<<< BEGIN Stacks text as printed, tag 0DPW >>>>>
\begin{lemma}
\label{lemma-complexes-diagonal-affine-fp}
The diagonal of $\Complexesstack_{X/B}$ over $B$ is affine
and of finite presentation.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DPW >>>>>

<<<<< BEGIN opening of the section that contains tag 0DPW >>>>>
\section{Properties of moduli of complexes on a proper morphism}
\label{section-complexes}

\noindent
Let $f : X \to B$ be a morphism of algebraic spaces which is proper,
flat, and of finite presentation. Then the stack
$\Complexesstack_{X/B}$ parametrizing relatively perfect complexes
with vanishing negative self-exts is algebraic. See
Quot, Theorem \ref{quot-theorem-complexes-algebraic}.
<<<<< END opening of the section that contains tag 0DPW >>>>>

<<<<< BEGIN library documentation on tag 0DPW, from ComplexesDiagonalProved.lean, comment on the tag attribute (excerpt) >>>>>
Corrected statement (Stacks erratum): the source asserts that the diagonal of Complexes_{X/B} over B is affine and of finite presentation; the 'affine' part is false (counterexample: X = P^1 over A^2_k with complexes E = [O(-2) -s-> O], s = a(x^2 - y^2) + bxy, and E' = E ⊗ O(2), for which Isom(E, E') is empty over the origin and has a section over A^2 minus the origin, so is not affine over A^2). Formalized: the diagonal over B is representable by algebraic spaces and of finite presentation, and for (T, E), (T, E') the functor Isom(E, E') factors through the open W(E, E') ∩ W(E', E) of 0DLC, whose inclusion into T is quasi-compact, and is affine and of finite presentation over it; so the diagonal is quasi-affine and of finite presentation.
<<<<< END library documentation on tag 0DPW, from ComplexesDiagonalProved.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DPW, from ComplexesDiagonalProved.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0DPW, corrected: the diagonal of `Complexes_{X/B}` over `B` Stacks 0DPW says: *the diagonal of `Complexes_{X/B}` over `B` is affine and of finite presentation.* **The "affine" part is false as stated.** The source's proof reduces to showing that for a scheme `T` over `B` and objects `(T, E)`, `(T, E')` of `Complexes_{X/B}` over `T`, the functor `Isom(E, E') ⟶ T` is affine and of finite presentation, and then applies Stacks 0DLC, part (3), as if the open `W(E, E')` of that lemma were all of `T`. It is not in general: for `f : X = P¹_B ⟶ B = A²_k`, `s = a(x² - y²) + bxy`, `E = [O(-2) --s--> O]` and `E' = E ⊗ O(2)` in degrees `-1, 0`, both complexes are `B`-perfect with vanishing negative self-Exts at every point, `Isom(E, E')` has no points over the origin, and over `U = A² ∖ 0` it is affine over `U` with a section, so `Isom(E, E') ⟶ A²` affine would make `U` affine. The **corrected statement** (`ComplexesSituation.complexesIsom_finitePresentation_and_affine_overQuasiCompactNegativeExtLocus`): the diagonal of `Complexes_{X/B}` over `B` is representable by algebraic spaces and of finite presentation, and for objects `(T, E)`, `(T, E')` over the same `T`, `Isom(E, E')` factors through the open `W(E, E') ∩ W(E', E)` of `T` of Stacks 0DLC, whose inclusion into `T` is quasi-compact, and is affine and of finite presentation over it: the diagonal is quasi-affine and of finite presentation. ## Main results * `AlgebraicGeometry.Space.exists_lift_of_forall_isFieldObject_testPoint_mem`: a test scheme over `Y` all of whose points with values in a field lie in an open subspace `W` factors through `W` (Stacks 03IE, read on test schemes). * `AlgebraicGeometry.Space.openSubspaceImmersion_corrected_of_negativeExtLocus`: a locus of Stacks 0DLC, part (1), with quasi-compact inclusion, over which the Hom functor is affine and of finite presentation, is a quasi-compact open 
<<<<< END library documentation on tag 0DPW, from ComplexesDiagonalProved.lean, module docstring (excerpt) >>>>>

## Tag 0EFM (algebraization-example-no-ML)

<<<<< BEGIN Stacks text as printed, tag 0EFM >>>>>
\begin{example}
\label{example-no-ML}
In Lemma \ref{lemma-algebraize-local-cohomology-general}
we do not know that the inverse systems $H^i_J(M/I^nM)$ satisfy the
Mittag-Leffler condition.
For example, suppose that $A = \mathbf{Z}_p[[x, y]]$, $I = (p)$,
$J = (p, x)$, and $M = A/(xy - p)$. Then the image of
$H^0_J(M/p^nM) \to H^0_J(M/pM)$
is the ideal generated by $y^n$ in $M/pM = A/(p, xy)$.
\end{example}
<<<<< END Stacks text as printed, tag 0EFM >>>>>

<<<<< BEGIN opening of the section that contains tag 0EFM >>>>>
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
<<<<< END opening of the section that contains tag 0EFM >>>>>

<<<<< BEGIN library documentation on tag 0EFM, from AlgebraizationMittagLefflerFailure.lean, comment on the tag attribute (excerpt) >>>>>
the point of the example: the inverse system `H⁰_J(M/pⁿM)` does NOT satisfy the Mittag-Leffler condition, so the hypothesis of Lemma 0EFL cannot be dropped
<<<<< END library documentation on tag 0EFM, from AlgebraizationMittagLefflerFailure.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EFM, from AlgebraizationMittagLefflerFailure.lean, declaration docstring (excerpt) >>>>>
/-- **The inverse system `n ↦ H⁰_J(M/pⁿM)` is not Mittag-Leffler.** The images of its transition maps into `H⁰_J(M/pM)` never stabilise. -/
<<<<< END library documentation on tag 0EFM, from AlgebraizationMittagLefflerFailure.lean, declaration docstring (excerpt) >>>>>

## Tag 0DNI (moduli-lemma-pic-functor-qs-lfp)

<<<<< BEGIN Stacks text as printed, tag 0DNI >>>>>
\begin{lemma}
\label{lemma-pic-functor-qs-lfp}
The morphism $\Picardfunctor_{X/B} \to B$ is quasi-separated and
locally of finite presentation.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DNI >>>>>

<<<<< BEGIN opening of the section that contains tag 0DNI >>>>>
\section{Properties of the Picard functor}
\label{section-picard-functor}

\noindent
Let $f : X \to B$ be a morphism of algebraic spaces which is flat,
proper, and of finite presentation such that moreover for every $T/B$
the canonical map
$$
\mathcal{O}_T \longrightarrow f_{T, *}\mathcal{O}_{X_T}
$$
is an isomorphism. Then the Picard functor $\Picardfunctor_{X/B}$ is an
algebraic space, see Quot, Proposition \ref{quot-proposition-pic-functor}.
There is a closed relationship with the Picard stack.
<<<<< END opening of the section that contains tag 0DNI >>>>>

<<<<< BEGIN library documentation on tag 0DNI, from PicardFunctorRepresentingSpace.lean, comment on the tag attribute (excerpt) >>>>>
Stated for every algebraic space representing Pic_{X/B}, i.e. with an identification c of its points over B with Pic_{X/B}, since Section 0DMD presupposes that Pic_{X/B} is an algebraic space (Stacks 0D2C); with Pic_{X/B} itself as that space this is the lemma as printed. The cohomological-flatness condition O_T -> f_{T,*}O_{X_T} iso of the section is dropped: f flat, proper and of finite presentation suffices.
<<<<< END library documentation on tag 0DNI, from PicardFunctorRepresentingSpace.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DNI, from PicardFunctorRepresentingSpace.lean, declaration docstring (excerpt) >>>>>
/-- Let `f : X ⟶ B` be a flat, proper morphism of finite presentation of algebraic spaces, and let `p : H ⟶ B` be an algebraic space over `B` whose functor of points over `B` is identified (`c`) with the relative Picard functor `Pic_{X/B}`. Then `p` is quasi-separated and locally of finite presentation. -/
<<<<< END library documentation on tag 0DNI, from PicardFunctorRepresentingSpace.lean, declaration docstring (excerpt) >>>>>

## Tag 0EH0 (more-algebra-lemma-not-awkward)

<<<<< BEGIN Stacks text as printed, tag 0EH0 >>>>>
\begin{lemma}
\label{lemma-not-awkward}
\begin{reference}
Email correspondence between Janos Kollar, Sandor Kovacs, and
Johan de Jong of 23/02/2018.
\end{reference}
Let $A \to B$ be a flat homomorphism of Noetherian rings.
Let $I \subset A$ be an ideal. Let $M, N$ be $A$-modules.
Set $B_n = B/I^nB$, $M_n = M/I^nM$, $N_n = N/I^nN$.
If $M$ is flat over $A$, then we have
$$
\lim \Ext^i_B(M, N)/I^n \Ext^i_B(M, N) =
\lim \Ext^i_{B_n}(M_n, N_n)
$$
for all $i \in \mathbf{Z}$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EH0 >>>>>

<<<<< BEGIN opening of the section that contains tag 0EH0 >>>>>
\section{Systems of modules}
\label{section-systems}

\noindent
Let $I$ be an ideal of a Noetherian ring $A$. In this section
we add to our knowledge of the relationship between finite modules
over $A$ and systems of finite $A/I^n$-modules.
<<<<< END opening of the section that contains tag 0EH0 >>>>>

<<<<< BEGIN library documentation on tag 0EH0, from FlatBaseChange.lean, comment on the tag attribute (excerpt) >>>>>
canonical maps, pinned down by the injective comparison `extQuotientToBase`; `M`, `N` finite `B`-modules (the source's A-modules is a typo)
<<<<< END library documentation on tag 0EH0, from FlatBaseChange.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EH0, from FlatBaseChange.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0EH0.** Let `A → B` be a flat map of Noetherian rings, let `I ⊆ A` be an ideal and let `M`, `N` be finite `B`-modules; put `B_n = B / I^n B`, `M_n = M / I^n M`, `N_n = N / I^n N`. If `M` is flat over `A`, then for every `i` `lim_n Ext^i_B(M, N) / I^n Ext^i_B(M, N) = lim_n Ext^i_{B_n}(M_n, N_n)`. The identification is the one induced by the canonical maps. Write `ρ_n : Ext^i_{B_n}(M_n, N_n) → Ext^i_B(M, N_n)` for restriction of scalars along `B → B_n` followed by precomposition with `M → M_n` (`extQuotientToBase`); the first clause says that `ρ_n` is injective. The canonical reduction `Ext^i_B(M, N) → Ext^i_{B_n}(M_n, N_n)` is therefore the unique map `r_n` with `ρ_n ∘ r_n` equal to postcomposition with `N → N_n`, and the canonical transition `Ext^i_{B_{n+1}}(M_{n+1}, N_{n+1}) → Ext^i_{B_n}(M_n, N_n)` is the unique map `t_n` with `ρ_n ∘ t_n` equal to `ρ_{n+1}` followed by `N_{n+1} → N_n`. The second clause gives these maps, `A`-linear, a factorization `f_n` of `r_n` through `E / I^n E`, and says that the `f_n` induce an isomorphism from the limit of the `I`-adic quotients of `E = Ext^i_B(M, N)` (along the canonical maps `E / I^{n+1} E → E / I^n E`) to the limit of the `Ext^i_{B_n}(M_n, N_n)` along the `t_n`. `M` and `N` are lifted to a common universe with `ULift`, and `M_n` is written as the quotient `ULift M ⧸ I^n B • ULift M`. -/
<<<<< END library documentation on tag 0EH0, from FlatBaseChange.lean, declaration docstring (excerpt) >>>>>

## Tag 0E7P (curves-lemma-contract-gorenstein-canonical)

<<<<< BEGIN Stacks text as printed, tag 0E7P >>>>>
\begin{lemma}
\label{lemma-contract-gorenstein-canonical}
Let $k$ be a field. Let $c : X \to Y$ be a morphism of proper schemes over $k$.
Assume
\begin{enumerate}
\item $\mathcal{O}_Y = c_*\mathcal{O}_X$ and $R^1c_*\mathcal{O}_X = 0$,
\item $X$ and $Y$ are reduced, Gorenstein, and have dimension $1$,
\item $\exists\ m \in \mathbf{Z}$ with
$H^1(X, \omega_X^{\otimes m}) = 0$ and $\omega_X^{\otimes m}$
generated by global sections.
\end{enumerate}
Then $c^*\omega_Y \cong \omega_X$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E7P >>>>>

<<<<< BEGIN opening of the section that contains tag 0E7P >>>>>
\section{Contracting to a stable curve}
\label{section-contracting-to-stable}

\noindent
In this section we combine the contraction morphisms found in
Sections \ref{section-contracting-rational-tails} and
\ref{section-contracting-rational-bridges}.
Namely, suppose that $k$ is a field and let $X$ be a proper scheme over $k$
of dimension $1$ with $H^0(X, \mathcal{O}_X) = k$ having genus $g \geq 2$.
Assume the singularities of $X$ are at-worst-nodal. Composing
the morphism of Lemma \ref{lemma-contracting-rational-tails}
with the morphism of Lemma \ref{lemma-contracting-rational-bridges}
we get a morphism
$$
c : X \longrightarrow Y
$$
such that $Y$ also is a proper scheme over $k$ of dimension $1$
whose singularities are at worst nodal, with $k = H^0(Y, \mathcal{O}_Y)$
and having genus $g$, such that
$\mathcal{O}_Y = c_*\mathcal{O}_X$ and $R^1c_*\mathcal{O}_X = 0$,
and such that $\omega_Y$ is ample on $Y$.
Lemma \ref{lemma-characterize-contraction-to-stable}
shows these conditions in fact characterize
this morphism.
<<<<< END opening of the section that contains tag 0E7P >>>>>

<<<<< BEGIN library documentation on tag 0E7P, from DualizingPullbackGorenstein.lean, comment on the tag attribute (excerpt) >>>>>
The corrected statement, with `m ≥ 1` (errata.md, 2026-11-06). Stacks allows any `m ∈ ℤ`, and is false for every `m ≤ 0`: for `X = V(xy) ⊆ ℙ²_k` and `c` contracting one line `C` to a point, (1)–(3) hold with any `m ≤ 0`, but `ω_X|_C ≅ 𝒪_C(-1)` while `(c^*ω_Y)|_C ≅ 𝒪_C`.
<<<<< END library documentation on tag 0E7P, from DualizingPullbackGorenstein.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0E7P, from DualizingPullbackGorenstein.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0E7P.** Let `c : X ⟶ Y` be a morphism of proper schemes over a field `k` with `𝒪_Y = c_*𝒪_X` and `R^1 c_*𝒪_X = 0`, where `X` and `Y` are reduced, Gorenstein and of dimension one. If `H^1(X, ω_X^{⊗ m}) = 0` and `ω_X^{⊗ m}` is globally generated for some `m ≥ 1`, then `c^*ω_Y ≅ ω_X`. The source allows any `m ∈ ℤ`, which is false for `m ≤ 0`. -/
<<<<< END library documentation on tag 0E7P, from DualizingPullbackGorenstein.lean, declaration docstring (excerpt) >>>>>

