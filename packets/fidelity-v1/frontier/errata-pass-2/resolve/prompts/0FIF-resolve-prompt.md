# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0FIF, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the printed formula ch^H(alpha) = gamma(ch(alpha)) has a definite meaning in the source (through ch(alpha) cap [X] and the passage to rational coefficients that the printed proof uses), so that the library's restatement corrects nothing, or whether the printed statement is ill-formed.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0FIF, and what the library proves instead. Say whether the documentation
makes this claim about 0FIF itself or about a neighbouring tag.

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

    0FIF | VERDICT | KIND | CORRECTION | one sentence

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

## Tag 0FIF (weil-lemma-cycle-classes)

<<<<< BEGIN Stacks text as printed, tag 0FIF >>>>>
\begin{lemma}
\label{lemma-cycle-classes}
Assume given (D0), (D1), and (D2') satisfying axioms (A1), (A2), (A3), and (A4).
There is a unique rule which assigns to every smooth projective $X$ over $k$
a graded ring homomorphism
$$
\gamma : \CH^*(X) \longrightarrow \bigoplus\nolimits_{i \geq 0} H^{2i}(X)(i)
$$
compatible with pullbacks such that $ch^H(\alpha) = \gamma(ch(\alpha))$
for $\alpha$ in $K_0(\textit{Vect}(X))$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FIF >>>>>

<<<<< BEGIN opening of the section that contains tag 0FIF >>>>>
\section{Weil cohomology theories, III}
\label{section-c1}

\noindent
Let $k$ be a field. Let $F$ be a field of characteristic zero.
Suppose we are given the following data
\begin{enumerate}
\item[(D0)] A $1$-dimensional $F$-vector space $F(1)$.
\item[(D1)] A contravariant functor $H^*(-)$ from the category of smooth
projective schemes over $k$ to the category of graded commutative
$F$-algebras.
\item[(D2')] For every smooth projective scheme $X$ over $k$ a homomorphism
$c_1^H : \Pic(X) \to H^2(X)(1)$ of abelian groups.
\end{enumerate}
We will use the terminology, notation, and conventions regarding
(D0) and (D1) as discussed in Section \ref{section-axioms}.
Given a smooth projective scheme $X$ over $k$ and an invertible
$\mathcal{O}_X$-module $\mathcal{L}$ the cohomology class
$c_1^H(\mathcal{L}) \in H^2(X)(1)$ of (D2')
is sometimes called the {\it first Chern class of $\mathcal{L}$
in cohomology}.

\medskip\noindent
Here is the list of axioms.
\begin{enumerate}
\item[(A1)] $H^*$ is compatible with finite coproducts
\item[(A2)] $c_1^H$ is compatible with pullbacks
\item[(A3)] Let $X$ be a smooth projective scheme over $k$.
Let $\mathcal{E}$ be a locally free $\mathcal{O}_X$-module of rank $r \geq 1$.
Consider the morphism $p : P = \mathbf{P}(\mathcal{E}) \to X$.
Then the map
$$
\bigoplus\nolimits_{i = 0, \ldots, r - 1} H^*(X)(-i)
\longrightarrow H^*(P),\quad
(a_0, \ldots, a_{r - 1}) \longmapsto
\sum c_1^H(\mathcal{O}_P(1))^i \cup p^*(a_i)
$$
is an isomorphism of $F$-vector spaces.
\item[(A4)] Let $i : Y \to X$ be the inclusion of an effective
Cartier divisor over $k$ with both $X$ and $Y$ smooth and projective
over $k$. For $a \in H^*(X)$ with
$i^*a = 0$ we have $a \cup c_1^H(\mathcal{O}_X(Y)) = 0$.
\item[(A5)] $H^*$ is compatible with finite products
\item[(A6)] Let $X$ be a nonempty smooth, projective scheme over $k$
equidimensional of dimension $d$. Then there exists an
$F$-linear map $\lambda : H^{2d}(X)(d) \to F$ such that
$(\text{id} \otimes \lambda) \gamma([
<<<<< END opening of the section that contains tag 0FIF >>>>>

<<<<< BEGIN library documentation on tag 0FIF, from CycleClassMap.lean, comment on the tag attribute (excerpt) >>>>>
uniqueness: the defining equation `γ(ch(α) ∩ [X]) = ch^H(α)` alone determines the rule, the Chern character isomorphism of Tags 0FEY and 0FEM being surjective. As in the existence half the equation is the corrected form of the source's `ch^H(α) = γ(ch(α))` and `γ` is taken on `CH^*(X) ⊗ ℚ`
<<<<< END library documentation on tag 0FIF, from CycleClassMap.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FIF, from ChernClassCycleClassMap.lean, module docstring (excerpt) >>>>>
rule assigning to every smooth projective `X` over `k` a graded ring homomorphism `γ : CH^*(X) ⟶ ⨁_{i ≥ 0} H^{2i}(X)(i)` compatible with pullbacks such that `ch^H(α) = γ(ch(α))` for `α ∈ K₀(Vect(X))`, `ch^H` being the cohomological Chern character of Tag 0FIE. ## The objects Everything is the actual object of the source. * The data and axioms are `Stacks.WeilCohomology.FirstChernClassData` and its four axioms `CoproductAxiom` (A1), `PullbackAxiom` (A2), `ProjectiveBundleAxiom` (A3), `DivisorAxiom` (A4). * `ch^H` is any rule with the properties of Tag 0FIE (`Stacks.WeilCohomology.FirstChernClassData.IsCohomologicalChernCharacter`); Tag 0FIE says there is exactly one. * `CH^*(X) ⊗ 𝐐` is the rational Chow group `CH_*(X) ⊗ 𝐐` of `X` over the field `k` with the intersection product of Chow Homology, Section 0FEX (`Stacks.Chow.smoothRationalChowRing`), whose codimension pieces are `Stacks.Chow.codimensionChowSubmodule`; the Chern character `α ↦ ch(α) ∩ [X]` is the ring isomorphism `Stacks.Chow.rationalChernCharacterAlgEquiv` of Tags 0FEY and 0FEM; pullback along `f : X ⟶ Y` is the Gysin map `f^!` of Chow Homology, Tag 0FF3 (`Stacks.Chow.smoothGysinRingHom`). * `⨁_{i ≥ 0} H^{2i}(X)(i)` is read inside the families `(a_n)_{n ≥ 0}`, `a_n ∈ H^*(X)(n)`, with the cup product `Stacks.WeilCohomology.FirstChernClassData.cupConv`, as in Tag 0FIE: `γ(α)` has only finitely many nonzero components because `γ` is graded and `CH^*(X)` is the direct sum of finitely many `CH^i(X)`. ## The statement as printed, and the statement proved The source writes the defining property as `ch^H(α) = γ(ch(α))`, with `γ` on `CH^*(X)`. What its proof substitutes into `γ` is the class `ch(α) ∩ [X]` of `CH^*(X) ⊗ 𝐐`, and it defines `γ` on `CH^*(X) ⊗ 𝐐`, through the isomorphism `K₀(Vect(X)) ⊗ 𝐐 ≅ CH^*(X) ⊗ 𝐐`. So `γ` is a ring homomorphism on `CH^*(X) ⊗ 𝐐` here, graded in the sense `γ(CH^i(X) ⊗ 𝐐) ⊆ H^{2i}(X)(i)`, and the defining property is `γ(ch(α) ∩ [X]) = ch^H(α)`. ## The proof The source's proof. `γ(α) = ch^H(α')` for the class `α' ∈ K₀(Vect(X)) ⊗ 𝐐` with `ch(α') ∩ [X] = α` (Tags 0FEY, 0FEM): a ring homomorphism, being a composite of two. It is compatible with pullbacks because `ch^H` is (Tag 0FIE) and Chern classes commute with Gysin maps (Chow Homology, Tag 0FF8: `f^!(ch(α') ∩ [Y]) = ch(f^*α') ∩ [X]`). It is graded: for `α ∈ CH^i(X) ⊗ 𝐐`, `ψ²(α') = 2^i α'` (Chow Homology, Section 0FEX, from Tag 0FEN), and `ch^H_n(ψ²(α')) = 2^n ch^H_n(α')` (Tag 0FIA, from Tag 0FEJ), so `ch^H_n(α') = 0` for `n ≠ i`. Uniqueness: the classes `ch(α) ∩ [X]`, `α ∈ K₀(Vect(X))`, span `CH^*(X) ⊗ 𝐐` over `𝐐` (Tag 0FEY), and an additive map into an `F`-vector space is `𝐐`-linear. ## Main definitions * `Stacks.WeilCohomology.FirstChernClassData.IsCohomologicalChernCharacter.rationalLift` — `ch^H` on `K₀(Vect(X)) ⊗ 𝐐`, in coordinates. * `Stacks.WeilCohomology.FirstChernClassData.IsCohomologicalChernCharacter.cycleClassMap` — **the cycle class map `γ`**. ## Main results * `Stacks.WeilCohomology.FirstChernClassData.existsUnique_cycleClassMap` — **Tag 0FIF.** ## References * [Stacks Project, Tag 0FIF](https://stacks.math.columbia.edu/tag/0FIF) * [Stacks Project, Tag 0FIE](https://stacks.math.columbia.edu/tag
<<<<< END library documentation on tag 0FIF, from ChernClassCycleClassMap.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0FIF, from CycleClassMap.lean, module docstring (excerpt) >>>>>
FEM), and `γ` is `ch^H` transported along its inverse. Compatibility with pullbacks is inherited from the two maps being transported, and the grading comes from the second Adams operator: a cycle class of codimension `i` corresponds to a `2^i`-eigenvector of `ψ²`, and `ch^H` of such an eigenvector lies in `H^{2i}(X)(i)` by Tag 0FIA. ## Main definitions * `Stacks.WeilCohomology.CycleClassSetup`: the inputs the source's proof consumes — the three contravariant functors `K₀(Vect(-)) ⊗ ℚ`, `CH^*(-) ⊗ ℚ` and `⨁_{i ≥ 0} H^{2i}(-)(i)` with their gradings, the cohomological Chern character of Tag 0FIE, the Chern character isomorphism of Tags 0FEY and 0FEM, and the second Adams operator of Tag 0FEJ with the two eigenvalue statements. * `Stacks.WeilCohomology.IsCycleClassRule`: the three properties of Tag 0FIF's rule — graded, compatible with pullbacks, and `γ(ch(α) ∩ [X]) = ch^H(α)`. * `Stacks.WeilCohomology.CycleClassSetup.cycleClassMap`: **the cycle class map `γ`**, the cohomological Chern character transported along the inverse of the Chern character isomorphism. ## Main results * `Stacks.WeilCohomology.CycleClassSetup.isCycleClassRule_cycleClassMap`: **the existence half of Tag 0FIF.** The transported map has the three properties. * `Stacks.WeilCohomology.eq_of_isCycleClassRule`: **the uniqueness half of Tag 0FIF.** Two rules with those properties are equal — indeed the third property alone determines the rule, since the Chern character isomorphism is surjective. ## The statement as printed, and the statement proved The source writes the defining property as `ch^H(α) = γ(ch(α))`. That does not typecheck as printed: `ch(α)` is a Chern character, and what the proof substitutes into `γ` is the cycle class `ch(α) ∩ [X]`, which lives in `CH^*(X) ⊗ ℚ` and not in `CH^*(X)`. The form proved here is the one the proof defines, `γ(ch(α) ∩ [X]) = ch^H(α)`, with `γ` taken on `CH^*(X) ⊗ ℚ`. Taking `γ` there rather than on `CH^*(X)` is the same choice: the source's rule on `CH^*(X)` is the composition of this one with `CH^*(X) → CH^*(X) ⊗ ℚ`, and the defining equation, which is an equation between classes in `CH^*(X) ⊗ ℚ`, determines the rule exactly where it is stated here. The grading clause is read the same way, `γ(CH^i(X) ⊗ ℚ) ⊆ H^{2i}(X)(i)`. ## The dictionary `𝒞` is the category of smooth projective schemes over `k`, and for an object `X`: * `K X` is `K₀(Vect(X)) ⊗ ℚ` and `kPull` is pullback of finite locally free modules; * `CH X` is `CH^*(X) ⊗ ℚ`, `chPull` is the Gysin pullback `f^!`, and `chGrade X i` is the codimension-`i` part; * `A X` is `⨁_{i ≥ 0} H^{2i}(X)(i)`, a commutative ring because its summands sit in even degrees and a `ℚ`-algebra because `F` has characteristic zero, `aPull` is `f^*`, and `aGrade X i` is `H^{2i}(X)(i)`; * `chH` is the cohomological Chern character `ch^H` of Tag 0FIE and `chH_pull` its compatibility with pullbacks, which is the other half of that tag; * `chCap` is `α ↦ ch(α) ∩ [X]`, an isomorphism by Chow Homology, Tag 0FEY, and a ring isomorphism by Chow Homology, Tag 0FEM; `chCap_pull` is Chow Homology's compatibility of Chern classes with the Gysin maps; * `adams` is the second Adams operator `ψ²` of Chow Homology, Tag 0FE
<<<<< END library documentation on tag 0FIF, from CycleClassMap.lean, module docstring (excerpt) >>>>>

# 2. The printed proof of 0FIF

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Recall that we have an isomorphism
$$
K_0(\textit{Vect}(X)) \otimes \mathbf{Q}
\longrightarrow \CH^*(X) \otimes \mathbf{Q},\quad
\alpha \longmapsto ch(\alpha) \cap [X]
$$
see Chow Homology, Lemma \ref{chow-lemma-K-tensor-Q}. It is an isomorphism
of rings by Chow Homology, Remark \ref{chow-remark-chern-character-K}.
We define $\gamma$ by the formula $\gamma(\alpha) = ch^H(\alpha')$
where $ch^H$ is as in Lemma \ref{lemma-chern-classes} and
$\alpha' \in K_0(\textit{Vect}(X))$ is such that
$ch(\alpha') \cap [X] = \alpha$ in $\CH^*(X) \otimes \mathbf{Q}$.

\medskip\noindent
The construction $\alpha \mapsto \gamma(\alpha)$ is compatible
with pullbacks because both $ch^H$ and taking Chern classes
is compatible with pullbacks, see
Lemma \ref{lemma-chern-classes} and
Chow Homology, Remark \ref{chow-remark-gysin-chern-classes}.

\medskip\noindent
We still have to see that $\gamma$ is graded.
Let $\psi^2 : K_0(\textit{Vect}(X)) \to K_0(\textit{Vect}(X))$
be the second Adams operator, see Chow Homology,
Lemma \ref{chow-lemma-second-adams-operator}.
If $\alpha \in \CH^i(X)$ and
$\alpha' \in K_0(\textit{Vect}(X)) \otimes \mathbf{Q}$
is the unique element with $ch(\alpha') \cap [X] = \alpha$,
then we have seen in
Chow Homology, Section \ref{chow-section-intersection-regular}
that $\psi^2(\alpha') = 2^i \alpha'$.
Hence we conclude that $ch^H(\alpha') \in H^{2i}(X)(i)$
by Lemma \ref{lemma-adams-and-chern} as desired.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0FIE (weil-lemma-chern-classes) >>>>>
\begin{lemma}
\label{lemma-chern-classes}
Assume given (D0), (D1), and (D2') satisfying axioms (A1), (A2), (A3), and (A4).
There is a unique rule which assigns to every smooth projective $X$ over $k$
a ring homomorphism
$$
ch^H :
K_0(\textit{Vect}(X))
\longrightarrow
\prod\nolimits_{i \geq 0} H^{2i}(X)(i)
$$
compatible with pullbacks such that
$ch^H(\mathcal{L}) = \exp(c_1^H(\mathcal{L}))$
for any invertible $\mathcal{O}_X$-module $\mathcal{L}$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FIE >>>>>

<<<<< BEGIN Stacks text as printed, tag 0FF8 (chow-remark-gysin-chern-classes) >>>>>
\begin{remark}
\label{remark-gysin-chern-classes}
Let $(S, \delta)$ be as in Situation \ref{situation-setup}.
Let $f : X \to Y$ be a local complete intersection morphism
of schemes locally of finite type over $S$. Assume the Gysin
map exists for $f$. Then
$f^! \circ c_i(\mathcal{E}) = c_i(f^*\mathcal{E}) \circ f^!$
and similarly for the Chern character, see
Lemma \ref{lemma-lci-gysin-commutes}.
If $X$ and $Y$ satisfy the equivalent conditions of
Lemma \ref{lemma-locally-equidimensional} and $Y$ is Cohen-Macaulay
(for example), then $f^![Y] = [X]$ by Lemma \ref{lemma-lci-gysin-easy}.
In this case we also get
$f^!(c_i(\mathcal{E}) \cap [Y]) = c_i(f^*\mathcal{E}) \cap [X]$
and similarly for the Chern character.
\end{remark}
<<<<< END Stacks text as printed, tag 0FF8 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0FEJ (chow-lemma-second-adams-operator) >>>>>
\begin{lemma}
\label{lemma-second-adams-operator}
Let $X$ be a scheme. There is a ring map
$$
\psi^2 :
K_0(\textit{Vect}(X))
\longrightarrow
K_0(\textit{Vect}(X))
$$
which sends $[\mathcal{L}]$ to $[\mathcal{L}^{\otimes 2}]$
when $\mathcal{L}$ is invertible and is compatible with pullbacks.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FEJ >>>>>

<<<<< BEGIN Stacks text as printed, tag 0FIA (weil-lemma-adams-and-chern) >>>>>
\begin{lemma}
\label{lemma-adams-and-chern}
In the situation above let $X \in \Ob(\mathcal{C})$.
If $\psi^2$ is as in
Chow Homology, Lemma \ref{chow-lemma-second-adams-operator}
and $c^A$ and $ch^A$ are as in
Propositions \ref{proposition-chern-class} and
\ref{proposition-chern-character}
then we have $c^A_i(\psi^2(\alpha)) = 2^i c^A_i(\alpha)$ and
$ch^A_i(\psi^2(\alpha)) = 2^i ch^A_i(\alpha)$
for all $\alpha \in K_0(\textit{Vect}(X))$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0FIA >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN ChernClassCycleClassMap.lean, module docstring >>>>>
/-!
# The cycle class map of a Weil cohomology theory, from Chern classes

Section 45.14 of the Stacks Project fixes data (D0), (D1), (D2') — a Tate line `F(1)`, a
contravariant functor `H^*` from smooth projective schemes over `k` to graded commutative
`F`-algebras, and a first Chern class `c₁^H : Pic(X) → H^2(X)(1)` — subject to axioms (A1)–(A4).
Tag 0FIF asserts that there is a unique rule assigning to every smooth projective `X` over `k` a
graded ring homomorphism

  `γ : CH^*(X) ⟶ ⨁_{i ≥ 0} H^{2i}(X)(i)`

compatible with pullbacks such that `ch^H(α) = γ(ch(α))` for `α ∈ K₀(Vect(X))`, `ch^H` being the
cohomological Chern character of Tag 0FIE.

## The objects

Everything is the actual object of the source.

* The data and axioms are `Stacks.WeilCohomology.FirstChernClassData` and its four axioms
  `CoproductAxiom` (A1), `PullbackAxiom` (A2), `ProjectiveBundleAxiom` (A3), `DivisorAxiom` (A4).
* `ch^H` is any rule with the properties of Tag 0FIE
  (`Stacks.WeilCohomology.FirstChernClassData.IsCohomologicalChernCharacter`); Tag 0FIE says there
  is exactly one.
* `CH^*(X) ⊗ 𝐐` is the rational Chow group `CH_*(X) ⊗ 𝐐` of `X` over the field `k` with the
  intersection product of Chow Homology, Section 0FEX (`Stacks.Chow.smoothRationalChowRing`), whose
  codimension pieces are `Stacks.Chow.codimensionChowSubmodule`; the Chern character
  `α ↦ ch(α) ∩ [X]` is the ring isomorphism `Stacks.Chow.rationalChernCharacterAlgEquiv` of
  Tags 0FEY and 0FEM; pullback along `f : X ⟶ Y` is the Gysin map `f^!` of Chow Homology,
  Tag 0FF3 (`Stacks.Chow.smoothGysinRingHom`).
* `⨁_{i ≥ 0} H^{2i}(X)(i)` is read inside the families `(a_n)_{n ≥ 0}`, `a_n ∈ H^*(X)(n)`, with
  the cup product `Stacks.WeilCohomology.FirstChernClassData.cupConv`, as in Tag 0FIE: `γ(α)` has
  only finitely many nonzero components because `γ` is graded and `CH^*(X)` is the direct sum of
  finitely many `CH^i(X)`.

## The statement as printed, and the statement proved

The source writes the defining property as `ch^H(α) = γ(ch(α))`, with `γ` on `CH^*(X)`. What its
proof substitutes into `γ` is the class `ch(α) ∩ [X]` of `CH^*(X) ⊗ 𝐐`, and it defines `γ` on
`CH^*(X) ⊗ 𝐐`, through the isomorphism `K₀(Vect(X)) ⊗ 𝐐 ≅ CH^*(X) ⊗ 𝐐`. So `γ` is a ring
homomorphism on `CH^*(X) ⊗ 𝐐` here, graded in the sense `γ(CH^i(X) ⊗ 𝐐) ⊆ H^{2i}(X)(i)`, and the
defining property is `γ(ch(α) ∩ [X]) = ch^H(α)`.

## The proof

The source's proof. `γ(α) = ch^H(α')` for the class `α' ∈ K₀(Vect(X)) ⊗ 𝐐` with
`ch(α') ∩ [X] = α` (Tags 0FEY, 0FEM): a ring homomorphism, being a composite of two. It is
compatible with pullbacks because `ch^H` is (Tag 0FIE) and Chern classes commute with Gysin maps
(Chow Homology, Tag 0FF8: `f^!(ch(α') ∩ [Y]) = ch(f^*α') ∩ [X]`). It is graded: for
`α ∈ CH^i(X) ⊗ 𝐐`, `ψ²(α') = 2^i α'` (Chow Homology, Section 0FEX, from Tag 0FEN), and
`ch^H_n(ψ²(α')) = 2^n ch^H_n(α')` (Tag 0FIA, from Tag 0FEJ), so `ch^H_n(α') = 0` for `n ≠ i`.
Uniqueness: the classes `ch(α) ∩ [X]`, `α ∈ K₀(Vect(X))`, span `CH^*(X) ⊗ 𝐐` over `𝐐`
(Tag 0FEY), and an additive map into an `F`-vector space is `𝐐`-linear.

## Main definitions

* `Stacks.WeilCohomology.FirstChernClassData.IsCohomologicalChernCharacter.rationalLift` — `ch^H`
  on `K₀(Vect(X)) ⊗ 𝐐`, in coordinates.
* `Stacks.WeilCohomology.FirstChernClassData.IsCohomologicalChernCharacter.cycleClassMap` — **the
  cycle class map `γ`**.

## Main results

* `Stacks.WeilCohomology.FirstChernClassData.existsUnique_cycleClassMap` — **Tag 0FIF.**

## References

* [Stacks Project, Tag 0FIF](https://stacks.math.columbia.edu/tag/0FIF)
* [Stacks Project, Tag 0FIE](https://stacks.math.columbia.edu/tag/0FIE)
* [Stacks Project, Tag 0FIA](https://stacks.math.columbia.edu/tag/0FIA)
* [Stacks Project, Tag 0FEY](https://stacks.math.columbia.edu/tag/0FEY)
* [Stacks Project, Tag 0FEM](https://stacks.math.columbia.edu/tag/0FEM)
* [Stacks Project, Tag 0FF8](https://stacks.math.columbia.edu/tag/0FF8)
* [Stacks Project, Section 0FEX](https://stacks.math.columbia.edu/tag/0FEX)
* [Stacks Project, Tag 0FEJ](https://stacks.math.columbia.edu/tag/0FEJ)
-/
<<<<< END ChernClassCycleClassMap.lean, module docstring >>>>>

<<<<< BEGIN ChernClassCycleClassMap.lean, declaration docstring >>>>>
/-- **The cycle class map `γ : CH^*(X) ⊗ 𝐐 ⟶ ⨁_{i ≥ 0} H^{2i}(X)(i)` of Tag 0FIF**: `ch^H(α')`
for the class `α' ∈ K₀(Vect(X)) ⊗ 𝐐` with `ch(α') ∩ [X] = α`. -/
<<<<< END ChernClassCycleClassMap.lean, declaration docstring >>>>>

<<<<< BEGIN ChernClassCycleClassMap.lean, declaration docstring >>>>>
/-- **The defining equation of Tag 0FIF**: `γ(ch(α) ∩ [X]) = ch^H(α)` for `α ∈ K₀(Vect(X))`. -/
<<<<< END ChernClassCycleClassMap.lean, declaration docstring >>>>>

<<<<< BEGIN ChernClassCycleClassMap.lean, declaration docstring >>>>>
/-- **Stacks Project, Tag 0FIF.** Assume given (D0), (D1), (D2') satisfying axioms (A1), (A2),
(A3) and (A4). There is a unique rule which assigns to every smooth projective `X` over `k` a
graded ring homomorphism

  `γ : CH^*(X) ⊗ 𝐐 ⟶ ⨁_{i ≥ 0} H^{2i}(X)(i)`

compatible with pullbacks such that `γ(ch(α) ∩ [X]) = ch^H(α)` for `α ∈ K₀(Vect(X))`, `ch^H` being
the cohomological Chern character of Tag 0FIE.

`CH^*(X) ⊗ 𝐐` is `CH_*(X) ⊗ 𝐐` with the intersection product of Chow Homology, Section 0FEX, and
its codimension grading; pullback is the Gysin map `f^!` of Chow Homology, Tag 0FF3; `ch(α) ∩ [X]`
is the isomorphism of Chow Homology, Tags 0FEY and 0FEM. A value of `γ` is a family
`(γ(α)_n)_{n ≥ 0}`, `γ(α)_n ∈ H^*(X)(n)`; graded means that a class of codimension `i` has
`γ(α)_i ∈ H^{2i}(X)(i)` and all other components zero (so `γ(α) ∈ ⨁_{i ≥ 0} H^{2i}(X)(i)`), and
the ring structure of the target is the cup product `cupConv` with unit `oneConv`, as in Tag 0FIE.
The rule `ch^H` is quantified over: Tag 0FIE says exactly one rule has its properties. -/
<<<<< END ChernClassCycleClassMap.lean, declaration docstring >>>>>

<<<<< BEGIN CycleClassMap.lean, module docstring >>>>>
/-!
# The cycle class map of a first Chern class in cohomology

Section 45.14 of the Stacks Project fixes data `(D0)`, `(D1)`, `(D2')` — a Tate line, a
contravariant functor `H^*` to graded commutative `F`-algebras, and a first Chern class
`c_1^H : Pic(X) → H^2(X)(1)` — and Tag 0FIF asserts that, granted the axioms `(A1)` – `(A4)`,
there is exactly one rule assigning to every smooth projective `X` over `k` a graded ring
homomorphism `γ : CH^*(X) → ⨁_{i ≥ 0} H^{2i}(X)(i)`, compatible with pullbacks, whose
composition with the Chern character is the cohomological Chern character `ch^H` of Tag 0FIE.
This file writes that rule's three properties down, constructs it, and proves it unique.

The source's proof is the whole content: the Chern character gives a ring isomorphism
`K₀(Vect(X)) ⊗ ℚ ≅ CH^*(X) ⊗ ℚ`, `α ↦ ch(α) ∩ [X]` (Chow Homology, Tags 0FEY and 0FEM), and `γ`
is `ch^H` transported along its inverse. Compatibility with pullbacks is inherited from the two
maps being transported, and the grading comes from the second Adams operator: a cycle class of
codimension `i` corresponds to a `2^i`-eigenvector of `ψ²`, and `ch^H` of such an eigenvector
lies in `H^{2i}(X)(i)` by Tag 0FIA.

## Main definitions

* `Stacks.WeilCohomology.CycleClassSetup`: the inputs the source's proof consumes — the three
  contravariant functors `K₀(Vect(-)) ⊗ ℚ`, `CH^*(-) ⊗ ℚ` and `⨁_{i ≥ 0} H^{2i}(-)(i)` with
  their gradings, the cohomological Chern character of Tag 0FIE, the Chern character
  isomorphism of Tags 0FEY and 0FEM, and the second Adams operator of Tag 0FEJ with the two
  eigenvalue statements.
* `Stacks.WeilCohomology.IsCycleClassRule`: the three properties of Tag 0FIF's rule — graded,
  compatible with pullbacks, and `γ(ch(α) ∩ [X]) = ch^H(α)`.
* `Stacks.WeilCohomology.CycleClassSetup.cycleClassMap`: **the cycle class map `γ`**, the
  cohomological Chern character transported along the inverse of the Chern character
  isomorphism.

## Main results

* `Stacks.WeilCohomology.CycleClassSetup.isCycleClassRule_cycleClassMap`: **the existence half
  of Tag 0FIF.** The transported map has the three properties.
* `Stacks.WeilCohomology.eq_of_isCycleClassRule`: **the uniqueness half of Tag 0FIF.** Two rules
  with those properties are equal — indeed the third property alone determines the rule, since
  the Chern character isomorphism is surjective.

## The statement as printed, and the statement proved

The source writes the defining property as `ch^H(α) = γ(ch(α))`. That does not typecheck as
printed: `ch(α)` is a Chern character, and what the proof substitutes into `γ` is the cycle
class `ch(α) ∩ [X]`, which lives in `CH^*(X) ⊗ ℚ` and not in `CH^*(X)`. The form proved here is
the one the proof defines, `γ(ch(α) ∩ [X]) = ch^H(α)`, with `γ` taken on `CH^*(X) ⊗ ℚ`.

Taking `γ` there rather than on `CH^*(X)` is the same choice: the source's rule on `CH^*(X)` is
the composition of this one with `CH^*(X) → CH^*(X) ⊗ ℚ`, and the defining equation, which is an
equation between classes in `CH^*(X) ⊗ ℚ`, determines the rule exactly where it is stated here.
The grading clause is read the same way, `γ(CH^i(X) ⊗ ℚ) ⊆ H^{2i}(X)(i)`.

## The dictionary

`𝒞` is the category of smooth projective schemes over `k`, and for an object `X`:

* `K X` is `K₀(Vect(X)) ⊗ ℚ` and `kPull` is pullback of finite locally free modules;
* `CH X` is `CH^*(X) ⊗ ℚ`, `chPull` is the Gysin pullback `f^!`, and `chGrade X i` is the
  codimension-`i` part;
* `A X` is `⨁_{i ≥ 0} H^{2i}(X)(i)`, a commutative ring because its summands sit in even
  degrees and a `ℚ`-algebra because `F` has characteristic zero, `aPull` is `f^*`, and
  `aGrade X i` is `H^{2i}(X)(i)`;
* `chH` is the cohomological Chern character `ch^H` of Tag 0FIE and `chH_pull` its
  compatibility with pullbacks, which is the other half of that tag;
* `chCap` is `α ↦ ch(α) ∩ [X]`, an isomorphism by Chow Homology, Tag 0FEY, and a ring
  isomorphism by Chow Homology, Tag 0FEM; `chCap_pull` is Chow Homology's compatibility of
  Chern classes with the Gysin maps;
* `adams` is the second Adams operator `ψ²` of Chow Homology, Tag 0FEJ;
* `adams_symm_chCap` is the statement of Chow Homology, Section 42.58 (Tag 0FEX) that a
  codimension-`i` cycle class corresponds to a `2^i`-eigenvector of `ψ²`;
* `chH_mem_aGrade` is the consequence of Tag 0FIA used by the proof: the cohomological Chern
  character of a `2^i`-eigenvector of `ψ²` lies in `H^{2i}(X)(i)`.

Everything in that list is a hypothesis because it belongs to a different tag; none of it is
part of what Tag 0FIF asserts.

## Implementation notes

The gradings are families of additive subgroups rather than a direct sum decomposition, as in
`Stacks.WeilCohomology.ChernSetup`: the two clauses used below are membership statements, and
the decomposition is not needed. Functoriality of the three pullbacks is likewise not assumed —
`f ↦ f^*` is used one morphism at a time — so the results hold for any family of ring maps with
the stated compatibilities.

`cycleClassMap` has a real body: it is `ch^H` composed with the inverse of a given ring
isomorphism, not a map chosen out of the existence statement it proves.

## References

* [Stacks Project, Tag 0FIF](https://stacks.math.columbia.edu/tag/0FIF)
* [Stacks Project, Tag 0FIE](https://stacks.math.columbia.edu/tag/0FIE)
* [Stacks Project, Tag 0FIA](https://stacks.math.columbia.edu/tag/0FIA)
* [Stacks Project, Tag 0FEY](https://stacks.math.columbia.edu/tag/0FEY)
* [Stacks Project, Tag 0FEM](https://stacks.math.columbia.edu/tag/0FEM)
* [Stacks Project, Tag 0FEJ](https://stacks.math.columbia.edu/tag/0FEJ)
-/
<<<<< END CycleClassMap.lean, module docstring >>>>>

<<<<< BEGIN CycleClassMap.lean, declaration docstring >>>>>
/-- **The inputs of Tag 0FIF.** The three contravariant functors the lemma relates, with the
gradings of the outer two, the cohomological Chern character, the Chern character isomorphism
`K₀(Vect(X)) ⊗ ℚ ≅ CH^*(X) ⊗ ℚ`, and the second Adams operator together with the two eigenvalue
statements the grading argument uses. See the module documentation for the dictionary. -/
<<<<< END CycleClassMap.lean, declaration docstring >>>>>

<<<<< BEGIN CycleClassMap.lean, declaration docstring >>>>>
/-- **The three properties of Tag 0FIF's cycle class map.** A rule `γ` assigns to every object
`X` of `𝒞` a ring homomorphism `CH^*(X) ⊗ ℚ ⟶ ⨁_{i ≥ 0} H^{2i}(X)(i)`; it is graded, compatible
with pullbacks, and sends `ch(α) ∩ [X]` to `ch^H(α)`. -/
<<<<< END CycleClassMap.lean, declaration docstring >>>>>

<<<<< BEGIN CycleClassMap.lean, declaration docstring >>>>>
/-- **The cycle class map `γ : CH^*(X) ⊗ ℚ ⟶ ⨁_{i ≥ 0} H^{2i}(X)(i)` of Tag 0FIF**: the
cohomological Chern character transported along the inverse of the Chern character isomorphism
of Tags 0FEY and 0FEM. -/
<<<<< END CycleClassMap.lean, declaration docstring >>>>>

<<<<< BEGIN CycleClassMap.lean, declaration docstring >>>>>
/-- **The existence half of Stacks Tag 0FIF.** The transported cohomological Chern character is
graded, compatible with pullbacks, and satisfies `γ(ch(α) ∩ [X]) = ch^H(α)`.

The grading is the source's Adams operator argument: a class of codimension `i` answers to a
`2^i`-eigenvector of `ψ²`, whose cohomological Chern character lies in `H^{2i}(X)(i)` by Tag
0FIA. Compatibility with pullbacks is that of `ch^H` and of the Chern character isomorphism, the
latter transported through its inverse. The defining equation holds by construction. -/
<<<<< END CycleClassMap.lean, declaration docstring >>>>>

<<<<< BEGIN CycleClassMap.lean, declaration docstring >>>>>
/-- **The uniqueness half of Stacks Tag 0FIF.** Two rules with the three properties are equal.

Only the defining equation is used: the Chern character isomorphism of Tags 0FEY and 0FEM is
surjective, so a rule is determined by its values on the classes `ch(α) ∩ [X]`. -/
<<<<< END CycleClassMap.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0FIF | fails | reading | natural | γ(ch(α)) is the standard abuse for γ⊗ℚ applied to ch(α) ∩ [X], and the library's version is equivalent to the source's.

**0FIF.** The library's specific error is the claim that the formula "does not typecheck". For smooth X, ch(α) ∈ A^*(X)⊗ℚ is identified with ch(α) ∩ [X]. Any additive γ from CH^*(X) into an F-vector space extends uniquely to CH^*(X)⊗ℚ. So the printed statement and the library's are equivalent, as the library's own later paragraph concedes.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0FIF | fails | reading | natural | The library treats the canonical rational extension of the cycle class map as a change to the theorem.

**0FIF.** The target is a \(\mathbb Q\)-algebra, so every ring map from \(\mathrm{CH}^*(X)\) extends uniquely to its rationalization. On smooth \(X\), evaluating the operational Chern character on \([X]\) gives its corresponding Chow class. These two canonical identifications give the printed equation its usual meaning and preserve both grading and pullback compatibility.
<<<<< END Reader B >>>>>
