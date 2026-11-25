# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0CCS, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the source's definition of a linear series g^r_d admits r = d = 0, so that the trivial series (O_X, k) on a curve of genus one is an instance of the printed lemma and defeats its equality clause.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0CCS, and what the library proves instead. Say whether the documentation
makes this claim about 0CCS itself or about a neighbouring tag.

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

    0CCS | VERDICT | KIND | CORRECTION | one sentence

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

## Tag 0CCS (curves-lemma-grd-inequalities)

<<<<< BEGIN Stacks text as printed, tag 0CCS >>>>>
\begin{lemma}
\label{lemma-grd-inequalities}
Let $k$ be a field. Let $X$ be a proper curve over $k$ with
$H^0(X, \mathcal{O}_X) = k$. If $X$ has a $\mathfrak g^r_d$, then
$r \leq d$. If equality holds, then $H^1(X, \mathcal{O}_X) = 0$, i.e.,
the genus of $X$ (Definition \ref{definition-genus}) is $0$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0CCS >>>>>

<<<<< BEGIN opening of the section that contains tag 0CCS >>>>>
\section{Linear series}
\label{section-linear-series}

\noindent
We deviate from the classical story
(see Remark \ref{remark-classical-linear-series})
by defining linear series in the following manner.
<<<<< END opening of the section that contains tag 0CCS >>>>>

<<<<< BEGIN library documentation on tag 0CCS, from LinearSeries.lean, comment on the tag attribute (excerpt) >>>>>
both assertions, under the source's own hypotheses. Tag 02O6 at the structure sheaf, Tag 0B5T clause (4) and the ampleness of `ℒ` that the latter consumes are all proved here. `0 < d` is assumed for the equality clause because the source's statement is false at `r = d = 0`, by `AlgebraicGeometry.exists_counterexample_to_displayed_statement_of_tag_0CCS_at_zero`
<<<<< END library documentation on tag 0CCS, from LinearSeries.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0CCS, from LinearSeries.lean, declaration docstring (excerpt) >>>>>
/-- Let `X` be a proper curve over a field `k` with `H⁰(X, 𝒪_X) = k`, spelled as invertibility of the canonical map from `k`. If `X` has a `𝔤^r_d`, then `r ≤ d`, and if moreover `0 < d` and `r = d`, then the genus of `X` is zero. -/
<<<<< END library documentation on tag 0CCS, from LinearSeries.lean, declaration docstring (excerpt) >>>>>

# 2. The printed proof of 0CCS

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Let $(\mathcal{L}, V)$ be a $\mathfrak g^r_d$. Since this will only
increase $r$, we may assume $V = H^0(X, \mathcal{L})$. Choose a
nonzero element $s \in V$.  Then the zero scheme of $s$ is an effective Cartier
divisor $D \subset X$, we have $\mathcal{L} = \mathcal{O}_X(D)$, and
we have a short exact sequence
$$
0 \to \mathcal{O}_X \to \mathcal{L} \to \mathcal{L}|_D \to 0
$$
see Divisors, Lemma \ref{divisors-lemma-characterize-OD} and
Remark \ref{divisors-remark-ses-regular-section}.
By Varieties, Lemma \ref{varieties-lemma-degree-effective-Cartier-divisor}
we have $\deg(D) = \deg(\mathcal{L}) = d$.
Since $D$ is an Artinian scheme we have
$\mathcal{L}|_D \cong \mathcal{O}_D$\footnote{In our case this
follows from Divisors, Lemma
\ref{divisors-lemma-finite-trivialize-invertible-upstairs}
as $D \to \Spec(k)$ is finite.}.
Thus
$$
\dim_k H^0(D, \mathcal{L}|_D) = \dim_k H^0(D, \mathcal{O}_D) = \deg(D) = d
$$
On the other hand, by assumption
$\dim_k H^0(X, \mathcal{O}_X) = 1$ and $\dim H^0(X, \mathcal{L}) = r + 1$.
We conclude that $r + 1 \leq 1 + d$, i.e., $r \leq d$ as in the lemma.

\medskip\noindent
Assume equality holds. Then
$H^0(X, \mathcal{L}) \to H^0(X, \mathcal{L}|_D)$ is surjective.
If we knew that $H^1(X, \mathcal{L})$ was zero, then we would
conclude that $H^1(X, \mathcal{O}_X)$ is zero by the long exact
cohomology sequence and the proof would
be complete. Our strategy will be to replace $\mathcal{L}$ by a
large power which has vanishing. As $\mathcal{L}|_D$ is the
trivial invertible module (see above), we can
find a section $t$ of $\mathcal{L}$ whose restriction
of $D$ generates $\mathcal{L}|_D$.
Consider the multiplication map
$$
\mu :
H^0(X, \mathcal{L}) \otimes_k H^0(X, \mathcal{L})
\longrightarrow
H^0(X, \mathcal{L}^{\otimes 2})
$$
and consider the short exact sequence
$$
0 \to \mathcal{L} \xrightarrow{s}
\mathcal{L}^{\otimes 2} \to \mathcal{L}^{\otimes 2}|_D \to 0
$$
Since $H^0(\mathcal{L}) \to H^0(\mathcal{L}|_D)$ is surjective and since
$t$ maps to a trivialization of $\mathcal{L}|_D$ we see that
$\mu(H^0(X, \mathcal{L}) \otimes t)$ gives a subspace of
$H^0(X, \mathcal{L}^{\otimes 2})$ surjecting onto the global sections of
$\mathcal{L}^{\otimes 2}|_D$. Thus we see that
$$
\dim H^0(X, \mathcal{L}^{\otimes 2}) = r + 1 + d = 2r + 1 =
\deg(\mathcal{L}^{\otimes 2}) + 1
$$
Ok, so $\mathcal{L}^{\otimes 2}$ has the same property as $\mathcal{L}$, i.e.,
that the dimension of the space of global sections is equal to the
degree plus one. Since $\mathcal{L}$ is ample
(Varieties, Lemma \ref{varieties-lemma-ample-curve})
there exists some $n_0$ such that $\mathcal{L}^{\otimes n}$
has vanishing $H^1$ for all $n \geq n_0$
(Cohomology of Schemes, Lemma \ref{coherent-lemma-coherent-proper-ample}).
Thus applying the argument above to $\mathcal{L}^{\otimes n}$
with $n = 2^m$ for some sufficiently large $m$ we conclude the
lemma is true.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0CCN (curves-definition-linear-series) >>>>>
\begin{definition}
\label{definition-linear-series}
Let $k$ be a field. Let $X$ be a proper scheme of dimension $\leq 1$ over $k$.
Let $d \geq 0$ and $r \geq 0$.
A {\it linear series of degree $d$ and dimension $r$}
is a pair $(\mathcal{L}, V)$ where $\mathcal{L}$ is an
invertible $\mathcal{O}_X$-module of degree $d$
(Varieties, Definition \ref{varieties-definition-degree-invertible-sheaf})
and $V \subset H^0(X, \mathcal{L})$ is a $k$-subvector space
of dimension $r + 1$. We will abbreviate this by saying
$(\mathcal{L}, V)$ is a {\it $\mathfrak g^r_d$} on $X$.
\end{definition}
<<<<< END Stacks text as printed, tag 0CCN >>>>>

<<<<< BEGIN Stacks text as printed, tag 0CCT (curves-remark-classical-linear-series) >>>>>
\begin{remark}[Classical definition]
\label{remark-classical-linear-series}
Let $X$ be a smooth projective curve over an algebraically closed field $k$.
We say two effective Cartier divisors $D, D' \subset X$ are
{\it linearly equivalent} if and only if
$\mathcal{O}_X(D) \cong \mathcal{O}_X(D')$ as $\mathcal{O}_X$-modules.
Since $\Pic(X) = \text{Cl}(X)$
(Divisors, Lemma \ref{divisors-lemma-local-rings-UFD-c1-bijective})
we see that $D$ and $D'$ are linearly equivalent
if and only if the Weil divisors associated to
$D$ and $D'$ define the same element of $\text{Cl}(X)$.
Given an effective Cartier divisor $D \subset X$ of degree $d$ the
{\it complete linear system} or {\it complete linear series} $|D|$ of $D$
is the set of effective Cartier divisors $E \subset X$
which are linearly equivalent to $D$.
Another way to say it is that $|D|$ is the set of closed
points of the fibre of the morphism
$$
\gamma_d :
\underline{\Hilbfunctor}^d_{X/k}
\longrightarrow
\underline{\Picardfunctor}^d_{X/k}
$$
(Picard Schemes of Curves, Lemma \ref{pic-lemma-picard-pieces})
over the closed point corresponding to $\mathcal{O}_X(D)$.
This gives $|D|$ a natural scheme structure and it
turns out that $|D| \cong \mathbf{P}^m_k$ with
$m + 1 = h^0(\mathcal{O}_X(D))$. In fact, more canonically we have
$$
|D| = \mathbf{P}(H^0(X, \mathcal{O}_X(D))^\vee)
$$
where $(-)^\vee$ indicates $k$-linear dual and $\mathbf{P}$ is as
in Constructions, Example \ref{constructions-example-projective-space}.
In this language a {\it linear system} or a {\it linear series} on
$X$ is a closed subvariety $L \subset |D|$ which can be cut out by
linear equations. If $L$ has dimension $r$, then $L = \mathbf{P}(V^\vee)$
where $V \subset H^0(X, \mathcal{O}_X(D))$ is a linear subspace
of dimension $r + 1$. Thus the classical linear series
$L \subset |D|$ corresponds to the linear series $(\mathcal{O}_X(D), V)$
as defined above.
\end{remark}
<<<<< END Stacks text as printed, tag 0CCT >>>>>

<<<<< BEGIN Stacks text as printed, tag 0CCQ (curves-lemma-linear-series-trivial-existence) >>>>>
\begin{lemma}
\label{lemma-linear-series-trivial-existence}
Let $k$ be a field. Let $X$ be a proper scheme of dimension $\leq 1$ over $k$.
If $X$ has a $\mathfrak g^r_d$, then $X$ has a $\mathfrak g^s_d$ for
all $0 \leq s \leq r$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0CCQ >>>>>

<<<<< BEGIN Stacks text as printed, tag 0BY7 (curves-definition-genus) >>>>>
\begin{definition}
\label{definition-genus}
Let $k$ be a field. Let $X$ be a proper scheme over $k$ having
dimension $1$ and $H^0(X, \mathcal{O}_X) = k$.
Then the {\it genus} of $X$ is $g = \dim_k H^1(X, \mathcal{O}_X)$.
\end{definition}
<<<<< END Stacks text as printed, tag 0BY7 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0C6K (divisors-remark-ses-regular-section) >>>>>
\begin{remark}
\label{remark-ses-regular-section}
Let $X$ be a scheme, $\mathcal{L}$ an invertible $\mathcal{O}_X$-module,
and $s$ a regular section of $\mathcal{L}$. Then the zero scheme
$D = Z(s)$ is an effective Cartier divisor on $X$ and there are
short exact sequences
$$
0 \to \mathcal{O}_X \to \mathcal{L} \to i_*(\mathcal{L}|_D) \to 0
\quad\text{and}\quad
0 \to \mathcal{L}^{\otimes -1} \to \mathcal{O}_X \to i_*\mathcal{O}_D \to 0.
$$
Given an effective Cartier divisor $D \subset X$ using
Lemmas \ref{lemma-characterize-OD} and
\ref{lemma-conormal-effective-Cartier-divisor}
we get
$$
0 \to \mathcal{O}_X \to \mathcal{O}_X(D) \to i_*(\mathcal{N}_{D/X}) \to 0
\quad\text{and}\quad
0 \to \mathcal{O}_X(-D) \to \mathcal{O}_X \to i_*(\mathcal{O}_D) \to 0
$$
\end{remark}
<<<<< END Stacks text as printed, tag 0C6K >>>>>

<<<<< BEGIN Stacks text as printed, tag 0BUT (divisors-lemma-finite-trivialize-invertible-upstairs) >>>>>
\begin{lemma}
\label{lemma-finite-trivialize-invertible-upstairs}
Let $\pi : X \to Y$ be a finite morphism of schemes.
Let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module.
Let $y \in Y$. There exists an open neighbourhood
$V \subset Y$ of $y$ such that $\mathcal{L}|_{\pi^{-1}(V)}$ is trivial.
\end{lemma}
<<<<< END Stacks text as printed, tag 0BUT >>>>>

<<<<< BEGIN Stacks text as printed, tag 0B5X (varieties-lemma-ample-curve) >>>>>
\begin{lemma}
\label{lemma-ample-curve}
Let $k$ be a field. Let $X$ be a proper curve over $k$.
Let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module.
Then $\mathcal{L}$ is ample if and only if $\deg(\mathcal{L}) > 0$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0B5X >>>>>

<<<<< BEGIN Stacks text as printed, tag 0B5T (coherent-lemma-coherent-proper-ample) >>>>>
\begin{lemma}
\label{lemma-coherent-proper-ample}
Let $R$ be a Noetherian ring. Let $X \to \Spec(R)$ be a proper morphism.
Let $\mathcal{L}$ be an ample invertible sheaf on $X$. Let $\mathcal{F}$
be a coherent $\mathcal{O}_X$-module.
\begin{enumerate}
\item The graded ring
$A = \bigoplus_{d \geq 0} H^0(X, \mathcal{L}^{\otimes d})$
is a finitely generated $R$-algebra.
\item There exists an $r \geq 0$ and
$d_1, \ldots, d_r \in \mathbf{Z}$ and a surjection
$$
\bigoplus\nolimits_{j = 1, \ldots, r} \mathcal{L}^{\otimes d_j}
\longrightarrow \mathcal{F}.
$$
\item For any $p$ the cohomology group $H^p(X, \mathcal{F})$ is a finite
$R$-module.
\item If $p > 0$, then
$H^p(X, \mathcal{F} \otimes_{\mathcal{O}_X} \mathcal{L}^{\otimes d}) = 0$
for all $d$ large enough.
\item For any $k \in \mathbf{Z}$ the graded $A$-module
$$
\bigoplus\nolimits_{d \geq k}
H^0(X, \mathcal{F} \otimes_{\mathcal{O}_X} \mathcal{L}^{\otimes d})
$$
is a finite $A$-module.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0B5T >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN LinearSeries.lean, module docstring >>>>>
/-!
# Linear series on a proper curve

A *linear series* of degree `d` and dimension `r`, classically a `𝔤^r_d`, on a proper scheme of
dimension at most one over a field `k` is an invertible sheaf of degree `d` together with an
`(r + 1)`-dimensional subspace of its space of global sections. Passing to a subspace of a linear
series produces a linear series of the same degree and any smaller dimension.

## Main definitions

* `AlgebraicGeometry.LinearSeries`: a linear series on a proper curve.
* `AlgebraicGeometry.tensorPowSucc`: the tensor powers `ℒ^{⊗ n}` of a module on a scheme.

## Main results

* `AlgebraicGeometry.finrank_cohomologyOverField_unit_zero_eq_one`: on a scheme over `k` whose only
  global functions are the constants, `dim_k H⁰(X, 𝒪_X) = 1`.
* `AlgebraicGeometry.linearSeries_nonempty_of_le`: a linear series of dimension `r` yields one of
  the same degree and every dimension at most `r`.
* `AlgebraicGeometry.linearSeries_dimension_le_degree`: on a proper curve whose only global regular
  functions are the constants, a `𝔤^r_d` has `r ≤ d`.
* `AlgebraicGeometry.genus_eq_zero_of_linearSeries_dimension_eq_degree`: such a curve carrying a
  `𝔤^d_d` of positive degree `d` has genus zero.
* `AlgebraicGeometry.linearSeries_dimension_le_degree_and_genus_eq_zero`: both of these statements
  together.
* `AlgebraicGeometry.nonempty_linearSeries_zero_zero`: such a curve carries a `𝔤^0_0`.
* `AlgebraicGeometry.exists_counterexample_to_displayed_statement_of_tag_0CCS_at_zero`: such a
  curve of nonzero genus carries a `𝔤^r_d` with `r = d`.
* `AlgebraicGeometry.tensorPowSuccIsoTensorPowModule`: the tensor powers above agree with
  `Stacks.Ample.tensorPowModule` in nonnegative degree.
* `AlgebraicGeometry.exists_isZero_cohomologyOverField_one_tensorPowSucc_of_isAmple`: an ample
  invertible module on a scheme proper over a field has a tensor power with vanishing `H¹`.

## References

* [Stacks Project, Tag 0CCN](https://stacks.math.columbia.edu/tag/0CCN)
* [Stacks Project, Tag 0CCQ](https://stacks.math.columbia.edu/tag/0CCQ)
* [Stacks Project, Tag 0CCS](https://stacks.math.columbia.edu/tag/0CCS)
* [Stacks Project, Tag 01CA](https://stacks.math.columbia.edu/tag/01CA)
* [Stacks Project, Tag 02O6](https://stacks.math.columbia.edu/tag/02O6)
* [Stacks Project, Tag 0B5T](https://stacks.math.columbia.edu/tag/0B5T)
* [Stacks Project, Tag 0B5X](https://stacks.math.columbia.edu/tag/0B5X)
* [Stacks Project, Tag 01PS](https://stacks.math.columbia.edu/tag/01PS)
* [Stacks Project, Tag 0H78](https://stacks.math.columbia.edu/tag/0H78)
-/
<<<<< END LinearSeries.lean, module docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0CCS | stands | edge-case | natural | (𝒪_X, k) is a 𝔤⁰₀ on every such X, so the equality clause would force an elliptic curve to have genus 0.

**0CCS.** This rests on the definition of 𝔤^r_d (deg L = d, dim V = r+1, with d,r ≥ 0), which is not pasted; I recall it from Stacks. If that definition required d ≥ 1, the claim would fail.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0CCS | undecided | parameter-range | natural | The trivial series settles the mathematics at zero, but the packet omits the source’s definition governing that parameter.

**0CCS.** On an elliptic curve, \((\mathcal O_X,k\cdot1)\) has degree zero, projective dimension zero and genus one. This defeats the equality clause under the usual definition of a linear series, even if base-point-freeness is required. The opening announces a departure from the classical definition and stops before giving it. Whether it admits \(r=d=0\) determines the verdict.
<<<<< END Reader B >>>>>
