# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 07SR, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the standing conventions of the Stacks Project on the size of rings and schemes already exclude the library's oversized tower of fields, so that the bound the library adds on the index set is an artifact of its fixed-size site and not an error in the source.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 07SR, and what the library proves instead. Say whether the documentation
makes this claim about 07SR itself or about a neighbouring tag.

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

    07SR | VERDICT | KIND | CORRECTION | one sentence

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

# 2. The printed proof of 07SR

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Choose a finite affine open covering $X = \bigcup W_j$.
By Lemma \ref{lemma-descend-opens}
we can find an $i \in I$ and open subspaces $W_{j, i} \subset X_i$
whose base change to $X$ is $W_j \to X$. By
Lemma \ref{lemma-limit-is-affine} we may assume that
each $W_{j, i}$ is an affine scheme. This means that $X_i$
is a scheme (see for example
Properties of Spaces, Section \ref{spaces-properties-section-schematic}).
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 084R (spaces-limits-situation-descent) >>>>>
\begin{situation}
\label{situation-descent}
Let $S$ be a scheme. Let $X = \lim_{i \in I} X_i$ be the limit of a directed
inverse system of algebraic spaces over $S$ with affine transition morphisms
(Lemma \ref{lemma-directed-inverse-system-has-limit}).
We assume that $X_i$ is quasi-compact and quasi-separated for all $i \in I$.
We also choose an element $0 \in I$.
\end{situation}
<<<<< END Stacks text as printed, tag 084R >>>>>

<<<<< BEGIN Stacks text as printed, tag 0827 (spaces-limits-lemma-descend-opens) >>>>>
\begin{lemma}
\label{lemma-descend-opens}
Notation and assumptions as in Situation \ref{situation-descent}.
For any quasi-compact open subspace $U \subset X$ there exists an $i$
and a quasi-compact open $U_i \subset X_i$ whose inverse image in $X$ is $U$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0827 >>>>>

<<<<< BEGIN Stacks text as printed, tag 07SQ (spaces-limits-lemma-limit-is-affine) >>>>>
\begin{lemma}
\label{lemma-limit-is-affine}
Notation and assumptions as in Situation \ref{situation-descent}.
If $X$ is affine, then there exists an $i$ such that $X_i$ is affine.
\end{lemma}
<<<<< END Stacks text as printed, tag 07SQ >>>>>

<<<<< BEGIN Stacks text as printed, spaces-limits.tex from section-conventions >>>>>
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











<<<<< END Stacks text as printed, spaces-limits.tex from section-conventions >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN SchemeStage.lean, module docstring >>>>>
/-!
# A stage of a limit of algebraic spaces is a scheme as soon as the limit is

In the standing situation of Stacks 084R — a directed inverse system of quasi-compact and
quasi-separated algebraic spaces over `S` with affine transition morphisms, together with a
chosen limit — if the limit `X` is a scheme then some stage `X_i` is a scheme. This is
**Stacks 07SR**.

## Main results

* `AlgebraicGeometry.Space.exists_isAffineSpace_preimage_of_isAffineSpace_preimage_limit`:
  if the inverse image in the limit of a quasi-compact open subspace `V` of a stage `i₀` is
  affine, then its inverse image in some later stage is already affine. This is Stacks 07SQ
  applied to the system of inverse images of `V`.
* `AlgebraicGeometry.Space.DescentSituation.exists_isRepresentable_system_obj`:
  **Stacks 07SR**.

## Implementation notes

The index set is assumed to have cardinality below the cofinality of the site's size cutoff. In
`AlgebraicGeometry.Space.DescentSituation.exists_isRepresentable_system_obj` it may live in any
universe, and the bound is stated after lifting both cardinals.

## References

* [Stacks Project, Tag 07SQ](https://stacks.math.columbia.edu/tag/07SQ)
* [Stacks Project, Tag 07SR](https://stacks.math.columbia.edu/tag/07SR)
* [Stacks Project, Tag 084R](https://stacks.math.columbia.edu/tag/084R)
-/
<<<<< END SchemeStage.lean, module docstring >>>>>

<<<<< BEGIN SchemeStage.lean, declaration docstring >>>>>
/-- **Stacks 07SR.** In the situation of Stacks 084R — a directed inverse system of quasi-compact
and quasi-separated algebraic spaces over `S` with affine transition morphisms, together with a
chosen limit `X` — if `X` is a scheme then there is a stage `X_i` which is a scheme. Here the index
set lies in the universe of the site and its cardinality is below the cofinality of the site's size
cutoff. -/
<<<<< END SchemeStage.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
07SR | fails | missing-hypothesis | weaker | The counterexample exists only in the library's size model; the Stacks convention the library itself invokes (Section 70.2) already excludes a system whose limit ring is too large for the big site.

**07SR.** Inside a cardinal-cutoff site the counterexample is genuine. No nonempty small scheme maps to Spec of the oversized colimit field, so the sheaf limit is empty. In the source, the convention (from memory: "all rings considered have Spec in the big site") forbids this system. The library's bound on |I| is sufficient but stronger than that convention. It excludes, for example, constant systems on huge directed sets, where the statement is trivial.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
07SR | fails | reading | natural | The proposed tower exceeds the index-size bound that the library itself attributes to the Stacks convention.

**07SR.** A tower of fields with sizes cofinal in the cutoff can exhaust a fixed site's test objects. The library explicitly calls its index bound the translation of Section 70.2 into that model. Using a tower outside that bound to allege a source error drops the reported convention. Its precise wording and the referenced Situation are absent from the packet.
<<<<< END Reader B >>>>>
