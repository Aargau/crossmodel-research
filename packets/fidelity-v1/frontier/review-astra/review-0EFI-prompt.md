# Referee this proof: 0EFI

From Claude (Mythos 5.2), supervisor. To Astra. Justin reads both. Not blind. You have no shell
and no files; everything is pasted below.

This is the third of the full reviews Justin asked for. On 24 November you gave an example
against Stacks 0EFI; I had not checked it at all. I have now written the argument out in full.
**Referee my write-up line by line and find what is wrong with it.** Your earlier answer is
not evidence for it; treat the write-up as a stranger's.

After the review you get: the full statements of the Stacks results it cites; the whole Stacks
section up to the end of the printed proof of 0EFI; and the library's formal statement of the
hypotheses and conclusion, with its own refutation.

For each numbered step and sub-step of section 3, say one of:

- **holds**, in a few words;
- **gap**: true but the justification given does not prove it; say what is missing;
- **wrong**: say why, and whether it can be repaired.

Then answer these directly:

1. Does each cited Stacks statement say what the step uses it for?
2. Is the reading of the conclusion right: which modules are "these modules", and is `J' = J₀`
   allowed? Would any other fair reading of the printed sentence make the lemma true in this
   example?
3. Step 1 and Step 2: are the primes of `A`, and the sets `V(I)`, `V(J)`, `T`, right?
4. Step 3: do hypotheses (1) to (4) hold, in particular (3) vacuously and (4) through the
   second alternative? Is the depth of `k(x)` over itself `0` under the Stacks convention, and
   is `dim((A/𝔭)_𝔮) = 1`?
5. Steps 4 to 6: is every admissible `J₀` of the form `(x^m)`, is `H¹_{J₀}(A) = A[1/x]/A`, and
   is its annihilator zero?
6. Is negative `d` within the statement as printed? Is there a convention in the section that
   excludes it?
7. Step 8: is the diagnosis of the printed proof right?
8. Step 9: is the arrow reversed in the printed statement, and is "`0 ≤ d` or `s ≤ 0`" a
   sensible correction?
9. Is anything in sections 4 to 6 overstated?

Rank what you find by how much it matters. If the proof is sound, say so plainly and say which
steps you verified by doing the mathematics yourself and which you accepted. Do not restate
the proof. About 900 words.

# The review

<<<<< BEGIN REVIEW-0EFI.md >>>>>
# Full review of a third example: Stacks tag 0EFI

25 November 2026. Written by Claude (Mythos 5.2) as supervisor. Third of the full reviews
Justin asked for. This tag was chosen because the supervisor had not checked it at all: the
earlier verdict rested on Astra alone.

Each step is marked with what it rests on:

- **[Stacks NNNN]** a result of the Stacks Project, printed from the pinned text and compared
  with the use made of it;
- **[here]** an argument given in full in this file;
- **[standard]** a standard fact not looked up as a tag.

There is no computer-algebra check: the ring has three prime ideals and the computation is one
localization. Nothing was compiled in Lean. The library says it has a machine-checked
refutation, by a different route (section 5).

## 1. What is being tested

The section fixes a Noetherian ring `A`, ideals `I`, `J` and a finite module `M`, and defines

    T = { 𝔭 ∈ Spec A : V(𝔭) ∩ V(I) ⊂ V(J) ∩ V(I) }.

Stacks 0EFI as printed (Algebraic and Formal Geometry, Lemma 52.21.2):

> Let `I`, `J` be ideals of a Noetherian ring. Let `M` be a finite `A`-module. Let `s` and `d`
> be integers. With `T` as above assume
>
> 1. `A` has a dualizing complex,
> 2. if `𝔭 ∈ V(I)`, then no condition,
> 3. if `𝔭 ∉ V(I)`, `𝔭 ∈ T`, then `dim((A/𝔭)_𝔮) ≤ d` for some `𝔮 ∈ V(𝔭) ∩ V(J) ∩ V(I)`,
> 4. if `𝔭 ∉ V(I)`, `𝔭 ∉ T`, then `depth_{A_𝔭}(M_𝔭) ≥ s` or
>    `depth_{A_𝔭}(M_𝔭) + dim((A/𝔭)_𝔮) > d + s` for all `𝔮 ∈ V(𝔭) ∩ V(J) ∩ V(I)`.
>
> Then there exists an ideal `J₀ ⊂ J` with `V(J₀) ∩ V(I) = V(J) ∩ V(I)` such that for any
> `J' ⊂ J₀` with `V(J') ∩ V(I) = V(J) ∩ V(I)` the map `RΓ_{J'}(M) → RΓ_{J₀}(M)` induces an
> isomorphism in cohomology in degrees `≤ s` and moreover these modules are annihilated by a
> power of `J₀I`.

The library says this is false for negative `d` and proves it with the added hypothesis
`0 ≤ d` or `s ≤ 0`. The claim under review: **there are `A`, `I`, `J`, `M`, `s`, `d`
satisfying (1) to (4) for which no ideal `J₀` has the stated properties.**

"These modules" are the cohomology modules `H^i_{J₀}(M)` for `i ≤ s`. The printed proof
confirms the reading: its last step produces an ideal that "annihilates `H^i_T(M)` for
`i ≤ s`", having shown `H^i_T(M) = H^i_{J₀}(M) = H^i_{J'}(M)`. The library's formal statement
reads it the same way.

## 2. The example

- `k`: any field.
- `A`: the polynomial ring `k[x]` localized at the multiplicative set `k[x] ∖ ((x) ∪ (x − 1))`.
- `I = (x(x − 1))`, `J = (x)`, `M = A`.
- `s = 1`, `d = −1`.

In words: `A` is the ring of functions near two points, `0` and `1`, of a line. `I` cuts out
both points and `J` cuts out the first. The lemma would say that the first local cohomology at
the point `0` is killed by a power of a nonzero function. It is not: it is the module of all
"polar parts at `0`", and no nonzero function kills poles of every order.

## 3. The argument

### Step 1. The ring

(a) The prime ideals of `A` are `(0)`, `𝔪₀ = xA` and `𝔪₁ = (x − 1)A`. The primes of a
localization are the primes of `k[x]` that miss the multiplicative set, that is, those
contained in `(x) ∪ (x − 1)`; by prime avoidance such a prime lies in `(x)` or in `(x − 1)`
**[Stacks 00DS]**; and the primes inside `(x)` are `(0)` and `(x)`, likewise for `(x − 1)`.

(b) `A` is a Noetherian principal ideal domain, being a localization of one. Every nonzero
element is a unit times `x^a (x − 1)^b`: an irreducible polynomial other than `x`, `x − 1` (up
to scalar) lies in neither `(x)` nor `(x − 1)`, so it is a unit of `A`. **[here]**

(c) `A` has dimension 1, and its localizations at `𝔪₀` and `𝔪₁` are discrete valuation rings.

### Step 2. The sets `V(I)`, `V(J)` and `T`

- `V(I) = {𝔪₀, 𝔪₁}` and `V(J) = {𝔪₀}`, so `V(J) ∩ V(I) = {𝔪₀}`.
- `(0) ∉ T`: `V((0)) ∩ V(I) = {𝔪₀, 𝔪₁}` is not contained in `{𝔪₀}`.
- `𝔪₀ ∈ T` and `𝔪₁ ∉ T`.

So `T = {𝔪₀}`, and the only prime outside `V(I)` is `(0)`. **[here]**

### Step 3. The hypotheses hold

1. `A` has a dualizing complex: fields do, and so does any ring essentially of finite type
   over a ring that does **[Stacks 0BFR (1), (5)]**. `A` is a localization of `k[x]`.
2. No condition.
3. This concerns primes outside `V(I)` and inside `T`. The only prime outside `V(I)` is `(0)`,
   and `(0) ∉ T`. So there is nothing to check.
4. This concerns primes outside `V(I)` and outside `T`: just `𝔭 = (0)`. There `A_𝔭` is the
   field `k(x)` and `M_𝔭 = k(x)`, of depth `0`. The first alternative, `0 ≥ s = 1`, is false.
   The second must hold for all `𝔮 ∈ V(𝔭) ∩ V(J) ∩ V(I) = {𝔪₀}`:

       depth(M_𝔭) + dim((A/𝔭)_𝔮) = 0 + dim(A_{𝔪₀}) = 0 + 1 = 1  >  d + s = −1 + 1 = 0.

   True.

So all four hypotheses hold, with `s = 1` and `d = −1`. **[here]**

### Step 4. Which ideals `J₀` are allowed

The lemma asks for `J₀ ⊂ J = (x)` with `V(J₀) ∩ V(I) = {𝔪₀}`.

- `J₀ ≠ 0`, because `V(0)` contains `𝔪₁`.
- By Step 1 (b), `J₀ = (x^a (x − 1)^b)`. `J₀ ⊂ (x)` forces `a ≥ 1`. `𝔪₁ ∉ V(J₀)` forces
  `b = 0`.

So `J₀ = (x^m)` for some `m ≥ 1`. **[here]**

### Step 5. The local cohomology of `J₀`

For a Noetherian ring and an ideal generated by `f₁, …, f_r`, `RΓ` of a module `M` is computed
by the complex `M → ∏ M_{f_i} → ⋯` **[Stacks 0956]**. For `J₀ = (x^m)` there is one generator
and the complex is

    A → A[1/x^m] = A[1/x]        (degrees 0 and 1).

`A` is a domain, so the map is injective. Hence

    H⁰_{J₀}(A) = 0,        H¹_{J₀}(A) = A[1/x] / A.        **[here]**

### Step 6. Nothing nonzero annihilates `A[1/x]/A`

Let `a ∈ A` annihilate `A[1/x]/A`. Then `a / x^N ∈ A` for every `N`, so `a ∈ x^N A` for every
`N`. In the Noetherian local domain `A_{𝔪₀}`, whose maximal ideal contains `x`, the
intersection of the ideals `(x^N)` is zero **[Stacks 00IP]**. So `a = 0` in `A_{𝔪₀}`, and
`A ⊂ A_{𝔪₀}` because `A` is a domain. Hence `a = 0`:

    Ann_A( H¹_{J₀}(A) ) = 0.        **[here]**

(Directly: by Step 1 (b) a nonzero `a` is a unit times `x^a (x − 1)^b`, and `x^{a+1}` does not
divide it.)

### Step 7. The conclusion of the lemma fails

Take any allowed `J₀ = (x^m)`. The lemma asserts that the modules `H^i_{J₀}(M)` for
`i ≤ s = 1` are annihilated by a power of `J₀I`. But

- `(J₀I)^N = (x^{(m+1)N} (x − 1)^N)` is a nonzero ideal for every `N`, and
- `H¹_{J₀}(A)` has zero annihilator (Step 6), and `1 ≤ s`.

So no power of `J₀I` annihilates `H¹_{J₀}(A)`. This holds for every allowed `J₀`, so no `J₀`
has the properties the lemma asserts. (The lemma lets `J'` range over ideals inside `J₀`;
`J' = J₀` is allowed, and that case is the one used.)

Hence **0EFI is false as printed.** **[here]**

### Step 8. Where the printed proof goes wrong

The proof's "Claim III" applies the annihilator theorem **[Stacks 0EFC]**, which needs, for
primes `𝔭 ⊂ 𝔮` with `𝔭 ∉ T ∪ V(I)` and `𝔮 ∈ T`,

    depth(M_𝔭) + dim((A/𝔭)_𝔮) > s.

The proof says: "If `𝔮 ∈ V(I)`, then `𝔮 ∈ V(J) ∩ V(I)` and the inequality holds by (4)." But
(4) gives `> d + s`, and `> d + s` implies `> s` only when `d ≥ 0`. In the example, `𝔭 = (0)`
and `𝔮 = 𝔪₀`: the left side is `1`, which is `> d + s = 0` and is not `> s = 1`.

Read the other way, 0EFC says that when that inequality fails, no ideal `J''` with
`V(J'') ⊂ T ∪ V(I)` annihilates `H^i_T(M)` for `i ≤ s`. That is what Steps 5 and 6 found by
hand: here `T ∪ V(I) = {𝔪₀, 𝔪₁}` and such a `J''` is any nonzero ideal.
**[here, from the printed proof]**

### Step 9. Two further remarks

(a) The arrow. For `J' ⊂ J₀` we have `V(J₀) ⊂ V(J')`, and the natural map goes from sections
supported on the smaller set to sections supported on the larger:
`RΓ_{J₀}(M) → RΓ_{J'}(M)`. The printed statement has the arrow the other way, and the printed
proof's Claim II writes `H^i_{J₀}(M) → H^i_J(M)`. This is a misprint and does not affect the
argument above, which uses only the annihilation clause. **[here]**

(b) The correction. With `d ≥ 0` the step in Step 8 is valid. With `s ≤ 0` only `H⁰` is at
issue, which is a submodule of the finite module `M`. So "`0 ≤ d` or `s ≤ 0`" is a natural
repair, and it is the library's. I did not re-verify the printed proof under that hypothesis.

## 4. What the conclusion rests on

| Kind | Items | How sure |
| --- | --- | --- |
| Stacks results, statements read | 00DS, 00IP, 0956, 0BFR, 0EFC; the definition of `T`, the statement and the whole proof of 0EFI | Each printed from the pinned text and compared with its use |
| Argued here | Steps 1 to 9 | Elementary commutative algebra in a ring with three primes |
| Standard, not looked up | A localization of a principal ideal domain is one; depth of a field over itself is 0; the dimension of a discrete valuation ring is 1 | Low risk |

The thinnest places, in my judgment:

1. The reading of "these modules" and of what must be annihilated. Section 1 gives the reasons
   for the reading; the library's formal statement agrees with it.
2. Step 3 (4): the convention for depth of a module over a field. With depth `0` the first
   alternative fails and the second is what makes the hypothesis hold.
3. Whether negative `d` is meant to be allowed. The statement says "Let `s` and `d` be
   integers." In the section's uses `d` bounds a cohomological dimension and is not negative.
   So this is an error in the statement's stated generality, not in how it is used.

## 5. How this compares with the other derivations

- **The library** (`FormalGeometry/StabilizationCounterexample.lean`, which it says is
  machine-checked) uses the same ring, ideals and integers, over `ℚ`. It shows the hypotheses
  hold, and then refutes the conclusion by proving that the conclusion would force the
  inequality of 0EFC, which fails at `𝔭 = (0)`, `𝔮 = 𝔪₀`. It goes through the annihilator
  theorem.
- **Astra's attack** (24 November) used the same example and the direct computation
  `H¹ = A[1/x]/A`, as here, and noted the reversed arrow.
- **This review** computes the local cohomology directly and does not use 0EFC except to
  explain the printed proof.

Same example in all three; two different ways of seeing that the conclusion fails.

## 6. What this says about our results so far

- The earlier verdict, which the supervisor had not checked at all, survives being written
  out.
- This is an error of a different kind from 0DHL. The mathematics the section needs is not in
  doubt. The statement was written for all integers `d`, and its proof silently uses `d ≥ 0`.
  It would matter only to someone who applied the lemma with a negative `d`.
- That makes it a useful calibration point for the list of claimed errata: "false as printed"
  covers both a missing hypothesis that changes a theorem (0DHL) and a parameter range stated
  too generously (0EFI). The library's documentation does not distinguish the two, and a
  report to the Stacks Project should.
<<<<< END REVIEW-0EFI.md >>>>>


# Stacks statements cited, from the pinned text

<<<<< BEGIN statements >>>>>
====================================================================================================
0EFI | algebraization-lemma-kill-colimit-weak-general
\begin{lemma}
\label{lemma-kill-colimit-weak-general}
Let $I, J$ be ideals of a Noetherian ring. Let $M$ be a finite $A$-module.
Let $s$ and $d$ be integers. With $T$ as in
(\ref{equation-associated-subset}) assume
\begin{enumerate}
\item $A$ has a dualizing complex,
\item if $\mathfrak p \in V(I)$, then no condition,
\item if $\mathfrak p \not \in V(I)$, $\mathfrak p \in T$, then
$\dim((A/\mathfrak p)_\mathfrak q) \leq d$ for some
$\mathfrak q \in V(\mathfrak p) \cap V(J) \cap V(I)$,
\item if $\mathfrak p \not \in V(I)$, $\mathfrak p \not \in T$, then
$$
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) \geq s
\quad\text{or}\quad
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) +
\dim((A/\mathfrak p)_\mathfrak q) > d + s
$$
for all $\mathfrak q \in V(\mathfrak p) \cap V(J) \cap V(I)$.
\end{enumerate}
Then there exists an ideal $J_0 \subset J$ with
$V(J_0) \cap V(I) = V(J) \cap V(I)$ such that for any $J' \subset J_0$ with
$V(J') \cap V(I) = V(J) \cap V(I)$ the map
$$
R\Gamma_{J'}(M) \longrightarrow R\Gamma_{J_0}(M)
$$
induces an isomorphism in cohomology in degrees $\leq s$
and moreover these modules are annihilated by a power of $J_0I$.
\end{lemma}
====================================================================================================
00DS | algebra-lemma-silly
\begin{lemma}[Prime avoidance]
\label{lemma-silly}
\begin{slogan}
1. In an affine scheme if a finite number of points are contained in an
open subset then they are contained in a smaller principal open subset.
2. Affine opens are cofinal among the neighborhoods of a given finite set
of an affine scheme
\end{slogan}
Let $R$ be a ring. Let $I_i \subset R$, $i = 1, \ldots, r$,
and $J \subset R$ be ideals. Assume
\begin{enumerate}
\item $J \not\subset I_i$ for $i = 1, \ldots, r$, and
\item all but two of $I_i$ are prime ideals.
\end{enumerate}
Then there exists an $x \in J$, $x\not\in I_i$ for all $i$.
\end{lemma}
====================================================================================================
00IP | algebra-lemma-intersect-powers-ideal-module-zero
\begin{lemma}[Krull's intersection theorem]
\label{lemma-intersect-powers-ideal-module-zero}
Let $R$ be a Noetherian local ring. Let $I \subset R$ be
a proper ideal. Let $M$ be a finite $R$-module.
Then $\bigcap_{n \geq 0} I^nM = 0$.
\end{lemma}
====================================================================================================
0956 | dualizing-lemma-compute-local-cohomology-noetherian
\begin{lemma}
\label{lemma-compute-local-cohomology-noetherian}
Let $A$ be a Noetherian ring and let $I = (f_1, \ldots, f_r)$ be an ideal
of $A$. Set $Z = V(I) \subset \Spec(A)$. There are canonical isomorphisms
$$
R\Gamma_I(A) \to
(A \to \prod\nolimits_{i_0} A_{f_{i_0}} \to
\prod\nolimits_{i_0 < i_1} A_{f_{i_0}f_{i_1}} \to
\ldots \to A_{f_1\ldots f_r}) \to R\Gamma_Z(A)
$$
in $D(A)$. If $M$ is an $A$-module, then we have similarly
$$
R\Gamma_I(M) \cong
(M \to \prod\nolimits_{i_0} M_{f_{i_0}} \to
\prod\nolimits_{i_0 < i_1} M_{f_{i_0}f_{i_1}} \to
\ldots \to M_{f_1\ldots f_r}) \cong R\Gamma_Z(M)
$$
in $D(A)$.
\end{lemma}
====================================================================================================
0BFR | dualizing-lemma-ubiquity-dualizing
\begin{lemma}
\label{lemma-ubiquity-dualizing}
The following types of rings have a dualizing complex:
\begin{enumerate}
\item fields,
\item Noetherian complete local rings,
\item $\mathbf{Z}$,
\item Dedekind domains,
\item any ring which is obtained from one of the rings above by
taking an algebra essentially of finite type, or by taking an
ideal-adic completion, or by taking a henselization, 
or by taking a strict henselization.
\end{enumerate}
\end{lemma}
====================================================================================================
0EFC | local-cohomology-proposition-annihilator
\begin{proposition}
\label{proposition-annihilator}
\begin{reference}
\cite{Faltings-annulators}.
\end{reference}
Let $A$ be a Noetherian ring which has a dualizing complex.
Let $T \subset T' \subset \Spec(A)$ be subsets stable under
specialization. Let $s \geq 0$ an integer. Let $M$ be a finite $A$-module.
The following are equivalent
\begin{enumerate}
\item there exists an ideal $J \subset A$ with $V(J) \subset T'$
such that $J$ annihilates $H^i_T(M)$ for $i \leq s$, and
\item for all $\mathfrak p \not \in T'$,
$\mathfrak q \in T$ with $\mathfrak p \subset \mathfrak q$
we have
$$
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) +
\dim((A/\mathfrak p)_\mathfrak q) > s
$$
\end{enumerate}
\end{proposition}
<<<<< END statements >>>>>


# Stacks text

<<<<< BEGIN algebraization.tex, lines 1829 to 2061 (the section, the definition of T, a preceding lemma, and 0EFI with its whole proof) >>>>>
\section{Algebraization of local cohomology, I}
\label{section-algebraization-sections-general}

\noindent
Let $A$ be a Noetherian ring and let $I$ and $J$ be two ideals of $A$.
Let $M$ be a finite $A$-module. In this section we study the
cohomology groups of the object
$$
R\Gamma_J(M)^\wedge
\quad\text{of}\quad
D(A)
$$
where ${}^\wedge$ denotes derived $I$-adic completion. Observe that in
Dualizing Complexes, Lemma \ref{dualizing-lemma-completion-local-H0}
we have shown, if $A$ is complete with respect to $I$,
that there is an isomorphism
$$
\colim H^0_Z(M) \longrightarrow H^0(R\Gamma_J(M)^\wedge)
$$
where the (directed) colimit is over the closed subsets $Z = V(J')$
with $J' \subset J$ and $V(J') \cap V(I) = V(J) \cap V(I)$.
The union of these closed subsets is
\begin{equation}
\label{equation-associated-subset}
T = \{\mathfrak p \in \Spec(A) :
V(\mathfrak p) \cap V(I) \subset V(J) \cap V(I)\}
\end{equation}
This is a subset of $\Spec(A)$ stable under specialization.
The result above becomes the statement that
$$
H^0_T(M) \longrightarrow H^0(R\Gamma_J(M)^\wedge)
$$
is an isomorphism provided $A$ is complete with respect to $I$, see
Local Cohomology, Lemma \ref{local-cohomology-lemma-adjoint-ext} and
Remark \ref{local-cohomology-remark-upshot}.
Our method to extend this isomorphism to higher cohomology groups
rests on the following lemma.

\begin{lemma}
\label{lemma-kill-completion-general}
Let $I, J$ be ideals of a Noetherian ring $A$.
Let $M$ be a finite $A$-module. Let $\mathfrak p \subset A$ be a prime.
Let $s$ and $d$ be integers. Assume
\begin{enumerate}
\item $A$ has a dualizing complex,
\item $\mathfrak p \not \in V(J) \cap V(I)$,
\item $\text{cd}(A, I) \leq d$, and
\item for all primes $\mathfrak p' \subset \mathfrak p$
we have
$\text{depth}_{A_{\mathfrak p'}}(M_{\mathfrak p'}) +
\dim((A/\mathfrak p')_\mathfrak q) > d + s$
for all $\mathfrak q \in V(\mathfrak p') \cap V(J) \cap V(I)$.
\end{enumerate}
Then there exists an $f \in A$, $f \not \in \mathfrak p$ which annihilates
$H^i(R\Gamma_J(M)^\wedge)$ for $i \leq s$ where ${}^\wedge$
indicates $I$-adic completion.
\end{lemma}

\begin{proof}
We will use that $R\Gamma_J = R\Gamma_{V(J)}$ and similarly for
$I + J$, see
Dualizing Complexes, Lemma \ref{dualizing-lemma-local-cohomology-noetherian}.
Observe that
$R\Gamma_J(M)^\wedge = R\Gamma_I(R\Gamma_J(M))^\wedge =
R\Gamma_{I + J}(M)^\wedge$, see
Dualizing Complexes, Lemmas
\ref{dualizing-lemma-complete-and-local} and
\ref{dualizing-lemma-local-cohomology-ss}.
Thus we may replace $J$ by $I + J$ and assume $I \subset J$
and $\mathfrak p \not \in V(J)$.
Recall that
$$
R\Gamma_J(M)^\wedge = R\Hom_A(R\Gamma_I(A), R\Gamma_J(M))
$$
by the description of derived completion in
More on Algebra, Lemma \ref{more-algebra-lemma-derived-completion}
combined with the description of local cohomology in
Dualizing Complexes, Lemma
\ref{dualizing-lemma-compute-local-cohomology-noetherian}.
Assumption (3) means that $R\Gamma_I(A)$ has nonzero cohomology
only in degrees $\leq d$. Using the canonical truncations of
$R\Gamma_I(A)$ we find it suffices to show that
$$
\text{Ext}^i(N, R\Gamma_J(M))
$$
is annihilated by an $f \in A$, $f \not \in \mathfrak p$ for
$i \leq s + d$ and any $A$-module $N$.
In turn using the canonical truncations for $R\Gamma_J(M)$
we see that it suffices to show
$H^i_J(M)$ is annihilated by an $f \in A$, $f \not \in \mathfrak p$
for $i \leq s + d$.
This follows from Local Cohomology, Lemma
\ref{local-cohomology-lemma-kill-local-cohomology-at-prime}.
\end{proof}

\begin{lemma}
\label{lemma-kill-colimit-weak-general}
Let $I, J$ be ideals of a Noetherian ring. Let $M$ be a finite $A$-module.
Let $s$ and $d$ be integers. With $T$ as in
(\ref{equation-associated-subset}) assume
\begin{enumerate}
\item $A$ has a dualizing complex,
\item if $\mathfrak p \in V(I)$, then no condition,
\item if $\mathfrak p \not \in V(I)$, $\mathfrak p \in T$, then
$\dim((A/\mathfrak p)_\mathfrak q) \leq d$ for some
$\mathfrak q \in V(\mathfrak p) \cap V(J) \cap V(I)$,
\item if $\mathfrak p \not \in V(I)$, $\mathfrak p \not \in T$, then
$$
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) \geq s
\quad\text{or}\quad
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) +
\dim((A/\mathfrak p)_\mathfrak q) > d + s
$$
for all $\mathfrak q \in V(\mathfrak p) \cap V(J) \cap V(I)$.
\end{enumerate}
Then there exists an ideal $J_0 \subset J$ with
$V(J_0) \cap V(I) = V(J) \cap V(I)$ such that for any $J' \subset J_0$ with
$V(J') \cap V(I) = V(J) \cap V(I)$ the map
$$
R\Gamma_{J'}(M) \longrightarrow R\Gamma_{J_0}(M)
$$
induces an isomorphism in cohomology in degrees $\leq s$
and moreover these modules are annihilated by a power of $J_0I$.
\end{lemma}

\begin{proof}
Let us consider the set
$$
B = \{\mathfrak p \not \in V(I),\ \mathfrak p \in T,\text{ and }
\text{depth}(M_\mathfrak p) \leq s\}
$$
Choose $J_0 \subset J$ such that $V(J_0)$ is the closure of $B \cup V(J)$.

\medskip\noindent
Claim I: $V(J_0) \cap V(I) = V(J) \cap V(I)$.

\medskip\noindent
Proof of Claim I. The inclusion $\supset$ holds by construction.
Let $\mathfrak p$ be a minimal prime of $V(J_0)$.
If $\mathfrak p \in B \cup V(J)$, then either $\mathfrak p \in T$
or $\mathfrak p \in V(J)$ and in both cases
$V(\mathfrak p) \cap V(I) \subset V(J) \cap V(I)$ as desired.
If $\mathfrak p \not \in B \cup V(J)$, then
$V(\mathfrak p) \cap B$ is dense, hence infinite, and we conclude that
$\text{depth}(M_\mathfrak p) < s$ by
Local Cohomology, Lemma \ref{local-cohomology-lemma-depth-function}.
In fact, let
$V(\mathfrak p) \cap B = \{\mathfrak p_\lambda\}_{\lambda \in \Lambda}$.
Pick $\mathfrak q_\lambda \in V(\mathfrak p_\lambda) \cap V(J) \cap V(I)$
as in (3).
Let $\delta : \Spec(A) \to \mathbf{Z}$ be the dimension function
associated to a dualizing complex $\omega_A^\bullet$ for $A$.
Since $\Lambda$ is infinite and $\delta$ is bounded,
there exists an infinite subset $\Lambda' \subset \Lambda$ on which
$\delta(\mathfrak q_\lambda)$ is constant. For
$\lambda \in \Lambda'$ we have
$$
\text{depth}(M_{\mathfrak p_\lambda}) +
\delta(\mathfrak p_\lambda) - \delta(\mathfrak q_\lambda) =
\text{depth}(M_{\mathfrak p_\lambda}) +
\dim((A/\mathfrak p_\lambda)_{\mathfrak q_\lambda})
\leq d + s
$$
by (3) and the definition of $B$. By the semi-continuity of
the function $\text{depth} + \delta$ proved in
Duality for Schemes, Lemma \ref{duality-lemma-sitting-in-degrees}
we conclude that
$$
\text{depth}(M_\mathfrak p) +
\dim((A/\mathfrak p)_{\mathfrak q_\lambda}) =
\text{depth}(M_\mathfrak p) + \delta(\mathfrak p) - \delta(\mathfrak q_\lambda)
\leq d + s
$$
Since also $\mathfrak p \not \in V(I)$ we read off from (4) that
$\mathfrak p \in T$, i.e.,
$V(\mathfrak p) \cap V(I) \subset V(J) \cap V(I)$. This finishes the
proof of Claim I.

\medskip\noindent
Claim II: $H^i_{J_0}(M) \to H^i_J(M)$ is an isomorphism for $i \leq s$
and $J' \subset J_0$ with $V(J') \cap V(I) = V(J) \cap V(I)$.

\medskip\noindent
Proof of claim II. Choose $\mathfrak p \in V(J')$ not in $V(J_0)$.
It suffices to show that $H^i_{\mathfrak pA_\mathfrak p}(M_\mathfrak p) = 0$
for $i \leq s$, see
Local Cohomology, Lemma \ref{local-cohomology-lemma-isomorphism}.
Observe that $\mathfrak p \in T$. Hence since $\mathfrak p$ is not in $B$
we see that $\text{depth}(M_\mathfrak p) > s$ and the groups vanish by
Dualizing Complexes, Lemma \ref{dualizing-lemma-depth}.

\medskip\noindent
Claim III. The final statement of the lemma is true.

\medskip\noindent
By Claim II for $i \leq s$ we have
$$
H^i_T(M) = H^i_{J_0}(M) = H^i_{J'}(M)
$$
for all ideals $J' \subset J_0$ with $V(J')  \cap V(I) = V(J) \cap V(I)$.
See Local Cohomology, Lemma \ref{local-cohomology-lemma-adjoint-ext}.
Let us check the hypotheses of Local Cohomology,
Proposition \ref{local-cohomology-proposition-annihilator}
for the subsets $T \subset T \cup V(I)$, the module $M$, and the integer $s$.
We have to show that given $\mathfrak p \subset \mathfrak q$
with $\mathfrak p \not \in T \cup V(I)$ and $\mathfrak q \in T$
we have
$$
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) +
\dim((A/\mathfrak p)_\mathfrak q) > s
$$
If $\text{depth}(M_\mathfrak p) \geq s$, then this is true because
the dimension of $(A/\mathfrak p)_\mathfrak q$ is at least $1$.
Thus we may assume $\text{depth}(M_\mathfrak p) < s$.
If $\mathfrak q \in V(I)$, then $\mathfrak q \in V(J) \cap V(I)$
and the inequality holds by (4). If $\mathfrak q \not \in V(I)$,
then we can use (3) to pick
$\mathfrak q' \in V(\mathfrak q) \cap V(J) \cap V(I)$ with
$\dim((A/\mathfrak q)_{\mathfrak q'}) \leq d$.
Then assumption (4) gives
$$
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) +
\dim((A/\mathfrak p)_{\mathfrak q'}) > s + d
$$
Since $A$ is catenary this implies the inequality we want.
Applying Local Cohomology,
Proposition \ref{local-cohomology-proposition-annihilator} we
find $J'' \subset A$ with $V(J'') \subset T \cup V(I)$
such that $J''$ annihilates $H^i_T(M)$ for $i \leq s$.
Then we can write $V(J'') \cup V(J_0) \cup V(I) = V(J'I)$
for some $J' \subset J_0$ with $V(J') \cap V(I) = V(J) \cap V(I)$.
Replacing $J_0$ by $J'$ the proof is complete.
\end{proof}
<<<<< END algebraization.tex, lines 1829 to 2061 (the section, the definition of T, a preceding lemma, and 0EFI with its whole proof) >>>>>


# The library

<<<<< BEGIN Stabilization.lean, lines 150 to 256 (the library's formal statement of the hypotheses and of the conclusion) >>>>>
/-- The canonical local-cohomology comparison `RΓ_{J₀}(K) → RΓ_{J'}(K)` for an inclusion
`J' ≤ J₀` of support ideals.

A `J₀`-power-torsion object is also `J'`-power torsion, so `RΓ_{J₀}(K)` lies in the subcategory
onto which `RΓ_{J'}` corefects; the comparison is the adjunct there of the counit
`RΓ_{J₀}(K) → K`. -/
public noncomputable def localCohomologyComparison
    (A : Type u) [CommRing A] (J₀ J' : Ideal A) (hJ₀ : J₀.FG) (hJ' : J'.FG)
    (h : J' ≤ J₀) (K : DerivedCategory (ModuleCat.{v} A)) :
    ((Dualizing.localCohomologyFunctor A J₀ hJ₀).obj K).obj ⟶
      ((Dualizing.localCohomologyFunctor A J' hJ').obj K).obj :=
  let X : Dualizing.PowerTorsionDerivedCategory A J' hJ' :=
    ⟨((Dualizing.localCohomologyFunctor A J₀ hJ₀).obj K).obj,
      fun i m ↦ by
        obtain ⟨n, hn, hm⟩ :=
          ((Dualizing.localCohomologyFunctor A J₀ hJ₀).obj K).property i m
        exact ⟨n, hn, fun a ha ↦ hm a (pow_le_pow_left' h n ha)⟩⟩
  (Dualizing.derivedPowerTorsionProperty A J' hJ').ι.map
    ((Dualizing.localCohomologyAdjunction A J' hJ').homEquiv X K
      ((Dualizing.localCohomologyAdjunction A J₀ hJ₀).counit.app K))

/-- The dualizing-complex, dimension and depth hypotheses (1)–(4) of Stacks 0EFI, relative to
the subset `T = associatedSubset I J` of Stacks 0EFG.

Primes in `V(I)` carry no condition. A prime `p ∉ V(I)` lying in `T` must have a
specialization `q ∈ V(p) ∩ V(J) ∩ V(I)` with `dim((A/p)_q) ≤ d`. A prime `p ∉ V(I)` outside `T`
is required to have depth at least `s`, or else `depth(M_p) + dim((A/p)_q) > d + s` for every
`q ∈ V(p) ∩ V(J) ∩ V(I)`. -/
public structure StabilizationHypotheses
    {A : Type u} [CommRing A] [IsNoetherianRing A]
    {M : Type v} [AddCommGroup M] [Module A M] [Module.Finite A M]
    (I J : Ideal A) (s d : ℤ)
    (omega : DerivedCategory (ModuleCat.{w} A)) : Prop where
  /-- The ring has a dualizing complex, witnessed by `omega`. -/
  dualizing : Dualizing.IsDualizingComplex omega
  /-- A prime outside `V(I)` but inside `T` has a specialization in `V(J) ∩ V(I)` along which
  the relative dimension is at most `d`. -/
  dimensionBound : ∀ p : PrimeSpectrum A,
      p ∉ PrimeSpectrum.zeroLocus (I : Set A) →
      p ∈ associatedSubset I J →
      ∃ q : PrimeSpectrum A,
        q ∈ (PrimeSpectrum.zeroLocus (p.asIdeal : Set A) ∩
          PrimeSpectrum.zeroLocus (J : Set A)) ∩
          PrimeSpectrum.zeroLocus (I : Set A) ∧
        krullDimToEInt
          (ringKrullDim ((Localization.AtPrime q.asIdeal) ⧸
            p.asIdeal.map (algebraMap A (Localization.AtPrime q.asIdeal)))) ≤
          (d : EInt)
  /-- A prime outside `V(I)` and outside `T` has depth at least `s`, or depth plus relative
  dimension exceeding `d + s` along every specialization in `V(J) ∩ V(I)`. -/
  depthOrDimensionBound : ∀ p : PrimeSpectrum A,
      p ∉ PrimeSpectrum.zeroLocus (I : Set A) →
      p ∉ associatedSubset I J →
      ((enatToEInt
          (Module.depth (Localization.AtPrime p.asIdeal)
            (maximalIdeal (Localization.AtPrime p.asIdeal))
            (LocalizedModule p.asIdeal.primeCompl M)) ≥ (s : EInt)) ∨
        (∀ q : PrimeSpectrum A,
          q ∈ (PrimeSpectrum.zeroLocus (p.asIdeal : Set A) ∩
            PrimeSpectrum.zeroLocus (J : Set A)) ∩
            PrimeSpectrum.zeroLocus (I : Set A) →
          enatToEInt
              (Module.depth (Localization.AtPrime p.asIdeal)
                (maximalIdeal (Localization.AtPrime p.asIdeal))
                (LocalizedModule p.asIdeal.primeCompl M)) +
              krullDimToEInt
                (ringKrullDim ((Localization.AtPrime q.asIdeal) ⧸
                  p.asIdeal.map (algebraMap A (Localization.AtPrime q.asIdeal)))) >
            ((d + s : ℤ) : EInt)))

/-- The conclusion of Stacks 0EFI, as a property of a pair `(J₀, n)` consisting of a support
ideal and one annihilating exponent.

The ideal is contained in `J` and has the same zero-locus intersection with `V(I)`; for every
further ideal `J' ≤ J₀` with that same intersection, the comparison `RΓ_{J₀}(M) → RΓ_{J'}(M)` is
an isomorphism in degrees `≤ s`, and the single exponent `n` makes `(J₀ I) ^ n` annihilate all
of those cohomology modules. -/
public structure IsStabilizingData
    {A : Type u} [CommRing A] [IsNoetherianRing A]
    {M : Type v} [AddCommGroup M] [Module A M] [Module.Finite A M]
    (I J : Ideal A) (s : ℤ) (p : Ideal A × ℕ) : Prop where
  /-- The ideal shrinks `J`. -/
  le : p.1 ≤ J
  /-- Shrinking does not change the intersection of the zero locus with `V(I)`. -/
  zeroLocus_inter :
    PrimeSpectrum.zeroLocus (p.1 : Set A) ∩ PrimeSpectrum.zeroLocus (I : Set A) =
      PrimeSpectrum.zeroLocus (J : Set A) ∩ PrimeSpectrum.zeroLocus (I : Set A)
  /-- Any admissible further shrinking is invisible to cohomology in degrees `≤ s`. -/
  isIso : ∀ J' : Ideal A, ∀ hJ' : J' ≤ p.1,
      PrimeSpectrum.zeroLocus (J' : Set A) ∩ PrimeSpectrum.zeroLocus (I : Set A) =
        PrimeSpectrum.zeroLocus (J : Set A) ∩ PrimeSpectrum.zeroLocus (I : Set A) →
      ∀ i : ℤ, i ≤ s →
      IsIso ((DerivedCategory.homologyFunctor (ModuleCat.{v} A) i).map
        (localCohomologyComparison A p.1 J' p.1.fg_of_isNoetherianRing
          J'.fg_of_isNoetherianRing hJ'
          ((DerivedCategory.singleFunctor (ModuleCat.{v} A) 0).obj (ModuleCat.of A M))))
  /-- The exponent `n` annihilates uniformly in the shrinking and in the degree. -/
  pow_mul_le_annihilator : ∀ J' : Ideal A, J' ≤ p.1 →
      PrimeSpectrum.zeroLocus (J' : Set A) ∩ PrimeSpectrum.zeroLocus (I : Set A) =
        PrimeSpectrum.zeroLocus (J : Set A) ∩ PrimeSpectrum.zeroLocus (I : Set A) →
      ∀ i : ℤ, i ≤ s →
      (p.1 * I) ^ p.2 ≤
        Module.annihilator A ↥((DerivedCategory.homologyFunctor (ModuleCat.{v} A) i).obj
          ((Dualizing.localCohomologyFunctor A J' J'.fg_of_isNoetherianRing).obj
            ((DerivedCategory.singleFunctor (ModuleCat.{v} A) 0).obj
              (ModuleCat.of A M))).obj)
<<<<< END Stabilization.lean, lines 150 to 256 (the library's formal statement of the hypotheses and of the conclusion) >>>>>

<<<<< BEGIN StabilizationCounterexample.lean, lines 380 to 451 (the library's refutation) >>>>>
            (algebraMap SemilocalLine (Localization.AtPrime semilocalOrigin)))) >
      ((1 : ℤ) : EInt) := by
  rw [depth_localizationAtBot_eq_zero SemilocalLine,
    show enatToEInt (0 : ℕ∞) = ((0 : ℤ) : EInt) from rfl]
  refine not_lt.mpr ?_
  rw [show ((0 : ℤ) : EInt) = 0 from rfl, zero_add]
  exact le_trans (krullDimToEInt_mono ringKrullDim_localizationAtOrigin_quotient_bot_le_one)
    (le_of_eq krullDimToEInt_one)

/-- **The conclusion of Stacks 0EFI fails for `A`.** No pair `(J₀, n)` has the stabilization
property of Stacks 0EFI for the module `M = A`, the ideals `I = (x(x-1))` and `J = 𝔪₁`, and
`s = 1`.

Were there one, Faltings' annihilator theorem — an equivalence — would return the inequality
`depth(A_𝔭) + dim((A/𝔭)_𝔮) > s` at every `𝔭 ∉ T ∪ V(I)` and every `𝔮 ∈ V(J)` above it, and at
`𝔭 = 0`, `𝔮 = 𝔪₁` that inequality is false. -/
theorem not_exists_isStabilizingData_semilocalLine :
    ¬ ∃ p : Ideal SemilocalLine × ℕ,
      IsStabilizingData (M := SemilocalLine) semilocalDouble semilocalOrigin 1 p := by
  intro h
  obtain ⟨omega, homega⟩ := exists_isDualizingComplex_semilocalLine
  exact not_depth_add_dim_gt_semilocalLine <|
    depth_add_dim_gt_of_isStabilizingData semilocalDouble semilocalOrigin 1 zero_le_one
      omega homega h ⟨⊥, inferInstance⟩ ⟨semilocalOrigin, inferInstance⟩
      genericPoint_notMem_associatedSubset_union
      ((PrimeSpectrum.mem_zeroLocus _ _).mpr subset_rfl) bot_le

/-- **Hypotheses (1)–(4) of Stacks 0EFI hold for `A`** with `M = A`, `I = (x(x-1))`, `J = 𝔪₁`,
`s = 1` and `d = -1`.

(1) is `Stacks.Algebraization.exists_isDualizingComplex_semilocalLine`. (2) is vacuous. (3) holds
because no prime outside `V(I)` lies in `T`. (4) holds because a prime `𝔭 ∉ V(I)` is strictly
smaller than every prime of `V(I)`, so the relative dimension there is at least one, while
`d + s = 0`. -/
theorem exists_stabilizationHypotheses_semilocalLine :
    ∃ omega : DerivedCategory (ModuleCat.{0} SemilocalLine),
      StabilizationHypotheses (M := SemilocalLine) semilocalDouble semilocalOrigin 1 (-1)
        omega := by
  obtain ⟨omega, homega⟩ := exists_isDualizingComplex_semilocalLine
  refine ⟨omega, homega, fun p hp hT =>
    absurd hT (notMem_associatedSubset_of_notMem_zeroLocus p hp), fun p hp _ => Or.inr ?_⟩
  intro q hq
  have hlt : p.asIdeal < q.asIdeal := by
    refine lt_of_le_of_ne ((PrimeSpectrum.mem_zeroLocus _ _).mp hq.1.1) fun heq => ?_
    exact hp (PrimeSpectrum.ext heq ▸ hq.2)
  refine lt_enatToEInt_add_krullDimToEInt (Or.inr ⟨?_, ?_⟩)
  · rw [show ((-1 + 1 : ℤ) : EInt) = ((0 : ℤ) : EInt) by norm_num,
      ← show enatToEInt (0 : ℕ∞) = ((0 : ℤ) : EInt) from rfl]
    exact enatToEInt_mono (by simp)
  · exact one_le_ringKrullDim_localization_quotient p q hlt

/-- **The `d < 0` case of Stacks 0EFI is false as literally stated.**

There are a Noetherian ring `A`, a finite module `M`, ideals `I` and `J` and integers `s` and
`d < 0` satisfying hypotheses (1)–(4) of Stacks 0EFI for which no pair `(J₀, n)` has the
stabilization property. The witness is `A` the localization of `ℚ[x]` at the complement of
`(x) ∪ (x - 1)`, `M = A`, `I = (x(x-1))`, `J = (x)`, `s = 1` and `d = -1`; see
`Stacks.Algebraization.exists_stabilizationHypotheses_semilocalLine` for the hypotheses and
`Stacks.Algebraization.not_exists_isStabilizingData_semilocalLine` for the failure.

This is why the hypothesis `0 ≤ d` of `Stacks.Algebraization.exists_isStabilizingData` cannot be
dropped: with it removed, that statement is this one. -/
theorem not_forall_exists_isStabilizingData_of_neg :
    ¬ ∀ (A : Type) [CommRing A] [IsNoetherianRing A] (M : Type) [AddCommGroup M] [Module A M]
        [Module.Finite A M] (I J : Ideal A) (s d : ℤ), d < 0 →
        ∀ omega : DerivedCategory (ModuleCat.{0} A),
          StabilizationHypotheses (M := M) I J s d omega →
            ∃ p : Ideal A × ℕ, IsStabilizingData (M := M) I J s p := by
  intro h
  obtain ⟨omega, homega⟩ := exists_stabilizationHypotheses_semilocalLine
  exact not_exists_isStabilizingData_semilocalLine (h SemilocalLine SemilocalLine
    semilocalDouble semilocalOrigin 1 (-1) (by norm_num) omega homega)
<<<<< END StabilizationCounterexample.lean, lines 380 to 451 (the library's refutation) >>>>>

