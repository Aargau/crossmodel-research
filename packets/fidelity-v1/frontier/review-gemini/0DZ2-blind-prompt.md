# A claimed error in the Stacks Project: try to defeat the claim

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Below is one tag. You get the Stacks statement as printed, the opening of its section
(standing assumptions usually live there), and an excerpt of what the library's documentation
says. The excerpt is cut from longer text.

Your job is to attack the library's claim, not to agree with it. Things to try: does a
definition or a standing convention of the Stacks Project already exclude the claimed
counterexample? Is the counterexample really an instance of the hypotheses? Does the printed
sentence, read as a mathematician would read it, assert what the library says it asserts? Is
the library's correction the natural one, or a weaker theorem than the source intended? Do the
mathematics yourself where you can; do not fill a gap from memory without saying so.

## Answer format

Start with one line, exactly in this form:

    TAG | VERDICT | KIND | one sentence

VERDICT is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it cannot be decided from what is pasted; say what is missing;
- `not-a-claim`: the excerpt does not actually say the source is wrong about this tag.

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

After that line, give your reasons in at most 600 words: the decisive point, the mathematics
you did yourself, and what you could not check. Do not forecast and do not propose procedure.

## Tag 0DZ2 (examples-defos-lemma-lift-equivalence-module)

<<<<< BEGIN Stacks text as printed, tag 0DZ2 >>>>>
\begin{lemma}
\label{lemma-lift-equivalence-module}
Consider a commutative diagram of Noetherian rings
$$
\xymatrix{
A' \ar[d] \ar[r] &
P' \ar[d] \ar[r] &
Q' \ar[d] \\
A \ar[r] &
P \ar[r] &
Q
}
$$
with cartesian squares, with flat horizontal arrows, and with
surjective vertical arrows whose kernels are nilpotent.
Let $J' \subset P'$ be an ideal such that $P'/J' = Q'/J'Q'$.
Let $M$ be an $A$-flat $P$-module.
Assume for all $g \in J'$ there exists an $A'$-flat $(P')_g$-module
lifting $M_g$. Then the following are equivalent
\begin{enumerate}
\item $M$ has an $A'$-flat lift to a $P'$-module, and
\item $M \otimes_P Q$ has an $A'$-flat lift to a $Q'$-module.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DZ2 >>>>>

<<<<< BEGIN opening of the section that contains tag 0DZ2 >>>>>
\section{Deformations of completions}
\label{section-compare}

\noindent
In this section we compare the deformation problem posed
by an algebra and its completion.
We first discuss ``liftability''.
<<<<< END opening of the section that contains tag 0DZ2 >>>>>

<<<<< BEGIN library documentation on tag 0DZ2, from FlatModuleLiftBaseChangeAbstract.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0DZ2, corrected (Stacks erratum).** Let `A' → P' → Q'` lie over `A → P → Q`, with `A' → A`, `P' → P`, `Q' → Q` surjective, `ker(P' → P) = I·P'` and `ker(Q' → Q) = I·Q'` for `I = ker(A' → A)` (the two squares are cocartesian), `A' → P'`, `P' → Q'`, `P → Q` flat and `P` Noetherian. Let `J' ⊂ P'` be an ideal with `P'/J' = Q'/J'Q'`, let `M` be a `P`-module, finite over `P` and flat over `A`, and let `N ≅ Q ⊗_P M`. If `M_g` has an `A'`-flat lift to `(P')_g` for every `g ∈ J'` and `I² = 0`, then `M` has an `A'`-flat lift to a `P'`-module if and only if `N` has an `A'`-flat lift to a `Q'`-module. Stacks 0DZ2 as printed asks `I` to be nilpotent and does not ask `M` to be finite, and in that form the implication (2) ⇒ (1) is false: `Deformation.Examples.ArtinSchreier.not_flatModuleLiftBaseChangeStatementFaithful` is a counterexample with `I³ = 0`, `I² ≠ 0` and `M` cyclic, satisfying every hypothesis of the source. The two hypotheses added here are the correction recorded in `errata.md`: `I² = 0` is sharp by that counterexample, and finiteness of `M` is what the source's own proof uses ("here we use that `P` is Noetherian and `M` finite", at Stacks 0A6A). The implication (1) ⇒ (2) holds at the source's hypotheses with no addition, as `Deformation.HasFlatModuleLift.baseChange`. The proof is the source's proof with its induction step removed: it transports to this shape the form proved in `StacksFrontier.Deformation.FlatModuleLiftLocalization`, which allows `I` to be nilpotent provided the thickening `P' → P` is square-zero. -/
<<<<< END library documentation on tag 0DZ2, from FlatModuleLiftBaseChangeAbstract.lean, declaration docstring (excerpt) >>>>>
