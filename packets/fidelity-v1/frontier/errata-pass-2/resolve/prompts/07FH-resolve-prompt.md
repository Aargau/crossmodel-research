# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 07FH, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the printed proof of 07FH, where it chooses a member of the family produced by Lemma 07FG, makes a choice that the printed text does not justify, and whether the printed statement of 07FH is true all the same.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 07FH, and what the library proves instead. Say whether the documentation
makes this claim about 07FH itself or about a neighbouring tag.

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

    07FH | VERDICT | KIND | CORRECTION | one sentence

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

## Tag 07FH (smoothing-lemma-solution-modulo)

<<<<< BEGIN Stacks text as printed, tag 07FH >>>>>
\begin{lemma}
\label{lemma-solution-modulo}
Let $k$ be a field of characteristic $p > 0$.
Let $\Lambda$ be a Noetherian geometrically regular $k$-algebra.
Let $\mathfrak q \subset \Lambda$ be a prime ideal.
Let $n \geq 1$ be an integer and let
$E \subset \Lambda_\mathfrak q/\mathfrak q^n\Lambda_\mathfrak q$
be a finite subset.
Then we can find $m \geq 0$ and
$\varphi : k[y_1, \ldots, y_m] \to \Lambda$ with the following properties
\begin{enumerate}
\item setting $\mathfrak p = \varphi^{-1}(\mathfrak q)$ we have
$\mathfrak q\Lambda_\mathfrak q = \mathfrak p \Lambda_\mathfrak q$
and $k[y_1, \ldots, y_m]_\mathfrak p \to \Lambda_\mathfrak q$ is flat,
\item there is a factorization by homomorphisms of local Artinian rings
$$
k[y_1, \ldots, y_m]_\mathfrak p/\mathfrak p^n k[y_1, \ldots, y_m]_\mathfrak p
\to D \to
\Lambda_\mathfrak q/\mathfrak q^n\Lambda_\mathfrak q
$$
where the first arrow is essentially smooth and the second is flat,
\item $E$ is contained in $D$ modulo $\mathfrak q^n\Lambda_\mathfrak q$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 07FH >>>>>

<<<<< BEGIN opening of the section that contains tag 07FH >>>>>
\section{Inseparable residue fields}
\label{section-inseparable}

\noindent
In this section we explain how to solve a local problem in the case
of an inseparable residue field extension.
<<<<< END opening of the section that contains tag 07FH >>>>>

<<<<< BEGIN library documentation on tag 07FH, from GlobalStage.lean, comment on the tag attribute (excerpt) >>>>>
All three clauses, in the generality of the tag: no hypothesis on κ(𝔮) beyond the tag's own (Λ Noetherian and geometrically regular over a field k of characteristic p, 𝔮 a prime, n ≥ 1, E a finite subset of Λ_𝔮/𝔮^nΛ_𝔮). Clause (1) is the ideal identity 𝔭Λ_𝔮 = 𝔮Λ_𝔮 together with flatness of k[y]_𝔭 → Λ_𝔮; clause (2) is the factorization of k[y]_𝔭/𝔭^n → Λ_𝔮/𝔮^nΛ_𝔮 through a local Artinian subring D by an essentially smooth map followed by a flat one; clause (3) is E ⊆ D. `Essentially smooth' is RingHom.IsEssentiallySmooth: essentially of finite presentation (Tag 00QM (2)) and formally smooth; the Stacks Project never defines the term. The λ-choice of the source's proof is not justified by its text and is false for a general member of the directed family of 07FG; the repair implemented here is due to Brian Nugent and is described in the module docstring and in `exists_global_stage_primePowerQuotient`.
<<<<< END library documentation on tag 07FH, from GlobalStage.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 07FH, from GlobalStage.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 07FH, all three clauses, in the generality of the tag.** Let `k` be a field of characteristic `p > 0`, let `Λ` be a Noetherian geometrically regular `k`-algebra, let `𝔮` be a prime of `Λ`, let `n ≥ 1` and let `E` be a finite subset of `Λ̄ = Λ_𝔮/𝔮^nΛ_𝔮`. Then there are `m ≥ 0` and a `k`-algebra map `φ : k[y_1, …, y_m] → Λ` such that, with `𝔭 = φ^{-1}(𝔮)`: * `𝔭 Λ_𝔮 = 𝔮 Λ_𝔮` and the induced local map `g : k[y_1, …, y_m]_𝔭 → Λ_𝔮` is flat — clause (1); * the map `u : k[y_1, …, y_m]_𝔭/𝔭^n → Λ̄` induced by `g` factors through a local Artinian subring `D` of `Λ̄` as an essentially smooth map `a` followed by the inclusion of `D`, which is flat — clause (2); * `E ⊆ D` — clause (3). No hypothesis is placed on `κ(𝔮)`. **The proof of clause (3) is Brian Nugent's**: see `exists_global_stage_primePowerQuotient` for his repair of the λ-choice, which the source's text leaves unjustified and which is false for a general member of the directed family of Stacks 07FG (two counterexamples are recorded in the implementation notes, the second of them his). The two ingredients are that the generating family of `𝔪_Λ̄` used to build the approximating subalgebra `D` is kept GLOBAL — chosen in `𝔮 ⊆ Λ` once and for all, so that `exists_stage` still grants freeness and the fibre's regular parameters can be extracted from it as a subfamily by Nakayama — and that the coefficient field is pushed up to one generated by residues of global elements `s^P`, `a·s^{P-1}` whose images lie in `σ(F)`, where `σ(f) = q(a)/q(s)` is an exact relation in `Λ̄` and `P` is a `p`-power at least `n`. The pair `s^P`, `a·s^{P-1}` generates what neither member does: their residues are `α^P` and `f·α^P`, of ratio `f`. -/
<<<<< END library documentation on tag 07FH, from GlobalStage.lean, declaration docstring (excerpt) >>>>>

# 2. The printed proof of 07FH

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Set $\bar \Lambda = \Lambda_\mathfrak q/\mathfrak q^n\Lambda_\mathfrak q$.
Note that $\dim H_1(L_{\kappa(\mathfrak q)/k}) < \infty$ by
More on Algebra, Proposition
\ref{more-algebra-proposition-characterization-geometrically-regular}.
Pick $A \subset \bar \Lambda$ containing $E$ such that $A$ is local
Artinian, essentially of finite type over $k$, the map
$A \to \bar \Lambda$ is flat, and $\mathfrak m_A$ generates the maximal
ideal of $\bar \Lambda$, see Lemma \ref{lemma-helper}.
Denote $F = A/\mathfrak m_A$ the residue field so that $k \subset F \subset K$.
Pick $\lambda_1, \ldots, \lambda_t \in \Lambda$ which map
to elements of $A$ in $\bar \Lambda$ such that moreover the images
of $\text{d}\lambda_1, \ldots, \text{d}\lambda_t$ form a basis
of $\Omega_{F/k}$. Consider the map
$\varphi' : k[y_1, \ldots, y_t] \to \Lambda$ sending $y_j$ to $\lambda_j$.
Set $\mathfrak p' = (\varphi')^{-1}(\mathfrak q)$. By
More on Algebra, Lemma
\ref{more-algebra-lemma-geometrically-regular-over-field}
the ring map $k[y_1, \ldots, y_t]_{\mathfrak p'} \to \Lambda_\mathfrak q$
is flat and $\Lambda_\mathfrak q/\mathfrak p' \Lambda_\mathfrak q$ is
regular. Thus we can choose further elements
$\lambda_{t + 1}, \ldots, \lambda_m \in \Lambda$
which map into $A \subset \bar \Lambda$ and which
map to a regular system of parameters of
$\Lambda_\mathfrak q/\mathfrak p' \Lambda_\mathfrak q$.
We obtain $\varphi : k[y_1, \ldots, y_m] \to \Lambda$ having
property (1) such that
$k[y_1, \ldots, y_m]_\mathfrak p/\mathfrak p^n k[y_1, \ldots, y_m]_\mathfrak p
\to \bar\Lambda$
factors through $A$. Thus
$k[y_1, \ldots, y_m]_\mathfrak p/\mathfrak p^n k[y_1, \ldots, y_m]_\mathfrak p
\to A$ is flat by
Algebra, Lemma \ref{algebra-lemma-flatness-descends-more-general}.
By construction the residue field extension $F/\kappa(\mathfrak p)$
is finitely generated and $\Omega_{F/\kappa(\mathfrak p)} = 0$. Hence it is
finite separable by
More on Algebra, Lemma \ref{more-algebra-lemma-cartier-equality}.
Thus
$k[y_1, \ldots, y_m]_\mathfrak p/\mathfrak p^n k[y_1, \ldots, y_m]_\mathfrak p
\to A$
is finite by Algebra, Lemma
\ref{algebra-lemma-essentially-of-finite-type-into-artinian-local}.
Finally, we conclude that it is \'etale by
Algebra, Lemma \ref{algebra-lemma-characterize-etale}.
Since an \'etale ring map is certainly essentially smooth we win.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 07FG (smoothing-lemma-helper) >>>>>
\begin{lemma}
\label{lemma-helper}
Let $k$ be a field of characteristic $p > 0$.
Let $(\Lambda, \mathfrak m, K)$ be an Artinian local $k$-algebra.
Assume that $\dim H_1(L_{K/k}) < \infty$.
Then $\Lambda$ is a filtered colimit of Artinian
local $k$-algebras $A$ with each map $A \to \Lambda$ flat, with
$\mathfrak m_A \Lambda = \mathfrak m$, and with
$A$ essentially of finite type over $k$.
\end{lemma}
<<<<< END Stacks text as printed, tag 07FG >>>>>

<<<<< BEGIN Stacks text as printed, tag 07E5 (more-algebra-proposition-characterization-geometrically-regular) >>>>>
\begin{proposition}
\label{proposition-characterization-geometrically-regular}
Let $k$ be a field of characteristic $p > 0$.
Let $(A, \mathfrak m, K)$ be a Noetherian local
$k$-algebra. The following are equivalent
\begin{enumerate}
\item $A$ is geometrically regular over $k$,
\item for all $k \subset k' \subset k^{1/p}$
finite over $k$ the ring $A \otimes_k k'$ is regular,
\item $A$ is regular and the canonical map
$H_1(L_{K/k}) \to \mathfrak m/\mathfrak m^2$ is injective, and
\item $A$ is regular and the map
$\Omega_{k/\mathbf{F}_p} \otimes_k K \to \Omega_{A/\mathbf{F}_p} \otimes_A K$
is injective.
\end{enumerate}
\end{proposition}
<<<<< END Stacks text as printed, tag 07E5 >>>>>

<<<<< BEGIN Stacks text as printed, tag 07E6 (more-algebra-lemma-geometrically-regular-over-field) >>>>>
\begin{lemma}
\label{lemma-geometrically-regular-over-field}
Let $k$ be a field of characteristic $p > 0$. Let $(A, \mathfrak m, K)$
be a Noetherian local $k$-algebra. Assume $A$ is geometrically regular
over $k$. Let $K/F/k$ be a finitely generated subextension.
Let $\varphi : k[y_1, \ldots, y_m] \to A$ be a $k$-algebra map
such that $y_i$ maps to an element of $F$ in $K$ and such that
$\text{d}y_1, \ldots, \text{d}y_m$ map to a basis of $\Omega_{F/k}$.
Set $\mathfrak p = \varphi^{-1}(\mathfrak m)$. Then
$$
k[y_1, \ldots, y_m]_\mathfrak p \to A
$$
is flat and $A/\mathfrak pA$ is regular.
\end{lemma}
<<<<< END Stacks text as printed, tag 07E6 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0584 (algebra-lemma-flatness-descends-more-general) >>>>>
\begin{lemma}
\label{lemma-flatness-descends-more-general}
Let $R$ be a ring. Let $S \to S'$ be a flat map of $R$-algebras.
Let $M$ be a module over $S$, and set $M' = S' \otimes_S M$.
\begin{enumerate}
\item If $M$ is flat over $R$, then $M'$ is flat over $R$.
\item If $S \to S'$ is faithfully flat, then $M$ is flat
over $R$ if and only if $M'$ is flat over $R$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0584 >>>>>

<<<<< BEGIN Stacks text as printed, tag 07E1 (more-algebra-lemma-cartier-equality) >>>>>
\begin{lemma}[Cartier equality]
\label{lemma-cartier-equality}
Let $K/k$ be a finitely generated field extension.
Then $\Omega_{K/k}$ and $H_1(L_{K/k})$ are finite dimensional and
$\text{trdeg}_k(K) = \dim_K \Omega_{K/k} - \dim_K H_1(L_{K/k})$.
\end{lemma}
<<<<< END Stacks text as printed, tag 07E1 >>>>>

<<<<< BEGIN Stacks text as printed, tag 07DT (algebra-lemma-essentially-of-finite-type-into-artinian-local) >>>>>
\begin{lemma}
\label{lemma-essentially-of-finite-type-into-artinian-local}
Let $R \to S$ be a ring map. Assume $S$ is an Artinian local ring with
maximal ideal $\mathfrak m$. Then
\begin{enumerate}
\item $R \to S$ is finite if and only if $R \to S/\mathfrak m$ is finite,
\item $R \to S$ is of finite type if and only if $R \to S/\mathfrak m$
is of finite type.
\item $R \to S$ is essentially of finite type if and
only if the composition $R \to S/\mathfrak m$ is essentially
of finite type.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 07DT >>>>>

<<<<< BEGIN Stacks text as printed, tag 00U6 (algebra-lemma-characterize-etale) >>>>>
\begin{lemma}
\label{lemma-characterize-etale}
Let $R \to S$ be a ring map. Let $\mathfrak q$ be a prime of $S$
lying over a prime $\mathfrak p$ of $R$. If
\begin{enumerate}
\item $R \to S$ is of finite presentation,
\item $R_{\mathfrak p} \to S_{\mathfrak q}$ is flat
\item $\mathfrak p S_{\mathfrak q}$ is the maximal ideal
of the local ring $S_{\mathfrak q}$, and
\item the field extension $\kappa(\mathfrak q)/\kappa(\mathfrak p)$
is finite separable,
\end{enumerate}
then $R \to S$ is \'etale at $\mathfrak q$.
\end{lemma}
<<<<< END Stacks text as printed, tag 00U6 >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN GlobalStage.lean, module docstring >>>>>
/-!
# Inseparable residue fields: Nugent's repair and Stacks 07FH

Brian Nugent's repair of the λ-choice of Stacks 07FH, an approximating subalgebra built over a
global generating family, and the three clauses of Stacks 07FH in the generality of the tag.

This is the last part of `StacksFrontier.RingTheory.Smoothing.InseparableResidueField`.

## Main results

* `Stacks.Smoothing.exists_global_stage_primePowerQuotient`: Nugent's repair of the λ-choice.
* `Stacks.Smoothing.exists_mvPolynomial_factorization_mem_isEssentiallySmooth_flat_of_charP`:
  Stacks 07FH, all three clauses.
-/
<<<<< END GlobalStage.lean, module docstring >>>>>

<<<<< BEGIN GlobalStage.lean, declaration docstring >>>>>
/-- **Nugent's denominator-clearing step.** Let `k` be a field of characteristic `p > 0`, let `Λ`
be a `k`-algebra, let `𝔮` be a prime of `Λ` and write `B = Λ_𝔮/𝔮^nΛ_𝔮`, `q : Λ → B`, `K = κ(𝔮)`.
Let `σ : K → B` be a ring-theoretic section of the residue map and let `k ⊆ F₁ ⊆ K` be finitely
generated. Then there is a finite subset `S` of `Λ` — of *global* elements — such that

* `F₁` is contained in the subfield `F' = k(q(w)‾ : w ∈ S)` generated by the residues of `S`, and
* every `w ∈ S` has `q(w) = σ(q(w)‾)`, so `q(S) ⊆ σ(F')`.

Since `σ(F')` lies in the stage `Ψ_σ(F'[x])` for *any* generating family `x` of `𝔪_B`, this puts
the global elements `q(S)` into the stage with the generating family untouched; and the second
item is exactly what the `p`-th-power route of the implementation notes could not deliver for a
field containing a prescribed element.

**This is Brian Nugent's repair of the λ-choice of Stacks 07FH**, and the construction is his.
For each of finitely many field generators `f` of `F₁/k`, clearing denominators in `B` — which is
a quotient of a *localization*, so the relation is an equality in `B` and not merely between
residues — gives `a, s ∈ Λ` with `s ∉ 𝔮` and `q(a) = σ(f)·q(s)`. Put `α = q(s)‾ ≠ 0` and let
`P = p^n ≥ n`. The Frobenius identity `pow_pow_eq_section_pow` gives `q(s)^P = σ(α^P)`, whence
also `q(a·s^{P-1}) = σ(f)·q(s)^P = σ(f·α^P)`. The two global elements `s^P` and `a·s^{P-1}` of `Λ`
therefore have their images in `σ(K)`, and their residues `α^P` and `f·α^P` have ratio `f`; so
`k` adjoined to the residues of the `2s` elements so produced contains every `f`, hence `F₁`,
although the `P`-th powers alone generate only inside `k·K^P`. Carrying the *pair*, whose quotient
recovers `f`, is the new idea. -/
<<<<< END GlobalStage.lean, declaration docstring >>>>>

<<<<< BEGIN GlobalStage.lean, declaration docstring >>>>>
/-- **The approximating subalgebra of Stacks 07FG over a global generating family and with a
globally generated residue field.** Let `k` be a field of characteristic `p > 0`, let `Λ` be a
Noetherian `k`-algebra with `dim_K H₁(L_{K/k}) < ∞` for `K = κ(𝔮)`, let `n ≥ 1` and let `E` be a
finite subset of `B = Λ_𝔮/𝔮^nΛ_𝔮`. Then there are

* a finite family `μ_1, …, μ_r` of elements of `𝔮 ⊆ Λ` whose images generate `𝔪_{Λ_𝔮}`;
* a finite subset `S` of `Λ`;
* an Artinian local `k`-subalgebra `A` of `B` whose residue field is `k(q(w)‾ : w ∈ S)`,

such that `A` contains `E`, the images `q(w)` for `w ∈ S` and the images `q(μ_j)`, `B` is free
over `A`, `A` is essentially of finite type over `k`, and `𝔪_A B = 𝔪_B`.

**This is Brian Nugent's repair of the λ-choice of Stacks 07FH.** The point of the statement is
that both the generating family of `𝔪_B` used to build the stage and the elements whose residues
generate its residue field are *global* — elements of `Λ`, not of `Λ_𝔮` — while the stage still
has all the properties Stacks 07FG asserts. The source's text asks for elements of `Λ` whose
images lie in the approximating subalgebra and whose residue differentials form a basis of
`Ω_{A/𝔪_A ⁄ k}`, and that is false for a general member of the directed family; see the two
counterexamples in the implementation notes, of which the second — `Λ = 𝐅_p[x, y]`, `𝔮 = (x)`,
`n = 2`, `A = k[ε]/(ε²)` embedded by `ε ↦ x/y` — is Nugent's and shows that no regular parameter
of `Λ_𝔮` need be found among the elements of `Λ` mapping into `A`. Here `A` is instead *built* so
that the global data is available: the generating family is `q(μ)` once and for all
(`exists_fin_span_eq_maximalIdeal_localization`), which costs nothing because `exists_stage`
proves freeness for an arbitrary generating family whose `b`-coordinates lie in the coefficient
field, a condition monotone in that field; and the coefficient field is pushed up to one generated
by residues of global elements whose images lie in `σ(F)` by
`exists_finset_global_adjoin_residue_eq_section`, which leaves the generating family untouched. -/
<<<<< END GlobalStage.lean, declaration docstring >>>>>

<<<<< BEGIN GlobalStage.lean, declaration docstring >>>>>
/-- **The closing étale step of Stacks 07FH over an approximating subalgebra.** Let `R` be a
Noetherian local ring, let `B` be a local `R`-algebra, flat over `R` and with `𝔪_R B = 𝔪_B`, and
let `A` be a local Artinian `k`-subalgebra of `B` with `𝔪_A B = 𝔪_B`, over which `B` is free and
which contains the image of `R`. If the residue extension `κ(A)/κ(R)` is finite and separable —
presented here as an arbitrary finite separable extension `κ₀ ⊆ κ₁` together with isomorphisms
`κ₀ ≅ κ(R)`, `κ₁ ≅ κ(A)` compatible with the two structure maps — then `R → A` is essentially
smooth.

Three steps. `A` is flat over `R` by `flat_of_free_of_map_maximalIdeal_ne_top`, descending along
the free extension `A → B`. `𝔪_R A = 𝔪_A` by faithfully flat contraction (`ideal_eq_of_map_eq`)
from `𝔪_R B = 𝔪_B = 𝔪_A B`. And `A` is finite over `R` by Lemma [stacks, 07DT](1)
(`finite_iff_residue_finite`), the residue extension being finite. Lemma [stacks, 00U6] then
applies, through `isEssentiallySmooth_of_finite_flat`. -/
<<<<< END GlobalStage.lean, declaration docstring >>>>>

<<<<< BEGIN GlobalStage.lean, declaration docstring >>>>>
/-- **Clauses (2) and (3) of Stacks 07FH out of a global stage.** Given the data produced by
`exists_global_stage_primePowerQuotient` — a global family `μ` generating `𝔪_{Λ_𝔮}`, a global
finite set `S`, and the stage `A ⊆ B = Λ_𝔮/𝔮^nΛ_𝔮` with residue field `F = k(q(w)‾ : w ∈ S)`
containing `E`, `q(S)` and `q(μ)` — the source's closing argument goes through.

Clause (1) over the copy `G ⊆ κ(𝔮)` of `F`
(`exists_mvPolynomial_flat_localization_of_intermediateField`, run with the second block of
variables drawn from `μ`) gives `φ : k[y_1, …, y_m] → Λ` with `𝔭Λ_𝔮 = 𝔮Λ_𝔮`, with
`k[y]_𝔭 → Λ_𝔮` flat and with `G/κ(𝔭)` finite separable. Every variable is sent into
`S ∪ range μ`, so `q(φ(f)) ∈ A` for every polynomial `f`; and a denominator `q(φ(s))` with
`s ∉ 𝔭` is a unit *in the stage*, because the stage is local and the element lies outside its
maximal ideal. So the induced map `u : k[y]_𝔭/𝔭^n → B` factors through `A`
(`mem_subalgebra_of_isLocalization`), and `isEssentiallySmooth_codRestrict_of_free` closes with
Lemma [stacks, 00U6]. -/
<<<<< END GlobalStage.lean, declaration docstring >>>>>

<<<<< BEGIN GlobalStage.lean, declaration docstring >>>>>
/-- Finiteness of `H₁(L_{κ(𝔮)⁄k})` in the setting of Stacks 07FH, read on the residue field of
`Λ_𝔮/𝔮^nΛ_𝔮`. -/
<<<<< END GlobalStage.lean, declaration docstring >>>>>

<<<<< BEGIN GlobalStage.lean, declaration docstring >>>>>
/-- **Stacks 07FH, all three clauses, in the generality of the tag.** Let `k` be a field of
characteristic `p > 0`, let `Λ` be a Noetherian geometrically regular `k`-algebra, let `𝔮` be a
prime of `Λ`, let `n ≥ 1` and let `E` be a finite subset of `Λ̄ = Λ_𝔮/𝔮^nΛ_𝔮`. Then there are
`m ≥ 0` and a `k`-algebra map `φ : k[y_1, …, y_m] → Λ` such that, with `𝔭 = φ^{-1}(𝔮)`:

* `𝔭 Λ_𝔮 = 𝔮 Λ_𝔮` and the induced local map `g : k[y_1, …, y_m]_𝔭 → Λ_𝔮` is flat — clause (1);
* the map `u : k[y_1, …, y_m]_𝔭/𝔭^n → Λ̄` induced by `g` factors through a local Artinian
  subring `D` of `Λ̄` as an essentially smooth map `a` followed by the inclusion of `D`, which is
  flat — clause (2);
* `E ⊆ D` — clause (3).

No hypothesis is placed on `κ(𝔮)`. **The proof of clause (3) is Brian Nugent's**: see
`exists_global_stage_primePowerQuotient` for his repair of the λ-choice, which the source's text
leaves unjustified and which is false for a general member of the directed family of Stacks 07FG
(two counterexamples are recorded in the implementation notes, the second of them his). The two
ingredients are that the generating family of `𝔪_Λ̄` used to build the approximating subalgebra
`D` is kept GLOBAL — chosen in `𝔮 ⊆ Λ` once and for all, so that `exists_stage` still grants
freeness and the fibre's regular parameters can be extracted from it as a subfamily by Nakayama —
and that the coefficient field is pushed up to one generated by residues of global elements
`s^P`, `a·s^{P-1}` whose images lie in `σ(F)`, where `σ(f) = q(a)/q(s)` is an exact relation in
`Λ̄` and `P` is a `p`-power at least `n`. The pair `s^P`, `a·s^{P-1}` generates what neither
member does: their residues are `α^P` and `f·α^P`, of ratio `f`. -/
<<<<< END GlobalStage.lean, declaration docstring >>>>>

<<<<< BEGIN GlobalStage.lean, declaration docstring >>>>>
/-- **Stacks 07FH, all three clauses**, repackaged in the shape that Stacks 07FT consumes: the
factorization is given as an equality `D.subtype.comp a = u` of ring maps and the locality and
Artinian-ness of all three rings of the factorization are part of the data.

This is `exists_mvPolynomial_factorization_mem_isEssentiallySmooth_flat_of_charP` with nothing
added; it carries no `@[stacks]` attribute of its own. -/
<<<<< END GlobalStage.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
07FH | undecided | proof-gap | natural | The disputed λ-choice lives in the source's proofs of 07FH and 07FG, neither of which is pasted; the library proves the printed statement in full.

**07FH.** The library proves the printed statement; its complaint is about the proof. "False for a general member" of the 07FG family does not show that the member the source chooses fails, and that proof text is missing. Rendering "essentially smooth" as essentially of finite presentation plus formally smooth is reasonable for local targets. I have not checked whether Stacks defines the term.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
07FH | undecided | proof-gap | natural | The packet omits the printed proof needed to judge the disputed choice, and the library retains all three conclusions.

**07FH.** Failure at an arbitrary stage does not rule out a suitable later stage. The printed argument and the relevant statement of 07FG are absent, so one cannot check what licenses the choice of \(\lambda\). The described repair preserves the finite-subset condition without restricting the residue field.
<<<<< END Reader B >>>>>
