# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0EJA, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the printed statement of 0EJA is false without the hypotheses the library adds, or whether only the printed proof's appeal to Lemma 0EIY fails when the ring is not catenary, the statement being possibly true.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0EJA, and what the library proves instead. Say whether the documentation
makes this claim about 0EJA itself or about a neighbouring tag.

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

    0EJA | VERDICT | KIND | CORRECTION | one sentence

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

# 2. The printed proof of 0EJA

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
We will use Lemma \ref{lemma-explain-2-3-cd-1}
without further mention. In particular, we see the condition is necessary.
Conversely, suppose the condition is true.
Note that $\delta^Y_Z(y) = \dim(\overline{\{y\}})$ by
Lemma \ref{lemma-discussion}. Let us write $\delta$ for this function.
Let $y \in U \cap Y$. If $\delta(y) > 2$, then the inequality
of Lemma \ref{lemma-explain-2-3-cd-1} holds.
Finally, suppose $\delta(y) = 2$. We have to show that
$$
\text{depth}((\mathcal{F}_y^\wedge)_\mathfrak p) +
\dim(\mathcal{O}_{X, y}^\wedge/\mathfrak p) > 1
$$
Choose a specialization $y \leadsto y'$ with $\delta(y') = 1$. Then
there is a ring map $\mathcal{O}_{X, y'}^\wedge \to \mathcal{O}_{X, y}^\wedge$
which identifies the target with the completion of the localization
of $\mathcal{O}_{X, y'}^\wedge$ at a prime $\mathfrak q$
with $\dim(\mathcal{O}_{X, y'}^\wedge/\mathfrak q) = 1$.
Moreover, we then obtain
$$
\mathcal{F}_y^\wedge =
\mathcal{F}_{y'}^\wedge
\otimes_{\mathcal{O}_{X, y'}^\wedge}
\mathcal{O}_{X, y}^\wedge
$$
Let $\mathfrak p' \subset \mathcal{O}_{X, y'}^\wedge$ be the image
of $\mathfrak p$.
By Local Cohomology, Lemma \ref{local-cohomology-lemma-change-completion}
we have
\begin{align*}
\text{depth}((\mathcal{F}_y^\wedge)_\mathfrak p) +
\dim(\mathcal{O}_{X, y}^\wedge/\mathfrak p)
& =
\text{depth}((\mathcal{F}_{y'}^\wedge)_{\mathfrak p'}) +
\dim((\mathcal{O}_{X, y}^\wedge/\mathfrak p)_{\mathfrak p'}) \\
& =
\text{depth}((\mathcal{F}_{y'}^\wedge)_{\mathfrak p'}) +
\dim(\mathcal{O}_{X, y}^\wedge/\mathfrak p') - 1
\end{align*}
the last equality because the specialization is immediate.
Thus the lemma is prove by the assumed inequality for $y', \mathfrak p'$.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0EIY (algebraization-lemma-discussion) >>>>>
\begin{lemma}
\label{lemma-discussion}
Let $Y$ be a Noetherian scheme and let $Z \subset Y$ be a closed subset.
\begin{enumerate}
\item For $y \in Y$ we have $\delta_Z(y) = 0 \Leftrightarrow y \in Z$.
\item The subsets $\{y \in Y \mid \delta_Z(y) \leq k\}$ are
stable under specialization.
\item For $y \in Y$ and $z \in \overline{\{y\}} \cap Z$ we have
$\dim(\mathcal{O}_{\overline{\{y\}}, z}) \geq \delta_Z(y)$.
\item If $\delta$ is a dimension function on $Y$, then
$\delta_Z(y) \geq \delta(y) - \delta_{max}$ where $\delta_{max}$
is the maximum value of $\delta$ on $Z$.
\item If $Y = \Spec(A)$ is the spectrum of a catenary Noetherian local ring
with maximal ideal $\mathfrak m$ and $Z = \{\mathfrak m\}$, then
$\delta_Z(y) = \dim(\overline{\{y\}})$.
\item If $Y' \subset Y$ is an open subscheme, then
$\delta^{Y'}_{Y' \cap Z}(y') \geq \delta^Y_Z(y')$ for $y' \in Y'$.
\end{enumerate}
Assume $Y$ is catenary. Then
\begin{enumerate}
\setcounter{enumi}{6}
\item Let $y' \leadsto y$ be an immediate specialization of points of $Y$.
If $Y$ is catenary, then $\delta_Z(y') \leq \delta_Z(y) + 1$.
\item Given a pattern of specializations
$$
\xymatrix{
& y'_0 \ar@{~>}[ld] \ar@{~>}[rd] &
& y'_1 \ar@{~>}[ld] & \ldots
& y'_{k - 1} \ar@{~>}[rd] &
\\
y_0 & &
y_1 & &
\ldots & &
y_k = y
}
$$
between points of $Y$ with $y_0 \in Z$ and $y_i' \leadsto y_i$
an immediate specialization, then $\delta_Z(y_k) \leq k$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0EIY >>>>>

<<<<< BEGIN Stacks text as printed, tag 0EJ3 (algebraization-definition-s-d-inequalities) >>>>>
\begin{definition}
\label{definition-s-d-inequalities}
In Situation \ref{situation-algebraize} let $(\mathcal{F}_n)$ be an object
of $\textit{Coh}(U, I\mathcal{O}_U)$. Let $a, b$ be integers.
Let $\delta^Y_Z$ be as in (\ref{equation-delta-Z}).
We say
{\it $(\mathcal{F}_n)$ satisfies the $(a, b)$-inequalities} if for
$y \in U \cap Y$ and a prime $\mathfrak p \subset \mathcal{O}_{X, y}^\wedge$
with $\mathfrak p \not \in V(I\mathcal{O}_{X, y}^\wedge)$
\begin{enumerate}
\item if $V(\mathfrak p) \cap V(I\mathcal{O}_{X, y}^\wedge) \not =
\{\mathfrak m_y^\wedge\}$, then
$$
\text{depth}((\mathcal{F}^\wedge_y)_\mathfrak p) + \delta^Y_Z(y) \geq a
\quad\text{or}\quad
\text{depth}((\mathcal{F}^\wedge_y)_\mathfrak p) +
\dim(\mathcal{O}_{X, y}^\wedge/\mathfrak p) + \delta^Y_Z(y) > b
$$
\item if $V(\mathfrak p) \cap V(I\mathcal{O}_{X, y}^\wedge) =
\{\mathfrak m_y^\wedge\}$, then
$$
\text{depth}((\mathcal{F}^\wedge_y)_\mathfrak p) + \delta^Y_Z(y) > a
$$
\end{enumerate}
We say {\it $(\mathcal{F}_n)$ satisfies the strict $(a, b)$-inequalities}
if for $y \in U \cap Y$ and a prime
$\mathfrak p \subset \mathcal{O}_{X, y}^\wedge$ with
$\mathfrak p \not \in V(I\mathcal{O}_{X, y}^\wedge)$
we have
$$
\text{depth}((\mathcal{F}^\wedge_y)_\mathfrak p) + \delta^Y_Z(y) > a
\quad\text{or}\quad
\text{depth}((\mathcal{F}^\wedge_y)_\mathfrak p) +
\dim(\mathcal{O}_{X, y}^\wedge/\mathfrak p) + \delta^Y_Z(y) > b
$$
\end{definition}
<<<<< END Stacks text as printed, tag 0EJ3 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0EHC (algebraization-situation-algebraize) >>>>>
\begin{situation}
\label{situation-algebraize}
Here $A$ is a Noetherian ring and $I \subset \mathfrak a \subset A$ are ideals.
We set $X = \Spec(A)$, $Y = V(I) = \Spec(A/I)$, and
$Z = V(\mathfrak a) = \Spec(A/\mathfrak a)$. Furthermore $U = X \setminus Z$.
\end{situation}
<<<<< END Stacks text as printed, tag 0EHC >>>>>

<<<<< BEGIN Stacks text as printed, tag 0EKW (algebraization-lemma-explain-2-3-cd-1) >>>>>
\begin{lemma}
\label{lemma-explain-2-3-cd-1}
In Situation \ref{situation-algebraize} let $(\mathcal{F}_n)$ be an object
of $\textit{Coh}(U, I\mathcal{O}_U)$. If $\text{cd}(A, I) = 1$, then
$\mathcal{F}$ satisfies the $(2, 3)$-inequalities if and only if
$$
\text{depth}((\mathcal{F}^\wedge_y)_\mathfrak p) +
\dim(\mathcal{O}_{X, y}^\wedge/\mathfrak p) + \delta^Y_Z(y) > 3
$$
for all $y \in U \cap Y$ and $\mathfrak p \subset \mathcal{O}_{X, y}^\wedge$
with $\mathfrak p \not \in V(I\mathcal{O}_{X, y}^\wedge)$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EKW >>>>>

<<<<< BEGIN Stacks text as printed, tag 0EHW (local-cohomology-lemma-change-completion) >>>>>
\begin{lemma}
\label{lemma-change-completion}
Let $A$ be a Noetherian ring which has a dualizing complex.
Let $I \subset A$ be an ideal.
Let $M$ be a finite $A$-module. Let $A', M'$ be the $I$-adic
completions of $A, M$. Let $\mathfrak p' \subset \mathfrak q'$
be prime ideals of $A'$ with $\mathfrak q' \in V(IA')$
lying over $\mathfrak p \subset \mathfrak q$ in $A$. Then
$$
\text{depth}_{A_{\mathfrak p'}}(M'_{\mathfrak p'})
\geq
\text{depth}_{A_\mathfrak p}(M_\mathfrak p)
$$
and
$$
\text{depth}_{A_{\mathfrak p'}}(M'_{\mathfrak p'}) +
\dim((A'/\mathfrak p')_{\mathfrak q'}) =
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) +
\dim((A/\mathfrak p)_\mathfrak q)
$$
\end{lemma}
<<<<< END Stacks text as printed, tag 0EHW >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN DepthInequalitiesUnwindingCorrected.lean, module docstring >>>>>
/-!
# Stacks 0EJA in corrected form

Fix an algebraization situation (Stacks 0EHC): a Noetherian ring `A` with ideals `I ⊆ 𝔞`, with
`X = Spec(A)`, `Y = V(I)`, `Z = V(𝔞)` and `U = X \ Z`, and let `(ℱ_n)` be an object of
`Coh(U, I𝒪_U)`. Assume (1) `A` is local with `𝔞 = 𝔪` and (2) `cd(A, I) = 1`. Stacks 0EJA
asserts that `(ℱ_n)` satisfies the `(2, 3)`-inequalities if and only if

`depth((ℱ_y^∧)_𝔭) + dim(𝒪_{X,y}^∧/𝔭) > 2`

for every `y ∈ U ∩ Y` with `dim({y}‾) = 1` and every prime `𝔭 ⊆ 𝒪_{X,y}^∧` with
`𝔭 ∉ V(I𝒪_{X,y}^∧)`.

The necessity direction is true at hypotheses (1) and (2). The sufficiency direction is false
there: `Stacks.NonCatenaryExample.not_stacks0EJA` is a counterexample, in which `A/I` is not
catenary. This file states the corrected lemma in one declaration: necessity at (1) and (2), and
the equivalence once one adds (3) `A/I` is catenary and (4) at every point `y'` of `U ∩ Y` with
`dim({y'}‾) = 1` the completed local ring `𝒪_{X,y'}^∧` is universally catenary with
Cohen--Macaulay formal fibres. Hypothesis (3) is what Stacks 0EIY (5), quoted by the published
proof, asks for; (4) is what the published proof's use of Stacks 0EHW needs. Both hold when `A`
has a dualizing complex, the standing hypothesis of the neighbouring Stacks 0EJ9 and 0EJB; see
`satisfiesDepthInequalities_two_three_iff_two_lt_depth_add_dim_of_isDualizingComplex`.
Whether (3) without (4) suffices is open; the analysis is in the module docstring of
`StacksFrontier.AlgebraicGeometry.Algebraization.DepthInequalitiesUnwindingCriterion`.

## Main results

* `Stacks.Algebraization.satisfiesDepthInequalities_two_three_imp_and_iff_of_isCatenary` —
  Stacks 0EJA in corrected form.

## References

* [Stacks Project, Tag 0EJA](https://stacks.math.columbia.edu/tag/0EJA)
* [Stacks Project, Tag 0EHC](https://stacks.math.columbia.edu/tag/0EHC), the situation.
* [Stacks Project, Tag 0EIY](https://stacks.math.columbia.edu/tag/0EIY), the distance function.
* [Stacks Project, Tag 0EHW](https://stacks.math.columbia.edu/tag/0EHW), depth plus dimension
  under completion.
-/
<<<<< END DepthInequalitiesUnwindingCorrected.lean, module docstring >>>>>

<<<<< BEGIN DepthInequalitiesUnwindingCorrected.lean, declaration docstring >>>>>
/-- **Stacks 0EJA, corrected.** In Situation 0EHC let `(ℱ_n)` be an object of `Coh(U, I𝒪_U)`.
Assume (1) `A` is local with `𝔞 = 𝔪` and (2) `cd(A, I) = 1`. Then:

* if `(ℱ_n)` satisfies the `(2, 3)`-inequalities, then
  `depth((ℱ_y^∧)_𝔭) + dim(𝒪_{X,y}^∧/𝔭) > 2` for every `y ∈ U ∩ Y` with `dim({y}‾) = 1` and every
  prime `𝔭 ⊆ 𝒪_{X,y}^∧` with `𝔭 ∉ V(I𝒪_{X,y}^∧)`;
* if moreover (3) `A/I` is catenary and (4) at every `y' ∈ U ∩ Y` with `dim({y'}‾) = 1` the
  completed local ring `𝒪_{X,y'}^∧` is universally catenary with Cohen--Macaulay formal fibres,
  then `(ℱ_n)` satisfies the `(2, 3)`-inequalities if and only if that bound holds.

At (1) and (2) alone the converse of the first part is false:
`Stacks.NonCatenaryExample.not_stacks0EJA`. -/
<<<<< END DepthInequalitiesUnwindingCorrected.lean, declaration docstring >>>>>

<<<<< BEGIN Final.lean, module docstring >>>>>
/-!
# Stacks 0EJA is false: the unconditional statement

The criterion of Stacks 0EJA, at its published hypotheses (Situation 0EHC, `A` local with
`𝔞 = 𝔪`, `cd(A, I) = 1`), fails for the non-catenary local ring `A''` of
`StacksFrontier.AlgebraicGeometry.Algebraization.NonCatenaryCounterexample.Counterexample`, over the
field `K = ℚ(t₀, t₁, …)` (lifted to the universe `u`), with `(ℱₙ)` the completion of `𝒪_U`. The
mathematics is recorded in the module docstring of that file. The ring `A''/I` is not catenary,
so the corrected form of 0EJA, which assumes `A/I` catenary, is not contradicted.

## Main results

* `Stacks.NonCatenaryExample.not_stacks0EJA` — the negation of the published statement.

## References

* [Stacks Project, Tag 0EJA](https://stacks.math.columbia.edu/tag/0EJA)
-/
<<<<< END Final.lean, module docstring >>>>>

<<<<< BEGIN Final.lean, declaration docstring >>>>>
/-- **Stacks 0EJA is false as published.** There is an algebraization situation (Situation 0EHC)
with `A` Noetherian local, `𝔞 = 𝔪`, `cd(A, I) = 1`, and an object `(ℱₙ)` of `Coh(U, I𝒪_U)` such
that `depth((ℱ_y^∧)_𝔭) + dim(𝒪_{X,y}^∧/𝔭) > 2` for every `y ∈ U ∩ Y` with `dim({y}‾) = 1` and every
`𝔭 ∉ V(I𝒪_{X,y}^∧)`, but `(ℱₙ)` does not satisfy the `(2, 3)`-inequalities. -/
<<<<< END Final.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0EJA | undecided | missing-hypothesis | unclear | The packet lacks the definition of the (2,3)-inequalities, the text of 0EIY(5), and the non-catenary counterexample.

**0EJA.** A plausible mechanism is that the inequalities use δ^Y_Z(y), which agrees with dim({y}‾) when A/I is catenary; this is from memory and unverified. If 𝒪^∧_{X,y′} means the m-adic completion, hypothesis (4) holds automatically, since complete local rings are excellent. I therefore cannot judge the shape of the correction. The library itself leaves open whether (4) is needed.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0EJA | undecided | missing-hypothesis | unclear | The excerpts name a counterexample but omit the depth and dimension computations that would refute sufficiency.

**0EJA.** The section opening supplies no dualizing-complex hypothesis. Noncatenarity of \(A''/I\) explains why a cited lemma cannot be applied. A counterexample also needs every dimension-one test to pass while a \((2,3)\)-inequality fails. Neither calculation is pasted. The added assumptions match the reported proof inputs, but the excerpts leave open whether (4) is needed alongside (3).
<<<<< END Reader B >>>>>
