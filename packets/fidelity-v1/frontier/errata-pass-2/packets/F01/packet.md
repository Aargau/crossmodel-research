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

Tags in this packet, in order: 09H4, 03OJ, 049E, 02R8, 01YL, 02XX, 0EZK, 03VQ, 01YI, 01FG, 02S6, 00YA, 04LP, 0EZY

## Tag 09H4 (fields-lemma-nr-roots-unchanged)

<<<<< BEGIN Stacks text as printed, tag 09H4 >>>>>
\begin{lemma}
\label{lemma-nr-roots-unchanged}
Let $F$ be a field and let $\overline{F}$ be an algebraic closure of $F$.
Let $p > 0$ be the characteristic of $F$. Let $P$ be a polynomial
over $F$. Then the set of roots of $P$ and $P(x^p)$ in $\overline{F}$
have the same cardinality (not counting multiplicity).
\end{lemma}
<<<<< END Stacks text as printed, tag 09H4 >>>>>

<<<<< BEGIN opening of the section that contains tag 09H4 >>>>>
\section{Separable algebraic extensions}
\label{section-separable-extensions}

\noindent
In characteristic $p$ something funny happens with irreducible polynomials
over fields. We explain this in the following lemma.
<<<<< END opening of the section that contains tag 09H4 >>>>>

<<<<< BEGIN library documentation on tag 09H4, from RootsExpandPerfect.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 09H4**, corrected statement: let `F` be a *perfect* field of characteristic `p > 0` with algebraic closure `F̄`, and let `P` be a polynomial over `F`. Then `P` and `P(x^p)` have the same number of distinct roots in `F̄`. As printed, `F` is an arbitrary field of characteristic `p`. The source's proof matches a root `β` of `P` with the root `β^{1/p}` of `P(x^p)`, which uses that `β` has a `p`-th root, that is, that the Frobenius is surjective; this is the definition of a perfect field, and the lemma is false without it. `Stacks.Fields.roots_expand_eq_zero_of_not_perfect` gives the example `F = 𝔽_p(t)`, `P = x - t`: the root `t` of `P` is not a `p`-th power, `P(x^p) = x^p - t` is irreducible over `F`, and the count of roots drops from one to zero. The registered statement carries `[PerfectRing S p]` for this reason (erratum recorded in `errata.md`, entry 09H4). -/
<<<<< END library documentation on tag 09H4, from RootsExpandPerfect.lean, declaration docstring (excerpt) >>>>>

## Tag 03OJ (etale-cohomology-theorem-quasi-coherent)

<<<<< BEGIN Stacks text as printed, tag 03OJ >>>>>
\begin{theorem}[Meta theorem on quasi-coherent sheaves]
\label{theorem-quasi-coherent}
Let $S$ be a scheme.
Let $\mathcal{C}$ be a site. Assume that
\begin{enumerate}
\item the underlying category $\mathcal{C}$ is a
full subcategory of $\Sch/S$,
\item any Zariski covering of $T \in \Ob(\mathcal{C})$
can be refined by a covering of $\mathcal{C}$,
\item $S/S$ is an object of $\mathcal{C}$,
\item every covering of $\mathcal{C}$ is an fpqc covering of schemes.
\end{enumerate}
Then the presheaf $\mathcal{O}$ is a sheaf on $\mathcal{C}$ and
any quasi-coherent $\mathcal{O}$-module on $(\mathcal{C}, \mathcal{O})$
is of the form $\mathcal{F}^a$ for some quasi-coherent sheaf
$\mathcal{F}$ on $S$.
\end{theorem}
<<<<< END Stacks text as printed, tag 03OJ >>>>>

<<<<< BEGIN opening of the section that contains tag 03OJ >>>>>
\section{Quasi-coherent sheaves}
\label{section-quasi-coherent}

\noindent
We can apply the descent of modules to study quasi-coherent sheaves.
<<<<< END opening of the section that contains tag 03OJ >>>>>

<<<<< BEGIN library documentation on tag 03OJ, from AssociatedModuleQuasicoherentEssSurj.lean, comment on the tag attribute (excerpt) >>>>>
both assertions: O is a sheaf and every quasi-coherent O-module is F^a for a quasi-coherent F on S. Corrected form, recorded in errata.md: the printed statement is false when the fibre products of the site along coverings are not fibre products of schemes (not_isSheaf_structurePresheaf_counterexample); PreservesCoveringFibreProducts says they are, as on every site of schemes Stacks uses, all of which form fibre products in Sch/S. Condition (1) is fullness, faithfulness and essential smallness; the site axioms are Stacks 00VH
<<<<< END library documentation on tag 03OJ, from AssociatedModuleQuasicoherentEssSurj.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 03OJ, from AssociatedModuleQuasicoherentEssSurj.lean, declaration docstring (excerpt) >>>>>
/-- Let a site of schemes over `S` be presented by a precoverage `K` on a category `C` and a functor `toOver : C ⥤ Over S`, satisfying the site axioms of Stacks 00VH (isomorphisms, composites and base changes of coverings are coverings, the base changes being fibre products in `C` along covering arrows) and the four conditions of the tag: (1) `toOver` is fully faithful and `C` is essentially small; (2) every Zariski covering of the underlying scheme of an object is refined by a covering of the site; (3) `S/S` is an object of the site; (4) every covering of the site is an fpqc covering of schemes. Assume that the fibre products of the site along covering arrows are fibre products of schemes. Then the presheaf `𝒪` is a sheaf, and every quasi-coherent `𝒪`-module `M` is isomorphic to `Fᵃ` for a quasi-coherent `𝒪_S`-module `F`. -/
<<<<< END library documentation on tag 03OJ, from AssociatedModuleQuasicoherentEssSurj.lean, declaration docstring (excerpt) >>>>>

## Tag 049E (spaces-more-morphisms-remark-weakly-radicial)

<<<<< BEGIN Stacks text as printed, tag 049E >>>>>
\begin{remark}
\label{remark-weakly-radicial}
Let $X \to Y$ be a morphism of algebraic spaces.
For some applications (of radicial morphisms)
it is enough to require that for every
$\Spec(K) \to Y$ where $K$ is a field
\begin{enumerate}
\item the space $|\Spec(K) \times_Y X|$ is a singleton,
\item there exists a monomorphism
$\Spec(L) \to \Spec(K) \times_Y X$, and
\item $K \subset L$ is purely inseparable.
\end{enumerate}
If needed later we will may call such a morphism {\it weakly radicial}.
For example if $X \to Y$ is a surjective weakly radicial morphism
then $X(k) \to Y(k)$ is surjective for every algebraically closed field $k$.
Note that the base change
$X_{\overline{\mathbf{Q}}} \to \Spec(\overline{\mathbf{Q}})$
of the morphism in
Example \ref{example-universally-injective-not-radicial}
is weakly radicial, but not radicial. The analogue of
Lemma \ref{lemma-when-universally-injective-radicial}
is that if $X \to Y$ has property ($\beta$) and is universally
injective, then it is weakly radicial (proof omitted).
\end{remark}
<<<<< END Stacks text as printed, tag 049E >>>>>

<<<<< BEGIN opening of the section that contains tag 049E >>>>>
\section{Radicial morphisms}
\label{section-radicial}

\noindent
It turns out that a radicial morphism is not the same thing as a
universally injective morphism, contrary to what happens with
morphisms of schemes. In fact it is a bit stronger.
<<<<< END opening of the section that contains tag 049E >>>>>

<<<<< BEGIN library documentation on tag 049E, from Radicial.lean, comment on the tag attribute (excerpt) >>>>>
corrected form of the analogue of 0484, with surjectivity added
<<<<< END library documentation on tag 049E, from Radicial.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 049E, from Radicial.lean, comment on the tag attribute (excerpt) >>>>>
the analogue of Lemma 0484 without surjectivity is false: a counterexample
<<<<< END library documentation on tag 049E, from Radicial.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 049E, from Radicial.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 049E, the analogue of Stacks 0484 as stated is false.** As soon as the site contains the spectrum of a field, there is a universally injective morphism of algebraic spaces with property `(β)` which is not weakly radicial: the inclusion into `Spec(K)` of the empty scheme. Its fibre over `Spec(K)` has no point, whereas a weakly radicial morphism has a one-point fibre over every field-valued point. The corrected statement, with surjectivity added, is `AlgebraicGeometry.Space.isWeaklyRadicial_of_universallyInjective_of_hasPropertyBeta`. -/
<<<<< END library documentation on tag 049E, from Radicial.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 049E, from Radicial.lean, module docstring (excerpt) >>>>>
makes it a decent algebraic space, a monomorphism being quasi-separated and hence decent. A nonempty one is therefore the spectrum of a field by Stacks 047Z, and the extension is purely inseparable because the spectrum map inherits universal injectivity from the morphism, read through the surjectivity of its relative diagonal. For the weak notion, "`|Spec(K) ×_Y X|` is a singleton" is `Nonempty` together with `Subsingleton` on the point set of Stacks 03BU, as elsewhere in the library, and the monomorphism from `Spec(L)` is a monomorphism of presheaves out of the one represented by an object whose underlying scheme is `Spec(L)`, together with the same compatibility over `Spec(K)` as for the radicial condition. The extension `K ⊂ L` is thereby the one induced by the composition of the monomorphism with the projection to `Spec(K)`, which is what makes clause (3) a condition on that composition rather than on an unrelated embedding. The algebraicity hypotheses are recorded in the shape of the radicial condition although the weak condition speaks only of point sets and of monomorphisms of presheaves. The surjectivity hypothesis in the source's consequence is automatic: the existence of the monomorphism already makes every field-valued fibre nonempty, which is `AlgebraicGeometry.Space.isSurjective_of_isWeaklyRadicial`, so the consequence is stated without it. The source's analogue of Stacks 0484 — property `(β)` and universal injectivity imply weakly radicial, "proof omitted" — is false as stated, because the definition asks every field-valued fibre to be a singleton, hence nonempty: the inclusion of the empty scheme into the spectrum of a field is universally injective with property `(β)` and is not weakly radicial. It is proved here with surjectivity added, which is necessary, a weakly radicial morphism being surjective. The proof is that of Stacks 0484, with condition (4) of Stacks 03JU, a monomorphism from the spectrum of a field representing the unique point of the fibre, in place of decency. ## References * [Stacks Project, Tag 0481](https://stacks.math.columbia.edu/tag/0481) * [Stacks Project, Tag 0482](https://stacks.math.columbia.edu/tag/0482) * [Stacks Project, Tag 0484](https://stacks.math.columbia.edu/tag/0484) * [Stacks Project, Tag 049E](https://stacks.math.columbia.edu/tag/049E) -/
<<<<< END library documentation on tag 049E, from Radicial.lean, module docstring (excerpt) >>>>>

## Tag 02R8 (chow-lemma-flat-inverse-image-dimension)

<<<<< BEGIN Stacks text as printed, tag 02R8 >>>>>
\begin{lemma}
\label{lemma-flat-inverse-image-dimension}
Let $(S, \delta)$ be as in Situation \ref{situation-setup}.
Let $X$, $Y$ be locally of finite type over $S$.
Let $f : X \to Y$ be a morphism.
Assume $f$ is flat of relative dimension $r$.
For any closed subset $Z \subset Y$ we have
$$
\dim_\delta(f^{-1}(Z)) = \dim_\delta(Z) + r.
$$
provided $f^{-1}(Z)$ is nonempty.
If $Z$ is irreducible and $Z' \subset f^{-1}(Z)$ is an irreducible
component, then $Z'$ dominates $Z$ and
$\dim_\delta(Z') = \dim_\delta(Z) + r$.
\end{lemma}
<<<<< END Stacks text as printed, tag 02R8 >>>>>

<<<<< BEGIN opening of the section that contains tag 02R8 >>>>>
\section{Preparation for flat pullback}
\label{section-preparation-flat-pullback}


\noindent
Recall that a morphism $f : X \to Y$ which is locally of finite type
is said to have relative dimension $r$ if every nonempty fibre
is equidimensional of dimension $r$. See
Morphisms, Definition \ref{morphisms-definition-relative-dimension-d}.
<<<<< END opening of the section that contains tag 02R8 >>>>>

<<<<< BEGIN library documentation on tag 02R8, from InverseImageDimensionCounterexample.lean, comment on the tag attribute (excerpt) >>>>>
the first claim is false as stated: f⁻¹(Z) nonempty does not suffice
<<<<< END library documentation on tag 02R8, from InverseImageDimensionCounterexample.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 02R8, from InverseImageDimensionCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 02R8**: the first claim, `dim_δ(f⁻¹(Z)) = dim_δ(Z) + r` for a closed subscheme `Z ⊂ Y` provided only that `f⁻¹(Z)` is nonempty, is false. The counterexample is `Stacks.Chow.schemeDeltaDimension_pullback_firstPointInclusion_ne`; the corrected formula is `Stacks.Chow.schemeDeltaDimension_pullback_snd_comp_eq_iSup_add`, and under the additional hypothesis that every irreducible component of `Z` has nonempty inverse image the source's formula holds, `Stacks.Chow.schemeDeltaDimension_pullback_snd_comp`. -/
<<<<< END library documentation on tag 02R8, from InverseImageDimensionCounterexample.lean, declaration docstring (excerpt) >>>>>

## Tag 01YL (coherent-lemma-property-irreducible-higher-rank-cohomological)

<<<<< BEGIN Stacks text as printed, tag 01YL >>>>>
\begin{lemma}
\label{lemma-property-irreducible-higher-rank-cohomological}
Let $X$ be a Noetherian scheme. Let $Z_0 \subset X$ be an irreducible
closed subset with generic point $\xi$. Let $\mathcal{P}$ be a property
of coherent sheaves on $X$ such that
\begin{enumerate}
\item For any short exact sequence of coherent sheaves
$$
0 \to \mathcal{F}_1 \to \mathcal{F} \to \mathcal{F}_2 \to 0
$$
if $\mathcal{F}_i$, $i = 1, 2$ have property $\mathcal{P}$
then so does $\mathcal{F}$.
\item If $\mathcal{P}$ holds for $\mathcal{F}^{\oplus r}$ for
some $r \geq 1$, then it holds for $\mathcal{F}$.
\item For every integral closed subscheme $Z \subset Z_0 \subset X$,
$Z \not = Z_0$ and every quasi-coherent sheaf of ideals
$\mathcal{I} \subset \mathcal{O}_Z$ we have
$\mathcal{P}$ for $(Z \to X)_*\mathcal{I}$.
\item There exists some coherent sheaf $\mathcal{G}$ such that
\begin{enumerate}
\item $\text{Supp}(\mathcal{G}) = Z_0$,
\item $\mathcal{G}_\xi$ is annihilated by $\mathfrak m_\xi$, and
\item for every quasi-coherent sheaf of ideals
$\mathcal{J} \subset \mathcal{O}_X$ such that
$\mathcal{J}_\xi = \mathcal{O}_{X, \xi}$ there exists a quasi-coherent
subsheaf $\mathcal{G}' \subset \mathcal{J}\mathcal{G}$ with
$\mathcal{G}'_\xi = \mathcal{G}_\xi$ and such that
$\mathcal{P}$ holds for $\mathcal{G}'$.
\end{enumerate}
\end{enumerate}
Then property $\mathcal{P}$ holds for every coherent sheaf
$\mathcal{F}$ on $X$ whose support is contained in $Z_0$.
\end{lemma}
<<<<< END Stacks text as printed, tag 01YL >>>>>

<<<<< BEGIN opening of the section that contains tag 01YL >>>>>
\section{Devissage of coherent sheaves}
\label{section-devissage}

\noindent
Let $X$ be a Noetherian scheme. Consider an integral closed subscheme
$i : Z \to X$. It is often convenient to consider coherent sheaves of
the form $i_*\mathcal{G}$ where $\mathcal{G}$ is a coherent sheaf on
$Z$. In particular we are interested in these sheaves when $\mathcal{G}$
is a torsion free rank $1$ sheaf. For example $\mathcal{G}$ could be
a nonzero sheaf of ideals on $Z$, or even more specifically
$\mathcal{G} = \mathcal{O}_Z$.

\medskip\noindent
Throughout this section we will use that a coherent sheaf is the
same thing as a finite type quasi-coherent sheaf and that a
quasi-coherent subquotient of a coherent sheaf is coherent, see
Section \ref{section-coherent-sheaves}.
The support of a coherent sheaf is closed, see
Modules, Lemma \ref{modules-lemma-support-finite-type-closed}.
<<<<< END opening of the section that contains tag 01YL >>>>>

<<<<< BEGIN library documentation on tag 01YL, from HigherRankIrreducibleCriterion.lean, declaration docstring (excerpt) >>>>>
holds for `F`; 3. `P` holds for the direct image of every quasi-coherent sheaf of ideals on every integral closed subscheme strictly inside `Z₀`; 4. there is one coherent `G` with support exactly `Z₀`, with `G_ξ` annihilated by the maximal ideal of the local ring at `ξ`, and such that for every quasi-coherent sheaf of ideals `J` with `J_ξ` the whole local ring there is a quasi-coherent `G' ⊆ J·G` with `G'_ξ = G_ξ` for which `P` holds. The conclusion is that `P` holds for every coherent module on `X` whose support is contained in `Z₀`. The proof is the source's: condition (1) propagates `P` along a finite filtration, which with (3) and the filtration of [Stacks, Tag 01YF] — consumed through the criterion of [Stacks, Tag 01YG] applied to "`P`, or the support is not inside `Z₀`" — settles every module supported strictly inside `Z₀`; [Stacks, Tag 01YE] embeds a direct image `i_*(ℐ^{⊕r})` of an ideal on the integral subscheme carried by `Z₀` into `G` isomorphically near `ξ`; shrinking `ℐ` to `ℐ'`, the quotient is killed by a power of the ideal cutting out its support by [Stacks, Tag 01Y9], so (4)(c) produces `G'` inside that power multiple of `G` and inside `i_*((ℐ')^{⊕r})`, whence `P` for `i_*((ℐ')^{⊕r})` by (1) and for `i_*ℐ'` by (2); intersecting an arbitrary ideal with `ℐ` transfers `P` to every `i_*ℐ''`; and [Stacks, Tag 01YG] finishes. ## Main results * `Stacks.AlgebraicGeometry.HigherRankIrreducibleDevissage.property_irreducible_higher_rank`: **[Stacks, Tag 01YL]**, in the corrected form described below. * `Stacks.AlgebraicGeometry.HigherRankIrreducibleDevissage.hasIrreducibleHigherRankCriterion`: the same statement in the form the library already consumes it, `Stacks.AlgebraicGeometry.Tag01YMHigherRank.HasIrreducibleHigherRankCriterion`, which until now was carried as an open hypothesis by every downstream use of this tag. ## Implementation notes **The correction: `P` is also assumed for the zero module, and the source statement is false without it.** The theorem below carries `hzero : P (⊤_ X.Modules)`, which the source's list of four conditions does not contain and does not imply. The conclusion is asserted for every coherent module whose support is contained in `Z₀`, and the zero module is one; the source's own proof covers it by the filtration of [Stacks, Tag 01YF], which for the zero module has no steps at all, so `P` on the zero module has to come from the hypotheses. Condition (1) only ever concludes about the middle term of a sequence whose outer terms already have `P`, so it cannot produce it; condition (2) applied to the zero module is circular; and condition (3) is vacuous exactly when `Z₀` has no integral closed subscheme strictly inside it, that is when `Z₀` is a single closed point. For such a `Z₀` — take `X` the spectrum of a field and `Z₀` its one point — the property `fun F => ¬ IsZero F` satisfies (1), (2), (3) vacuously and (4) with `G` the structure sheaf, and fails for the zero module, whose support is contained in `Z₀`. The same correction is already carried by the statements of the companion tags [Stacks, Tag 01YG] and [Stacks, Tag 01YI], for the same reason, and by the library's own restatement of this tag in `Stack
<<<<< END library documentation on tag 01YL, from HigherRankIrreducibleCriterion.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 01YL, from HigherRankIrreducibleCriterion.lean, declaration docstring (excerpt) >>>>>
/-- **[Stacks, Tag 01YL], in the corrected form.** Let `X` be a Noetherian scheme, `Z₀` an irreducible closed subset with generic point `ξ`, and `P` a property of coherent modules which holds for the zero module, is stable under extensions of coherent modules, descends from a nonempty finite direct sum, holds for the direct image of every quasi-coherent sheaf of ideals on every integral closed subscheme strictly inside `Z₀`, and admits one coherent `G` of support exactly `Z₀` whose stalk at `ξ` is annihilated by the maximal ideal there and which has, inside every ideal multiple `J·G` with `J_ξ` the whole local ring, a quasi-coherent subsheaf agreeing with `G` at `ξ` for which `P` holds. Then `P` holds for every coherent module whose support is contained in `Z₀`. The correction is the hypothesis `hzero`: the source's four conditions do not list `P` for the zero module and do not imply it, and without it the statement is false. See this file's implementation notes for the counterexample. -/
<<<<< END library documentation on tag 01YL, from HigherRankIrreducibleCriterion.lean, declaration docstring (excerpt) >>>>>

## Tag 02XX (categories-lemma-when-split)

<<<<< BEGIN Stacks text as printed, tag 02XX >>>>>
\begin{lemma}
\label{lemma-when-split}
Let $\mathcal{C}$ be a category.
Let $\mathcal{S}$ be a fibred category over $\mathcal{C}$.
Then $\mathcal{S}$ is split if and only if for some choice
of pullbacks (see Definition \ref{definition-pullback-functor-fibred-category})
the pullback functors
$(f \circ g)^*$ and $g^* \circ f^*$ are equal.
\end{lemma}
<<<<< END Stacks text as printed, tag 02XX >>>>>

<<<<< BEGIN opening of the section that contains tag 02XX >>>>>
\section{Presheaves of categories}
\label{section-presheaves-categories}

\noindent
In this section we compare the notion of fibred categories
with the closely related notion of a ``presheaf of categories''.
The basic construction is explained in the following example.
<<<<< END opening of the section that contains tag 02XX >>>>>

<<<<< BEGIN library documentation on tag 02XX, from Splitting.lean, module docstring (excerpt) >>>>>
yTheory.Functor.eq_id_of_isoId_of_comp_self`, the general fact behind that: an idempotent endofunctor isomorphic to the identity and fixing every object is the identity; * `CategoryTheory.Functor.ChoiceOfPullbacks.IsSplitting.presheafOfCategories`: the presheaf of categories `F : 𝒮ᵒᵖ ⥤ Cat` a splitting defines, with `F U` the fibre over `U` and `F f` the pullback functor along `f`; * `CategoryTheory.Functor.ChoiceOfPullbacks.IsSplitCleavage.isoOver` and `CategoryTheory.Functor.ChoiceOfPullbacks.IsSplitCleavage.isSplitFibered`: a fibred category admitting a split cleavage is isomorphic over `𝒮` to `𝒮_F`, hence split in the sense of Stacks 02XW. The mutually inverse comparison functors are `CategoryTheory.Functor.ChoiceOfPullbacks.IsSplitCleavage.toGrothendieck` and `CategoryTheory.Functor.ChoiceOfPullbacks.IsSplitCleavage.fromGrothendieck`; * `CategoryTheory.Functor.ChoiceOfPullbacks.isSplitCleavage_of_map`: a choice of pullbacks is a split cleavage as soon as its chosen objects and chosen lifts are strictly unital and associative, the two canonical comparisons then being identities automatically; * `CategoryTheory.isSplitCleavage_presheafOfCategoriesCleavage`: `𝒮_F` carries a split cleavage, namely the one whose chosen lifts are the pairs `(f, 𝟙)`; * `CategoryTheory.Functor.ChoiceOfPullbacks.IsSplitCleavage.transport`: a split cleavage is carried along a strict isomorphism over `𝒮`; * `CategoryTheory.Functor.isSplitFibered_iff_exists_isSplitCleavage`: **Stacks 02XX**, in the corrected form discussed below; this is the declaration carrying the tag. The counterexample separating the two readings is `CategoryTheory.SplittingCounterexample.compatibleWithComp_not_isSplitting`, in `StacksFrontier/CategoryTheory/FiberedCategory/SplittingCounterexample.lean`. ## The deviation from the source, and why it is necessary The source defines a splitting by the single clause `(f ∘ g)^* = g^* ∘ f^*`. That clause is not enough for the use Stacks 02XX makes of it, and the definition below therefore *also* requires the unit law `𝟙^* = 𝟭`. Precisely: * taking `f = g = 𝟙 U`, the literal clause says only that `𝟙^*` is an idempotent endofunctor of the fibre (`CompatibleWithComp.pullbackFunctor_id_comp_self`), and every choice of pullbacks already has `𝟙^*` naturally isomorphic to `𝟭` (`pullbackFunctorIdIso`), whatever it satisfies; * an idempotent endofunctor naturally isomorphic to the identity need not *be* the identity, and this really happens for a choice of pullbacks satisfying the literal clause: `CategoryTheory.SplittingCounterexample.compatibleWithComp_not_isSplitting` exhibits a fibred category over the one-morphism base category, where the literal clause has `f = g = 𝟙` as its only instance, together with a choice of pullbacks satisfying it for which `𝟙^*` is not `𝟭`; * without the unit law there is no functor `F : 𝒮ᵒᵖ ⥤ Cat` to be had: the assignment `U ↦ 𝒳_U`, `f ↦ f^*` has `F.map_comp` given by the literal clause, but its `F.map_id` field *is* the unit law, as `IsSplitting.presheafOfCategories` makes visible. Since Stacks 02XX is a statement about being isomorphic over `𝒮` to the category of such an `F`, the literal clause cannot characterise it. Both r
<<<<< END library documentation on tag 02XX, from Splitting.lean, module docstring (excerpt) >>>>>

## Tag 0EZK (etale-cohomology-lemma-sections-upstairs-submersive)

<<<<< BEGIN Stacks text as printed, tag 0EZK >>>>>
\begin{lemma}
\label{lemma-sections-upstairs-submersive}
Let $S$ be a scheme. Let $f : X \to S$ be a morphism such that
\begin{enumerate}
\item $f$ is submersive, and
\item the geometric fibres of $f$ are connected.
\end{enumerate}
Let $\mathcal{F}$ be a sheaf on $S_\etale$.
Then $\Gamma(S, \mathcal{F}) = \Gamma(X, f^{-1}_{small}\mathcal{F})$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EZK >>>>>

<<<<< BEGIN opening of the section that contains tag 0EZK >>>>>
\section{Comparing topologies}
\label{section-compare-topologies}

\noindent
In this section we start studying what happens when you compare
sheaves with respect to different topologies.
<<<<< END opening of the section that contains tag 0EZK >>>>>

<<<<< BEGIN library documentation on tag 0EZK, from SubmersiveSections.lean, comment on the tag attribute (excerpt) >>>>>
corrected: Stacks erratum. The tag in the form the source asserts it, about the canonical comparison rather than a bare isomorphism of global-sections functors. The tag is false with only `f` submersive; see the counterexample in the docstring of globalSectionsSmallEtaleInverseImageIso
<<<<< END library documentation on tag 0EZK, from SubmersiveSections.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZK, from SubmersiveSections.lean, comment on the tag attribute (excerpt) >>>>>
corrected: Stacks erratum. The tag is false with only `f` submersive, since the proof's reduction is an etale base change and submersivity does not survive one; universal submersivity is assumed instead. Counterexample in characteristic 2: the homeomorphism Spec k[t,1/t] -> Spec {g : g(0) = g(1)} and the double cover T = Spec A[z]/(z^2 + z + a) with a = t^2 + t, for which the sections downstairs are empty while there are two upstairs; see this declaration's docstring
<<<<< END library documentation on tag 0EZK, from SubmersiveSections.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZK, from SubmersiveSections.lean, declaration docstring (excerpt) >>>>>
sive with geometrically connected fibres. Pulling back a sheaf of sets on the small étale site of `S` to the small étale site of `X` does not change its global sections: `Γ(S, F) = Γ(X, f^{-1} F)`. ## The shape of the argument The comparison map `Γ(S, F) ⟶ Γ(X, f^{-1} F)` is the one induced by the unit of the inverse-image/direct-image adjunction, using that base change `S.Etale ⥤ X.Etale` is a final functor, so that global sections upstairs are the limit of the sections over base changes of objects downstairs. Injectivity comes from the surjectivity of `f`: for two global sections the locus where their germs agree is an open `W` of the base, and `W` pulls back to the corresponding locus upstairs, so a section agreeing everywhere upstairs agrees everywhere downstairs. Surjectivity is local. The stalk of `f^{-1} F` at a geometric point `x` of `X` is the stalk of `F` at `x ≫ f`, so a germ of `f^{-1} F` is represented by an étale neighbourhood `V` of `S` and a section `s` of `F` over `V`. The agreement locus of the pullback of `s` with the given global section `t` of `f^{-1} F` is open, and over a geometric fibre of `f` the sheaf `f^{-1} F` becomes constant, so that locus is also closed; connectedness of the fibres makes it saturated for the base change of `f` along `V`, and submersivity of that base change then descends it to an open of `V`. This produces an étale covering of `S` over which `t` comes from sections of `F`, which glue by the injectivity already proved. ## Stacks erratum Only the base changes of `f` along étale morphisms are ever asked to be submersive, and plain submersivity of `f` does not give that. The source states the tag with `f` merely submersive, and in that form it is FALSE; the hypothesis of universal submersivity carried here is the corrected one, not a convenience. The counterexample is in characteristic `2`. Let `k` be a field of characteristic `2`, let `A = {g ∈ k[t] ∣ g(0) = g(1)}` be the node — the affine line with `t = 0` and `t = 1` glued — and let `B = k[t, 1/t]` be the affine line with `t = 0` removed. The morphism `f : Spec B ⟶ Spec A` is the homeomorphism described in the Stacks proof: it is bijective because the node has already glued the removed point `t = 0` to the surviving point `t = 1`, and it is submersive with geometrically connected fibres, while being neither integral nor universally submersive. Let `a = t² + t`, which lies in `A` because `a(0) = 0 = a(1)` in characteristic `2`, and let `T = Spec A[z]/(z² + z + a)`, the connected étale double cover of `Spec A` — étale because the derivative of `z² + z + a` in `z` is the unit `1`. Take `F = h_T`, the functor of points of `T`. Then `Γ(S, F)` is EMPTY: a root of `z² + z + a` in `k[t]` is `t` or `t + 1`, and neither takes the same value at `0` and at `1`, so neither lies in `A`. But `Γ(X, f⁻¹F)` has TWO elements, `t` and `t + 1`, both of which lie in `B`. So the claimed equality `Γ(S, F) = Γ(X, f⁻¹F)` fails, and the base change `X ×_S T ⟶ T` is a disjoint union of two copies of `X` mapping bijectively but not homeomorphically onto `T`, which is exactly the step of the source proof that submersivity alone does not license. ## Main results * `Stacks.Etal
<<<<< END library documentation on tag 0EZK, from SubmersiveSections.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZK, from SubmersiveSections.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0EZK.** For `f` universally submersive with geometrically connected fibres, the *canonical* comparison `Γ(S, F) ⟶ Γ(X, f⁻¹F)` is an isomorphism, naturally in the sheaf `F`. This is the form in which the source asserts the tag — it says "there is a canonical map `Γ(S, F) → Γ(X, f⁻¹F)`" and then that it is injective and surjective — and it is strictly stronger than the bare existence of an isomorphism of global-sections functors, which would not say that the isomorphism is restriction of sections. **Stacks erratum.** The hypothesis stated here is the corrected one; `Stacks.EtaleCohomology.globalSectionsSmallEtaleInverseImageIso` carries the characteristic-`2` counterexample to the tag as the source writes it. -/
<<<<< END library documentation on tag 0EZK, from SubmersiveSections.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZK, from SubmersiveSections.lean, module docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0EZK.** Pullback along a universally submersive morphism with geometrically connected fibres preserves global sections of every sheaf of sets on the small étale site, naturally in the sheaf. The isomorphism is the canonical comparison, which `Stacks.EtaleCohomology.isIso_globalSectionsSmallEtaleInverseImage` inverts. **Stacks erratum.** The hypothesis stated here is the corrected one. As the source writes the tag it asks only that `f` be submersive, and in that form the statement is false: the proof reduces along an étale base change, and submersivity does not survive one. The counterexample lives in characteristic `2`. Let `k` be a field of characteristic `2`, let `A = {g ∈ k[t] ∣ g(0) = g(1)}` be the node — the affine line with the two points `t = 0` and `t = 1` glued — let `B = k[t, 1/t]` be the affine line with `t = 0` removed, and let `f : Spec B ⟶ Spec A` be the homeomorphism described in the Stacks proof: it is bijective because the node has already glued the removed point `t = 0` to the surviving point `t = 1`. Take `F = h_T`, the functor of points of `T = Spec A[z]/(z² + z + a)` with `a = t² + t`, which is the connected étale double cover of `Spec A` — étale because the derivative of `z² + z + a` in `z` is the unit `1` in characteristic `2`. Then `Γ(S, F)` is EMPTY: a root of `z² + z + a` in `k[t]` is `t` or `t + 1`, and neither takes the same value at `0` and at `1`, so neither lies in `A`. But `Γ(X, f⁻¹F)` has TWO elements, `t` and `t + 1`, both of which lie in `B`. So the claimed bijection `Γ(S, F) = Γ(X, f⁻¹F)` cannot hold, and the submersive hypothesis alone does not suffice. Universal submersivity — equivalently, submersivity after every étale base change — is what the argument uses and what is assumed here; it is part of the corrected statement, not a strengthening of it. -/
<<<<< END library documentation on tag 0EZK, from SubmersiveSections.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZK, from SubmersiveSectionsEtaleBaseChange.lean, module docstring (excerpt) >>>>>
/-! # Global sections under a morphism submersive after every étale base change Let `f : X ⟶ S` have geometrically connected fibres, and suppose that for every étale morphism `g : V ⟶ S` the base change `V ×_S X ⟶ V` of `f` is submersive. Then pulling back a sheaf of sets on the small étale site of `S` to the small étale site of `X` does not change its global sections: `Γ(S, F) = Γ(X, f⁻¹F)`. This is Stacks Tag 0EZK under the exact corrected hypothesis of the Stacks erratum: the source asks only that `f` be submersive, which is not enough (see the characteristic-`2` counterexample in the docstring of `Stacks.EtaleCohomology.globalSectionsSmallEtaleInverseImageIso`). The universally submersive case is `Stacks.EtaleCohomology.isIso_globalSectionsSmallEtaleInverseImage`; the statements here assume only what the descent step of the proof consumes. The injectivity and surjectivity lemmas of `StacksFrontier.AlgebraicGeometry.EtaleCohomology.SubmersiveSections` are private there and are read here through `import all`. ## Main results * `Stacks.EtaleCohomology.isIso_globalSectionsSmallEtaleInverseImage_of_etaleBaseChange` — the canonical comparison `Γ(S, F) ⟶ Γ(X, f⁻¹F)` is an isomorphism, naturally in `F`. * `Stacks.EtaleCohomology.globalSectionsSmallEtaleInverseImageIsoOfEtaleBaseChange` — the same statement packaged as an isomorphism of global-sections functors. ## References * [Stacks Project, Tag 0EZK](https://stacks.math.columbia.edu/tag/0EZK) -/
<<<<< END library documentation on tag 0EZK, from SubmersiveSectionsEtaleBaseChange.lean, module docstring (excerpt) >>>>>

## Tag 03VQ (trace-example-commutative)

<<<<< BEGIN Stacks text as printed, tag 03VQ >>>>>
\begin{example}
\label{example-commutative}
Fix an integer $q\geq 1$
$$
\begin{matrix}
1 &
\to &
G = \widehat{\mathbf{Z}}^{(q)} &
\to &
\Gamma &
\to &
\widehat{\mathbf{Z}} &
\to &
1 \\
&
&
= \prod_{l\not \mid q} \mathbf{Z}_l &
&
F &
\mapsto &
1
\end{matrix}
$$
with $FxF^{-1} = ux$, $u \in (\widehat{\mathbf{Z}}^{(q)})^*$.
Just using the trivial modules
$\mathbf{Z}/m\mathbf{Z}$ we see
$$
q^n - (qu)^n \equiv \sum\nolimits_{d|n} d\# S_d
$$
in $\mathbf{Z}/m\mathbf{Z}$ for all $(m, q)=1$ (up to
$u \to u^{-1}$) this implies $qu = a\in \mathbf{Z}$
and $|a| < q$. The special case $a = 1$ does occur with
$$
\Gamma = \pi_1^t(\mathbf{G}_{m, \mathbf{F}_p}, \overline \eta),
\quad
\# S_1 = q - 1,
\quad\text{and}\quad
\# S_2 = \frac{(q^2-1)-(q-1)}{2}
$$
\end{example}
<<<<< END Stacks text as printed, tag 03VQ >>>>>

<<<<< BEGIN opening of the section that contains tag 03VQ >>>>>
\section{Abstract trace formula}
\label{section-abstract-trace-formula}

\noindent
Suppose given an extension of profinite groups,
$$
1 \to G \to \Gamma \xrightarrow{\deg} \widehat{\mathbf{Z}} \to 1
$$
We say $\Gamma$ {\it has an abstract trace formula} if and only if
there exist
\begin{enumerate}
\item an integer $q\geq 1$, and
\item for every $d\geq 1$ a finite set $S_d$ and for each $x\in S_d$ a
conjugacy class $F_x \in \Gamma$ with $\deg(F_x) = d$
\end{enumerate}
such that the following hold
\begin{enumerate}
\item for all $\ell$ not dividing $q$ have $\text{cd}_\ell(G)<\infty$, and
\item for all finite rings $\Lambda$ with $q\in \Lambda^*$,
for all finite projective $\Lambda$-modules $M$ with continuous
$\Gamma$-action, for all $n > 0$ we have
$$
\sum\nolimits_{d|n}d \left(
\sum\nolimits_{x \in S_d}
\text{Tr}( F_x^{n/d} |_M)
\right)
=
q^n \text{Tr}(F^n|_{M \otimes_{\Lambda[[G]]}^{\mathbf{L}}\Lambda})
$$
in $\Lambda^\natural$.
\end{enumerate}
Here $M \otimes_{\Lambda[[G]]}^{\mathbf{L}}\Lambda = LH_0(G, M)$ denotes
derived homology, and $F=1$ in $\Gamma/G = \widehat{\mathbf{Z}}$.
<<<<< END opening of the section that contains tag 03VQ >>>>>

<<<<< BEGIN library documentation on tag 03VQ, from CommutativeExampleExistence.lean, module docstring (excerpt) >>>>>
/-! # The commutative example has abstract trace formulas Let `q ≥ 1` and `Γ = Ẑ^{(q)} ⋊ Ẑ`, where `1 ∈ Ẑ` acts on `G = Ẑ^{(q)}` by multiplication by a unit `u`. We show that `Γ` *has an abstract trace formula* in the sense of [Stacks, Section 03VO] in the two cases singled out by [Stacks, Tag 03VQ]: * `u = 1`, with all the sets `S_d` empty: then `qu = q`, so the bound `|a| < q` asserted by the source fails, and the corrected statement `Stacks.TraceFormula.commutativeExample_integrality` is sharp; * `u = q⁻¹` (`a = qu = 1`), with `S_d` the orbits of exact size `d` of multiplication by `q` on `ℤ/(q^d - 1)` (the closed points of degree `d` of `𝐆_m` over a field with `q` elements). The first condition of an abstract trace formula, `cd_ℓ(G) < ∞`, holds for every `ℓ`: the continuous cohomology of `Ẑ^{(q)}` with torsion coefficients vanishes in degrees `≥ 2` (`Stacks.GroupCohomology.hasPrimeBase_of_procyclic`). The trace formula itself comes from the computation `Tr(γ | LH₀(G, M)) = Tr(γ | M) - Σ_{j < v} Tr(σ^{-j} γ | M)` of `Stacks.GroupHomology.Procyclic.perfectDerivedTrace_derivedCoinvariantsAction`. ## Main results * `Stacks.TraceFormula.hasFiniteCohomologicalDimensionAt_of_continuousMulEquiv`: `cd_ℓ < ∞` for a group isomorphic to `Ẑ^{(q)}`. * `Stacks.TraceFormula.commutativeExample_hasAbstractTraceFormula_one`: the case `u = 1`. ## References * [Stacks Project, Tag 03VQ](https://stacks.math.columbia.edu/tag/03VQ) * [Stacks Project, Section 03VO](https://stacks.math.columbia.edu/tag/03VO) -/
<<<<< END library documentation on tag 03VQ, from CommutativeExampleExistence.lean, module docstring (excerpt) >>>>>

## Tag 01YI (coherent-lemma-property)

<<<<< BEGIN Stacks text as printed, tag 01YI >>>>>
\begin{lemma}
\label{lemma-property}
Let $X$ be a Noetherian scheme.
Let $\mathcal{P}$ be a property of coherent sheaves on $X$ such that
\begin{enumerate}
\item For any short exact sequence of coherent sheaves if two
out of three of them have property $\mathcal{P}$ then so does the
third.
\item For every integral closed subscheme $Z \subset X$
with generic point $\xi$ there exists
some coherent sheaf $\mathcal{G}$ such that
\begin{enumerate}
\item $\text{Supp}(\mathcal{G}) = Z$,
\item $\mathcal{G}_\xi$ is annihilated by $\mathfrak m_\xi$,
\item $\dim_{\kappa(\xi)} \mathcal{G}_\xi = 1$, and
\item property $\mathcal{P}$ holds for $\mathcal{G}$.
\end{enumerate}
\end{enumerate}
Then property $\mathcal{P}$ holds for every coherent sheaf
on $X$.
\end{lemma}
<<<<< END Stacks text as printed, tag 01YI >>>>>

<<<<< BEGIN opening of the section that contains tag 01YI >>>>>
\section{Devissage of coherent sheaves}
\label{section-devissage}

\noindent
Let $X$ be a Noetherian scheme. Consider an integral closed subscheme
$i : Z \to X$. It is often convenient to consider coherent sheaves of
the form $i_*\mathcal{G}$ where $\mathcal{G}$ is a coherent sheaf on
$Z$. In particular we are interested in these sheaves when $\mathcal{G}$
is a torsion free rank $1$ sheaf. For example $\mathcal{G}$ could be
a nonzero sheaf of ideals on $Z$, or even more specifically
$\mathcal{G} = \mathcal{O}_Z$.

\medskip\noindent
Throughout this section we will use that a coherent sheaf is the
same thing as a finite type quasi-coherent sheaf and that a
quasi-coherent subquotient of a coherent sheaf is coherent, see
Section \ref{section-coherent-sheaves}.
The support of a coherent sheaf is closed, see
Modules, Lemma \ref{modules-lemma-support-finite-type-closed}.
<<<<< END opening of the section that contains tag 01YI >>>>>

<<<<< BEGIN library documentation on tag 01YI, from Basic.lean, comment on the tag attribute (excerpt) >>>>>
corrected: the source statement is false on the empty scheme, where condition (2) is vacuous and the identically false property satisfies both hypotheses, so `P` on the zero module is added
<<<<< END library documentation on tag 01YI, from Basic.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 01YI, from Basic.lean, comment on the tag attribute (excerpt) >>>>>
corrected: the source statement is false on the empty scheme, where condition (2) is vacuous and the identically false property satisfies both hypotheses, so the existence of one integral closed subscheme is added
<<<<< END library documentation on tag 01YI, from Basic.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 01YI, from GenericStalkCriterion.lean, declaration docstring (excerpt) >>>>>
/-- **[Stacks, Tag 01YI].** Let `X` be a nonempty Noetherian scheme and let `P` be a property of coherent `𝒪_X`-modules such that 1. for a short exact sequence of coherent modules, if two out of three have `P` then so does the third, and 2. every integral closed subscheme `i : Z ⟶ X` with generic point `ξ` carries some coherent module `𝒢` with `Supp 𝒢` the range of `i`, with `𝒢_ξ` annihilated by `𝔪_ξ` and of length one over `𝒪_{X,ξ}`, and with `P 𝒢`. Then `P` holds on every coherent `𝒪_X`-module. Nonemptiness cannot be dropped: on the empty Noetherian scheme hypotheses (1) and (2) hold for `P := fun _ => False`, while the zero module is coherent. -/
<<<<< END library documentation on tag 01YI, from GenericStalkCriterion.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 01YI, from Basic.lean, declaration docstring (excerpt) >>>>>
/-- **The dévissage criterion of [Stacks, Tag 01YI], with the zero module added to its hypotheses.** On a Noetherian scheme `X`, a property `P` of coherent modules which holds for the zero module, propagates along a short exact sequence of coherent modules from any two of its terms to the third, and holds for one coherent module supported exactly on each integral closed subscheme with generic stalk killed by the maximal ideal there and of length one over it, holds for every coherent module. The criterion of [Stacks, Tag 01YG] reduces this to the direct images of quasi-coherent ideals on integral closed subschemes, which is `pushforward_ideal_property_of_genericRankOne`. The hypothesis on the zero module cannot be dropped: on the empty scheme, which is Noetherian and has no integral closed subscheme, the identically false property satisfies the other two hypotheses. -/
<<<<< END library documentation on tag 01YI, from Basic.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 01YI, from Basic.lean, declaration docstring (excerpt) >>>>>
/-- **The dévissage criterion of [Stacks, Tag 01YI], with one integral closed subscheme added to its hypotheses.** On a Noetherian scheme carrying at least one integral closed subscheme, a property `P` of coherent modules satisfying conditions (1) and (2) of [Stacks, Tag 01YI] holds for every coherent module. Condition (2) at that one subscheme produces a coherent module for which `P` holds, and condition (1) then carries `P` to the zero module, so the hypothesis of `property_of_genericRankOne` is met. The added hypothesis is implied by `Nonempty X` and implies it, and it cannot be dropped: on the empty scheme the identically false property satisfies conditions (1) and (2) and fails for the coherent zero module. -/
<<<<< END library documentation on tag 01YI, from Basic.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 01YI, from Basic.lean, module docstring (excerpt) >>>>>
coherent ideals off the integral closed subschemes whose range is the given closed set. Taking the motive at the *equality* `Set.range i.base = C` rather than at an inclusion is what makes the inductive hypothesis apply to a strictly smaller subscheme with `rfl`. **The generic point is taken on the image rather than on the source.** A term `genericPoint Z` needs an `IrreducibleSpace Z` instance, which `IsIntegral Z` supplies only through a lemma and so is unavailable while a signature is being elaborated. `Stacks.AlgebraicGeometry.CoherentDevissageGlue.isGenericPoint_toImage_genericPoint` instead produces a point of `X` together with the proof that it is a generic point of `Set.range i.base`, and condition (2) is therefore stated for every generic point of that range. Since a scheme is sober the generic point of an irreducible closed subset is unique, so this is the same condition as the source's. **Every hypothesis is in the signature of a `theorem`.** There is no section variable and no statement-carrying definition here, so the printed type of each result below is its full content. **`dim_{κ(ξ)} 𝒢_ξ = 1` is `Module.length` one of the stalk over the local ring at `ξ`.** This is the spelling of [Stacks, Tag 01YH], whose own notes record why the two agree: annihilation by `𝔪_ξ` makes the stalk a `κ(ξ)`-vector space, and its length is then its dimension. Condition (2) is stated here exactly as that criterion consumes it, so no translation intervenes. ### [Stacks, Tag 01YI] is false as stated, and is carried here in its corrected forms *The conclusion of 01YI does not follow from its two stated hypotheses.* Let `X` be the empty scheme — `Spec` of the zero ring, which is Noetherian — and let `P` be the identically false property. An integral scheme is irreducible and hence nonempty, so `X` has no integral closed subscheme and condition (2) holds vacuously; `P` never holds, so the antecedent of condition (1) is never met and (1) holds too. The zero module is coherent, and `P` fails for it. What the two results above add to (1) and (2) is exactly what repairs this, in the two inequivalent ways: `P` on the zero module, which is also the hypothesis the project's statement of [Stacks, Tag 01YG] adds for the same reason, or the existence of one integral closed subscheme, which is the weaker of the two and is implied by `Nonempty X`. Both are strengthenings of the source's hypotheses, so neither statement is literally the source's; each carries the tag with the correction named in its attribute. Narrowing `property_of_genericRankOne_of_exists_isIntegral` to `[Nonempty X]`, which is as close to the source as a true statement reaches, needs a reduced induced closed subscheme structure on the closure of a point. Two declarations would supply it and neither exists at this pin: `AlgebraicGeometry.Scheme.IdealSheafData.isReduced_subscheme_vanishingIdeal`, reducedness of `(Scheme.IdealSheafData.vanishingIdeal Z).subscheme` for a closed `Z`, which with `AlgebraicGeometry.isIntegral_of_irreducibleSpace_of_isReduced` would make the reduced closure of a point an integral closed subscheme; or an existence statement for a closed point of a nonempty Noetherian schem
<<<<< END library documentation on tag 01YI, from Basic.lean, module docstring (excerpt) >>>>>

## Tag 01FG (cohomology-section-alternating-cech)

<<<<< BEGIN Stacks text as printed, tag 01FG (the tag is a whole section; its first 7000 characters) >>>>>
\section{The alternating {\v C}ech complex}
\label{section-alternating-cech}

\noindent
This section compares the {\v C}ech complex with the alternating {\v C}ech
complex and some related complexes.

\medskip\noindent
Let $X$ be a topological space. Let $\mathcal{U} : U = \bigcup_{i \in I} U_i$
be an open covering. For $p \geq 0$ set
$$
\check{\mathcal{C}}_{alt}^p(\mathcal{U}, \mathcal{F})
=
\left\{
\begin{matrix}
s \in  \check{\mathcal{C}}^p(\mathcal{U}, \mathcal{F})
\text{ such that }
s_{i_0 \ldots i_p} = 0 \text{ if } i_n = i_m \text{ for some } n \not = m\\
\text{ and }
s_{i_0\ldots i_n \ldots i_m \ldots i_p}
=
-s_{i_0\ldots i_m \ldots i_n \ldots i_p}
\text{ in any case.}
\end{matrix}
\right\}
$$
We omit the verification that the differential $d$ of
Equation (\ref{equation-d-cech}) maps
$\check{\mathcal{C}}^p_{alt}(\mathcal{U}, \mathcal{F})$ into
$\check{\mathcal{C}}^{p + 1}_{alt}(\mathcal{U}, \mathcal{F})$.

\begin{definition}
\label{definition-alternating-cech-complex}
Let $X$ be a topological space. Let $\mathcal{U} : U = \bigcup_{i \in I} U_i$
be an open covering. Let $\mathcal{F}$ be an abelian presheaf on $X$.
The complex $\check{\mathcal{C}}_{alt}^\bullet(\mathcal{U}, \mathcal{F})$
is the {\it alternating {\v C}ech complex} associated to $\mathcal{F}$ and the
open covering $\mathcal{U}$.
\end{definition}

\noindent
Hence there is a canonical morphism of complexes
$$
\check{\mathcal{C}}_{alt}^\bullet(\mathcal{U}, \mathcal{F})
\longrightarrow
\check{\mathcal{C}}^\bullet(\mathcal{U}, \mathcal{F})
$$
namely the inclusion of the alternating {\v C}ech complex into the
usual {\v C}ech complex.

\medskip\noindent
Suppose our covering $\mathcal{U} : U = \bigcup_{i \in I} U_i$ comes
equipped with a total ordering $<$ on $I$. In this case, set
$$
\check{\mathcal{C}}_{ord}^p(\mathcal{U}, \mathcal{F})
=
\prod\nolimits_{(i_0, \ldots, i_p) \in I^{p + 1}, i_0 < \ldots < i_p}
\mathcal{F}(U_{i_0\ldots i_p}).
$$
This is an abelian group. For
$s \in \check{\mathcal{C}}_{ord}^p(\mathcal{U}, \mathcal{F})$ we denote
$s_{i_0\ldots i_p}$ its value in $\mathcal{F}(U_{i_0\ldots i_p})$.
We define
$$
d : \check{\mathcal{C}}_{ord}^p(\mathcal{U}, \mathcal{F})
\longrightarrow
\check{\mathcal{C}}_{ord}^{p + 1}(\mathcal{U}, \mathcal{F})
$$
by the formula
$$
d(s)_{i_0\ldots i_{p + 1}}
=
\sum\nolimits_{j = 0}^{p + 1}
(-1)^j
s_{i_0\ldots \hat i_j \ldots i_{p + 1}}|_{U_{i_0\ldots i_{p + 1}}}
$$
for any $i_0 < \ldots < i_{p + 1}$. Note that this formula is identical
to Equation (\ref{equation-d-cech}).
It is straightforward to see that $d \circ d = 0$. In other words
$\check{\mathcal{C}}_{ord}^\bullet(\mathcal{U}, \mathcal{F})$ is a complex.

\begin{definition}
\label{definition-ordered-cech-complex}
Let $X$ be a topological space.
Let $\mathcal{U} : U = \bigcup_{i \in I} U_i$ be an open covering.
Assume given a total ordering on $I$.
Let $\mathcal{F}$ be an abelian presheaf on $X$.
The complex $\check{\mathcal{C}}_{ord}^\bullet(\mathcal{U}, \mathcal{F})$
is the {\it ordered {\v C}ech complex} associated to $\mathcal{F}$, the
open covering $\mathcal{U}$ and the given total ordering on $I$.
\end{definition}

\noindent
This complex is sometimes called the alternating {\v C}ech complex.
The reason is that there is an obvious comparison map between
the ordered {\v C}ech complex and the alternating {\v C}ech complex.
Namely, consider the map
$$
c :
\check{\mathcal{C}}_{ord}^\bullet(\mathcal{U}, \mathcal{F})
\longrightarrow
\check{\mathcal{C}}^\bullet(\mathcal{U}, \mathcal{F})
$$
given by the rule
$$
c(s)_{i_0\ldots i_p} =
\left\{
\begin{matrix}
0 &
\text{if} &
i_n = i_m \text{ for some } n \not = m\\
\text{sgn}(\sigma) s_{i_{\sigma(0)}\ldots i_{\sigma(p)}} &
\text{if} &
i_{\sigma(0)} < i_{\sigma(1)} < \ldots < i_{\sigma(p)}
\end{matrix}
\right.
$$
Here $\sigma$ denotes a permutation of $\{0, \ldots, p\}$ and
$\text{sgn}(\sigma)$ denotes its sign. The alternating and ordered
{\v C}ech complexes are often identified in the literature via the map
$c$. Namely we have the following easy lemma.

\begin{lemma}
\label{lemma-ordered-alternating}
Let $X$ be a topological space.
Let $\mathcal{U} : U = \bigcup_{i \in I} U_i$ be an open covering.
Assume $I$ comes equipped with a total ordering.
The map $c$ is a morphism of complexes. In fact it induces
an isomorphism
$$
c : \check{\mathcal{C}}_{ord}^\bullet(\mathcal{U}, \mathcal{F})
\to \check{\mathcal{C}}_{alt}^\bullet(\mathcal{U}, \mathcal{F})
$$
of complexes.
\end{lemma}

\begin{proof}
Omitted.
\end{proof}

\noindent
There is also a map
$$
\pi :
\check{\mathcal{C}}^\bullet(\mathcal{U}, \mathcal{F})
\longrightarrow
\check{\mathcal{C}}_{ord}^\bullet(\mathcal{U}, \mathcal{F})
$$
which is described by the rule
$$
\pi(s)_{i_0\ldots i_p} = s_{i_0\ldots i_p}
$$
whenever $i_0 < i_1 < \ldots < i_p$.

\begin{lemma}
\label{lemma-project-to-ordered}
Let $X$ be a topological space.
Let $\mathcal{U} : U = \bigcup_{i \in I} U_i$ be an open covering.
Assume $I$ comes equipped with a total ordering.
The map $\pi : \check{\mathcal{C}}^\bullet(\mathcal{U}, \mathcal{F})
\to \check{\mathcal{C}}_{ord}^\bullet(\mathcal{U}, \mathcal{F})$
is a morphism of complexes. It induces an isomorphism
$$
\pi : \check{\mathcal{C}}_{alt}^\bullet(\mathcal{U}, \mathcal{F})
\to \check{\mathcal{C}}_{ord}^\bullet(\mathcal{U}, \mathcal{F})
$$
of complexes which is a left inverse to the morphism $c$.
\end{lemma}

\begin{proof}
Omitted.
\end{proof}

\begin{remark}
\label{remark-compared-ordered-complexes}
This means that if we have two total orderings $<_1$ and $<_2$ on
the index set $I$, then we get an isomorphism of complexes
$\tau = \pi_2 \circ c_1 :
\check{\mathcal{C}}_{ord\text{-}1}(\mathcal{U}, \mathcal{F}) \to
\check{\mathcal{C}}_{ord\text{-}2}(\mathcal{U}, \mathcal{F})$.
It is clear that
$$
\tau(s)_{i_0 \ldots i_p} =
\text{sign}(\sigma) s_{i_{\sigma(0)} \ldots i_{\sigma(p)}}
$$
where $i_0 <_1 i_1 <_1 \ldots <_1 i_p$ and
$i_{\sigma(0)} <_2 i_{\sigma(1)} <_2 \ldots <_2 i_{\sigma(p)}$.
This is the sense in which the ordered {\v C}ech complex is independent
of the chosen total ordering.
\end{remark}

\begin{lemma}
\label{lemma-alternating-usual}
Let $X$ be a topological space.
Let $\mathcal{U} : U = \bigcup_{i \in I} U_i$ be an open covering.
Assume $I$ comes equipped with a total ordering.
The map $c \circ \pi$ is homotopic to the identity on
$\check{\mathcal{C}}^\bullet(\mathcal{U}, \mathcal{F})$.
In particular the inclusion map
$\check{\mathcal{C}}_{alt}^\bullet(\mathcal{U}, \mathcal{F}) \to
\check{\mathcal{C}}^\bullet(\mathcal{U}, \mathcal{F})$
is a homotopy equivalence.
\end{lemma}

\begin{proof}
For any multi-index $(i_0, \ldots, i_p) \in I^{p + 1}$ there exists
a unique permutation $\sigma : \{0, \ldots, p\} \to \{0, \ldots, p\}$
such that
$$
i_{\sigma(0)} \leq i_{\sigma(1)} \leq \ldots \leq i_{\sigma(p)}
\quad
\text{and}
\quad
\sigma(j) < \sigma(j + 1)
\quad
\text{if}
\quad
i_{\sigma(j)} = i_{\sigma(j + 1)}.
$$
We denote this permutation $\sigma = \sigma^{i_0 \ldots i_p}$.

\medskip\noindent

[... cut here; the section continues ...]
<<<<< END Stacks text as printed, tag 01FG (the tag is a whole section; its first 7000 characters) >>>>>

<<<<< BEGIN opening of the section that contains tag 01FG >>>>>
(the tag is the section itself; see above)
<<<<< END opening of the section that contains tag 01FG >>>>>

<<<<< BEGIN library documentation on tag 01FG, from AlternatingCochainGroups.lean, comment on the tag attribute (excerpt) >>>>>
`d` maps `Č_alt^p` into `Č_alt^{p+1}`, the verification the source omits
<<<<< END library documentation on tag 01FG, from AlternatingCochainGroups.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 01FG, from AlternatingCochainGroups.lean, declaration docstring (excerpt) >>>>>
/-- The differential `cechD` preserves the alternating subgroup, so the latter is a subcomplex of the full Čech complex. -/
<<<<< END library documentation on tag 01FG, from AlternatingCochainGroups.lean, declaration docstring (excerpt) >>>>>

## Tag 02S6 (chow-lemma-coherent-sheaf-cross-p1)

<<<<< BEGIN Stacks text as printed, tag 02S6 >>>>>
\begin{lemma}
\label{lemma-coherent-sheaf-cross-p1}
Let $(S, \delta)$ be as in Situation \ref{situation-setup}.
Let $X$ be a scheme locally of finite type over $S$.
Let $\mathcal{F}$ be a coherent sheaf on $X \times \mathbf{P}^1$.
Let $i_0, i_\infty : X \to X \times \mathbf{P}^1$ be the closed immersion
such that $i_t(x) = (x, t)$. Denote $\mathcal{F}_0 = i_0^*\mathcal{F}$ and
$\mathcal{F}_\infty = i_\infty^*\mathcal{F}$.
Assume
\begin{enumerate}
\item $\dim_\delta(\text{Supp}(\mathcal{F})) \leq k + 1$,
\item $\dim_\delta(\text{Supp}(\mathcal{F}_0)) \leq k$,
$\dim_\delta(\text{Supp}(\mathcal{F}_\infty)) \leq k$, and
\item for any embedded associated point $\xi$ of $\mathcal{F}$ either
$\xi \not \in (X \times \mathbf{P}^1)_0 \cup (X \times \mathbf{P}^1)_\infty$
or $\delta(\xi) < k$.
\end{enumerate}
Then $[\mathcal{F}_0]_k \sim_{rat} [\mathcal{F}_\infty]_k$ as $k$-cycles on $X$.
\end{lemma}
<<<<< END Stacks text as printed, tag 02S6 >>>>>

<<<<< BEGIN opening of the section that contains tag 02S6 >>>>>
\section{Rational equivalence and the projective line}
\label{section-different-rational-equivalence}

\noindent
Let $(S, \delta)$ be as in Situation \ref{situation-setup}.
Let $X$ be a scheme locally of finite type over $S$.
Given any closed subscheme
$Z \subset X \times_S \mathbf{P}^1_S = X \times \mathbf{P}^1$
we let $Z_0$, resp.\ $Z_\infty$ be the scheme theoretic closed
subscheme $Z_0 = \text{pr}_2^{-1}(D_0)$,
resp.\ $Z_\infty = \text{pr}_2^{-1}(D_\infty)$.
Here $D_0$, $D_\infty$ are as in (\ref{equation-zero-infty}).
<<<<< END opening of the section that contains tag 02S6 >>>>>

<<<<< BEGIN library documentation on tag 02S6, from CoherentFibreComparison.lean, comment on the tag attribute (excerpt) >>>>>
all three hypotheses and the conclusion, with hypothesis (3) quantified over every associated point of F, as the source's own proof of this lemma uses it ('since ξ is not an associated point of F by assumption (3)'). The published statement of the tag quantifies (3) over the embedded associated points only; that reading is false, by the counterexample in the module documentation, so it is not what is registered here
<<<<< END library documentation on tag 02S6, from CoherentFibreComparison.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 02S6, from CoherentFibreComparison.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Tag 02S6.** For a coherent sheaf `F` on `X ×_S 𝐏¹_S` whose support has relative dimension at most `k + 1`, whose two fibres have delta-dimension at most `k`, and each of whose associated points either misses both distinguished sections or has relative dimension below `k`, the cycles `[F₀]_k` and `[F_∞]_k` of the two fibres are rationally equivalent. The two inputs are `Stacks.Chow.coherentFibreCycleDecompositionRule`, the claim in the source's proof, and `Stacks.Chow.familyFibreDifferencesRationallyEquivalentToZero`, Tag 02S4 part (3). -/
<<<<< END library documentation on tag 02S6, from CoherentFibreComparison.lean, declaration docstring (excerpt) >>>>>

## Tag 00YA (sites-lemma-point-site-topos)

<<<<< BEGIN Stacks text as printed, tag 00YA >>>>>
\begin{lemma}
\label{lemma-point-site-topos}
Let $\mathcal{C}$ be a site.
\begin{enumerate}
\item Let $p$ be a point of the site $\mathcal{C}$.
Then the pair of functors $(p_*, p^{-1})$ introduced
above define a morphism of topoi
$\Sh(pt) \to \Sh(\mathcal{C})$.
\item Let $p = (p_*, p^{-1})$
be a point of the topos $\Sh(\mathcal{C})$.
Then the functor $u : U \mapsto p^{-1}(h_U^\#)$ gives
rise to a point $p'$ of the site $\mathcal{C}$
whose associated morphism of topoi $(p'_*, (p')^{-1})$
is equal to $p$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 00YA >>>>>

<<<<< BEGIN opening of the section that contains tag 00YA >>>>>
\section{Points}
\label{section-points}
<<<<< END opening of the section that contains tag 00YA >>>>>

<<<<< BEGIN library documentation on tag 00YA, from Topos.lean, module docstring (excerpt) >>>>>
f the site (Stacks 00YA (1)). * `CategoryTheory.GrothendieckTopology.Point.sheafFiberComparison`: the canonical comparison from the stalk functor, sending a germ represented by `(U, x, σ)` to the image of `x` under the map induced by `σ : h_U^# ⟶ F` (Stacks 00YA (2)). ## Main results * `PointOfTopos.exists_sitePoint_fiber_eq`: the functor `U ↦ p⁻¹(h_U^#)` is, on the nose, the fiber functor of a site point (Stacks 00YA (2)). * `PointOfTopos.isIso_sheafFiberComparison`: the canonical comparison identifies the reconstructed stalk functor with `p.inverseImage` (Stacks 00YA (2)). * `PointOfTopos.isIso_conjugate_sheafFiberComparison`: the adjoint mate of that comparison identifies `p.pushforward` with the reconstructed skyscraper functor (Stacks 00YA (2)). ### Stacks 05UY Stacks 05UY lists eight properties of `p_* : Set ⥤ Sh(C)` for `p` a point of the topos `Sh(C)`. Seven of them are proved here, for an arbitrary point of an arbitrary topos, in the form `PointOfTopos.*_pushforward`: 1. it commutes with arbitrary limits (`preservesLimitsOfSize_pushforward`); 2. it is left exact (`preservesFiniteLimits_pushforward`); 3. it is faithful (`faithful_pushforward`); 4. it transforms surjections into surjections (`preservesEpimorphisms_pushforward`); 5. it reflects injections (`reflectsMonomorphisms_pushforward`); 6. it reflects surjections (`reflectsEpimorphisms_pushforward`); 7. it reflects isomorphisms (`reflectsIsomorphisms_pushforward`). The eighth, "it commutes with coequalizers", is false as stated (`Point.not_preservesCoequalizers_pushforward_pointOfTopos_pointBot`, below); its corrected form, that `p_*` commutes with the coequalizer of a pair which is an equivalence relation on its target, is `preservesColimit_pushforward_of_equivalence`. Both are in `StacksFrontier/CategoryTheory/Sites/Point/ToposCoequalizer.lean`. As in `StacksFrontier/CategoryTheory/Sites/Subtopos/ClosedImmersion.lean`, "injection", "surjection" and "isomorphism" of sheaves are rendered as monomorphism, epimorphism and isomorphism. ## Implementation notes In Stacks 00YA (2), equality of points of the topos is expressed by the canonical comparison isomorphism of inverse image functors and its adjoint mate on pushforwards. The comparison is defined for any functor on sheaves and any natural transformation on the fiber functors; `sheafFiberComparison_toPresheafFiber` gives its formula on germs. For a topos point and an isomorphism of fiber functors, the comparison and its mate are isomorphisms. Thus the identifications respect the given adjunctions, rather than merely identifying their underlying functors independently. The reconstruction uses `Sheaf.sheafifiedYoneda`, whose sheaves take values in `Type (max u v)` for a category with object universe `u` and morphism universe `v`. Thus both universes of the site remain arbitrary, and the category of elements of the reconstructed fiber is small in the universe of sets. No smallness restriction is added to the forward construction. The comparison is built first on the composite `sheafToPresheaf J _ ⋙ Φ.presheafFiber`, as `Point.presheafFiberComparison`, and only then transported to `Φ.sheafFiber`, which is that composite by definition
<<<<< END library documentation on tag 00YA, from Topos.lean, module docstring (excerpt) >>>>>

## Tag 04LP (more-groupoids-lemma-groupoid-on-field-homogeneous)

<<<<< BEGIN Stacks text as printed, tag 04LP >>>>>
\begin{lemma}
\label{lemma-groupoid-on-field-homogeneous}
Let $S$ be a scheme. Let $(U, R, s, t, c)$ be a groupoid scheme
over $S$. Assume $U = \Spec(k)$ with $k$ a field.
For any points $r, r' \in R$ there exists a field extension
$k'/k$ and points
$r_1, r_2 \in R \times_{s, \Spec(k)} \Spec(k')$
and a diagram
$$
\xymatrix{
R &
R \times_{s, \Spec(k)} \Spec(k')
\ar[l]_-{\text{pr}_0} \ar[r]^\varphi &
R \times_{s, \Spec(k)} \Spec(k')
\ar[r]^-{\text{pr}_0} &
R
}
$$
such that $\varphi$ is an isomorphism of schemes over $\Spec(k')$,
we have $\varphi(r_1) = r_2$, $\text{pr}_0(r_1) = r$, and
$\text{pr}_0(r_2) = r'$.
\end{lemma}
<<<<< END Stacks text as printed, tag 04LP >>>>>

<<<<< BEGIN opening of the section that contains tag 04LP >>>>>
\section{Properties of groupoids on fields}
\label{section-properties-groupoids-on-fields}

\noindent
A ``groupoid on a field'' indicates a groupoid scheme $(U, R, s, t, c)$
where $U$ is the spectrum of a field. It does {\bf not} mean that
$(U, R, s, t, c)$ is defined over a field, more precisely, it does
{\bf not} mean that the morphisms $s, t : R \to U$ are equal.
Given any field $k$, an abstract group $G$ and a group homomorphism
$\varphi : G \to \text{Aut}(k)$ we obtain a groupoid scheme
$(U, R, s, t, c)$ over $\mathbf{Z}$ by setting
\begin{align*}
U & = \Spec(k) \\
R & = \coprod\nolimits_{g \in G} \Spec(k) \\
s & = \coprod\nolimits_{g \in G} \Spec(\text{id}_k) \\
t & = \coprod\nolimits_{g \in G} \Spec(\varphi(g)) \\
c & = \text{composition in }G
\end{align*}
This example still is a groupoid scheme over $\Spec(k^G)$.
Hence, if $G$ is finite, then $U = \Spec(k)$ is finite over
$\Spec(k^G)$.
In some sense our goal in this section is to show that suitable
finiteness conditions on $s, t$ force any groupoid on a field
to be defined over a finite index subfield $k' \subset k$.

\medskip\noindent
If $k$ is a field and $(G, m)$ is a group scheme over $k$ with structure
morphism $p : G \to \Spec(k)$, then $(\Spec(k), G, p, p, m)$
is an example of a groupoid on a field (and in this case of course the whole
structure is defined over a field). Hence this section can be viewed as the
analogue of
Groupoids, Section \ref{groupoids-section-properties-group-schemes-field}.
<<<<< END opening of the section that contains tag 04LP >>>>>

<<<<< BEGIN library documentation on tag 04LP, from FieldExtensionFiber.lean, comment on the tag attribute (excerpt) >>>>>
corrected form: the printed statement, with one base change on both sides of the isomorphism, is false (refuted by Stacks.Groupoids.not_groupoidOnFieldHomogeneousStatement); this is what its proof via 02YF (1), (2) establishes, with two embeddings of k into k'
<<<<< END library documentation on tag 04LP, from FieldExtensionFiber.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 04LP, from FieldExtensionFiber.lean, declaration docstring (excerpt) >>>>>
to one another, after extending `k`, by an isomorphism between two base changes of the arrow scheme along the source map. ## Main definitions No new definitions are introduced. ## Main results * `Stacks.Groupoids.GroupoidScheme.exists_fieldExtension_sourceFiber_iso_mapping_points` gives the field extension, the two lifted points, and the isomorphism carrying one to the other. ## Implementation notes The identification of the object scheme with `Spec k` is expressed by an isomorphism, and the source fibre after extension to `k'` is represented by a scheme pullback equipped with its canonical object of the over-category of `Spec k'`; so the isomorphism in the conclusion is literally an isomorphism over `Spec k'`. Tag 04LP is declared in the source to be the special case `U = Spec k` of parts (1) and (2) of Tag 02YF, and that is what is proved here. Tag 02YF produces a field `k'` carrying *two* embeddings of the residue field of the base point — one induced by the target map and one by the source map of a chosen arrow — and an isomorphism between the two corresponding base changes. The displayed diagram of 04LP writes both base changes as `R ×_{s, Spec k} Spec k'`, which tacitly identifies the two embeddings; since `U` has a single point both embeddings are `k`-algebra structures on `k'`, but the argument of 02YF does not make them equal, so the two base changes are kept apart here and the conclusion is an isomorphism between them rather than an automorphism of one. This is the corrected form of Tag 04LP. As printed, with one base change on both sides, the statement is false: `Stacks.Groupoids.not_groupoidOnFieldHomogeneousStatement` refutes it with the coarse groupoid of `Spec ℚ(T)` over `Spec ℚ` (see `StacksFrontier/AlgebraicGeometry/Groupoids/FieldExtensionCounterexample.lean`). The chosen arrow is obtained from the upper cartesian square of the composition diagram (Tag 02YE): its first projection is the first point and its composite is the second. The two base changes are then exhibited by pasting the pullback square of the second projection along `Spec k' ⟶ R` onto the two lower cartesian squares, which avoids the scheme-theoretic fibre machinery entirely: the fibre of the source map over the unique point of `U` is all of `R`. ## References * [Stacks Project, Tag 02YE](https://stacks.math.columbia.edu/tag/02YE) * [Stacks Project, Tag 02YF](https://stacks.math.columbia.edu/tag/02YF) * [Stacks Project, Tag 04LP](https://stacks.math.columbia.edu/tag/04LP) -/
<<<<< END library documentation on tag 04LP, from FieldExtensionFiber.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 04LP, from FieldExtensionFiber.lean, declaration docstring (excerpt) >>>>>
/-- If the object scheme of a groupoid scheme is the spectrum of a field `k`, then any two points of its arrow scheme lift, after a field extension `k'/k`, to points of two base changes of the arrow scheme along the source map which are carried to one another by an isomorphism over `Spec k'`. The two base changes are taken along the two `k`-algebra structures on `k'` that Tag 02YF produces, namely the ones induced by the target and by the source of a chosen arrow. This is the corrected form of Tag 04LP: the printed form, an automorphism of a single base change, is false (`Stacks.Groupoids.not_groupoidOnFieldHomogeneousStatement`). -/
<<<<< END library documentation on tag 04LP, from FieldExtensionFiber.lean, declaration docstring (excerpt) >>>>>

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

<<<<< BEGIN library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, comment on the tag attribute (excerpt) >>>>>
the tag's statement for an arbitrary scheme `X` over the spectrum of a separably closed field, with nothing assumed of `X` and no result of the source assumed. The assumption that `g` be quasi-compact and quasi-separated is the standing convention of Section 0EZW, stated at its start for every cartesian diagram of the section, and the source's proof passes through Tag 0EZT, which assumes it; it cannot be dropped (see this file's module docstring for a counterexample with `g` not quasi-compact). The proof is the stalkwise one of Tag 0F00 specialized to `S = Spec k`: stalks at geometric points detect isomorphisms; the stalk at `x̄` is global sections over the strict henselization `Z = Spec(O^sh_{X,x̄})`; the pasting law for the base change maps of the square of `Z ⟶ X` stacked on the given square splits the base change map of the outer rectangle into `Γ(Z, ι⁻¹ β)` followed by the base change map of the square of `Z ⟶ X` over `h`; the latter is bijective on global sections by Tag 03Q9 for sheaves of sets (`isIso_Γ_map_smallEtaleSetBaseChange_strictHenselization`, `h` being quasi-compact and quasi-separated as a base change of `g`), and the former composite is bijective by the first paragraph of Tag 0EZX (`local_baseChange_compatible`) at the final object of `Z_étale`, `Z ⟶ Spec k` being flat, quasi-compact and geometrically connected (Z is local, hence connected, and connected implies geometrically connected over a separably closed field, Tag 0363). The source's reduction to `X` affine of finite type through Tags 0EZR and 0EZT is replaced by this: its limit argument is the one inside Tag 03Q9.
<<<<< END library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, declaration docstring (excerpt) >>>>>
/-- Let `k` be a separably closed field and consider a cartesian square of schemes ``` X <--h-- Y |f |e Spec k <--g-- T ``` with `g` quasi-compact and quasi-separated. Then the canonical base change map `f⁻¹ g_* F ⟶ h_* e⁻¹ F` is an isomorphism for every sheaf of sets `F` on the small étale site of `T`. Nothing is assumed of `X`. This is the complete statement of Stacks Tag 0EZY. The hypothesis that `g` be quasi-compact and quasi-separated is the standing convention of Section 0EZW, fixed at its start for every cartesian diagram of the section; the entry for 0EZY in `errata.md` records why this is not an erratum, and the module docstring gives a counterexample showing the hypothesis cannot be dropped. The finite-type siblings `Stacks.EtaleCohomology.isIso_smallEtaleSetBaseChange_of_isSepClosed_locallyOfFiniteType` and `Stacks.EtaleCohomology.isIso_smallEtaleSetBaseChange_of_isSepClosed` treat `X` locally of finite type, where no hypothesis on `g` is needed. -/
<<<<< END library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, declaration docstring (excerpt) >>>>>
f `g`, so this is Tag 03Q9 for sheaves of sets in degree zero (`Stacks.EtaleCohomology.isIso_Γ_map_smallEtaleSetBaseChange_strictHenselization`); * the outer rectangle: `Z ⟶ Spec k` is flat (the base is a field), quasi-compact (both are affine), and geometrically connected, because `Z` is the spectrum of a local ring, hence connected, and over a separably closed field connected implies geometrically connected (Tag 0363). So Tag 0A3H applies to `Z ⟶ Spec k` and to its base change `W ⟶ T`, which is the first paragraph of the proof of Tag 0EZX at the final object of `Z_étale` (`Stacks.EtaleCohomology.local_baseChange_compatible`). Hence the third, `Γ(Z, ι⁻¹ β)`, is bijective too. ## Relation to the source's proof The source reduces to `X` affine (Tag 0EZR), writes `X` as a cofiltered limit of affine schemes of finite type over `Spec k`, passes to the limit by Tag 0EZT and concludes by Tag 0EZX. The limit passage is carried out here once and for all at the strict henselization: the limit argument is the one inside Tag 03Q9 for sheaves of sets, and Tag 0EZX is applied to the local scheme `Spec(O^{sh}_{X,x̄})` directly, where its covering condition is trivial. This is the argument of Tag 0F00, specialized to `S = Spec k`. ## The hypothesis on `g` Section 0EZW of the source, which contains Tag 0EZY, fixes at its start the convention that the cartesian squares considered have `g` quasi-compact and quasi-separated, and Tag 0EZT, through which the source's proof passes, assumes it. It cannot be dropped. Let `T = ∐_{n ∈ ℕ} Spec k`, so that `g` is not quasi-compact, let `X = Spec(∏_{n ∈ ℕ} k)`, whose underlying space is the Stone-Čech compactification `βℕ`, let `F` be the constant sheaf `{0, 1}` on `T`, and let `x` be a free ultrafilter on `ℕ`. Then `Y = ∐_n X`, and the sections of `h_* e⁻¹ F` over an étale `U ⟶ X` are the sequences of locally constant functions `U → {0, 1}`, while the stalk of `f⁻¹ g_* F` at `x` is `F(T) = {0, 1}^ℕ`, mapping to the germs of constant sequences. Let `s_n` be the indicator of the closure in `βℕ` of `{m : the n-th binary digit of m is 1}`. If the germ of `(s_n)` at `x` were that of a constant sequence, then on some étale neighbourhood `U` of `x` every `s_n` would be constant; the image of `U` is open and contains a clopen neighbourhood of `x`, on which every `s_n` would then be constant, and such a neighbourhood meets `ℕ` in an infinite set (the ultrafilter is free) whose members would share all their binary digits. So the base change map is not surjective on stalks at `x`. ## Main results * `Stacks.EtaleCohomology.isIso_smallEtaleSetBaseChange_of_isSepClosed_of_quasiCompact`: for a cartesian square over `Spec k`, `k` separably closed, with `g` quasi-compact and quasi-separated, the base change map `f⁻¹ g_* F ⟶ h_* e⁻¹ F` is an isomorphism for every sheaf of sets `F` on the small étale site of `T`. ## Implementation notes The pasting is done once, in general, by `isIso_map_inverseImage_smallEtaleSetBaseChange_of_cube`, whose corners are all variables, and only then instantiated at the strict henselization. The sheaf `G = e⁻¹F` on `Y` is an explicit argument of that lemma, tied to `F` by an equation the caller closes by `rfl
<<<<< END library documentation on tag 0EZY, from PushforwardBaseChangeSepClosedFieldGeneral.lean, declaration docstring (excerpt) >>>>>

