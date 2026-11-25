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

Tags in this packet, in order: 07SR, 09D5, 087F, 09VG, 07MG, 0935, 09S2, 086S, 0EM9, 08JQ, 08RF, 07ZH, 081V, 09R1

## Tag 07SR (spaces-limits-lemma-limit-is-scheme)

<<<<< BEGIN Stacks text as printed, tag 07SR >>>>>
\begin{lemma}
\label{lemma-limit-is-scheme}
Notation and assumptions as in Situation \ref{situation-descent}.
If $X$ is a scheme, then there exists an $i$ such that $X_i$ is a scheme.
\end{lemma}
<<<<< END Stacks text as printed, tag 07SR >>>>>

<<<<< BEGIN opening of the section that contains tag 07SR >>>>>
\section{Descending properties}
\label{section-descent}

\noindent
This section is the analogue of Limits, Section \ref{limits-section-descent}.
<<<<< END opening of the section that contains tag 07SR >>>>>

<<<<< BEGIN library documentation on tag 07SR, from SchemeStage.lean, comment on the tag attribute (excerpt) >>>>>
Correction: the index set is taken smaller than the cofinality of the site's size cutoff, the form the convention of Section 70.2 takes in this size model; without it the statement is false here (base changes of a non locally separated space to fields of sizes cofinal in the cutoff have empty limit, a scheme, and no stage a scheme)
<<<<< END library documentation on tag 07SR, from SchemeStage.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 07SR, from SchemeStage.lean, declaration docstring (excerpt) >>>>>
/-- In the situation of Stacks 084R over a scheme `S` — a directed inverse system of quasi-compact and quasi-separated algebraic spaces over `S` with affine transition morphisms, together with a chosen limit `X` — if `X` is a scheme then some stage `X_i` is a scheme. The index set may live in any universe; its cardinality is asked to be below the cofinality of the site's size cutoff. -/
<<<<< END library documentation on tag 07SR, from SchemeStage.lean, declaration docstring (excerpt) >>>>>

## Tag 09D5 (cotangent-remark-surjection)

<<<<< BEGIN Stacks text as printed, tag 09D5 >>>>>
\begin{remark}
\label{remark-surjection}
Adopt notation as in Remark \ref{remark-make-map}. The arguments given
there show that the differential
$$
H_2(\mathcal{C}_{B/A}, \mathcal{J}/\mathcal{J}^2)
\longrightarrow
H_0(\mathcal{C}_{B/A}, \text{Tor}_1^\mathcal{O}(\mathcal{J}, \underline{B}))
$$
of the spectral sequence is an isomorphism. Let $\mathcal{C}'_{B/A}$
denote the full subcategory of $\mathcal{C}_{B/A}$ consisting of surjective
maps $P \to B$. The agreement of the cotangent complex with the naive
cotangent complex (Lemma \ref{lemma-relation-with-naive-cotangent-complex})
shows that we have an exact sequence of sheaves
$$
0 \to \underline{H_1(L_{B/A})} \to
\mathcal{J}/\mathcal{J}^2 \xrightarrow{\text{d}} \Omega \to
\underline{H_2(L_{B/A})} \to 0
$$
on $\mathcal{C}'_{B/A}$. It follows that $\Ker(d)$ and
$\Coker(d)$ on the whole category $\mathcal{C}_{B/A}$ have
vanishing higher homology groups, since
these are computed by the homology groups of constant simplicial abelian
groups by Lemma \ref{lemma-identify-pi-shriek}. Hence we conclude
that
$$
H_n(\mathcal{C}_{B/A}, \mathcal{J}/\mathcal{J}^2) \to H_n(L_{B/A})
$$
is an isomorphism for all $n \geq 2$. Combined with the remark above
we obtain the formula
$H_2(L_{B/A}) =
H_0(\mathcal{C}_{B/A}, \text{Tor}_1^\mathcal{O}(\mathcal{J}, \underline{B}))$.
\end{remark}
<<<<< END Stacks text as printed, tag 09D5 >>>>>

<<<<< BEGIN opening of the section that contains tag 09D5 >>>>>
\section{Comparison with the naive cotangent complex}
\label{section-surjections}

\noindent
The naive cotangent complex was introduced in
Algebra, Section \ref{algebra-section-netherlander}.
<<<<< END opening of the section that contains tag 09D5 >>>>>

<<<<< BEGIN library documentation on tag 09D5, from SurjectivePresentationSequence.lean, module docstring (excerpt) >>>>>
ngent.surjectivePresentation_exact`: **Stacks 09D5**, the sequence is exact. * `Stacks.Cotangent.outerTerms_constant`: **Stacks 09D5**, both outer identifications commute with an arbitrary morphism of extensions, so `Ker(d)` and `Coker(d)` are constant on `C'_{B/A}`. ## Implementation notes **Which clauses of 09D5 this covers, and which it does not.** The remark has five assertions. The one formalized here is the exact sequence of sheaves on `C'_{B/A}` together with the constancy of its outer terms. The other four — that the spectral sequence differential `H₂(C_{B/A}, 𝒥/𝒥²) → H₀(C_{B/A}, Tor₁^𝒪(𝒥, B̲))` is an isomorphism, that `Ker(d)` and `Coker(d)` have vanishing higher homology on `C_{B/A}`, that `H_n(C_{B/A}, 𝒥/𝒥²) → H_n(L_{B/A})` is an isomorphism for `n ≥ 2`, and the resulting formula `H₂(L_{B/A}) = H₀(C_{B/A}, Tor₁^𝒪(𝒥, B̲))` — all need the derived lower shriek of Tag 08PF on sheaves of `𝒪`-modules, the Tor sheaves `Tor_q^𝒪(𝒥, B̲)` and the spectral sequence of `𝒥 ⊗^L_𝒪 B̲` of Tag 08R7. None of those is in this library; see the implementation notes of `StacksFrontier/Cotangent/PolynomialAlgebraSiteAugmentationIdeal.lean`, which records that of Tag 08R7 only the augmentation and its ideal are available. **A correction to the source.** The source writes the right-hand term of the sequence as `H₂(L_{B/A})`; it is `H₀(L_{B/A})`, the cokernel of `d` being `Ω_{B/A}` by the agreement of the cotangent complex with the naive cotangent complex that the source itself invokes. The corrected form is what is proved here. **The left-hand term.** `Algebra.H1Cotangent A B` is `H¹` of the naive cotangent complex of the canonical presentation `A[B] → B`; Tag 08RB in degree `-1`, which would identify it with `H₁(L_{B/A})` for the cotangent complex of Tag 08PN, is not in this library — see the final note of `StacksFrontier/Cotangent/NaiveComparison.lean`. The right-hand term, by contrast, *is* tied to Tag 08PN here, through Tag 08QF. **No choice is made.** The left-hand map is not extracted from an existence statement: the morphism of extensions `selfExtensionHom` is written down, as `MvPolynomial.aeval P.σ` for the section `σ` that an `Algebra.Extension` carries, and `Algebra.Extension.H1Cotangent.map_eq` says that the induced map on `H¹` does not depend on which morphism of extensions is used. ## References * [Stacks Project, Tag 09D5](https://stacks.math.columbia.edu/tag/09D5) * [Stacks Project, Tag 08R7](https://stacks.math.columbia.edu/tag/08R7) * [Stacks Project, Tag 08RB](https://stacks.math.columbia.edu/tag/08RB) * [Stacks Project, Tag 08QF](https://stacks.math.columbia.edu/tag/08QF) -/
<<<<< END library documentation on tag 09D5, from SurjectivePresentationSequence.lean, module docstring (excerpt) >>>>>

## Tag 087F (spaces-more-morphisms-lemma-zariski-after-blowup)

<<<<< BEGIN Stacks text as printed, tag 087F >>>>>
\begin{lemma}
\label{lemma-zariski-after-blowup}
Let $S$ be a scheme. Let $f : X \to B$ be a morphism of algebraic spaces
over $S$. Let $U \subset B$ be an open subspace. Assume
\begin{enumerate}
\item $B$ quasi-compact and quasi-separated,
\item $U$ is quasi-compact,
\item $f$ is of finite type
\item $f^{-1}(U) \to U$ is an isomorphism.
\end{enumerate}
Then there exists a $U$-admissible blowup $B' \to B$ such that $U$
is scheme theoretically dense in $B'$ and such that the strict
transform $X'$ of $X$ maps isomorphically to an open subspace of $B'$.
\end{lemma}
<<<<< END Stacks text as printed, tag 087F >>>>>

<<<<< BEGIN opening of the section that contains tag 087F >>>>>
\section{Applications}
\label{section-applications-flattening-by-blowing-up}

\noindent
In this section we apply the result on flattening by blowing up.
<<<<< END opening of the section that contains tag 087F >>>>>

<<<<< BEGIN library documentation on tag 087F, from OpenImmersionAfterAdmissibleBlowupUnconditional.lean, comment on the tag attribute (excerpt) >>>>>
corrected: f separated; as published the statement is false (the affine line with doubled origin over 𝐀¹, with U = 𝐀¹ minus the origin)
<<<<< END library documentation on tag 087F, from OpenImmersionAfterAdmissibleBlowupUnconditional.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 087F, from OpenImmersionAfterAdmissibleBlowupUnconditional.lean, declaration docstring (excerpt) >>>>>
/-! # A finite type separated modification becomes an open immersion after an admissible blowup Let `f : X ⟶ A` be a morphism of algebraic spaces and let `U ⊆ A` be an open subspace. Assume that `A` is quasi-compact and quasi-separated, that `U` is quasi-compact, that `f` is of finite type and separated, and that `f⁻¹(U) ⟶ U` is an isomorphism. Then there is a `U`-admissible blowup `A' ⟶ A` such that `U` is scheme-theoretically dense in `A'` and the strict transform of `X` maps isomorphically to an open subspace of `A'`. This is [Stacks, Tag 087F] with the hypothesis that `f` be separated added: as published, without it, the statement is false. **The counterexample.** Let `k` be a field, `A = 𝐀¹_k`, `U = 𝐀¹_k ∖ {0}`, and let `X` be the affine line with doubled origin, with its morphism to `𝐀¹_k`. Then `f` is of finite type, and an isomorphism over `U`. A `U`-admissible blowup of `𝐀¹_k` is the blowup in a closed subscheme `V(xⁿ)`, an effective Cartier divisor of a regular curve, hence an isomorphism; and since `X` is integral, the strict transform of `X` is `X` itself. But `X ⟶ 𝐀¹_k` is not an open immersion, not being injective. The source's proof breaks where it applies Stacks 0879, which assumes `f` separated. Every use of Stacks 087F in the source (Stacks 088Q, 0F47, 0F4A) applies it to a separated morphism. ## Main results * `Space.exists_isBlowupAlong_isOpenImmersion_strictTransformSpaceToBlowUp_unconditional`: the corrected statement of Stacks 087F. ## Implementation notes This is `AlgebraicGeometry.Space.exists_isBlowupAlong_isOpenImmersion_strictTransformSpaceToBlowUp` with its two inputs supplied by the library: Stacks 07VR is `AlgebraicGeometry.Space.exists_integralFiniteSystem_isClosedImmersion_of_isFinite` and Stacks 0873 is `AlgebraicGeometry.Space.exists_isClosedImmersion_isSeparated_isFinitePresentation_of_isFiniteType`. ## References * [Stacks Project, Tag 087F](https://stacks.math.columbia.edu/tag/087F) * [Stacks Project, Tag 0879](https://stacks.math.columbia.edu/tag/0879) * [Stacks Project, Tag 07VR](https://stacks.math.columbia.edu/tag/07VR) * [Stacks Project, Tag 0873](https://stacks.math.columbia.edu/tag/0873) -/
<<<<< END library documentation on tag 087F, from OpenImmersionAfterAdmissibleBlowupUnconditional.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 087F, from OpenImmersionAfterAdmissibleBlowupUnconditional.lean, module docstring (excerpt) >>>>>
/-- **Stacks 087F, corrected.** Let `f : X ⟶ A` be a morphism of algebraic spaces over `S` and let `U ⊆ A` be an open subspace. Assume that `A` is quasi-compact and quasi-separated, that `U` is quasi-compact, that `f` is of finite type **and separated**, and that `f⁻¹(U) ⟶ U` is an isomorphism. Then there is a `U`-admissible blowup `b : A' ⟶ A`, with centre `Z`, such that `b⁻¹(U)` is scheme-theoretically dense in `A'` and the strict transform of `X` is an open immersion into `A'`. Without separatedness the statement is false; see the module documentation. -/
<<<<< END library documentation on tag 087F, from OpenImmersionAfterAdmissibleBlowupUnconditional.lean, module docstring (excerpt) >>>>>

## Tag 09VG (more-morphisms-lemma-closed-morphism-relative-pseudo-coherence)

<<<<< BEGIN Stacks text as printed, tag 09VG >>>>>
\begin{lemma}
\label{lemma-closed-morphism-relative-pseudo-coherence}
Let $i : X \to Y$ morphism of schemes locally of finite type over a
base scheme $S$. Assume that $i$ induces a homeomorphism of $X$ with a closed
subset of $Y$. Let $E$ be an object of $D(\mathcal{O}_X)$.
Then $E$ is $m$-pseudo-coherent relative to $S$ if and only if
$Ri_*E$ is $m$-pseudo-coherent relative to $S$.
\end{lemma}
<<<<< END Stacks text as printed, tag 09VG >>>>>

<<<<< BEGIN opening of the section that contains tag 09VG >>>>>
\section{Relative pseudo-coherence}
\label{section-relative-pseudo-coherence}

\noindent
This section is the analogue of
More on Algebra, Section \ref{more-algebra-section-relative-pseudo-coherent}
for schemes. We strongly urge the reader to take a look at that
section first. Although we have developed the material in this section
and the material on pseudo-coherent complexes in
Cohomology, Sections \ref{cohomology-section-strictly-perfect},
\ref{cohomology-section-pseudo-coherent},
\ref{cohomology-section-tor}, and
\ref{cohomology-section-perfect}
for arbitrary complexes of $\mathcal{O}_X$-modules, if
$X$ is a scheme then working exclusively with objects in
$D_\QCoh(\mathcal{O}_X)$
greatly simplifies many of the lemmmas and arguments, often
reducing the problem at hand immediately to the algebraic counterpart.
Moreover, one of the first thing we do is to show that
being relatively pseudo-coherent implies the cohomology
sheaves are quasi-coherent, see Lemma \ref{lemma-relative-pseudo-coherence}.
Hence, on a first reading we suggest the reader work exclusively
with objects in $D_\QCoh(\mathcal{O}_X)$.
<<<<< END opening of the section that contains tag 09VG >>>>>

<<<<< BEGIN library documentation on tag 09VG, from ReductionClosedPushforward.lean, comment on the tag attribute (excerpt) >>>>>
corrected statement — Stacks erratum. The source's topological hypothesis, that i induce a homeomorphism of X with a closed subset of Y, makes the lemma false (AlgebraicGeometry.Scheme.Hom.not_forall_isPseudoCoherentFrom_iff_derivedPushforward, over the nodal curve A = {h ∈ k[s] | h(0) = h(1)} with B = k[s, 1/s]); it is replaced here by the hypothesis the source's proof actually uses, that i be a closed immersion on reductions, i.e. that A/rad(A) → B/rad(B) be surjective. Both directions, E and m arbitrary
<<<<< END library documentation on tag 09VG, from ReductionClosedPushforward.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09VG, from ReductionClosedPushforward.lean, module docstring (excerpt) >>>>>
rom_iff_derivedPushforward_of_chartComparison`: the equivalence for a morphism which is a homeomorphism onto a closed subset, granted a comparison of charts at every compatible pair of affine opens. * `isPseudoCoherentFrom_iff_derivedPushforward_of_structureSheafCharts`, in the namespace `AlgebraicGeometry.Scheme.Hom`: the equivalence for a morphism which is a homeomorphism onto a closed subset, granted that the pushforward of the structure sheaf is pseudo-coherent in two charts. * `AlgebraicGeometry.Scheme.Hom.IsClosedImmersionOnReductions.universallyClosed` and `AlgebraicGeometry.Scheme.Hom.IsClosedImmersionOnReductions.isFinite`: a morphism which is a closed immersion on reductions is universally closed, and is finite as soon as it is locally of finite type. * `isPseudoCoherentFromAfterPushforward_iff_of_isPseudoCoherent_unit`, in the namespace `AlgebraicGeometry.Scheme.Modules`: the local conditions at two closed embeddings on spaces along which the pushforward of the structure sheaf is pseudo-coherent agree. * `AlgebraicGeometry.Scheme.Modules.isPseudoCoherentFromAfterPushforward_restrict_pushforward_iff`: the local condition at a chart `b` for the restriction of `i_*E` is the local condition at `(i ∣_ U) ≫ b` for the restriction of `E`. * `AlgebraicGeometry.Scheme.Hom.not_forall_isClosedImmersionOnReductions`: a morphism locally of finite type which is a homeomorphism onto a closed subset need not be a closed immersion on reductions. ## Implementation notes Stacks 09VG as printed asks only that `i` induce a homeomorphism of `X` with a closed subset of `Y`, and so stated it is false, by `AlgebraicGeometry.Scheme.Hom.not_forall_isPseudoCoherentFrom_iff_derivedPushforward`. The tag is attached to the statement whose hypothesis is that `i` be a closed immersion on reductions, that is, that `A/rad(A) → B/rad(B)` be surjective on affine opens, with `rad` the nilradical. The right-hand side of the main result uses the total derived pushforward `Stacks.Cohomology.DerivedAdjunctionOnRingedSpaces.derivedPushforward`; for `i` a closed embedding on spaces it agrees with the functor `i_*` induces on derived categories, by `Stacks.ClosedImmersion.derivedPushforwardIsoMapDerivedCategory`. The derived categories are those of `CategoryTheory.HasDerivedCategory.standard`, made a local instance. ## References * [The Stacks Project, Lemma 36.61.6 (09VG)](https://stacks.math.columbia.edu/tag/09VG) * [The Stacks Project, Lemma 36.61.7 (09UK)](https://stacks.math.columbia.edu/tag/09UK) * [The Stacks Project, Lemma 36.61.8 (09VF)](https://stacks.math.columbia.edu/tag/09VF) * [The Stacks Project, Lemma 36.61.5 (09UJ)](https://stacks.math.columbia.edu/tag/09UJ) * [The Stacks Project, Lemma 36.60.9 (09VA)](https://stacks.math.columbia.edu/tag/09VA) * [The Stacks Project, Lemma 36.61.2 (09VC)](https://stacks.math.columbia.edu/tag/09VC) * [The Stacks Project, Lemma 29.11.3 (04DE)](https://stacks.math.columbia.edu/tag/04DE) -/
<<<<< END library documentation on tag 09VG, from ReductionClosedPushforward.lean, module docstring (excerpt) >>>>>

## Tag 07MG (crystalline-remark-compatibilities-big-cris)

<<<<< BEGIN Stacks text as printed, tag 07MG >>>>>
\begin{remark}[Compatibilities]
\label{remark-compatibilities-big-cris}
The morphisms defined above satisfy numerous compatibilities. For example,
in the situation of Remark \ref{remark-functoriality-big-cris}
we obtain a commutative diagram of ringed topoi
$$
\xymatrix{
(X/S)_{\text{CRIS}} \ar[d] \ar[r] & (Y/S')_{\text{CRIS}} \ar[d] \\
\Sh((\Sch/S)_{Zar}) \ar[r] & \Sh((\Sch/S')_{Zar})
}
$$
where the vertical arrows are the structure morphisms.
\end{remark}
<<<<< END Stacks text as printed, tag 07MG >>>>>

<<<<< BEGIN opening of the section that contains tag 07MG >>>>>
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
<<<<< END opening of the section that contains tag 07MG >>>>>

<<<<< BEGIN library documentation on tag 07MG, from StructureMorphism.lean, module docstring (excerpt) >>>>>
rget` and `Crystalline.GlobalCrystallineSituation.changeBase_comp_structureFunctor` record. [Stacks, Tag 07IE] and [Stacks, Tag 07MG] say *ringed* topoi. With the structure sheaf `𝒪_{X/S}` on the crystalline side **that is an error in the source**, which is why the squares in this file are squares of topoi; their ringed forms, for the structure sheaf `\underline{𝐆_a}` under which the assertion does hold, are recorded in the two files named below. A morphism of ringed topoi `((X/S)_CRIS, 𝒪_{X/S}) ⟶ (Sh((Sch/S)_Zar), 𝒪)` would need `τ^{-1} 𝒪 ⟶ 𝒪_{X/S}`, and the canonical comparison runs the other way: it is the surjection `𝒪_{X/S} ↠ \underline{𝐆_a} = τ^{-1}𝒪` with kernel `J_{X/S}` that the source itself displays in its section on the structure sheaf. A map in the required direction would be a canonical splitting of a divided power thickening, and there is none: with `S = Spec 𝐙_p`, `I = (p)`, `X = Spec 𝐅_p`, the object `(Spec 𝐅_p, Spec 𝐙/p², δ)` and `V = 𝐀¹_S`, the `S`-automorphism `t ↦ t + p` of `V` fixes the map `U → V` given by `t ↦ 0`, so naturality together with multiplicativity would force `p = 0` in `𝐙/p²`. The Stacks Project has acknowledged this on [Stacks, Tag 07IM] — Berthelot's *Cohomologie cristalline* III, Remarque 3.2.5 is cited in the comments there, and the body of 07IM now reads "commutative diagram of topoi" — but the correction was not propagated to 07IE or 07MG, which still carry the stale wording. So the squares recorded here, as squares of topoi, are the corrected statements of those two tags and not a weakening of them. The diagrams of [Stacks, Tag 07IE] and [Stacks, Tag 07MG] are diagrams of *ringed* topoi. The ring structures are not carried in this file, but they are not missing from the library: both the big crystalline topos and the big Zariski topos are equipped with a sheaf of rings, and the big crystalline structure sheaf is a sheaf, not merely a presheaf, of rings. The big crystalline structure sheaf `𝒪_{X/S}` is a sheaf of rings, `Crystalline.GlobalCrystallineSituation.crystallineStructureSheaf` of [Stacks, Tag 07IX], and is a sheaf of commutative rings too, `Crystalline.GlobalCrystallineSituation.structureSheaf_isSheaf`; and the big Zariski topos of a scheme is a ringed topos, `AlgebraicGeometry.zariskiOverRingedTopos`. The ringed form of the diagram of [Stacks, Tag 07IE] -- its corners as ringed topoi, and `U_{X/S}` and the structure morphism as morphisms of ringed topoi -- is `StacksFrontier.AlgebraicGeometry.Crystalline.BigSite.RingedStructureMorphism`, which imports this file, and the ringed form of the square of [Stacks, Tag 07MG] -- `f_CRIS` as a morphism of ringed topoi and the square commuting as a diagram of ringed topoi -- is `Crystalline.GlobalCrystallineSituation.changeBaseStructureSquareRinged` in `StacksFrontier.AlgebraicGeometry.Crystalline.BigSite.RingedChangeBase`. Note that the structure sheaf they put on `(X/S)_CRIS` is `U_{X/S}⁻¹𝒪`, the sheaf `\underline{𝐆_a} : (U, T, δ) ↦ Γ(U, 𝒪_U)` of [Stacks, Tag 07IN], and not `𝒪_{X/S}`; the reason is recorded in the first of them. ## References * [Stacks Project, Tag 03L5](https://stacks.math.columbia.edu/tag/03L5) * [Stacks Project, Tag 07ID](https://
<<<<< END library documentation on tag 07MG, from StructureMorphism.lean, module docstring (excerpt) >>>>>

## Tag 0935 (sites-modules-lemma-sections-over-quasi-compact)

<<<<< BEGIN Stacks text as printed, tag 0935 >>>>>
\begin{lemma}
\label{lemma-sections-over-quasi-compact}
Let $\mathcal{C}$ be a site. Let $W$ be a quasi-compact
object of $\mathcal{C}$.
\begin{enumerate}
\item The functor $\Sh(\mathcal{C}) \to \textit{Sets}$,
$\mathcal{F} \mapsto \mathcal{F}(W)$ commutes with coproducts.
\item Let $\mathcal{O}$ be a sheaf of rings on $\mathcal{C}$. The functor
$\textit{Mod}(\mathcal{O}) \to \textit{Ab}$,
$\mathcal{F} \mapsto \mathcal{F}(W)$
commutes with direct sums.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0935 >>>>>

<<<<< BEGIN opening of the section that contains tag 0935 >>>>>
\section{Towards constructible modules}
\label{section-constructible}

\noindent
Recall that a quasi-compact object of a site is roughly an object
such that every covering of it can be refined by a finite covering
(the actual definition is slightly more involved, see
Sites, Section \ref{sites-section-quasi-compact}). It turns out that
if every object of a site has a covering by quasi-compact objects, then
the modules $j_!\mathcal{O}_U$ with $U$ quasi-compact form a particularly
nice set of generators for the category of all modules.
<<<<< END opening of the section that contains tag 0935 >>>>>

<<<<< BEGIN library documentation on tag 0935, from SetCoproductSections.lean, comment on the tag attribute (excerpt) >>>>>
part (1), the assertion the source's proof establishes: sections over a quasi-compact object carry the presentation of an arbitrary coproduct of sheaves of sets as the filtered colimit of its finite sub-coproducts to a colimit of sets. The source's part (1), that sections commute with coproducts, is false as stated; see the module documentation.
<<<<< END library documentation on tag 0935, from SetCoproductSections.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0935, from SetCoproductSections.lean, comment on the tag attribute (excerpt) >>>>>
part (1), CORRECTED per the approved erratum: evaluation at a quasi-compact object carries a filtered colimit with monomorphic transition maps to a colimit of sets, which is Stacks 0738 part (3). The source's part (1), that sections commute with arbitrary coproducts, is false; the counterexamples are preserved in this module's documentation and in `not_preservesColimitsOfShape_pempty_of_bot_mem`.
<<<<< END library documentation on tag 0935, from SetCoproductSections.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0935, from SetCoproductSections.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0935, the content of the proof of part (1).** Let `W` be a quasi-compact object of a site and let `f` be a family of sheaves of sets. Sections over `W` carry the presentation of `∐ f` as the filtered colimit of its finite sub-coproducts to a colimit of sets: the sections over `W` of `∐_{i ∈ I} f i` are the filtered colimit, over the finite subsets `E ⊆ I`, of the sections over `W` of `∐_{i ∈ E} f i`. This is the whole of the source's argument for part (1). Part (1) itself, that sections over `W` commute with coproducts, is false as stated; see the module documentation and `not_preservesColimitsOfShape_pempty_of_bot_mem`. -/
<<<<< END library documentation on tag 0935, from SetCoproductSections.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0935, from SetCoproductSections.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0935, part (1), corrected.** Evaluation of sheaves of sets at a quasi-compact object carries a filtered colimit whose transition maps are monomorphisms to a colimit of sets: the canonical map `colim_i F_i(U) ⟶ (colim_i F_i)(U)` is bijective. This is the approved erratum for part (1). The source's part (1) — that sections over a quasi-compact object commute with *arbitrary* coproducts — is **false**; the counterexamples are in this module's documentation and `not_preservesColimitsOfShape_pempty_of_bot_mem`. The corrected statement is Stacks 0738 part (3), so this is an exact wrapper of that theorem's third conjunct and introduces no new machinery. `isColimitSectionsFiniteSubcoproductsCocone` above is this statement specialized to the filtered diagram of finite sub-coproducts, whose transition maps are monomorphisms; that specialization does not state the corrected part (1) in its generality, which is why both are registered. -/
<<<<< END library documentation on tag 0935, from SetCoproductSections.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0935, from SetCoproductSections.lean, module docstring (excerpt) >>>>>
/-! ### Part (1) of the source is false as stated -/
<<<<< END library documentation on tag 0935, from SetCoproductSections.lean, module docstring (excerpt) >>>>>

## Tag 09S2 (spaces-more-morphisms-lemma-extra-permanence-regular-immersion-noetherian)

<<<<< BEGIN Stacks text as printed, tag 09S2 >>>>>
\begin{lemma}
\label{lemma-extra-permanence-regular-immersion-noetherian}
Let $S$ be a scheme. Let $i : Z \to Y$ and $j : Y \to X$ be immersions of
algebraic spaces over $S$. Assume $X$ is locally Noetherian.
The following are equivalent
\begin{enumerate}
\item $i$ and $j$ are Koszul regular immersions,
\item $i$ and $j \circ i$ are Koszul regular immersions,
\item $j \circ i$ is a Koszul regular immersion and the conormal sequence
$$
0 \to i^*\mathcal{C}_{Y/X} \to
\mathcal{C}_{Z/X} \to
\mathcal{C}_{Z/Y} \to 0
$$
is exact and locally split.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 09S2 >>>>>

<<<<< BEGIN opening of the section that contains tag 09S2 >>>>>
\section{Regular immersions}
\label{section-regular-immersions}

\noindent
This section is the analogue of
Divisors, Section \ref{divisors-section-regular-immersions}
for morphisms of algebraic spaces. The reader is encouraged to read up
on regular immersions of schemes in that section first.

\medskip\noindent
In
Divisors, Section \ref{divisors-section-regular-immersions}
we defined four types of regular immersions for morphisms of schemes.
Of these only three are (as far as we know) local on the target for
the \'etale topology; as usual plain old regular immersions aren't.
This is why for morphisms of algebraic spaces we cannot actually define
regular immersions. (These kinds of annoyances prompted Grothendieck
and his school to replace original notion of a regular immersion by a
Koszul-regular immersions, see
\cite[Exposee VII, Definition 1.4]{SGA6}.)
But we can define Koszul-regular, $H_1$-regular, and quasi-regular immersions.
Another remark is that since Koszul-regular immersions are not preserved by
arbitrary base change, we cannot use the strategy of
Morphisms of Spaces, Section \ref{spaces-morphisms-section-representable}
to define them. Similarly, as Koszul-regular immersions are not \'etale local
on the source, we cannot use
Morphisms of Spaces, Lemma \ref{spaces-morphisms-lemma-local-source-target}
to define them either. We replace this lemma instead by the
following.
<<<<< END opening of the section that contains tag 09S2 >>>>>

<<<<< BEGIN library documentation on tag 09S2, from RegularImmersionNoetherianSplitConormal.lean, comment on the tag attribute (excerpt) >>>>>
all three conditions, with the second clause of condition (1) — Koszul-regularity of j — localized to a neighbourhood of the image of i and read on the étale charts of X. The source states that clause on all of Y, which is false: for Z empty, conditions (2) and (3) hold for every j, while j need not be Koszul-regular. The localized clause is what the cited scheme-level Tag 0690 proves, that tag being stated at a point of Z
<<<<< END library documentation on tag 09S2, from RegularImmersionNoetherianSplitConormal.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09S2, from RegularImmersionNoetherianSplitConormal.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks tag 09S2.** Let `i : Z ⟶ Y` and `j : Y ⟶ X` be immersions of algebraic spaces over a scheme `S` with `X` locally Noetherian. Then the following are equivalent: 1. `i` is a Koszul-regular immersion and `j` is a Koszul-regular immersion near the image of `i`, 2. `i` and `i ≫ j` are Koszul-regular immersions, 3. `i ≫ j` is a Koszul-regular immersion and the conormal sequence `0 ⟶ i^* 𝒞_{Y/X} ⟶ 𝒞_{Z/X} ⟶ 𝒞_{Z/Y} ⟶ 0` of Stacks tag 06BD is exact and locally split. Conditions (1) and (3) are read on the étale scheme charts of `X`, as every condition on algebraic spaces whose scheme analogue this development localizes. The second clause of condition (1) is Koszul-regularity of `j` on a neighbourhood of the image of `i`, not on all of `Y`: the source states it on all of `Y`, which is false, and the module documentation gives the counterexample and the reason the cited scheme-level Stacks tag 0690 is itself pointwise. -/
<<<<< END library documentation on tag 09S2, from RegularImmersionNoetherianSplitConormal.lean, declaration docstring (excerpt) >>>>>

## Tag 086S (spaces-morphisms-lemma-characterize-quasi-affine)

<<<<< BEGIN Stacks text as printed, tag 086S >>>>>
\begin{lemma}
\label{lemma-characterize-quasi-affine}
Let $S$ be a scheme.
A quasi-compact and quasi-separated morphism of algebraic spaces
$f : Y \to X$ is quasi-affine if and only if the canonical factorization
$Y \to \underline{\Spec}_X(f_*\mathcal{O}_Y)$
(Remark \ref{remark-factorization-quasi-compact-quasi-separated})
is an open immersion.
\end{lemma}
<<<<< END Stacks text as printed, tag 086S >>>>>

<<<<< BEGIN opening of the section that contains tag 086S >>>>>
\section{Quasi-affine morphisms}
\label{section-quasi-affine}

\noindent
We have already defined in Section \ref{section-representable}
what it means for a representable morphism of algebraic spaces
to be quasi-affine.
<<<<< END opening of the section that contains tag 086S >>>>>

<<<<< BEGIN library documentation on tag 086S, from QuasiAffineCanonicalFactorization.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 086S, in the corrected (bounded) form.** A quasi-compact, quasi-separated morphism `f : Y ⟶ X` of algebraic spaces over `S` is quasi-affine if and only if its canonical factorization `Y ⟶ \underline{Spec}_X(f_* 𝒪_Y)` of Stacks 081X is an open immersion. The relative spectrum is `AlgebraicGeometry.Space.directImageSpec`, Stacks 081W in its corrected form: the relative spectrum of a quasi-coherent algebra whose sections over every chart number fewer than the cutoff of the site. The unbounded form of 081V that the source's `\underline{Spec}_X` presupposes is refuted in this development by `AlgebraicGeometry.Space.not_nonempty_affineAlgebraAntiEquivalence_of_hasNonzeroAffineChart`. The size condition on `f_* 𝒪_Y` is proved, not assumed (`AlgebraicGeometry.Space.sectionsBelowCutoff_pushforwardAlgebra`), so the hypotheses are exactly those of the source. -/
<<<<< END library documentation on tag 086S, from QuasiAffineCanonicalFactorization.lean, declaration docstring (excerpt) >>>>>

## Tag 0EM9 (fields-lemma-sums-of-powers)

<<<<< BEGIN Stacks text as printed, tag 0EM9 >>>>>
\begin{lemma}
\label{lemma-sums-of-powers}
Let $L$ be a field. Let $n \geq 1$ and $\alpha_1, \ldots, \alpha_n \in L$
pairwise distinct elements of $L$. Then there exists an
$e \geq 0$ such that $\sum_{i = 1, \ldots, n} \alpha_i^e \not = 0$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EM9 >>>>>

<<<<< BEGIN opening of the section that contains tag 0EM9 >>>>>
\section{Linear independence of characters}
\label{section-independence-characters}

\noindent
Here is the statement.
<<<<< END opening of the section that contains tag 0EM9 >>>>>

<<<<< BEGIN library documentation on tag 0EM9, from SumsOfPowersCharP.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0EM9**, in the corrected form recorded as a Stacks erratum. Let `L` be a field and let `α₁, …, αₙ ∈ L` be pairwise distinct, `n ≥ 1`; assume that `L` has characteristic zero or that `n` is smaller than the characteristic of `L`. Then `∑ i, α i ^ e ≠ 0` for some `e ≥ 0`. As printed, the tag places no condition relating `n` to the characteristic. That statement is false, and `Stacks.Fields.not_exists_sum_pow_ne_zero_zmod` refutes it: take `L = 𝔽_p` and let the `α i` be all `p` elements of `L`. For `e = 0` the sum is `p = 0`. For `e ≥ 1` the term of `0` vanishes and the sum runs over `𝔽_p^×`; if `g` generates `𝔽_p^×` then `a ↦ g * a` permutes the nonzero elements, so `S_e = ∑ a ^ e` satisfies `g ^ e * S_e = S_e`, whence `S_e = 0`. The source's argument is the Vandermonde determinant, which only sees the exponents `0 ≤ e < n` and whose first row sums to `n · 1`; the registered statement keeps that proof under the hypothesis that makes `n` invertible in `L`. -/
<<<<< END library documentation on tag 0EM9, from SumsOfPowersCharP.lean, declaration docstring (excerpt) >>>>>

## Tag 08JQ (spaces-perfect-lemma-base-change-RHom)

<<<<< BEGIN Stacks text as printed, tag 08JQ >>>>>
\begin{lemma}
\label{lemma-base-change-RHom}
Let $S$ be a scheme. Let $f : X \to Y$ be a quasi-compact and
quasi-separated morphism of algebraic spaces over $S$. Let $E$
be an object of $D(\mathcal{O}_X)$. Let $\mathcal{G}^\bullet$
be a complex of quasi-coherent $\mathcal{O}_X$-modules. If
\begin{enumerate}
\item $E$ is perfect, $\mathcal{G}^\bullet$ is a bounded above,
and $\mathcal{G}^n$ is flat over $Y$, or
\item $E$ is pseudo-coherent, $\mathcal{G}^\bullet$ is bounded,
and $\mathcal{G}^n$ is flat over $Y$,
\end{enumerate}
then formation of
$$
Rf_*R\SheafHom(E, \mathcal{G}^\bullet)
$$
commutes with arbitrary base change (see proof for precise statement).
\end{lemma}
<<<<< END Stacks text as printed, tag 08JQ >>>>>

<<<<< BEGIN opening of the section that contains tag 08JQ >>>>>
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
<<<<< END opening of the section that contains tag 08JQ >>>>>

<<<<< BEGIN library documentation on tag 08JQ, from CohomologyBaseChangeSheafHomErratum.lean, comment on the tag attribute (excerpt) >>>>>
erratum: as printed, part (2) (E pseudo-coherent, G bounded and flat over Y, an arbitrary base change g) is false, refuted for X = Y = Spec Z/4, f = id, E = (Z/4/2)~, G = O_X and g the closed point Spec Z/2 -> Spec Z/4 (third conjunct); it holds when g has finite Tor dimension (second conjunct); part (1) holds as printed (first conjunct)
<<<<< END library documentation on tag 08JQ, from CohomologyBaseChangeSheafHomErratum.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08JQ, from CohomologyBaseChangeSheafHomErratum.lean, declaration docstring (excerpt) >>>>>
/-! # Stacks 08JQ, decided: part (1), part (2) for `g` of finite Tor dimension, and the failure of part (2) as printed Let `f : X ⟶ Y` be a quasi-compact and quasi-separated morphism of algebraic spaces, `E ∈ D(𝒪_X)` and `𝒢^•` a complex of quasi-coherent `𝒪_X`-modules, each `𝒢^n` flat over `Y`. Stacks 08JQ asserts that for every cartesian square the base change map `Lg^*Rf_*R𝓗om(E, 𝒢^•) ⟶ Rf'_*R𝓗om(L(g')^*E, (g')^*𝒢^•)` is an isomorphism if 1. `E` is perfect and `𝒢^•` is bounded above, or 2. `E` is pseudo-coherent and `𝒢^•` is bounded. Part (1) holds as printed, and part (2) holds when `g` has finite Tor dimension: both are `AlgebraicGeometry.Space.isIso_smallEtaleDerivedSheafHomBaseChangeMap_tag`. Part (2) as printed, for an arbitrary base change `g`, is false: `not_forall_isIso_smallEtaleDerivedSheafHomBaseChangeMap_of_isPseudoCoherent`, in the namespace `AlgebraicGeometry.Space.SheafHomBaseChangeCounterexample`, refutes it for `X = Y = Spec ℤ/4`, `f = id`, `E = (ℤ/4 ⧸ 2)^~`, `𝒢^• = 𝒪_X` and `g = g' : Spec ℤ/2 ⟶ Spec ℤ/4`. As `ℤ/4` is self-injective, the source of the map lies in `D^{≤ 0}`, while `L(g')^*E` has `𝒪_{X'}[1]` as a direct summand, so the target has nonzero cohomology in degree `1`. The source's proof passes through Stacks 0DKI (3), which needs `g` of finite Tor dimension; `Spec ℤ/2 ⟶ Spec ℤ/4` does not have it. ## Main results * `AlgebraicGeometry.Space.isIso_smallEtaleDerivedSheafHomBaseChangeMap_and_not_forall_isIso`: **Stacks 08JQ**, the three conjuncts above. ## References * [Stacks Project, Tag 08JQ](https://stacks.math.columbia.edu/tag/08JQ) * [Stacks Project, Tag 0DKI](https://stacks.math.columbia.edu/tag/0DKI) -/
<<<<< END library documentation on tag 08JQ, from CohomologyBaseChangeSheafHomErratum.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 08JQ, from CohomologyBaseChangeSheafHomErratum.lean, module docstring (excerpt) >>>>>
/-- Let `f : X ⟶ Y` be a quasi-compact and quasi-separated morphism of algebraic spaces, `E ∈ D(𝒪_X)` and `𝒢^•` a complex of quasi-coherent `𝒪_X`-modules, each `𝒢^n` flat over `Y`. For every cartesian square, the base change map `Lg^*Rf_*R𝓗om(E, 𝒢^•) ⟶ Rf'_*R𝓗om(L(g')^*E, (g')^*𝒢^•)` is an isomorphism if 1. `E` is perfect and `𝒢^•` is bounded above (the source's part (1), at its hypotheses), or 2. `E` is pseudo-coherent, `𝒢^•` is bounded, and `g` has finite Tor dimension. Part (2) as printed, for an arbitrary base change `g`, is false, and the third conjunct proves it: it fails for `X = Y = Spec ℤ/4`, `f = id`, `E = (ℤ/4 ⧸ 2)^~`, `𝒢^• = 𝒪_X` and `g = g' : Spec ℤ/2 ⟶ Spec ℤ/4`, where the source of the map lies in `D^{≤ 0}` (`ℤ/4` is self-injective) and the target has nonzero cohomology in degree `1` (`not_forall_isIso_smallEtaleDerivedSheafHomBaseChangeMap_of_isPseudoCoherent`, in the namespace `AlgebraicGeometry.Space.SheafHomBaseChangeCounterexample`). The source proves (2) through Stacks 0DKH and 0DKI (3); Stacks 0DKI (3) needs `g` of finite Tor dimension, and with that condition the proof goes through (`AlgebraicGeometry.Space.isIso_smallEtaleDerivedSheafHomBaseChangeMap_of_isPseudoCoherent`). The morphism `Spec ℤ/2 ⟶ Spec ℤ/4` of the counterexample does not have finite Tor dimension. -/
<<<<< END library documentation on tag 08JQ, from CohomologyBaseChangeSheafHomErratum.lean, module docstring (excerpt) >>>>>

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

## Tag 07ZH (constructions-lemma-morphism-relative-proj-transitive)

<<<<< BEGIN Stacks text as printed, tag 07ZH >>>>>
\begin{lemma}
\label{lemma-morphism-relative-proj-transitive}
Let $S$ be a scheme. Let $\mathcal{A}$, $\mathcal{B}$, and $\mathcal{C}$ be
quasi-coherent graded $\mathcal{O}_S$-algebras.
Set $X = \underline{\text{Proj}}_S(\mathcal{A})$,
$Y = \underline{\text{Proj}}_S(\mathcal{B})$ and
$Z = \underline{\text{Proj}}_S(\mathcal{C})$.
Let $\varphi : \mathcal{A} \to \mathcal{B}$,
$\psi : \mathcal{B} \to \mathcal{C}$ be graded $\mathcal{O}_S$-algebra maps.
Then we have
$$
U(\psi \circ \varphi) = r_\varphi^{-1}(U(\psi))
\quad
\text{and}
\quad
r_{\psi \circ \varphi}
=
r_\varphi \circ r_\psi|_{U(\psi \circ \varphi)}.
$$
In addition we have
$$
\theta_\psi \circ r_\psi^*\theta_\varphi
=
\theta_{\psi \circ \varphi}
$$
with obvious notation.
\end{lemma}
<<<<< END Stacks text as printed, tag 07ZH >>>>>

<<<<< BEGIN opening of the section that contains tag 07ZH >>>>>
\section{Functoriality of relative Proj}
\label{section-functoriality-relative-proj}

\noindent
This section is the analogue of Section \ref{section-functoriality-proj}
for the relative Proj. Let $S$ be a scheme. A graded $\mathcal{O}_S$-algebra
map $\psi : \mathcal{A} \to \mathcal{B}$ does not always give rise to a
morphism of associated relative Proj. The correct result is stated as follows.
<<<<< END opening of the section that contains tag 07ZH >>>>>

<<<<< BEGIN library documentation on tag 07ZH, from TwistCompStatement.lean, declaration docstring (excerpt) >>>>>
/-- **[Stacks, Tag 07ZH].** Let `S` be a scheme, let `A`, `B` and `C` be quasi-coherent graded `𝒪_S`-algebras and let `φ : A ⟶ B` and `ψ : B ⟶ C` be homomorphisms between them. Then the open, the morphism and the maps on twists that Tag 07ZG attaches to the composite `ψ ∘ φ` are determined by those of `φ` and of `ψ`. The three conjuncts are, in order: 1. `U(ψ ∘ φ) = r_ψ^{-1}(U(φ))`: the open attached to the composite is the inverse image under `r_ψ` of the open attached to the inner factor, read inside `Proj_S(C)` as the image of that inverse image under the inclusion of `U(ψ)`. (This is the intended reading of a source statement that is type-incorrect as printed; see the implementation notes above.) 2. `r_{ψ ∘ φ} = r_φ ∘ r_ψ|_{U(ψ ∘ φ)}`: the morphism attached to the composite is the restriction `Stacks.AlgebraicGeometry.Tag07ZGTwist.relativeMapHomRestrict` of `r_ψ` to `U(ψ ∘ φ)`, followed by the morphism attached to the inner factor. 3. `θ_ψ ∘ r_ψ^*θ_φ = θ_{ψ ∘ φ}`: for every `n` the `n`-th map on twists of the composite is the inverse image along that same restriction of the `n`-th map on twists of `φ`, followed by the inverse image along the inclusion of `U(ψ ∘ φ)` into `U(ψ)` of the `n`-th map on twists of `ψ`. The isomorphisms of inverse-image functors that identify the source and the target of the two sides are the ones named by conjuncts 1 and 2 and by `Stacks.AlgebraicGeometry.Tag07ZGTwist.relativeMapHomRestrict_comp_ι`. Each conjunct is the corresponding component declaration: `Stacks.AlgebraicGeometry.RelativeProjMapComp.relativeMapDomain_comp`, `Stacks.AlgebraicGeometry.Tag07ZGTwist.relativeMapHomRestrict_comp_relativeMapHom` and `Stacks.AlgebraicGeometry.Tag07ZGTwist.relativeTwistMap_comp`. The source states the tag for arbitrary `A`, `B`, `C`, `φ` and `ψ`, and those are the only binders here. -/
<<<<< END library documentation on tag 07ZH, from TwistCompStatement.lean, declaration docstring (excerpt) >>>>>

## Tag 081V (spaces-morphisms-lemma-affine-equivalence-algebras)

<<<<< BEGIN Stacks text as printed, tag 081V >>>>>
\begin{lemma}
\label{lemma-affine-equivalence-algebras}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
There is an anti-equivalence of categories
$$
\begin{matrix}
\text{algebraic spaces} \\
\text{affine over }X
\end{matrix}
\longleftrightarrow
\begin{matrix}
\text{quasi-coherent sheaves} \\
\text{of }\mathcal{O}_X\text{-algebras}
\end{matrix}
$$
which associates to $f : Y \to X$ the sheaf $f_*\mathcal{O}_Y$.
Moreover, this equivalence is compatible with arbitrary base change.
\end{lemma}
<<<<< END Stacks text as printed, tag 081V >>>>>

<<<<< BEGIN opening of the section that contains tag 081V >>>>>
\section{Affine morphisms}
\label{section-affine}

\noindent
We have already defined in Section \ref{section-representable}
what it means for a representable morphism of algebraic spaces
to be affine.
<<<<< END opening of the section that contains tag 081V >>>>>

<<<<< BEGIN library documentation on tag 081V, from BoundedAffineAlgebraAntiEquivalence.lean, comment on the tag attribute (excerpt) >>>>>
the direct image functor f ↦ f_* 𝒪_Y from the algebraic spaces affine over X, in the corrected form with the target restricted to the quasi-coherent 𝒪_X-algebras whose sections at every étale chart of X number fewer than the big fppf site's cutoff — the bound the direct image of an affine morphism satisfies by construction, and which the tag's unrestricted target fails (not_essSurj_affinePushforwardAlgebraFunctor_of_cutoff_le_mk_sections). This registration is the functor itself; its faithfulness, fullness and essential surjectivity are faithful_affinePushforwardAlgebraFunctor, full_affinePushforwardAlgebraFunctor and essSurj_boundedPushforwardAlgebraFunctor (via boundedRelativeSpec, Stacks 081W), and the base-change compatibility is the subject of the other 081V registrations
<<<<< END library documentation on tag 081V, from BoundedAffineAlgebraAntiEquivalence.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 081V, from BoundedAffineAlgebraAntiEquivalenceProof.lean, comment on the tag attribute (excerpt) >>>>>
corrected form: f ↦ f_* 𝒪_Y is an anti-equivalence from the algebraic spaces affine over X onto the quasi-coherent 𝒪_X-algebras with fewer than the big fppf site's cutoff many sections over every étale chart (the unrestricted target is refuted by not_nonempty_affineAlgebraAntiEquivalence_of_hasNonzeroAffineChart, and the bounded algebras are exactly the essential image by essImage_boundedPushforwardAlgebraFunctor_iff), and it commutes with arbitrary base change g : Y ⟶ X, naturally in the affine space
<<<<< END library documentation on tag 081V, from BoundedAffineAlgebraAntiEquivalenceProof.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 081V, from BoundedAffineAlgebraAntiEquivalenceProof.lean, module docstring (excerpt) >>>>>
/-! # Stacks 081V in its corrected form Let `X` be an algebraic space over a scheme `S` contained in a big fppf site `B`. Stacks 081V asserts that `f ↦ f_* 𝒪_Y` is an anti-equivalence between the algebraic spaces `Y` affine over `X` and the quasi-coherent sheaves of `𝒪_X`-algebras, and that it is compatible with arbitrary base change. As literally stated the anti-equivalence is refuted in this development: `AlgebraicGeometry.Space.not_nonempty_affineAlgebraAntiEquivalence_of_hasNonzeroAffineChart` shows that a quasi-coherent algebra with at least `B.cutoff` sections over some étale chart is no direct image, algebraic spaces living on a big fppf site with a cardinal cutoff while sheaves of algebras are unbounded (the same bound is implicit in the set-theoretic conventions of the Stacks project). The corrected form takes as target the quasi-coherent algebras whose sections over every étale chart are fewer than the cutoff, `AlgebraicGeometry.Space.BoundedQuasicoherentAlgebra`; every direct image of an affine morphism lies there, and `AlgebraicGeometry.Space.essImage_boundedPushforwardAlgebraFunctor_iff` shows nothing is lost. ## Main results * `AlgebraicGeometry.Space.isEquivalence_boundedPushforwardAlgebraFunctor`: the direct image `f ↦ f_* 𝒪_Y` is an anti-equivalence onto the bounded quasi-coherent algebras. * `AlgebraicGeometry.Space.isIso_affineOverBaseChangeAlgebraHom`: for `g : Y ⟶ X` and `Z` affine over `X`, the comparison `g^* (f_* 𝒪_Z) ⟶ f'_* 𝒪_{Y ×_X Z}` is an isomorphism. * `AlgebraicGeometry.Space.quasicoherentAffineOverBaseChangeNatIso`: the anti-equivalence commutes with arbitrary base change, as a natural isomorphism of functors to the quasi-coherent `𝒪_Y`-algebras. * `AlgebraicGeomet
<<<<< END library documentation on tag 081V, from BoundedAffineAlgebraAntiEquivalenceProof.lean, module docstring (excerpt) >>>>>

## Tag 09R1 (dga-remark-graded-projective-is-compact)

<<<<< BEGIN Stacks text as printed, tag 09R1 >>>>>
\begin{remark}
\label{remark-graded-projective-is-compact}
Let $(A, \text{d})$ be a differential graded algebra. Let us say a
differential graded $A$-module $M$ is {\it finite} if $M$ is generated,
as a right $A$-module, by finitely many elements. If $P$ is a
differential graded $A$-module which is finite graded projective,
then we can ask: Does $P$ give a compact object of $D(A, \text{d})$?
Presumably, this is not true in general, but we do not know a
counter example. However, if $P$ is also an object of the category
$\mathcal{D}$ of Remark \ref{remark-source-graded-projective},
then this is the case (this follows from the fact that direct sums
in $D(A, \text{d})$ are given by direct sums of modules; details omitted).
\end{remark}
<<<<< END Stacks text as printed, tag 09R1 >>>>>

<<<<< BEGIN opening of the section that contains tag 09R1 >>>>>
\section{Characterizing compact objects}
\label{section-compact}

\noindent
Compact objects of additive categories are defined in
Derived Categories, Definition \ref{derived-definition-compact-object}.
In this section we characterize compact objects of the derived
category of a differential graded algebra.
<<<<< END opening of the section that contains tag 09R1 >>>>>

<<<<< BEGIN library documentation on tag 09R1, from CompactFiniteProjective.lean, module docstring (excerpt) >>>>>
-module `P` which is finite projective as a graded `A`-module and satisfies `Hom_{K(A, d)}(P, M) = Hom_{D(A, d)}(P, M)` for every differential graded `A`-module `M`. This file proves the implication that goes from such a representative to compactness, (2) ⟹ (1), which is the content of [Stacks, Tag 09R1] and needs neither the boundedness of `A` nor the projectivity of `P`. *The disposition of the other implication.* (1) ⟹ (2), read literally, is **a mistake in the Stacks Project, pending review**: it is **contradicted by the source's own [Stacks, Tag 09R5]**, and the contradiction is machine-checked in `StacksFrontier/Examples/Algebra/CompactObjectNoFiniteProjectiveModel.lean` (`Stacks.Examples.not_forall_exists_finite_gradedProjective_of_isCompactObject`), whose witness is a compact object over a bounded algebra with no finite graded-projective representative at all. The statement the source's proof does establish is proved in `StacksFrontier/Algebra/DifferentialGraded/Module/CompactFiniteFree.lean`: `DifferentialGradedModule.exists_retract_isFiniteFreeAsGradedModule_of_isCompactObject`, where a compact object is a *direct summand* in `D(A, d)` of the image of a module which is *finite free* as a graded module and satisfies the condition of [Stacks, Tag 09R0] — unconditionally, with no boundedness hypothesis. Its converse is `DifferentialGradedModule.isCompactObject_of_retract_isFiniteFreeAsGradedModule`, which is the implication proved below with condition (2) read in that corrected form: finite freeness is used through the finiteness it implies. The tag's equivalence, with condition (2) corrected, is registered there as `DifferentialGradedModule.isCompactObject_tfae_exists_retract`; the file below proves the direction that the source states correctly, in the source's own spelling. The argument is the one indicated in the source: direct sums in `D(A, d)` are computed by direct sums of differential graded modules (Tag 09QI), the hypothesis on `P` moves the test for compactness from `D(A, d)` to `K(A, d)`, and there a morphism out of `P` is the homotopy class of a homomorphism. A homomorphism `P ⟶ ⨁ᵢ Nᵢ` carries a finite generating set of `P` into a finite subsum, hence factors through it; so it is the sum over a finite set of its coordinates, composed with the coprojections. Injectivity of the test map needs no hypothesis at all, holding for the test map of any colimit cofan. ## Main definitions * `DifferentialGradedModule.evalAtPoint`: evaluation at a point of the source, as an additive map on the homomorphisms into a fixed differential graded module. ## Main results * `DifferentialGradedModule.exists_eq_sum_comp_directSumInj_of_isFinite`: a homomorphism from a finite differential graded module into a direct sum is a finite sum of homomorphisms into the summands, composed with the coprojections. * `DifferentialGradedModule.isCompactObject_q_of_isFinite`: a finite differential graded module out of which the localization functor is bijective on morphisms represents a compact object of `D(A, d)`. * `DifferentialGradedModule.isCompactObject_of_exists_finite_projective_representative`: the implication (2) ⟹ (1) of [Stacks, Tag 09RB], as printed.
<<<<< END library documentation on tag 09R1, from CompactFiniteProjective.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09R1, from CompactFiniteProjective.lean, module docstring (excerpt) >>>>>
/-- **The implication (2) ⟹ (1) of [Stacks, Tag 09RB], as printed.** *"Let `(A, d)` be a differential graded algebra. Assume that `A^n = 0` for `|n| ≫ 0`. Let `E` be an object of `D(A, d)`. The following are equivalent: (1) `E` is a compact object, and (2) `E` can be represented by a differential graded `A`-module `P` which is finite projective as a graded `A`-module and satisfies `Hom_{K(A, d)}(P, M) = Hom_{D(A, d)}(P, M)` for every differential graded `A`-module `M`."* Condition (2) is read as the conjunction of: `P` is finite, that is finitely generated as a right `A`-module (`DifferentialGradedModule.IsFinite`, Tag 09R1); `P` is projective as a graded module (`Stacks.DifferentialGraded.DGModule.IsProjectiveAsGradedModule`, Tag 09K0); the localization functor is bijective on morphisms out of the class of `P` into the class of every differential graded module (Tag 09R0); and `E` is isomorphic in `D(A, d)` to the class of `P`. The boundedness of `A` and the graded projectivity of `P` are hypotheses of the source statement and are recorded here, but this implication uses neither: finiteness together with the comparison of morphism groups already gives compactness. The tag itself is registered on the corrected equivalence `DifferentialGradedModule.isCompactObject_tfae_exists_retract` (`StacksFrontier/Algebra/DifferentialGraded/Module/CompactFiniteFree.lean`). -/
<<<<< END library documentation on tag 09R1, from CompactFiniteProjective.lean, module docstring (excerpt) >>>>>

