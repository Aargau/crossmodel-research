# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0GVN, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Reader B could not decide because the source's conventions on the size of the site and on what a formal algebraic space is were not pasted. The definition and the source's remark on set theory are pasted now. Under the source's own conventions, is a directed system indexed by a set too large for the site an allowed input to the printed lemma, and is the printed lemma false for it? Or is the size proviso an artifact of working in one fixed site, which the source's conventions avoid?

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0GVN, and what the library proves instead. Say whether the documentation
makes this claim about 0GVN itself or about a neighbouring tag.

**Q2. The readers.** For each mathematical assertion in Reader A's answer and in Reader B's,
say `correct`, `wrong` or `cannot check`, with the reason. Use the material in items 2 to 4,
which they did not have.

**Q3. The decision.** Settle the point at issue. If a counterexample is involved, check that
it meets every printed hypothesis, including standing assumptions and conventions of the
source, and that it defeats the printed conclusion; give the computation. If a proof step is
involved, name the sentence and say what goes wrong there, or why nothing does.

**Q4. The correction.** Is what the library proves the natural correction, or a weaker
theorem than the source intended?

**Verdict.** End with one line, exactly in this form:

    0GVN | VERDICT | KIND | one sentence

VERDICT is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it still cannot be decided from what is pasted; say exactly what is missing;
- `not-a-claim`: the documentation does not actually say the source is wrong about this tag.

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

Keep the whole answer under about 900 words. Say what you could not check. Do not fill a gap
from memory without saying so. Do not forecast and do not propose procedure.

# 1. What the two readers had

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

# 2. The printed proof of 0GVN

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Since we take the colimit in the category of fppf sheaves, we
see that $X$ is a sheaf. Choose and fix $\lambda \in \Lambda$. Choose
a covering $\{X_{i, \lambda} \to X_\lambda\}$ as in Definition
\ref{definition-formal-algebraic-space}. In particular, we see
that $\{X_{i, \lambda, red} \to X_{\lambda, red}\}$ is an
\'etale covering by affine schemes.
For each $\mu \geq \lambda$ there exists a cartesian diagram
$$
\xymatrix{
X_{i, \lambda} \ar[r] \ar[d] & X_{i, \mu} \ar[d] \\
X_\lambda \ar[r] & X_\mu
}
$$
with \'etale vertical arrows. Namely, the \'etale morphism
$X_{i, \lambda, red} \to X_{\lambda, red} = X_{\mu, red}$
corresponds to an \'etale morphism $X_{i, \mu} \to X_\mu$
of formal algebraic spaces with $X_{i, \mu}$ an affine formal
algebraic space, see
Lemma \ref{lemma-affine-identify-affine-etale}.
The same lemma implies the base change of $X_{i, \mu}$ to $X_\lambda$
agrees with $X_{i, \lambda}$. It also follows that
$X_{i, \mu} = X_\mu \times_{X_{\mu'}} X_{i, \mu'}$ for
$\mu' \geq \mu \geq \lambda$. Set $X_i = \colim X_{i, \mu}$.
Then $X_{i, \mu} = X_i \times_X X_\mu$ (as functors).
Since any morphism $T \to X = \colim X_\mu$
from an affine (or quasi-compact) scheme $T$ maps into $X_\mu$
for some $\mu$, we see conclude that
$\colim X_{i, \mu} \to \colim X_\mu$ is \'etale.
Thus, if we can show that $\colim X_{i, \mu}$ is an affine formal
algebraic space, then the lemma holds.
Note that the morphisms $X_{i, \mu} \to X_{i, \mu'}$
are closed immersions as a base change of the closed immersion
$X_\mu \to X_{\mu'}$. Finally, the morphism
$X_{i, \mu, red} \to X_{i, \mu', red}$ is an isomorphism
as $X_{\mu, red} \to X_{\mu', red}$ is an isomorphism.
Hence this reduces us to the case discussed in
Lemma \ref{lemma-colimit-affine-formal}.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0AIM (formal-spaces-definition-formal-algebraic-space) >>>>>
\begin{definition}
\label{definition-formal-algebraic-space}
Let $S$ be a scheme. We say a sheaf $X$ on $(\Sch/S)_{fppf}$ is a
{\it formal algebraic space} if there exist a family of maps
$\{X_i \to X\}_{i \in I}$ of sheaves such that
\begin{enumerate}
\item $X_i$ is an affine formal algebraic space,
\item $X_i \to X$ is representable by algebraic spaces and \'etale,
\item $\coprod X_i \to X$ is surjective as a map of sheaves
\end{enumerate}
and $X$ satisfies a set theoretic condition
(see Remark \ref{remark-set-theoretic}). A
{\it morphism of formal algebraic spaces}
over $S$ is a map of sheaves.
\end{definition}
<<<<< END Stacks text as printed, tag 0AIM >>>>>

<<<<< BEGIN Stacks text as printed, tag 0AIS (formal-spaces-remark-set-theoretic) >>>>>
\begin{remark}
\label{remark-set-theoretic}
Let $S$ be a scheme and let $(\Sch/S)_{fppf}$ be a big fppf site as
in Topologies, Definition \ref{topologies-definition-big-small-fppf}.
As our set theoretic condition on $X$ in
Definitions \ref{definition-affine-formal-algebraic-space} and
\ref{definition-formal-algebraic-space} we take:
there exist objects $U, R$ of $(\Sch/S)_{fppf}$, a
morphism $U \to X$ which is a surjection of fppf sheaves, and
a morphism $R \to U \times_X U$ which is a surjection of fppf sheaves.
In other words, we require our sheaf to be a coequalizer of
two maps between representable sheaves.
Here are some observations which imply this notion behaves
reasonably well:
\begin{enumerate}
\item Suppose $X = \colim_{\lambda \in \Lambda} X_\lambda$
and the system satisfies conditions (1) and (2) of
Definition \ref{definition-affine-formal-algebraic-space}. Then
$U = \coprod_{\lambda \in \Lambda} X_\lambda \to X$ is a surjection
of fppf sheaves. Moreover, $U \times_X U$ is a closed subscheme
of $U \times_S U$ by Lemma \ref{lemma-diagonal-affine-formal-algebraic-space}.
Hence if $U$ is representable by an object of $(\Sch/S)_{fppf}$
then $U \times_S U$ is too (see Sets, Lemma \ref{sets-lemma-what-is-in-it})
and the set theoretic condition is satisfied. This is always the case
if $\Lambda$ is countable, see Sets, Lemma \ref{sets-lemma-what-is-in-it}.
\item Sanity check. Let $\{X_i \to X\}_{i \in I}$ be as in
Definition \ref{definition-formal-algebraic-space}
(with the set theoretic condition as formulated above)
and assume that each $X_i$ is actually an affine scheme.
Then $X$ is an algebraic space. Namely, if we choose a larger
big fppf site $(\Sch'/S)_{fppf}$ such that $U' = \coprod X_i$
and $R' = \coprod X_i \times_X X_j$ are representable by objects
in it, then $X' = U'/R'$ will be an object of the category
of algebraic spaces for this choice. Then an application of
Spaces, Lemma \ref{spaces-lemma-fully-faithful} shows that
$X$ is an algebraic space for $(\Sch/S)_{fppf}$.
\item Let $\{X_i \to X\}_{i \in I}$ be a family of maps of sheaves
satisfying conditions (1), (2), (3) of
Definition \ref{definition-formal-algebraic-space}.
For each $i$ we can pick $U_i \in \Ob((\Sch/S)_{fppf})$
and $U_i \to X_i$ which is a surjection of sheaves.
Thus if $I$ is not too large (for example countable) then
$U = \coprod U_i \to X$ is a surjection of sheaves and
$U$ is representable by an object of $(\Sch/S)_{fppf}$.
To get $R \in \Ob((\Sch/S)_{fppf})$ surjecting onto $U \times_X U$
it suffices to assume the diagonal $\Delta : X \to X \times_S X$ is not
too wild, for example this always works if the diagonal of $X$ is
quasi-compact, i.e., $X$ is quasi-separated.
\end{enumerate}
\end{remark}
<<<<< END Stacks text as printed, tag 0AIS >>>>>

<<<<< BEGIN Stacks text as printed, tag 0DEE (formal-spaces-lemma-affine-identify-affine-etale) >>>>>
\begin{lemma}
\label{lemma-affine-identify-affine-etale}
Let $S$ be a scheme. Let $X$ be an affine formal algebraic space over $S$.
Then $X_{affine, \etale}$ is equivalent to the category whose objects
are morphisms $\varphi : U \to X$ of formal algebraic spaces such that
\begin{enumerate}
\item $U$ is an affine formal algebraic space,
\item $\varphi$ is representable by algebraic spaces and \'etale.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DEE >>>>>

<<<<< BEGIN Stacks text as printed, tag 0GVM (formal-spaces-lemma-colimit-affine-formal) >>>>>
\begin{lemma}
\label{lemma-colimit-affine-formal}
Let $S$ be a scheme. Suppose given a directed set
$\Lambda$ and a system of affine formal algebraic spaces
$(X_\lambda, f_{\lambda \mu})$ over $\Lambda$ where each
$f_{\lambda \mu} : X_\lambda \to X_\mu$ is a closed immersion
inducing an isomorphism $X_{\lambda, red} \to X_{\mu, red}$.
Then $X = \colim_{\lambda \in \Lambda} X_\lambda$
is an affine formal algebraic space over $S$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GVM >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN ColimitOfFormalSpacesAdmissible.lean, module docstring >>>>>
/-!
# Stacks 0GVN for an index admitting coproducts in the site

Let `(X_λ, f_{λμ})` be a directed system of formal algebraic spaces over `S` whose transition
morphisms are closed immersions inducing isomorphisms on reductions (equivalently, by
Stacks 0GVL, representable thickenings). **Stacks 0GVN** says the colimit is a formal algebraic
space. Its proof never checks clause (4) of Definition 0AIM, the set-theoretic condition of
Remark 0AIS, for the colimit, and Remark 0AIS (1) and (3) say that this condition holds when
the index is "not too large (for example countable)". This module proves the condition for
every index `Λ` admitting coproducts in the site
(`AlgebraicGeometry.BigFppfSite.AdmitsCoproductIndex`,
an index below the cofinality of the size cutoff, which includes every countable index), and with
it the tag in that form; for an arbitrary index it proves the tag provided the colimit satisfies
the condition.

## Main results

* `AlgebraicGeometry.FormalSpace.satisfiesSetTheoreticCondition_of_admissible_cover`: a sheaf
  covered by an admissible family of sheaves satisfying the set-theoretic condition satisfies it,
  provided each kernel-pair piece over a member is dominated by an object of the site. This is
  the argument of `satisfiesSetTheoreticCondition_of_countable_atlas` with the countability used
  only through admissibility of the index.
* `AlgebraicGeometry.FormalSpace.exists_epi_pullback_pullback_snd_colimitι`: those pieces, for
  the stages of a directed colimit of formal algebraic spaces along representable thickenings,
  are represented by objects of the site. The base change of the colimit injection along a point
  is representable (`isRepresentableThickeningULift_colimitι_of_small`), and the relative product
  of two points of a formal algebraic space is representable
  (`essImage_pullback_of_isFormalAlgebraicSpace`, the representability half of Stacks 0AIP).
* `AlgebraicGeometry.FormalSpace.satisfiesSetTheoreticCondition_colimit_of_admissible`: **Remark
  0AIS** for such a colimit with an admissible index.
* `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_closedImmersions_of_admissible`:
  **Stacks 0GVN** for an admissible index.
* `isFormalAlgebraicSpace_of_colimit_closedImmersions_of_satisfiesSetTheoreticCondition`:
  **Stacks 0GVN** for an arbitrary directed index, provided the colimit satisfies the
  set-theoretic condition (the corrected form recorded in the erratum).
* `AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_closedImmersions`:
  without a bound on the index the conclusion fails, so the bound is forced.

## References

* [Stacks Project, Tag 0AIS](https://stacks.math.columbia.edu/tag/0AIS)
* [Stacks Project, Tag 0AIP](https://stacks.math.columbia.edu/tag/0AIP)
* [Stacks Project, Tag 0GVN](https://stacks.math.columbia.edu/tag/0GVN)
-/
<<<<< END ColimitOfFormalSpacesAdmissible.lean, module docstring >>>>>

<<<<< BEGIN ColimitOfFormalSpacesAdmissible.lean, declaration docstring >>>>>
/-- **Stacks 0GVN for an admissible index, from Stacks 07VS for thickenings.** The colimit of a
directed system of formal algebraic spaces along representable thickenings, indexed by a type
admitting coproducts in the site, is a formal algebraic space, given only `hthickAff`: an
algebraic space receiving a surjective closed immersion from an affine object of the site is
affine. The set-theoretic condition is
`AlgebraicGeometry.FormalSpace.satisfiesSetTheoreticCondition_colimit_of_admissible`, and the
atlas is the chart system of
`AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_of_setTheoretic`.
-/
<<<<< END ColimitOfFormalSpacesAdmissible.lean, declaration docstring >>>>>

<<<<< BEGIN ColimitOfFormalSpacesAdmissible.lean, declaration docstring >>>>>
/-- **Stacks 0GVN**, in the form its proof establishes. Let `E` be a directed system of formal
algebraic spaces over `S` whose transition morphisms are representable thickenings —
equivalently, by Stacks 0GVL, closed immersions inducing isomorphisms on reductions — indexed by
a type admitting coproducts in the site (every countable index does). Then a sheaf isomorphic to
its colimit is a formal algebraic space over `S`.

The bound is forced: the source's proof never checks the set-theoretic condition of
Definition 0AIM for the colimit, Remark 0AIS (1) and (3) give it only for an index "not too
large (for example countable)", and without a bound the conclusion is false,
`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_closedImmersions`.
The case of an index with an admissible cofinal family, which carries the registration, is
`AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_closedImmersions_of_cofinal`. -/
<<<<< END ColimitOfFormalSpacesAdmissible.lean, declaration docstring >>>>>

<<<<< BEGIN ColimitOfFormalSpacesAdmissible.lean, declaration docstring >>>>>
/-- **Stacks 0GVN, granting the set-theoretic condition.** Let `E` be a directed system of formal
algebraic spaces over `S`, indexed by an arbitrary directed set, whose transition morphisms are
representable thickenings — equivalently, by Stacks 0GVL, closed immersions inducing
isomorphisms on reductions. A sheaf `Z` isomorphic to its colimit which satisfies the
set-theoretic condition of Remark 0AIS is a formal algebraic space over `S`.

The set-theoretic condition is the only hypothesis beyond those of the source, and it cannot be
dropped
(`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_closedImmersions`).
The chart system of the source's proof is constructed from an atlas of one stage by the étale
lifting of Stacks 0DEG/0DEE and its stages are affine by Stacks 0DE8
(`AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_of_setTheoretic`, with
`AlgebraicGeometry.FormalSpace.isAffineOfSurjectiveClosedImmersion`); for an index admitting
coproducts in the site the condition is itself a theorem,
`AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_closedImmersions_of_admissible`.
-/
<<<<< END ColimitOfFormalSpacesAdmissible.lean, declaration docstring >>>>>

<<<<< BEGIN ColimitOfFormalSpacesAdmissible.lean, declaration docstring >>>>>
/-- **Without a bound on the index and without the set-theoretic condition, the conclusion of
Stacks 0GVN fails.** Over any nonempty `S`, the square-zero system of Stacks 0AIU's
counterexample (`AlgebraicGeometry.FormalSpace.sqZeroSheafDiagram`, whose stages are affine
schemes of the site and so formal algebraic spaces) has a colimit which is not a formal algebraic
space
(`AlgebraicGeometry.FormalSpace.not_satisfiesSetTheoreticCondition_colimit_sqZeroSheafDiagram`).
So neither the bound of
`AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_closedImmersions_of_admissible`
nor the set-theoretic hypothesis of
`isFormalAlgebraicSpace_of_colimit_closedImmersions_of_satisfiesSetTheoreticCondition` can be
dropped. -/
<<<<< END ColimitOfFormalSpacesAdmissible.lean, declaration docstring >>>>>

<<<<< BEGIN ColimitOfFormalSpacesCofinal.lean, module docstring >>>>>
/-!
# Stacks 0GVN for an index with an admissible cofinal family

Let `(X_λ, f_{λμ})` be a directed system of formal algebraic spaces over `S` whose transition
morphisms are closed immersions inducing isomorphisms on reductions (equivalently, by the remark
opening Section 0GVL, representable thickenings). **Stacks 0GVN** says that the colimit is a
formal algebraic space. As printed this is false: being a formal algebraic space includes the
set-theoretic condition of Remark 0AIS, which fails for the colimit of a system indexed by a set
as large as the site
(`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_closedImmersions`).

This module proves the tag, under the source's hypotheses, for every directed index having a
cofinal family whose index admits coproducts in the site
(`AlgebraicGeometry.BigFppfSite.AdmitsCoproductIndex`, which every countable index does). That is
the proviso of Remark 0AIS (1): the coproduct of (a cofinal family of) the stages is dominated by
an object of the site. The set-theoretic condition is derived, not assumed.

## Main results

* `AlgebraicGeometry.FormalSpace.satisfiesSetTheoreticCondition_colimit_of_cofinal`: Remark 0AIS
  for such a colimit.
* `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_closedImmersions_of_cofinal`:
  **Stacks 0GVN** in that form.

## References

* [Stacks Project, Tag 0AIS](https://stacks.math.columbia.edu/tag/0AIS)
* [Stacks Project, Tag 0GVN](https://stacks.math.columbia.edu/tag/0GVN)
-/
<<<<< END ColimitOfFormalSpacesCofinal.lean, module docstring >>>>>

<<<<< BEGIN ColimitOfFormalSpacesCofinal.lean, declaration docstring >>>>>
/-- **Stacks 0GVN, corrected.** Let `E` be a directed system of formal algebraic spaces over `S`
whose transition morphisms are representable thickenings (equivalently, by the remark opening
Section 0GVL, closed immersions inducing isomorphisms on reductions). Suppose the index has a
cofinal family `ι : K → Λ` whose index `K` admits coproducts in the site; every countable `K`
does, and so does `K = Λ` for a countable `Λ`. Then a sheaf isomorphic to the colimit of `E` is
a formal algebraic space over `S`.

The printed statement, with no condition on `Λ`, is false
(`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_closedImmersions`): the
colimit can fail the set-theoretic condition of Remark 0AIS that Definition 0AIM includes. The
cofinal family is the proviso of Remark 0AIS (1); under it the set-theoretic condition is
`AlgebraicGeometry.FormalSpace.satisfiesSetTheoreticCondition_colimit_of_cofinal`, and the atlas
is the chart system the source's proof constructs, from an atlas of one stage by the étale
lifting of Stacks 0DEE, with affine stages by Stacks 0DE8 (`AlgebraicGeometry.FormalSpace.`
`isFormalAlgebraicSpace_of_colimit_closedImmersions_of_satisfiesSetTheoreticCondition`). -/
<<<<< END ColimitOfFormalSpacesCofinal.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0GVN | stands | missing-hypothesis | The definition of formal algebraic space includes the set-theoretic condition, and a directed system indexed by a set larger than the site gives a colimit violating it, so a size proviso on Λ is needed.

**0GVN.** I checked a counterexample. Take T larger than the site, Λ its finite subsets, and A_λ = k ⊕ ⊕_{t∈λ} k·x_t with x_s x_t = 0. Any representable U → colim factors through fewer than |T| stages, so it misses the point x_t ↦ ε for an unused t. From memory, Remark 0AIS(1) secures the condition only when ∐X_λ is representable. This is purely set-theoretic, so its weight as an erratum is a judgment call.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0GVN | undecided | missing-hypothesis | The packet omits the size conventions needed to tell whether the alleged counterexample is an allowed diagram.

**0GVN.** The decisive question is whether an allowed directed set can lack a cofinal family small enough for the site. If the site admits coproducts indexed by every allowed \(\Lambda\), the library’s proviso holds with \(K=\Lambda\). The excerpts name a counterexample theorem but give neither its diagram nor the source’s site-size convention, so its applicability cannot be checked.
<<<<< END Reader B >>>>>
