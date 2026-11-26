# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 053V, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Reader B could not decide because the lemma that the remark builds on (tag 053U) was not pasted. It is pasted now. Read with that lemma, does the remark assert what the library says it asserts, and is the same-fibre case a counterexample to it?

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 053V, and what the library proves instead. Say whether the documentation
makes this claim about 053V itself or about a neighbouring tag.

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

    053V | VERDICT | KIND | one sentence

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

## Tag 053V (more-morphisms-remark-full-specialization-sequence)

<<<<< BEGIN Stacks text as printed, tag 053V >>>>>
\begin{remark}
\label{remark-full-specialization-sequence}
The proof of
Lemma \ref{lemma-closed-point-nearby-fibre}
actually shows that there exists a sequence of specializations
$$
x \leadsto x_1 \leadsto x_2 \leadsto \ldots \leadsto x_d \leadsto x'
$$
where all $x_i$ are in the fibre $X_s$, each specialization is
immediate, and $x_d$ is a closed point of $X_s$. The integer
$d = \text{trdeg}_{\kappa(s)}(\kappa(x)) = \dim(\overline{\{x\}})$
where the closure is taken in $X_s$. Moreover, the points
$x_i$ can be chosen to avoid any closed subset of $X_s$ which
does not contain the point $x$.
\end{remark}
<<<<< END Stacks text as printed, tag 053V >>>>>

<<<<< BEGIN opening of the section that contains tag 053V >>>>>
\section{Closed points in fibres}
\label{section-closed-points-fibres}

\noindent
Some of the material in this section is taken from the preprint
\cite{Osserman-Payne}.
<<<<< END opening of the section that contains tag 053V >>>>>

<<<<< BEGIN library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>
/-! # The chain inside a fibre reaches a prescribed fibrewise closed specialization Let `f : X ⟶ S` be locally of finite type, let `x ⤳ x'` be a specialization in `X` with `x'` closed in its own fibre, and set `s = f x`. Writing `d = trdeg_{κ(s)}(κ(x))`, there is a chain `x = x₀ ⤳ x₁ ⤳ ⋯ ⤳ x_d ⤳ x'` whose first `d` steps are *immediate* specializations inside the fibre `X_s`, whose last term `x_d` is a closed point of `X_s`, and which avoids any prescribed closed subset of `X_s` not containing `x`. What is new here is the final link `x_d ⤳ x'` to the prescribed point of Stacks 053U. All of that together is false in exactly one configuration, a nontrivial specialization inside a single fibre, where `x'` is itself a closed point of `X_s` and the closed set to be avoided may be taken to be `{x'}`. So the remark is stated here at the hypotheses of the tag and no others, as an equivalence — `AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber_iff`: every assertion of the remark holds if and only if `x = x'` or `f x ≠ f x'`. Its reverse implication is the content of the remark, its forward implication the refutation of the printed statement, and both are proved here. The defect is inherited from Stacks 053U, which `AlgebraicGeometry.closure_closedPoints_between_fiber_eq_iff` states with the same range of validity. The two identities `d = dim(closure of x in X_s)` and `d = trdeg_{κ(s)}(κ(x))` are `AlgebraicGeometry.natTrdegFiber_eq_topologicalKrullDim_closure` and `AlgebraicGeometry.natTrdegFiber_eq_toNat_trdeg_residueField` in `StacksFrontier.AlgebraicGeometry.Morphisms.Fibres.SpecializationChainInFibre`, which also has the chain without the final link. The final link is what needed Stacks 053U, and it is what the proof supplies here. The density conclusion of Stacks 053U, `AlgebraicGeometry.closure_closedPoints_between_fiber_eq` in `StacksFrontier.AlgebraicGeometry.Morphisms.Fibres.ClosedPointsBetweenInFibres`, says that the points of `X_s` closed in `X_s` and lying between `x` and `x'` are dense in the closure of `x` in `X_s`. Applied to the open complement of the closed set to be avoided — which contains `x`, hence meets that closure — it produces one such point `y` outside that set. It remains to walk from `x` down to `y` specifically, rather than to some closed point, and that is possible because the residue-field transcendence degree is a dimension function on a scheme locally of finite type over a field: it drops by exactly one along an immediate specialization, so from `x ⤳ y` with `y` of degree zero one extracts a chain of exactly `d` immediate steps ending at `y`. As in `SpecializationChainInFibre`, the avoidance clause is obtained by running the whole argument inside the open subscheme complementary to the prescribed closed set; residue fields, hence transcendence degrees, are un
<<<<< END library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>
/-- **Stacks 053V.** Let `f : X ⟶ S` be locally of finite type, let `x ⤳ x'` with `x'` closed in its own fibre and `x = x'` or `f x ≠ f x'`, and let `W` be a closed subset of the fibre `X_{f x}` not containing `x`. Then there is a chain `x = c 0 ⤳ c 1 ⤳ ⋯ ⤳ c d` of `d = natTrdegFiber f x` immediate specializations inside `X_{f x}`, avoiding `W`, whose last term is a closed point of `X_{f x}` which specializes to `x'`. **This is every assertion of Stacks 053V at once**, and the hypothesis `x = x'` or `f x ≠ f x'` cannot be dropped, because the remark as printed is false without it. Suppose `f x = f x'` and `x ≠ x'`, and take `W = {x'}`: it is closed in `X_{f x}` because `x'` is closed in its own fibre, which is `X_{f x}`, and it does not contain `x`. The conclusion would give a closed point `x_d` of `X_{f x}` with `x_d ⤳ x'` and `x_d ∉ W`; but `x'` lies in `X_{f x}` and `{x_d}` is closed there, so `x_d ⤳ x'` forces `x' = x_d`, contradicting `x_d ∉ W`. The generic point of `A¹` over a field, specializing to a closed point, is such a configuration. Because that refutation is available, the remark is registered at the hypotheses of the tag instead, as the equivalence `AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber_iff`, of which this theorem is the reverse implication. -/
<<<<< END library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>
/-- **Stacks 053U as printed implies that every point of every fibre of every morphism locally of finite type is closed in that fibre.** The fibre `X_s` is a Jacobson space, so some point `x'` of it is closed there and `x ⤳ x'` (`AlgebraicGeometry.closure_closedPoints_specializing_fiber_eq`, the tag with the condition `x₁ ⤳ x'` dropped, which is true). That `x'` lies in the *same* fibre as `x`, and for such a pair the conclusion of the tag forces `x` to be closed in its fibre (`AlgebraicGeometry.isClosed_asFiber_of_closure_closedPoints_between_fiber_eq`). The consequence is absurd — it says every morphism locally of finite type has discrete fibres, so for instance that no variety of positive dimension exists — which is why Stacks 053U is recorded here as a suspected erratum rather than as an unproved tag. The hypothesis `x = x'` or `f x ≠ f x'` carried by `AlgebraicGeometry.closure_closedPoints_between_fiber_eq` is exactly what blocks this argument, `x'` there being in another fibre. -/
<<<<< END library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>
/-! ### Stacks 053U as printed -/
<<<<< END library documentation on tag 053V, from SpecializationChainToClosedSpecialization.lean, module docstring (excerpt) >>>>>

# 2. The printed proof of 053V

The source prints no proof environment directly after this remark.

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 053U (more-morphisms-lemma-closed-point-nearby-fibre) >>>>>
\begin{lemma}
\label{lemma-closed-point-nearby-fibre}
Let $f : X \to S$ be a morphism of schemes.
Let $x \leadsto x'$ be a specialization of points in $X$.
Set $s = f(x)$ and $s' = f(x')$.
Assume
\begin{enumerate}
\item $x'$ is a closed point of $X_{s'}$, and
\item $f$ is locally of finite type.
\end{enumerate}
Then the set
$$
\{x_1 \in X
\text{ such that }
f(x_1) = s
\text{ and }
x_1\text{ is closed in }X_s
\text{ and }
x \leadsto x_1 \leadsto x'
\}
$$
is dense in the closure of $x$ in $X_s$.
\end{lemma}
<<<<< END Stacks text as printed, tag 053U >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN SpecializationChainToClosedSpecialization.lean, module docstring >>>>>
/-!
# The chain inside a fibre reaches a prescribed fibrewise closed specialization

Let `f : X ⟶ S` be locally of finite type, let `x ⤳ x'` be a specialization in `X` with `x'`
closed in its own fibre, and set `s = f x`. Writing `d = trdeg_{κ(s)}(κ(x))`, there is a chain

`x = x₀ ⤳ x₁ ⤳ ⋯ ⤳ x_d ⤳ x'`

whose first `d` steps are *immediate* specializations inside the fibre `X_s`, whose last term
`x_d` is a closed point of `X_s`, and which avoids any prescribed closed subset of `X_s` not
containing `x`. What is new here is the final link `x_d ⤳ x'` to the prescribed point of
Stacks 053U.

All of that together is false in exactly one configuration, a nontrivial specialization inside
a single fibre, where `x'` is itself a closed point of `X_s` and the closed set to be avoided may
be taken to be `{x'}`. So the remark is stated here at the hypotheses of the tag and no others,
as an equivalence —
`AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber_iff`: every assertion
of the remark holds if and only if `x = x'` or `f x ≠ f x'`. Its reverse implication is the
content of the remark, its forward implication the refutation of the printed statement, and both
are proved here. The defect is inherited from Stacks 053U, which
`AlgebraicGeometry.closure_closedPoints_between_fiber_eq_iff` states with the same range of
validity.

The two identities `d = dim(closure of x in X_s)` and
`d = trdeg_{κ(s)}(κ(x))` are
`AlgebraicGeometry.natTrdegFiber_eq_topologicalKrullDim_closure` and
`AlgebraicGeometry.natTrdegFiber_eq_toNat_trdeg_residueField` in
`StacksFrontier.AlgebraicGeometry.Morphisms.Fibres.SpecializationChainInFibre`, which also has the
chain without the final link.

The final link is what needed Stacks 053U, and it is what the proof supplies here. The density
conclusion of Stacks 053U, `AlgebraicGeometry.closure_closedPoints_between_fiber_eq` in
`StacksFrontier.AlgebraicGeometry.Morphisms.Fibres.ClosedPointsBetweenInFibres`, says that the
points of `X_s` closed
in `X_s` and lying between `x` and `x'` are dense in the closure of `x` in `X_s`. Applied to the
open complement of the closed set to be avoided — which contains `x`, hence meets that closure —
it produces one such point `y` outside that set. It remains to walk from `x` down to `y`
specifically, rather than to some closed point, and that is possible because the residue-field
transcendence degree is a dimension function on a scheme locally of finite type over a field: it
drops by exactly one along an immediate specialization, so from `x ⤳ y` with `y` of degree zero
one extracts a chain of exactly `d` immediate steps ending at `y`.

As in `SpecializationChainInFibre`, the avoidance clause is obtained by running the whole
argument inside the open subscheme complementary to the prescribed closed set; residue fields,
hence transcendence degrees, are unchanged by an open immersion, so the length of the chain and
the closedness of its last term remain assertions about `X_s`.

## Main results

* `AlgebraicGeometry.exists_chain_isImmediateSpecialization_eq_of_natTrdegResidueField_eq_zero`:
  on a scheme locally of finite type over a field, a specialization `x ⤳ y` whose target has
  residue-field transcendence degree zero is realized by a chain of exactly
  `trdeg_k κ(x)` immediate specializations **ending at `y`**.
* `AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber`: **every
  assertion of Stacks 053V at once** — the chain, its last term closed in the fibre, the final
  link `x_d ⤳ x'` and the avoidance clause — when `x = x'` or `f x ≠ f x'`. This is the reverse
  implication of the equivalence below.
* `AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber_iff`:
  **Stacks 053V at the hypotheses of the tag and no others** — every assertion of the remark,
  for every closed subset of `X_s` missing `x`, holds if and only if `x = x'` or `f x ≠ f x'`.
  This is what carries the tag for the remark as a whole; the forward implication refutes the
  printed statement, by taking `{x'}` as the set to avoid when `x'` lies in the fibre of `x`.
* `AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber_of_isClosed`:
  **Stacks 053V without its avoidance clause**, unconditionally.
* `AlgebraicGeometry.Stacks053UAsPrinted`, and
  `AlgebraicGeometry.isClosed_asFiber_of_stacks053UAsPrinted`: Stacks 053U with nothing added,
  and the proof that it forces **every** point of **every** fibre of **every** morphism locally
  of finite type to be closed in that fibre.
* `AlgebraicGeometry.not_stacks053UAsPrinted`: consequently one point not closed in its own
  fibre refutes Stacks 053U as printed.

## On the range of validity of Stacks 053U, and the suspected erratum

The condition `x = x'` or `f x ≠ f x'` is exactly the range of validity of Stacks 053U, and it
is exactly the range of validity of this remark too, for a second reason: when `x'` lies in the
fibre of `x` and is closed there, the last term of the chain is forced to be `x'` itself, so
`x'` would have to avoid the prescribed closed set, which is assumed only to miss `x`. When
`f x ≠ f x'` the point `x'` is not in `X_s` at all and no such clash can arise. Neither tag is
registered on the statement as printed; both are registered on the equivalence that states the
conclusion together with the condition.

That the tag as printed is not merely unproved but false is recorded here rather than asserted
in an attribute: `AlgebraicGeometry.isClosed_asFiber_of_stacks053UAsPrinted` derives from it
that every morphism locally of finite type has discrete fibres, so that
`AlgebraicGeometry.not_stacks053UAsPrinted` needs only a single morphism locally of finite type
with a point not closed in its own fibre — any variety of positive dimension over a field — to
refute it. Supplying that witness in Lean is the one step left; the intended one is the fibre of
`Algebra.PointAndAffineLine`, which
`Algebra.PointAndAffineLine.one_le_topologicalKrullDim_fibreLine` shows has dimension at least
one, and a sober space of positive dimension has a point that is not closed. Neither this file
nor `StacksFrontier.AlgebraicGeometry.Morphisms.Fibres.ClosedPointsInFibresGeneral` registers
anything under 053U: the registration is on
`AlgebraicGeometry.closure_closedPoints_between_fiber_eq_iff` in
`StacksFrontier.AlgebraicGeometry.Morphisms.Fibres.ClosedPointsBetweenInFibres`, which states the
tag's conclusion together with its exact range of validity and so records the overreach of the
statement as printed rather than the statement as printed.

## References

* [Stacks Project, Tag 053V](https://stacks.math.columbia.edu/tag/053V)
* [Stacks Project, Tag 053U](https://stacks.math.columbia.edu/tag/053U)
* [Stacks Project, Tag 0A21](https://stacks.math.columbia.edu/tag/0A21)
-/
<<<<< END SpecializationChainToClosedSpecialization.lean, module docstring >>>>>

<<<<< BEGIN SpecializationChainToClosedSpecialization.lean, declaration docstring >>>>>
/-- **Stacks 053V.** Let `f : X ⟶ S` be locally of finite type, let `x ⤳ x'` with `x'` closed in
its own fibre and `x = x'` or `f x ≠ f x'`, and let `W` be a closed subset of the fibre `X_{f x}`
not containing `x`. Then there is a chain

`x = c 0 ⤳ c 1 ⤳ ⋯ ⤳ c d`

of `d = natTrdegFiber f x` immediate specializations inside `X_{f x}`, avoiding `W`, whose last
term is a closed point of `X_{f x}` which specializes to `x'`.

**This is every assertion of Stacks 053V at once**, and the hypothesis `x = x'` or
`f x ≠ f x'` cannot be dropped, because the remark as printed is false without it. Suppose
`f x = f x'` and `x ≠ x'`, and take `W = {x'}`: it is closed in `X_{f x}` because `x'` is closed
in its own fibre, which is `X_{f x}`, and it does not contain `x`. The conclusion would give a
closed point `x_d` of `X_{f x}` with `x_d ⤳ x'` and `x_d ∉ W`; but `x'` lies in `X_{f x}` and
`{x_d}` is closed there, so `x_d ⤳ x'` forces `x' = x_d`, contradicting `x_d ∉ W`. The generic
point of `A¹` over a field, specializing to a closed point, is such a configuration.

Because that refutation is available, the remark is registered at the hypotheses of the tag
instead, as the equivalence
`AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber_iff`, of which this
theorem is the reverse implication. -/
<<<<< END SpecializationChainToClosedSpecialization.lean, declaration docstring >>>>>

<<<<< BEGIN SpecializationChainToClosedSpecialization.lean, declaration docstring >>>>>
/-- **Stacks 053V without its avoidance clause**, and with no hypothesis added to the tag. For
`f` locally of finite type and `x ⤳ x'` with `x'` closed in its own fibre there is a chain

`x = c 0 ⤳ c 1 ⤳ ⋯ ⤳ c d`

of `d = natTrdegFiber f x` immediate specializations inside `X_{f x}` whose last term is a closed
point of `X_{f x}` specializing to `x'`.

This needs no non-degeneracy hypothesis because the point to walk down to can be produced without
Stacks 053U when `x'` already lies in the fibre of `x`: it is then `x'` itself. It is the
avoidance clause that fails in that case, which is why the remark as a whole is registered on
the equivalence
`AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber_iff` above. -/
<<<<< END SpecializationChainToClosedSpecialization.lean, declaration docstring >>>>>

<<<<< BEGIN SpecializationChainToClosedSpecialization.lean, declaration docstring >>>>>
/-- **Stacks 053V, under the hypotheses of the tag and no others.** Let `f : X ⟶ S` be locally
of finite type, let `x ⤳ x'` be a specialization in `X` with `x'` closed in its own fibre
`X_{f x'}`, and write `d = natTrdegFiber f x`. Then the remark holds — for *every* closed subset
`W` of the fibre `X_{f x}` not containing `x` there is a chain

`x = c 0 ⤳ c 1 ⤳ ⋯ ⤳ c d ⤳ x'`

whose first `d` steps are immediate specializations inside `X_{f x}`, which avoids `W`, and whose
last term `c d` is a closed point of `X_{f x}` — if and only if `x = x'` or `f x ≠ f x'`.

The reverse implication is the assertion of the remark and carries its mathematical content: it
is `AlgebraicGeometry.exists_chain_isImmediateSpecialization_specializes_fiber`, which runs the
argument of the source.

The forward implication settles the one remaining situation, a nontrivial specialization inside
one fibre, where the remark fails. If `f x = f x'` then `x'` is a point `z` of `X_{f x}`, closed
there, so `{z}` is a closed subset of `X_{f x}`; were `x ≠ x'` it would not contain `x`, hence
would be a legitimate set to avoid, and the chain avoiding it would end in a point of `X_{f x}`,
closed there, specializing to `x'` and different from `z`. But a point of a fibre closed in that
fibre is the only point of the fibre it specializes to
(`AlgebraicGeometry.eq_of_fiberι_specializes_of_isClosed`), so that last term is `z` after all.
For `X = 𝔸¹` over a field, `x` its generic point and `x'` a closed point, every hypothesis of
the remark holds and its conclusion is therefore false. This is the gap inherited from
Stacks 053U, whose density conclusion supplies the point to walk down to and which is stated
with the same range of validity in
`AlgebraicGeometry.closure_closedPoints_between_fiber_eq_iff`; the source's own proof draws the
same line, at the prime-avoidance step (see the module docstring).

The closed set to be avoided is quantified inside the existence statement because that is where
the source puts it: the points `x_i` can be chosen to avoid *any* closed subset of `X_s` not
containing `x`. Fixing a single `W` instead would make the equivalence false, `W = ∅` being
avoided by a chain in every configuration. -/
<<<<< END SpecializationChainToClosedSpecialization.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
053V | stands | edge-case | For x ≠ x' in the same fibre, a closed point x_d of X_s specializing to x' must equal x', so the closed set {x'} cannot be avoided.

**053V.** {x_d} is closed in X_s and x' ∈ X_s, so x_d ⤳ x' gives x_d = x'. The generic point of A¹_k is an instance. Without the avoidance clause the same-fibre case holds. The hypotheses of 053U are not pasted; from memory they are "x' closed in its fibre, f locally of finite type", with no s ≠ s'. I did not verify the positive direction.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
053V | undecided | missing-hypothesis | The same-fibre objection depends on the hypotheses inherited from 053U, whose statement is missing.

**053V.** For the generic point of \(\mathbf A^1_k\) and a closed \(x'\) in that fibre, closedness forces \(x_d=x'\), defeating avoidance of \(\{x'\}\). An inherited requirement of distinct base points would exclude this example. Also, “each specialization” includes the final arrow on its face. For an identity morphism, \(d=0\), and distinct base points alone do not make that arrow immediate.
<<<<< END Reader B >>>>>
