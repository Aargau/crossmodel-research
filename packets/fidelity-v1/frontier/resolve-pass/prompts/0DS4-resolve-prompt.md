# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0DS4, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** The two readers agree on the mathematics of an example with infinitely many thickened origins, and disagree on whether the library's documentation claims that the printed statement of 0DS4 is wrong. Decide both things: is the printed statement of 0DS4 false as it stands, and does the library say so about 0DS4 (as opposed to 0DS6)?

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0DS4, and what the library proves instead. Say whether the documentation
makes this claim about 0DS4 itself or about a neighbouring tag.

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

    0DS4 | VERDICT | KIND | one sentence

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

# 2. The printed proof of 0DS4

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Replacing $\mathcal{X}$ by $\mathcal{Z}$, we may and do assume that $f$ is
scheme theoretically dominant,
and also that $\mathcal{X}$ is irreducible.
By the upper semi-continuity of fibre dimensions
(Lemma \ref{lemma-relative-dimension-is-semi-continuous} (1)),
it suffices to prove that the equality
$\dim_t( \mathcal{T}_{f(t)}) =\dim \mathcal{T}  - \dim \mathcal{Z}$
holds for $t$ lying in
some non-empty open substack of $\mathcal{T}$.
For this reason, in the argument we are always free
to replace $\mathcal{T}$ by a non-empty open substack.

\medskip\noindent
Let $T' \to \mathcal{T}$ be a smooth surjective morphism whose source
is a scheme, and let $T$ be a non-empty quasi-compact open subset
of $T'$.  Since $\mathcal{Y}$ is quasi-separated, we find
that $T \to  \mathcal{Y}$ is quasi-compact
(by Morphisms of Stacks, Lemma
\ref{stacks-morphisms-lemma-quasi-compact-permanence}, applied to the morphisms
$T \to \mathcal{Y} \to \Spec \mathbf{Z}$).
Thus, if we replace $\mathcal{T}$ by the image of $T$ in $\mathcal{T}$,
then we may assume (appealing to
Morphisms of Stacks, Lemma
\ref{stacks-morphisms-lemma-surjection-from-quasi-compact}
that the morphism $f:\mathcal{T} \to \mathcal{X}$ is quasi-compact.

\medskip\noindent
If we choose a smooth surjection $U \to \mathcal{X}$ with $U$ a scheme,
then Lemma \ref{lemma-map-of-components} ensures that
we may find an irreducible open subset $V$ of $U$ such
that $V \to \mathcal{X}$ is smooth and scheme-theoretically dominant.
Since scheme-theoretic dominance for quasi-compact morphisms
is preserved by flat base-change,
the base-change $\mathcal{T} \times_{\mathcal{X}} V \to V$
of the scheme-theoretically
dominant morphism $f$ is again
scheme-theoretically dominant.   We let $Z$ denote a scheme
admitting a smooth surjection onto this fibre product;
then $Z \to \mathcal{T} \times_{\mathcal{X}} V \to V$
is again scheme-theoretically dominant.
Thus we may find an irreducible
component $C$ of $Z$ which scheme-theoretically
dominates $V$.
Since the composite  $Z \to \mathcal{T}\times_{\mathcal{X}} V \to \mathcal{T}$
is smooth,
and since $\mathcal{T}$ is irreducible,
Lemma \ref{lemma-map-of-components} shows that any irreducible
component of the source has dense image in $|\mathcal{T}|$.
We now replace
$C$ by a non-empty open subset $W$ which is disjoint from every other
irreducible component of $Z$, and
then replace $\mathcal{T}$ and $\mathcal{X}$ by the images of $W$
and $V$
(and apply Lemma \ref{lemma-irreducible-implies-equidimensional}
to see that this
doesn't change the dimension of either $\mathcal{T}$ or $\mathcal{X}$).
If we let $\mathcal{W}$ denote the image of the morphism
$W \to \mathcal{T}\times_{\mathcal{X}} V$,
then $\mathcal{W}$ is open in $\mathcal{T}\times_{\mathcal{X}} V$ (since the
morphism $W \to \mathcal{T}\times_{\mathcal{X}} V$ is smooth),
and is irreducible (being the image of an irreducible
scheme).  Thus we end up with a commutative diagram
$$
\xymatrix{
W \ar[dr] \ar[r]  & \mathcal{W} \ar[r] \ar[d] & V \ar[d] \\
& \mathcal{T} \ar[r] & \mathcal{X}
}
$$
in which $W$ and $V$ are schemes,
the vertical arrows are smooth and surjective,
the diagonal arrows and the left-hand
upper horizontal arroware smooth,
and the induced morphism $\mathcal{W} \to \mathcal{T}\times_{\mathcal{X}} V$ is
an open immersion. Using this diagram, together with the definitions
of the various dimensions involved in
the statement of the lemma, we will reduce our verification
of the lemma to the case of schemes, where it is known.

\medskip\noindent
Fix $w \in |W|$ with image $w' \in |\mathcal{W}|$,
image $t \in |\mathcal{T}|$, image $v$ in $|V|$,
and image $x$ in $|\mathcal{X}|$.
Essentially by definition (using the
fact that $\mathcal{W}$ is open in $\mathcal{T}\times_{\mathcal{X}} V$, and that
the fibre of a base-change is the base-change of the fibre),
we obtain the equalities
$$
\dim_v V_x = \dim_{w'} \mathcal{W}_t
$$
and
$$
\dim_t \mathcal{T}_x = \dim_{w'} \mathcal{W}_v.
$$
By Lemma \ref{lemma-behaviour-of-dimensions-wrt-smooth-morphisms}
(the diagonal arrow and right-hand vertical
arrow in our diagram realise $W$ and $V$ as smooth covers by
schemes of the stacks $\mathcal{T}$ and $\mathcal{X}$), we find that
$$
\dim_t \mathcal{T} = \dim_w W - \dim_w W_t
$$
and
$$
\dim_x \mathcal{X} = \dim_v V - \dim_v V_x.
$$
Combining the equalities, we find that
$$
\dim_t \mathcal{T}_x - \dim_t \mathcal{T} + \dim_x \mathcal{X}
= \dim_{w'} \mathcal{W}_v - \dim_w W + \dim_w W_t + \dim_v V -
\dim_{w'} \mathcal{W}_t
$$
Since $W \to \mathcal{W}$ is a smooth surjection, the same is true
if we base-change over the morphism $\Spec \kappa(v) \to V$
(thinking of $W \to \mathcal{W}$ as a morphism over $V$),
and from this smooth morphism we obtain the first of the following
two equalities
$$
\dim_w W_v - \dim_{w'} \mathcal{W}_v = \dim_w (W_v)_{w'} = \dim_w W_{w'};
$$
the second equality follows via a direct comparison of the
two fibres involved.
Similarly, if we think of $W \to \mathcal{W}$ as a morphism of schemes
over $\mathcal{T}$, and base-change over some representative of the point
$t \in |\mathcal{T}|$, we obtain the equalities
$$
\dim_w W_t - \dim_{w'} \mathcal{W}_t = \dim_w (W_t)_{w'} = \dim_w W_{w'}.
$$
Putting everything together, we find that
$$
\dim_t \mathcal{T}_x - \dim_t \mathcal{T} + \dim_x \mathcal{X}
=  \dim_w W_v - \dim_w W + \dim_v V.
$$
Our goal is to show that the left-hand side of this equality
vanishes for a non-empty open subset
of $t$.  As $w$ varies over a non-empty open subset of $W$,
its image $t \in |\mathcal{T}|$ varies over a non-empty open
subset of $|\mathcal{T}|$ (as $W \to \mathcal{T}$ is smooth).

\medskip\noindent
We are therefore reduced to showing that if $W\to V$ is a
scheme-theoretically dominant morphism of irreducible locally
Noetherian schemes that is locally of finite type,
then there is a non-empty open subset of
points $w\in W$ such that $\dim_w W_v =\dim_w W - \dim_v V$
(where $v$ denotes the image of $w$ in $V$).
This is a standard fact,
whose proof we recall for the convenience of the reader.

\medskip\noindent
We may replace $W$ and $V$ by their underlying reduced subschemes
without altering the validity (or not) of this equation,
and thus we may assume that they are in fact integral schemes.
Since $\dim_w W_v$ is locally constant on $W,$ replacing $W$
by a non-empty open subset if necessary, we may assume that $\dim_w W_v$
is constant, say equal to $d$.  Choosing this open subset to be affine,
we may also assume that the morphism $W\to V$ is in fact of finite type.
Replacing $V$ by a non-empty open subset if necessary
(and then pulling back $W$ over this open subset; the resulting pull-back
is non-empty, since the flat base-change of a quasi-compact
and scheme-theoretically
dominant morphism remains scheme-theoretically dominant),
we may furthermore assume that $W$ is flat over $V$.
The morphism $W\to V$ is thus of relative dimension $d$
in the sense of
Morphisms, Definition
\ref{morphisms-definition-relative-dimension-d}
and it follows from
Morphisms, Lemma \ref{morphisms-lemma-rel-dimension-dimension}
that $\dim_w(W) = \dim_v(V) + d,$ as required.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0DS6 (stacks-geometry-lemma-dims-of-images-two) >>>>>
\begin{lemma}
\label{lemma-dims-of-images-two}
Let $f: \mathcal{T} \to \mathcal{X}$ be a locally of finite type
morphism of Jacobson, pseudo-catenary, and locally Noetherian
algebraic stacks
which is quasi-DM,
whose source is irreducible and whose target is quasi-separated,
and let $\mathcal{Z} \hookrightarrow \mathcal{X}$ denote the scheme-theoretic
image of $\mathcal{T}$.
Then $\dim \mathcal{Z} \leq \dim \mathcal{T}$,
and furthermore, exactly one of the following two conditions holds:
\begin{enumerate}
\item for every finite type point $t \in |T|,$
we have
$\dim_t(\mathcal{T}_{f(t)}) > 0,$ in which
case $\dim \mathcal{Z} < \dim \mathcal{T}$; or
\item   $\mathcal{T}$ and $\mathcal{Z}$
are of the same dimension.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DS6 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0DRQ (stacks-geometry-lemma-relative-dimension-is-semi-continuous) >>>>>
\begin{lemma}
\label{lemma-relative-dimension-is-semi-continuous}
Let $f: \mathcal{T} \to \mathcal{X}$ be a locally of finite type morphism of
algebraic stacks.
\begin{enumerate}
\item
The function $t \mapsto \dim_t(\mathcal{T}_{f(t)})$ is upper semi-continuous
on $|\mathcal{T}|$.
\item If $f$ is smooth, then
the function $t \mapsto \dim_t(\mathcal{T}_{f(t)})$ is locally constant
on $|\mathcal{T}|$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DRQ >>>>>

<<<<< BEGIN Stacks text as printed, tag 050Y (stacks-morphisms-lemma-quasi-compact-permanence) >>>>>
\begin{lemma}
\label{lemma-quasi-compact-permanence}
Let $f : \mathcal{X} \to \mathcal{Y}$ and
$g : \mathcal{Y} \to \mathcal{Z}$ be morphisms of algebraic stacks.
If $g \circ f$ is quasi-compact and $g$ is quasi-separated
then $f$ is quasi-compact.
\end{lemma}
<<<<< END Stacks text as printed, tag 050Y >>>>>

<<<<< BEGIN Stacks text as printed, tag 050X (stacks-morphisms-lemma-surjection-from-quasi-compact) >>>>>
\begin{lemma}
\label{lemma-surjection-from-quasi-compact}
Let
$$
\xymatrix{
\mathcal{X} \ar[rr]_f \ar[rd]_p & &
\mathcal{Y} \ar[dl]^q \\
& \mathcal{Z}
}
$$
be a $2$-commutative diagram of morphisms of algebraic stacks.
If $f$ is surjective and $p$ is quasi-compact, then $q$ is quasi-compact.
\end{lemma}
<<<<< END Stacks text as printed, tag 050X >>>>>

<<<<< BEGIN Stacks text as printed, tag 0DR5 (stacks-geometry-lemma-map-of-components) >>>>>
\begin{lemma}
\label{lemma-map-of-components}
Let $f : U \to \mathcal{X}$ be a smooth morphism from a scheme
to a locally Noetherian algebraic stack. The closure of the image of any
irreducible component of $|U|$ is an irreducible component of $|\mathcal{X}|$.
If $U \to \mathcal{X}$ is surjective, then all irreducible components of
$|\mathcal{X}|$ are obtained in this way.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DR5 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0DRX (stacks-geometry-lemma-irreducible-implies-equidimensional) >>>>>
\begin{lemma}
\label{lemma-irreducible-implies-equidimensional}
If $\mathcal{X}$ is
a Jacobson, pseudo-catenary, and locally Noetherian  algebraic stack
for which $|\mathcal{X}|$ is irreducible,
then $\dim_x(\mathcal{X})$ is a constant function on $|\mathcal{X}|$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DRX >>>>>

<<<<< BEGIN Stacks text as printed, tag 0DRI (stacks-geometry-lemma-behaviour-of-dimensions-wrt-smooth-morphisms) >>>>>
\begin{lemma}
\label{lemma-behaviour-of-dimensions-wrt-smooth-morphisms}
If $f: U \to X$ is a smooth morphism of locally Noetherian algebraic
spaces, and
if $u \in |U|$ with image $x \in |X|$, then
$$
\dim_u (U) = \dim_x(X) + \dim_{u} (U_x)
$$
where $\dim_u (U_x)$ is defined via
Definition \ref{definition-relative-dimension}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DRI >>>>>

<<<<< BEGIN Stacks text as printed, tag 02NJ (morphisms-definition-relative-dimension-d) >>>>>
\begin{definition}
\label{definition-relative-dimension-d}
Let $f : X \to S$ be a morphism of schemes.
Assume $f$ is locally of finite type.
\begin{enumerate}
\item We say $f$ is of {\it relative dimension $\leq d$ at $x$} if
$\dim_x(X_{f(x)}) \leq d$.
\item We say $f$ is of {\it relative dimension $\leq d$} if
$\dim_x(X_{f(x)}) \leq d$ for all $x \in X$.
\item We say $f$ is of {\it relative dimension $d$} if
all nonempty fibres $X_s$ are equidimensional of dimension $d$.
\end{enumerate}
\end{definition}
<<<<< END Stacks text as printed, tag 02NJ >>>>>

<<<<< BEGIN Stacks text as printed, tag 0AFE (morphisms-lemma-rel-dimension-dimension) >>>>>
\begin{lemma}
\label{lemma-rel-dimension-dimension}
Let $f : X \to Y$ be a morphism of locally Noetherian schemes
which is flat, locally of finite type and of relative dimension $d$.
For every point $x$ in $X$ with image
$y$ in $Y$ we have $\dim_x(X) = \dim_y(Y) + d$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0AFE >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, module docstring >>>>>
/-!
# The dimension of a 1-morphism relative to its scheme theoretic image

Let `f : 𝒯 ⟶ 𝒳` be a 1-morphism locally of finite type of Jacobson, pseudo-catenary, locally
Noetherian algebraic stacks over `S`, with `𝒯` irreducible and `𝒳` quasi-separated, and let
`𝒵 ↪ 𝒳` be the scheme theoretic image of `f` (Stacks 0CMI). **Stacks 0DS4** says that
`dim(𝒯) ≤ dim(𝒵) + dim_t(𝒯_{f(t)})` at every `t ∈ |𝒯|` and that equality holds on a nonempty,
hence dense, open subset of `|𝒯|`. **Stacks 0DS6** says, for `f` moreover quasi-DM, that
`dim(𝒵) ≤ dim(𝒯)` and that exactly one of the following two conditions holds: either
`dim_t(𝒯_{f(t)}) > 0` at every finite type point `t ∈ |𝒯|`, in which case `dim(𝒵) < dim(𝒯)`, or
`𝒯` and `𝒵` have the same dimension.

## Main definitions

* `AlgebraicGeometry.Stack.closedSubstackDimension` is the dimension of Stacks 0AFP of the closed
  substack cut out by a property of the objects of a locally Noetherian algebraic stack.

## Main results

* `AlgebraicGeometry.Stack.AlgebraicStacks.isImmersion_of_isClosedImmersion`: a closed immersion
  of algebraic stacks is an immersion.
* `AlgebraicGeometry.Stack.isLocallyNoetherianStack_of_isClosedSubstack`: a closed substack of a
  locally Noetherian algebraic stack is locally Noetherian, so it has a dimension.
* `AlgebraicGeometry.Stack.dimension_eq_dimensionAtPoint_of_isConstant`: a stack whose dimension
  at a point does not depend on the point has that value as its dimension.
* `AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension` and
  `AlgebraicGeometry.Stack.xor_relativeDimension_pos_and_lt_dimension_eq`: the order-theoretic
  steps of the two conclusions of **Stacks 0DS6**, from the two conclusions of Stacks 0DS4 and the
  non-negativity of Stacks 0DS5 as inputs.
* `exists_isOpen_dimension_eq_add_relativeStackDimensionAt_of_isQuasiCompactMorphism` and
  `dimension_le_closedSubstackDimension_add_relativeStackDimensionAt_of_isQuasiCompactMorphism`:
  the content of **Stacks 0DS4** for a quasi-compact `f`.
* `AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension_of_isQuasiCompactMorphism`:
  **Stacks 0DS6**, the inequality `dim(𝒵) ≤ dim(𝒯)`, under the hypotheses of the source.
* `closedSubstackDimension_le_dimension_and_xor_relativeDimension_pos_of_ne_top`:
  **Stacks 0DS6**, the exactly-one clause, for `dim(𝒯)` finite (erratum: false as written when
  `dim(𝒯) = dim(𝒵) = ∞`, by
  `AlgebraicGeometry.Stack.not_forall_xor_relativeDimension_pos`).
* `AlgebraicGeometry.Stack.dimension_le_closedSubstackDimension_add_relativeStackDimensionAt` and
  `AlgebraicGeometry.Stack.exists_isOpen_dimension_eq_add_relativeStackDimensionAt`:
  **Stacks 0DS4**, the inequality and the generic equality.

## Implementation notes

What Stacks 0DS4 contributes to the two statements of Stacks 0DS6 is the passage from the
dimension `dim(𝒯)` of Stacks 0AFP to the dimension `dim_t(𝒯)` of Stacks 0AFN at a point: on an
irreducible stack the latter does not depend on the point, by Stacks 0DRX, and so the supremum
defining the former is attained at every point. That passage is
`AlgebraicGeometry.Stack.dimension_eq_dimensionAtPoint_of_isConstant`, and it is all that the two
statements of Stacks 0DS4 below prove: the constancy of Stacks 0DRX and the form that the
inequality and the generic equality take at the points of `𝒯` are their hypotheses. The
pointwise form is what the source's own argument produces, by comparing a smooth chart of `f`
with a smooth chart of a scheme theoretically dominant open of `𝒳` and reducing to the statement
for a dominant morphism of irreducible locally Noetherian schemes; none of that reduction is
available.

The statements of Stacks 0DS6 are earlier than those of Stacks 0DS4 and keep their own
hypotheses. There the relative dimension of Stacks 0DRL is an abstract function `|𝒯| → EInt`, and
the two conclusions of Stacks 0DS4 and the non-negativity of Stacks 0DS5 (which rests on
Stacks 0AFM) are hypotheses on it, named for the tag that supplies each; the conclusions are
those of Stacks 0DS6 itself, unweakened. The hypothesis of generic equality is used only through
the existence of a single point at which the equality of Stacks 0DS4 holds, and is stated in that
weaker form. The statements of Stacks 0DS4 instead use the relative dimension
`AlgebraicGeometry.Stack.relativeStackDimensionAt` of Stacks 0DRL itself.

All the geometric hypotheses of Stacks 0DS6 and of Stacks 0DS4 are carried, the Jacobson
condition on each of `𝒯` and `𝒳` as
`AlgebraicGeometry.Stack.AlgebraicStacks.IsJacobson` and quasi-separatedness of `𝒳` as
`AlgebraicGeometry.Stack.IsQuasiSeparatedAbs`. They are unused for the same reason that
Stacks 0DS4 and Stacks 0DS5 are hypotheses rather than citations: what the conclusions need of
them has been isolated into the pointwise hypotheses. Stacks 0DS4 as printed asks nothing of `f`
beyond local finite type, but its proof derives quasi-compactness only of `T → 𝒳` for a
quasi-compact open `T` of a chart, after shrinking `𝒯`, and shrinking changes the scheme theoretic
image. Quasi-separatedness of `𝒳` does not make `f` quasi-compact, and the equality clause of
Stacks 0DS4 is false without it: for the affine line `T` with infinitely many origins, the `n`-th
thickened by `ε` with `ε^(n+1) = xε = 0`, and `f : T → 𝔸¹` given by `t ↦ ε`, the target is affine,
the scheme theoretic image is `𝔸¹` of dimension `1`, `f(|T|)` is a point and every fibre has
dimension `1`. Stacks 0DS6 inherits the error (see the errata ledger). The statements of the first
part of this file take the scheme theoretic image and carry the conclusions of Stacks 0DS4 as
hypotheses, so no quasi-compactness hypothesis appears; the later sections prove those
conclusions for a quasi-compact `f` and assemble the registered forms of Stacks 0DS6.

The scheme theoretic image is a property of the objects of `𝒳` cutting out a closed substack
(Stacks 04YM), so `𝒵` is the full subcategory it selects and the hypothesis that `P` is the image
is `AlgebraicGeometry.Stack.IsSchemeTheoreticImage`. Its local Noetherianity is Stacks 0CPM for
the closed immersion `𝒵 ⟶ 𝒳`, which is what gives `dim(𝒵)` a meaning. The proof that the full
subcategory is an algebraic stack is quantified over rather than chosen; proof irrelevance makes
the resulting algebraic stack independent of it.

Dimensions take values in `EInt`, Mathlib's extended integers `[-∞, ∞]`, as for Stacks 0AFP, and
the subtraction of Stacks 0DS4 is written as an addition because `EInt` has no total subtraction.

## References

* [Stacks Project, Tag 0AFM](https://stacks.math.columbia.edu/tag/0AFM)
* [Stacks Project, Tag 0AFP](https://stacks.math.columbia.edu/tag/0AFP)
* [Stacks Project, Tag 04YM](https://stacks.math.columbia.edu/tag/04YM)
* [Stacks Project, Tag 06FY](https://stacks.math.columbia.edu/tag/06FY)
* [Stacks Project, Tag 0CMI](https://stacks.math.columbia.edu/tag/0CMI)
* [Stacks Project, Tag 0CPM](https://stacks.math.columbia.edu/tag/0CPM)
* [Stacks Project, Tag 0DRL](htt
[... cut here; the docstring continues ...]
<<<<< END DimensionSchemeTheoreticImage.lean, module docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **Stacks 0DS4**, the inequality `dim(𝒯) ≤ dim(𝒵) + dim_t(𝒯_{f(t)})` at every `t ∈ |𝒯|` for a
1-morphism `f` locally of finite type from an irreducible Jacobson, pseudo-catenary, locally
Noetherian algebraic stack to a quasi-separated one with the same properties, with scheme
theoretic image `𝒵`.

Since `|𝒯|` is irreducible, Stacks 0DRX makes `dim_t(𝒯)` independent of `t`, so it equals
`dim(𝒯)`; the inequality is then the one holding at `t` itself. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **Stacks 0DS4**, the generic equality: for a 1-morphism `f` locally of finite type from an
irreducible Jacobson, pseudo-catenary, locally Noetherian algebraic stack to a quasi-separated one
with the same properties, with scheme theoretic image `𝒵`, there is a nonempty open subset of
`|𝒯|` on which `dim(𝒯) = dim(𝒵) + dim_t(𝒯_{f(t)})`.

Stacks 0DRX turns the equality `dim_t(𝒯) = dim(𝒵) + dim_t(𝒯_{f(t)})` holding on such an open
subset into the same equality for `dim(𝒯)`. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- On an irreducible space, a value realized as `D + g x` at every point of a nonempty open
subset bounds `D + g` from below everywhere, provided every sublevel set of `g` is open.

The sublevel set at `g x` is an open subset containing `x`, so it meets the given open subset at
some `y`; there `E = D + g y ≤ D + g x`. This is the source's use of the upper semi-continuity of
Stacks 0DRQ (1) in the proof of Stacks 0DS4. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **The inequality clause of Stacks 0DS4 follows from its generic equality clause.** Let
`f : 𝒯 ⟶ 𝒳` be locally of finite type between locally Noetherian algebraic stacks over `S` with
`𝒯` Jacobson, pseudo-catenary and irreducible, and let `D : EInt`. If `dim_t(𝒯) = D + dim_t(𝒯_x)`
on some nonempty open subset of `|𝒯|`, then `dim(𝒯) ≤ D + dim_t(𝒯_x)` at *every* `t ∈ |𝒯|`.

The fibre dimension of Stacks 0DRL has open sublevel sets by Stacks 0DRQ (1), and `dim_t(𝒯)` is
the constant `dim(𝒯)` by Stacks 0DRX; so this is
`AlgebraicGeometry.Stack.le_add_of_exists_isOpen_eq_of_irreducibleSpace`. At
`D = AlgebraicGeometry.Stack.closedSubstackDimension` of the scheme theoretic image it is the
inequality of Stacks 0DS4, which is therefore not an independent statement: the generic equality
at the points of `𝒯` carries it. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **The generic dimension equality of Stacks 0DS4, at the points of `|𝒯|`, for a quasi-compact
1-morphism.** Let `f : 𝒯 ⟶ 𝒳` be a quasi-compact 1-morphism locally of finite type of locally
Noetherian algebraic stacks over `S` with `|𝒯|` irreducible and `𝒳` Jacobson and pseudo-catenary,
and let `P` cut out the scheme theoretic image `𝒵` of Stacks 0CMI. Then there is a nonempty open
subset of `|𝒯|` on which `dim_t(𝒯) = dim(𝒵) + dim_t(𝒯_{f(t)})`.

See the implementation notes of this file for the seven steps and for where quasi-compactness of
`f` is used. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **The generic equality of Stacks 0DS4 for a quasi-compact 1-morphism.** For a quasi-compact
1-morphism `f : 𝒯 ⟶ 𝒳` locally of finite type of Jacobson, pseudo-catenary, locally Noetherian
algebraic stacks over `S` with `|𝒯|` irreducible and `𝒳` quasi-separated, and `P` cutting out
the scheme theoretic image `𝒵` of Stacks 0CMI, there is a nonempty open subset of `|𝒯|` on which
`dim(𝒯) = dim(𝒵) + dim_t(𝒯_{f(t)})`.

This is
`exists_isOpen_nonempty_dimensionAtPoint_eq_add_relativeStackDimensionAt_of_isQuasiCompactMorphism`
followed by the passage from `dim_t(𝒯)` to `dim(𝒯)`,
`AlgebraicGeometry.Stack.exists_isOpen_dimension_eq_add_relativeStackDimensionAt`, whose
constancy hypothesis is Stacks 0DRX on the irreducible `𝒯`. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **The inequality of Stacks 0DS4 for a quasi-compact 1-morphism.** Under the hypotheses of
`exists_isOpen_dimension_eq_add_relativeStackDimensionAt_of_isQuasiCompactMorphism`,
`dim(𝒯) ≤ dim(𝒵) + dim_t(𝒯_{f(t)})` at *every* `t ∈ |𝒯|`.

The generic equality implies it, by
`AlgebraicGeometry.Stack.dimension_le_add_relativeStackDimensionAt_of_exists_isOpen` — the upper
semi-continuity of Stacks 0DRQ (1) together with the constancy of Stacks 0DRX. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **The content of Stacks 0DS4 for a quasi-compact 1-morphism.** Let `f : 𝒯 ⟶ 𝒳` be a
quasi-compact 1-morphism locally of finite type of Jacobson, pseudo-catenary, locally Noetherian
algebraic stacks over `S` with `|𝒯|` irreducible and `𝒳` quasi-separated, and let `P` cut out the
scheme theoretic image `𝒵` of Stacks 0CMI. Then `dim(𝒯) ≤ dim(𝒵) + dim_t(𝒯_{f(t)})` at every
`t ∈ |𝒯|`, and equality holds on an open subset of `|𝒯|` that is nonempty, equivalently dense,
`|𝒯|` being irreducible. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **The inequality of Stacks 0DS6.** For a quasi-compact, locally of finite type, quasi-DM
1-morphism `f : 𝒯 ⟶ 𝒳` of Jacobson, pseudo-catenary, locally Noetherian algebraic stacks over
`S`, with `|𝒯|` irreducible and `𝒳` quasi-separated, and `P` cutting out the scheme theoretic
image `𝒵` of `f`, one has `dim(𝒵) ≤ dim(𝒯)`.

At a point of the nonempty open subset of `|𝒯|` on which
`dim(𝒯) = dim(𝒵) + dim_t(𝒯_{f(t)})` (Stacks 0DS4 for a quasi-compact `f`), the fibre dimension
is non-negative because `f` is quasi-DM. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **The exclusive alternative of Stacks 0DS6, with no finiteness hypothesis.** Let
`f : 𝒯 ⟶ 𝒳` be a quasi-compact, locally of finite type 1-morphism of
Jacobson, pseudo-catenary, locally Noetherian algebraic stacks over `S` which is quasi-DM, whose
source is irreducible and whose target is quasi-separated, and let `𝒵 ↪ 𝒳`, cut out by `P`, be the
scheme theoretic image of `f`. Then `dim(𝒵) ≤ dim(𝒯)`, and exactly one of the following holds:
`dim_t(𝒯_{f(t)}) > 0` at every finite type point `t ∈ |𝒯|` and `dim(𝒵) < dim(𝒯)`; or `𝒯` and
`𝒵` have the same dimension. That the first condition alone already excludes the second is
proved for `dim(𝒯)` finite, in
`closedSubstackDimension_le_dimension_and_xor_relativeDimension_pos_of_ne_top`.

The fibre dimension `dim_t(𝒯_{f(t)})` is the relative dimension
`AlgebraicGeometry.Stack.relativeStackDimensionAt` of Stacks 0DRL. It is non-negative because `f`
is quasi-DM (`AlgebraicGeometry.Stack.zero_le_relativeStackDimensionAt`), and Stacks 0DS4 for a
quasi-compact `f` bounds `dim(𝒯)` by `dim(𝒵) + dim_t(𝒯_{f(t)})` everywhere with equality on a
dense open subset; the two conclusions follow. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>
/-- **Stacks 0DS6**, for `𝒯` of finite dimension. Let `f : 𝒯 ⟶ 𝒳` be a quasi-compact, locally of
finite type 1-morphism of Jacobson, pseudo-catenary, locally Noetherian algebraic stacks over `S`
which is quasi-DM, whose source is irreducible and whose target is quasi-separated, and let
`𝒵 ↪ 𝒳`, cut out by `P`, be the scheme theoretic image of `f`. Suppose `dim(𝒯) ≠ ∞`. Then
`dim(𝒵) ≤ dim(𝒯)`, and exactly one of the following holds: (1) `dim_t(𝒯_{f(t)}) > 0` at every
finite type point `t ∈ |𝒯|`, in which case `dim(𝒵) < dim(𝒯)`; or (2) `dim(𝒯) = dim(𝒵)`.

**Erratum.** The source states the lemma without the hypothesis `dim(𝒯) ≠ ∞`, and as written
it is false when `dim(𝒯) = dim(𝒵) = ∞`. Let `N` be Nagata's Noetherian ring of infinite dimension
(Stacks, Examples, Tag 02JC), let `D = N⟨X⟩` be the localization of `N[X]` at the monic
polynomials, and let `f : 𝔸¹_D ⟶ Spec D` be the projection.
* Every hypothesis holds. `N` is regular, its local rings being localizations of polynomial rings,
  so `D` is a Noetherian regular domain, hence Cohen–Macaulay and universally catenary
  (Stacks 00NM), and `D[s]` is as well. `D` is Jacobson by J. W. Brewer and W. J. Heinzer,
  *R Noetherian implies R⟨X⟩ is a Hilbert ring*, J. Algebra 67 (1980) 204–209,
  doi:10.1016/0021-8693(80)90317-8; so is `D[s]`, being of finite type over `D`. `𝔸¹_D` is
  irreducible, `f` is affine, hence quasi-compact and representable, hence quasi-DM, and of finite
  type, and `Spec D` is affine, hence quasi-separated.
* Both alternatives hold. `f` is faithfully flat, so its scheme theoretic image is `Spec D`. Every
  fibre is an affine line over a field, so `dim_t(𝒯_{f(t)}) = 1 > 0` everywhere. The primes
  `p_i N[X]` contain no monic polynomial and have unbounded height, so
  `dim(𝒯) = dim(𝒵) = ∞`. Thus (1) and (2) hold together, and (1) does not force
  `dim(𝒵) < dim(𝒯)`.

This counterexample is machine-checked:
`AlgebraicGeometry.Stack.not_forall_xor_relativeDimension_pos`, in
`StacksFrontier/AlgebraicGeometry/Stacks/DimensionSchemeTheoreticImageCounterexample0DS6.lean`,
proves that the statement below without `h𝒯Finite` is false, every hypothesis of the source
(quasi-compactness of `f` included) being proved for this `f`.

Infinite-dimensional Noetherian Hilbert domains were first constructed by K. Fujita, *Infinite
dimensional Noetherian Hilbert domains*, Hiroshima Math. J. 5 (1975) 181–185,
doi:10.32917/hmj/1206136627. The source's arithmetic presupposes finiteness: Stacks 0DS4, from
which it derives this lemma, is stated as `dim_t(𝒯_{f(t)}) ≥ dim 𝒯 - dim 𝒵`, and the proof as
`dim_t(𝒯_{f(t)}) = dim_t 𝒯 - dim_{f(t)} 𝒵`, differences that are undefined when both dimensions
are infinite; Stacks 0DRT, on which Stacks 0DRX rests, assumes finite dimension explicitly. With
no finiteness hypothesis, what holds is
`AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension_and_xor_relativeDimension_pos`:
`dim(𝒵) ≤ dim(𝒯)` and `Xor ((1) ∧ dim(𝒵) < dim(𝒯)) (2)`.

The proof: Stacks 0DS4 for a quasi-compact `f` gives `dim(𝒯) ≤ dim(𝒵) + dim_t(𝒯_{f(t)})` at
every point, with equality on a nonempty open subset `W` of `|𝒯|`; the fibre dimensions are
non-negative integers because `f` is quasi-DM. The open `W` contains a finite type point `t`,
`𝒯` being Jacobson (`AlgebraicGeometry.Stack.exists_isFiniteTypePoint_mem_of_isOpen`). Under (1)
the fibre dimension at `t` is a positive integer, so `dim(𝒵) < dim(𝒯)` because `dim(𝒯)` is finite
— it is neither `∞`, by hypothesis, nor `-∞`, by
`AlgebraicGeometry.Stack.dimensionAtPoint_ne_bot`; hence (1) excludes (2). If (2) fails, then
(1) holds by
`AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension_and_xor_relativeDimension_pos`. -/
<<<<< END DimensionSchemeTheoreticImage.lean, declaration docstring >>>>>

<<<<< BEGIN DimensionSchemeTheoreticImageCounterexample0DS6.lean, declaration docstring >>>>>
/-- **The exactly-one clause of Stacks 0DS6 fails for `𝔸¹_R ⟶ Spec R`** when `R` is a Noetherian,
Jacobson, universally catenary domain of infinite Krull dimension, for every big fppf site
containing `Spec R`.

The projection `f` is quasi-compact, locally of finite type and quasi-DM; `𝔸¹_R` and `Spec R` are
Jacobson, pseudo-catenary and locally Noetherian; `|𝔸¹_R|` is irreducible and `Spec R` is
quasi-separated; and the scheme theoretic image of `f` is all of `Spec R`. So every hypothesis
of Stacks 0DS6 holds. But every fibre has dimension `1`, so alternative (1) holds, and
`dim 𝔸¹_R = ∞`. The 0DS4 equality `dim 𝒯 = dim 𝒵 + dim_t(𝒯_{f(t)})` at a point of its locus then
reads `∞ = dim 𝒵 + 1`, so `dim 𝒵 = ∞` and alternative (2) holds too. -/
<<<<< END DimensionSchemeTheoreticImageCounterexample0DS6.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0DS4 | stands | missing-hypothesis | The line with infinitely many thickened origins meets every printed hypothesis, yet generic equality would need fibre dimension −1; the excerpts make this claim only implicitly.

**0DS4.** The kernel of k[u,v] → ∏ O(U_n) is ∩(u,v)^{n+1} = 0, so Z = A² and dim T − dim Z = −1, while every fibre has dimension 1: the inequality holds, equality nowhere. Caveat: the excerpt aims the example at 0DS6's inequality, and its one explicit "erratum" (infinite dimensions) concerns 0DS6. For 0DS4 the library just restricts to quasi-compact f.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0DS4 | not-a-claim | other | The explicit erratum concerns 0DS6, although its example independently defeats the printed generic equality in 0DS4.

**0DS4.** The excerpt assigns the infinite-dimension objection to 0DS6. Separately, in the many-origins example the chart kernels \((\epsilon,\delta)^{n+1}\) intersect to zero, so the scheme-theoretic image has dimension two. The source has dimension one, and the fibre over the origin has dimension one everywhere. Thus equality with \(1-2=-1\) holds nowhere.
<<<<< END Reader B >>>>>
