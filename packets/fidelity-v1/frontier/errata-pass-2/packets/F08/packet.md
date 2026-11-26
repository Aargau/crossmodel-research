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

Tags in this packet, in order: 0FGR, 0E8M, 0EZV, 0DHM, 0EJA, 0ENK, 0ENC, 0FGN, 0FC5, 0F4A, 0FCB, 04G8, 0EX4

## Tag 0FGR (weil-lemma-diagonal-projective-bundle)

<<<<< BEGIN Stacks text as printed, tag 0FGR >>>>>
\begin{lemma}
\label{lemma-diagonal-projective-bundle}
Let $p : P \to X$ be as in Lemma \ref{lemma-projective-space-bundle-formula}.
The class $[\Delta_P]$ of the diagonal of $P$ in $\CH^*(P \times P)$
can be written
as
$$
[\Delta_P] =
\left(\sum\nolimits_{i = 0, \ldots, r - 1}
{r - 1 \choose i} c_{r - 1 - i}(\text{pr}_1^*\mathcal{S}^\vee) \cap
c_1(\text{pr}_2^*\mathcal{O}_P(1))^i\right)
\cap
(p \times p)^*[\Delta_X]
$$
where $\mathcal{S}$ is the kernel of the canonical surjection
$p^*\mathcal{E} \to \mathcal{O}_P(1)$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FGR >>>>>

<<<<< BEGIN opening of the section that contains tag 0FGR >>>>>
\section{Projective space bundle formula}
\label{section-projective-space-bundle}

\noindent
Let $k$ be a base field. Let $X$ be a smooth projective scheme over $k$.
Let $\mathcal{E}$ be a locally free $\mathcal{O}_X$-module of rank $r$.
Our convention is that the {\it projective bundle associated to
$\mathcal{E}$} is the morphism
$$
\xymatrix{
P = \mathbf{P}(\mathcal{E}) =
\underline{\text{Proj}}_X(\text{Sym}^*(\mathcal{E}))
\ar[r]^-p
& X
}
$$
over $X$ with $\mathcal{O}_P(1)$ normalized so that
$p_*(\mathcal{O}_P(1)) = \mathcal{E}$. Recall that
$$
[\Gamma_p] \in \text{Corr}^0(X, P) \subset \CH^*(X \times P) \otimes \mathbf{Q}
$$
See Example \ref{example-graph-correspondence}.
For $i = 0, \ldots, r - 1$ consider the correspondences
$$
c_i = c_1(\text{pr}_2^*\mathcal{O}_P(1))^i \cap [\Gamma_p]
\in \text{Corr}^i(X, P)
$$
We may and do think of $c_i$ as a morphism $h(X)(-i) \to h(P)$.
<<<<< END opening of the section that contains tag 0FGR >>>>>

<<<<< BEGIN library documentation on tag 0FGR, from ProjectiveBundleDiagonal.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0FGR.** Let `X` be smooth and separated over a field `k` (for instance smooth projective, as in Lemma 0FGQ), `ℰ` a finite locally free `𝒪_X`-module of rank `r = n + 1`, `p : P = 𝐏(ℰ) ⟶ X` its projective bundle with `𝒪_P(1)` normalized so that `p_*𝒪_P(1) = ℰ` (`Stacks.Chow.bundle`, `Stacks.Chow.bundleTwist`), and `𝒮` the kernel of the canonical surjection `p^*ℰ ⟶ 𝒪_P(1)`. Then the class of the diagonal of `P` in the Chow groups of `P × P` is `[Δ_P] = (∑_{i = 0}^{r - 1} c_{r-1-i}(pr₁^*𝒮^∨) ∩ c₁(pr₂^*𝒪_P(1))^i) ∩ (p × p)^*[Δ_X]`, with integer coefficients. The identity is stated dimension by dimension, which is the whole of it since `[Δ_P] = ∑_m [Δ_P]_m`: for every `m`, the part of dimension `m + n` of the cycle of the diagonal `Δ_P ⊂ P ×_k P` is the sum over `i ≤ n` of `c_{n-i}(pr₁^*𝒮^∨) ∩ c₁(pr₂^*𝒪_P(1))^i ∩ (p × p)^*[Δ_X]_m`, where `[Δ_X]_m` is the part of dimension `m` of the cycle of `Δ_X ⊂ X ×_k X`, `(p × p)^*` is flat pullback (of relative dimension `2n`), `c₁(-)^i ∩` is the `i`-th power of the first Chern class cap (Stacks 02SO) and `c_j(-) ∩` the Chern class cap of Stacks 02U6. The tag as printed weights the `i`-th summand by a binomial coefficient `C(r - 1, i)`. Read literally that is false: for `X = Spec k` and `r = 3` (so `P = 𝐏²`) it gives `h₁² + 2h₁h₂ + h₂²` for the diagonal class instead of `h₁² + h₁h₂ + h₂²`. The coefficients are dropped here, which is the identity the source's proof establishes: the diagonal is the zero scheme of the section of `pr₁^*𝒮^∨ ⊗ pr₂^*𝒪_P(1)`, whose top Chern class expands without them. -/
<<<<< END library documentation on tag 0FGR, from ProjectiveBundleDiagonal.lean, declaration docstring (excerpt) >>>>>

## Tag 0E8M (algebra-lemma-when-surjective-local)

<<<<< BEGIN Stacks text as printed, tag 0E8M >>>>>
\begin{lemma}
\label{lemma-when-surjective-local}
Let $A \to B$ be a local homomorphism of local rings.
Assume
\begin{enumerate}
\item $B$ is finite as an $A$-module,
\item $\mathfrak m_B$ is a finitely generated ideal,
\item $A \to B$ induces an isomorphism on residue fields, and
\item $\mathfrak m_A/\mathfrak m_A^2 \to \mathfrak m_B/\mathfrak m_B^2$
is surjective.
\end{enumerate}
Then $A \to B$ is surjective.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E8M >>>>>

<<<<< BEGIN opening of the section that contains tag 0E8M >>>>>
\section{Nakayama's lemma}
\label{section-nakayama}

\noindent
We quote from \cite{MatCA}: ``This simple but
important lemma is due to T.~Nakayama, G.~Azumaya and W.~Krull. Priority
is obscure, and although it is usually called the Lemma of Nakayama, late
Prof.~Nakayama did not like the name.''
<<<<< END opening of the section that contains tag 0E8M >>>>>

<<<<< BEGIN library documentation on tag 0E8M, from SurjectiveOfCotangentCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0E8M**, in the corrected form recorded as a Stacks erratum (hypothesis (4) strengthened): let `A → B` be a local homomorphism of local rings such that `B` is finite over `A`, `𝔪_B` is finitely generated, the residue fields agree, and `𝔪_A B = 𝔪_B`. Then `A → B` is surjective. As printed, (4) asks only that `𝔪_A/𝔪_A² → 𝔪_B/𝔪_B²` be surjective, and that is not sufficient when `A` is not regular. `Stacks.LocalRing.not_surjective_cuspNormalization` takes `A = k⟦t², t³⟧ ⊆ B = k⟦t⟧` for a field `k`. Then `B = A + A t` is finite over `A`, `𝔪_B = (t)` is principal, and both residue fields are `k`. The cotangent space `𝔪_A/𝔪_A²` is spanned by the classes of `t²` and `t³`, and `𝔪_B/𝔪_B²` is the line spanned by the class of `t`. The induced map between them is nonzero, because `A → B` is injective on `𝔪_A`, and a nonzero linear map onto a line is surjective; so (1)–(4) hold. But `t ∉ A`, so `A → B` is not surjective. -/
<<<<< END library documentation on tag 0E8M, from SurjectiveOfCotangentCounterexample.lean, declaration docstring (excerpt) >>>>>

## Tag 0EZV (etale-cohomology-lemma-check-stalks-better)

<<<<< BEGIN Stacks text as printed, tag 0EZV >>>>>
\begin{lemma}
\label{lemma-check-stalks-better}
Let $f : X \to S$ be a morphism of schemes.
Let $\overline{x}$ be a geometric point of $X$ with image $\overline{s}$ in $S$.
Let $\Spec(K) \to \Spec(\mathcal{O}^{sh}_{S, \overline{s}})$
be a morphism with $K$ a separably closed field. Let $\mathcal{F}$ be an
abelian sheaf on $\Spec(K)_\etale$. Let $q \geq 0$. The following are
equivalent
\begin{enumerate}
\item
$H^q(\Spec(\mathcal{O}^{sh}_{X, \overline{x}}) \times_S \Spec(K), \mathcal{F}) =
H^q(\Spec(\mathcal{O}^{sh}_{S, \overline{s}}) \times_S \Spec(K), \mathcal{F})$
\item
$H^q(\Spec(\mathcal{O}^{sh}_{X, \overline{x}})
\times_{\Spec(\mathcal{O}^{sh}_{S, \overline{s}})} \Spec(K), \mathcal{F}) =
H^q(\Spec(K), \mathcal{F})$
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0EZV >>>>>

<<<<< BEGIN opening of the section that contains tag 0EZV >>>>>
\section{Preliminaries on base change}
\label{section-base-change-preliminaries}

\noindent
If you are interested in either the smooth base change theorem
or the proper base change theorem, you should skip directly to
the corresponding sections.
In this section and the next few sections we consider commutative diagrams
$$
\xymatrix{
X \ar[d]_f & Y \ar[l]^h \ar[d]^e \\
S & T \ar[l]_g
}
$$
of schemes; we usually assume this diagram is cartesian,
i.e., $Y = X \times_S T$. A commutative diagram as above
gives rise to a commutative diagram
$$
\xymatrix{
X_\etale \ar[d]_{f_{small}} & Y_\etale \ar[d]^{e_{small}} \ar[l]^{h_{small}} \\
S_\etale & T_\etale \ar[l]_{g_{small}}
}
$$
of small \'etale sites. Let us use the notation
$$
f^{-1} = f_{small}^{-1}, \quad
g_* = g_{small, *}, \quad
e^{-1} = e_{small}^{-1}, \text{ and}\quad
h_* = h_{small, *}.
$$
By Sites, Section \ref{sites-section-pullback}
we get a base change or pullback map
$$
f^{-1}g_*\mathcal{F}
\longrightarrow
h_*e^{-1}\mathcal{F}
$$
for a sheaf $\mathcal{F}$ on $T_\etale$. If $\mathcal{F}$ is an abelian
sheaf on $T_\etale$, then we get a derived base change map
$$
f^{-1}Rg_*\mathcal{F}
\longrightarrow
Rh_*e^{-1}\mathcal{F}
$$
see Cohomology on Sites, Lemma
\ref{sites-cohomology-lemma-base-change-map-flat-case}.
Finally, if $K$ is an arbitrary object of $D(T_\etale)$
there is a base change map
$$
f^{-1}Rg_*K
\longrightarrow
Rh_*e^{-1}K
$$
see
Cohomology on Sites, Remark \ref{sites-cohomology-remark-base-change}.
<<<<< END opening of the section that contains tag 0EZV >>>>>

<<<<< BEGIN library documentation on tag 0EZV, from StrictHenselizationSeparablyClosedFiberCohomology.lean, module docstring (excerpt) >>>>>
t `S` be the nodal cubic, `s̄` its geometric point at the node and `X = Spec(𝒪^{sh}_{S,s̄}/(e))` for one of the two branches `e = y - x √(1 + x)` of the node in its strict henselization. Two `K`-points of `Spec(𝒪^{sh}_{S,s̄})` over the same point of `S`, one on the branch and one off it, have fibres `Spec K` and `∅`; at the first, condition (2) holds for `q = 0` and `ℱ = ℤ` while condition (1) fails. ## Main definitions * `Stacks.EtaleCohomology.strictHenselizationBaseFiberIsoSpecFieldTensor`: the identification of `Spec(𝒪^{sh}_{S,s̄}) ×_S Spec K` with `Spec(K ⊗_{𝒪_{S,s}} 𝒪^{sh}_{S,s̄})`, the field being the left factor as in `Stacks.EtaleCohomology.indEtale_strictHenselizationBaseFiberRing`. * `Stacks.EtaleCohomology.strictHenselizationFiberCohomologyPullback`, `Stacks.EtaleCohomology.strictHenselizationPointCohomologyPullback`: the restriction maps of conditions (1) and (2), as `Stacks.EtaleCohomology.etaleCohomologyPullback` on abelian sheaves of the universe above that of the schemes. ## Main results * `Stacks.EtaleCohomology.not_injective_strictHenselizationFiberCohomologyPullback_of_isEmpty`: the restriction map of condition (1) is not injective as soon as some `K`-point of `Spec(𝒪^{sh}_{S,s̄}) ×_S Spec K` has empty fibre. * `Stacks.EtaleCohomology.exists_bijective_pointRestriction_and_not_bijective_fiberRestriction`: the example above; condition (2) does not imply condition (1). * `Stacks.EtaleCohomology.bijective_strictHenselizationFiberCohomologyPullback_iff`: **the corrected form of Tag 0EZV**, condition (1) holds if and only if condition (2) holds at every lift `k'` of `Spec K ⟶ S` to the strict henselization. The proof is the source's: the base fibre is the spectrum of a ring ind-étale over `K`, its points are the lifts `k'`, the cohomology of the base fibre and of `Spec(𝒪^{sh}_{X,x̄}) ×_S Spec K` is glued over the clopens cut out by idempotents, and the germs at a point are computed by Theorem 09YQ. ## Implementation notes An equality of cohomology groups of the source is read as bijectivity of the canonical restriction map `Stacks.EtaleCohomology.etaleCohomologyPullback` on the cohomology `CategoryTheory.Sheaf.H` of the small étale site, with coefficients in abelian groups of the universe above that of the schemes. The coefficient sheaf upstairs is accordingly the inverse image along the comparison morphism of the coefficient sheaf downstairs, which is itself the inverse image of `ℱ` along the projection to `Spec K`; the source writes `ℱ` for all four groups. ## References * [Stacks Project, Tag 0EZV](https://stacks.math.columbia.edu/tag/0EZV) * [Stacks Project, Tag 09YQ](https://stacks.math.columbia.edu/tag/09YQ) * [Stacks Project, Tag 0GJN](https://stacks.math.columbia.edu/tag/0GJN) -/
<<<<< END library documentation on tag 0EZV, from StrictHenselizationSeparablyClosedFiberCohomology.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZV, from StrictHenselizationSeparablyClosedFiberCohomology.lean, module docstring (excerpt) >>>>>
/-! ### The corrected statement -/
<<<<< END library documentation on tag 0EZV, from StrictHenselizationSeparablyClosedFiberCohomology.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZV, from StrictHenselizationSeparablyClosedFiberRestriction.lean, module docstring (excerpt) >>>>>
 and condition (1) fails, for the restriction maps `Stacks.EtaleCohomology.strictHenselizationPointCohomologyPullback` and `Stacks.EtaleCohomology.strictHenselizationFiberCohomologyPullback` built from `Stacks.EtaleCohomology.etaleCohomologyPullback` on abelian sheaves of the universe `u + 1` with cohomology `CategoryTheory.Sheaf.H.{u + 1}`. This file transports that example to the maps of the statement, at the universes `v = 0`, so that the coefficients `AddCommGrpCat.{max (u + 1) 0}` are `Ab.{u + 1}`, and `w = u + 1`. At those universes each map of the statement is bijective exactly when the corresponding map of the example is, by `Stacks.EtaleCohomology.bijective_etaleCohomologyRestrictionMap_iff`. The data of the example are named in `Stacks.EtaleCohomology.NodeCounterexample`, following the construction in `exists_bijective_pointRestriction_and_not_bijective_fiberRestriction`; the field `K` and its two points come from `Stacks.EtaleCohomology.NodeCounterexample.exists_two_points` by choice. Naming them, rather than stating an existential over eleven binders, keeps the kernel from re-checking the statement once per binder. ## Main results * `Stacks.EtaleCohomology.bijective_strictHenselizationFiberRestriction_iff`, `Stacks.EtaleCohomology.bijective_strictHenselizationPointRestriction_iff`: the restriction maps of the statement are bijective exactly when those of the example are. * `Stacks.EtaleCohomology.bijective_strictHenselizationFiberRestriction_iff_forall_lift`: the corrected form of the tag for the restriction maps of the statement, condition (1) if and only if condition (2) at every lift of `Spec K ⟶ S` to the strict henselization. * `Stacks.EtaleCohomology.isEmpty_sepClosedFiberLocallyConstantPresentation`: where condition (2) holds and condition (1) fails, the datum `Stacks.EtaleCohomology.SepClosedFiberLocallyConstantPresentation` of the printed equivalence is empty. * `Stacks.EtaleCohomology.not_nonempty_sepClosedFiberLocallyConstantPresentation_onBranchSpecPoint` states that at the data of the example, condition (2) holds, condition (1) fails, and that datum cannot be constructed, over any index space. * `Stacks.EtaleCohomology.not_forall_bijective_strictHenselizationFiberRestriction_iff`: the negation of Tag 0EZV as stated, for the restriction maps of the statement. ## References * [Stacks Project, Tag 0EZV](https://stacks.math.columbia.edu/tag/0EZV) -/
<<<<< END library documentation on tag 0EZV, from StrictHenselizationSeparablyClosedFiberRestriction.lean, module docstring (excerpt) >>>>>

## Tag 0DHM (spaces-simplicial-lemma-compute-via-ph-hypercovering)

<<<<< BEGIN Stacks text as printed, tag 0DHM >>>>>
\begin{lemma}
\label{lemma-compute-via-ph-hypercovering}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
Let $U$ be a simplicial algebraic space over $S$. Let $a : U \to X$
be an augmentation. If $a : U \to X$ is a proper hypercovering of $X$, then
$$
R\Gamma(X_\etale, K) = R\Gamma(U_\etale, a^{-1}K)
$$
for $K \in D^+(X_\etale)$. Here $a : \Sh(U_\etale) \to \Sh(X_\etale)$
is as in Section \ref{section-simplicial-algebraic-spaces}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DHM >>>>>

<<<<< BEGIN opening of the section that contains tag 0DHM >>>>>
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
<<<<< END opening of the section that contains tag 0DHM >>>>>

<<<<< BEGIN library documentation on tag 0DHM, from ProperHypercoveringDerivedDescent.lean, declaration docstring (excerpt) >>>>>
/-! # Cohomological descent along a proper hypercovering of algebraic spaces Let `S` be a scheme, `X` an algebraic space over `S` and `a : U → X` a proper hypercovering of `X` by a simplicial algebraic space (Section 0DHI), with the morphism of topoi `a : Sh(U_étale) → Sh(X_étale)` of Section 0DE7. This file proves the corrected statements of Stacks 0DHL and Stacks 0DHM: for `K ∈ D⁺(X_étale)` with torsion cohomology sheaves, `K = Ra_*(a⁻¹K)` and `RΓ(X_étale, K) = RΓ(U_étale, a⁻¹K)`. The source states both for every `K ∈ D⁺(X_étale)`. As printed they fail for `K = ℚ`, and their proofs use the torsion hypothesis through Stacks 0DGU; the counterexample (the Čech nerve of the blow-up of a normal surface singularity whose exceptional curve is a nodal cubic) is described in the docstring of `AlgebraicGeometry.Space.isIso_etaleAugmentation_derivedPlusUnit_of_isProperHypercovering`. ## The proof Choose a big ph site `(Spaces/S)_ph` on the algebraic spaces over `S` (`AlgebraicGeometry.BigFppfSite.bigPHSpaceSite`) and consider the commutative diagram of topoi of Tag 0DHJ ``` Sh((Spaces/U)_{ph, total}) --h--> Sh(U_étale) | a_ph | a Sh((Spaces/X)_ph) --h₋₁--> Sh(X_étale) ``` For an abelian sheaf `F` on `X_étale`: * the units of `h`, `a_ph` and `h₋₁` are invertible (Stacks 0DGT, part (1), degreewise, the proof of Tag 0DHK, Stacks 0DA8), so the unit `F → a_* a⁻¹ F` is invertible; * if `F` is torsion, `h₋₁⁻¹ F` is acyclic for `h₋₁,*` (Stacks 0DGT, part (2)), `a_ph⁻¹ h₋₁⁻¹ F` is acyclic for `a_ph,*` (Stacks 0D8N, `U` being a ph hypercovering by Stacks 0DFI) and for `h_*` (Stacks 0DGT, part (2), degreewise), so `a⁻¹ F` is acyclic for `a_*`. This is the computation `Ra_*a⁻¹ = Ra_* Rh_* h⁻¹ a⁻¹ = Rh₋₁,* Ra_{ph,*} a_ph⁻¹ h₋₁⁻¹ = id` of the source on a single torsion sheaf, carried out by `CategoryTheory.Adjunction.isIso_unit_app_of_comp_iso` and `CategoryTheory.Adjunction.isZero_rightDerived_of_comp_iso`. A complex with torsion cohomology sheaves is a complex of torsion sheaves (Stacks 0DD7), and Leray's a
<<<<< END library documentation on tag 0DHM, from ProperHypercoveringDerivedDescent.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DHM, from ProperHypercoveringDerivedDescent.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0DHM**, corrected statement. Let `S` be a scheme, `X` an algebraic space over `S`, `U` a simplicial algebraic space over `S` and `a : U → X` an augmentation. If `a : U → X` is a proper hypercovering of `X`, then `RΓ(X_étale, K) = RΓ(U_étale, a⁻¹K)` for `K ∈ D⁺(X_étale)` with torsion cohomology sheaves, where `a : Sh(U_étale) → Sh(X_étale)` is the morphism of topoi of Section 0DE7. The isomorphism is the canonical one: `RΓ(X_étale, -)` of the unit `K → Ra_*a⁻¹K` followed by the factorisation `RΓ(U_étale, -) = RΓ(X_étale, -) ∘ Ra_*` of Cohomology on Sites, Remark 08J6 (`Stacks.LerayPullbackComparison.lerayPullback`), invertible by `isIso_etaleAugmentation_derivedPlusUnit_of_isProperHypercovering` (Stacks 0DHL). As for Stacks 0DHL, the source states this for every `K ∈ D⁺(X_étale)`, and as printed it fails for `K = ℚ`: for the Čech nerve `U` of the blow-up `Y → X` of the strictly henselian surface singularity described at `isIso_etaleAugmentation_derivedPlusUnit_of_isProperHypercovering`, `H²(U_étale, ℚ) = ℚ` while `H²(X_étale, ℚ) = 0`. The torsion hypothesis on `K` is the correction. -/
<<<<< END library documentation on tag 0DHM, from ProperHypercoveringDerivedDescent.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DHM, from ProperHypercoveringDerivedDescent.lean, module docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0DHL**, corrected statement. Let `S` be a scheme, `X` an algebraic space over `S`, `U` a simplicial algebraic space over `S` and `a : U → X` an augmentation. If `a : U → X` is a proper hypercovering of `X`, then for `K ∈ D⁺(X_étale)` with torsion cohomology sheaves the canonical map `K → Ra_*(a⁻¹K)` is an isomorphism, where `a : Sh(U_étale) → Sh(X_étale)` is the morphism of topoi of Section 0DE7. Here `X = A.right`, `U = A.left` and `a = A.hom`; `X_étale` is the spaces-étale site of `X`, the proper hypercovering condition is Section 0DHI (`AlgebraicGeometry.Space.IsProperHypercovering`), and `D⁺` is the bounded below derived category of abelian sheaves. The map is the unit at `K` of the adjunction `a⁻¹ ⊣ Ra_*` on `D⁺`, `a⁻¹` being exact and applied degreewise. The source states this for every `K ∈ D⁺(X_étale)`, and as printed it fails for `K = ℚ`; its proof cites Stacks 0DGU, a statement about complexes with torsion cohomology sheaves. Counterexample: let `k` be an algebraically closed field of characteristic `≠ 2`, let `f = y²z - x³ - x²z + z⁴`, and let `X` be the spectrum of the strict henselization of `k[x, y, z]/(f)` at the origin. The tangent cone of `X` is the nodal cubic `N = V(y²z - x³ - x²z) ⊂ ℙ²`, and the blow-up `π : Y → X` of the closed point is regular, with exceptional curve `E ≅ N` (in the chart `z = 1` its equation is `y² - x³ - x² + z = 0`). Let `U` be the Čech nerve of the proper surjective morphism `π`, a proper hypercovering of `X`. Since `Y ×_X ⋯ ×_X Y = Δ(Y) ∪ E × ⋯ × E`, closed Mayer-Vietoris gives `RΓ(U_étale, ℚ) = fib(RΓ(Y, ℚ) ⊕ ℚ → RΓ(E, ℚ))`. As `Y` is normal and connected, `H¹(Y, ℚ) = 0`, while `H¹(E, ℚ) = ℚ`; hence `H²(U_étale, ℚ) = ℚ`. But `X` is str
<<<<< END library documentation on tag 0DHM, from ProperHypercoveringDerivedDescent.lean, module docstring (excerpt) >>>>>

## Tag 0EJA (algebraization-lemma-unwinding-conditions)

<<<<< BEGIN Stacks text as printed, tag 0EJA >>>>>
\begin{lemma}
\label{lemma-unwinding-conditions}
In Situation \ref{situation-algebraize} let $(\mathcal{F}_n)$ be an object
of $\textit{Coh}(U, I\mathcal{O}_U)$. Assume
\begin{enumerate}
\item $A$ is local with maximal ideal $\mathfrak a = \mathfrak m$,
\item $\text{cd}(A, I) = 1$.
\end{enumerate}
Then $(\mathcal{F}_n)$ satisfies the $(2, 3)$-inequalities if and only
if for all $y \in U \cap Y$ with $\dim(\{y\}) = 1$ and every prime
$\mathfrak p \subset \mathcal{O}_{X, y}^\wedge$,
$\mathfrak p \not \in V(I\mathcal{O}_{X, y}^\wedge)$ we have
$$
\text{depth}((\mathcal{F}_y^\wedge)_\mathfrak p) +
\dim(\mathcal{O}_{X, y}^\wedge/\mathfrak p) > 2
$$
\end{lemma}
<<<<< END Stacks text as printed, tag 0EJA >>>>>

<<<<< BEGIN opening of the section that contains tag 0EJA >>>>>
\section{Algebraization of coherent formal modules, IV}
\label{section-algebraization-modules-local}

\noindent
In this section we prove two stronger versions of
Lemma \ref{lemma-algebraization-principal-variant}
in the local case, namely, Lemmas \ref{lemma-algebraization-principal}
and \ref{lemma-algebraization-principal-bis}.
Although these lemmas will be obsoleted by the more general
Proposition \ref{proposition-cd-1}, their proofs are significantly
easier.
<<<<< END opening of the section that contains tag 0EJA >>>>>

<<<<< BEGIN library documentation on tag 0EJA, from DepthInequalitiesUnwindingCorrected.lean, comment on the tag attribute (excerpt) >>>>>
corrected form: the necessity direction at hypotheses (1) and (2), and the equivalence with (3) A/I catenary and (4) the completed local rings of U at the points of U ∩ Y of dimension one universally catenary with Cohen-Macaulay formal fibres added; (3) and (4) hold when A has a dualizing complex. The published sufficiency direction at (1) and (2) is false, by Stacks.NonCatenaryExample.not_stacks0EJA, an example in which A/I is not catenary
<<<<< END library documentation on tag 0EJA, from DepthInequalitiesUnwindingCorrected.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EJA, from Final.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0EJA is false: the unconditional statement The criterion of Stacks 0EJA, at its published hypotheses (Situation 0EHC, `A` local with `𝔞 = 𝔪`, `cd(A, I) = 1`), fails for the non-catenary local ring `A''` of `StacksFrontier.AlgebraicGeometry.Algebraization.NonCatenaryCounterexample.Counterexample`, over the field `K = ℚ(t₀, t₁, …)` (lifted to the universe `u`), with `(ℱₙ)` the completion of `𝒪_U`. The mathematics is recorded in the module docstring of that file. The ring `A''/I` is not catenary, so the corrected form of 0EJA, which assumes `A/I` catenary, is not contradicted. ## Main results * `Stacks.NonCatenaryExample.not_stacks0EJA` — the negation of the published statement. ## References * [Stacks Project, Tag 0EJA](https://stacks.math.columbia.edu/tag/0EJA) -/
<<<<< END library documentation on tag 0EJA, from Final.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EJA, from DepthInequalitiesUnwindingCorrected.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0EJA in corrected form Fix an algebraization situation (Stacks 0EHC): a Noetherian ring `A` with ideals `I ⊆ 𝔞`, with `X = Spec(A)`, `Y = V(I)`, `Z = V(𝔞)` and `U = X \ Z`, and let `(ℱ_n)` be an object of `Coh(U, I𝒪_U)`. Assume (1) `A` is local with `𝔞 = 𝔪` and (2) `cd(A, I) = 1`. Stacks 0EJA asserts that `(ℱ_n)` satisfies the `(2, 3)`-inequalities if and only if `depth((ℱ_y^∧)_𝔭) + dim(𝒪_{X,y}^∧/𝔭) > 2` for every `y ∈ U ∩ Y` with `dim({y}‾) = 1` and every prime `𝔭 ⊆ 𝒪_{X,y}^∧` with `𝔭 ∉ V(I𝒪_{X,y}^∧)`. The necessity direction is true at hypotheses (1) and (2). The sufficiency direction is false there: `Stacks.NonCatenaryExample.not_stacks0EJA` is a counterexample, in which `A/I` is not catenary. This file states the corrected lemma in one declaration: necessity at (1) and (2), and the equivalence once one adds (3) `A/I` is catenary and (4) at every point `y'` of `U ∩ Y` with `dim({y'}‾) = 1` the completed local ring `𝒪_{X,y'}^∧` is universally catenary with Cohen--Macaulay formal fibres. Hypothesis (3) is what Stacks 0EIY (5), quoted by the published proof, asks for; (4) is what the published proof's use of Stacks 0EHW needs. Both hold when `A` has a dualizing complex, the standing hypothesis of the neighbouring Stacks 0EJ9 and 0EJB; see `satisfiesDepthInequalities_two_three_iff_two_lt_depth_add_dim_of_isDualizingComplex`. Whether (3) without (4) suffices is open; the analysis is in the module docstring of `StacksFrontier.AlgebraicGeometry.Algebraization.DepthInequalitiesUnwindingCriterion`. ## Main results * `Stacks.Algebraization.satisfiesDepthInequalities_two_three_imp_and_iff_of_isCatenary` — Stacks 0EJA in corrected form. ## References * [Stacks Project, Tag 0EJA](https://s
<<<<< END library documentation on tag 0EJA, from DepthInequalitiesUnwindingCorrected.lean, module docstring (excerpt) >>>>>

## Tag 0ENK (spaces-over-fields-lemma-order-vanishing)

<<<<< BEGIN Stacks text as printed, tag 0ENK >>>>>
\begin{lemma}
\label{lemma-order-vanishing}
Let $S$ be a scheme. Let $X$ be a locally Noetherian integral algebraic space
over $S$. Let $Z \subset X$ be a prime divisor and let $\xi \in |Z|$ be
the generic point. Then the henselian local ring $\mathcal{O}_{X, \xi}^h$
is a reduced $1$-dimensional Noetherian local ring and
there is a canonical injective map
$$
R(X) \longrightarrow Q(\mathcal{O}_{X, \xi}^h)
$$
from the function field $R(X)$ of $X$ into the total ring of fractions.
\end{lemma}
<<<<< END Stacks text as printed, tag 0ENK >>>>>

<<<<< BEGIN opening of the section that contains tag 0ENK >>>>>
\section{Weil divisors}
\label{section-Weil-divisors}

\noindent
This section is the analogue of Divisors, Section
\ref{divisors-section-Weil-divisors}.

\medskip\noindent
We will introduce Weil divisors and rational equivalence of Weil
divisors for locally Noetherian integral algebraic spaces.
Since we are not assuming our algebraic spaces are quasi-compact we have
to be a little careful when defining Weil divisors. We have to allow
infinite sums of prime divisors because a rational function may have
infinitely many poles for example. In the quasi-compact case our
Weil divisors are finite sums as usual. Here is a basic lemma we will
often use to prove collections of closed subspaces are locally finite.
<<<<< END opening of the section that contains tag 0ENK >>>>>

<<<<< BEGIN library documentation on tag 0ENK, from PrimeDivisorFunctionFieldChartIndependence.lean, comment on the tag attribute (excerpt) >>>>>
independence of the canonical map R(X) → Q(𝒪^h_{X, ξ}) of the affine elementary étale neighbourhood used to compute it -- a verification the source omits
<<<<< END library documentation on tag 0ENK, from PrimeDivisorFunctionFieldChartIndependence.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0ENK, from PrimeDivisorFunctionFieldChartIndependence.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0ENK, computed on an arbitrary affine chart.** The canonical map from the function field of a decent, locally Noetherian, integral algebraic space into the total ring of fractions of the henselian local ring at the generic point of a prime divisor is computed on *any* affine elementary étale neighbourhood of that generic point, not only on the chart of Stacks 0BBP which defines it. -/
<<<<< END library documentation on tag 0ENK, from PrimeDivisorFunctionFieldChartIndependence.lean, declaration docstring (excerpt) >>>>>

## Tag 0ENC (spaces-divisors-lemma-meromorphic-sections-pullback)

<<<<< BEGIN Stacks text as printed, tag 0ENC >>>>>
\begin{lemma}
\label{lemma-meromorphic-sections-pullback}
Let $S$ be a scheme.
Let $f : X \to Y$ be a morphism of algebraic spaces over $S$.
Assume that pullbacks of meromorphic functions are defined
for $f$ (see
Definition \ref{definition-pullback-meromorphic-sections}).
\begin{enumerate}
\item Let $\mathcal{F}$ be a sheaf of $\mathcal{O}_Y$-modules.
There is a canonical pullback map
$f^* : \Gamma(Y, \mathcal{K}_Y(\mathcal{F})) \to
\Gamma(X, \mathcal{K}_X(f^*\mathcal{F}))$
for meromorphic sections of $\mathcal{F}$.
\item Let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module.
A regular meromorphic section $s$ of $\mathcal{L}$ pulls back
to a regular meromorphic section $f^*s$ of $f^*\mathcal{L}$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0ENC >>>>>

<<<<< BEGIN opening of the section that contains tag 0ENC >>>>>
\section{Meromorphic functions and sections}
\label{section-meromorphic-functions}

\noindent
This section is the analogue of
Divisors, Section \ref{divisors-section-meromorphic-functions}.
Beware: it is even easier to make mistakes with this material in the
case of algebraic space, than it is in the case of schemes!

\medskip\noindent
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
For any scheme $U$ \'etale over $X$ we have defined the set
$\mathcal{S}(U) \subset \mathcal{O}_X(U)$
of regular sections of $\mathcal{O}_X$ over $U$, see
Definition \ref{definition-regular-section}. The restriction
of a regular section to $V/U$ \'etale is regular. Hence
$\mathcal{S} : U \mapsto \mathcal{S}(U)$ is a subsheaf (of sets)
of $\mathcal{O}_X$. We sometimes denote $\mathcal{S} = \mathcal{S}_X$
if we want to indicate the dependence on $X$.
Moreover, $\mathcal{S}(U)$
is a multiplicative subset of the ring $\mathcal{O}_X(U)$ for
each $U$. Hence we may consider
the presheaf of rings
$$
U \longmapsto \mathcal{S}(U)^{-1} \mathcal{O}_X(U),
$$
on $X_\etale$ and its sheafification, see
Modules on Sites, Section \ref{sites-modules-section-localizing-sheaves-rings}.
<<<<< END opening of the section that contains tag 0ENC >>>>>

<<<<< BEGIN library documentation on tag 0ENC, from MeromorphicPullback.lean, comment on the tag attribute (excerpt) >>>>>
part (1), chartwise: the local fraction rule a/b ↦ f♯a/f♯b over an étale chart diagram, on the presheaf of sectionwise localizations. The global map Γ(Y, 𝒦_Y(F)) ⟶ Γ(X, 𝒦_X(f^*F)) of part (1) is asserted for ONE of the two spellings of 𝒦(F): AlgebraicGeometry.Space.pullbackSheafifiedRegularSections gives it with 𝒦(F) read as the first description in Stacks 0EN5, the sheafification of the presheaf of sectionwise localizations. It is asserted for AlgebraicGeometry.Space.MeromorphicSection, which realizes Stacks 0EN5 through the other description there, the sheafification of F ⊗_𝒪 𝒦, by AlgebraicGeometry.Space.pullbackMeromorphicSection. Stacks 0EMD, which identifies the two descriptions, is not proved and neither map uses it. Part (2), stated through AlgebraicGeometry.Space.IsRegularMeromorphicSection, is not asserted here; it is proved for an invertible module by AlgebraicGeometry.Space.isRegularMeromorphicSection_pullbackMeromorphicSection. Erratum: part (2) as printed reads 'invertible 𝒪_X-module', but pulling back along f : X ⟶ Y needs an 𝒪_Y-module, which is what the scheme-level form of the lemma, 02OY, says
<<<<< END library documentation on tag 0ENC, from MeromorphicPullback.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0ENC, from MeromorphicPullback.lean, declaration docstring (excerpt) >>>>>
/-- **The local fraction rule `a/b ↦ f^♯a/f^♯b`.** When pullbacks of meromorphic functions are defined for `f`, the pullback along a chart diagram carries the sectionwise localization `𝒮_Y(V)⁻¹𝒪_Y(V)` into `𝒮_X(U)⁻¹𝒪_X(U)`: a denominator regular over `V` pulls back to one regular over `U`, so the universal property of the localization applies. -/
<<<<< END library documentation on tag 0ENC, from MeromorphicPullback.lean, declaration docstring (excerpt) >>>>>

## Tag 0FGN (weil-lemma-manin)

<<<<< BEGIN Stacks text as printed, tag 0FGN >>>>>
\begin{lemma}[Manin]
\label{lemma-manin}
Let $k$ be a base field. Let $c : M \to N$ be a morphism of motives.
If for every smooth projective scheme $X$ over $k$ the map
$c \otimes 1 : M \otimes h(X) \to N \otimes h(X)$ induces an isomorphism on
Chow groups, then $c$ is an isomorphism.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FGN >>>>>

<<<<< BEGIN opening of the section that contains tag 0FGN >>>>>
\section{Chow groups of motives}
\label{section-chow-groups-motives}

\noindent
We define the Chow groups of a motive as follows.
<<<<< END opening of the section that contains tag 0FGN >>>>>

<<<<< BEGIN library documentation on tag 0FGN, from ManinIdentityPrinciple.lean, comment on the tag attribute (excerpt) >>>>>
Manin's identity principle: c is an isomorphism if c tensor 1 is an isomorphism on the Chow groups of M tensor h(X) for every smooth projective X, over every degree i. STATED IN AN ABSTRACT MONOIDAL CATEGORY, not on this library's category of motives, because the monoidal structure on Karoubi S.Obj is Stacks 0FGC, which is only stated, not constructed, in this library -- so `M ⊗ h(X)` cannot be written on `S.Motive` at all. The statement specialises to the source's setting as soon as 0FGC is available, and `h : D → Mot` is kept untwisted on purpose so that quantifying the hypothesis over D does not silently assume it for the twists h(X)(m), which is what the source's proof has to earn. Four pieces of data are carried rather than used, each named in the signature: the representability CH^i(-) = Hom(1(-i), -) of Stacks 0FGM (the field chowEquiv of ChowRepresentability, together with its naturality), invertibility of the Tate motive in the Stacks 0FFP sense (tateExactPairing), Stacks 0FGJ that every object has a left dual (hdual), and generation, that every motive is a retract of a twist h(X)(m) (hgen), taken in the weak Retract sense so the theorem is stronger. Proved here rather than carried: Stacks 0FFQ, the summand step, the degree shift and the Yoneda step
<<<<< END library documentation on tag 0FGN, from ManinIdentityPrinciple.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FGN, from ManinIdentityPrinciple.lean, declaration docstring (excerpt) >>>>>
/-- **Manin's identity principle.** Let `c : M ⟶ N` be a morphism of motives. If for every smooth projective scheme `X` over `k` the morphism `c ⊗ 1 : M ⊗ h(X) ⟶ N ⊗ h(X)` induces an isomorphism on the Chow group `CH^i` in every degree `i ∈ ℤ`, then `c` is an isomorphism. Here `Mot` stands for the monoidal category `M_k` of motives, `h X` is the motive of a smooth projective scheme `X` over `k`, and `R` carries the Chow groups together with the representability `CH^i(-) = Hom(1(-i), -)`. The theorem takes as hypotheses `hdual`, that every object of `M_k` has a left dual, and `hgen`, that every object of `M_k` is a direct summand of a twist `h(X)(m)`. -/
<<<<< END library documentation on tag 0FGN, from ManinIdentityPrinciple.lean, declaration docstring (excerpt) >>>>>

## Tag 0FC5 (chow-lemma-chow-cohomology-towards-base-dim-1)

<<<<< BEGIN Stacks text as printed, tag 0FC5 >>>>>
\begin{lemma}
\label{lemma-chow-cohomology-towards-base-dim-1}
Let $(S, \delta)$ be as above. Let $X$ be a scheme locally of finite type
over $S$. Then we have a canonical identification
$$
A^p(X \to S) = \CH_{1 - p}(X)
$$
for all $p \in \mathbf{Z}$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FC5 >>>>>

<<<<< BEGIN opening of the section that contains tag 0FC5 >>>>>
\section{Exterior product over Dedekind domains}
\label{section-exterior-product-dim-1}

\noindent
Let $S$ be a locally Noetherian scheme which has an open covering
by spectra of Dedekind domains. Set $\delta(s) = 0$ for $s \in S$ closed
and $\delta(s) = 1$ otherwise. Then $(S, \delta)$ is a special case of our
general Situation \ref{situation-setup}; see
Example \ref{example-domain-dimension-1}.
Observe that $S$ is normal
(Algebra, Lemma \ref{algebra-lemma-characterize-Dedekind})
and hence a disjoint union of normal integral schemes
(Properties, Lemma \ref{properties-lemma-normal-locally-Noetherian}).
Thus all of the arguments below reduce to the case where $S$ is
irreducible. On the other hand, we allow $S$ to be nonseparated (so $S$
could be the affine line with $0$ doubled for example).

\medskip\noindent
Consider a cartesian square
$$
\xymatrix{
X \times_S Y \ar[r] \ar[d] & Y \ar[d] \\
X \ar[r] & S
}
$$
of schemes locally of finite type over $S$. We claim there is a canonical map
$$
\times :
\CH_n(X) \otimes_{\mathbf{Z}} \CH_m(Y)
\longrightarrow
\CH_{n + m - 1}(X \times_S Y)
$$
which is uniquely determined by the following rule:
given integral closed subschemes $X' \subset X$
and $Y' \subset Y$ of $\delta$-dimensions $n$ and $m$ we set
\begin{enumerate}
\item $[X'] \times [Y'] = [X' \times_S Y']_{n + m - 1}$ if
$X'$ or $Y'$ dominates an irreducible component of $S$,
\item $[X'] \times [Y'] = 0$ if neither $X'$ nor $Y'$ dominates an
irreducible component of $S$.
\end{enumerate}
<<<<< END opening of the section that contains tag 0FC5 >>>>>

<<<<< BEGIN library documentation on tag 0FC5, from ExteriorProductDedekindBivariantIdentification.lean, comment on the tag attribute (excerpt) >>>>>
corrected form: the base is assumed to have no zero-dimensional component (`Stacks.Chow.HasNoZeroDimensionalComponent`, every closed point a proper specialization); the source admits such components, a field being a Dedekind domain, and for `S = Spec k` the map `c ↦ c ∩ [S]₁` is zero while `A^0(S → S)` contains `1`. Bivariant classes are those of the Gysin system of invertible modules, `Stacks.Chow.gysinSystemOfInvertible`
<<<<< END library documentation on tag 0FC5, from ExteriorProductDedekindBivariantIdentification.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FC5, from ExteriorProductDedekindBivariantIdentification.lean, comment on the tag attribute (excerpt) >>>>>
corrected form: the base is assumed to have no zero-dimensional component (`Stacks.Chow.HasNoZeroDimensionalComponent`); the identification A^p(X → S) = CH_{1-p}(X) as an isomorphism of groups, at the Gysin system of invertible modules
<<<<< END library documentation on tag 0FC5, from ExteriorProductDedekindBivariantIdentification.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FC5, from ExteriorProductDedekindBivariantIdentification.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0FC5**, corrected form. Let `(S, δ)` be a base as in section 42.63 of the Stacks Project with no zero-dimensional component, and let `X` be locally of finite type over `S`. Then `c ↦ c ∩ [S]₁` is a bijection `A^p(X → S) → CH_{1-p}(X)` for every `p ∈ ℤ`. The hypothesis `hS1` is the correction. A field is a Dedekind domain, so the source's statement also admits a component `Spec k` of `S` with `δ ≡ 0`, and there it fails: `[S]₁` restricts to `[Spec k]₁ = 0`, so the map kills the nonzero class `1 ∈ A^0(Spec k → S)`. -/
<<<<< END library documentation on tag 0FC5, from ExteriorProductDedekindBivariantIdentification.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FC5, from InverseMap.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0FC5, the inverse map acts by exterior product**, corrected form. Over a base as in section 42.63 with no zero-dimensional component, every bivariant class `c ∈ A^p(X → S)` caps as the exterior product of Stacks 0FC4 with its image `α = c ∩ [S]₁ ∈ CH_{1-p}(X)`: `c ∩ α' = α × α'` for every scheme `U` locally of finite type over the base and every `α' ∈ CH_k(U)`. By Stacks 02UC it suffices to check this on fundamental classes of integral schemes `T` (`Stacks.Chow.cap_heq_exteriorProductDedekindCycles_of_forall_isIntegral`). If `T` dominates a component of the base, `[T]` is a flat pullback of `[S]₁`; otherwise `T` lies over a closed point `s` and `[T]` is a flat pullback of the Gysin image of the restriction of `[S]₁` to a neighbourhood of `s`. Since `c` commutes with flat pullback and Gysin maps, in both cases `c ∩ [T]` is computed from `c ∩ [S]₁`, and on cycles the outcome is the defining rule of the exterior product. This is the final paragraph of the proof of Stacks 0FC5, read for `c` and `c_α`. -/
<<<<< END library documentation on tag 0FC5, from InverseMap.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FC5, from ChowCohomology.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0FC5: bivariant classes towards a Dedekind base are Chow classes Let `(S, δ)` be as in Stacks section 42.63 — locally the spectrum of a Dedekind domain, with `δ = 0` at the closed points and `δ = 1` elsewhere — and let `X` be locally of finite type over `S`. **Stacks 0FC5** asserts the canonical identification `A^p(X ⟶ S) = CH_{1-p}(X)`, `c ↦ c ∩ [S]₁`, for every `p ∈ ℤ`, whose inverse is `α ↦ c_α` with `c_α ∩ α' = α × α'`. ## The hypothesis that the components of `S` are curves The section assumes, through its reference to Example 02QN, that `S` has dimension one: an affine open `Spec A` with `A` a Noetherian domain *of dimension one*. Read literally, "an open covering by spectra of Dedekind domains" also allows fields (Algebra, Lemma 034X), and then the statement is false: for `S = Spec k` the unique point is closed, so `δ = 0` and `[S]₁ = 0`, whereas `A^0(S ⟶ S)` contains the identity class, which is nonzero because it acts as the identity on `CH_0(S) = ℤ`; indeed over a field `A^p(X ⟶ S) = CH_{-p}(X)` by Stacks 0FBW (this is `Stacks.Chow.not_bijective_bivariantChowClassCapBaseFundamentalClass_field`). The hypothesis `hdim` below — every irreducible component of `S` has dimension one — is the one-dimensionality the section intends, and it is used exactly where the source uses `δ(η) = 1` at the generic point of a component. ## Main definitions * `Stacks.Chow.bivariantChowClassCapBaseFundamentalClass` — the canonical map `A^p(X ⟶ S) ⟶ CH_{1-p}(X)`, `c ↦ c ∩ [S]₁`, for the group `A^p(X ⟶ S)` of Stacks 0B76. * `Stacks.Chow.chowCohomologyDedekindEquiv` — **Stacks 0FC5**, the identification as an isomorphism of groups. ## Main results * `Stacks.Chow.bivariantChowClassCapBaseFundamentalClass_dedekindExteriorClass` — `c_α ∩ [S]₁ = α`. * `Stacks.Chow.bivariantChowClassCapBaseFundamentalClass_bijective` — **Stacks 0FC5**: the canonical map `A^p(X ⟶ S) ⟶ CH_{1-p}(X)`, `c ↦ c ∩ [S]₁`, is bijective. * `Stacks.Chow.chowCohomologyDedekindEquiv_symm` — the inverse identification is `α ↦ c_α`. ## References * [Stacks Project, Tag 0FC5](https://stacks.math.columbia.edu/tag/0FC5) * [Stacks Project, Example 02QN](https://stacks.math.columbia.edu/tag/02QN) * [Stacks Project, Tag 0B76](https://stacks.math.columbia.edu/tag/0B76) -/
<<<<< END library documentation on tag 0FC5, from ChowCohomology.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FC5, from ExteriorProductDedekindBivariantIdentification.lean, module docstring (excerpt) >>>>>
ization. * `Stacks.Chow.bivariantCapBaseFundamentalClass` — the canonical map `A^p(X → S) → CH_{1 - p}(X)`, `c ↦ c ∩ [S]₁`. * `Stacks.Chow.bivariantCapBaseFundamentalClassEquiv` — **Stacks 0FC5**, the identification as an isomorphism of groups. ## Main results * `Stacks.Chow.bivariantCapBaseFundamentalClass_bijective` — **Stacks 0FC5**: over a base as in section 42.63 with no zero-dimensional component the canonical map is bijective. * `Stacks.Chow.bivariantCapBaseFundamentalClass_injective`, `Stacks.Chow.bivariantCapBaseFundamentalClass_surjective` — its two halves. * `Stacks.Chow.cap_fundamentalChowClass_eq_zero_of_isDedekindChowBase` — a class killing `[S]₁` kills the fundamental class of every integral scheme over the base. * `Stacks.Chow.exists_bivariantClass_cap_eq_of_closedPoint` — the class `(p')^* ∘ c_s` of the source attached to an integral scheme over a closed point `s`, with its value on fundamental classes. * `Stacks.Chow.gysinSystemOfInvertible_onChow_fundamentalChowClass_of_isIntegral` — the Gysin map of a section sends the fundamental class of an integral scheme to that of the zero scheme. * `Stacks.Chow.IsDedekindChowBase.exists_isIntegral_zeroScheme_eq` — a closed point of a Dedekind base with a proper generalization is the zero scheme of a section of an invertible module on an integral neighbourhood. * `Stacks.Chow.not_injective_bivariantCapBaseFundamentalClass_fieldChowSituation`, with `Stacks.Chow.isDedekindChowBase_fieldChowSituation` — the statement of the source fails for `S = Spec k`, which is a base as in section 42.63. ## Implementation notes ### The hypothesis on the base The source allows the Dedekind domains of the covering to be fields: a field is a Dedekind domain (Stacks 034W, and Mathlib's `IsDedekindDomain`). On such a component the statement is false. If `s` is a closed point of `S` with no proper generalization, it is an open and closed point `Spec κ(s)` of `S` with `δ(s) = 0`; for `X` that point, `[S]₁` restricts to `[Spec κ(s)]₁ = 0`, so `c ↦ c ∩ [S]₁` kills the class `1 ∈ A^0(X → S)`, which caps `[Spec κ(s)]₀` to itself and is not zero. The simplest instance is `S = Spec k` with `δ ≡ 0`: then `[S]₁ = 0` and the map is zero, whereas `A^0(S → S)` contains `1` and `CH₁(S) = 0`. The hypothesis `Stacks.Chow.HasNoZeroDimensionalComponent`, that every closed point is a proper specialization, excludes exactly these points, and with it the source's proof goes through: the generic points of the base then have `δ = 1`, which is what makes a flat `T` of relative dimension `r` have its fundamental class in degree `1 + r`. ### `A^p(X → S)` and the shape of the identification `A^p(X → S)` is `Stacks.Chow.BivariantClass C G sX (𝟙 C.S) sX (Category.comp_id sX) p`, read at the Gysin system `Stacks.Chow.gysinSystemOfInvertible` of invertible modules, which is constructed outright. The cap operation at the test scheme `𝟙 S` lands on the chosen pullback `X ×_S S`, which is carried to `X` by pushforward along the first projection, an isomorphism. ### The inverse is not built as an exterior product The source defines the inverse by `c_α ∩ α' = α × α'`, the exterior product of Stacks 0FC4, and checks that `c_α` is bivariant by
<<<<< END library documentation on tag 0FC5, from ExteriorProductDedekindBivariantIdentification.lean, module docstring (excerpt) >>>>>

## Tag 0F4A (spaces-pushouts-lemma-compactification-dominates)

<<<<< BEGIN Stacks text as printed, tag 0F4A >>>>>
\begin{lemma}
\label{lemma-compactification-dominates}
Let $S$ be a scheme. Let $B$ be a quasi-compact and quasi-separated
algebraic space over $S$. Let $U$ be an algebraic space
of finite type and separated over $B$. Let $V \to U$ be an \'etale morphism.
If $V$ has a compactification $V \subset Y$ over $B$, then there
exists a $V$-admissible blowing up $Y' \to Y$ and an
open $V \subset V' \subset Y'$ such that $V \to U$
extends to a proper morphism $V' \to U$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0F4A >>>>>

<<<<< BEGIN opening of the section that contains tag 0F4A >>>>>
\section{Compactifications}
\label{section-compactifications}

\noindent
This section is the analogue of More on Flatness, Section
\ref{flat-section-compactifications}. The theorem in this
section is the main theorem in \cite{CLO}.

\medskip\noindent
Let $B$ be a quasi-compact and quasi-separated algebraic space over
some base scheme $S$. We will say an algebraic space $X$ over $B$
{\it has a compactification over $B$} or {\it is compactifyable over $B$}
if there exists a quasi-compact open immersion $X \to \overline{X}$
into an algebraic space $\overline{X}$ proper over $B$. If $X$
has a compactification over $B$, then $X \to B$ is separated and
of finite type. The main theorem of this section is that the converse
is true as well.
<<<<< END opening of the section that contains tag 0F4A >>>>>

<<<<< BEGIN library documentation on tag 0F4A, from EtaleCompactificationProperExtension.lean, module docstring (excerpt) >>>>>
 étale morphism after an admissible blowup of a compactification Let `T` be a quasi-compact and quasi-separated algebraic space over a scheme `S`, let `U` be an algebraic space separated and of finite type over `T`, and let `f : V ⟶ U` be an étale morphism. Suppose `V` has a compactification over `T`: a quasi-compact open immersion `j : V ⟶ Y` into an algebraic space `Y` proper over `T`. Then there are a `V`-admissible blowup `b : Y' ⟶ Y` and an open subspace `V'` of `Y'` containing the inverse image of `V` such that `f` extends to a proper morphism `V' ⟶ U`. This is [Stacks, Tag 0F4A]. The argument is the source's. Let `Z ⊆ Y ×_T U` be the scheme-theoretic image of the graph `(j, f) : V ⟶ Y ×_T U`. Since `U ⟶ T` is separated, so is the projection `Y ×_T U ⟶ Y`, and `Z ⟶ Y` is an isomorphism over `V` (Stacks 0CP3); it is moreover separated and of finite type. So Stacks 087F, in the form corrected by a separatedness hypothesis, gives a `V`-admissible blowup `b : Y' ⟶ Y` for which the strict transform `Z'` of `Z` maps isomorphically onto an open subspace `V'` of `Y'`. The lift of the graph to `(Y ×_T U) ×_Y Y'` factors through `Z'` (the first half of Stacks 0F49), which places `V` inside `V'`; and `Z' ⟶ U` is proper, being a closed immersion followed by base changes of the proper morphisms `b` and `Y ⟶ T`, so `V' ≅ Z' ⟶ U` is the required proper extension. ## Main results * `AlgebraicGeometry.Space.exists_isAdmissibleBlowup_isProper_extension_of_isEtale`: Stacks 0F4A, from the corrected form of Stacks 087F (`AlgebraicGeometry.Space.exists_isBlowupAlong_isOpenImmersion_strictTransformSpaceToBlowUp`). ## Implementation notes The compactification is given by its data: the quasi-compact open immersion `j : V ⟶ Y` and the proper morphism `p : Y ⟶ T` with `j ≫ p = f ≫ g`. The open subspace `V ⊆ Y` of the source is the range of `j`. "`V ⊆ V' ⊆ Y'`" is the morphism `e : V ⟶ V'` whose composite with the inclusion of `V'` has range the inverse image of `V` in `Y'` and lies over `j`; "`V ⟶ U` extends" is `e ≫ q = f`. Stacks 087F as published asks only that `X ⟶ B` be of finite type, and is false at that generality; it is used here with `X ⟶ B` also separated, which holds in the application since `Z ⟶ Y` is a closed immersion followed by a base change of the separated morphism `U ⟶ T`. Its "`f⁻¹(U) ⟶ U` is an isomorphism" is read, as in Stacks 0879, on the fibre product. ## References * [Stacks Project, Tag 0F4A](https://stacks.math.columbia.edu/tag/0F4A) * [Stacks Project, Tag 087F](https://stacks.math.columbia.edu/tag/087F) * [Stacks Project, Tag 0F49](https://stacks.math.columbia.edu/tag/0F49) * [Stacks Project, Tag 0CP3](https://stacks.math.columbia.edu/tag/0CP3) -/
<<<<< END library documentation on tag 0F4A, from EtaleCompactificationProperExtension.lean, module docstring (excerpt) >>>>>

## Tag 0FCB (chow-lemma-identify-chow-for-smooth-dim-1)

<<<<< BEGIN Stacks text as printed, tag 0FCB >>>>>
\begin{lemma}
\label{lemma-identify-chow-for-smooth-dim-1}
Let $(S, \delta)$ be as above. Let $X$ be a smooth scheme over $S$,
equidimensional of dimension $d$. The map
$$
A^p(X) \longrightarrow \CH_{d - p}(X),\quad
c \longmapsto c \cap [X]_d
$$
is an isomorphism. Via this isomorphism composition of bivariant
classes turns into the intersection product defined above.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FCB >>>>>

<<<<< BEGIN opening of the section that contains tag 0FCB >>>>>
\section{Intersection products over Dedekind domains}
\label{section-intersection-product-dim-1}

\noindent
Let $S$ be a locally Noetherian scheme which has an open covering
by spectra of Dedekind domains. Set $\delta(s) = 0$ for $s \in S$ closed
and $\delta(s) = 1$ otherwise. Then $(S, \delta)$ is a special case of our
general Situation \ref{situation-setup}; see
Example \ref{example-domain-dimension-1} and discussion in
Section \ref{section-exterior-product-dim-1}.

\medskip\noindent
Let $X$ be a smooth scheme over $S$. The bivariant class $\Delta^!$
of Section \ref{section-gysin-for-diagonal} allows us to define a kind of
intersection product on chow groups of schemes locally of finite type over $X$.
Namely, suppose that $Y \to X$ and $Z \to X$ are morphisms of schemes
which are locally of finite type. Then observe that
$$
Y \times_X Z =  (Y \times_S Z) \times_{X \times_S X, \Delta} X
$$
Hence we can consider the following sequence of maps
$$
\CH_n(Y) \otimes_\mathbf{Z} \CH_m(Y)
\xrightarrow{\times}
\CH_{n + m - 1}(Y \times_S Z)
\xrightarrow{\Delta^!}
\CH_{n + m - *}(Y \times_X Z)
$$
Here the first arrow is the exterior product constructed in
Section \ref{section-exterior-product-dim-1} and the second arrow
is the Gysin map for the diagonal studied in
Section \ref{section-gysin-for-diagonal}. If $X$ is equidimensional
of dimension $d$, then $X \to S$ is smooth of relative dimension $d - 1$
and hence we end up in $\CH_{n + m - d}(Y \times_X Z)$.
In general we can decompose into the parts lying over the open
and closed subschemes of $X$ where $X$ has a given dimension.
Given $\alpha \in \CH_*(Y)$ and $\beta \in \CH_*(Z)$ we will denote
$$
\alpha \cdot \beta = \Delta^!(\alpha \times \beta)
\in \CH_*(Y \times_X Z)
$$
In the special case where $X = Y = Z$ we obtain a multiplication
$$
\CH_*(X) \times \CH_*(X) \to \CH_*(X),\quad
(\alpha, \beta) \mapsto \alpha \cdot \beta
$$
which is called the {\it intersection product}. We observe that
this product is clearly symmetri
<<<<< END opening of the section that contains tag 0FCB >>>>>

<<<<< BEGIN library documentation on tag 0FCB, from SmoothChowCohomologyDedekind.lean, comment on the tag attribute (excerpt) >>>>>
second clause, corrected form: Θ(a · b) = Θ(a) · Θ(b) on the part X₁ of X over the one-dimensional part of S (all of X when S has no zero-dimensional component), with the intersection product of section 42.64 formed with the Gysin class Δ^! of the diagonal; over a zero-dimensional component the clause is false as stated, see `Stacks.Chow.not_chowCohomologyCapFundamentalClass_mulId_fieldChowSituation`; S as in section 42.63 with field components allowed, X smooth and equidimensional of dimension e + 1
<<<<< END library documentation on tag 0FCB, from SmoothChowCohomologyDedekind.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FCB, from SmoothChowCohomologyDedekindStatement.lean, comment on the tag attribute (excerpt) >>>>>
the whole tag: Θ is bijective in every degree, for S as in section 42.63 (a field is a Dedekind domain, so field components are part of the source's hypothesis) and X smooth and equidimensional of dimension d (δ-dimension of every irreducible component); the second clause in corrected form, Θ(a · b) = Θ(a) · Θ(b) on the part X₁ of X over the one-dimensional part of S (all of X when S has no zero-dimensional component), with the product Δ^!(α × β) of section 42.64; and the formal counterexample to the second clause as printed, S = X = Spec k, where the exterior product of section 42.63 vanishes, also stated as `Stacks.Chow.not_chowCohomologyCapFundamentalClass_mulId_fieldChowSituation`
<<<<< END library documentation on tag 0FCB, from SmoothChowCohomologyDedekindStatement.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FCB, from SmoothChowCohomologyDedekind.lean, declaration docstring (excerpt) >>>>>
nd domain, so `S` may have components which are points. Let `X` be smooth over `S` and equidimensional of dimension `d`: every irreducible component of `X` has δ-dimension `d`. **Stacks 0FCB, first clause.** The map `A^p(X) ⟶ CH_{d-p}(X)`, `c ↦ c ∩ [X]_d`, is an isomorphism (`IsDedekindChowBase.chowCohomologyCapFundamentalClass_bijective_of_smooth_of_equidimensional`). No hypothesis on the components of `S` is made. **Stacks 0FCB, second clause.** "Via this isomorphism composition of bivariant classes turns into the intersection product defined above." The intersection product of section 42.64 is `α · β = Δ^!(α × β)` with the exterior product of section 42.63, which lands in degree `n + m - 1`. Over the part `X₁` this holds as stated (`IsDedekindChowBase.chowGroupRestrict_chowCohomologyCapFundamentalClass_mulId`). Over a zero-dimensional component of `S` it is false as stated: there the exterior product of section 42.63 of an `n`-cycle and an `m`-cycle is the `(n + m - 1)`-cycle of a scheme of pure dimension `n + m`, hence zero, so the intersection product vanishes identically, while composition does not. For `S = X = Spec k` and `d = 0` the product of `Θ(1) = [X]₀` with itself lands in `CH_{-1}(X) = 0`, whereas `Θ(1 · 1) = [X]₀ ≠ 0` (`not_chowCohomologyCapFundamentalClass_mulId_fieldChowSituation`). The second clause is therefore stated over the part `X₁` of `X` over the one-dimensional part of `S`, which is all of `X` when `S` has no zero-dimensional component; that is the corrected form. ## Main results * `IsDedekindChowBase.chowCohomologyCapFundamentalClass_bijective_of_smooth_of_equidimensional` — **Stacks 0FCB**, first clause. * `IsDedekindChowBase.chowGroupRestrict_chowCohomologyCapFundamentalClass_mulId` — **Stacks 0FCB**, second clause, over the one-dimensional part of `S`. * `not_chowCohomologyCapFundamentalClass_mulId_fieldChowSituation` — the second clause fails over a field. ## References * [Stacks Project, Tag 0FCB](https://stacks.math.columbia.edu/tag/0FCB) * [Stacks Project, Section 42.63 (Tag 0FC3)](https://stacks.math.columbia.edu/tag/0FC3) * [Stacks Project, Section 42.64 (Tag 0FC9)](https://stacks.math.columbia.edu/tag/0FC9) -/
<<<<< END library documentation on tag 0FCB, from SmoothChowCohomologyDedekind.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FCB, from SmoothChowCohomologyDedekind.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0FCB, second clause**, corrected form: over the one-dimensional part of the base. Let `(S, δ)` be a base as in section 42.63 (field components allowed), and let `X` be smooth over `S` and equidimensional of dimension `e + 1`. Write `X₁ ⊆ X` for the open and closed part over the one-dimensional part `S₁` of `S`; it is smooth of relative dimension `e` over `S`. Then via `Θ : c ↦ c ∩ [X]_{e+1}` composition of bivariant classes turns into the intersection product of section 42.64 on `X₁`, formed with the Gysin class `Δ^!` of the diagonal of `X₁` (Stacks 0FBR): `Θ(a · b)|_{X₁} = Θ(a)|_{X₁} · Θ(b)|_{X₁}`. When `S` has no zero-dimensional component, `X₁ = X`. Over the zero-dimensional part the clause is false as stated, the exterior product of section 42.63 vanishing there identically (`Stacks.Chow.not_chowCohomologyCapFundamentalClass_mulId_fieldChowSituation`); for `X` equidimensional of dimension `0` the part `X₁` is empty. -/
<<<<< END library documentation on tag 0FCB, from SmoothChowCohomologyDedekind.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FCB, from SmoothChowCohomologyDedekindStatement.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0FCB.** Let `(S, δ)` be a base as in section 42.63 of the Stacks Project (locally the spectrum of a Dedekind domain, a field being one; `δ = 0` at closed points and `1` elsewhere), and let `X` be smooth over `S`, equidimensional of dimension `d`: every irreducible component of `X` has δ-dimension `d`. Write `Θ : c ↦ c ∩ [X]_d`. Then 1. `Θ : A^p(X) ⟶ CH_{d-p}(X)` is bijective for every `p ∈ ℤ`; 2. if `d = e + 1`, then `Θ(a · b)|_{X₁} = Θ(a)|_{X₁} · Θ(b)|_{X₁}` on the open and closed part `X₁` of `X` over the one-dimensional part of `S`, the intersection product of section 42.64 being formed with the Gysin class `Δ^!` of the diagonal of `X₁` (Stacks 0FBR); `X₁ = X` when `S` has no zero-dimensional component; 3. the second clause as printed fails over a field `k`: for `S = X = Spec k`, `d = 0`, one has `Θ(1 · 1) ≠ 0`, whereas the intersection product of section 42.64 vanishes on `CH_0(X) ⊗ CH_0(X)` for every class of the diagonal. -/
<<<<< END library documentation on tag 0FCB, from SmoothChowCohomologyDedekindStatement.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FCB, from SmoothChowCohomologyDedekind.lean, module docstring (excerpt) >>>>>
/-- **The second clause of Stacks 0FCB is false as stated over a field.** For `S = X = Spec k` with `δ ≡ 0` (a base as in section 42.63, `Stacks.Chow.isDedekindChowBase_fieldChowSituation`), `X` is smooth over `S` and equidimensional of dimension `d = 0`, of relative dimension `0`. The intersection product of section 42.64 is formed with the exterior product of section 42.63, which lands in degree `n + m - 1`; so the product of `Θ(1) ∈ CH_0(X)` with itself lies in `CH_{-1}(X ×_X X)`, which is zero, for every class of the diagonal. But `Θ(1 · 1) = [X]_0 ≠ 0` in `CH_0(X)`, so `Θ(1 · 1)` is not the intersection product `Θ(1) · Θ(1)` under any identification of the degrees. -/
<<<<< END library documentation on tag 0FCB, from SmoothChowCohomologyDedekind.lean, module docstring (excerpt) >>>>>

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

## Tag 0EX4 (limits-lemma-proper-top-cohomology-finite-type)

<<<<< BEGIN Stacks text as printed, tag 0EX4 >>>>>
\begin{lemma}
\label{lemma-proper-top-cohomology-finite-type}
Let $f : X \to Y$ be a morphism of schemes. Let $d \geq 0$. Let $\mathcal{F}$
be an $\mathcal{O}_X$-module. Assume
\begin{enumerate}
\item $f$ is a proper morphism all of whose fibres have dimension $\leq d$,
\item $\mathcal{F}$ is a quasi-coherent $\mathcal{O}_X$-module of finite type.
\end{enumerate}
Then $R^df_*\mathcal{F}$ is a quasi-coherent $\mathcal{O}_X$-module
of finite type.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EX4 >>>>>

<<<<< BEGIN opening of the section that contains tag 0EX4 >>>>>
\section{Base change in top degree}
\label{section-top-degree}

\noindent
For a proper morphism and a finite type quasi-coherent module
the base change map is an isomorphism in top degree.
<<<<< END opening of the section that contains tag 0EX4 >>>>>

<<<<< BEGIN library documentation on tag 0EX4, from Unconditional.lean, comment on the tag attribute (excerpt) >>>>>
both clauses at an ARBITRARY base, every d; the conclusion read as the 𝒪_Y-module R ᵈ f_* F, the source's 𝒪_X being a typo
<<<<< END library documentation on tag 0EX4, from Unconditional.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EX4, from Unconditional.lean, declaration docstring (excerpt) >>>>>
/-- **[Stacks, Tag 0EX4].** For `f : X ⟶ Y` proper all of whose fibres have dimension at most `d`, and `F` a quasi-coherent `𝒪_X`-module of finite type, the `𝒪_Y`-module `R ᵈ f_* F` is quasi-coherent of finite type. The base is arbitrary. The source prints the conclusion as an `𝒪_X`-module; `R ᵈ f_* F` is a sheaf on `Y`, and the `𝒪_Y`-reading is the one the source's own proof uses. Both clauses of the tag in one statement: quasi-coherence is `…ProperQcoh.isQuasicoherent_rightDerived_of_isProper`, found by instance search because a proper morphism is quasi-compact and quasi-separated, and finite type is `isFiniteType_rightDerived_of_isProper_of_forall_topologicalKrullDim_fiber_le`. -/
<<<<< END library documentation on tag 0EX4, from Unconditional.lean, declaration docstring (excerpt) >>>>>

