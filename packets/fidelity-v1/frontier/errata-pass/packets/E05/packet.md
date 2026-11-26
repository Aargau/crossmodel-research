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

Tags in this packet, in order: 0EZY, 0F9Y, 0FHT, 0FIE, 0G8C, 0GBN, 0GEK, 0GIC, 0GV6, 0GVN

## Tag 0EZY (etale-cohomology-lemma-base-change-f-star-field)

<<<<< BEGIN Stacks text as printed, tag 0EZY >>>>>
\begin{lemma}
\label{lemma-base-change-f-star-field}
Consider the cartesian diagrams of schemes
$$
\xymatrix{
X \ar[d]_f & Y \ar[l]^h \ar[d]^e \\
S & T \ar[l]_g
}
$$
Assume that $S$ is the spectrum of a separably closed field.
Then $f^{-1}g_*\mathcal{F} = h_*e^{-1}\mathcal{F}$
for any sheaf $\mathcal{F}$ on $T_\etale$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EZY >>>>>

<<<<< BEGIN opening of the section that contains tag 0EZY >>>>>
\section{Base change for pushforward}
\label{section-base-change-f-star}

\noindent
This section is preliminary and should be skipped on a first reading.
In this section we discuss for what morphisms $f : X \to S$ we have
$f^{-1}g_* = h_*e^{-1}$ on all sheaves (of sets) for every cartesian
diagram
$$
\xymatrix{
X \ar[d]_f & Y \ar[l]^h \ar[d]^e \\
S & T \ar[l]_g
}
$$
with $g$ quasi-compact and quasi-separated.
<<<<< END opening of the section that contains tag 0EZY >>>>>

<<<<< BEGIN library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, declaration docstring (excerpt) >>>>>
/-- Let `k` be a separably closed field and consider a cartesian square of schemes ``` X <--h-- Y |f |e Spec k <--g-- T ``` with `g` quasi-compact and quasi-separated. Then the canonical base change map `f⁻¹ g_* F ⟶ h_* e⁻¹ F` is an isomorphism for every sheaf of sets `F` on the small étale site of `T`. Nothing is assumed of `X`. This is the complete statement of Stacks Tag 0EZY. The hypothesis that `g` be quasi-compact and quasi-separated is the standing convention of Section 0EZW, fixed at its start for every cartesian diagram of the section; the entry for 0EZY in `errata.md` records why this is not an erratum, and the module docstring gives a counterexample showing the hypothesis cannot be dropped. The finite-type siblings `Stacks.EtaleCohomology.isIso_smallEtaleSetBaseChange_of_isSepClosed_locallyOfFiniteType` and `Stacks.EtaleCohomology.isIso_smallEtaleSetBaseChange_of_isSepClosed` treat `X` locally of finite type, where no hypothesis on `g` is needed. -/
<<<<< END library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, declaration docstring (excerpt) >>>>>
f `g`, so this is Tag 03Q9 for sheaves of sets in degree zero (`Stacks.EtaleCohomology.isIso_Γ_map_smallEtaleSetBaseChange_strictHenselization`); * the outer rectangle: `Z ⟶ Spec k` is flat (the base is a field), quasi-compact (both are affine), and geometrically connected, because `Z` is the spectrum of a local ring, hence connected, and over a separably closed field connected implies geometrically connected (Tag 0363). So Tag 0A3H applies to `Z ⟶ Spec k` and to its base change `W ⟶ T`, which is the first paragraph of the proof of Tag 0EZX at the final object of `Z_étale` (`Stacks.EtaleCohomology.local_baseChange_compatible`). Hence the third, `Γ(Z, ι⁻¹ β)`, is bijective too. ## Relation to the source's proof The source reduces to `X` affine (Tag 0EZR), writes `X` as a cofiltered limit of affine schemes of finite type over `Spec k`, passes to the limit by Tag 0EZT and concludes by Tag 0EZX. The limit passage is carried out here once and for all at the strict henselization: the limit argument is the one inside Tag 03Q9 for sheaves of sets, and Tag 0EZX is applied to the local scheme `Spec(O^{sh}_{X,x̄})` directly, where its covering condition is trivial. This is the argument of Tag 0F00, specialized to `S = Spec k`. ## The hypothesis on `g` Section 0EZW of the source, which contains Tag 0EZY, fixes at its start the convention that the cartesian squares considered have `g` quasi-compact and quasi-separated, and Tag 0EZT, through which the source's proof passes, assumes it. It cannot be dropped. Let `T = ∐_{n ∈ ℕ} Spec k`, so that `g` is not quasi-compact, let `X = Spec(∏_{n ∈ ℕ} k)`, whose underlying space is the Stone-Čech compactification `βℕ`, let `F` be the constant sheaf `{0, 1}` on `T`, and let `x` be a free ultrafilter on `ℕ`. Then `Y = ∐_n X`, and the sections of `h_* e⁻¹ F` over an étale `U ⟶ X` are the sequences of locally constant functions `U → {0, 1}`, while the stalk of `f⁻¹ g_* F` at `x` is `F(T) = {0, 1}^ℕ`, mapping to the germs of constant sequences. Let `s_n` be the indicator of the closure in `βℕ` of `{m : the n-th binary digit of m is 1}`. If the germ of `(s_n)` at `x` were that of a constant sequence, then on some étale neighbourhood `U` of `x` every `s_n` would be constant; the image of `U` is open and contains a clopen neighbourhood of `x`, on which every `s_n` would then be constant, and such a neighbourhood meets `ℕ` in an infinite set (the ultrafilter is free) whose members would share all their binary digits. So the base change map is not surjective on stalks at `x`. ## Main results * `Stacks.EtaleCohomology.isIso_smallEtaleSetBaseChange_of_isSepClosed_of_quasiCompact`: for a cartesian square over `Spec k`, `k` separably closed, with `g` quasi-compact and quasi-separated, the base change map `f⁻¹ g_* F ⟶ h_* e⁻¹ F` is an isomorphism for every sheaf of sets `F` on the small étale site of `T`. ## Implementation notes The pasting is done once, in general, by `isIso_map_inverseImage_smallEtaleSetBaseChange_of_cube`, whose corners are all variables, and only then instantiated at the strict henselization. The sheaf `G = e⁻¹F` on `Y` is an explicit argument of that lemma, tied to `F` by an equation the caller closes by `rfl
<<<<< END library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, declaration docstring (excerpt) >>>>>

## Tag 0F9Y (flat-lemma-complex-and-divisor-derived)

<<<<< BEGIN Stacks text as printed, tag 0F9Y >>>>>
\begin{lemma}
\label{lemma-complex-and-divisor-derived}
Let $X$ be a scheme and let $D \subset X$ be an effective Cartier divisor. Let
$M \in D(\mathcal{O}_X)$ be a perfect object. Let $W \subset X$ be the maximal
open over which the cohomology sheaves $H^i(M)$ are locally free.
There exists a proper morphism $b : X' \longrightarrow X$
and an object $Q$ in $D(\mathcal{O}_{X'})$ with the following properties
\begin{enumerate}
\item $b : X' \to X$ is an isomorphism over $X \setminus D$,
\item $b : X' \to X$ is an isomorphism over $W$,
\item $D' = b^{-1}D$ is an effective Cartier divisor,
\item $Q = L\eta_{\mathcal{I}'}Lb^*M$ where $\mathcal{I}'$
is the ideal sheaf of $D'$,
\item $Q$ is a perfect object of $D(\mathcal{O}_{X'})$,
\item there exists a closed immersion $i : T \to D'$ of finite presentation
such that
\begin{enumerate}
\item $D' \cap b^{-1}(W) \subset T$ scheme theoretically,
\item $Li^*Q$ has finite locally free cohomology sheaves,
\item for $t \in T$ with image $w \in W$ the rank
of $H^i(Li^*Q)_t$ over $\mathcal{O}_{T, t}$ is equal to the
rank of $H^i(M)_x$ over $\mathcal{O}_{X, x}$,
\end{enumerate}
\item for any affine chart $(U, A, f, M^\bullet)$ for $(X, D, M)$
the restriction of $b$ to $U$ is the blowing up of $U = \Spec(A)$
in the ideal $I = \prod I_i(M^\bullet, f)$, and
\item for any affine chart $(V, B, g, N^\bullet)$ for $(X', D', Lb^*N)$
such that $I_i(N^\bullet, g)$ is principal, we have
\begin{enumerate}
\item $Q|_V$ corresponds to $\eta_gN^\bullet$,
\item $T \subset V \cap D'$ corresponds to the ideal
$J(N^\bullet, g) = \sum J_i(N^\bullet, g) \subset B/gB$
studied in
More on Algebra, Lemma \ref{more-algebra-lemma-eta-vanishing-beta-plus}.
\end{enumerate}
\item If $M$ can be represented by a locally bounded complex
of finite locally free $\mathcal{O}_X$-modules, then $Q$ can
be represented by a bounded complex of finite locally free
$\mathcal{O}_{X'}$-modules.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0F9Y >>>>>

<<<<< BEGIN opening of the section that contains tag 0F9Y >>>>>
\section{Blowing up complexes, II}
\label{section-blowup-complexes-II}

\noindent
The material in this section will be used to construct a version of
Macpherson's graph construction in Section \ref{section-blowup-complexes-III}.
 
<<<<< END opening of the section that contains tag 0F9Y >>>>>

<<<<< BEGIN library documentation on tag 0F9Y, from GoodBlowupModification.lean, module docstring (excerpt) >>>>>
/-! # Stacks tag 0F9Y: the modification attached to a perfect complex and a divisor Let `X` be a scheme, `D ⊂ X` an effective Cartier divisor and `M` a perfect object of `D(𝒪_X)`, and let `W ⊂ X` be the maximal open over which the cohomology sheaves of `M` are locally free. Stacks tag 0F9Y collects the properties of the morphism `b : X' ⟶ X` of tag 0GTY and of `Q = Lη_{ℐ'}Lb^*M`, where `ℐ'` is the ideal sheaf of `D' = b⁻¹D`. ## Main results * `AlgebraicGeometry.ComplexAndDivisorSituation.isProper_goodBlowupToBase`: `b` is proper. * `AlgebraicGeometry.ComplexAndDivisorSituation.goodBlowupToBase_modification`: **Stacks tag 0F9Y**, every clause, for `b = goodBlowupToBase` and `Q` its décalage. ## Implementation notes The closed subscheme `T ⊂ D'` of clause (6) is the one glued from the total obstruction ideals of tag 0F81 on the good charts of `(X', D', Lb^*M)`, `AlgebraicGeometry.ComplexAndDivisorSituation.goodChartSubscheme`; clause (8b) is its defining property. The ranks in clause (6c) are those of the stalks, which are free. Clause (9) as printed asks for a *bounded* complex representing `Q`; that is false, and the statement here has *locally bounded*, which is what tag 0GU0 (cited in the proof) gives. For `X = ⨆ₙ 𝔸¹`, `D` the origin of each copy and `M = 𝒪[n]` on the `n`-th copy, `W = X`, so `b` is an isomorphism and `Q ≅ M` (here `η_t 𝒪[n] = t⁻ⁿ𝒪[n]`), whose cohomology is nonzero in infinitely many degrees, so no bounded complex represents it. The partial statements in `ModificationProperties.lean` and `ModificationPropertiesOfRep.lean` (clauses (1), (5) and (9) for an arbitrary `b` with the properties of tag 0GTY) are no longer registered under tag 0F9Y; this declaration and `AlgebraicGeometry.ComplexAndDivisorSituation.exists_isProper_modification` carry the tag. The erratum for clause (9) is recorded in `errata.md` (entry 0F9Y, last sentence, 2026-10-27). ## References * [Stacks Project, Tag 0F9Y](https://stacks.math.columbia.edu/tag/0F9Y) * [Stacks Project, Tag 0GTY](https://stacks.math.columbia.edu/tag/0GTY) * [Stacks Project, Tag 0GU0](https://stacks.math.columbia.edu/tag/0GU0) -/
<<<<< END library documentation on tag 0F9Y, from GoodBlowupModification.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0F9Y, from ModificationCollected.lean, module docstring (excerpt) >>>>>
 Lb^*M)` whose determinantal ideals `I_i(N^•, g)` are principal, `Q|_V` is the complex associated with `η_g N^•` and `T ∩ V` is cut out in `D' ∩ V` by the total obstruction ideal `J(N^•, g)`, and 9. if `M` is represented by a locally bounded complex of finite locally free `𝒪_X`-modules, then so is `Q` by such a complex of `𝒪_{X'}`-modules. The morphism is that of Stacks tag 0GTY and `Q` is the object of tag 0F8U; the statement collects what the tags of Section 0F8R prove about them. ## Main results * `AlgebraicGeometry.ComplexAndDivisorSituation.exists_isProper_modification`: **Stacks tag 0F9Y.** ## Implementation notes The scheme, the divisor and the perfect object are the data of `AlgebraicGeometry.ComplexAndDivisorSituation`, which carries no other hypothesis; the open `W` is `AlgebraicGeometry.ComplexAndDivisorSituation.locallyFreeLocus`. "Isomorphism over an open `V`" is invertibility of `b.resLE V (b ⁻¹ᵁ V) le_rfl`. Clause (3) is the existential witness `hD'`, which the definition of `Q` in clause (4) consumes. The closed subscheme `T` of clause (6) is an ideal sheaf on `D'`, its closed immersion being `T.subschemeι`, and `Li^*Q` is the derived pullback of `Q` along `T ⟶ D' ⟶ X'`; the rank at a point is `AlgebraicGeometry.Scheme.Modules.fiberRank`. Clause (8) is quantified over the affine charts of the pulled-back triple `(X', D', Lb^*M)`, which is what the source's `(X', D', Lb^*N)` means. Clause (9) of the source asks for a *bounded* complex representing `Q`. That is not true as written: on a disjoint union `X = ⨆ₙ Xₙ` of nonempty affine schemes with `D = ∅` and `M|_{Xₙ} = 𝒪_{Xₙ}[n]`, the morphism `b` is an isomorphism and `Q = M` has nonzero cohomology in every degree, so no bounded complex represents it. The statement here asks for a *locally bounded* complex, which is what Stacks tag 0GU0, the result the source collects for this clause, asserts. The partial statements in `ModificationProperties.lean` and `ModificationPropertiesOfRep.lean` are no longer registered under tag 0F9Y. The erratum for clause (9) is recorded in `errata.md` (entry 0F9Y, last sentence, 2026-10-27). ## References * [Stacks Project, Tag 0F9Y](https://stacks.math.columbia.edu/tag/0F9Y) * [Stacks Project, Tag 0GTY](https://stacks.math.columbia.edu/tag/0GTY) * [Stacks Project, Tag 0F8U](https://stacks.math.columbia.edu/tag/0F8U) * [Stacks Project, Tag 0F8W](https://stacks.math.columbia.edu/tag/0F8W) * [Stacks Project, Tag 0F8X](https://stacks.math.columbia.edu/tag/0F8X) * [Stacks Project, Tag 0GTV](https://stacks.math.columbia.edu/tag/0GTV) * [Stacks Project, Tag 0GTZ](https://stacks.math.columbia.edu/tag/0GTZ) * [Stacks Project, Tag 0GU0](https://stacks.math.columbia.edu/tag/0GU0) -/
<<<<< END library documentation on tag 0F9Y, from ModificationCollected.lean, module docstring (excerpt) >>>>>

## Tag 0FHT (weil-lemma-algebra-relations)

<<<<< BEGIN Stacks text as printed, tag 0FHT >>>>>
\begin{lemma}
\label{lemma-algebra-relations}
Let $F$ be a field of characteristic $0$.
Let $F'$ and $F_i$, $i = 1, \ldots, r$
be finite separable $F$-algebras. Let $A$ be a finite $F$-algebra.
Let $\sigma, \sigma' : A \to F'$ and $\sigma_i : A \to F_i$
be $F$-algebra maps. Assume $\sigma$ and $\sigma'$ surjective.
If there is a relation
$$
\text{Tr}_{F'/F} \circ \sigma - \text{Tr}_{F'/F} \circ \sigma' =
n(\sum m_i \text{Tr}_{F_i/F} \circ \sigma_i)
$$
where $n > 1$ and $m_i$ are integers, then $\sigma = \sigma'$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FHT >>>>>

<<<<< BEGIN opening of the section that contains tag 0FHT >>>>>
\section{Further properties}
\label{section-further}

\noindent
In this section we prove a few more results one obtains if
given data (D0), (D1), (D2), and (D3) satisfying (A), (B), and (C) as in
Section \ref{section-axioms}.
<<<<< END opening of the section that contains tag 0FHT >>>>>

<<<<< BEGIN library documentation on tag 0FHT, from Basic.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0FHT**, in the corrected form recorded as a Stacks erratum. Over a field `F` of characteristic zero, let `σ, σ' : A → F'` be surjections from a finite `F`-algebra onto a finite separable `F`-algebra, and let `σ i : A → F i` be `F`-algebra maps to finite separable `F`-algebras. If ``` Tr_{F'/F} ∘ σ - Tr_{F'/F} ∘ σ' = n (∑ m i * Tr_{F i/F} ∘ σ i) ``` with `n > 1` and the `m i` integers, then `σ' = θ ∘ σ` for an `F`-algebra automorphism `θ` of `F'`; equivalently `Tr_{F'/F} ∘ σ = Tr_{F'/F} ∘ σ'` and `ker σ = ker σ'`. As printed, the tag concludes `σ = σ'`. That conclusion is refuted by `Stacks.WeilCohomology.not_traceRelationStatement`, which takes `F = ℝ`, `F' = A = ℂ`, `σ = id` and `σ' = ` complex conjugation. An automorphism of `F'` is invisible to the trace relation, and the displayed conclusion is exactly what the relation does see. -/
<<<<< END library documentation on tag 0FHT, from Basic.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FHT, from Basic.lean, declaration docstring (excerpt) >>>>>
 the two sides coefficientwise. Surjectivity makes every coefficient of the two trace maps `0` or `1`, and two such coefficients congruent modulo an integer greater than one are equal; the two maps therefore meet the same characters of the source, so they have the same kernel, and the first isomorphism theorem turns that into the automorphism. A common section then forces the automorphism to be the identity. ## Main results * `AlgHom.exists_algEquiv_comp_eq_of_trace_sub_trace_eq_zsmul` produces the automorphism `θ` of the target with `σ' = θ ∘ σ`, together with the equality of the two trace maps and of the two kernels. * `AlgHom.trace_comp_eq_trace_comp_of_trace_sub_trace_eq_zsmul` records the equality of the two trace maps on its own. * `AlgHom.eq_of_trace_sub_trace_eq_zsmul` proves that the two algebra homomorphisms are equal when they have a common section. ## Implementation notes The relation in the source is expressed directly as an equality of linear maps. The algebras indexed there by the integers from `1` to `r` are indexed here by `Fin r`. Tag 0FHT states the equality of the two algebra homomorphisms from surjectivity alone. That statement is false, and `Stacks.WeilCohomology.not_traceRelationStatement`, in `StacksFrontier.AlgebraicGeometry.WeilCohomology.FurtherProperties.TraceRelationCounterexample`, refutes it: the identity and complex conjugation are distinct surjective `ℝ`-algebra maps `ℂ → ℂ` with equal trace maps. The corrected statement, recorded as a Stacks erratum, replaces the conclusion by the automorphism relation; that is the registered statement here. The version with a common section is what the chapter has available at the one place it uses Tag 0FHT, namely Tag 0FHU. ## References * [Stacks Project, Tag 0FHT](https://stacks.math.columbia.edu/tag/0FHT) -/
<<<<< END library documentation on tag 0FHT, from Basic.lean, declaration docstring (excerpt) >>>>>

## Tag 0FIE (weil-lemma-chern-classes)

<<<<< BEGIN Stacks text as printed, tag 0FIE >>>>>
\begin{lemma}
\label{lemma-chern-classes}
Assume given (D0), (D1), and (D2') satisfying axioms (A1), (A2), (A3), and (A4).
There is a unique rule which assigns to every smooth projective $X$ over $k$
a ring homomorphism
$$
ch^H :
K_0(\textit{Vect}(X))
\longrightarrow
\prod\nolimits_{i \geq 0} H^{2i}(X)(i)
$$
compatible with pullbacks such that
$ch^H(\mathcal{L}) = \exp(c_1^H(\mathcal{L}))$
for any invertible $\mathcal{O}_X$-module $\mathcal{L}$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FIE >>>>>

<<<<< BEGIN opening of the section that contains tag 0FIE >>>>>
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
<<<<< END opening of the section that contains tag 0FIE >>>>>

<<<<< BEGIN library documentation on tag 0FIE, from WeilChernCharacter.lean, module docstring (excerpt) >>>>>
/-! # The cohomological Chern character of a Weil cohomology theory Tag 0FIE of the Stacks Project: given data (D0), (D1), (D2') satisfying axioms (A1), (A2), (A3) and (A4), there is a unique rule which assigns to every smooth projective `X` over `k` a ring homomorphism `ch^H : K₀(Vect(X)) ⟶ ∏_{i ≥ 0} H^{2i}(X)(i)` compatible with pullbacks such that `ch^H(ℒ) = exp(c₁^H(ℒ))` for every invertible `𝒪_X`-module `ℒ`. ## The proof The source's proof applies Proposition 45.12.4 (Tag 0FI9) to the category of smooth projective schemes over `k`, the functor `A : X ↦ ⨁_{i ≥ 0} H^{2i}(X)(i)` and `c₁^H`. This file checks the standing assumptions of Section 45.12 for these data: * the category has the closure properties (1), (2), (3)(a)–(c): `Stacks.WeilCohomology.SmoothProjectiveScheme`; * condition (2) is axiom (A1), condition (3) is axiom (A2), condition (5) is axiom (A4) applied to the divisor `𝐏(𝓕) ⊂ 𝐏(ℰ)`, and condition (4) comes from axiom (A3): `Stacks.WeilCohomology.FirstChernClassData.toChernSetup` and the theorems below. **A gap in the source's proof.** Condition (4) asks the projective bundle formula to be *bijective* on `A`. In this chapter graded commutative algebras are graded by `𝐙`, and nothing in (D0)–(D2') or (A1)–(A4) makes `H^*` vanish in negative degrees. When it does not, (A3) gives injectivity of the formula on `A` but not surjectivity: for `t ∈ H^{-2}(X)(-1)` the class `c₁^H(𝒪_P(1)) ∪ p^*t` lies in `A^0(P)` but not in the image of `A(X)^{r+1}`. An example satisfying every one of (D0)–(D2') and (A1)–(A4) is `H^* ⊗_F F[t, t⁻¹]` with `t` of degree `-2`, for any cohomology theory `H^*` satisfying them. So Tag 0FI9 does not apply verbatim. What the construction of Chern classes and of the Chern character uses of condition (4) is injectivity and the resolution of `c₁^A(𝒪_P(1))^{r+1}`, whose coefficients sit in the positive degrees `2(r + 1 - i)`; both follow from (A3). The proof therefore runs through the standing situation in that weak form, `Stacks.WeilCohomology.Weak.ChernSetup`, and the statement is the source's. ## Main results * `Stacks.WeilCohomology.FirstChernClassData.existsUnique_cohomologicalChernCharacter`: **Tag 0FIE.** ## References * [Stacks Project, Tag 0FIE](https://stacks.math.columbia.edu/tag/0FIE) * [Stacks Project, Tag 0FI4](https://stacks.math.columbia.edu/tag/0FI4) * [Stacks Project, Tag 0FI9](https://stacks.math.columbia.edu/tag/0FI9) -/
<<<<< END library documentation on tag 0FIE, from WeilChernCharacter.lean, module docstring (excerpt) >>>>>

## Tag 0G8C (derham-lemma-gysin-projection-global)

<<<<< BEGIN Stacks text as printed, tag 0G8C >>>>>
\begin{lemma}
\label{lemma-gysin-projection-global}
Let $X \to S$, $i : Z \to X$, and $c \geq 0$ be as in
Lemma \ref{lemma-gysin-global}. Assume $X \to S$ smooth and
$Z \to X$ Koszul regular. Given $\alpha \in H^q(X, \Omega^p_{X/S})$ we have
$\gamma^{p, q}(\alpha|_Z) = \alpha \cup \gamma^{0, 0}(1)$ in
$H^{q + c}(X, \Omega^{p + c}_{X/S})$ with $\gamma^{a, b}$ as in
Remark \ref{remark-how-to-use}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0G8C >>>>>

<<<<< BEGIN opening of the section that contains tag 0G8C >>>>>
\section{Gysin maps for closed immersions}
\label{section-gysin}

\noindent
In this section we define the Gysin map for closed immersions.
<<<<< END opening of the section that contains tag 0G8C >>>>>

<<<<< BEGIN library documentation on tag 0G8C, from GysinProjectionFormula.lean, declaration docstring (excerpt) >>>>>
/-- **The Gysin map and the cup product** [Stacks, Tag 0G8C]. Let `π : X ⟶ S` be smooth and `i : Z ⟶ X` a Koszul regular closed immersion of finite presentation whose conormal sheaf is locally free of rank `c` (`hE`). For `α ∈ H^q(X, Ω^p_{X/S})`, `γ^{p,q}(α|_Z) = (-1)^{qc} α ∪ γ^{0,0}(1)` in `H^{q+c}(X, Ω^{p+c}_{X/S})`. Here `α|_Z` is `hodgeRestriction i π p q α`, `γ^{a,b}` is the Gysin map `gysinHodgeFormsMapOfConormalRank` of Tag 0G8A, whose vanishing hypothesis is proved from the smoothness of `π` and the Koszul regularity of `i` (`supportVanishing_relativeDifferentialForms`, Tag 0G7P), `1 ∈ H^0(Z, Ω^0_{Z/S})` is `oneFormCohomologyClass`, and `∪` is the cup product `hodgeCupStructureSheaf` of Cohomology, Section 0FKU. The cup product is stated on the modules `H^m(RΓ(X, -))`, so both sides are read through the bridge `hgroupModuleShiftIso`, an isomorphism. This is the corrected form of the source's statement. The source prints `γ^{p,q}(α|_Z) = α ∪ γ^{0,0}(1)` without the sign, which fails in general when `qc` is odd (see `errata.md`). With the source's own sign-free identifications of Remark 0G8A, the shift of the second factor of the cup product by `-c` carries the sign `(-1)^{qc}` of More on Algebra, Tag 0FNH. This is the step the source's proof (item (2)) passes over. In the proof the sign appears at `Stacks.Cohomology.DerivedGlobalCupProduct.totalCupPairing_shift₂`. -/
<<<<< END library documentation on tag 0G8C, from GysinProjectionFormula.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0G8C, from GysinProjectionFormula.lean, declaration docstring (excerpt) >>>>>
/-! # The Gysin map and the cup product: [Stacks, Tag 0G8C] Let `π : X ⟶ S` be smooth and `i : Z ⟶ X` a Koszul regular closed immersion of finite presentation whose conormal sheaf is locally free of rank `c`. For `α ∈ H^q(X, Ω^p_{X/S})`, `γ^{p,q}(α|_Z) = (-1)^{qc} α ∪ γ^{0,0}(1)` in `H^{q+c}(X, Ω^{p+c}_{X/S})` (`gysinHodgeFormsMapOfConormalRank_hodgeRestriction`), where `γ^{a,b}` is the Gysin map of Tag 0G8A and `∪` is the cup product of Cohomology, Section 0FKU, along the wedge product of forms. The proof is the source's: `γ^{p,q}(α|_Z)` is the class of `α` multiplied by `γ^0(1)` along the pairing of Tag 0G88, pushed through the Gysin edge morphism (`gysinHodgeFormsMap_hodgeRestriction`), `γ^{0,0}(1)` is the class of `γ^0(1)` pushed through the same edge (`gysinHodgeFormsMap_one`), and Cohomology, Tags 0G77 and 0G76 identify the first with the cup product of `α` with the second (`cup_of_edgeTensorMatching`, along the edge matching `edgeTensorMatching_conormalWedge`). The source states the formula without the sign, and as printed it fails in general when `qc` is odd (see `errata.md`). Remark 0G8A identifies `H^q(Z, ℋ^c_Z(-))` with `H^{q+c}(Z, Rℋ_Z(-))` without a sign, as the bridge `hgroupModuleShiftIso` here does. Item (2) of the source's proof matches the cup product of `i⁻¹α ∈ H^q` with `γ^0(1)` in degree `0` against the cup product of `α` with `γ^0(1)` read in degree `c`. These differ by the sign of More on Algebra, Tag 0FNH: the isomorphism `Tot(A ⊗ B)[-c] ≅ Tot(A ⊗ B[-c])` is `(-1)^{qc}` on `A^q ⊗ B^•`. In this library the sign appears at `Stacks.Cohomology.DerivedGlobalCupProduct.totalCupPairing_shift₂`, which is that convention of 0FNH. The statement proved here is the corrected one. -/
<<<<< END library documentation on tag 0G8C, from GysinProjectionFormula.lean, declaration docstring (excerpt) >>>>>

## Tag 0GBN (formal-spaces-remark-permanence-variant-adic-star)

<<<<< BEGIN Stacks text as printed, tag 0GBN >>>>>
\begin{remark}[Variant for adic-star]
\label{remark-permanence-variant-adic-star}
Let $P$ be a local property of morphisms of $\textit{WAdm}^{adic*}$, see
Remark \ref{remark-variant-adic-star}. We say $P$ {\it has the cancellation
property} if given $B \to A$ and $C \to B$ in $\textit{WAdm}^{adic*}$
we have $P(C \to A) \wedge P(C \to B) \Rightarrow P(B \to A)$.
In exactly the same way we obtain a variant of
Lemma \ref{lemma-composition-property-morphisms}
for morphisms between locally adic* formal algebraic spaces over $S$.
\end{remark}
<<<<< END Stacks text as printed, tag 0GBN >>>>>

<<<<< BEGIN opening of the section that contains tag 0GBN >>>>>
\section{Morphisms and continuous ring maps}
\label{section-morphisms-rings}

\noindent
In this section we denote $\textit{WAdm}$ the category of
weakly admissible topological rings and continuous ring homomorphisms.
We define full subcategories
$$
\textit{WAdm} \supset
\textit{WAdm}^{count} \supset
\textit{WAdm}^{cic} \supset
\textit{WAdm}^{weakly\ adic} \supset
\textit{WAdm}^{adic*} \supset
\textit{WAdm}^{Noeth}
$$
whose objects are
\begin{enumerate}
\item $\textit{WAdm}^{count}$: those weakly admissible topological rings
$A$ which have a countable fundamental system of open ideals,
\item $\textit{WAdm}^{cic}$: the admissible topological rings
$A$ which have a countable fundamental system of open ideals,
\item $\textit{WAdm}^{weakly\ adic}$: the weakly adic topological rings
(Section \ref{section-weakly-adic}),
\item $\textit{WAdm}^{adic*}$: the adic topological rings which have
a finitely generated ideal of definition, and
\item $\textit{WAdm}^{Noeth}$: the adic topological rings which
are Noetherian.
\end{enumerate}
Clearly, the formal spectra of these types of rings are the basic
building blocks of
locally countably indexed,
locally countably indexed and classical,
locally weakly adic,
locally adic*, and
locally Noetherian formal algebraic spaces.

\medskip\noindent
We briefly review the relationship between morphisms of
countably indexed, affine formal algebraic spaces and
morphisms of $\textit{WAdm}^{count}$.
Let $S$ be a scheme. Let $X$ and $Y$ be countably indexed,
affine formal algebraic spaces. Write $X = \text{Spf}(A)$
and $Y = \text{Spf}(B)$ topological $S$-algebras
$A$ and $B$ in $\textit{WAdm}^{count}$, see
Lemma \ref{lemma-countably-indexed}.
By Lemma \ref{lemma-morphism-between-formal-spectra}
there is a 1-to-1 correspondence between morphisms
$f : X \to Y$ and continuous maps
$$
\varphi : B \longrightarrow A
$$
of topological $S$-algebras. The relationship is given by
$f \mapsto f^\sharp$ and $\varphi \mapsto \text{Spf}(\varphi)$.

\medskip\noinden
<<<<< END opening of the section that contains tag 0GBN >>>>>

<<<<< BEGIN library documentation on tag 0GBN, from AdicStarCancellationVariant.lean, module docstring (excerpt) >>>>>
/-! # Cancellation of a local property of morphisms of locally adic\* formal algebraic spaces Let `S` be a scheme contained in a big fppf site `B`. **Remark 87.21.17 (Stacks 0GBN)** defines what it means for a local property `P` of morphisms of `WAdm^{adic*}` (Remark 0ANH) to have the *cancellation property* — for arrows `B → A` and `C → B` of `WAdm^{adic*}`, `P(C → A) ∧ P(C → B) ⟹ P(B → A)`, which is `TopologicalRing.HasAdicStarCancellationProperty` — and asserts that in exactly the same way one obtains the variant for morphisms between locally adic\* formal algebraic spaces over `S`. The statement so obtained is the one of Lemma 0GBM (the cancellation lemma, whose proof is the covering argument of Lemma 0GBI): if `f : X ⟶ Y` and `g : Y ⟶ Z` are morphisms of locally adic\* formal algebraic spaces such that `g ∘ f` and `g` satisfy the equivalent conditions of Stacks 0ANG (in its adic\* variant, the second half of Stacks 0ANH), then so does `f`. This file states and proves that variant. The remark as printed says "a variant of Lemma 0GBI"; 0GBI is the composition lemma, whose adic\* variant is Remark 0GBJ, and the lemma about the cancellation property is 0GBM. The slip is an erratum to the Stacks Project. ## Main results * `AlgebraicGeometry.FormalSpace.hasPropertyOnEveryAffineEtaleDiagram_of_comp_of_isLocallyAdicStar` — **Stacks 0GBN**, the second half. ## Implementation notes The proof is the source's. The covering of Stacks 0GBM, `AlgebraicGeometry.FormalSpace.hasPropertyAfterSourceCover_of_comp_of_atlas`, is built for an arbitrary class of rings and atlas property; here it is instantiated at the class `WAdm^{adic*}` (`TopologicalRing.IsAdicStar`) and at adic\* atlases. Its charts stay adic\* along representable étale maps by clause (4) of Stacks 0AKQ and are presented by rings of `WAdm^{adic*}` (`AlgebraicGeometry.FormalSpace.exists_spfPresentation_of_isAdicStar`), so the cancellation property applies on each `Uᵢ ⟶ Vᵢ ⟶ Wᵢ` through Stacks 0AN0. That gives condition (3) of Stacks 0ANG for `f`; conditions (1) and (2) follow from the variant of Stacks 0ANG for locally adic\* formal algebraic spaces, `AlgebraicGeometry.FormalSpace.hasProperty_tfae_isAdicStar`. Situation 0CBA, whose axioms Remark 0ANH reads at `WAdm^{adic*}`, opens with "let `P` be a property of morphisms of `WAdm^{count}`, invariant under isomorphism of source and target in this category"; a local property is such a property satisfying the three axioms. Read at `WAdm^{adic*}`, that whole notion is `TopologicalRing.PropertyIsLocal' P TopologicalRing.IsAdicStar`: its field `isomorphismInvariant` is the opening clause, and its other three fields are the axioms, so that forgetting the first field gives
<<<<< END library documentation on tag 0GBN, from AdicStarCancellationVariant.lean, module docstring (excerpt) >>>>>

## Tag 0GEK (perfect-lemma-orthogonal-koszul-second-variant)

<<<<< BEGIN Stacks text as printed, tag 0GEK >>>>>
\begin{lemma}
\label{lemma-orthogonal-koszul-second-variant}
In Situation \ref{situation-complex} denote $j : U \to X$ the open
immersion and let $K$ be the perfect object of $D(\mathcal{O}_X)$
corresponding to the Koszul complex on $f_1, \ldots, f_r$ over $A$.
Let $E \in D_\QCoh(\mathcal{O}_X)$ and $a \in \mathbf{Z}$. Consider
the following conditions
\begin{enumerate}
\item The canonical map $\tau_{\leq a}E \to \tau_{\leq a} Rj_*(E|_U)$
is an isomorphism, and
\item $\Hom_{D(\mathcal{O}_X)}(K[-n], E) = 0$ for all $n \leq a$.
\end{enumerate}
Then (2) implies (1) and (1) implies (2) with $a$ replaced by $a - 1$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GEK >>>>>

<<<<< BEGIN opening of the section that contains tag 0GEK >>>>>
\section{Detecting Boundedness}
\label{section-detecting-boundedness}

\noindent
In this section, we show that compact generators of $D_\QCoh$ of a
quasi-compact, quasi-separated scheme, as constructed in
Section \ref{section-generating}, have a special property.
We recommend reading that section first as it is very similar to this one.
<<<<< END opening of the section that contains tag 0GEK >>>>>

<<<<< BEGIN library documentation on tag 0GEK, from KoszulTruncatedOrthogonality.lean, module docstring (excerpt) >>>>>
/-! # Truncated orthogonality to an object killed by the left adjoint Let `L ⊣ R` be an adjunction between the derived categories of two abelian categories, with `L` triangulated, and let `K` be an object of the source killed by `L`. For an integer `a` and an object `E` of the source consider the two conditions 1. the truncation `τ_{≤a}(E ⟶ R (L E))` of the unit is invertible, and 2. every morphism `K⟦-n⟧ ⟶ E` vanishes for every `n ≤ a`. If `K` is concentrated in degrees `≤ 0`, then (1) at `a` implies (2) at `a`. If every object `M` killed by `L` with no morphism from `K⟦-n⟧` for `n ≤ a` has vanishing homology in degrees `≤ a`, then (2) at `a + 1` implies (1) at `a`. For `j : U ⟶ X = Spec A` the inclusion of `U = ⋃ᵢ D(fᵢ)`, `L = j^*`, `R = Rj_*` and `K` the sheafified Koszul complex of `f₁, …, f_r`, this gives [Stacks, Tag 0GEK] for `E ∈ D_QCoh(𝒪_X)`, corrected per `errata.md`: (1) at `a` implies (2) at `a`, and (2) at `a + 1` implies (1) at `a`. The published "(2) implies (1)" at the same index `a` is false (`Stacks.Koszul.Errata.erratum_0GEK`); the published "(1) implies (2) with `a` replaced by `a - 1`" follows from (1) at `a` implies (2) at `a`. Both indices are sharp. Take `A = k[x]`, `f = (x)`, so that `U = D(x)` and `K = (A --x--> A)` is concentrated in degrees `-1, 0`. * For `E = 𝒪_X` the Hom-complex `Hom^•(K, A)` is `A --x--> A` in degrees `0, 1`, so its cohomology is `0` in degree `0` and `A/x` in degree `1`. Its terms are free, and `X` is affine, so these are the Hom-groups of `D(𝒪_X)`: every morphism `K⟦m⟧ ⟶ 𝒪_X` with `m ≥ 0` vanishes, and (2) holds at `a = 0`. But `Rj_*(𝒪_U) = A[1/x]` in degree `0` and `A ⟶ A[1/x]` is not invertible, so (1) fails at `a = 0`. Hence (2) at `a` does **not** imply (1) at `a`. * For `E` the structure sheaf of the origin one has `E|_U = 0`, so (1) holds at `a = -1`; but `K ⟶ E` is the nonzero map onto `H^0(K) = A/x = E`, so (2) fails at `a = 0`. Hence (1) at `a` does **not** imply (2) at `a + 1`. ## Main results * `Stacks.DerivedTruncation.subsingleton_hom_shift_one_of_subsingleton_hom`: shifting the target of a Hom-group by one is shifting its source by minus one. * `Stacks.DerivedTruncation.subsingleton_hom_shift_of_isIso_truncLE_map_unit`: (1) at `a` implies (2) at `a`, for an abstract adjunction. * `Stacks.DerivedTruncation.subsingleton_hom_shift_obj₃_of_subsingleton_hom_shift`: the cone of the unit is orthogonal to `K⟦-n⟧` for `n ≤ a` when `E` is orthogonal to it for `n ≤ a + 1`. * `Stacks.DerivedTruncation.isIso_truncLE_map_unit_of_subsingleton_hom_shift`: (2) at `a + 1` implies (1) at `
<<<<< END library documentation on tag 0GEK, from KoszulTruncatedOrthogonality.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GEK, from KoszulTruncatedOrthogonality.lean, module docstring (excerpt) >>>>>
/-- Let `f₁, …, f_r ∈ A`, let `U = ⋃ᵢ D(f_i) ⊆ X = Spec A`, let `j : U ⟶ X` be the inclusion, let `K` be the sheafified Koszul complex of the sequence, let `E` be an object of `D_QCoh(𝒪_X)` and let `a ∈ ℤ`. Write (1) at `a` for "the canonical map `τ_{≤a}E ⟶ τ_{≤a}Rj_*(E|_U)` is an isomorphism" and (2) at `a` for "every morphism `K⟦-n⟧ ⟶ E` with `n ≤ a` vanishes". Then (1) at `a` implies (2) at `a`, and (2) at `a + 1` implies (1) at `a`. This is [Stacks, Tag 0GEK] corrected per `errata.md` (entry 0GEK, false statement, wrong index): the printed "(2) implies (1)" at the same `a` is false (`Stacks.Koszul.Errata.erratum_0GEK`, with `A = k[x]`, `f = (x)`, `E = 𝒪_X`, `a = 0`, proved on the affine side `D(A) ≌ D_QCoh(𝒪_X)`), and the printed "(1) implies (2) with `a` replaced by `a - 1`" is contained in the first conjunct. -/
<<<<< END library documentation on tag 0GEK, from KoszulTruncatedOrthogonality.lean, module docstring (excerpt) >>>>>

## Tag 0GIC (artin-remark-separated-needed)

<<<<< BEGIN Stacks text as printed, tag 0GIC >>>>>
\begin{remark}
\label{remark-separated-needed}
The proof of Theorem \ref{theorem-contractions} uses that $X'$ and $W$
are separated over $S$ in two places. First, the proof uses this in showing
$\Delta : F \to F \times F$ is representable by algebraic spaces.
This use of the assumption can be entirely avoided by proving
that $\Delta$ is representable by applying the theorem in the
separated case to the triples
$E'$, $(E' \to V)^{-1}Z$, and $E'_{/Z} \to E_W$
found in Remark \ref{remark-diagonal} (this is the usual bootstrap
procedure for the diagonal). Thus the proof of
Lemma \ref{lemma-formal-object-effective} is the only
place in our proof of Theorem \ref{theorem-contractions}
where we really need to use that $X' \to S$ is separated.
The reader checks that we use the assumption only to obtain
the morphism $x' : V' \to X'$. The existence of $x'$ can be shown,
using results in the literature, if $X' \to S$ is quasi-separated, see
More on Morphisms of Spaces, Remark
\ref{spaces-more-morphisms-remark-weaken-separation-axioms-question}.
We conclude the theorem holds as stated with
``separated'' replaced by ``quasi-separated''. If we ever need this
we will precisely state and carefully prove this here.
\end{remark}
<<<<< END Stacks text as printed, tag 0GIC >>>>>

<<<<< BEGIN opening of the section that contains tag 0GIC >>>>>
\section{Artin's theorem on contractions}
\label{section-contractions}

\noindent
In this section we will freely use the language of formal algebraic spaces,
see Formal Spaces, Section \ref{formal-spaces-section-introduction}.
Artin's theorem on contractions is one of the two main theorems of
Artin's paper \cite{ArtinII}; the first one is his theorem on dilatations
which we stated and proved in Algebraization of Formal Spaces,
Section \ref{restricted-section-dilatations}.
<<<<< END opening of the section that contains tag 0GIC >>>>>

<<<<< BEGIN library documentation on tag 0GIC, from ContractionSeparatednessRemarkUnconditional.lean, module docstring (excerpt) >>>>>
ed over `S`. Remark **Stacks 0GIC** explains that the proof uses this in two places: * to show that the diagonal `Δ : F ⟶ F × F` of Artin's functor is representable (Stacks 0GHF); the remark replaces this use by the bootstrap for the diagonal, applying the theorem in the separated case to the triples of Stacks 0GHD (4) (`ContractionSituation.relativelyRepresentable_diag_contractionFunctor_of_solutions`); * in Lemma 0GI8, to obtain the morphism `x' : V' ⟶ X'`; the existence of `x'` is the algebraization property `ContractionSituation.HasCompletionAlgebraization`, from which every formal object of `F` is effective (`ContractionSituation.hasEffectiveFormalObjects_of_hasCompletionAlgebraization`). ## Main results * `AlgebraicGeometry.Artin.ContractionSituation.separatednessRemark`: Remark 0GIC. The diagonal of Artin's functor is representable for arbitrary `X'` and `W`; Artin's theorem holds for every `X'` admitting the morphisms `x'` of Lemma 0GI8, with `X'` and `W` arbitrary otherwise; and it holds for `X'` separated and `W` arbitrary. ## The quasi-separated case The remark's closing sentences, that `x'` exists when `X'` is quasi-separated and hence that the theorem holds with "separated" replaced by "quasi-separated", rest on More on Morphisms of Spaces, Remark 0GHK, which appeals to algebraization theorems outside the Stacks project (Bhatt; Hall–Rydh); the source defers them ("If we ever need this we will precisely state and carefully prove this here"). They are recorded in `errata.md` (no proof in Stacks). ## References * [Stacks Project, Tag 0GHK](https://stacks.math.columbia.edu/tag/0GHK) * [Stacks Project, Tag 0GIB](https://stacks.math.columbia.edu/tag/0GIB) * [Stacks Project, Tag 0GIC](https://stacks.math.columbia.edu/tag/0GIC) -/
<<<<< END library documentation on tag 0GIC, from ContractionSeparatednessRemarkUnconditional.lean, module docstring (excerpt) >>>>>

## Tag 0GV6 (spaces-more-morphisms-lemma-blow-up-resolution-property-filtered)

<<<<< BEGIN Stacks text as printed, tag 0GV6 >>>>>
\begin{lemma}
\label{lemma-blow-up-resolution-property-filtered}
Let $S$ be a scheme. Let $X$ be a quasi-compact and quasi-separated
algebraic space over $S$. There exists a $t \geq 0$ and closed
subspaces
$$
X \supset Z_0 \supset Z_1 \supset \ldots \supset Z_t = \emptyset
$$
such that $Z_i \to X$ is of finite presentation,
$Z_0 \subset X$ is a thickening, and for each $i = 0, \ldots t - 1$
there exists a $(Z_i \setminus Z_{i - 1})$-admissible
blowing up $Z'_i \to Z_i$ such that $Z'_i$ has the resolution property.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GV6 >>>>>

<<<<< BEGIN opening of the section that contains tag 0GV6 >>>>>
\section{Blowing up and the resolution property}
\label{section-resolution-property-by-blowing-up}

\noindent
We prove that the resolution property is satisfied after a blowing up.
<<<<< END opening of the section that contains tag 0GV6 >>>>>

<<<<< BEGIN library documentation on tag 0GV6, from ResolutionPropertyDenseBlowupUnconditional.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0GV6 for an algebraic space over an arbitrary base scheme, with no hypothesis beyond the tag's own.** For a quasi-compact, quasi-separated algebraic space `X` over a scheme `S` of the site there are closed subspaces `Z₀ ⊇ Z₁ ⊇ ⋯ ⊇ Z_t` of `X`, each of finite presentation over `X`, with `Z₀ ⊆ X` a thickening, with `Z_t` carrying no points, and with a `(Z_i ∖ Z_{i+1})`-admissible blowing up of `Z_i` whose source has the resolution property for every `i < t`. This is `AlgebraicGeometry.Space.exists_closedFiltration_admissibleBlowups_resolutionProperty` with its hypothesis `h0GV5` discharged by `AlgebraicGeometry.Space.forall_exists_isQuasiCompact_dense_isAdmissibleBlowup_` `hasResolutionProperty`, read over the terminal scheme. **The index direction, and an erratum in the source.** The tag's statement reads "for each `i = 0, …, t - 1` there exists a `(Z_i ∖ Z_{i - 1})`-admissible blowing up", with the chain `X ⊃ Z_0 ⊃ Z_1 ⊃ ⋯ ⊃ Z_t = ∅`. That index cannot be meant. The chain gives `Z_i ⊆ Z_{i - 1}`, so `Z_i ∖ Z_{i - 1}` is empty for every `i ≥ 1`, and at `i = 0` it names a `Z_{-1}` the statement never introduces. A `∅`-admissible blowing up is one whose centre is disjoint from `∅`, that is any blowing up at all, so the literal reading collapses the clause to "some blowing up of `Z_i` has the resolution property" — strictly weaker than intended. The tag's own proof settles it: its induction produces blowing ups admissible with respect to `Z_{1, i} ∖ Z_{1, i + 1}`. So the sets meant are the strata `Z_i ∖ Z_{i + 1}`, which partition `Z_0`, and that is what is proved here. -/
<<<<< END library documentation on tag 0GV6, from ResolutionPropertyDenseBlowupUnconditional.lean, declaration docstring (excerpt) >>>>>

## Tag 0GVN (formal-spaces-lemma-colimit-formal-spaces-is-formal-space)

<<<<< BEGIN Stacks text as printed, tag 0GVN >>>>>
\begin{lemma}
\label{lemma-colimit-formal-spaces-is-formal-space}
Let $S$ be a scheme. Suppose given a directed set
$\Lambda$ and a system of formal algebraic spaces
$(X_\lambda, f_{\lambda \mu})$ over $\Lambda$ where each
$f_{\lambda \mu} : X_\lambda \to X_\mu$ is a closed immersion
inducing an isomorphism $X_{\lambda, red} \to X_{\mu, red}$.
Then $X = \colim_{\lambda \in \Lambda} X_\lambda$
is a formal algebraic space over $S$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GVN >>>>>

<<<<< BEGIN opening of the section that contains tag 0GVN >>>>>
\section{Colimits of formal algebraic spaces}
\label{section-colimits-of-formal}

\noindent
In this section we generalize the result of
Section \ref{section-global-colimits}
to the case of systems of morphisms of formal algebraic spaces.
We remark that in the lemmas below the condition
``$f_{\lambda \mu} : X_\lambda \to X_\mu$ is a closed immersion
inducing an isomorphism $X_{\lambda, red} \to X_{\mu, red}$''
can be reformulated as
``$f_{\lambda \mu}$ is representable and a thickening''.
<<<<< END opening of the section that contains tag 0GVN >>>>>

<<<<< BEGIN library documentation on tag 0GVN, from ColimitOfFormalSpacesAdmissible.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0GVN, granting the set-theoretic condition.** Let `E` be a directed system of formal algebraic spaces over `S`, indexed by an arbitrary directed set, whose transition morphisms are representable thickenings — equivalently, by Stacks 0GVL, closed immersions inducing isomorphisms on reductions. A sheaf `Z` isomorphic to its colimit which satisfies the set-theoretic condition of Remark 0AIS is a formal algebraic space over `S`. The set-theoretic condition is the only hypothesis beyond those of the source, and it cannot be dropped (`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_closedImmersions`). The chart system of the source's proof is constructed from an atlas of one stage by the étale lifting of Stacks 0DEG/0DEE and its stages are affine by Stacks 0DE8 (`AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_of_setTheoretic`, with `AlgebraicGeometry.FormalSpace.isAffineOfSurjectiveClosedImmersion`); for an index admitting coproducts in the site the condition is itself a theorem, `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_closedImmersions_of_admissible`. -/
<<<<< END library documentation on tag 0GVN, from ColimitOfFormalSpacesAdmissible.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GVN, from ColimitOfFormalSpacesCofinal.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0GVN, corrected.** Let `E` be a directed system of formal algebraic spaces over `S` whose transition morphisms are representable thickenings (equivalently, by the remark opening Section 0GVL, closed immersions inducing isomorphisms on reductions). Suppose the index has a cofinal family `ι : K → Λ` whose index `K` admits coproducts in the site; every countable `K` does, and so does `K = Λ` for a countable `Λ`. Then a sheaf isomorphic to the colimit of `E` is a formal algebraic space over `S`. The printed statement, with no condition on `Λ`, is false (`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_closedImmersions`): the colimit can fail the set-theoretic condition of Remark 0AIS that Definition 0AIM includes. The cofinal family is the proviso of Remark 0AIS (1); under it the set-theoretic condition is `AlgebraicGeometry.FormalSpace.satisfiesSetTheoreticCondition_colimit_of_cofinal`, and the atlas is the chart system the source's proof constructs, from an atlas of one stage by the étale lifting of Stacks 0DEE, with affine stages by Stacks 0DE8 (`AlgebraicGeometry.FormalSpace.` `isFormalAlgebraicSpace_of_colimit_closedImmersions_of_satisfiesSetTheoreticCondition`). -/
<<<<< END library documentation on tag 0GVN, from ColimitOfFormalSpacesCofinal.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GVN, from ColimitOfFormalSpacesAdmissible.lean, module docstring (excerpt) >>>>>
vided the colimit satisfies the condition. ## Main results * `AlgebraicGeometry.FormalSpace.satisfiesSetTheoreticCondition_of_admissible_cover`: a sheaf covered by an admissible family of sheaves satisfying the set-theoretic condition satisfies it, provided each kernel-pair piece over a member is dominated by an object of the site. This is the argument of `satisfiesSetTheoreticCondition_of_countable_atlas` with the countability used only through admissibility of the index. * `AlgebraicGeometry.FormalSpace.exists_epi_pullback_pullback_snd_colimitι`: those pieces, for the stages of a directed colimit of formal algebraic spaces along representable thickenings, are represented by objects of the site. The base change of the colimit injection along a point is representable (`isRepresentableThickeningULift_colimitι_of_small`), and the relative product of two points of a formal algebraic space is representable (`essImage_pullback_of_isFormalAlgebraicSpace`, the representability half of Stacks 0AIP). * `AlgebraicGeometry.FormalSpace.satisfiesSetTheoreticCondition_colimit_of_admissible`: **Remark 0AIS** for such a colimit with an admissible index. * `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_closedImmersions_of_admissible`: **Stacks 0GVN** for an admissible index. * `isFormalAlgebraicSpace_of_colimit_closedImmersions_of_satisfiesSetTheoreticCondition`: **Stacks 0GVN** for an arbitrary directed index, provided the colimit satisfies the set-theoretic condition (the corrected form recorded in the erratum). * `AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_closedImmersions`: without a bound on the index the conclusion fails, so the bound is forced. ## References * [Stacks Project, Tag 0AIS](https://stacks.math.columbia.edu/tag/0AIS) * [Stacks Project, Tag 0AIP](https://stacks.math.columbia.edu/tag/0AIP) * [Stacks Project, Tag 0GVN](https://stacks.math.columbia.edu/tag/0GVN) -/
<<<<< END library documentation on tag 0GVN, from ColimitOfFormalSpacesAdmissible.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GVN, from ColimitOfFormalSpacesAdmissible.lean, module docstring (excerpt) >>>>>
/-! ### The unbounded statement is false -/
<<<<< END library documentation on tag 0GVN, from ColimitOfFormalSpacesAdmissible.lean, module docstring (excerpt) >>>>>

