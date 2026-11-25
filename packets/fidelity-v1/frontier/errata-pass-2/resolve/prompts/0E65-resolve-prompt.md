# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0E65, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the real conic C = V(T0^2 + T1^2) inside the plane cubic X = V(T2 (T0^2 + T1^2)) is a rational bridge in the source's sense, given that over the complex numbers it becomes two lines meeting in a point.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0E65, and what the library proves instead. Say whether the documentation
makes this claim about 0E65 itself or about a neighbouring tag.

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

    0E65 | VERDICT | KIND | CORRECTION | one sentence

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

## Tag 0E65 (curves-lemma-rational-bridge-field-extension)

<<<<< BEGIN Stacks text as printed, tag 0E65 >>>>>
\begin{lemma}
\label{lemma-rational-bridge-field-extension}
Let $k$ be a field. Let $X$ be a proper scheme over $k$ having dimension $1$
and $H^0(X, \mathcal{O}_X) = k$. Assume the singularities of $X$ are
at-worst-nodal. Let $C \subset X$ be a rational bridge
(Example \ref{example-rational-bridge}).
For any field extension $K/k$ the base change $C_K \subset X_K$
is a finite disjoint union of rational bridges.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E65 >>>>>

<<<<< BEGIN opening of the section that contains tag 0E65 >>>>>
\section{Contracting rational bridges}
\label{section-contracting-rational-bridges}

\noindent
In this section we discuss the next simplest possible case (after the case
discussed in Section \ref{section-contracting-rational-tails}) of contracting
a scheme to improve positivity properties of its canonical sheaf.
<<<<< END opening of the section that contains tag 0E65 >>>>>

<<<<< BEGIN library documentation on tag 0E65, from BaseChangeUnion.lean, comment on the tag attribute (excerpt) >>>>>
Corrected statement. Stacks asserts that C_K is a finite DISJOINT union of rational bridges; that is false as printed: for the rational bridge C = V(T₀² + T₁²) of X = V(T₂(T₀² + T₁²)) ⊂ P²_ℝ, the base change C_ℂ is two lines meeting in a point, connected and reducible (`Stacks.Curves.DegenerateConic.not_exists_iso_sigma_isRationalBridge_degenerateConic`). Proved here at the tag's own hypotheses, for every field extension K/k, with disjoint union replaced by union: C_K is the scheme-theoretic union of finitely many rational bridges of X_K, the reduced irreducible components of X_K over C.
<<<<< END library documentation on tag 0E65, from BaseChangeUnion.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0E65, from BaseChangeUnion.lean, declaration docstring (excerpt) >>>>>
/-! # Rational bridges after an arbitrary extension of the ground field: the union form Let `X` be a proper one-dimensional scheme over a field `k` with `H⁰(X, 𝒪_X) = k` and at worst nodal singularities, and let `C ⊆ X` be a rational bridge. For an *arbitrary* field extension `K/k` the inverse image of `C` in the base change `X_K` is the scheme-theoretic union of the reduced structures on the irreducible components of `X_K` lying over `C`, and every one of those components is a rational bridge of `X_K`. ## Main results * `AlgebraicGeometry.exists_finset_isRationalBridge_baseChange`: **[Stacks, Tag 0E65], corrected** from a disjoint union to a union (the disjoint form is false as printed), for an arbitrary field extension. * `Stacks.Curves.isRationalBridge_vanishingIdeal_component_baseChange`: an irreducible component of `X_K` lying over a rational bridge is itself a rational bridge. * `Stacks.Curves.finrank_sup_complementaryCurveIdeal_component_eq_two_of_isRationalBridge`: over a separably closed extension `Ω/k` every irreducible component of `C_Ω` has complementary degree two. * `AlgebraicGeometry.genus_toSpecΓ_eq_zero_of_genus_eq_zero` and `AlgebraicGeometry.genus_eq_zero_of_genus_toSpecΓ_eq_zero`: for a proper integral scheme over a field, the genus over the ground field and the genus over the field of global functions vanish together. * `Stacks.Curves.genus_eq_zero_of_support_subset`: a reduced one-dimensional closed subcurve of a genus-zero reduced one-dimensional closed subcurve has genus zero. ## How the descent runs The complementary degree of a component of `C_K` is read off at the algebraic closure `Ω` of `K`. There the bookkeeping identity `Stacks.Curves.sum_finrank_sup_complementaryCurveIdeal_eq` applies to the inverse image of the component, whose own components all have complementary degree two by `Stacks.Curves.finrank_sup_complementaryCurveIdeal_component_eq_two` — the symmetry input of that statement being the conjugacy of the components of `C_Ω` over a separably closed extension, `Stacks.Curves.finrank_sup_complementaryCurveIdeal_eq_of_image_eq` — and the identity then collapses to `deg (Z ∩ X') = 2 h⁰(Z)`. Both sides descend to `K`, the left one by `Stacks.Curves.finrank_structureSheafCohomology_zero_sup_complementaryCurveIdeal_comap` and the right one by `AlgebraicGeometry.finrank_structureSheafCohomology_zero_comap_baseCha
<<<<< END library documentation on tag 0E65, from BaseChangeUnion.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0E65, from BaseChangeUnion.lean, module docstring (excerpt) >>>>>
/-- **[Stacks, Tag 0E65] in the union form.** Let `X` be a proper one-dimensional scheme over a field `k` with `H⁰(X, 𝒪_X) = k` and at worst nodal singularities, and let `C ⊆ X` be a rational bridge. For an arbitrary field extension `K/k` — no normality, separability, algebraicity or finiteness is assumed — the inverse image of `C` in the base change `X_K` is the scheme-theoretic *union* of a finite set of rational bridges of `X_K`, namely of the reduced structures on the irreducible components of `X_K` lying over `C`. The tag asserts a *disjoint* union, which is false as printed: over `k = ℝ` the component `C = V(T₀² + T₁²)` of the plane cubic `X = V(T₂(T₀² + T₁²)) ⊂ P²_ℝ` is a rational bridge, while `C_ℂ = V(T₀ + iT₁) ∪ V(T₀ - iT₁)` is connected and reducible, so it is not a disjoint union of integral schemes; `Stacks.Curves.DegenerateConic.not_exists_iso_sigma_isRationalBridge_degenerateConic` refutes the disjoint conclusion for this conic. This statement is the corrected tag: the same hypotheses, with "finite disjoint union" replaced by "finite union". The disjoint form holds when the bridge is moreover geometrically integral over its field of global functions `k' = Γ(C, 𝒪_C)`, and is `AlgebraicGeometry.exists_iso_sigma_isRationalBridge_baseChange`. The dichotomy behind the repair is this: a rational bridge is either geometrically integral over `k'`, and then `C_K` really is a disjoint union of `[k' ⊗_k K : K]`-many bridges, or it acquires two geometric components, meeting in one point and carrying one point of `C ∩ X'` each. In the second case the two components of `C_K` meet, so no disjoint decomposition exists, while the union form is still correct and is what this statement proves. What makes each component come out with complementary degree exactly two is a symmetry: over a separably closed extension the components of `C_Ω` all have the same image in `X` and are therefore conjugate, so their complementary degrees agree (`Stacks.Curves.finrank_sup_complementaryCurveIdeal_eq_of_image_eq`). The counting identity `Stacks.Curves.sum_finrank_sup_complementaryCurveIdeal_eq` alone does not suffice: it only says that the complementary degrees sum to twice the number of components, which a chain of three components with degrees `(1, 4, 1
<<<<< END library documentation on tag 0E65, from BaseChangeUnion.lean, module docstring (excerpt) >>>>>

# 2. The printed proof of 0E65

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Let $k''/k'/k$ be as in the example.
Since $k'/k$ is finite separable, we see that
$k' \otimes_k K = K'_1 \times \ldots \times K'_n$
is a finite product of finite separable extensions $K'_i/K$.
The corresponding product decomposition
$k'' \otimes_k K = \prod K''_i$ gives degree $2$
separable algebra extensions $K''_i/K'_i$.
Set $C_i = C_{K'_i}$. Then $C_K = \coprod C_i$
and therefore each $C_i$ has genus $0$ (viewed as a curve
over $K'_i$), because $H^1(C_K, \mathcal{O}_{C_K}) = 0$
by flat base change.
Finally, we have $X'_K \cap C_i = \Spec(K''_i)$ has degree $2$
over $K'_i$ as desired.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0E3M (curves-example-rational-bridge) >>>>>
\begin{example}[Contracting a rational bridge]
\label{example-rational-bridge}
Let $k$ be a field. Let $X$ be a proper scheme over $k$ having dimension $1$
and $H^0(X, \mathcal{O}_X) = k$. Assume the singularities of $X$ are
at-worst-nodal.
A {\it rational bridge} will be an irreducible component $C \subset X$
(viewed as an integral closed subscheme) with the following properties
\begin{enumerate}
\item $X' \not = \emptyset$ where $X' \subset X$ is the scheme theoretic closure
of $X \setminus C$,
\item the scheme theoretic intersection $C \cap X'$
has degree $2$ over $H^0(C, \mathcal{O}_C)$, and
\item $C$ has genus zero.
\end{enumerate}
Set $k' = H^0(C, \mathcal{O}_C)$ and
$k'' = H^0(C \cap X', \mathcal{O}_{C \cap X'})$.
Then $k'$ is a field (Varieties, Lemma
\ref{varieties-lemma-proper-geometrically-reduced-global-sections})
and $\dim_{k'}(k'') = 2$. Since there are at least
two irreducible components of $X$ passing through
each point of $C \cap X'$, we conclude these points are nodes of $X$
and smooth points on both $C$ and $X'$
(Lemma \ref{lemma-closed-subscheme-nodal-curve}).
Hence $k'/k$ is a finite separable extension of fields
and $k''/k'$ is either a degree $2$ separable extension of fields
or $k'' = k' \times k'$ (Lemma \ref{lemma-nodal}). By
Section \ref{section-pushouts} there exists a pushout
$$
\xymatrix{
C \cap X' \ar[r] \ar[d] &
X' \ar[d]^a \\
\Spec(k') \ar[r] &
Y
}
$$
with many good properties (all of which we will use below without
further mention). Let $y \in Y$ be the image of $\Spec(k') \to Y$.
Then
$$
\mathcal{O}_{Y, y}^\wedge \cong k'[[s, t]]/(st)
\quad\text{or}\quad
\mathcal{O}_{Y, y}^\wedge \cong
\{f \in k''[[s]] : f(0) \in k'\}
$$
depending on whether $C \cap X'$ has $2$ or $1$ points.
This follows from Lemma \ref{lemma-complete-local-ring-pushout}
and the fact that $\mathcal{O}_{X', p} \cong \kappa(p)[[t]]$
for $p \in C \cap X'$ by More on Algebra, Lemma
\ref{more-algebra-lemma-power-series-over-residue-field}.
Thus we see that $y \in Y$ is a node, see Lemmas \ref{lemma-nodal}
and \ref{lemma-2-branches-delta-1} and in particular the discussion
of Case II in the proof of (2) $\Rightarrow$ (1) in
Lemma \ref{lemma-2-branches-delta-1}.
Thus the singularities of $Y$ are at-worst-nodal.

\medskip\noindent
We can extend the commutative diagram above to a diagram
$$
\xymatrix{
C \cap X' \ar[r] \ar[d] &
X' \ar[d]^a \ar[r] & X \ar[ld]^c &
C \ar[ld] \ar[l] \\
\Spec(k') \ar[r] &
Y &
\Spec(k') \ar[l]
}
$$
where the two lower horizontal arrows are the same. Namely, $X$ is the
scheme theoretic union of $X'$ and $C$ (thus a pushout by
Morphisms, Lemma \ref{morphisms-lemma-scheme-theoretic-union})
and the morphisms $C \to Y$ and $X' \to Y$ agree on $C \cap X'$.
Finally, we claim that
$$
c_*\mathcal{O}_X = \mathcal{O}_Y
\quad\text{and}\quad
R^1c_*\mathcal{O}_X = 0
$$
To see this use the exact sequence
$$
0 \to \mathcal{O}_X \to
\mathcal{O}_C \oplus \mathcal{O}_{X'} \to
\mathcal{O}_{C \cap X'} \to 0
$$
of Morphisms, Lemma \ref{morphisms-lemma-scheme-theoretic-union}.
The long exact sequence of higher direct images is
$$
0 \to c_*\mathcal{O}_X \to c_*\mathcal{O}_C \oplus c_*\mathcal{O}_{X'} \to
c_*\mathcal{O}_{C \cap X'} \to
R^1c_*\mathcal{O}_X \to
R^1c_*\mathcal{O}_C \oplus R^1c_*\mathcal{O}_{X'}
$$
Since $c|_{X'} = a$ is affine we see that
$R^1c_*\mathcal{O}_{X'} = 0$.
Since $c|_C$ factors as $C \to \Spec(k') \to X$ and since
$C$ has genus zero, we find that $R^1c_*\mathcal{O}_C = 0$.
Since $\mathcal{O}_{X'} \to \mathcal{O}_{C \cap X'}$ is
surjective and since $c|_{X'}$ is affine, we see that
$c_*\mathcal{O}_{X'} \to c_*\mathcal{O}_{C \cap X'}$
is surjective. This proves that $R^1c_*\mathcal{O}_X = 0$.
Finally, we have
$\mathcal{O}_Y = c_*\mathcal{O}_X$ by
the exact sequence and
the description of the structure sheaf of the pushout
in More on Morphisms, Proposition
\ref{more-morphisms-proposition-pushout-along-closed-immersion-and-integral}.

\medskip\noindent
All of this means that $Y$ is also a proper scheme over $k$
having dimension $1$ and $H^0(Y, \mathcal{O}_Y) = k$
whose singularities are at-worst-nodal
(Lemma \ref{lemma-closed-subscheme-nodal-curve})
and that $Y$ has the same genus as $X$.
We will say $c : X \to Y$ is the
{\it contraction of a rational bridge}.
\end{example}
<<<<< END Stacks text as printed, tag 0E3M >>>>>

<<<<< BEGIN Stacks text as printed, tag 0E64 (curves-lemma-rational-bridge-zero) >>>>>
\begin{lemma}
\label{lemma-rational-bridge-zero}
Let $k$ be a field. Let $X$ be a proper scheme over $k$ having dimension $1$
and $H^0(X, \mathcal{O}_X) = k$. Assume the singularities of $X$ are
at-worst-nodal. Let $C \subset X$ be a rational bridge
(Example \ref{example-rational-bridge}). Then $\deg(\omega_X|_C) = 0$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E64 >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN BaseChangeUnion.lean, module docstring >>>>>
/-!
# Rational bridges after an arbitrary extension of the ground field: the union form

Let `X` be a proper one-dimensional scheme over a field `k` with `H⁰(X, 𝒪_X) = k` and at worst
nodal singularities, and let `C ⊆ X` be a rational bridge. For an *arbitrary* field extension
`K/k` the inverse image of `C` in the base change `X_K` is the scheme-theoretic union of the
reduced structures on the irreducible components of `X_K` lying over `C`, and every one of those
components is a rational bridge of `X_K`.

## Main results

* `AlgebraicGeometry.exists_finset_isRationalBridge_baseChange`: **[Stacks, Tag 0E65], corrected**
  from a disjoint union to a union (the disjoint form is false as printed), for an arbitrary
  field extension.
* `Stacks.Curves.isRationalBridge_vanishingIdeal_component_baseChange`: an irreducible component
  of `X_K` lying over a rational bridge is itself a rational bridge.
* `Stacks.Curves.finrank_sup_complementaryCurveIdeal_component_eq_two_of_isRationalBridge`: over
  a separably closed extension `Ω/k` every irreducible component of `C_Ω` has complementary
  degree two.
* `AlgebraicGeometry.genus_toSpecΓ_eq_zero_of_genus_eq_zero` and
  `AlgebraicGeometry.genus_eq_zero_of_genus_toSpecΓ_eq_zero`: for a proper integral scheme over a
  field, the genus over the ground field and the genus over the field of global functions vanish
  together.
* `Stacks.Curves.genus_eq_zero_of_support_subset`: a reduced one-dimensional closed subcurve of a
  genus-zero reduced one-dimensional closed subcurve has genus zero.

## How the descent runs

The complementary degree of a component of `C_K` is read off at the algebraic closure `Ω` of `K`.
There the bookkeeping identity `Stacks.Curves.sum_finrank_sup_complementaryCurveIdeal_eq` applies
to the inverse image of the component, whose own components all have complementary degree two by
`Stacks.Curves.finrank_sup_complementaryCurveIdeal_component_eq_two` — the symmetry input of that
statement being the conjugacy of the components of `C_Ω` over a separably closed extension,
`Stacks.Curves.finrank_sup_complementaryCurveIdeal_eq_of_image_eq` — and the identity then
collapses to `deg (Z ∩ X') = 2 h⁰(Z)`. Both sides descend to `K`, the left one by
`Stacks.Curves.finrank_structureSheafCohomology_zero_sup_complementaryCurveIdeal_comap` and the
right one by `AlgebraicGeometry.finrank_structureSheafCohomology_zero_comap_baseChange`, and the
tower formula `AlgebraicGeometry.finrank_structureSheafCohomology_zero_intersection_eq_mul` turns
the resulting equality into the *relative* degree two that the rational-bridge condition asks for.

The genus clause is obtained the same way round: the inverse image of the component in `X_Ω` is a
closed subcurve of the genus-zero `C_Ω`, hence of genus zero by
`Stacks.Curves.genus_eq_zero_of_support_subset`, and the genus is unchanged by base change.

## Implementation notes

The rational-bridge condition takes the genus over the field of global functions of the bridge,
while base change of the genus is a statement over the ground field. The two are related by
`AlgebraicGeometry.genus_toSpecΓ_eq_zero_of_genus_eq_zero` and its converse: the two cohomology
modules
`H¹(Z, 𝒪_Z)` are restrictions of scalars of one and the same cohomology module of the sheaf of
modules on `Z`, so they have the same underlying group and vanish together, and over a field a
finite-dimensional space is of dimension zero exactly when it vanishes.

The extension `Ω/K` is taken algebraically closed rather than merely separably closed so that the
intermediate field `K` needs no hypothesis at all: everything used of `Ω` is that it is separably
closed, and `AlgebraicClosure K` supplies that for every `K`.

## References

* [Stacks Project, Tag 0E65](https://stacks.math.columbia.edu/tag/0E65)
* [Stacks Project, Tag 0E3M](https://stacks.math.columbia.edu/tag/0E3M)
* [Stacks Project, Tag 04KX](https://stacks.math.columbia.edu/tag/04KX)
-/
<<<<< END BaseChangeUnion.lean, module docstring >>>>>

<<<<< BEGIN BaseChangeUnion.lean, declaration docstring >>>>>
/-- **[Stacks, Tag 0E65] in the union form.** Let `X` be a proper one-dimensional scheme over a
field `k` with `H⁰(X, 𝒪_X) = k` and at worst nodal singularities, and let `C ⊆ X` be a rational
bridge. For an arbitrary field extension `K/k` — no normality, separability, algebraicity or
finiteness is assumed — the inverse image of `C` in the base change `X_K` is the
scheme-theoretic *union* of a finite set of rational bridges of `X_K`, namely of the reduced
structures on the irreducible components of `X_K` lying over `C`.

The tag asserts a *disjoint* union, which is false as printed: over `k = ℝ` the component
`C = V(T₀² + T₁²)` of the plane cubic `X = V(T₂(T₀² + T₁²)) ⊂ P²_ℝ` is a rational bridge, while
`C_ℂ = V(T₀ + iT₁) ∪ V(T₀ - iT₁)` is connected and reducible, so it is not a disjoint union of
integral schemes;
`Stacks.Curves.DegenerateConic.not_exists_iso_sigma_isRationalBridge_degenerateConic` refutes
the disjoint conclusion for this conic. This statement is the corrected tag: the same hypotheses,
with "finite disjoint union" replaced by "finite union". The disjoint form holds when the bridge
is moreover geometrically integral over its field of global functions `k' = Γ(C, 𝒪_C)`, and is
`AlgebraicGeometry.exists_iso_sigma_isRationalBridge_baseChange`.

The dichotomy behind the repair is this: a rational bridge is either geometrically integral over
`k'`, and then `C_K` really is a disjoint union of `[k' ⊗_k K : K]`-many bridges, or it acquires
two geometric components, meeting in one point and carrying one point of `C ∩ X'` each. In the
second case the two components of `C_K` meet, so no disjoint decomposition exists, while the
union form is still correct and is what this statement proves.

What makes each component come out with complementary degree exactly two is a symmetry: over a
separably closed extension the components of `C_Ω` all have the same image in `X` and are
therefore conjugate, so their complementary degrees agree
(`Stacks.Curves.finrank_sup_complementaryCurveIdeal_eq_of_image_eq`). The counting identity
`Stacks.Curves.sum_finrank_sup_complementaryCurveIdeal_eq` alone does not suffice: it only says
that the complementary degrees sum to twice the number of components, which a chain of three
components with degrees `(1, 4, 1)` satisfies just as well. -/
<<<<< END BaseChangeUnion.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0E65 | stands | false-statement | natural | Over ℝ the conic C = V(T₀² + T₁²) in X = V(T₂(T₀² + T₁²)) is a rational bridge, but C_ℂ is two lines meeting at a point, so it is not a disjoint union of bridges.

**0E65.** The example is an instance of the hypotheses:
- X is a reduced plane cubic over ℝ with H⁰ = ℝ.
- Its singularities are nodes at (0:0:1) and at the degree-2 point C∩L.
- C is an irreducible conic with H⁰(C,𝒪) = ℝ and H¹ = 0, and C∩X′ has degree 2.
Over ℂ, X_ℂ is a triangle: each line in C_ℂ is a bridge, but the two lines meet. C_K is reduced (Cohen–Macaulay and generically smooth), so the union form makes sense. The bridge definition is not pasted; I checked against it from memory.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0E65 | undecided | false-statement | unclear | The conic splits as claimed, but the packet omits the source’s definition of a rational bridge.

**0E65.** The real conic is integral, has arithmetic genus zero, and meets the complementary line in degree two. Over \(\mathbf C\) its two lines meet, giving a connected reducible curve. This defeats disjointness if the source defines bridges as integral components with those numerical properties. A requirement of geometric integrality over the constant field would exclude it. The referenced Example is decisive.
<<<<< END Reader B >>>>>
