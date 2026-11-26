# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 081V, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the standing conventions of the Stacks Project on the size of rings and schemes already exclude the library's oversized algebra, so that the bound the library adds is an artifact of its fixed-size site and not an error in the source.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 081V, and what the library proves instead. Say whether the documentation
makes this claim about 081V itself or about a neighbouring tag.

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

    081V | VERDICT | KIND | CORRECTION | one sentence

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

# 2. The printed proof of 081V

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
This lemma is the analogue of Morphisms, Lemma
\ref{morphisms-lemma-affine-equivalence-algebras}.
Let $\mathcal{A}$ be a quasi-coherent sheaf of $\mathcal{O}_X$-algebras.
We will construct an affine morphism of algebraic spaces
$\pi : Y = \underline{\Spec}_X(\mathcal{A}) \to X$ with
$\pi_*\mathcal{O}_Y \cong \mathcal{A}$. To do this, choose a scheme
$U$ and a surjective \'etale morphism $\varphi : U \to X$. As usual
denote $R = U \times_X U$ with projections $s, t : R \to U$. Denote
$\psi : R \to X$ the composition $\psi = \varphi \circ s = \varphi \circ t$.
By the aforementioned lemma there exists an affine morphisms of schemes
$\pi_0 : V \to U$ and $\pi_1 : W \to R$ with
$\pi_{0, *}\mathcal{O}_V \cong \varphi^*\mathcal{A}$ and
$\pi_{1, *}\mathcal{O}_W \cong \psi^*\mathcal{A}$.
Since the construction is compatible with base change there exist
morphisms $s', t' : W \to V$ such that the diagrams
$$
\vcenter{
\xymatrix{
W \ar[r]_{s'} \ar[d] & V \ar[d] \\
R \ar[r]^s & U
}
}
\quad\text{and}\quad
\vcenter{
\xymatrix{
W \ar[r]_{t'} \ar[d] & V \ar[d] \\
R \ar[r]^t & U
}
}
$$
are cartesian. It follows that $s', t'$ are \'etale. It is a formal
consequence of the above that $(t', s') : W \to V \times_S V$ is a
monomorphism. We omit the verification that $W \to V \times_S V$ is an
equivalence relation (hint: think about the pullback of $\mathcal{A}$
to $U \times_X U \times_X U = R \times_{s, U, t} R$).
The quotient sheaf $Y = V/W$
is an algebraic space, see
Spaces, Theorem \ref{spaces-theorem-presentation}.
By Groupoids, Lemma \ref{groupoids-lemma-criterion-fibre-product}
we see that $Y \times_X U \cong V$. Hence $Y \to X$ is affine by
Lemma \ref{lemma-affine-local}. Finally, the isomorphism of
$$
(Y \times_X U \to U)_*\mathcal{O}_{Y \times_X U} =
\pi_{0, *}\mathcal{O}_V \cong \varphi^*\mathcal{A}
$$
is compatible with glueing isomorphisms, whence
$(Y \to X)_*\mathcal{O}_Y \cong \mathcal{A}$ by
Properties of Spaces, Proposition
\ref{spaces-properties-proposition-quasi-coherent}.
We omit the verification that this construction is compatible with
base change.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 01SA (morphisms-lemma-affine-equivalence-algebras) >>>>>
\begin{lemma}
\label{lemma-affine-equivalence-algebras}
Let $S$ be a scheme. There is an anti-equivalence of categories
$$
\begin{matrix}
\text{Schemes affine} \\
\text{over }S
\end{matrix}
\longleftrightarrow
\begin{matrix}
\text{quasi-coherent sheaves} \\
\text{of }\mathcal{O}_S\text{-algebras}
\end{matrix}
$$
which associates to $f : X \to S$ the sheaf $f_*\mathcal{O}_X$.
Moreover, this equivalence is compatible with arbitrary base change.
\end{lemma}
<<<<< END Stacks text as printed, tag 01SA >>>>>

<<<<< BEGIN Stacks text as printed, tag 02WW (spaces-theorem-presentation) >>>>>
\begin{theorem}
\label{theorem-presentation}
Let $S$ be a scheme. Let $U$ be a scheme over $S$.
Let $j = (s, t) : R \to U \times_S U$
be an \'etale equivalence relation on $U$ over $S$.
Then the quotient $U/R$ is an algebraic space,
and $U \to U/R$ is \'etale and surjective, in other words
$(U, R, U \to U/R)$ is a presentation of $U/R$.
\end{theorem}
<<<<< END Stacks text as printed, tag 02WW >>>>>

<<<<< BEGIN Stacks text as printed, tag 07S3 (groupoids-lemma-criterion-fibre-product) >>>>>
\begin{lemma}
\label{lemma-criterion-fibre-product}
Let $S$ be a scheme. Let $f : (U, R, j) \to (U', R', j')$ be a morphism
between equivalence relations over $S$. Assume that
$$
\xymatrix{
R \ar[d]_s \ar[r]_f & R' \ar[d]^{s'} \\
U \ar[r]^f & U'
}
$$
is cartesian. For any
$\tau \in  \{Zariski, \etale, fppf, smooth, syntomic\}$
the diagram
$$
\xymatrix{
U \ar[d] \ar[r] & U/R \ar[d]^f \\
U' \ar[r] & U'/R'
}
$$
is a fibre product square of $\tau$-sheaves.
\end{lemma}
<<<<< END Stacks text as printed, tag 07S3 >>>>>

<<<<< BEGIN Stacks text as printed, tag 03WG (spaces-morphisms-lemma-affine-local) >>>>>
\begin{lemma}
\label{lemma-affine-local}
Let $S$ be a scheme.
Let $f : X \to Y$ be a morphism of algebraic spaces over $S$.
The following are equivalent:
\begin{enumerate}
\item $f$ is representable and affine,
\item $f$ is affine,
\item for every affine scheme $V$ and \'etale morphism $V \to Y$
the scheme $X \times_Y V$ is affine,
\item there exists a scheme $V$ and a surjective \'etale morphism
$V \to Y$ such that $V \times_Y X \to V$ is affine, and
\item there exists a Zariski covering $Y = \bigcup Y_i$ such
that each of the morphisms $f^{-1}(Y_i) \to Y_i$ is affine.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 03WG >>>>>

<<<<< BEGIN Stacks text as printed, tag 03M3 (spaces-properties-proposition-quasi-coherent) >>>>>
\begin{proposition}
\label{proposition-quasi-coherent}
With $S$, $\varphi : U \to X$, and $(U, R, s, t, c)$ as above.
For any quasi-coherent $\mathcal{O}_X$-module $\mathcal{F}$ the
sheaf $\varphi^*\mathcal{F}$ comes equipped with a canonical
isomorphism
$$
\alpha : t^*\varphi^*\mathcal{F} \longrightarrow s^*\varphi^*\mathcal{F}
$$
which satisfies the conditions of
Groupoids, Definition \ref{groupoids-definition-groupoid-module}
and therefore defines a quasi-coherent sheaf on $(U, R, s, t, c)$.
The functor $\mathcal{F} \mapsto (\varphi^*\mathcal{F}, \alpha)$
defines an equivalence of categories
$$
\begin{matrix}
\text{Quasi-coherent} \\
\mathcal{O}_X\text{-modules}
\end{matrix}
\longleftrightarrow
\begin{matrix}
\text{Quasi-coherent modules}\\
\text{on }(U, R, s, t, c)
\end{matrix}
$$
\end{proposition}
<<<<< END Stacks text as printed, tag 03M3 >>>>>

<<<<< BEGIN Stacks text as printed, spaces-morphisms.tex from section-conventions >>>>>
\section{Conventions}
\label{section-conventions}

\noindent
The standing assumption is that all schemes are contained in
a big fppf site $\Sch_{fppf}$. And all rings $A$ considered
have the property that $\Spec(A)$ is (isomorphic) to an
object of this big site.

\medskip\noindent
Let $S$ be a scheme and let $X$ be an algebraic space over $S$.
In this chapter and the following we will write $X \times_S X$
for the product of $X$ with itself (in the category of algebraic
spaces over $S$), instead of $X \times X$.





<<<<< END Stacks text as printed, spaces-morphisms.tex from section-conventions >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN BoundedAffineAlgebraAntiEquivalence.lean, module docstring >>>>>
/-!
# The direct-image functor onto the bounded quasi-coherent algebras

Stacks 081V asserts an anti-equivalence between the algebraic spaces affine over an algebraic
space `X` and the quasi-coherent sheaves of commutative `𝒪_X`-algebras, sending `f : Y ⟶ X` to
`f_* 𝒪_Y`.  For `Y` affine over `X` the ring `f_* 𝒪_Y (V)` has fewer than `B.cutoff` elements at
every étale chart `V` of `X`, `B.cutoff` being the cardinal of the ambient big fppf site.  This
file takes as target the quasi-coherent algebras `𝒜` with fewer than `B.cutoff` sections at every
étale chart of `X`, shows that this size condition is satisfied exactly by the algebras the
direct image can produce, and reduces the anti-equivalence onto that target to statements about
the unrestricted direct-image functor.

## Main definitions

* `AlgebraicGeometry.Space.AlgebraSheaf.SectionsBelowCutoff`: the size condition
  `∀ V, #(𝒜(V)) < B.cutoff`, over the objects `V` of the small étale site of `X`.
* `AlgebraicGeometry.Space.BoundedQuasicoherentAlgebra`: the quasi-coherent `𝒪_X`-algebras
  satisfying that condition, and `AlgebraicGeometry.Space.boundedQuasicoherentAlgebraInclusion`
  its inclusion into `AlgebraicGeometry.Space.QuasicoherentAlgebra`.
* `AlgebraicGeometry.Space.boundedPushforwardAlgebraFunctor`: the contravariant direct-image
  functor `f ↦ f_* 𝒪_Y` from the algebraic spaces affine over `X` to the bounded quasi-coherent
  `𝒪_X`-algebras.
* `AlgebraicGeometry.Space.BoundedAffineAlgebraAntiEquivalence`: an anti-equivalence between the
  algebraic spaces affine over `X` and the bounded quasi-coherent `𝒪_X`-algebras, naturally
  identified with direct image, with the field names of
  `AlgebraicGeometry.Space.AffineAlgebraAntiEquivalence`.
* `AlgebraicGeometry.Space.boundedAffineAlgebraAntiEquivalenceOfIsEquivalence`: such an
  anti-equivalence, built from the bounded direct-image functor being an equivalence.
* `AlgebraicGeometry.Space.BoundedAffineAlgebraAntiEquivalence.relativeSpec`: the relative
  spectrum of a bounded quasi-coherent algebra, read off a bounded anti-equivalence.

## Main results

* `AlgebraicGeometry.Space.sectionsBelowCutoff_of_mem_essImage`: every quasi-coherent
  `𝒪_X`-algebra isomorphic to some `f_* 𝒪_Y` with `f` affine satisfies the size condition.
* `Space.not_mem_essImage_affinePushforwardAlgebraFunctor_of_cutoff_le_mk_sections` and
  `Space.not_essSurj_affinePushforwardAlgebraFunctor_of_cutoff_le_mk_sections`: an algebra with
  at least `B.cutoff` sections over one chart is not a direct image, so then the unrestricted
  direct-image functor is not essentially surjective.
* `AlgebraicGeometry.Space.essImage_boundedPushforwardAlgebraFunctor_iff`: the bounded
  direct-image functor has the same essential image as the unrestricted one.
* `AlgebraicGeometry.Space.essSurj_boundedPushforwardAlgebraFunctor_iff`: the bounded functor
  is essentially surjective exactly when every quasi-coherent algebra satisfying the size
  condition is a direct image.
* `AlgebraicGeometry.Space.nonempty_boundedQuasicoherentAlgebra`: the bounded category is not
  empty.
* `AlgebraicGeometry.Space.full_boundedPushforwardAlgebraFunctor_iff` and
  `AlgebraicGeometry.Space.faithful_boundedPushforwardAlgebraFunctor_iff`: the bounded functor
  is full, respectively faithful, exactly when the unrestricted one is.
* `AlgebraicGeometry.Space.isEquivalence_boundedPushforwardAlgebraFunctor_iff`: the bounded
  functor is an equivalence exactly when the unrestricted one is full, faithful, and reaches
  every quasi-coherent algebra satisfying the size condition.
* `AlgebraicGeometry.Space.faithful_affinePushforwardAlgebraFunctor_iff` and
  `AlgebraicGeometry.Space.full_affinePushforwardAlgebraFunctor_iff`: the direct-image functor
  is faithful exactly when `AlgebraicGeometry.Space.pushforwardRingMap` is injective on the
  morphisms over `X` between objects affine over `X`, and full exactly when
  `AlgebraicGeometry.Space.pushforwardAlgebraMap` is surjective onto the morphisms between their
  direct-image algebras.
* `AlgebraicGeometry.Space.isEquivalence_boundedPushforwardAlgebraFunctor_iff_bijective`: the
  bounded functor is an equivalence exactly when `f ↦ f_*` is a bijection from the morphisms over
  `X` between objects affine over `X` onto the morphisms of their direct-image algebras, and
  every quasi-coherent algebra satisfying the size condition is a direct image.
* `AlgebraicGeometry.Space.essImage_affinePushforwardAlgebraFunctor_of_bounded` and
  `AlgebraicGeometry.Space.essSurj_boundedPushforwardAlgebraFunctor_of`: given a bounded
  anti-equivalence, every quasi-coherent algebra satisfying the size condition is a direct image.

## References

* [Stacks Project, Tag 081V](https://stacks.math.columbia.edu/tag/081V)
* [Stacks Project, Tag 081W](https://stacks.math.columbia.edu/tag/081W)
* [Stacks Project, Tag 03G8](https://stacks.math.columbia.edu/tag/03G8)
* [Stacks Project, Tag 03M9](https://stacks.math.columbia.edu/tag/03M9)
-/
<<<<< END BoundedAffineAlgebraAntiEquivalence.lean, module docstring >>>>>

<<<<< BEGIN BoundedAffineAlgebraAntiEquivalence.lean, declaration docstring >>>>>
/-- The relative spectrum `\underline{Spec}_X(A)` of a quasi-coherent `𝒪_X`-algebra on an algebraic
space `X`, as an algebraic space affine over `X`: the value on `A` of the inverse of a given
*bounded* anti-equivalence of Stacks 081V. -/
<<<<< END BoundedAffineAlgebraAntiEquivalence.lean, declaration docstring >>>>>

<<<<< BEGIN BoundedAffineAlgebraAntiEquivalenceProof.lean, module docstring >>>>>
/-!
# Stacks 081V in its corrected form

Let `X` be an algebraic space over a scheme `S` contained in a big fppf site `B`.  Stacks 081V
asserts that `f ↦ f_* 𝒪_Y` is an anti-equivalence between the algebraic spaces `Y` affine over
`X` and the quasi-coherent sheaves of `𝒪_X`-algebras, and that it is compatible with arbitrary
base change.

As literally stated the anti-equivalence is refuted in this development:
`AlgebraicGeometry.Space.not_nonempty_affineAlgebraAntiEquivalence_of_hasNonzeroAffineChart`
shows that a quasi-coherent algebra with at least `B.cutoff` sections over some étale chart is no
direct image, algebraic spaces living on a big fppf site with a cardinal cutoff while sheaves of
algebras are unbounded (the same bound is implicit in the set-theoretic conventions of the
Stacks project).  The corrected form takes as target the quasi-coherent algebras whose
sections over every étale chart are fewer than the cutoff,
`AlgebraicGeometry.Space.BoundedQuasicoherentAlgebra`; every direct image of an affine morphism
lies there, and `AlgebraicGeometry.Space.essImage_boundedPushforwardAlgebraFunctor_iff` shows
nothing is lost.

## Main results

* `AlgebraicGeometry.Space.isEquivalence_boundedPushforwardAlgebraFunctor`: the direct image
  `f ↦ f_* 𝒪_Y` is an anti-equivalence onto the bounded quasi-coherent algebras.
* `AlgebraicGeometry.Space.isIso_affineOverBaseChangeAlgebraHom`: for `g : Y ⟶ X` and `Z`
  affine over `X`, the comparison `g^* (f_* 𝒪_Z) ⟶ f'_* 𝒪_{Y ×_X Z}` is an isomorphism.
* `AlgebraicGeometry.Space.quasicoherentAffineOverBaseChangeNatIso`: the anti-equivalence
  commutes with arbitrary base change, as a natural isomorphism of functors to the
  quasi-coherent `𝒪_Y`-algebras.
* `AlgebraicGeometry.Space.boundedAffineAlgebraAntiEquivalence`: the bounded anti-equivalence as
  a term of `AlgebraicGeometry.Space.BoundedAffineAlgebraAntiEquivalence`.
* `AlgebraicGeometry.Space.affineAlgebraAntiEquivalence_bounded`: the corrected Stacks 081V,
  both clauses together.

## References

* [Stacks Project, Tag 081V](https://stacks.math.columbia.edu/tag/081V)
-/
<<<<< END BoundedAffineAlgebraAntiEquivalenceProof.lean, module docstring >>>>>

<<<<< BEGIN BoundedAffineAlgebraAntiEquivalenceProof.lean, declaration docstring >>>>>
/-- The direct-image functor of Stacks 081V is an equivalence onto the bounded quasi-coherent
algebras. -/
<<<<< END BoundedAffineAlgebraAntiEquivalenceProof.lean, declaration docstring >>>>>

<<<<< BEGIN BoundedAffineAlgebraAntiEquivalenceProof.lean, declaration docstring >>>>>
/-- The bounded anti-equivalence of Stacks 081V, with its functor the direct image. -/
<<<<< END BoundedAffineAlgebraAntiEquivalenceProof.lean, declaration docstring >>>>>

<<<<< BEGIN BoundedAffineAlgebraAntiEquivalenceProof.lean, declaration docstring >>>>>
/-- The anti-equivalence of Stacks 081V commutes with arbitrary base change: for `g : Y ⟶ X`,
the direct image on the algebraic spaces affine over `X` followed by pullback of
quasi-coherent algebras along `g` is naturally isomorphic to base change along `g` followed by
the direct image on the algebraic spaces affine over `Y`; the component at `Z` is the comparison
`g^* (f_* 𝒪_Z) ≅ f'_* 𝒪_{Y ×_X Z}`. -/
<<<<< END BoundedAffineAlgebraAntiEquivalenceProof.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
081V | fails | missing-hypothesis | natural | The size bound is a standing Stacks convention, as the library's own docstring concedes ("the same bound is implicit"), so there is nothing to correct in the source.

**081V.** In a cutoff model, an algebra with at least cutoff-many sections over some chart has no relative Spec in the site. The source excludes such algebras by convention (wording from memory). The bounded target is exactly the essential image, so the repair loses nothing.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
081V | fails | reading | natural | The oversized algebra comes from allowing a larger size range for algebras than for affine spaces.

**081V.** On an affine chart the inverse construction is ordinary relative Spec. Allowing a ring too large for its spectrum to belong to the chosen site creates the claimed failure of essential surjectivity. The library itself describes the matching size bound as implicit in Stacks. The packet supplies that acknowledgment, though it omits the underlying convention's text.
<<<<< END Reader B >>>>>
