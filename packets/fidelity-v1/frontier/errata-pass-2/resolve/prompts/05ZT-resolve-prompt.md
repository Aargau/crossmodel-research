# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 05ZT, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the standing conventions of the Stacks Project on the size of rings and schemes already exclude the library's oversized counterexample, so that the bound the library adds is an artifact of its fixed-size site and not an error in the source.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 05ZT, and what the library proves instead. Say whether the documentation
makes this claim about 05ZT itself or about a neighbouring tag.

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

    05ZT | VERDICT | KIND | CORRECTION | one sentence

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

## Tag 05ZT (spaces-more-morphisms-lemma-first-order-thickening)

<<<<< BEGIN Stacks text as printed, tag 05ZT >>>>>
\begin{lemma}
\label{lemma-first-order-thickening}
Let $S$ be a scheme.
Let $f : X \to B$ be a morphism of algebraic spaces over $S$.
Consider a short exact sequence
$$
0 \to \mathcal{I} \to \mathcal{A} \to \mathcal{O}_X \to 0
$$
of sheaves on $X_\etale$ where $\mathcal{A}$ is a sheaf of
$f^{-1}\mathcal{O}_B$-algebras, $\mathcal{A} \to \mathcal{O}_X$ is a surjection
of sheaves of $f^{-1}\mathcal{O}_B$-algebras, and $\mathcal{I}$ is its kernel.
If
\begin{enumerate}
\item $\mathcal{I}$ is an ideal of square zero in $\mathcal{A}$, and
\item $\mathcal{I}$ is quasi-coherent as an $\mathcal{O}_X$-module
\end{enumerate}
then there exists a first order thickening
$X \subset X'$ over $B$ and an isomorphism
$\mathcal{O}_{X'} \to \mathcal{A}$ of $f^{-1}\mathcal{O}_B$-algebras
compatible with the surjections to $\mathcal{O}_X$.
\end{lemma}
<<<<< END Stacks text as printed, tag 05ZT >>>>>

<<<<< BEGIN opening of the section that contains tag 05ZT >>>>>
\section{Thickenings}
\label{section-thickenings}

\noindent
The following terminology may not be completely standard, but it is convenient.
<<<<< END opening of the section that contains tag 05ZT >>>>>

<<<<< BEGIN library documentation on tag 05ZT, from SquareZeroExtensionEnlargedRealization.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 05ZT, corrected: a square-zero extension of the étale structure sheaf by a quasi-coherent module is realized by a first-order thickening after enlarging the big fppf site.** *Why the enlargement.* On a big fppf site `B` of a fixed cutoff `κ` the statement is false. Take `X = Y = S = Spec k` for a field `k` of size below `κ` and `𝒜 = 𝒪_X ⊕ ℐ` the trivial square-zero extension by the free module `ℐ = 𝒪_X^{(κ)}` of rank `κ`, which is quasi-coherent. A first-order thickening `X ⊂ X'` realizing it is a thickening of an affine scheme, hence an affine scheme (Stacks 07VT), `X' = Spec R` with `R ⟶ k` surjective with kernel `ℐ(X) = k^{(κ)}`, so `#R ≥ κ`. But `X'` is an algebraic space for `B`, so it has an étale chart from an object of `B`; a nonempty affine open `U` of it is an object of `B`, of size below `κ`, and it maps onto the one-point space `X'`. So `R ⟶ Γ(U, 𝒪_U)` is faithfully flat, hence injective, and `#R ≤ #Γ(U, 𝒪_U) < κ`: a contradiction. *What is proved.* There is a big fppf site `B'` containing `B` (the realization uses a site containing the thickenings of the two presenting charts of a charted presentation of `f`), with the transport of `X`, `Y`, `f` and `E` to `B'` (`AlgebraicGeometry.Space.siteTransport`), and a realization of the transported extension on `B'`. This is the Stacks statement read with the universe of schemes allowed to grow, which is how the Stacks project uses it. -/
<<<<< END library documentation on tag 05ZT, from SquareZeroExtensionEnlargedRealization.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 05ZT, from SquareZeroExtensionEnlargedRealization.lean, module docstring (excerpt) >>>>>
ealized after enlarging the site Let `f : X ⟶ Y` be a morphism of algebraic spaces over `S` for a big fppf site `B`, and let `0 ⟶ ℐ ⟶ 𝒜 ⟶ 𝒪_X ⟶ 0` be a square-zero extension of `𝒪_X` on `X_ét` by a quasi-coherent `ℐ`, with `𝒜` an `f⁻¹𝒪_Y`-algebra (`AlgebraicGeometry.Space.SquareZeroExtension`). Stacks 05ZT asserts that it is the structure sheaf of a first-order thickening `X ⊂ X'` over `Y`. On a big fppf site of a fixed size this is false (see the docstring of `AlgebraicGeometry.Space.SquareZeroExtension.nonempty_enlargedRealization`); what holds, and is proved here, is the statement after enlarging the big fppf site: there is a big fppf site `B'` containing `B` to which `X`, `Y`, `f` and the extension transport, and on which the transported extension is realized. The proof transports a charted presentation of `f` to a site containing the thickenings of its two presenting charts (`AlgebraicGeometry.SiteEnlargement.transportChartedPresentation`), whose transported thickened charts it then also contains (`AlgebraicGeometry.SiteEnlargement.contains_chartThickening_transportPresentationChart`), and applies the realization on a site containing the thickened charts (`AlgebraicGeometry.Space.SquareZeroExtension.nonempty_realization`). ## Main definitions * `AlgebraicGeometry.Space.SquareZeroExtension.EnlargedRealization`: a realization after enlarging the big fppf site. ## Main results * `AlgebraicGeometry.Space.SquareZeroExtension.nonempty_enlargedRealization`: Stacks 05ZT, in its corrected form. ## References * [Stacks Project, Tag 05ZT](https://stacks.math.columbia.edu/tag/05ZT) -/
<<<<< END library documentation on tag 05ZT, from SquareZeroExtensionEnlargedRealization.lean, module docstring (excerpt) >>>>>

# 2. The printed proof of 05ZT

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
In this proof we redo some of the arguments used in the
proofs of
Lemmas \ref{lemma-first-order-thickening-surjective} and
\ref{lemma-thickening-scheme}.
We first handle the case $B = S = \Spec(\mathbf{Z})$.
Let $U$ be an affine scheme, and let $U \to X$ be \'etale.
Then
$$
0 \to \mathcal{I}(U) \to \mathcal{A}(U) \to \mathcal{O}_X(U) \to 0
$$
is exact as $H^1(U_\etale, \mathcal{I}) = 0$ as
$\mathcal{I}$ is quasi-coherent, see
Descent, Proposition \ref{descent-proposition-same-cohomology-quasi-coherent}
and Cohomology of Schemes, Lemma
\ref{coherent-lemma-quasi-coherent-affine-cohomology-zero}.
If $V \to U$ is a morphism of affine objects of $X_{spaces, \etale}$
then
$$
\mathcal{I}(V) = \mathcal{I}(U) \otimes_{\mathcal{O}_X(U)} \mathcal{O}_X(V)
$$
since $\mathcal{I}$ is a quasi-coherent $\mathcal{O}_X$-module, see
Descent, Proposition \ref{descent-proposition-equivalence-quasi-coherent}.
Hence $\mathcal{A}(U) \to \mathcal{A}(V)$ is an
\'etale ring map, see
Algebra, Lemma \ref{algebra-lemma-lift-etale-infinitesimal}.
Hence we see that
$$
U \longmapsto U' = \Spec(\mathcal{A}(U))
$$
is a functor from $X_{affine, \etale}$ to the category of affine
schemes and \'etale morphisms. In fact, we claim that this functor can
be extended to a functor $U \mapsto U'$ on all of $X_\etale$.
To see this, if $U$ is an object of $X_\etale$, note that
$$
0 \to \mathcal{I}|_{U_{Zar}} \to \mathcal{A}|_{U_{Zar}} \to
\mathcal{O}_X|_{U_{Zar}} \to 0
$$
and $\mathcal{I}|_{U_{Zar}}$ is a quasi-coherent sheaf on $U$, see
Descent,
Proposition \ref{descent-proposition-equivalence-quasi-coherent-functorial}.
Hence by
More on Morphisms, Lemma \ref{more-morphisms-lemma-first-order-thickening}
we obtain a first order thickening $U \subset U'$ of schemes such that
$\mathcal{O}_{U'}$ is isomorphic to $\mathcal{A}|_{U_{Zar}}$. It is clear that
this construction is compatible with the construction for affines above.

\medskip\noindent
Choose a presentation $X = U/R$, see
Spaces, Definition \ref{spaces-definition-presentation}
so that $s, t : R \to U$ define an \'etale equivalence relation.
Applying the functor above we obtain an \'etale equivalence
relation $s', t' : R' \to U'$ in schemes. Consider the algebraic space
$X' = U'/R'$ (see
Spaces, Theorem \ref{spaces-theorem-presentation}).
The morphism $X = U/R \to U'/R' = X'$ is a first order thickening.
Consider $\mathcal{O}_{X'}$ viewed as a sheaf on $X_\etale$.
By construction we have an isomorphism
$$
\gamma :
\mathcal{O}_{X'}|_{U_\etale}
\longrightarrow
\mathcal{A}|_{U_\etale}
$$
such that $s^{-1}\gamma$ agrees with $t^{-1}\gamma$ on $R_\etale$.
Hence by
Properties of Spaces, Lemma \ref{spaces-properties-lemma-descent-sheaf}
this implies that $\gamma$ comes from a unique isomorphism
$\mathcal{O}_{X'} \to \mathcal{A}$ as desired.

\medskip\noindent
To handle the case of a general base algebraic space $B$, we first
construct $X'$ as an algebraic space over $\mathbf{Z}$ as above.
Then we use the isomorphism $\mathcal{O}_{X'} \to \mathcal{A}$ to
define $f^{-1}\mathcal{O}_B \to \mathcal{O}_{X'}$. According to
Lemma \ref{lemma-first-order-thickening-maps}
this defines a morphism $X' \to B$ compatible with the given morphism
$X \to B$ and we are done.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 05ZQ (spaces-more-morphisms-lemma-first-order-thickening-surjective) >>>>>
\begin{lemma}
\label{lemma-first-order-thickening-surjective}
Let $S$ be a scheme. Let $X \subset X'$ be a thickening
of algebraic spaces over $S$. Let $U$ be an affine object of
$X_{spaces, \etale}$. Then
$$
\Gamma(U, \mathcal{O}_{X'}) \to \Gamma(U, \mathcal{O}_X)
$$
is surjective where we think of $\mathcal{O}_{X'}$ as a sheaf on
$X_{spaces, \etale}$ via (\ref{equation-fundamental-equivalence}).
\end{lemma}
<<<<< END Stacks text as printed, tag 05ZQ >>>>>

<<<<< BEGIN Stacks text as printed, tag 05ZR (spaces-more-morphisms-lemma-thickening-scheme) >>>>>
\begin{lemma}
\label{lemma-thickening-scheme}
Let $S$ be a scheme. Let $X \subset X'$ be a thickening of algebraic spaces
over $S$. If $X$ is (representable by) a scheme, then so is $X'$.
\end{lemma}
<<<<< END Stacks text as printed, tag 05ZR >>>>>

<<<<< BEGIN Stacks text as printed, tag 03DW (descent-proposition-same-cohomology-quasi-coherent) >>>>>
\begin{proposition}
\label{proposition-same-cohomology-quasi-coherent}
\begin{slogan}
Cohomology of quasi-coherent sheaves is the same no matter which
topology you use.
\end{slogan}
Let $S$ be a scheme. Let $\mathcal{F}$ be a quasi-coherent sheaf on $S$.
Let $\tau \in \{Zariski, \linebreak[0] \etale, \linebreak[0]
smooth, \linebreak[0] syntomic, \linebreak[0] fppf\}$.
\begin{enumerate}
\item There is a canonical isomorphism
$$
H^q(S, \mathcal{F}) = H^q((\Sch/S)_\tau, \mathcal{F}^a).
$$
\item There are canonical isomorphisms
$$
H^q(S, \mathcal{F}) =
H^q(S_{Zar}, \mathcal{F}^a) =
H^q(S_\etale, \mathcal{F}^a).
$$
\end{enumerate}
\end{proposition}
<<<<< END Stacks text as printed, tag 03DW >>>>>

<<<<< BEGIN Stacks text as printed, tag 01XB (coherent-lemma-quasi-coherent-affine-cohomology-zero) >>>>>
\begin{lemma}
\label{lemma-quasi-coherent-affine-cohomology-zero}
\begin{slogan}
Serre vanishing: Higher cohomology vanishes on affine schemes
for quasi-coherent modules.
\end{slogan}
Let $X$ be a scheme.
Let $\mathcal{F}$ be a quasi-coherent $\mathcal{O}_X$-module.
For any affine open $U \subset X$ we have
$H^p(U, \mathcal{F}) = 0$ for all $p > 0$.
\end{lemma}
<<<<< END Stacks text as printed, tag 01XB >>>>>

<<<<< BEGIN Stacks text as printed, tag 03DX (descent-proposition-equivalence-quasi-coherent) >>>>>
\begin{proposition}
\label{proposition-equivalence-quasi-coherent}
Let $S$ be a scheme.
Let $\tau \in \{Zariski, \linebreak[0] \etale, \linebreak[0]
smooth, \linebreak[0] syntomic, \linebreak[0] fppf\}$.
\begin{enumerate}
\item The functor $\mathcal{F} \mapsto \mathcal{F}^a$
defines an equivalence of categories
$$
\QCoh(\mathcal{O}_S)
\longrightarrow
\QCoh((\Sch/S)_\tau, \mathcal{O})
$$
between the category of quasi-coherent sheaves on $S$ and the category
of quasi-coherent $\mathcal{O}$-modules on the big $\tau$ site of $S$.
\item Let $\tau = Zariski$ or $\tau = \etale$.
The functor $\mathcal{F} \mapsto \mathcal{F}^a$
defines an equivalence of categories
$$
\QCoh(\mathcal{O}_S)
\longrightarrow
\QCoh(S_\tau, \mathcal{O})
$$
between the category of quasi-coherent sheaves on $S$ and the category
of quasi-coherent $\mathcal{O}$-modules on the small $\tau$ site of $S$.
\end{enumerate}
\end{proposition}
<<<<< END Stacks text as printed, tag 03DX >>>>>

<<<<< BEGIN Stacks text as printed, tag 05YT (algebra-lemma-lift-etale-infinitesimal) >>>>>
\begin{lemma}
\label{lemma-lift-etale-infinitesimal}
Consider a commutative diagram
$$
\xymatrix{
0 \ar[r] &
J \ar[r] &
B' \ar[r] &
B \ar[r] & 0 \\
0 \ar[r] &
I \ar[r] \ar[u] &
A' \ar[r] \ar[u] &
A \ar[r] \ar[u] & 0
}
$$
with exact rows where $B' \to B$ and $A' \to A$ are surjective ring maps
whose kernels are ideals of square zero. If $A \to B$ is \'etale,
and $J = I \otimes_A B$, then $A' \to B'$ is \'etale.
\end{lemma}
<<<<< END Stacks text as printed, tag 05YT >>>>>

<<<<< BEGIN Stacks text as printed, tag 03LC (descent-proposition-equivalence-quasi-coherent-functorial) >>>>>
\begin{proposition}
\label{proposition-equivalence-quasi-coherent-functorial}
Let $f : T \to S$ be a morphism of schemes.
\begin{enumerate}
\item The equivalences of categories of
Proposition \ref{proposition-equivalence-quasi-coherent}
are compatible with pullback.
More precisely, we have $f^*(\mathcal{G}^a) = (f^*\mathcal{G})^a$
for any quasi-coherent sheaf $\mathcal{G}$ on $S$.
\item The equivalences of categories of
Proposition \ref{proposition-equivalence-quasi-coherent} part (1)
are {\bf not} compatible with pushforward in general.
\item If $f$ is quasi-compact and quasi-separated, and
$\tau \in \{Zariski, \etale\}$ then $f_*$ and $f_{small, *}$
preserve quasi-coherent sheaves and the diagram
$$
\xymatrix{
\QCoh(\mathcal{O}_T)
\ar[rr]_{f_*} \ar[d]_{\mathcal{F} \mapsto \mathcal{F}^a} & &
\QCoh(\mathcal{O}_S)
\ar[d]^{\mathcal{G} \mapsto \mathcal{G}^a} \\
\QCoh(T_\tau, \mathcal{O}) \ar[rr]^{f_{small, *}} & &
\QCoh(S_\tau, \mathcal{O})
}
$$
is commutative, i.e., $f_{small, *}(\mathcal{F}^a) = (f_*\mathcal{F})^a$.
\end{enumerate}
\end{proposition}
<<<<< END Stacks text as printed, tag 03LC >>>>>

<<<<< BEGIN Stacks text as printed, tag 05YV (more-morphisms-lemma-first-order-thickening) >>>>>
\begin{lemma}
\label{lemma-first-order-thickening}
Let $X$ be a scheme over a base $S$. Consider a short exact sequence
$$
0 \to \mathcal{I} \to \mathcal{A} \to \mathcal{O}_X \to 0
$$
of sheaves on $X$ where $\mathcal{A}$ is a sheaf of
$f^{-1}\mathcal{O}_S$-algebras,
$\mathcal{A} \to \mathcal{O}_X$ is a surjection
of sheaves of $f^{-1}\mathcal{O}_S$-algebras, and $\mathcal{I}$ is its kernel.
If
\begin{enumerate}
\item $\mathcal{I}$ is an ideal of square zero in $\mathcal{A}$, and
\item $\mathcal{I}$ is quasi-coherent as an $\mathcal{O}_X$-module
\end{enumerate}
then $X' = (X, \mathcal{A})$ is a scheme and $X \to X'$ is a first
order thickening over $S$. Moreover, any first order thickening over
$S$ is of this form.
\end{lemma}
<<<<< END Stacks text as printed, tag 05YV >>>>>

<<<<< BEGIN Stacks text as printed, tag 0263 (spaces-definition-presentation) >>>>>
\begin{definition}
\label{definition-presentation}
Let $F$ be an algebraic space over $S$.
A {\it presentation} of $F$ is given by a scheme
$U$ over $S$ and an \'etale equivalence relation $R$ on $U$ over $S$, and
a surjective \'etale morphism $U \to F$ such that $R = U \times_F U$.
\end{definition}
<<<<< END Stacks text as printed, tag 0263 >>>>>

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

<<<<< BEGIN Stacks text as printed, tag 05YY (spaces-properties-lemma-descent-sheaf) >>>>>
\begin{lemma}
\label{lemma-descent-sheaf}
With $S$, $\varphi : U \to X$, and $(U, R, s, t, c, e, i)$ as above.
For any sheaf $\mathcal{F}$ on $X_\etale$ the
sheaf\footnote{In this lemma
and its proof we write simply $\varphi^{-1}$ instead of $\varphi_{small}^{-1}$
and similarly for all the other pullbacks.}
$\mathcal{G} = \varphi^{-1}\mathcal{F}$ comes equipped with a canonical
isomorphism
$$
\alpha :
t^{-1}\mathcal{G}
\longrightarrow
s^{-1}\mathcal{G}
$$
such that the diagram
$$
\xymatrix{
& \text{pr}_1^{-1}t^{-1}\mathcal{G} \ar[r]_-{\text{pr}_1^{-1}\alpha} &
\text{pr}_1^{-1}s^{-1}\mathcal{G} \ar@{=}[rd] & \\
\text{pr}_0^{-1}s^{-1}\mathcal{G} \ar@{=}[ru] & & &
c^{-1}s^{-1}\mathcal{G} \\
&
\text{pr}_0^{-1}t^{-1}\mathcal{G} \ar[lu]^{\text{pr}_0^{-1}\alpha} \ar@{=}[r] &
c^{-1}t^{-1}\mathcal{G} \ar[ru]_{c^{-1}\alpha}
}
$$
is a commutative. The functor $\mathcal{F} \mapsto (\mathcal{G}, \alpha)$
defines an equivalence of categories between sheaves on
$X_\etale$ and pairs $(\mathcal{G}, \alpha)$ as above.
\end{lemma}
<<<<< END Stacks text as printed, tag 05YY >>>>>

<<<<< BEGIN Stacks text as printed, tag 05ZN (spaces-more-morphisms-lemma-first-order-thickening-maps) >>>>>
\begin{lemma}
\label{lemma-first-order-thickening-maps}
Let $S$ be a scheme. Let $B$ be an algebraic space over $S$.
Let $X \subset X'$ and $Y \subset Y'$ be thickenings
of algebraic spaces over $B$. Let $f : X \to Y$ be a morphism of algebraic
spaces over $B$. Given any map of $\mathcal{O}_B$-algebras
$$
\alpha : f_{spaces, \etale}^{-1}\mathcal{O}_{Y'} \to \mathcal{O}_{X'}
$$
such that
$$
\xymatrix{
f_{spaces, \etale}^{-1}\mathcal{O}_Y \ar[r]_-{f^\sharp} \ar[r] &
\mathcal{O}_X \\
f_{spaces, \etale}^{-1}\mathcal{O}_{Y'} \ar[r]^-\alpha
\ar[u]^{i_Y^\sharp} &
\mathcal{O}_{X'} \ar[u]_{i_X^\sharp}
}
$$
commutes, there exists a unique morphism of $(f, f')$ of
thickenings over $B$ such that $\alpha = (f')^\sharp$.
\end{lemma}
<<<<< END Stacks text as printed, tag 05ZN >>>>>

<<<<< BEGIN Stacks text as printed, spaces-more-morphisms.tex from section-conventions >>>>>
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








<<<<< END Stacks text as printed, spaces-more-morphisms.tex from section-conventions >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN SquareZeroExtensionEnlargedRealization.lean, module docstring >>>>>
/-!
# Square-zero extensions of the étale structure sheaf are realized after enlarging the site

Let `f : X ⟶ Y` be a morphism of algebraic spaces over `S` for a big fppf site `B`, and let
`0 ⟶ ℐ ⟶ 𝒜 ⟶ 𝒪_X ⟶ 0` be a square-zero extension of `𝒪_X` on `X_ét` by a quasi-coherent
`ℐ`, with `𝒜` an `f⁻¹𝒪_Y`-algebra (`AlgebraicGeometry.Space.SquareZeroExtension`). Stacks 05ZT
asserts that it is the structure sheaf of a first-order thickening `X ⊂ X'` over `Y`. On a big
fppf site of a fixed size this is false (see the docstring of
`AlgebraicGeometry.Space.SquareZeroExtension.nonempty_enlargedRealization`); what holds, and is
proved here, is the statement after enlarging the big fppf site: there is a big fppf site `B'`
containing `B` to which `X`, `Y`, `f` and the extension transport, and on which the transported
extension is realized.

The proof transports a charted presentation of `f` to a site containing the thickenings of its
two presenting charts (`AlgebraicGeometry.SiteEnlargement.transportChartedPresentation`), whose
transported thickened charts it then also contains
(`AlgebraicGeometry.SiteEnlargement.contains_chartThickening_transportPresentationChart`), and
applies the realization on a site containing the thickened charts
(`AlgebraicGeometry.Space.SquareZeroExtension.nonempty_realization`).

## Main definitions

* `AlgebraicGeometry.Space.SquareZeroExtension.EnlargedRealization`: a realization after
  enlarging the big fppf site.

## Main results

* `AlgebraicGeometry.Space.SquareZeroExtension.nonempty_enlargedRealization`: Stacks 05ZT, in its
  corrected form.

## References

* [Stacks Project, Tag 05ZT](https://stacks.math.columbia.edu/tag/05ZT)
-/
<<<<< END SquareZeroExtensionEnlargedRealization.lean, module docstring >>>>>

<<<<< BEGIN SquareZeroExtensionEnlargedRealization.lean, declaration docstring >>>>>
/-- **Stacks 05ZT, corrected: a square-zero extension of the étale structure sheaf by a
quasi-coherent module is realized by a first-order thickening after enlarging the big fppf
site.**

*Why the enlargement.* On a big fppf site `B` of a fixed cutoff `κ` the statement is false. Take
`X = Y = S = Spec k` for a field `k` of size below `κ` and `𝒜 = 𝒪_X ⊕ ℐ` the trivial square-zero
extension by the free module `ℐ = 𝒪_X^{(κ)}` of rank `κ`, which is quasi-coherent. A first-order
thickening `X ⊂ X'` realizing it is a thickening of an affine scheme, hence an affine scheme
(Stacks 07VT), `X' = Spec R` with `R ⟶ k` surjective with kernel `ℐ(X) = k^{(κ)}`, so `#R ≥ κ`.
But `X'` is an algebraic space for `B`, so it has an étale chart from an object of `B`; a nonempty
affine open `U` of it is an object of `B`, of size below `κ`, and it maps onto the one-point space
`X'`. So `R ⟶ Γ(U, 𝒪_U)` is faithfully flat, hence injective, and `#R ≤ #Γ(U, 𝒪_U) < κ`: a
contradiction.

*What is proved.* There is a big fppf site `B'` containing `B` (the realization uses a site
containing the thickenings of the two presenting charts of a charted presentation of `f`), with
the transport of `X`, `Y`, `f` and `E` to `B'` (`AlgebraicGeometry.Space.siteTransport`), and a
realization of the transported extension on `B'`. This is the Stacks statement read with the
universe of schemes allowed to grow, which is how the Stacks project uses it. -/
<<<<< END SquareZeroExtensionEnlargedRealization.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
05ZT | fails | other | natural | The fixed-site counterexample is valid mathematics, but (recalled from memory) a Stacks standing convention on ring sizes excludes it.

**05ZT.** For a literally fixed site the argument is sound: X′ is affine, R ≅ k ⊕ k^{(κ)}, and faithful flatness over an object of the site bounds #R. The library's error is ignoring a standing convention. From memory, the Conventions sections of the Spaces chapters say all rings considered have their spectrum in the big fppf site. 𝒜(X) violates this, so the example is not an instance. That Conventions section is not pasted. The library's enlargement of the site formalizes that convention.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
05ZT | fails | reading | natural | The cardinality obstruction depends on fixing a site cutoff that the library itself says may grow in the intended reading.

**05ZT.** The split example has an explicit realization, \(\operatorname{Spec}(k\oplus k^{(\kappa)})\), with square-zero second summand. Its size obstructs realization inside a fixed smaller site if that site permits the proposed sheaf as input. Enlargement accommodates the realization. The packet omits the global size conventions, so the intended reading here rests on the library’s own account.
<<<<< END Reader B >>>>>
