# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0AIU, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the set-theoretic condition in the source's own definition of a formal algebraic space (0AIM, explained in Remark 0AIS) is met by the colimit of 0AIU for every directed set Lambda, or whether the printed lemma needs a bound on Lambda that it does not state.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0AIU, and what the library proves instead. Say whether the documentation
makes this claim about 0AIU itself or about a neighbouring tag.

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

    0AIU | VERDICT | KIND | CORRECTION | one sentence

VERDICT is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it still cannot be decided from what is pasted; say exactly what is missing;
- `not-a-claim`: the documentation does not actually say the source is wrong about this tag.

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

CORRECTION is a separate verdict on what the library proves instead, whatever the first
verdict was: `natural` (the right repair, or simply what the source means), `weaker` (true but
gives up more than the fault requires), `wrong` (itself false, or does not repair the fault),
`unclear` (the documentation does not say enough), `none` (no corrected statement is involved).

Keep the whole answer under about 900 words. Say what you could not check. Do not fill a gap
from memory without saying so. Do not forecast and do not propose procedure.

# 1. What the two readers had

## Tag 0AIU (formal-spaces-lemma-colimit-is-formal)

<<<<< BEGIN Stacks text as printed, tag 0AIU >>>>>
\begin{lemma}
\label{lemma-colimit-is-formal}
Let $S$ be a scheme. Suppose given a directed set
$\Lambda$ and a system of algebraic spaces $(X_\lambda, f_{\lambda \mu})$
over $\Lambda$ where each $f_{\lambda \mu} : X_\lambda \to X_\mu$ is a
thickening. Then $X = \colim_{\lambda \in \Lambda} X_\lambda$
is a formal algebraic space over $S$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0AIU >>>>>

<<<<< BEGIN opening of the section that contains tag 0AIU >>>>>
\section{Colimits of algebraic spaces along thickenings}
\label{section-global-colimits}

\noindent
A special type of formal algebraic space is one which can globally
be written as a cofiltered colimit of algebraic spaces along
thickenings as in the following lemma. We will see later
(in Section \ref{section-quasi-compact-quasi-separated})
that any quasi-compact and quasi-separated formal algebraic space
is such a global colimit.
<<<<< END opening of the section that contains tag 0AIU >>>>>

<<<<< BEGIN library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, comment on the tag attribute (excerpt) >>>>>
corrected form (errata.md, 2026-10-27, entry 0GVM, 0AIU): the printed statement is false, since for an index set large compared with the site the colimit admits no surjection from an object of the site, so it fails the set-theoretic condition of Stacks 0AIS that Definition 0AIM includes in being a formal algebraic space (AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_thickenings). The correction adds exactly that clause of the conclusion to the hypotheses, for a sheaf isomorphic to the colimit; the source's other hypotheses are unchanged and its charts are constructed in the proof
<<<<< END library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0AIU, corrected.** Let `E` be a directed system of algebraic spaces over `S` whose transition morphisms are representable thickenings. A sheaf `Z` isomorphic to `colim E` which satisfies the set-theoretic condition of Stacks 0AIS is a formal algebraic space over `S`. The set-theoretic condition cannot be dropped: without it the statement is false (`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_thickenings`). -/
<<<<< END library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, module docstring (excerpt) >>>>>
/-! # A directed colimit of algebraic spaces along thickenings is a formal algebraic space Let `S` be a scheme contained in a big fppf site `B` and `E : Λ ⥤ FppfSheaf B S hS` a directed system of algebraic spaces over `S` whose transition morphisms are representable thickenings. **Stacks 0AIU** states that `colim E` is a formal algebraic space. As printed this is false: the colimit need not satisfy the set-theoretic condition of **Stacks 0AIS**, which Definition 0AIM asks of a formal algebraic space (`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_thickenings`). This file proves the corrected statement: a sheaf isomorphic to `colim E` which satisfies the set-theoretic condition is a formal algebraic space. No other hypothesis is added. ## Main results * `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_isRepresentableThickeningULift`: the corrected Stacks 0AIU. ## Implementation notes The proof is the source's. Fix a stage `o` and pass to the cofinal up-set `{j // o ≤ j}`, over which `o` is a least element. The affine étale charts `U_k ⟶ E o` of an atlas of `E o` (`AlgebraicGeometry.FormalSpace.exists_affine_etale_charts_of_isAlgebraicSpaceULift`) are transported to every stage `E j` (`AlgebraicGeometry.FormalSpace.thickeningChart`, Stacks 05ZH), where they are affine (Stacks 07VT, thickening case), equifibered over `E` and cover each stage (`AlgebraicGeometry.FormalSpace.isLocallySurjective_sigmaDesc_thickeningChartπ_app`). Their base changes along points of a stage are bounded uniformly (`AlgebraicGeometry.FormalSpace.exists_isPullback_thickeningChartπ_app_size_le`), so the colimit of each transported chart is representable étale over the colimit (`AlgebraicGeometry.FormalSpace.isRepresentableEtale_of_etale_over_affinePoints`); hence it satisfies the set-theoretic condition and is an affine formal algebraic space by Stacks 0GVM (`AlgebraicGeometry.FormalSpace.isAffineFormalAlgebraicSpace_colimit_thickeningChart`). The chart-system criterion `AlgebraicGeometry.FormalSpace
<<<<< END library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, module docstring (excerpt) >>>>>

# 2. The printed proof of 0AIU

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Since we take the colimit in the category of fppf sheaves, we
see that $X$ is a sheaf. Choose and fix $\lambda \in \Lambda$. Choose an
\'etale covering $\{X_{i, \lambda} \to X_\lambda\}$ where $X_i$ is an affine
scheme over $S$, see Properties of Spaces, Lemma
\ref{spaces-properties-lemma-cover-by-union-affines}.
For each $\mu \geq \lambda$ there exists a cartesian diagram
$$
\xymatrix{
X_{i, \lambda} \ar[r] \ar[d] & X_{i, \mu} \ar[d] \\
X_\lambda \ar[r] & X_\mu
}
$$
with \'etale vertical arrows, see
More on Morphisms of Spaces, Theorem
\ref{spaces-more-morphisms-theorem-topological-invariance}
(this also uses that a thickening is a surjective closed immersion which
satisfies the conditions of the theorem). Moreover, these diagrams are
unique up to unique isomorphism and hence
$X_{i, \mu} = X_\mu \times_{X_{\mu'}} X_{i, \mu'}$ for
$\mu' \geq \mu$. The morphisms $X_{i, \mu} \to X_{i, \mu'}$
is a thickening as a base change of a thickening. Each $X_{i, \mu}$
is an affine scheme by Limits of Spaces, Proposition
\ref{spaces-limits-proposition-affine} and the fact that
$X_{i, \lambda}$ is affine.
Set $X_i = \colim_{\mu \geq \lambda} X_{i, \mu}$. Then $X_i$ is
an affine formal algebraic space. The morphism $X_i \to X$
is \'etale because given an affine scheme $U$ any $U \to X$
factors through $X_\mu$ for some $\mu \geq \lambda$ (details omitted).
In this way we see that $X$ is a formal algebraic space.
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

<<<<< BEGIN Stacks text as printed, tag 000R (sets-lemma-what-is-in-it) >>>>>
\begin{lemma}
\label{lemma-what-is-in-it}
Let $\alpha$ be an ordinal as in Lemma \ref{lemma-construct-category} above.
The category $\Sch_\alpha$ satisfies the following
properties:
\begin{enumerate}
\item If $X, Y, S \in \Ob(\Sch_\alpha)$, then
for any morphisms $f : X \to S$, $g : Y \to S$ the fibre
product $X \times_S Y$ in $\Sch_\alpha$ exists
and is a fibre product in the category of schemes.
\item Given any at most countable collection $S_1, S_2, \ldots$
of elements of $\Ob(\Sch_\alpha)$, the coproduct
$\coprod_i S_i$ exists in $\Ob(\Sch_\alpha)$ and
is a coproduct in the category of schemes.
\item For any $S \in \Ob(\Sch_\alpha)$ and
any open immersion $U \to S$, there exists a
$V \in \Ob(\Sch_\alpha)$ with $V \cong U$.
\item For any $S \in \Ob(\Sch_\alpha)$ and
any closed immersion $T \to S$, there exists an
$S' \in \Ob(\Sch_\alpha)$ with $S' \cong T$.
\item For any $S \in \Ob(\Sch_\alpha)$ and
any finite type morphism $T \to S$, there exists an
$S' \in \Ob(\Sch_\alpha)$ with $S' \cong T$.
\item Suppose $S$ is a scheme which has an open covering
$S = \bigcup_{i \in I} S_i$ such that there exists
a $T \in \Ob(\Sch_\alpha)$ with
(a) $\text{size}(S_i) \leq \text{size}(T)^{\aleph_0}$ for all
$i \in I$, and (b) $|I| \leq \text{size}(T)^{\aleph_0}$.
Then $S$ is isomorphic to an object of $\Sch_\alpha$.
\item For any $S \in \Ob(\Sch_\alpha)$ and
any morphism $f : T \to S$ locally of finite type such
that $T$ can be covered by at most
$\text{size}(S)^{\aleph_0}$ open affines, there exists an
$S' \in \Ob(\Sch_\alpha)$ with $S' \cong T$.
For example this holds if $T$ can be covered by at most
$|\mathbf{R}| = 2^{\aleph_0} = \aleph_0^{\aleph_0}$ open affines.
\item For any $S \in \Ob(\Sch_\alpha)$ and
any monomorphism $T \to S$ which is either locally of finite presentation
or quasi-compact, there exists an
$S' \in \Ob(\Sch_\alpha)$ with $S' \cong T$.
\item Suppose that $T \in \Ob(\Sch_\alpha)$ is
affine. Write $R = \Gamma(T, \mathcal{O}_T)$.
Then any of the following schemes is isomorphic to a scheme
in $\Sch_\alpha$:
\begin{enumerate}
\item For any ideal $I \subset R$ with completion
$R^* = \lim_n R/I^n$, the scheme $\Spec(R^*)$.
\item For any finite type $R$-algebra $R'$, the
scheme $\Spec(R')$.
\item For any localization $S^{-1}R$, the scheme $\Spec(S^{-1}R)$.
\item For any prime $\mathfrak p \subset R$, the scheme
$\Spec(\overline{\kappa(\mathfrak p)})$.
\item For any subring $R' \subset R$, the scheme
$\Spec(R')$.
\item Any scheme of finite type over a ring of cardinality at most
$|R|^{\aleph_0}$.
\item And so on.
\end{enumerate}
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 000R >>>>>

<<<<< BEGIN Stacks text as printed, tag 03FX (spaces-properties-lemma-cover-by-union-affines) >>>>>
\begin{lemma}
\label{lemma-cover-by-union-affines}
Let $S$ be a scheme.
Let $X$ be an algebraic space over $S$.
There exists a surjective \'etale morphism $U \to X$ where
$U$ is a disjoint union of affine schemes.
We may in addition assume each of these affines
maps into an affine open of $S$.
\end{lemma}
<<<<< END Stacks text as printed, tag 03FX >>>>>

<<<<< BEGIN Stacks text as printed, tag 05ZH (spaces-more-morphisms-theorem-topological-invariance) >>>>>
\begin{theorem}
\label{theorem-topological-invariance}
Let $S$ be a scheme.
Let $f : X \to Y$ be a morphism of algebraic spaces over $S$.
Assume $f$ is integral, universally injective and surjective.
The functor
$$
V \longmapsto V_X = X \times_Y V
$$
defines an equivalence of categories
$Y_{spaces, \etale} \to X_{spaces, \etale}$.
\end{theorem}
<<<<< END Stacks text as printed, tag 05ZH >>>>>

<<<<< BEGIN Stacks text as printed, tag 07VT (spaces-limits-proposition-affine) >>>>>
\begin{proposition}
\label{proposition-affine}
Let $S$ be a scheme. Let $f : X \to Y$ be a morphism of algebraic spaces
over $S$. Assume that $X$ is affine and $f$ is surjective and universally
closed\footnote{An integral morphism is universally closed, see
Morphisms of Spaces, Lemma
\ref{spaces-morphisms-lemma-integral-universally-closed}.}. Then $Y$ is affine.
\end{proposition}
<<<<< END Stacks text as printed, tag 07VT >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN ColimitOfAlgebraicSpaceThickenings.lean, module docstring >>>>>
/-!
# A directed colimit of algebraic spaces along thickenings is a formal algebraic space

Let `S` be a scheme contained in a big fppf site `B` and `E : Λ ⥤ FppfSheaf B S hS` a directed
system of algebraic spaces over `S` whose transition morphisms are representable thickenings.
**Stacks 0AIU** states that `colim E` is a formal algebraic space. As printed this is false:
the colimit need not satisfy the set-theoretic condition of **Stacks 0AIS**, which Definition
0AIM asks of a formal algebraic space
(`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_thickenings`). This
file proves the corrected statement: a sheaf isomorphic to `colim E` which satisfies the
set-theoretic condition is a formal algebraic space. No other hypothesis is added.

## Main results

* `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_isRepresentableThickeningULift`:
  the corrected Stacks 0AIU.

## Implementation notes

The proof is the source's. Fix a stage `o` and pass to the cofinal up-set `{j // o ≤ j}`, over
which `o` is a least element. The affine étale charts `U_k ⟶ E o` of an atlas of `E o`
(`AlgebraicGeometry.FormalSpace.exists_affine_etale_charts_of_isAlgebraicSpaceULift`) are
transported to every stage `E j` (`AlgebraicGeometry.FormalSpace.thickeningChart`, Stacks 05ZH),
where they are affine (Stacks 07VT, thickening case), equifibered over `E` and cover each
stage (`AlgebraicGeometry.FormalSpace.isLocallySurjective_sigmaDesc_thickeningChartπ_app`).
Their base changes along points of a stage are bounded uniformly
(`AlgebraicGeometry.FormalSpace.exists_isPullback_thickeningChartπ_app_size_le`), so the
colimit of each transported chart is representable étale over the colimit
(`AlgebraicGeometry.FormalSpace.isRepresentableEtale_of_etale_over_affinePoints`); hence it
satisfies the set-theoretic condition and is an affine formal algebraic space by Stacks 0GVM
(`AlgebraicGeometry.FormalSpace.isAffineFormalAlgebraicSpace_colimit_thickeningChart`). The
chart-system criterion `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_etaleChartSystem`
concludes.

## References

* [Stacks Project, Tag 0AIU](https://stacks.math.columbia.edu/tag/0AIU)
* [Stacks Project, Tag 0AIS](https://stacks.math.columbia.edu/tag/0AIS)
* [Stacks Project, Tag 0GVM](https://stacks.math.columbia.edu/tag/0GVM)
* [Stacks Project, Tag 0AIM](https://stacks.math.columbia.edu/tag/0AIM)
* [Stacks Project, Tag 05ZH](https://stacks.math.columbia.edu/tag/05ZH)
* [Stacks Project, Tag 07VT](https://stacks.math.columbia.edu/tag/07VT)
-/
<<<<< END ColimitOfAlgebraicSpaceThickenings.lean, module docstring >>>>>

<<<<< BEGIN ColimitOfAlgebraicSpaceThickenings.lean, declaration docstring >>>>>
/-- **Stacks 0AIU, corrected.** Let `E` be a directed system of algebraic spaces over `S` whose
transition morphisms are representable thickenings. A sheaf `Z` isomorphic to `colim E` which
satisfies the set-theoretic condition of Stacks 0AIS is a formal algebraic space over `S`.

The set-theoretic condition cannot be dropped: without it the statement is false
(`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_thickenings`). -/
<<<<< END ColimitOfAlgebraicSpaceThickenings.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0AIU | stands | missing-hypothesis | natural | For a large enough directed system of thickenings, the colimit sheaf has too many points over a fixed Artinian T to receive a surjection from any object of the site, so the set-theoretic clause of "formal algebraic space" fails.

**0AIU.** My own check: take Λ = finite subsets F of a set I far larger than the site's size bound, with X_F = Spec k[x_i : i ∈ F]/(x_i x_j). Over T = Spec k[t]/(t²), X(T) has at least |I| points. Points that lift fppf-locally to a fixed U are bounded by the number of pairs (T' → T, T' → U), which is bounded independently of I. The texts of 0AIS and 0AIM are not pasted; I rely on the library's description of the condition as a surjection from one object. Adding exactly the necessary clause is the sharp repair.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0AIU | undecided | reading | natural | The packet does not settle whether the directed index may be oversized relative to the chosen fppf site.

**0AIU.** If the site contains the disjoint union of scheme atlases for all stages, that scheme surjects onto the sheaf colimit. This defeats the proposed obstruction for such systems. The excerpt supplies neither the governing size convention nor the oversized construction. On the fixed-site reading allowing oversized systems, requiring the precise size clause of the conclusion is a natural repair.
<<<<< END Reader B >>>>>
