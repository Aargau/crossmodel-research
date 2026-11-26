# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0E30, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Reader A could not decide because the printed proof and the lemma it applies (tag 0E2N) were not pasted. They are pasted now. Is the printed proof's use of that lemma invalid, as the library says, and is the printed statement itself still true?

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0E30, and what the library proves instead. Say whether the documentation
makes this claim about 0E30 itself or about a neighbouring tag.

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

    0E30 | VERDICT | KIND | one sentence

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

## Tag 0E30 (duality-lemma-relative-dualizing-composition)

<<<<< BEGIN Stacks text as printed, tag 0E30 >>>>>
\begin{lemma}
\label{lemma-relative-dualizing-composition}
Let $f : Y \to X$ and $X \to S$ be morphisms of schemes
which are flat and of finite presentation.
Let $(K, \xi)$ and $(M, \eta)$
be a relative dualizing complex for $X \to S$ and $Y \to X$.
Set $E = M \otimes_{\mathcal{O}_Y}^\mathbf{L} Lf^*K$.
Then $(E, \zeta)$ is a relative dualizing complex for $Y \to S$ for
a suitable $\zeta$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E30 >>>>>

<<<<< BEGIN opening of the section that contains tag 0E30 >>>>>
\section{Relative dualizing complexes}
\label{section-relative-dualizing-complexes}

\noindent
For a proper, flat morphism of finite presentation we have a
rigid relative dualizing complex, see
Remark \ref{remark-relative-dualizing-complex} and
Lemma \ref{lemma-van-den-bergh}. For a separated and finite type
morphism $f : X \to Y$ of Noetherian schemes, we can consider
$f^!\mathcal{O}_Y$. In this section we define relative dualizing complexes
for morphisms which are flat and locally of finite presentation
(but not necessarily quasi-separated or quasi-compact) between
schemes (not necessarily locally Noetherian).
We show such complexes exist, are unique up to unique
isomorphism, and agree with the cases mentioned above.
Before reading this section, please read
Dualizing Complexes, Section
\ref{dualizing-section-relative-dualizing-complexes}.
<<<<< END opening of the section that contains tag 0E30 >>>>>

<<<<< BEGIN library documentation on tag 0E30, from RelativeDualizingComplexComposite.lean, module docstring (excerpt) >>>>>
tacks 0E2T). Then `E = M ⊗ᴸ_{𝒪_Y} Lf^*K` is the first component of a relative dualizing complex `(E, ζ)` for `f ≫ g` (Stacks 0E30), on the diagonal open `W' ⊆ Y ×_S Y` built from those of `g` and `f` in `StacksFrontier.AlgebraicGeometry.Duality.RelativeDualizingComplexCompositeDiagonal`. ## The proof * `E` is `S`-perfect: `AlgebraicGeometry.Scheme.Hom.isPerfectRelativeTo_comp_derivedTensor_of_stalkBound` together with the pointwise bound `AlgebraicGeometry.Scheme.Hom.relativeStalkTensorBound` (the stalk of `M ⊗ᴸ Lf^*K` is `M_y ⊗ᴸ_{𝒪_{X,x}} K_x`, and Stacks 0B66). * `R ℰom(𝒪_V, L pr₁^*E|_{W'}) ≅ L pr₁^*M|_V` (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.nonempty_compExactSupport_iso_of_isIso_diagonal`), from the invertibility of the diagonal of Stacks 0BYS at `(L pr₁^*M|_{W'}, L(f × f)^* L pr₁^*K|_W, δ_*𝒪_V)`. That diagonal is invertible by the relative form of Stacks 0ATN (3) (`isIso_derivedTensorHomDiagonal_derivedPullback_of_locallyHasRelativeTorAmplitudeGE` in `Stacks.Cohomology.DerivedInternalHomPullback`), because `L pr₁^*M|_{W'}` has locally bounded Tor amplitude over `𝒪_W` along `f × f` (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.exists_hasTorAmplitudeOver_compProd`). * Then `R ℰom(𝒪_Y, L pr₁^*E|_{W'}) ≅ 𝒪_Y[0]` by Stacks 0E2I and `η` (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.nonempty_comp_diagonalExactSupport_iso`), and such an isomorphism is induced by a map `ζ : Δ_*𝒪_Y ⟶ L pr₁^*E|_{W'}` (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.exists_isIso_diagonalAction`). ## A gap in the source's proof The source applies Stacks 0E2N on `Y ×_S Y` with tensor factor `Lq^*M`. Stacks 0E2N asks the tensor factor to have Tor amplitude bounded below over `𝒪_{Y ×_S Y}`, and `Lq^*M` need not: for `X = S = Spec k` and `Y = Spec B` with `B` Artinian and not Gorenstein, `M = ω_B`, the module `ω_B ⊗_k B` has infinite Tor dimension over `B ⊗_k B`, since `ω_B` has infinite projective dimension over `B`. What is true, and what the proof here uses, is that `Lq^*M` has Tor amplitude bounded below relative to `f × f`, over `𝒪_{X ×_S X}`; with that hypothesis the diagonal of Stacks 0BYS is still invertible. This is the sheaf-level form of the argument of the algebraic version, Stacks 0E2H, run over `A ⊗_R A` (see `StacksFrontier.RingTheory.Dualizing.RelativeCompositionTorAmplitude`). ## Main results * `AlgebraicGeometry.Scheme.Hom.IsRelativeDualizingComplex.comp`: Stacks 0E30. ## References * [Stacks Project, Lemma 48.28.11 (Tag 0E30)](https://stacks.math.columbia.edu/tag/0E30) * [Stacks Project, Tag 0E2H](https://stacks.math.columbia.edu/tag/0E2H) * [Stacks Project, Tag 0E2N](https://stacks.math.columbia.edu/tag/0E2N) -/
<<<<< END library documentation on tag 0E30, from RelativeDualizingComplexComposite.lean, module docstring (excerpt) >>>>>

# 2. The printed proof of 0E30

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Using Lemma \ref{lemma-relative-dualizing-complex-algebra}
and the algebraic version of this lemma (Dualizing Complexes, Lemma
\ref{dualizing-lemma-relative-dualizing-composition})
we see that $E$
is affine locally the first component of a relative dualizing complex.
In particular we see that $E$
is $S$-perfect since this may be checked affine locally, see
Derived Categories of Schemes, Lemma
\ref{perfect-lemma-affine-locally-rel-perfect}.

\medskip\noindent
Let us first prove the existence of $\zeta$ in case the
morphisms $X \to S$ and $Y \to X$ are separated so that
$\Delta_{X/S}$, $\Delta_{Y/X}$, and $\Delta_{Y/S}$
are closed immersions. Consider the following diagram
$$
\xymatrix{
& & Y \ar@{=}[r] & Y \ar[d]^f \\
Y \ar[r]_{\Delta_{Y/X}} &
Y \times_X Y \ar[d]_m \ar[r]_\delta \ar[ru]_q &
Y \times_S Y \ar[d]^{f \times f} \ar[ru]_p & X\\
& X \ar[r]^{\Delta_{X/S}} & X \times_S X \ar[ru]_r
}
$$
where $p$, $q$, $r$ are the first projections.
By Lemma \ref{lemma-sheaf-with-exact-support-internal-home}
we have
$$
R\SheafHom_{\mathcal{O}_{Y \times_S Y}}(
\Delta_{Y/S, *}\mathcal{O}_Y, Lp^*E) =
R\delta_*\left(R\SheafHom_{\mathcal{O}_{Y \times_X Y}}(
\Delta_{Y/X, *}\mathcal{O}_Y,
R\SheafHom(\mathcal{O}_{Y \times_X Y}, Lp^*E))\right)
$$
By Lemma \ref{lemma-sheaf-with-exact-support-tensor} we have
$$
R\SheafHom(\mathcal{O}_{Y \times_X Y}, Lp^*E) =
R\SheafHom(\mathcal{O}_{Y \times_X Y}, L(f \times f)^*Lr^*K)
\otimes_{\mathcal{O}_{Y \times_S Y}}^\mathbf{L} Lq^*M
$$
By Lemma \ref{lemma-flat-bc-sheaf-with-exact-support} we have
$$
R\SheafHom(\mathcal{O}_{Y \times_X Y}, L(f \times f)^*Lr^*K) =
Lm^*R\SheafHom(\mathcal{O}_X, Lr^*K)
$$
The last expression is isomorphic (via $\xi$) to
$Lm^*\mathcal{O}_X = \mathcal{O}_{Y \times_X Y}$.
Hence the expression preceding is isomorphic to
$Lq^*M$. Hence
$$
R\SheafHom_{\mathcal{O}_{Y \times_S Y}}(
\Delta_{Y/S, *}\mathcal{O}_Y, Lp^*E) =
R\delta_*\left(R\SheafHom_{\mathcal{O}_{Y \times_X Y}}(
\Delta_{Y/X, *}\mathcal{O}_Y, Lq^*M)\right)
$$
The material inside the parentheses is isomorphic to
$\Delta_{Y/X, *}*\mathcal{O}_X$ via $\eta$.
This finishes the proof in the separated case.

\medskip\noindent
In the general case we choose an open $W \subset X \times_S X$
such that $\Delta_{X/S}$ factors through a closed immersion
$\Delta : X \to W$ and we choose an open $V \subset Y \times_X Y$
such that $\Delta_{Y/X}$ factors through a closed immersion
$\Delta' : Y \to V$. Finally, choose an open
$W' \subset Y \times_S Y$ whose intersection with $Y \times_X Y$
gives $V$ and which maps into $W$. Then we consider the diagram
$$
\xymatrix{
& & Y \ar@{=}[r] & Y \ar[d]^f \\
Y \ar[r]_{\Delta'} &
V \ar[d]_m \ar[r]_\delta \ar[ru]_q &
W' \ar[d]^{f \times f} \ar[ru]_p & X\\
& X \ar[r]^\Delta & W \ar[ru]_r
}
$$
and we use exactly the same argument as before.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0E2N (duality-lemma-sheaf-with-exact-support-tensor) >>>>>
\begin{lemma}
\label{lemma-sheaf-with-exact-support-tensor}
Let $i : Z \to X$ be a pseudo-coherent closed immersion of schemes.
Let $M \in D_\QCoh(\mathcal{O}_X)$ locally have tor-amplitude in $[a, \infty)$.
Let $K \in D_\QCoh^+(\mathcal{O}_X)$. Then there is a canonical isomorphism
$$
R\SheafHom(\mathcal{O}_Z, K) \otimes_{\mathcal{O}_Z}^\mathbf{L} Li^*M =
R\SheafHom(\mathcal{O}_Z, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)
$$
in $D(\mathcal{O}_Z)$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E2N >>>>>

<<<<< BEGIN Stacks text as printed, tag 0E2U (duality-lemma-relative-dualizing-complex-algebra) >>>>>
\begin{lemma}
\label{lemma-relative-dualizing-complex-algebra}
Let $X \to S$ be a morphism of schemes which is flat and
locally of finite presentation. Let $(K, \xi)$ be a relative
dualizing complex. Then for any commutative diagram
$$
\xymatrix{
\Spec(A) \ar[d] \ar[r] & X \ar[d] \\
\Spec(R) \ar[r] & S
}
$$
whose horizontal arrows are open immersions, the
restriction of $K$ to $\Spec(A)$ corresponds via
Derived Categories of Schemes, Lemma
\ref{perfect-lemma-affine-compare-bounded}
to a relative dualizing complex for $R \to A$
in the sense of Dualizing Complexes, Definition
\ref{dualizing-definition-relative-dualizing-complex}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E2U >>>>>

<<<<< BEGIN Stacks text as printed, tag 0E2H (dualizing-lemma-relative-dualizing-composition) >>>>>
\begin{lemma}
\label{lemma-relative-dualizing-composition}
Let $R \to A \to B$ be a ring maps which are flat and of finite presentation.
Let $K_{A/R}$ and $K_{B/A}$ be relative dualizing complexes for $R \to A$
and $A \to B$. Then $K = K_{A/R} \otimes_A^\mathbf{L} K_{B/A}$
is a relative dualizing complex for $R \to B$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E2H >>>>>

<<<<< BEGIN Stacks text as printed, tag 0DI2 (perfect-lemma-affine-locally-rel-perfect) >>>>>
\begin{lemma}
\label{lemma-affine-locally-rel-perfect}
Let $f : X \to S$ be a morphism of schemes which is flat and
locally of finite presentation. Let $E$ be an object of
$D_\QCoh(\mathcal{O}_X)$. The following are equivalent
\begin{enumerate}
\item $E$ is $S$-perfect,
\item for any affine open $U \subset X$ mapping into an affine open
$V \subset S$ the complex $R\Gamma(U, E)$ is $\mathcal{O}_S(V)$-perfect.
\item there exists an affine open covering $S = \bigcup V_i$
and for each $i$ an affine open covering $f^{-1}(V_i) = \bigcup U_{ij}$
such that the complex $R\Gamma(U_{ij}, E)$ is $\mathcal{O}_S(V_i)$-perfect.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DI2 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0E2I (duality-lemma-sheaf-with-exact-support-internal-home) >>>>>
\begin{lemma}
\label{lemma-sheaf-with-exact-support-internal-home}
With notation as above. For $M \in D(\mathcal{O}_Z)$ we have
$$
R\SheafHom_{\mathcal{O}_X}(Ri_*M, K) =
Ri_*R\SheafHom_{\mathcal{O}_Z}(M, R\SheafHom(\mathcal{O}_Z, K))
$$
in $D(\mathcal{O}_Z)$ for all $K$ in $D(\mathcal{O}_X)$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E2I >>>>>

<<<<< BEGIN Stacks text as printed, tag 0E2M (duality-lemma-flat-bc-sheaf-with-exact-support) >>>>>
\begin{lemma}
\label{lemma-flat-bc-sheaf-with-exact-support}
In the situation above, assume $f$ is flat and $i$ pseudo-coherent.
Then (\ref{equation-base-change-exact-support}) is an isomorphism
for $K$ in $D^+_\QCoh(\mathcal{O}_X)$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E2M >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN RelativeDualizingComplexComposite.lean, module docstring >>>>>
/-!
# Composition of relative dualizing complexes

Let `f : Y ⟶ X` and `g : X ⟶ S` be flat and locally of finite presentation, and let `(K, ξ)` and
`(M, η)` be relative dualizing complexes for `g` and `f` (Stacks 0E2T). Then
`E = M ⊗ᴸ_{𝒪_Y} Lf^*K` is the first component of a relative dualizing complex `(E, ζ)` for
`f ≫ g` (Stacks 0E30), on the diagonal open `W' ⊆ Y ×_S Y` built from those of `g` and `f` in
`StacksFrontier.AlgebraicGeometry.Duality.RelativeDualizingComplexCompositeDiagonal`.

## The proof

* `E` is `S`-perfect:
  `AlgebraicGeometry.Scheme.Hom.isPerfectRelativeTo_comp_derivedTensor_of_stalkBound` together with
  the pointwise bound `AlgebraicGeometry.Scheme.Hom.relativeStalkTensorBound` (the stalk of
  `M ⊗ᴸ Lf^*K` is `M_y ⊗ᴸ_{𝒪_{X,x}} K_x`, and Stacks 0B66).
* `R ℰom(𝒪_V, L pr₁^*E|_{W'}) ≅ L pr₁^*M|_V`
  (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.nonempty_compExactSupport_iso_of_isIso_diagonal`),
  from the invertibility of the diagonal of Stacks 0BYS at
  `(L pr₁^*M|_{W'}, L(f × f)^* L pr₁^*K|_W, δ_*𝒪_V)`. That diagonal is invertible by the relative
  form of Stacks 0ATN (3)
  (`isIso_derivedTensorHomDiagonal_derivedPullback_of_locallyHasRelativeTorAmplitudeGE` in
  `Stacks.Cohomology.DerivedInternalHomPullback`), because `L pr₁^*M|_{W'}` has locally bounded Tor
  amplitude over `𝒪_W` along `f × f`
  (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.exists_hasTorAmplitudeOver_compProd`).
* Then `R ℰom(𝒪_Y, L pr₁^*E|_{W'}) ≅ 𝒪_Y[0]` by Stacks 0E2I and `η`
  (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.nonempty_comp_diagonalExactSupport_iso`), and such
  an isomorphism is induced by a map `ζ : Δ_*𝒪_Y ⟶ L pr₁^*E|_{W'}`
  (`AlgebraicGeometry.Scheme.Hom.DiagonalOpen.exists_isIso_diagonalAction`).

## A gap in the source's proof

The source applies Stacks 0E2N on `Y ×_S Y` with tensor factor `Lq^*M`. Stacks 0E2N asks the
tensor factor to have Tor amplitude bounded below over `𝒪_{Y ×_S Y}`, and `Lq^*M` need not:
for `X = S = Spec k` and `Y = Spec B` with `B` Artinian and not Gorenstein, `M = ω_B`, the module
`ω_B ⊗_k B` has infinite Tor dimension over `B ⊗_k B`, since `ω_B` has infinite projective
dimension over `B`. What is true, and what the proof here uses, is that `Lq^*M` has Tor amplitude
bounded below relative to `f × f`, over `𝒪_{X ×_S X}`; with that hypothesis the diagonal of
Stacks 0BYS is still invertible. This is the sheaf-level form of the argument of the algebraic
version, Stacks 0E2H, run over `A ⊗_R A` (see
`StacksFrontier.RingTheory.Dualizing.RelativeCompositionTorAmplitude`).

## Main results

* `AlgebraicGeometry.Scheme.Hom.IsRelativeDualizingComplex.comp`: Stacks 0E30.

## References

* [Stacks Project, Lemma 48.28.11 (Tag 0E30)](https://stacks.math.columbia.edu/tag/0E30)
* [Stacks Project, Tag 0E2H](https://stacks.math.columbia.edu/tag/0E2H)
* [Stacks Project, Tag 0E2N](https://stacks.math.columbia.edu/tag/0E2N)
-/
<<<<< END RelativeDualizingComplexComposite.lean, module docstring >>>>>

<<<<< BEGIN RelativeDualizingComplexComposite.lean, declaration docstring >>>>>
/-- **Stacks 0E30.** Let `f : Y ⟶ X` and `g : X ⟶ S` be flat and locally of finite
presentation, and let `(K, ξ)` and `(M, η)` be relative dualizing complexes for `g` and `f`.
Then `(M ⊗ᴸ Lf^*K, ζ)` is a relative dualizing complex for `f ≫ g`, for a suitable `ζ`, on the
diagonal open `W' = Dg.comp Df` of the source's proof.

The source's proof applies Stacks 0E2N with tensor factor `Lq^*M` over `𝒪_{Y ×_S Y}`, which
needs Tor amplitude of `Lq^*M` over `𝒪_{Y ×_S Y}`; this fails for `X = S = Spec k`,
`Y = Spec B`, `B` Artinian non-Gorenstein, `M = ω_B`. The proof here uses instead the Tor
amplitude of `Lq^*M` relative to `f × f`, as the algebraic version 0E2H does over `A ⊗_R A`. -/
<<<<< END RelativeDualizingComplexComposite.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0E30 | undecided | proof-gap | The statement is kept and the Tor computation is correct, but the printed proof and Tag 0E2N are not in the packet, so the alleged misapplication cannot be confirmed.

**0E30.** Verified: Tor over B⊗B of ω_B ⊗_k B against N₁ ⊗_k N₂ is Tor^B(ω_B, N₁) ⊗ N₂, unbounded unless ω_B is free, i.e. B Gorenstein. The example satisfies the lemma's hypotheses. Missing: the printed proof and the hypotheses of 0E2N. My recollection (tor-amplitude in [a, ∞) required, applied to the pullback of M) agrees with the library, but it is memory.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0E30 | stands | proof-gap | The tensor factor in the reported application of 0E2N can have infinite absolute Tor dimension.

**0E30.** Take \(B=k[u,v]/(u,v)^2\). Its dualizing module \(\omega_B\) has infinite projective dimension since \(B\) is Artinian local and non-Gorenstein. Restriction along \(B\to B\otimes_k B\) preserves projectives and takes \(\omega_B\otimes_k B\) to a direct sum of copies of \(\omega_B\). This verifies the obstruction. The precise invocation of 0E2N is reported only in the documentation.
<<<<< END Reader B >>>>>
