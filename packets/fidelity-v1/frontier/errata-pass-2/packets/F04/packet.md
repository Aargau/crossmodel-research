# Claimed errors in the Stacks Project: try to defeat each claim

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Below are several tags. For each you get the Stacks statement as printed, the opening of its
section (standing assumptions usually live there), and excerpts of what the library's
documentation says: docstrings, and in places the short comment the library attaches to its
tag attribute. The excerpts are cut from longer text and may begin or end mid-sentence.

Your job is to attack the library's claim, not to agree with it. Things to try on every one:
does a definition or a standing convention of the Stacks Project already exclude the claimed
counterexample? Is the counterexample really an instance of the hypotheses? Does the printed
sentence, read as a mathematician would read it, assert what the library says it asserts? Is
the library's correction the natural one, or a weaker theorem than the source intended? Do the
mathematics yourself where you can; do not fill a gap from memory without saying so.

## Answer format

Start with one line per tag, in the order given, exactly in this form:

    TAG | VERDICT | KIND | CORRECTION | one sentence

VERDICT is about the alleged error. It is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it cannot be decided from what is pasted; say what is missing;
- `not-a-claim`: the excerpts do not actually say the source is wrong about this tag (for
  example they say no correction is needed, or the remark concerns a different tag, or the
  library's own earlier statement).

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

CORRECTION is a separate verdict on what the library proves instead, whatever the first
verdict was. It is one of:

- `natural`: the library's statement, as far as the excerpts describe it, is the right repair
  (or is simply what the source means);
- `weaker`: it is true but gives up more than the fault requires, or more than the source
  intended;
- `wrong`: the library's statement is itself false, or does not repair the fault;
- `unclear`: the excerpts do not say enough to judge it;
- `none`: no corrected statement is involved (use this with `not-a-claim`).

After those lines, give for each tag at most 70 words of reasons: the decisive point, and what
you could not check. Where the verdict is `fails`, name the specific error in the library's
claim. Keep the whole answer under about 1,500 words. Do not forecast and do not propose
procedure.

Tags in this packet, in order: 0B5B, 0AIV, 053U, 09R5, 0AIU, 09DY, 0APP, 0B0E, 0AQ8, 0AJI, 0ACA, 0B60, 0AIW

## Tag 0B5B (curves-section-Riemann-Roch)

<<<<< BEGIN Stacks text as printed, tag 0B5B (the tag is a whole section) >>>>>
\section{Riemann-Roch}
\label{section-Riemann-Roch}

\noindent
Let $k$ be a field. Let $X$ be a proper scheme of dimension $\leq 1$
over $k$. In Varieties, Section \ref{varieties-section-divisors-curves}
we have defined the degree of a locally free $\mathcal{O}_X$-module
$\mathcal{E}$ of constant rank by the formula
\begin{equation}
\label{equation-degree}
\deg(\mathcal{E}) =
\chi(X, \mathcal{E}) - \text{rank}(\mathcal{E})\chi(X, \mathcal{O}_X)
\end{equation}
see Varieties, Definition \ref{varieties-definition-degree-invertible-sheaf}.
In the chapter on Chow Homology we defined the first Chern class of
$\mathcal{E}$ as an operation on cycles
(Chow Homology, Section
\ref{chow-section-intersecting-chern-classes}) and we proved that
\begin{equation}
\label{equation-degree-c1}
\deg(\mathcal{E}) = \deg(c_1(\mathcal{E}) \cap [X]_1)
\end{equation}
see Chow Homology, Lemma \ref{chow-lemma-degree-vector-bundle}.
Combining (\ref{equation-degree}) and (\ref{equation-degree-c1})
we obtain our first version of the Riemann-Roch formula
\begin{equation}
\label{equation-rr}
\chi(X, \mathcal{E}) =
\deg(c_1(\mathcal{E}) \cap [X]_1) +
\text{rank}(\mathcal{E})\chi(X, \mathcal{O}_X)
\end{equation}
If $\mathcal{L}$ is an invertible $\mathcal{O}_X$-module, then
we can also consider the numerical intersection
$(\mathcal{L} \cdot X)$ as defined in
Varieties, Definition \ref{varieties-definition-intersection-number}.
However, this does not give anything new as
\begin{equation}
\label{equation-numerical-degree}
(\mathcal{L} \cdot X) = \deg(\mathcal{L})
\end{equation}
by Varieties, Lemma
\ref{varieties-lemma-intersection-numbers-and-degrees-on-curves}. If
$\mathcal{L}$ is ample, then this integer is positive and is
called the degree
\begin{equation}
\label{equation-degree-X}
\deg_\mathcal{L}(X) = (\mathcal{L} \cdot X) = \deg(\mathcal{L})
\end{equation}
of $X$ with respect to $\mathcal{L}$, see
Varieties, Definition \ref{varieties-definition-degree}.

\medskip\noindent
To obtain a true Riemann-Roch theorem we would like to write
$\chi(X, \mathcal{O}_X)$ as the degree of a canonical zero cycle on $X$.
We refer to \cite{F} for a fully general version of this. We will use
duality to get a formula in the case where $X$ is Gorenstein; however,
in some sense this is a cheat (for example because this method cannot
work in higher dimension).

\medskip\noindent
We first use Lemmas \ref{lemma-duality-dim-1} and \ref{lemma-duality-dim-1-CM}
to get a relation between the euler
characteristic of $\mathcal{O}_X$ and the euler characteristic
of the dualizing complex or the dualizing module.

\begin{lemma}
\label{lemma-euler}
Let $X$ be a proper scheme of dimension $\leq 1$ over a field $k$.
With $\omega_X^\bullet$ and $\omega_X$ as in Lemma \ref{lemma-duality-dim-1}
we have
$$
\chi(X, \mathcal{O}_X) = \chi(X, \omega_X^\bullet)
$$
If $X$ is Cohen-Macaulay and equidimensional of dimension $1$, then
$$
\chi(X, \mathcal{O}_X) = - \chi(X, \omega_X)
$$
\end{lemma}

\begin{proof}
We define the right hand side of the first formula as follows:
$$
\chi(X, \omega_X^\bullet) =
\sum\nolimits_{i \in \mathbf{Z}} (-1)^i\dim_k H^i(X, \omega_X^\bullet)
$$
This is well defined because $\omega_X^\bullet$ is in
$D^b_{\textit{Coh}}(\mathcal{O}_X)$, but also because
$$
H^i(X, \omega_X^\bullet) =
\Ext^i(\mathcal{O}_X, \omega_X^\bullet) =
H^{-i}(X, \mathcal{O}_X)
$$
which is always finite dimensional and nonzero only if $i = 0, -1$.
This of course also proves the first formula. The second is a consequence
of the first because $\omega_X^\bullet = \omega_X[1]$ in the CM case, see
Lemma \ref{lemma-duality-dim-1-CM}.
\end{proof}

\noindent
We will use Lemma \ref{lemma-euler} to get the desired formula for
$\chi(X, \mathcal{O}_X)$ in the case that $\omega_X$ is
invertible, i.e., that $X$ is Gorenstein.
The statement is that $-1/2$ of the first Chern class of $\omega_X$
capped with the cycle $[X]_1$ associated to $X$ is a natural zero
cycle on $X$ with half-integer coefficients whose degree is
$\chi(X, \mathcal{O}_X)$.
The occurrence of fractions in the statement of Riemann-Roch cannot
be avoided.

\begin{lemma}[Riemann-Roch]
\label{lemma-rr}
Let $X$ be a proper scheme over a field $k$ which is Gorenstein and
equidimensional of dimension $1$. Let $\omega_X$ be as in
Lemma \ref{lemma-duality-dim-1}. Then
\begin{enumerate}
\item $\omega_X$ is an invertible $\mathcal{O}_X$-module,
\item $\deg(\omega_X) = -2\chi(X, \mathcal{O}_X)$,
\item for a locally free $\mathcal{O}_X$-module $\mathcal{E}$
of constant rank we have
$$
\chi(X, \mathcal{E}) = \deg(\mathcal{E}) -
\textstyle{\frac{1}{2}} \text{rank}(\mathcal{E}) \deg(\omega_X)
$$
and $\dim_k(H^i(X, \mathcal{E})) =
\dim_k(H^{1 - i}(X, \mathcal{E}^\vee \otimes_{\mathcal{O}_X} \omega_X))$
for all $i \in \mathbf{Z}$.
\end{enumerate}
\end{lemma}

\noindent
Nonsingular (normal) curves are Gorenstein, see
Duality for Schemes, Lemma \ref{duality-lemma-regular-gorenstein}.

\begin{proof}
Recall that Gorenstein schemes are Cohen-Macaulay
(Duality for Schemes, Lemma \ref{duality-lemma-gorenstein-CM})
and hence $\omega_X$ is a dualizing module on $X$, see
Lemma \ref{lemma-duality-dim-1-CM}.
It follows more or less from the definition of the Gorenstein property
that the dualizing sheaf is invertible, see
Duality for Schemes, Section \ref{duality-section-gorenstein}.
By (\ref{equation-rr}) applied to $\omega_X$ we have
$$
\chi(X, \omega_X) = 
\deg(c_1(\omega_X) \cap [X]_1) + \chi(X, \mathcal{O}_X)
$$
Combined with Lemma \ref{lemma-euler} this gives
$$
2\chi(X, \mathcal{O}_X) = - \deg(c_1(\omega_X) \cap [X]_1) = - \deg(\omega_X)
$$
the second equality by (\ref{equation-degree-c1}). Putting this back into
(\ref{equation-rr}) for $\mathcal{E}$ gives the displayed formula of the lemma.
The symmetry in dimensions is a consequence of duality for $X$, see
Remark \ref{remark-rework-duality-locally-free}.
\end{proof}
<<<<< END Stacks text as printed, tag 0B5B (the tag is a whole section) >>>>>

<<<<< BEGIN opening of the section that contains tag 0B5B >>>>>
(the tag is the section itself; see above)
<<<<< END opening of the section that contains tag 0B5B >>>>>

<<<<< BEGIN library documentation on tag 0B5B, from RiemannRochSection.lean, module docstring (excerpt) >>>>>
y.eq_invertibleCurveDegree_of_isSelfIntersectionNumber` and `AlgebraicGeometry.isSelfIntersectionNumber_one_iff_of_topologicalKrullDim_eq_one`. The two lemmas of the section, [Stacks, Tag 0BS5] and [Stacks, Tag 0BS6], are also tags of their own. This file formalizes the two mathematical assertions the section makes in its own prose. * `AlgebraicGeometry.selfIntersectionNumber_pos_and_invertibleCurveDegree_pos_of_isAmple`: **"If `𝓛` is ample, then this integer is positive"**, the integer being `(𝓛 · X) = deg(𝓛)`. * `AlgebraicGeometry.curveDegree_dualizingSheafOverField_eq_neg_two_mul_and_chowDegree`: **"`-1/2` of the first Chern class of `ω_X` capped with the cycle `[X]_1` is a zero cycle whose degree is `χ(X, 𝒪_X)`"**, in the case the section names, `ω_X` invertible, read off [Stacks, Tag 0BS5] exactly as the section says it will be. ## The dimension in the positivity claim The section's standing hypothesis is `dim X ≤ 1`, but the positivity claim needs `dim X = 1`, and it is stated so here. At dimension zero it is false: for `X = Spec k` the module `𝓛 = 𝒪_X` is ample (`X` is affine), and `deg(𝒪_X) = χ(X, 𝒪_X) - χ(X, 𝒪_X) = 0` by the defining formula [Stacks, Tag 0BRX]; equally `(𝒪_X · X)`, the linear coefficient of the constant polynomial `n ↦ χ(X, 𝒪_X)`, is `0`. (For empty `X` both are `0` as well.) The section goes on to call this integer `deg_𝓛(X)` by [Stacks, Tag 0BEW], which defines `deg_𝓛(Z)` as `(𝓛^{dim Z} · Z)`; that reading `(𝓛 · X)` presupposes `dim X = 1`, so the corrected hypothesis is the one the section's own notation uses. The proof is [Stacks, Tag 0BEV] at the closed subscheme `X ⊆ X`, transported to `deg(𝓛)` by [Stacks, Tag 0BEY]. ## The Riemann--Roch claim The section says it will "use Lemma [Stacks, Tag 0BS5] to get the desired formula for `χ(X, 𝒪_X)` in the case that `ω_X` is invertible", the formula being that `-½ c₁(ω_X) ∩ [X]_1` has degree `χ(X, 𝒪_X)`. Here `ω_X = H^{-1}(f^×(𝒪_{Spec k}))` is the module of [Stacks, Tag 0BS2], `Stacks.Duality.dualizingSheafOverField`, and "`ω_X` invertible" is the instance argument that it is finite locally free of rank one, which is what `c₁(ω_X)` and `deg(ω_X)` need to be terms at all. Lemma [Stacks, Tag 0BS5] is used in its second form, so the hypotheses are those of that form: `X` Cohen--Macaulay and equidimensional of dimension one. The proof is the section's: [Stacks, Tag 0BS3] gives `ω_X^• ≅ ω_X[1]` (`Stacks.Duality.dualizingSheafShiftOneIsoOfIsCohenMacaulay`), which turns the first formula of [Stacks, Tag 0BS5] into its second, `χ(X, 𝒪_X) = -χ(X, ω_X)` (`AlgebraicGeometry.eulerCharacteristic_unit_eq_neg_eulerCharacteristic_dualizingSheafOverField`); the degree formula [Stacks, Tag 0BRX] then gives `deg(ω_X) = χ(X, ω_X) - χ(X, 𝒪_X) = -2 χ(X, 𝒪_X)`, and [Stacks, Tag 0BRY] identifies `deg(ω_X)` with `deg(c₁(ω_X) ∩ [X]_1)`. Neither the condition `H⁰(X, 𝒪_X) = k` of Situation [Stacks, Tag 0B5D] nor any Gorenstein hypothesis is used. The section glosses "`ω_X` invertible" as "`X` is Gorenstein". The direction "Gorenstein and equidimensional of dimension one implies `ω_X` invertible" is clause (1) of [Stacks, Tag 0BS6], which carries that tag; combined with that clause, the statement he
<<<<< END library documentation on tag 0B5B, from RiemannRochSection.lean, module docstring (excerpt) >>>>>

## Tag 0AIV (formal-spaces-remark-weak-ideals-of-definition)

<<<<< BEGIN Stacks text as printed, tag 0AIV >>>>>
\begin{remark}[Weak ideals of definition]
\label{remark-weak-ideals-of-definition}
Let $\mathfrak X$ be a formal scheme in the sense of McQuillan, see
Remark \ref{remark-mcquillan}. An {\it weak ideal of definition}
for $\mathfrak X$ is an ideal sheaf
$\mathcal{I} \subset \mathcal{O}_\mathfrak X$ such that
for all $\mathfrak U \subset \mathfrak X$ affine formal open subscheme
the ideal
$\mathcal{I}(\mathfrak U) \subset \mathcal{O}_\mathfrak X(\mathfrak U)$
is a weak ideal of definition of the weakly admissible topological ring
$\mathcal{O}_\mathfrak X(\mathfrak U)$.
It suffices to check the condition on the members of an affine open covering.
There is a one-to-one correspondence
$$
\{\text{weak ideals of definition for }\mathfrak X\}
\leftrightarrow
\{\text{thickenings }i : Z \to h_\mathfrak X\text{ as above}\}
$$
This correspondence associates to $\mathcal{I}$ the scheme
$Z = (\mathfrak X, \mathcal{O}_\mathfrak X/\mathcal{I})$
together with the obvious morphism to $\mathfrak X$.
A {\it fundamental system of weak ideals of definition}
is a collection of weak ideals of definition
$\mathcal{I}_\lambda$ such that on every affine open
formal subscheme $\mathfrak U \subset \mathfrak X$ the
ideals
$$
I_\lambda = \mathcal{I}_\lambda(\mathfrak U) \subset
A = \Gamma(\mathfrak U, \mathcal{O}_\mathfrak X)
$$
form a fundamental system of weak ideals of definition of the
weakly admissible topological ring $A$. It suffices to check
on the members of an affine open covering. We conclude that
the formal algebraic space $h_\mathfrak X$ associated to
the McQuillan formal scheme $\mathfrak X$ is a colimit of schemes as
in Lemma \ref{lemma-colimit-is-formal} if and only if
there exists a fundamental system of weak ideals of definition
for $\mathfrak X$.
\end{remark}
<<<<< END Stacks text as printed, tag 0AIV >>>>>

<<<<< BEGIN opening of the section that contains tag 0AIV >>>>>
\section{Colimits of algebraic spaces along thickenings}
\label{section-global-colimits}

\noindent
A special type of formal algebraic space is one which can globally
be written as a cofiltered colimit of algebraic spaces along
thickenings as in the following lemma. We will see later
(in Section \ref{section-quasi-compact-quasi-separated})
that any quasi-compact and quasi-separated formal algebraic space
is such a global colimit.
<<<<< END opening of the section that contains tag 0AIV >>>>>

<<<<< BEGIN library documentation on tag 0AIV, from TwistedDoubleColimit.lean, comment on the tag attribute (excerpt) >>>>>
the statement as printed is false: the if direction, for sectionwise weak ideals of definition, fails for the twisted double, a formal scheme with a fundamental system of (weak) ideals of definition whose functor of points h_𝔛 is not a colimit of schemes as in Lemma 0AIU (colimit in fppf sheaves); the corrected form is McQuillanFormalScheme.isFppfColimitOfThickenings_iff_exists_isFundamentalSystem
<<<<< END library documentation on tag 0AIV, from TwistedDoubleColimit.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIV, from WeakIdealOfDefinitionColimitOnlyIf.lean, comment on the tag attribute (excerpt) >>>>>
the forward direction of the last sentence, as printed, with no extra hypothesis: if h_𝔛 is a colimit of schemes along thickenings as in Lemma 0AIU (colimit in fppf sheaves), then there exists a fundamental system of weak ideals of definition for 𝔛, in the sectionwise sense the source defines, with no condition on its members. The converse fails as printed (not_forall_isFppfColimitOfThickenings_of_exists) and needs the members to be cut out by their sections (isFppfColimitOfThickenings_iff_exists_isFundamentalSystem)
<<<<< END library documentation on tag 0AIV, from WeakIdealOfDefinitionColimitOnlyIf.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIV, from WeakIdealOfDefinitionCoverCounterexample.lean, declaration docstring (excerpt) >>>>>
/-! # The weak ideal of definition condition cannot be checked on an affine open covering **Stacks 0AIV** asserts that an ideal sheaf `ℐ` on a formal scheme `𝔛` in the sense of McQuillan is a weak ideal of definition, meaning that `ℐ(𝔘)` is a weak ideal of definition of `𝒪_𝔛(𝔘)` for every affine formal open `𝔘`, as soon as this holds for the members of one covering of `𝔛` by affine formal opens. As printed this is false, already for a single affine scheme covered by itself. This file gives a witness. Let `R = ℤ₂[ε]` be the dual numbers over the `2`-adic integers, a local ring, and `X = Spec R`, pseudo-discretised. Let `ℐ` be the ideal sheaf of the sections whose germ at the closed point `𝔪` vanishes; over an open missing `𝔪` it is the unit ideal. Every open neighbourhood of the closed point of a local spectrum is everything, so a global section of `ℐ` vanishes on all of `X`: `ℐ(X) = 0`, which is a weak ideal of definition of the discrete ring `R`. The covering of `X` by itself thus satisfies the condition on its member. But over the affine open `D(2)`, which misses `𝔪`, the ideal `ℐ(D(2))` is the unit ideal of the discrete ring `R_2`, which is non-zero since the image of `ε` in it is; and `1` is not topologically nilpotent in a non-zero discrete ring. ## Main definitions * `AlgebraicGeometry.Scheme.germVanishingAtIdeal`: the ideal of sections of `𝒪_X` over an open whose germ at a point vanishes, the unit ideal when the open misses the point. * `AlgebraicGeometry.LocallyTopologicallyRingedSpace.IdealSheaf.germVanishingAt`: these ideals, as an ideal sheaf on the pseudo-discretisation of `X`. ## Main results * `AlgebraicGeometry.LocallyTopologicallyRingedSpace.IdealSheaf` `.germVanishingAt_closedPoint_ideal_top`: on a local spectrum the ideal sheaf of sections vanishing at the closed point has no non-zero global section. * `AlgebraicGeometry.LocallyTopologicallyRingedSpace.IdealSheaf` `.exists_not_isWeakIdealOfDefinitionOn_of_cover`: a McQuillan formal scheme `X` whose whole space is a weak affine formal open, with an ideal sheaf whose global sections form a weak id
<<<<< END library documentation on tag 0AIV, from WeakIdealOfDefinitionCoverCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIV, from WeakIdealOfDefinitionCoverCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0AIV is false as printed: the weak ideal of definition condition cannot be checked on the members of an affine open covering.** There is a McQuillan formal scheme `X` whose whole space is a weak affine formal open, with an ideal sheaf `ℐ` such that `ℐ(X)` is a weak ideal of definition, while `ℐ` is not a weak ideal of definition over every weak affine formal open. The witness is the spectrum of the dual numbers `ℤ₂[ε]` over the `2`-adic integers, pseudo-discretised, with the ideal sheaf of sections vanishing at the closed point; here `t = 2` lies in the maximal ideal and `2ⁿ ε ≠ 0` for every `n`. -/
<<<<< END library documentation on tag 0AIV, from WeakIdealOfDefinitionCoverCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIV, from WeakIdealOfDefinitionCoverCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0AIV, the locality of the fundamental-system condition, is false as printed.** It is not true that a family of ideal sheaves on a formal scheme in the sense of McQuillan is a fundamental system of weak ideals of definition as soon as, over the members of an affine open covering, its members are weak ideals of definition whose ideals of sections form a neighbourhood basis of zero, even for a nonempty family directed by inclusion. The witness is the one-member family `{ℐ}` of `IdealSheaf.exists_not_isWeakIdealOfDefinitionOn_of_cover`, on the pseudo-discretised spectrum of the dual numbers `ℤ₂[ε]` covered by itself: `ℐ(X) = 0` is a weak ideal of definition and a neighbourhood of zero of the discrete ring `𝒪_X(X)`, but `ℐ` is not a weak ideal of definition over the affine open `D(2)`. The corrected statement checks the condition on the affine formal opens contained in the members of the covering: `isFundamentalSystemOfWeakIdealsOfDefinitionOn_of_cover_of_isMcQuillanFormalScheme`. -/
<<<<< END library documentation on tag 0AIV, from WeakIdealOfDefinitionCoverCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIV, from TwistedDoubleColimit.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0AIV, the "if" direction as printed, is false.** There is a formal scheme `𝔛` in the sense of McQuillan (the twisted double `AlgebraicGeometry.TwistedDouble.𝔛`, a formal scheme à la EGA) which has a fundamental system of weak ideals of definition, in the source's sectionwise sense, but whose functor of points `h_𝔛` is not a colimit of schemes along thickenings in fppf sheaves, as in Stacks 0AIU. On a formal scheme à la EGA the weak affine formal opens are the affine formal opens, and a fundamental system of ideals of definition is one of weak ideals of definition, so the fundamental system of `AlgebraicGeometry.TwistedDouble.exists_isFundamentalSystemOfIdealsOfDefinitionOn` serves. The corrected form is `McQuillanFormalScheme.isFppfColimitOfThickenings_iff_exists_isFundamentalSystem`, where the weak ideals of definition are cut out by their sections over the affine formal opens. -/
<<<<< END library documentation on tag 0AIV, from TwistedDoubleColimit.lean, declaration docstring (excerpt) >>>>>

## Tag 053U (more-morphisms-lemma-closed-point-nearby-fibre)

<<<<< BEGIN Stacks text as printed, tag 053U >>>>>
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

<<<<< BEGIN opening of the section that contains tag 053U >>>>>
\section{Closed points in fibres}
\label{section-closed-points-fibres}

\noindent
Some of the material in this section is taken from the preprint
\cite{Osserman-Payne}.
<<<<< END opening of the section that contains tag 053U >>>>>

<<<<< BEGIN library documentation on tag 053U, from ClosedPointsBetweenInFibres.lean, comment on the tag attribute (excerpt) >>>>>
the density conclusion of the tag, under the tag's own hypotheses — `f` locally of finite type, `x ⤳ x'`, `x'` closed in `X_{f x'}` — together with its exact range of validity: the points of `X_s` closed in `X_s` and lying between `x` and `x'` are dense in the closure of `x` in `X_s` if and only if `x = x'` or `f x ≠ f x'`. The reverse implication is the tag itself, proved by the argument of the source in `closure_closedPoints_between_fiber_eq`; the forward implication disposes of the only remaining situation, a nontrivial specialization inside one fibre, where the tag's set is the single closed point `x'` and the density is false — a gap in the source's statement, computed in `closure_closedPoints_between_fiber_subset_singleton_of_eq_base` and respected by the source's own proof.
<<<<< END library documentation on tag 053U, from ClosedPointsBetweenInFibres.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 053U, from ClosedPointsBetweenInFibres.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 053U**, under the hypotheses of the tag and no others. Let `f : X ⟶ S` be locally of finite type, let `x ⤳ x'` be a specialization in `X` with `x'` closed in its fibre `X_{f x'}`, and set `s = f x`. Then the points of `X_s` which are closed in `X_s` and lie between `x` and `x'` are dense in the closure of `x` in `X_s` if and only if `x = x'` or `f x ≠ f x'`. The reverse implication is the assertion of the tag and carries its mathematical content: it is `AlgebraicGeometry.closure_closedPoints_between_fiber_eq`, proved by the argument of the source. The forward implication settles the one remaining situation, a nontrivial specialization inside one fibre, where the density fails: a point of `X_s` closed in `X_s` which specializes to `x'` *is* `x'`, so the set of the tag is `{x'}`, whose closure is `{x'}`, while the closure of `x` in `X_s` is larger whenever `x ≠ x'` — for `X = 𝔸¹` over a field with `x` its generic point and `x'` a closed point it is all of `𝔸¹`. The implication is exactly that computation, through `AlgebraicGeometry.closure_closedPoints_between_fiber_subset_singleton_of_eq_base`. Since the source relates `f x` and `f x'` by no hypothesis, its statement overreaches there; its proof does not, drawing the same line at the prime-avoidance step (see the module docstring). -/
<<<<< END library documentation on tag 053U, from ClosedPointsBetweenInFibres.lean, declaration docstring (excerpt) >>>>>

## Tag 09R5 (examples-lemma-no-good-representatif-compact-object)

<<<<< BEGIN Stacks text as printed, tag 09R5 >>>>>
\begin{lemma}
\label{lemma-no-good-representatif-compact-object}
There exists a differential graded algebra $(A, \text{d})$ and
a compact object $E$ of $D(A, \text{d})$ such that $E$ cannot
be represented by a finite and graded projective differential
graded $A$-module.
\end{lemma}
<<<<< END Stacks text as printed, tag 09R5 >>>>>

<<<<< BEGIN opening of the section that contains tag 09R5 >>>>>
\section{An interesting compact object}
\label{section-interesting-compact}


\noindent
Let $R$ be a ring. Let $(A, \text{d})$ be a differential graded $R$-algebra.
If $A = R$, then we know that every compact object of $D(A, \text{d}) = D(R)$
is represented by a finite complex of finite projective modules. In other
words, compact objects are perfect, see
More on Algebra, Proposition \ref{more-algebra-proposition-perfect-is-compact}.
The analogue in the language of differential graded modules would
be the question: ``Is every compact object of $D(A, \text{d})$ represented
by a differential graded $A$-module $P$ which is finite and
graded projective?''

\medskip\noindent
For general differential graded algebras, this is not true. Namely,
let $k$ be a field of characteristic $2$
(so we don't have to worry about signs).
Let $A = k[x, y]/(y^2)$
with
\begin{enumerate}
\item $x$ of degree $0$
\item $y$ of degree $-1$,
\item $\text{d}(x) = 0$, and
\item $\text{d}(y) = x^2 + x$.
\end{enumerate}
Then $x : A \to A$ is a projector in $K(A, \text{d})$.
Hence we see that
$$
A = \Ker(x) \oplus \Im(1 - x)
$$
in $K(A, \text{d})$, see
Differential Graded Algebra, Lemma \ref{dga-lemma-homotopy-direct-sums} and
Derived Categories, Lemma
\ref{derived-lemma-projectors-have-images-triangulated}.
It is clear that $A$ is a compact object of $D(A, \text{d})$.
Then $\Ker(x)$ is a compact object of $D(A, \text{d})$
as follows from
Derived Categories, Lemma \ref{derived-lemma-compact-objects-subcategory}.

\medskip\noindent
Next, suppose that $M$ is a differential graded (right) $A$-module
representing $\Ker(x)$ and suppose that $M$ is finite and
projective as a graded $A$-module. Because every finite graded projective
module over $k[x, y]/(y^2)$ is graded free, we see that $M$ is
finite free as a graded $k[x, y]/(y^2)$-module (i.e., when we forget
the differential). We set $N = M/M(x^2 + x)$.
Consider the exact sequence
$$
0 \to M \xrightarrow{x^2 + x} M \to N \to 0
$$
Since $x^2 + x$ is of de
<<<<< END opening of the section that contains tag 09R5 >>>>>

<<<<< BEGIN library documentation on tag 09R5, from CompactObjectNoFiniteProjectiveModel.lean, module docstring (excerpt) >>>>>
 k` — gives a finite free `k × k`-module, whose dimension over `k` is even. That reduction does not change homology, because the kernel of the reduction is acyclic, and the homology of the total differential of `P` is its degree-zero cohomology, since `P` represents `E` and `E` has cohomology only in degree zero. So the dimension of `H⁰(P)` would be even, whereas `H⁰(E) = k` is one-dimensional. ## A mistake in the Stacks Project, pending review The second half of this file is **not** a formalization of a tag. It is the machine-checked refutation of the implication (1) ⟹ (2) of [Stacks, Tag 09RB], read literally. That implication is **a mistake in the Stacks Project, pending review**: it is **contradicted by the source's own [Stacks, Tag 09R5]**, whose compact object over the bounded algebra of §09R4 has no finite graded-projective representative at all. No step of the refutation is left on paper. What the source's proof does establish is proved in `StacksFrontier/Algebra/DifferentialGraded/Module/CompactFiniteFree.lean`, where the tag is registered on the corrected equivalence `DifferentialGradedModule.isCompactObject_tfae_exists_retract`: `DifferentialGradedModule.exists_retract_isFiniteFreeAsGradedModule_of_isCompactObject` says that a compact object is a **direct summand** in `D(A, d)` of the image of a module which is **finite free** as a graded module and satisfies `Hom_{K(A, d)} = Hom_{D(A, d)}`, with no boundedness hypothesis. The example below is consistent with that corrected form — its `E = Ker(x)` is a direct summand of the regular module, which is finite free — and refutes only the literal reading, with "represented by" in place of "direct summand" and "finite projective" in place of "finite free". The converse implication (2) ⟹ (1) is true and is proved in `StacksFrontier/Algebra/DifferentialGraded/Module/CompactFiniteProjective.lean`. The source's own reasoning is followed. §09R4 says "it is clear that `A` is a compact object of `D(A, d)`", which is `DifferentialGradedModule.isCompactObject_q_regularModule_arbitraryUniverse`; it exhibits `A = Ker(x) ⊕ Im(1 - x)` in `K(A, d)` and concludes "`Ker(x)` is a compact object as follows from [Stacks, Tag 09QH]", which is `DifferentialGradedModule.isCompactObject_of_retract_q_regularModule`; and the algebra above is concentrated in degrees `0` and `-1` (`Stacks.Examples.charTwoDualNumberDGAlgebra_grading_eq_bot`), so it satisfies Tag 09RB's hypothesis "`Aⁿ = 0` for `|n| ≫ 0`" with `c = 2`. Tag 09RB's (1) ⟹ (2), applied to that bounded algebra and that compact object, contradicts Tag 09R5. Two readings of the literal implication are refuted, with the same witness. * `Stacks.Examples.not_forall_exists_finite_gradedProjective_of_isCompactObject` is (1) ⟹ (2) itself, with hypothesis (1) read as `IsCompactObject.{w}` for a universe `w` that is a parameter of the theorem. `IsCompactObject.{w}` tests the canonical map `⨁ᵢ Hom(E, Fᵢ) → Hom(E, ∐ᵢ Fᵢ)` on families indexed by `I : Type w`, whereas the source quantifies over arbitrary index sets; since `w` is arbitrary, the implication is refuted at *every* reading of that quantifier, and the witness is compact at all of them at once. * `Stacks.Exam
<<<<< END library documentation on tag 09R5, from CompactObjectNoFiniteProjectiveModel.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09R5, from CompactObjectNoFiniteProjectiveModel.lean, module docstring (excerpt) >>>>>
/-- **A bounded differential graded algebra carrying a retract of its own regular module that is not representable by a finite graded-projective differential graded module.** *This is a statement about the Stacks Project, not a formalization of one of its tags.* The implication (1) ⟹ (2) of [Stacks, Tag 09RB], read literally, is **a mistake in the Stacks Project, pending review**: it is **contradicted by the source's own [Stacks, Tag 09R5]**. What the source's proof does establish is `DifferentialGradedModule.exists_retract_isFiniteFreeAsGradedModule_of_isCompactObject`, one half of the corrected equivalence registered under the tag: a compact object is a *direct summand* of (the image of) a module which is *finite free* as a graded module and satisfies `Hom_{K(A, d)} = Hom_{D(A, d)}`. The witness below is consistent with that corrected form and contradicts only the literal one. This statement is the machine-checked half of the argument. The other half is on paper, and is the source's own: * §09R4 says of `A = k[x, y]/(y²)` that "it is clear that `A` is a compact object of `D(A, d)`"; * it exhibits `A = Ker(x) ⊕ Im(1 - x)` in `K(A, d)`, so `E = Ker(x)` is a direct summand of `A`, and concludes "`Ker(x)` is a compact object as follows from [Stacks, Tag 09QH]"; * that algebra is concentrated in degrees `0` and `-1` (`Stacks.Examples.charTwoDualNumberDGAlgebra_grading_eq_bot`), so it satisfies Tag 09RB's hypothesis "`Aⁿ = 0` for `|n| ≫ 0`" with `c = 2`; * and [Stacks, Tag 09R5] says `E` has no finite graded-projective model. Tag 09RB's implication (1) ⟹ (2) applied to that bounded `A` and that compact `E` contradicts the last point. The statement refuted below is the specialisation of (1) ⟹ (2) along the first two points: its hypothesis is that `E` is a *retract of the image of the regular module*, which the source's own reasoning says implies compactness. **Why the hypothesis is universe-free, and what that buys.** `IsCompactObject.{w}` (`CategoryTheory/Triangulated/CompactObjects.lean`) tests the canonical map `⨁ᵢ Hom(E, Fᵢ) → Hom(E, ∐ᵢ Fᵢ)` only on families indexed by `I : Type w`, whereas the source quantifies over arbitrary index sets. Source compactness therefore *implies* `IsCompactObject.{0}`, and we have **not** proved the converse; so refuting `IsCompactObject.{0} E → (2)` would refute something formally stronger than the source's claim and would settle nothing about the source. No compactness predicate occurs in the statement below. Being a retract of `Q(A)` is a universe-free condition
<<<<< END library documentation on tag 09R5, from CompactObjectNoFiniteProjectiveModel.lean, module docstring (excerpt) >>>>>

## Tag 0AIU (formal-spaces-lemma-colimit-is-formal)

<<<<< BEGIN Stacks text as printed, tag 0AIU >>>>>
\begin{lemma}
\label{lemma-colimit-is-formal}
Let $S$ be a scheme. Suppose given a directed set
$\Lambda$ and a system of algebraic spaces $(X_\lambda, f_{\lambda \mu})$
over $\Lambda$ where each $f_{\lambda \mu} : X_\lambda \to X_\mu$ is a
thickening. Then $X = \colim_{\lambda \in \Lambda} X_\lambda$
is a formal algebraic space over $S$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0AIU >>>>>

<<<<< BEGIN opening of the section that contains tag 0AIU >>>>>
\section{Colimits of algebraic spaces along thickenings}
\label{section-global-colimits}

\noindent
A special type of formal algebraic space is one which can globally
be written as a cofiltered colimit of algebraic spaces along
thickenings as in the following lemma. We will see later
(in Section \ref{section-quasi-compact-quasi-separated})
that any quasi-compact and quasi-separated formal algebraic space
is such a global colimit.
<<<<< END opening of the section that contains tag 0AIU >>>>>

<<<<< BEGIN library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, comment on the tag attribute (excerpt) >>>>>
corrected form (errata.md, 2026-10-27, entry 0GVM, 0AIU): the printed statement is false, since for an index set large compared with the site the colimit admits no surjection from an object of the site, so it fails the set-theoretic condition of Stacks 0AIS that Definition 0AIM includes in being a formal algebraic space (AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_thickenings). The correction adds exactly that clause of the conclusion to the hypotheses, for a sheaf isomorphic to the colimit; the source's other hypotheses are unchanged and its charts are constructed in the proof
<<<<< END library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0AIU, corrected.** Let `E` be a directed system of algebraic spaces over `S` whose transition morphisms are representable thickenings. A sheaf `Z` isomorphic to `colim E` which satisfies the set-theoretic condition of Stacks 0AIS is a formal algebraic space over `S`. The set-theoretic condition cannot be dropped: without it the statement is false (`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_thickenings`). -/
<<<<< END library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, module docstring (excerpt) >>>>>
/-! # A directed colimit of algebraic spaces along thickenings is a formal algebraic space Let `S` be a scheme contained in a big fppf site `B` and `E : Λ ⥤ FppfSheaf B S hS` a directed system of algebraic spaces over `S` whose transition morphisms are representable thickenings. **Stacks 0AIU** states that `colim E` is a formal algebraic space. As printed this is false: the colimit need not satisfy the set-theoretic condition of **Stacks 0AIS**, which Definition 0AIM asks of a formal algebraic space (`AlgebraicGeometry.FormalSpace.not_forall_isFormalAlgebraicSpace_colimit_thickenings`). This file proves the corrected statement: a sheaf isomorphic to `colim E` which satisfies the set-theoretic condition is a formal algebraic space. No other hypothesis is added. ## Main results * `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_isRepresentableThickeningULift`: the corrected Stacks 0AIU. ## Implementation notes The proof is the source's. Fix a stage `o` and pass to the cofinal up-set `{j // o ≤ j}`, over which `o` is a least element. The affine étale charts `U_k ⟶ E o` of an atlas of `E o` (`AlgebraicGeometry.FormalSpace.exists_affine_etale_charts_of_isAlgebraicSpaceULift`) are transported to every stage `E j` (`AlgebraicGeometry.FormalSpace.thickeningChart`, Stacks 05ZH), where they are affine (Stacks 07VT, thickening case), equifibered over `E` and cover each stage (`AlgebraicGeometry.FormalSpace.isLocallySurjective_sigmaDesc_thickeningChartπ_app`). Their base changes along points of a stage are bounded uniformly (`AlgebraicGeometry.FormalSpace.exists_isPullback_thickeningChartπ_app_size_le`), so the colimit of each transported chart is representable étale over the colimit (`AlgebraicGeometry.FormalSpace.isRepresentableEtale_of_etale_over_affinePoints`); hence it satisfies the set-theoretic condition and is an affine formal algebraic space by Stacks 0GVM (`AlgebraicGeometry.FormalSpace.isAffineFormalAlgebraicSpace_colimit_thickeningChart`). The chart-system criterion `AlgebraicGeometry.FormalSpace
<<<<< END library documentation on tag 0AIU, from ColimitOfAlgebraicSpaceThickenings.lean, module docstring (excerpt) >>>>>

## Tag 09DY (fields-lemma-Artin-Schreier)

<<<<< BEGIN Stacks text as printed, tag 09DY >>>>>
\begin{lemma}[Artin-Schreier extensions]
\label{lemma-Artin-Schreier}
Let $L/K$ be a Galois extension of fields of characteristic $p > 0$
with Galois group $\mathbf{Z}/p\mathbf{Z}$. Then $L = K[z]$ with
$z^p - z \in K$.
\end{lemma}
<<<<< END Stacks text as printed, tag 09DY >>>>>

<<<<< BEGIN opening of the section that contains tag 09DY >>>>>
\section{Artin-Schreier extensions}
\label{section-Artin-Schreier}

\noindent
Let $K$ be a field of characteristic $p > 0$. Let $a \in K$. Let $L$ be an
extension of $K$ obtained by adjoining a root $b$ of the equation
$x^p - x = a$. Then $L/K$ is Galois. If $G = \text{Gal}(L/K)$ is the Galois
group, then the map
$$
G \longrightarrow \mathbf{Z}/p\mathbf{Z},\quad
\sigma \longmapsto \sigma(b) - b
$$
is an injective homomorphism of groups. In particular, $G$ is cyclic
of order dividing $p$ as a subgroup of $\mathbf{Z}/p\mathbf{Z}$.
The theory of Artin-Schreier extensions gives a converse.
<<<<< END opening of the section that contains tag 09DY >>>>>

<<<<< BEGIN library documentation on tag 09DY, from ArtinSchreierCharTwo.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 09DY**, corrected per `errata.md` (entry 09DY, parameter range): let `L/K` be a Galois extension of fields of characteristic `p > 2` with Galois group `ℤ/pℤ`; then `L = K[z]` with `z^p - z ∈ K`. As printed the tag includes `p = 2`, and there it is false. `Stacks.Fields.not_exists_artinSchreier_generator_char_two` takes `K = 𝔽₂(t)` and `L = K[s]/(s² + t s + 1)`. The polynomial `X² + tX + 1` is irreducible over `K` (a root in `K` would be a unit of `𝔽₂[t]`, hence `1`, and `1 + t + 1 ≠ 0`) and separable (its derivative is `t`), so `L/K` is Galois with group `ℤ/2ℤ`, the nontrivial automorphism being `s ↦ s + t`. Write an element of `L` as `z = a + b s` with `a, b ∈ K`. Then `z² - z = (a² + a + b²) + b (b t + 1) s`, and `b t + 1 ≠ 0` because `t` is not invertible; so `z² - z ∈ K` forces `b = 0`, that is `z ∈ K`, and no generator of `L` has the required form. The source's proof uses the additive form of Hilbert 90 to find `z` with `σ(z) = z + 1`; for `p = 2` the trace argument behind it only gives `σ(z) = z + t`. -/
<<<<< END library documentation on tag 09DY, from ArtinSchreierCharTwo.lean, declaration docstring (excerpt) >>>>>

## Tag 0APP (spaces-more-morphisms-lemma-lifting-along-artinian)

<<<<< BEGIN Stacks text as printed, tag 0APP >>>>>
\begin{lemma}
\label{lemma-lifting-along-artinian}
Let $S$ be a scheme. Let $f : X \to Y$ be a morphism of algebraic spaces
over $S$. Assume $Y$ is locally Noetherian and $f$ locally of finite type.
The following are equivalent:
\begin{enumerate}
\item $f$ is smooth,
\item for every solid commutative diagram
$$
\xymatrix{
X \ar[d]_f & \Spec(B) \ar[d]^i \ar[l]^-\alpha \\
Y & \Spec(B') \ar[l]_-{\beta} \ar@{-->}[lu]
}
$$
where $B' \to B$ is a small extension of Artinian local rings
and $\beta$ of finite type (!) there exists a dotted arrow making
the diagram commute.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0APP >>>>>

<<<<< BEGIN opening of the section that contains tag 0APP >>>>>
\section{Smoothness over a Noetherian base}
\label{section-smooth-Noetherian}

\noindent
This section is the analogue of
More on Morphisms, Section \ref{more-morphisms-section-smooth-Noetherian}.
<<<<< END opening of the section that contains tag 0APP >>>>>

<<<<< BEGIN library documentation on tag 0APP, from SmoothnessFiniteTypeLiftingCounterexample.lean, comment on the tag attribute (excerpt) >>>>>
the statement with the test morphism Spec B' ⟶ Y of finite type is false: the point Spec ℚ ⟶ 𝔸¹_ℚ/ℤ of the zero section satisfies that condition (2) and is not smooth. The corrected form, with Spec B' ⟶ Y locally of finite type, is isSmooth_iff_forall_exists_lift_isSmallExtension
<<<<< END library documentation on tag 0APP, from SmoothnessFiniteTypeLiftingCounterexample.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0APP, from SmoothnessOverNoetherianBaseLifting.lean, comment on the tag attribute (excerpt) >>>>>
corrected form: the test morphism Spec R' ⟶ Y is required to be locally of finite type. With it of finite type, as in the source, the statement is false: not_forall_isSmooth_iff_liftsAgainstFiniteTypeSmallExtensions
<<<<< END library documentation on tag 0APP, from SmoothnessOverNoetherianBaseLifting.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0APP, from SmoothnessFiniteTypeLiftingCounterexample.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0APP with test morphisms of finite type is false Condition (2) of Stacks 0APP asks for lifts along small extensions `B' ⟶ B` of Artinian local rings of every solid square whose test morphism `β : Spec B' ⟶ Y` is *of finite type*. Over a target which is not quasi-separated that condition can be vacuous, and then it does not imply smoothness. This file proves that, for the point `Spec ℚ ⟶ 𝔸¹_ℚ/ℤ` given by the zero section of the affine line, in the quotient of the line by the translation action of the integers. ## Main results * `AlgebraicGeometry.AffineLineTranslation.not_isQuasiCompact_of_comp_eq_linePoint_zero`: a morphism to `𝔸¹_k/ℤ` from a one-point affine object, which agrees with the zero section on a nonempty object mapping to it, is not quasi-compact. * `AlgebraicGeometry.AffineLineTranslation.not_smooth_zeroSection`: the zero section of `𝔸¹_k` is not smooth. * `AlgebraicGeometry.Space.exists_not_isSmooth_liftsAgainstFiniteTypeSmallExtensions`: a morphism of algebraic spaces, locally of finite type over a locally Noetherian target, which satisfies the literal condition (2) of Stacks 0APP and is not smooth. * `AlgebraicGeometry.Space.not_forall_isSmooth_iff_liftsAgainstFiniteTypeSmallExtensions`: **Stacks 0APP as stated is false**. The corrected statement is `AlgebraicGeometry.Space.isSmooth_iff_forall_exists_lift_isSmallExtension`. ## Implementation notes The quasi-compactness of a test morphism `β : Spec R' ⟶ 𝔸¹_k/ℤ` is tested against the chart `𝔸¹_k ⟶ 𝔸¹_k/ℤ`. The base change of `β` along the chart has a section over `Spec R` whose coordinate is `n` for every integer `n`, since translating by `n` does not change the class in the quotient, by `AlgebraicGeometry.AffineLineTranslation.yoneda_map_linePoint_add_intCast_comp_lineChart`. A surjective étale chart `W` of the base change by a quasi-compact scheme is étale over the one-point scheme `Spec R'`, hence finite by Mathlib's `AlgebraicGeometry.Scheme.Hom.finite_preimage_singleton`, but each of those sections lifts to a point of `W`, and the images of these points in `𝔸¹_k` are pairwise distinct because their coordinates are distinct integers in a field of characteristic zero (`AlgebraicGeometry.Scheme.intCast_eq_of_appTop_eq_of_apply_eq`). The zero section is not smooth because a smooth morphism is flat, while the zero section pulls the coordinate, a nonzerodivisor of the ring of functions on the line, back to zero. ## References * [Stacks Project, Tag 02Z7](https://stacks.math.columbia.edu/tag/02Z7) * [Stacks Project, Tag 03HE](https://stacks.math.columbia.edu/tag/03HE) * [Stacks Project, Tag 0APP](https://stacks.math.columbia.edu/tag/0APP) -/
<<<<< END library documentation on tag 0APP, from SmoothnessFiniteTypeLiftingCounterexample.lean, module docstring (excerpt) >>>>>

## Tag 0B0E (intersection-lemma-moving)

<<<<< BEGIN Stacks text as printed, tag 0B0E >>>>>
\begin{lemma}
\label{lemma-moving}
\begin{reference}
See \cite{Roberts}.
\end{reference}
Let $X \subset \mathbf{P}^N$ be a nonsingular closed subvariety.
Let $n = \dim(X)$ and $0 \leq d, d' < n$. Let $Z \subset X$ be a closed
subvariety of dimension $d$ and $T_i \subset X$, $i \in I$ be a finite
collection of closed subvarieties of dimension $d'$. Then there exists
a subvariety $C \subset \mathbf{P}^N$ such that $C$ intersects $X$
properly and such that
$$
C \cdot X = Z + \sum\nolimits_{j \in J} m_j Z_j
$$
where $Z_j \subset X$ are irreducible of dimension $d$, distinct from $Z$, and
$$
\dim(Z_j \cap T_i) \leq \dim(Z \cap T_i)
$$
with strict inequality if $Z$ does not intersect $T_i$ properly in $X$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0B0E >>>>>

<<<<< BEGIN opening of the section that contains tag 0B0E >>>>>
\section{Moving Lemma}
\label{section-moving-lemma}

\noindent
The moving lemma states that given an $r$-cycle $\alpha$ and an $s$-cycle
$\beta$ there exists $\alpha'$, $\alpha' \sim_{rat} \alpha$ such that
$\alpha'$ and $\beta$ intersect properly (Lemma \ref{lemma-moving-move}).
See \cite{Samuel}, \cite{ChevalleyI}, \cite{ChevalleyII}.
The key to this is Lemma \ref{lemma-moving}; the reader may find
this lemma in the form stated in
\cite[Example 11.4.1]{F} and find a proof in \cite{Roberts}.
<<<<< END opening of the section that contains tag 0B0E >>>>>

<<<<< BEGIN library documentation on tag 0B0E, from KeyLemmaInequality.lean, comment on the tag attribute (excerpt) >>>>>
the whole lemma, with the erratum that the source's inequality `dim (Z_j ∩ T_i) ≤ dim (Z ∩ T_i)` is stated at each `i` with `Z ∩ T_i` nonempty: for `Z ∩ T_i = ∅` it is false, as a nonsingular quadric surface in 𝐏^3 with Z and T_1 two distinct lines of one ruling shows (see the implementation notes of `StacksFrontier.AlgebraicGeometry.Intersection.MovingLemma.KeyLemma`). At every `i` the statement also carries `dim (Z_j ∩ T_i) ≤ dim (Z ∩ T_i) ∨ dim (Z_j ∩ T_i) + n ≤ d + d'`, which is condition (4) of the source's proof and holds in that bottom case too; the strict inequality, when `Z` and `T_i` do not intersect properly in `X`, is as in the source. `X ⊂ 𝐏^N` is read as `⊆`, so `dim X = N` is covered, with `C = Z` and no `Z_j`. Dimensions are `topologicalKrullDim` in `WithBot ℕ∞`, written additively.
<<<<< END library documentation on tag 0B0E, from KeyLemmaInequality.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B0E, from KeyLemmaInequality.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 0B0E.** Let `X ⊆ 𝐏(V)` be a nonsingular closed subvariety of dimension `n` of the projective space of a vector space of dimension `N + 1` over an algebraically closed field; let `Z ⊆ X` be a closed subvariety of dimension `d < n`, and let `T_i ⊆ X` be finitely many closed subvarieties of dimension `d' < n`. Then there is a closed subvariety `C ⊆ 𝐏(V)` whose prime cycle intersects that of `X` properly, with `C · X = [Z] + ∑ m_j [Z_j]` in the Tor-formula intersection product of Section 0B08, where the `Z_j ⊆ X` are irreducible closed of dimension `d`, distinct from `Z`, with nonzero multiplicities, and where * `dim (Z_j ∩ T_i) ≤ dim (Z ∩ T_i)` for every `i` with `Z ∩ T_i` nonempty, * `dim (Z_j ∩ T_i) ≤ dim (Z ∩ T_i)` or `dim (Z_j ∩ T_i) + n ≤ d + d'` for every `i`, and * `dim (Z_j ∩ T_i) < dim (Z ∩ T_i)` whenever `Z` does not intersect `T_i` properly inside `X`. For `Z ∩ T_i = ∅` the first inequality would say `Z_j ∩ T_i = ∅`, which fails for two lines of one ruling on a quadric surface in `𝐏^3`; there the second clause is what holds. -/
<<<<< END library documentation on tag 0B0E, from KeyLemmaInequality.lean, declaration docstring (excerpt) >>>>>

## Tag 0AQ8 (formal-spaces-lemma-fibre-product-Noetherian)

<<<<< BEGIN Stacks text as printed, tag 0AQ8 >>>>>
\begin{lemma}
\label{lemma-fibre-product-Noetherian}
Let $S$ be a scheme. Let $f : X \to Y$ and $Z \to Y$ be morphisms
of formal algebraic spaces over $S$. If $Z$ is locally
Noetherian and $f$ locally of finite type, then
$Z \times_Y X$ is locally Noetherian.
\end{lemma}
<<<<< END Stacks text as printed, tag 0AQ8 >>>>>

<<<<< BEGIN opening of the section that contains tag 0AQ8 >>>>>
\section{Morphisms of finite type}
\label{section-finite-type}

\noindent
Due to how things are setup in the Stacks project, the following
is really the correct thing to do and stronger notions should have
a different name.
<<<<< END opening of the section that contains tag 0AQ8 >>>>>

<<<<< BEGIN library documentation on tag 0AQ8, from LocallyNoetherianSource.lean, module docstring (excerpt) >>>>>
/-! # Sources of representable and of finite type morphisms: Stacks 0AJI, 0AQ8 The statements of `StacksFrontier.AlgebraicGeometry.FormalSpace.RepresentableSource` (Stacks 0AJI) and `StacksFrontier.AlgebraicGeometry.FormalSpace.FiniteTypeNoetherian` (Stacks 0AQ8) at the source's hypotheses. Those modules take Stacks 0AIU, Stacks 0ANL, Stacks 0AKP and the set-theoretic condition of Stacks 0AIS as hypotheses; here each is proved: * Stacks 0AIU in its corrected form is `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_isRepresentableThickeningULift`; it is applied only to sheaves satisfying the set-theoretic condition, which is the only correction it needs; * the set-theoretic condition of a sheaf representable by algebraic spaces over a formal algebraic space is the following lemma of the namespace `AlgebraicGeometry.FormalSpace`: `satisfiesSetTheoreticCondition_of_isRepresentableByAlgSpacesULift_of_isFormalAlgebraicSpace` * Stacks 0AQ7 is `AlgebraicGeometry.FormalSpace.isLocallyNoetherian_source_of_isLocallyOfFiniteType'`. ## Main results * `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_isRepresentableByAlgebraicSpacesULift`: **Stacks 0AJI**. * `AlgebraicGeometry.FormalSpace.isLocallyNoetherian_of_isPullback_of_isLocallyOfFiniteType`: **Stacks 0AQ8**, for a cartesian square over an arbitrary fppf sheaf `Y`: neither `X` nor `Y` needs to be a formal algebraic space. ## References * [Stacks Project, Tag 0AJI](https://stacks.math.columbia.edu/tag/0AJI) * [Stacks Project, Tag 0AQ7](https://stacks.math.columbia.edu/tag/0AQ7) * [Stacks Project, Tag 0AQ8](https://stacks.math.columbia.edu/tag/0AQ8) -/
<<<<< END library documentation on tag 0AQ8, from LocallyNoetherianSource.lean, module docstring (excerpt) >>>>>

## Tag 0AJI (formal-spaces-lemma-representable-by-algebraic-spaces)

<<<<< BEGIN Stacks text as printed, tag 0AJI >>>>>
\begin{lemma}
\label{lemma-representable-by-algebraic-spaces}
Let $S$ be a scheme. Let $Y$ be a formal algebraic space over $S$.
Let $f : X \to Y$ be a map of sheaves on $(\Sch/S)_{fppf}$ which is
representable by algebraic spaces. Then $X$ is a formal
algebraic space.
\end{lemma}
<<<<< END Stacks text as printed, tag 0AJI >>>>>

<<<<< BEGIN opening of the section that contains tag 0AJI >>>>>
\section{Morphisms representable by algebraic spaces}
\label{section-representable}

\noindent
Let $f : X \to Y$ be a morphism of formal algebraic spaces which
is representable by algebraic spaces. For these types of morphisms
we have a lot of theory at our disposal, thanks to the work done
in the chapters on algebraic spaces.
<<<<< END opening of the section that contains tag 0AJI >>>>>

<<<<< BEGIN library documentation on tag 0AJI, from LocallyNoetherianSource.lean, declaration docstring (excerpt) >>>>>
/-! # Sources of representable and of finite type morphisms: Stacks 0AJI, 0AQ8 The statements of `StacksFrontier.AlgebraicGeometry.FormalSpace.RepresentableSource` (Stacks 0AJI) and `StacksFrontier.AlgebraicGeometry.FormalSpace.FiniteTypeNoetherian` (Stacks 0AQ8) at the source's hypotheses. Those modules take Stacks 0AIU, Stacks 0ANL, Stacks 0AKP and the set-theoretic condition of Stacks 0AIS as hypotheses; here each is proved: * Stacks 0AIU in its corrected form is `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_colimit_isRepresentableThickeningULift`; it is applied only to sheaves satisfying the set-theoretic condition, which is the only correction it needs; * the set-theoretic condition of a sheaf representable by algebraic spaces over a formal algebraic space is the following lemma of the namespace `AlgebraicGeometry.FormalSpace`: `satisfiesSetTheoreticCondition_of_isRepresentableByAlgSpacesULift_of_isFormalAlgebraicSpace` * Stacks 0AQ7 is `AlgebraicGeometry.FormalSpace.isLocallyNoetherian_source_of_isLocallyOfFiniteType'`. ## Main results * `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_isRepresentableByAlgebraicSpacesULift`: **Stacks 0AJI**. * `AlgebraicGeometry.FormalSpace.isLocallyNoetherian_of_isPullback_of_isLocallyOfFiniteType`: **Stacks 0AQ8**, for a cartesian square over an arbitrary fppf sheaf `Y`: neither `X` nor `Y` needs to be a formal algebraic space. ## References * [Stacks Project, Tag 0AJI](https://stacks.math.columbia.edu/tag/0AJI) * [Stacks Project, Tag 0AQ7](https://stacks.math.columbia.edu/tag/0AQ7) * [Stacks Project, Tag 0AQ8](https://stacks.math.columbia.edu/tag/0AQ8) -/
<<<<< END library documentation on tag 0AJI, from LocallyNoetherianSource.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AJI, from LocallyNoetherianSource.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0AJI.** If `Y` is a formal algebraic space over `S` and `f : X ⟶ Y` is a morphism of fppf sheaves representable by algebraic spaces, then `X` is a formal algebraic space over `S`. This is `AlgebraicGeometry.FormalSpace.isFormalAlgebraicSpace_of_representable_over_formal` with its hypotheses proved: the set-theoretic condition of `X` and of the base changed atlas members by `satisfiesSetTheoreticCondition_of_isRepresentableByAlgSpacesULift_of_isFormalAlgebraicSpace` and Stacks 0AIU by its corrected form `isFormalAlgebraicSpace_of_colimit_isRepresentableThickeningULift`. -/
<<<<< END library documentation on tag 0AJI, from LocallyNoetherianSource.lean, module docstring (excerpt) >>>>>

## Tag 0ACA (decent-spaces-lemma-conditions-on-space-over-field)

<<<<< BEGIN Stacks text as printed, tag 0ACA >>>>>
\begin{lemma}
\label{lemma-conditions-on-space-over-field}
Let $X$ be an algebraic space locally of finite type over a field $k$.
Consider the conditions
\begin{enumerate}
\item $|X|$ is a finite set,
\item $|X|$ is a discrete space,
\item $\dim(|X|) = 0$,
\item $\dim(X) = 0$,
\item $X \to \Spec(k)$ is locally quasi-finite,
\end{enumerate}
Then (2), (3), (4), and (5) are equivalent.
If $X$ is decent, then (1) implies the others.
\end{lemma}
<<<<< END Stacks text as printed, tag 0ACA >>>>>

<<<<< BEGIN opening of the section that contains tag 0ACA >>>>>
\section{Points of fibres}
\label{section-points-fibres}

\noindent
Let $S$ be a scheme. Consider a cartesian diagram
<<<<< END opening of the section that contains tag 0ACA >>>>>

<<<<< BEGIN library documentation on tag 0ACA, from FinitePointSpaces.lean, comment on the tag attribute (excerpt) >>>>>
decent clause of the corrected statement: (1) implies the others
<<<<< END library documentation on tag 0ACA, from FinitePointSpaces.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0ACA, from DimensionZeroOverFieldDecent.lean, comment on the tag attribute (excerpt) >>>>>
decent clause of the corrected statement: (1) => (2)
<<<<< END library documentation on tag 0ACA, from DimensionZeroOverFieldDecent.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0ACA, from ZeroDimensionalPointsNotDiscrete.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0ACA is false as stated.** The source asserts that conditions (2), (3), (4) and (5) are equivalent for every algebraic space locally of finite type over a field; they are not. This is the negation of that assertion, in the source's own vocabulary. The equivalence of (2), (4) and (5) does hold with no further hypothesis, and the arrow out of (3) holds once `|X|` is Kolmogorov — in particular for a decent space, by Stacks 03K3. -/
<<<<< END library documentation on tag 0ACA, from ZeroDimensionalPointsNotDiscrete.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0ACA, from ZeroDimensionalFibres.lean, declaration docstring (excerpt) >>>>>
on as `|X|` is Kolmogorov. ## Main definitions * `AlgebraicGeometry.Space.FiniteTypeOverField` is the standing situation: a nonempty algebraic space locally of finite type over a field, together with its structure morphism. * `AlgebraicGeometry.Space.FiniteTypeOverField.FinitePoints`, `DiscretePoints`, `ZeroTopologicalDimension`, `ZeroDimension` and `LocallyQuasiFiniteOverField` are conditions (1) to (5) of Stacks 0ACA. ## Main results * `AlgebraicGeometry.Space.FiniteTypeOverField.discretePoints_iff_zeroDimension` compares conditions (2) and (4). * `AlgebraicGeometry.Space.FiniteTypeOverField.zeroDimension_iff_locallyQuasiFinite` compares conditions (4) and (5). * `AlgebraicGeometry.Space.FiniteTypeOverField.zeroTopologicalDimension_of_discretePoints` derives condition (3) from condition (2). * `AlgebraicGeometry.Space.FiniteTypeOverField.discretePoints_of_zeroTopologicalDimension` derives condition (2) from condition (3) for a Kolmogorov point space. ## Implementation notes An algebraic space over `Spec k` is a presheaf on the big fppf site over `Spec k` together with its structure morphism to the presheaf represented by the base. The topology on its points is the one of Stacks 03BX, `AlgebraicGeometry.Space.pointTopology`, made a local instance here. Both dimensions take values in `WithBot ℕ∞`; nonemptiness of the point space is what rules out the value `⊥` in the zero-dimensional conditions. The implication from condition (3) carries the hypothesis that `|X|` is `T0`. It cannot be dropped: the standard non-decent algebraic space `𝔸¹_ℚ/ℤ` is locally of finite type over `ℚ`, its point space is the quotient of `|𝔸¹_ℚ|` by the translation action of `ℤ`, and the only invariant open subsets of `𝔸¹_ℚ` are `∅` and `𝔸¹_ℚ` — so the point space carries the indiscrete topology on more than one point. It therefore has exactly one irreducible closed subset and so Krull dimension zero, while being neither discrete nor zero-dimensional as an algebraic space. The deduction `(3) ⟹ (4)` in the source uses that two points with different transcendence degrees are distinct, which bounds the dimension of `|X|` from below only when distinct points have distinct closures. ## References * [Stacks Project, Tag 0ACA](https://stacks.math.columbia.edu/tag/0ACA) * [Stacks Project, Tag 04NM](https://stacks.math.columbia.edu/tag/04NM) * [Stacks Project, Tag 04N5](https://stacks.math.columbia.edu/tag/04N5) * [Stacks Project, Tag 04N6](https://stacks.math.columbia.edu/tag/04N6) -/
<<<<< END library documentation on tag 0ACA, from ZeroDimensionalFibres.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0ACA, from DimensionZeroOverFieldSpecialization.lean, declaration docstring (excerpt) >>>>>
imension at most zero; so has each of its points, so has `X` at each of its points, and Tag 04NV turns that into local quasi-finiteness. ## Main definitions No new definitions are introduced. ## Main results * `topologicalKrullDim_le_zero_of_specializes_imp_eq`: a sober topological space whose specialization relation is trivial has Krull dimension at most zero. * `AlgebraicGeometry.eq_of_specializes_of_trdeg_eq`: two points of a scheme locally of finite type over a field which lie in a specialization relation and have the same residue-field transcendence degree are equal. * `AlgebraicGeometry.Space.dimension_le_zero_of_specializes_imp_eq` and `AlgebraicGeometry.Space.isLocallyQuasiFinite_of_specializes_imp_eq`: an algebraic space locally of finite type over a field whose point space has trivial specialization relation has dimension at most zero, and is locally quasi-finite over the field. * `AlgebraicGeometry.Space.dimension_le_zero_of_discreteTopology_points` is Stacks 0ACA, condition (2) implies condition (4). * `AlgebraicGeometry.Space.tfae_discreteTopology_dimension_le_zero_isLocallyQuasiFinite` is the part of Stacks 0ACA which holds in general: conditions (2), (4) and (5) are equivalent with no separation hypothesis on `|X|`, no decency and no nonemptiness. * `AlgebraicGeometry.Space.discreteTopology_points_of_topologicalKrullDim_eq_zero` is Stacks 0ACA, condition (3) implies condition (2), **for a `T₀` point space**; see the implementation notes for why that hypothesis cannot be dropped. ## Implementation notes **The base must be the spectrum of a field here.** The implications of `StacksFrontier/AlgebraicGeometry/Spaces/DimensionZeroOverField.lean` use nothing about the base beyond its underlying scheme having at most one point, and are stated under that weaker hypothesis. The implications proved here are not like that: transcendence degree over the base is what makes the argument run, and the input used, `AlgebraicGeometry.lt_trdeg_of_specialization_of_ne`, is a statement about a scheme over the spectrum of a field. So the base object of the site is taken to be presented by a field, as the source presents it: `hk : k = AlgebraicGeometry.BigFppfOver.mk B S hS hκ σ` for a field `κ` contained in the site with a structure morphism `σ` to `S`. A field-valued point `p` of a presheaf presents its base this way with `hk := rfl`, since `AlgebraicGeometry.Space.FieldValuedPoint.siteObject` is that object, which is how the consumers in Tag 0ACK supply it. **The source's condition (3) is not enough, and the counterexample is `𝔸¹/ℤ`.** The source asserts that conditions (2), (3), (4) and (5) are equivalent for every algebraic space locally of finite type over a field, and derives (3) ⟹ (4) from the observation that the images `x`, `x'` of a nontrivial specialization `u ⤳ u'` in a chart are *distinct* points of `|X|`. Distinctness is not enough: `dim(|X|) = 0` forbids a chain `closure {x'} ⊊ closure {x}` of irreducible closed subsets, and two distinct points with `x ⤳ x'` give such a chain only when `|X|` is `T₀`. The point space of an algebraic space need not be `T₀`. Take `X = 𝔸¹_k/ℤ` for a field `k` of characteristic zero, the quotient of the af
<<<<< END library documentation on tag 0ACA, from DimensionZeroOverFieldSpecialization.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0ACA, from FinitePointSpaces.lean, module docstring (excerpt) >>>>>
imension zero, and `X → Spec k` is locally quasi-finite. This file also assembles the numbered conditions of **Stacks 0ACA** into the two equivalences the tag asserts: conditions (2), (4) and (5) for an arbitrary such `X`, and conditions (2), (3), (4) and (5) for a decent one. The implications among the last four are proved in `StacksFrontier/AlgebraicGeometry/Spaces/Decent/ZeroDimensionalFibres.lean`. ## Main results * `AlgebraicGeometry.Space.FiniteTypeOverField.locallyQuasiFiniteOverField_of_finitePoints` derives condition (5) from condition (1), and `zeroDimension_of_finitePoints`, `discretePoints_of_finitePoints` and `zeroTopologicalDimension_of_finitePoints` derive conditions (4), (2) and (3) from it. * conditions (2), (4) and (5) are equivalent, with no decency hypothesis, by `FiniteTypeOverField.tfae_discretePoints_zeroDimension_locallyQuasiFinite` — this is the `dim = 0` reading of (4), hence for a nonempty space. The reading with no nonemptiness either is `AlgebraicGeometry.Space.tfae_discreteTopology_dimension_le_zero_isLocallyQuasiFinite`. * `AlgebraicGeometry.Space.FiniteTypeOverField.tfae_of_isDecentSpace`: conditions (2), (3), (4) and (5) are equivalent for a decent space. * `AlgebraicGeometry.Space.FiniteTypeOverField.discretePoints_of_finitePoints_of_isDecentSpace` and `discretePoints_of_zeroTopologicalDimension_of_isDecentSpace` take decency itself, the source's hypothesis, in place of condition `(α)` and of a `T₀` point space. ## Implementation notes **The corrected statement of the tag.** What is true, and what the registrations of this tag across the library state, is in three parts: conditions (2), (4) and (5) are equivalent with no further hypothesis; condition (3) implies them once `|X|` is Kolmogorov, in particular when `X` is decent; and condition (1) implies them when `X` is decent. Conditions (2) and (4) also imply (3) unconditionally — it is only the arrow *out of* (3) that needs the separation hypothesis. Condition (3) implies the others only under a separation hypothesis on `|X|`, so the source's assertion that (2) to (5) are equivalent for every algebraic space locally of finite type over a field is false as written: `𝔸¹_k/ℤ` in characteristic zero has indiscrete point space, hence Krull dimension zero, while failing (2), (4) and (5). That counterexample is **formal, not folklore**: it is `Stacks.Examples.DimensionVersusPointSet.exists_zeroTopologicalDimension_not_discretePoints` of `StacksFrontier/Examples/Spaces/ZeroDimensionalPointsNotDiscrete.lean`, which registers this tag on the negation, so no unrestricted four-way equivalence can be added to this file. The corrected arrow out of (3) is stated for a decent space, where Stacks 03K3 supplies the `T₀` hypothesis of the sharp form `AlgebraicGeometry.Space.FiniteTypeOverField.discretePoints_of_zeroTopologicalDimension`. Condition (1) is strictly stronger than the others even for a decent space — an infinite disjoint union of copies of `Spec k` satisfies (2) to (5) — so the source states it as an implication and so does `discretePoints_of_finitePoints_of_isDecentSpace`. Finiteness of `|X|` makes it compact, so `X` is quasi-compact (Stacks 03E4) and therefore h
<<<<< END library documentation on tag 0ACA, from FinitePointSpaces.lean, module docstring (excerpt) >>>>>

## Tag 0B60 (intersection-lemma-well-defined-special-case)

<<<<< BEGIN Stacks text as printed, tag 0B60 >>>>>
\begin{lemma}
\label{lemma-well-defined-special-case}
Let $X$ be a nonsingular variety. Let
$W \subset X \times \mathbf{P}^1$ be an $(s + 1)$-dimensional subvariety
dominating $\mathbf{P}^1$. Let $W_a$, resp.\ $W_b$ be the fibre of
$W \to \mathbf{P}^1$ over $a$, resp.\ $b$. Let $V$ be a $r$-dimensional
subvariety of $X$ such that $V$ intersects both $W_a$ and
$W_b$ properly. Then $[V] \cdot [W_a]_r \sim_{rat} [V] \cdot [W_b]_r$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0B60 >>>>>

<<<<< BEGIN opening of the section that contains tag 0B60 >>>>>
\section{Intersection products and rational equivalence}
\label{section-intersections-and-rational-equivalence}

\noindent
With definitions as above we show that the intersection product
is well defined modulo rational equivalence. We first deal with a
special case.
<<<<< END opening of the section that contains tag 0B60 >>>>>

<<<<< BEGIN library documentation on tag 0B60, from FibreSpecialCase.lean, comment on the tag attribute (excerpt) >>>>>
the whole lemma with the fibre cycles in their dimension `s`, as the proof and Tag 0B1V use it, at the source's own data: `X` a nonsingular variety over an algebraically closed field (the chapter's convention, Tag 0AZ8) of dimension `dX`, `W ⊆ X × P^1` an integral closed subscheme of dimension `s + 1` dominating `P^1`, `a`, `b` closed points of `P^1` with fibres `W_a`, `W_b` read in `X` as in Tag 0B07, and `V` the closure of a point of dimension `r` with `dim (V ∩ W_a)` and `dim (V ∩ W_b)` at most `r + s - dX`, the proper intersection of Tag 0AZQ written additively. The conclusion is that `[V] · [W_a]_s` and `[V] · [W_b]_s` are rationally equivalent (Tag 02RW), the products being those of Tag 0B08 in the integer expected dimension `r + s - dX`. The source prints `[W_a]_r`; the fibre has dimension `s`, and the statement as printed is `rationallyEquivalent_intersectionProduct_fibreCycle_dimension_r`.
<<<<< END library documentation on tag 0B60, from FibreSpecialCase.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B60, from FibreSpecialCase.lean, comment on the tag attribute (excerpt) >>>>>
as printed, with `[W_a]_r` and `[W_b]_r`, the fibre cycles in the dimension `r` of `V`, the products being those of Tag 0B08 in the integer expected dimension `r + r - dX`; the data are those of `rationallyEquivalent_intersectionProduct_fibreCycle`, the fibres being pure of dimension `s` by Tag 02RK.
<<<<< END library documentation on tag 0B60, from FibreSpecialCase.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B60, from FibreSpecialCase.lean, module docstring (excerpt) >>>>>
nt into the alternating sum of the lengths of `Torᵢ^{𝒪_{X,x}}(𝒪_{V,x}, 𝒪_{W_c,x})`; the flat local homomorphism `𝒪_{X,x} → 𝒪_{X × ℙ¹, σ x}` and its retraction move it to the local ring at `σ x`, where the local form of the associativity of Tag 0B1L and the length formula of Tag 02QF produce the sum over the components `Z` through `σ x` of `e_Z` times the colength of `(t) + 𝔭_Z`, `t` a local equation of `X × c`; that colength is the coefficient of `[Z_c]_n` at `x`. The components through `σ x` are read off the primes of the local ring with `Scheme.fromSpecStalk`. The source's argument restricts to the open complement in `X × ℙ¹` of the fibres containing the components of `(V × ℙ¹) ∩ W` of excess dimension and invokes the projection formula of Tag 0B10 there; working one point of `X × c` at a time needs neither, since such components do not pass through `X × c`. ## Main results * `Stacks.Intersection.RationalEquivalence.torFormulaCycleIntersectionProduct_fibre_eq` — the identity `[V] · [W_σ]_s = ∑_Z e_Z [Z_σ]_n` along a section `σ` of the projection whose image is an effective Cartier divisor. * `Stacks.Intersection.RationalEquivalence.relativeDimension_genericPoints_comap_eq` — the fibre `W_σ` is pure of dimension `s` (Tag 02RK). * `Stacks.Intersection.RationalEquivalence.rationallyEquivalent_intersectionProduct_fibreCycle` — **Tag 0B60**, with the fibre cycles `[W_a]_s`. * `rationallyEquivalent_intersectionProduct_fibreCycle_dimension_r`, in the same namespace — **Tag 0B60** as printed, with `[W_a]_r`. ## Implementation notes The source writes `[W_a]_r` for the cycle of the fibre. The fibre has dimension `s`, and the cycle the proof and Tag 0B1V use is `[W_a]_s`; both readings are registered, the printed one following from the other because the fibres are pure of dimension `s`, so `[W_a]_r = 0` for `r ≠ s`. Closed subvarieties are the reduced closures of points, as in Tag 0B1L, and `W_a` is the scheme-theoretic fibre `W.comap σ_a` of Tag 0B07. Proper intersection of `V` with the `s`-dimensional fibre is the bound `dim (V ∩ W_a) ≤ r + s - dim X` of Tag 0AZQ, written additively; the empty intersection has dimension `⊥` and satisfies it. The expected dimension `r + s - dim X` is an integer. ## References * [Stacks Project, Tag 0B60](https://stacks.math.columbia.edu/tag/0B60) * [Stacks Project, Tag 0B07](https://stacks.math.columbia.edu/tag/0B07) * [Stacks Project, Tag 0B0W](https://stacks.math.columbia.edu/tag/0B0W) * [Stacks Project, Tag 0B1L](https://stacks.math.columbia.edu/tag/0B1L) * [Stacks Project, Tag 02QF](https://stacks.math.columbia.edu/tag/02QF) -/
<<<<< END library documentation on tag 0B60, from FibreSpecialCase.lean, module docstring (excerpt) >>>>>

## Tag 0AIW (formal-spaces-remark-ideals-of-definition)

<<<<< BEGIN Stacks text as printed, tag 0AIW >>>>>
\begin{remark}[Ideals of definition]
\label{remark-ideals-of-definition}
Let $\mathfrak X$ be a formal scheme \`a la EGA.
An {\it ideal of definition} for $\mathfrak X$ is an ideal sheaf
$\mathcal{I} \subset \mathcal{O}_\mathfrak X$ such that
for all $\mathfrak U \subset \mathfrak X$ affine formal open subscheme
the ideal
$\mathcal{I}(\mathfrak U) \subset \mathcal{O}_\mathfrak X(\mathfrak U)$
is an ideal of definition of the admissible topological ring
$\mathcal{O}_\mathfrak X(\mathfrak U)$.
It suffices to check the condition on the members of an affine open covering.
We do {\bf not} get the same correspondence between ideals of definition
and thickenings $Z \to h_\mathfrak X$ as in
Remark \ref{remark-weak-ideals-of-definition}; an example
is given in Example \ref{example-david-hansen}.
A {\it fundamental system of ideals of definition}
is a collection of ideals of definition
$\mathcal{I}_\lambda$ such that on every affine open
formal subscheme $\mathfrak U \subset \mathfrak X$ the
ideals
$$
I_\lambda = \mathcal{I}_\lambda(\mathfrak U) \subset
A = \Gamma(\mathfrak U, \mathcal{O}_\mathfrak X)
$$
form a fundamental system of ideals of definition of the
admissible topological ring $A$. It suffices to check
on the members of an affine open covering. Suppose that $\mathfrak X$
is quasi-compact and that $\{\mathcal{I}_\lambda\}_{\lambda \in \Lambda}$
is a fundamental system of weak ideals of definition.
If $A$ is an admissible topological ring then all
sufficiently small open ideals are ideals of definition
(namely any open ideal contained in an ideal of definition
is an ideal of definition). Thus since we only need to check
on the finitely many members of an affine open covering
we see that $\mathcal{I}_\lambda$ is an ideal of definition
for $\lambda$ sufficiently large. Using the discussion in
Remark \ref{remark-weak-ideals-of-definition} we conclude that
the formal algebraic space $h_\mathfrak X$ associated to
the quasi-compact formal scheme $\mathfrak X$ \`a la EGA
is a colimit of schemes as in Lemma \ref{lemma-colimit-is-formal}
if and only if there exists a fundamental system of ideals of definition
for $\mathfrak X$.
\end{remark}
<<<<< END Stacks text as printed, tag 0AIW >>>>>

<<<<< BEGIN opening of the section that contains tag 0AIW >>>>>
\section{Colimits of algebraic spaces along thickenings}
\label{section-global-colimits}

\noindent
A special type of formal algebraic space is one which can globally
be written as a cofiltered colimit of algebraic spaces along
thickenings as in the following lemma. We will see later
(in Section \ref{section-quasi-compact-quasi-separated})
that any quasi-compact and quasi-separated formal algebraic space
is such a global colimit.
<<<<< END opening of the section that contains tag 0AIW >>>>>

<<<<< BEGIN library documentation on tag 0AIW, from IdealOfDefinition.lean, comment on the tag attribute (excerpt) >>>>>
`ℐ_λ` is an ideal of definition for `λ` large, on a quasi-compact formal scheme à la EGA, over the members of a finite affine open covering, which is what the source's argument proves; `hdir` and `hne` are the source's directed index set `Λ`. Over every affine formal open the step is false for arbitrary ideal sheaves (erratum in errata.md, `not_forall_exists_isIdealOfDefinitionOn_of_isFundamentalSystemOfWeakIdealsOfDefinitionOn`) and holds for systems cut out by their sections, `exists_forall_isIdealOfDefinitionOn_of_isCutOutOn`
<<<<< END library documentation on tag 0AIW, from IdealOfDefinition.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIW, from IdealOfDefinitionColimit.lean, comment on the tag attribute (excerpt) >>>>>
corrected form: for 𝔛 quasi-compact, h_𝔛 is a colimit of schemes as in Lemma 0AIU (colimit in fppf sheaves) iff there exists a fundamental system of ideals of definition for 𝔛 cut out by their sections over the affine formal opens (erratum in errata.md); the direction from fundamental system to colimit as printed is false: see FormalScheme.not_forall_isFppfColimitOfThickenings_of_exists; the direction from colimit to fundamental system holds for arbitrary ideal sheaves, exists_isFundamentalSystemOfIdealsOfDefinitionOn_of_isFppfColimitOfThickenings
<<<<< END library documentation on tag 0AIW, from IdealOfDefinitionColimit.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIW, from IdealOfDefinitionCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0AIW, the eventual ideals of definition, is false as printed.** It is not true that on every quasi-compact formal scheme à la EGA a fundamental system `{ℐ_λ}` of weak ideals of definition consists of ideals of definition for `λ` sufficiently large, even for a nonempty system directed by inclusion: in the system of `exists_isFundamentalSystemOfWeakIdealsOfDefinitionOn_forall_not_isIdealOfDefinitionOn` no member at all is an ideal of definition over the affine formal opens. The source's argument shows that `ℐ_λ(𝔘)` is an ideal of definition for `λ` large on the finitely many members `𝔘` of an affine open covering, which is true (`exists_isIdealOfDefinition_of_isFormalScheme`), and concludes by the locality claim refuted in `not_forall_isIdealOfDefinitionOn_of_cover`. -/
<<<<< END library documentation on tag 0AIW, from IdealOfDefinitionCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIW, from IdealOfDefinitionCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0AIW, the locality of the ideal-of-definition condition, is false as printed.** It is not true that an ideal sheaf on a formal scheme à la EGA is an ideal of definition as soon as its ideals of sections over the members of an affine open covering are ideals of definition: on the pseudo-discretisation of `Spec (ℤ[X₀, X₁, …] / (X_k ^ (k + 1)))` the sections with nilpotent germs vanishing outside `D(n!)` are zero over the whole space, which is affine, and are not an ideal of definition over `D(n!)`. The corrected statement checks the condition on the affine formal opens contained in the members of the covering: `IdealSheaf.isIdealOfDefinitionOn_of_cover`. -/
<<<<< END library documentation on tag 0AIW, from IdealOfDefinitionCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIW, from IdealOfDefinitionCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0AIW, the locality of the fundamental-system condition, is false as printed.** It is not true that a family of ideals of definition on a formal scheme à la EGA is a fundamental system as soon as its ideals of sections form a neighbourhood basis of zero over the members of an affine open covering, even for a nonempty directed family whose members are ideals of definition over every affine formal open: on the pseudo-discretisation of `Spec (ℤ[X₀, X₁, …] / (X_k ^ (k + 1)))` the sections whose germs are multiples of the germ of `X₁`, vanishing outside `D(n!)`, form an ideal of definition which is zero over the whole space, which is affine, but whose sections over `D(n!)`, which are discrete, contain `X₁ ≠ 0`. The corrected statement checks the condition on the affine formal opens contained in the members of the covering: `isFundamentalSystemOfIdealsOfDefinitionOn_of_cover_of_directed`. -/
<<<<< END library documentation on tag 0AIW, from IdealOfDefinitionCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AIW, from IdealOfDefinitionColimit.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0AIW.** The functor of points `h_𝔛` of a quasi-compact formal scheme `𝔛` à la EGA is a colimit of schemes along thickenings in fppf sheaves, as in Stacks 0AIU, if and only if `𝔛` has a fundamental system of ideals of definition cut out by their sections over the affine formal opens. This is the corrected form of the remark. The "only if" direction holds without the cut-out condition (`FormalScheme.exists_isFundamentalSystemOfIdealsOfDefinitionOn_of_isFppfColimitOfThickenings`). The source's definition of an ideal of definition is sectionwise and does not ask for the cut-out condition (the analogue of `ℐ|_𝔘 = ℐ(𝔘)^Δ` in EGA), and with it the "if" direction is false (`FormalScheme.not_forall_isFppfColimitOfThickenings_of_exists`). -/
<<<<< END library documentation on tag 0AIW, from IdealOfDefinitionColimit.lean, declaration docstring (excerpt) >>>>>

