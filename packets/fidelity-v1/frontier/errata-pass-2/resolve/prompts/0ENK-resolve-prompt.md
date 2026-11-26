# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0ENK, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the printed proof of 0ENK leaves unchecked that the map it constructs does not depend on the chosen elementary etale neighbourhood, and if so whether that is a gap or a routine verification the source may omit.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0ENK, and what the library proves instead. Say whether the documentation
makes this claim about 0ENK itself or about a neighbouring tag.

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

    0ENK | VERDICT | KIND | CORRECTION | one sentence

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

## Tag 0ENK (spaces-over-fields-lemma-order-vanishing)

<<<<< BEGIN Stacks text as printed, tag 0ENK >>>>>
\begin{lemma}
\label{lemma-order-vanishing}
Let $S$ be a scheme. Let $X$ be a locally Noetherian integral algebraic space
over $S$. Let $Z \subset X$ be a prime divisor and let $\xi \in |Z|$ be
the generic point. Then the henselian local ring $\mathcal{O}_{X, \xi}^h$
is a reduced $1$-dimensional Noetherian local ring and
there is a canonical injective map
$$
R(X) \longrightarrow Q(\mathcal{O}_{X, \xi}^h)
$$
from the function field $R(X)$ of $X$ into the total ring of fractions.
\end{lemma}
<<<<< END Stacks text as printed, tag 0ENK >>>>>

<<<<< BEGIN opening of the section that contains tag 0ENK >>>>>
\section{Weil divisors}
\label{section-Weil-divisors}

\noindent
This section is the analogue of Divisors, Section
\ref{divisors-section-Weil-divisors}.

\medskip\noindent
We will introduce Weil divisors and rational equivalence of Weil
divisors for locally Noetherian integral algebraic spaces.
Since we are not assuming our algebraic spaces are quasi-compact we have
to be a little careful when defining Weil divisors. We have to allow
infinite sums of prime divisors because a rational function may have
infinitely many poles for example. In the quasi-compact case our
Weil divisors are finite sums as usual. Here is a basic lemma we will
often use to prove collections of closed subspaces are locally finite.
<<<<< END opening of the section that contains tag 0ENK >>>>>

<<<<< BEGIN library documentation on tag 0ENK, from PrimeDivisorFunctionFieldChartIndependence.lean, comment on the tag attribute (excerpt) >>>>>
independence of the canonical map R(X) → Q(𝒪^h_{X, ξ}) of the affine elementary étale neighbourhood used to compute it -- a verification the source omits
<<<<< END library documentation on tag 0ENK, from PrimeDivisorFunctionFieldChartIndependence.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0ENK, from PrimeDivisorFunctionFieldChartIndependence.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0ENK, computed on an arbitrary affine chart.** The canonical map from the function field of a decent, locally Noetherian, integral algebraic space into the total ring of fractions of the henselian local ring at the generic point of a prime divisor is computed on *any* affine elementary étale neighbourhood of that generic point, not only on the chart of Stacks 0BBP which defines it. -/
<<<<< END library documentation on tag 0ENK, from PrimeDivisorFunctionFieldChartIndependence.lean, declaration docstring (excerpt) >>>>>

# 2. The printed proof of 0ENK

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
We will use the results of Decent Spaces, Section
\ref{decent-spaces-section-residue-fields-henselian-local-rings}.
Let $(U, u) \to (X, \xi)$ be an elementary \'etale neighbourhood.
Observe that $U$ is locally Noetherian and reduced.
Thus $\mathcal{O}_{U, u}$ is a $1$-dimensional
(by our definition of prime divisors)
reduced Noetherian ring.
After replacing $U$ by an affine open neighbourhood of $u$
we may assume $U$ is Noetherian and affine.
After replacing $U$ by a smaller open, we may assume every irreducible
component of $U$ passes through $u$.
Since $U \to X$ is open and $X$ irreducible, $U \to X$ is dominant.
Hence we obtain a ring map $R(X) \to R(U)$ by composing rational maps, see
Morphisms of Spaces, Section \ref{spaces-morphisms-section-rational-maps}.
Since $R(X)$ is a field, this map is injective.
By our choice of $U$ we see that $R(U)$ is the total quotient
ring $Q(\mathcal{O}_{U, u})$, see
Morphisms, Lemma \ref{morphisms-lemma-integral-scheme-rational-functions}
and
Algebra, Lemma \ref{algebra-lemma-total-ring-fractions-no-embedded-points}.

\medskip\noindent
At this point we have proved all the statements in the lemma with
$\mathcal{O}_{U, u}$ in stead of $\mathcal{O}_{X, \xi}^h$.
However, $\mathcal{O}_{X, \xi}^h$ is the henselization of
$\mathcal{O}_{U, u}$. Thus $\mathcal{O}_{X, \xi}^h$ is a $1$-dimensional
reduced Noetherian ring, see
More on Algebra, Lemmas
\ref{more-algebra-lemma-henselization-reduced},
\ref{more-algebra-lemma-henselization-dimension}, and
\ref{more-algebra-lemma-henselization-noetherian}.
Since $\mathcal{O}_{U, u} \to \mathcal{O}_{X, \xi}^h$ is
faithfully flat by More on Algebra, Lemma
\ref{more-algebra-lemma-dumb-properties-henselization}
it sends nonzerodivisors to nonzerodivisors.
Therefore we obtain a canonical map
$Q(\mathcal{O}_{U, u}) \to Q(\mathcal{O}_{X, \xi}^h)$
and we obtain our map.
We omit the verification that the map is independent of
the choice of $(U, u) \to (X, x)$; a slightly better
approach would be to first observe that
$\colim Q(\mathcal{O}_{U, u}) = Q(\mathcal{O}_{X, \xi}^h)$.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0BBP (decent-spaces-lemma-decent-space-elementary-etale-neighbourhood) >>>>>
\begin{lemma}
\label{lemma-decent-space-elementary-etale-neighbourhood}
Let $S$ be a scheme. Let $X$ be a decent algebraic space over $S$.
For every point $x \in |X|$ there exists an \'etale morphism
$$
(U, u) \longrightarrow (X, x)
$$
where $U$ is an affine scheme, $u$ is the only point of $U$ lying
over $x$, and the induced homomorphism $\kappa(x) \to \kappa(u)$
is an isomorphism.
\end{lemma}
<<<<< END Stacks text as printed, tag 0BBP >>>>>

<<<<< BEGIN Stacks text as printed, tag 01RV (morphisms-lemma-integral-scheme-rational-functions) >>>>>
\begin{lemma}
\label{lemma-integral-scheme-rational-functions}
Let $X$ be a scheme with finitely many irreducible components
$X_1, \ldots, X_n$. If $\eta_i \in X_i$ is the generic point, then
$$
R(X) = \mathcal{O}_{X, \eta_1} \times \ldots \times \mathcal{O}_{X, \eta_n}
$$
If $X$ is reduced this is equal to $\prod \kappa(\eta_i)$.
If $X$ is integral then $R(X) = \mathcal{O}_{X, \eta} = \kappa(\eta)$
is a field.
\end{lemma}
<<<<< END Stacks text as printed, tag 01RV >>>>>

<<<<< BEGIN Stacks text as printed, tag 02LX (algebra-lemma-total-ring-fractions-no-embedded-points) >>>>>
\begin{lemma}
\label{lemma-total-ring-fractions-no-embedded-points}
Let $R$ be a ring.
Assume that $R$ has finitely many minimal primes
$\mathfrak q_1, \ldots, \mathfrak q_t$, and that
$\mathfrak q_1 \cup \ldots \cup \mathfrak q_t$ is the set
of zerodivisors of $R$.
Then the total ring of fractions $Q(R)$ is equal to
$R_{\mathfrak q_1} \times \ldots \times R_{\mathfrak q_t}$.
\end{lemma}
<<<<< END Stacks text as printed, tag 02LX >>>>>

<<<<< BEGIN Stacks text as printed, tag 06DH (more-algebra-lemma-henselization-reduced) >>>>>
\begin{lemma}
\label{lemma-henselization-reduced}
\begin{slogan}
Reducedness passes to the (strict) henselization.
\end{slogan}
Let $R$ be a local ring.
The following are equivalent: $R$ is reduced,
the henselization $R^h$ of $R$ is reduced, and
the strict henselization $R^{sh}$ of $R$ is reduced.
\end{lemma}
<<<<< END Stacks text as printed, tag 06DH >>>>>

<<<<< BEGIN Stacks text as printed, tag 06LK (more-algebra-lemma-henselization-dimension) >>>>>
\begin{lemma}
\label{lemma-henselization-dimension}
Given any local ring $R$ we have $\dim(R) = \dim(R^h) = \dim(R^{sh})$.
\end{lemma}
<<<<< END Stacks text as printed, tag 06LK >>>>>

<<<<< BEGIN Stacks text as printed, tag 06LJ (more-algebra-lemma-henselization-noetherian) >>>>>
\begin{lemma}
\label{lemma-henselization-noetherian}
\begin{reference}
\cite[IV, Theorem 18.6.6 and Proposition 18.8.8]{EGA}
\end{reference}
Let $R$ be a local ring. The following are equivalent
\begin{enumerate}
\item $R$ is Noetherian,
\item $R^h$ is Noetherian, and
\item $R^{sh}$ is Noetherian.
\end{enumerate}
In this case we have
\begin{enumerate}
\item[(a)] $(R^h)^\wedge$ and $(R^{sh})^\wedge$ are Noetherian complete
local rings,
\item[(b)] $R^\wedge \to (R^h)^\wedge$ is an isomorphism,
\item[(c)] $R^h \to (R^h)^\wedge$ and $R^{sh} \to (R^{sh})^\wedge$ are flat,
\item[(d)] $R^\wedge \to (R^{sh})^\wedge$ is formally smooth in
the $\mathfrak m_{(R^{sh})^\wedge}$-adic topology,
\item[(e)] $(R^\wedge)^{sh} = R^\wedge \otimes_{R^h} R^{sh}$, and
\item[(f)] $((R^\wedge)^{sh})^\wedge = (R^{sh})^\wedge$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 06LJ >>>>>

<<<<< BEGIN Stacks text as printed, tag 07QM (more-algebra-lemma-dumb-properties-henselization) >>>>>
\begin{lemma}
\label{lemma-dumb-properties-henselization}
Let $(R, \mathfrak m, \kappa)$ be a local ring. Then we have the following
\begin{enumerate}
\item $R \to R^h \to R^{sh}$ are faithfully flat ring maps,
\item $\mathfrak m R^h = \mathfrak m^h$ and
$\mathfrak m R^{sh} = \mathfrak m^h R^{sh} = \mathfrak m^{sh}$,
\item $R/\mathfrak m^n = R^h/\mathfrak m^nR^h$ for all $n$,
\item there exist elements $x_i \in R^{sh}$ such that
$R^{sh}/\mathfrak m^nR^{sh}$ is a free $R/\mathfrak m^n$-module
on $x_i \bmod \mathfrak m^nR^{sh}$.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 07QM >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN PrimeDivisorFunctionFieldChartIndependence.lean, module docstring >>>>>
/-!
# The embedding of Stacks 0ENK does not depend on the chart

Let `X` be a decent, locally Noetherian, integral algebraic space over a scheme `S`, let
`Z ⊂ X` be a prime divisor with generic point `ξ`, and let `(U, u)` be an elementary étale
neighbourhood of `ξ` whose scheme is affine. Pulling a rational function of `X` back to
`Q(Γ(U, 𝒪_U))` and pushing it along `Γ(U, 𝒪_U) → 𝒪^h_{X, ξ}` gives the canonical map
`R(X) → Q(𝒪^h_{X, ξ})` of Stacks 0ENK, whatever affine `U` is used — in particular, the chosen
chart `AlgebraicGeometry.Space.PrimeDivisor.genericChart` may be replaced by any other affine
elementary étale neighbourhood of `ξ`.

For a morphism `V → U` of elementary étale neighbourhoods with both schemes affine this is
`AlgebraicGeometry.Space.rationalFunctionsToTotalFractionRing_comp_eq`, whose compatibility
hypothesis is the naturality of the canonical map of Stacks 0EMY in the neighbourhood,
`AlgebraicGeometry.Space.stalkToHenselianLocalRing_naturality`. Two affine neighbourhoods are
refined by a common affine one by Stacks 0BGV, which reduces the general case to that one.

## Main results

* `AlgebraicGeometry.Space.neighborhoodStalkMap_germ_top`: the germ at the marked point of a
  global section moves along a morphism of elementary étale neighbourhoods.
* `PrimeDivisor.neighborhoodSectionsToGenericHenselianLocalRing_naturality`: the map from global
  sections into the henselian local ring is compatible with every morphism of elementary étale
  neighbourhoods.
* `AlgebraicGeometry.Space.PrimeDivisor.neighborhoodTotalFractionRingToGeneric_pullback_eq`: the
  canonical map of Stacks 0ENK is computed on any affine elementary étale neighbourhood of the
  generic point of the prime divisor.

## References

* [Stacks Project, Tag 0BGV](https://stacks.math.columbia.edu/tag/0BGV)
* [Stacks Project, Tag 0EMY](https://stacks.math.columbia.edu/tag/0EMY)
* [Stacks Project, Tag 0ENK](https://stacks.math.columbia.edu/tag/0ENK)
* [Stacks Project, Tag 0ENM](https://stacks.math.columbia.edu/tag/0ENM)
-/
<<<<< END PrimeDivisorFunctionFieldChartIndependence.lean, module docstring >>>>>

<<<<< BEGIN PrimeDivisorFunctionFieldChartIndependence.lean, declaration docstring >>>>>
/-- **Stacks 0ENK, computed on an arbitrary affine chart.** The canonical map from the function
field of a decent, locally Noetherian, integral algebraic space into the total ring of fractions
of the henselian local ring at the generic point of a prime divisor is computed on *any* affine
elementary étale neighbourhood of that generic point, not only on the chart of Stacks 0BBP which
defines it. -/
<<<<< END PrimeDivisorFunctionFieldChartIndependence.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0ENK | undecided | proof-gap | natural | The excerpt only says the source omits a check that the map does not depend on the chart; the source's proof is not pasted, and no statement is changed.

**0ENK.** "Canonical" already asserts that the map does not depend on the choice. The usual argument (dominate two elementary étale neighbourhoods by a third) is routine, so whether this is a real gap depends on the unpasted proof. The library's "decent" hypothesis is redundant, because Stacks defines integral algebraic spaces to be decent (from memory).
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0ENK | undecided | proof-gap | natural | Chart independence follows by common refinement, but the packet omits the proof whose completeness is at issue.

**0ENK.** Two pointed elementary étale charts admit a common pointed refinement in their fibre product. The restrictions of a rational function agree there, and the refinement maps identify the henselizations. This gives the asserted compatibility. Without the printed proof or its invocation of 0BBP, one cannot tell whether it already uses this functoriality.
<<<<< END Reader B >>>>>
