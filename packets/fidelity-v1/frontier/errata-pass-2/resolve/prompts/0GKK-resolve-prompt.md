# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0GKK, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the printed statement or proof of 0GKK specifies the maps of the triangle, so that a sign in it can be wrong, or whether it asserts only that a distinguished triangle of that shape exists.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0GKK, and what the library proves instead. Say whether the documentation
makes this claim about 0GKK itself or about a neighbouring tag.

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

    0GKK | VERDICT | KIND | CORRECTION | one sentence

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

## Tag 0GKK (more-etale-lemma-mayer-vietoris-shriek)

<<<<< BEGIN Stacks text as printed, tag 0GKK >>>>>
\begin{lemma}
\label{lemma-mayer-vietoris-shriek}
Let $X$ be a scheme. Let $X = U \cup V$ with $U$ and $V$ open.
Let $\Lambda$ be a ring. Let $K \in D(X_\etale, \Lambda)$. There
is a distinguished triangle
$$
j_{U \cap V!}K|_{U \cap V} \to
j_{U!}K|_U \oplus j_{V!}K|_V \to K \to 
j_{U \cap V!}K|_{U \cap V}[1]
$$
in $D(X_\etale, \Lambda)$ with obvious notation.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GKK >>>>>

<<<<< BEGIN opening of the section that contains tag 0GKK >>>>>
\section{Derived upper shriek for locally quasi-finite morphisms}
\label{section-derived-duality-locally-quasi-finite}

\noindent
We can take the derived versions of the functors in
Section \ref{section-duality-locally-quasi-finite}
and obtain the following.
<<<<< END opening of the section that contains tag 0GKK >>>>>

<<<<< BEGIN library documentation on tag 0GKK, from CoverTriangle.lean, module docstring (excerpt) >>>>>
s on the small étale site of `X` there is a distinguished triangle `j_{U ∩ V!} K|_{U ∩ V} ⟶ j_{U!} K|_U ⊕ j_{V!} K|_V ⟶ K ⟶ (j_{U ∩ V!} K|_{U ∩ V})[1]`. ## Main definitions * `Stacks.EtaleCohomology.coverComparison`: for an étale morphism factoring through an open immersion `j`, the canonical map `j_{W!} j_W^{-1} ⟶ j_! j^{-1}` over the identity functor. * `Stacks.EtaleCohomology.coverBiprod`: the functor `F ↦ j_{U!}F|_U ⊕ j_{V!}F|_V`. * `Stacks.EtaleCohomology.coverToBiprod` and `Stacks.EtaleCohomology.coverFromBiprod`: the two maps `j_{U ∩ V!}F|_{U ∩ V} ⟶ j_{U!}F|_U ⊕ j_{V!}F|_V ⟶ F` of the Mayer--Vietoris sequence. ## Main results * `Stacks.EtaleCohomology.shortExact_coverShortComplex`: the resulting short complex of abelian sheaves is short exact. * `Stacks.EtaleCohomology.exists_distTriang_cover`: **Stacks Project, Tag 0GKK** for abelian coefficients, the distinguished triangle above. * `Stacks.EtaleCohomology.isIso_of_isIso_etaleAbelianInverseImage_family`: a family of morphisms to `X` whose images cover `X` jointly reflects isomorphisms of abelian sheaves on `X_étale`. ## The sign The source displays the sequence `0 → j_{U ∩ V!}F|_{U ∩ V} → j_{U!}F|_U ⊕ j_{V!}F|_V → F → 0` without signs. It is exact only with a sign: on `U ∩ V` both summands restrict to `F` and the two canonical maps to `F` agree, so an unsigned first map composes with the second to twice the inclusion rather than to zero. The first map below is therefore `(ι, -ι)`, the second `(ε_U, ε_V)`; that is the corrected form, and it is what the source's own proof supports. ## Coefficients Stacks Tag 0GKK is stated for an arbitrary coefficient ring `Λ` and the derived category `D(X_étale, Λ)`. The theorem below is the case of abelian sheaves, that is `Λ = ℤ`. Nothing in the argument uses the coefficients, and the same proof over an arbitrary `Λ` is `Stacks.EtaleCohomology.exists_distTriang_etaleModuleCover` in `StacksFrontier.AlgebraicGeometry.EtaleCohomology.ExtensionByZero.CoverTriangleModules`, which carries the unrestricted tag. ## Implementation notes The proof is the source's: the four functors involved are exact, so it suffices to produce the short exact sequence of abelian sheaves, and that is checked at geometric points. The family of geometric points used is the one indexed by the points of `X`, through `Stacks.EtaleCohomology.isIso_of_isIso_etaleAbelianInverseImage_family`, a family version of the two-member statement already in `StacksFrontier.AlgebraicGeometry.EtaleCohomology.ExtensionByZero.OpenClosedSequence`. At a geometric point `x` the sequence falls into three cases and each is formal, by `CategoryTheory.ShortComplex.shortExact_biprodMayerVietoris_of_isIso_fst` and its companion: the counit `j_! j^{-1}F ⟶ F` becomes invertible after inverse image along any morphism factoring through `j`, and the two extensions by zero vanish after inverse image along a morphism whose image misses the open. No stalk of an extension by zero is computed. The comparison `j_{W!}j_W^{-1} ⟶ j_! j^{-1}` for `W` inside `U` is obtained from the adjunction `j_{W!} ⊣ j_W^{-1}`, the transpose being the inverse of the restriction to `W` of the counit of `j_! ⊣ j^{-1}`; that inverse is natur
<<<<< END library documentation on tag 0GKK, from CoverTriangle.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GKK, from CoverTriangleModules.lean, module docstring (excerpt) >>>>>
taleModuleCoverComparison`: for an étale morphism factoring through an open immersion `j`, the canonical map `j_{W!} j_W^{-1} ⟶ j_! j^{-1}`. * `Stacks.EtaleCohomology.etaleModuleCoverBiprod`: the functor `F ↦ j_{U!}F|_U ⊕ j_{V!}F|_V`. * `Stacks.EtaleCohomology.etaleModuleCoverToBiprod` and `Stacks.EtaleCohomology.etaleModuleCoverFromBiprod`: the two maps of the Mayer--Vietoris sequence. ## Main results * `Stacks.EtaleCohomology.shortExact_etaleModuleCoverShortComplex`: the resulting short complex of sheaves of `Λ`-modules is short exact. * `Stacks.EtaleCohomology.exists_distTriang_etaleModuleCover`: **Stacks Project, Tag 0GKK**, the distinguished triangle above, for an arbitrary ring of coefficients. * `Stacks.EtaleCohomology.isIso_of_isIso_etaleModuleInverseImage_family`: a family of morphisms to `X` whose images cover `X` jointly reflects isomorphisms of sheaves of modules on `X_étale`. * `Stacks.EtaleCohomology.jointlyReflectIsomorphisms_etaleModuleInverseImage_residueGeometricPoint` — the inverse images at the residue geometric points of `X` jointly reflect isomorphisms. ## The sign The source displays the sequence `0 → j_{U ∩ V!}F|_{U ∩ V} → j_{U!}F|_U ⊕ j_{V!}F|_V → F → 0` without signs. It is exact only with a sign: on `U ∩ V` both summands restrict to `F` and the two canonical maps to `F` agree, so an unsigned first map composes with the second to twice the inclusion rather than to zero. The first map below is therefore `(ι, -ι)`, the second `(ε_U, ε_V)`; that is the corrected form, and it is what the source's own proof supports. ## Implementation notes The proof is the one of `StacksFrontier.AlgebraicGeometry.EtaleCohomology.ExtensionByZero.CoverTriangle`, which is the case `Λ = ℤ`, carried out over an arbitrary ring: the four functors involved are exact, so it suffices to produce the short exact sequence of sheaves of modules, and that is checked at the geometric points of `X`. Nothing in the argument is special to abelian groups — what the coefficients have to supply is that `j_!` is exact, which is `Stacks.EtaleCohomology.etaleModuleExtensionByZero_preservesFiniteLimits` (Tag 03S5 for module coefficients), and that the fibre functors at a conservative family of points jointly reflect isomorphisms, which Mathlib's `CategoryTheory.ObjectProperty.IsConservativeFamilyOfPoints.jointlyReflectIsomorphisms` gives for any concrete coefficient category whose forgetful functor preserves filtered colimits. ## References * [Stacks Project, Tag 0GKK](https://stacks.math.columbia.edu/tag/0GKK) * [Stacks Project, Tag 03S5](https://stacks.math.columbia.edu/tag/03S5) * [Stacks Project, Tag 0F70](https://stacks.math.columbia.edu/tag/0F70) -/
<<<<< END library documentation on tag 0GKK, from CoverTriangleModules.lean, module docstring (excerpt) >>>>>

# 2. The printed proof of 0GKK

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Since the restriction functors and the lower shriek functors we use
are exact, it suffices to show for any abelian sheaf $\mathcal{F}$ on
$X_\etale$ the sequence
$$
0 \to j_{U \cap V!}\mathcal{F}|_{U \cap V} \to
j_{U!}\mathcal{F}|_U \oplus j_{V!}\mathcal{F}|_V \to \mathcal{F} \to 0
$$
is exact. This can be seen by looking at stalks.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

None located.

# 4. Fuller documentation from the library

<<<<< BEGIN CoverTriangle.lean, module docstring >>>>>
/-!
# The Mayer--Vietoris triangle of a cover by two open subschemes

Let `X` be a scheme covered by two open subschemes `U` and `V`.  For every object `K` of the
derived category of abelian sheaves on the small étale site of `X` there is a distinguished
triangle
`j_{U ∩ V!} K|_{U ∩ V} ⟶ j_{U!} K|_U ⊕ j_{V!} K|_V ⟶ K ⟶ (j_{U ∩ V!} K|_{U ∩ V})[1]`.

## Main definitions

* `Stacks.EtaleCohomology.coverComparison`: for an étale morphism factoring through an open
  immersion `j`, the canonical map `j_{W!} j_W^{-1} ⟶ j_! j^{-1}` over the identity functor.
* `Stacks.EtaleCohomology.coverBiprod`: the functor `F ↦ j_{U!}F|_U ⊕ j_{V!}F|_V`.
* `Stacks.EtaleCohomology.coverToBiprod` and `Stacks.EtaleCohomology.coverFromBiprod`: the two
  maps `j_{U ∩ V!}F|_{U ∩ V} ⟶ j_{U!}F|_U ⊕ j_{V!}F|_V ⟶ F` of the Mayer--Vietoris sequence.

## Main results

* `Stacks.EtaleCohomology.shortExact_coverShortComplex`: the resulting short complex of abelian
  sheaves is short exact.
* `Stacks.EtaleCohomology.exists_distTriang_cover`: **Stacks Project, Tag 0GKK** for abelian
  coefficients, the distinguished triangle above.
* `Stacks.EtaleCohomology.isIso_of_isIso_etaleAbelianInverseImage_family`: a family of
  morphisms to `X` whose images cover `X` jointly reflects isomorphisms of abelian sheaves on
  `X_étale`.

## The sign

The source displays the sequence
`0 → j_{U ∩ V!}F|_{U ∩ V} → j_{U!}F|_U ⊕ j_{V!}F|_V → F → 0`
without signs.  It is exact only with a sign: on `U ∩ V` both summands restrict to `F` and the
two canonical maps to `F` agree, so an unsigned first map composes with the second to twice the
inclusion rather than to zero.  The first map below is therefore `(ι, -ι)`, the second
`(ε_U, ε_V)`; that is the corrected form, and it is what the source's own proof supports.

## Coefficients

Stacks Tag 0GKK is stated for an arbitrary coefficient ring `Λ` and the derived category
`D(X_étale, Λ)`.  The theorem below is the case of abelian sheaves, that is `Λ = ℤ`.  Nothing in
the argument uses the coefficients, and the same proof over an arbitrary `Λ` is
`Stacks.EtaleCohomology.exists_distTriang_etaleModuleCover` in
`StacksFrontier.AlgebraicGeometry.EtaleCohomology.ExtensionByZero.CoverTriangleModules`, which
carries the unrestricted tag.

## Implementation notes

The proof is the source's: the four functors involved are exact, so it suffices to produce the
short exact sequence of abelian sheaves, and that is checked at geometric points.  The family of
geometric points used is the one indexed by the points of `X`, through
`Stacks.EtaleCohomology.isIso_of_isIso_etaleAbelianInverseImage_family`, a family version of the
two-member statement already in
`StacksFrontier.AlgebraicGeometry.EtaleCohomology.ExtensionByZero.OpenClosedSequence`.

At a geometric point `x` the sequence falls into three cases and each is formal, by
`CategoryTheory.ShortComplex.shortExact_biprodMayerVietoris_of_isIso_fst` and its companion: the
counit `j_! j^{-1}F ⟶ F` becomes invertible after inverse image along any morphism factoring
through `j`, and the two extensions by zero vanish after inverse image along a morphism whose
image misses the open.  No stalk of an extension by zero is computed.

The comparison `j_{W!}j_W^{-1} ⟶ j_! j^{-1}` for `W` inside `U` is obtained from the adjunction
`j_{W!} ⊣ j_W^{-1}`, the transpose being the inverse of the restriction to `W` of the counit of
`j_! ⊣ j^{-1}`; that inverse is natural, so no naturality has to be checked by hand, and the
characterising identity `comparison ≫ ε_U = ε_W` is immediate from the triangle identity.

## References

* [Stacks Project, Tag 0GKK](https://stacks.math.columbia.edu/tag/0GKK)
* [Stacks Project, Tag 0GKL](https://stacks.math.columbia.edu/tag/0GKL)
* [Stacks Project, Tag 095L](https://stacks.math.columbia.edu/tag/095L)
* [Stacks Project, Tag 03S5](https://stacks.math.columbia.edu/tag/03S5)
-/
<<<<< END CoverTriangle.lean, module docstring >>>>>

<<<<< BEGIN CoverTriangle.lean, declaration docstring >>>>>
/-- **Stacks Project, Tag 0GKK, for abelian coefficients.**  Let `X` be a scheme with
`X = U ∪ V` for open subschemes `U` and `V`.  For every object `K` of the derived category of
abelian sheaves on the small étale site of `X` there is a distinguished triangle
`j_{U ∩ V!} K|_{U ∩ V} ⟶ j_{U!} K|_U ⊕ j_{V!} K|_V ⟶ K ⟶ (j_{U ∩ V!} K|_{U ∩ V})[1]`,
the first arrow being `(ι, -ι)` and the second the pair of counits of `j_! ⊣ j^{-1}`, both
induced on the derived category by exactness of the functors involved.

Correction to the source: the displayed sequence is exact only with the Mayer--Vietoris sign on
one of the two components of the first arrow, which is carried here.  The source states the
triangle for sheaves of `Λ`-modules over an arbitrary ring `Λ`; this is the case `Λ = ℤ`, and
the general case is `Stacks.EtaleCohomology.exists_distTriang_etaleModuleCover`. -/
<<<<< END CoverTriangle.lean, declaration docstring >>>>>

<<<<< BEGIN CoverTriangleModules.lean, module docstring >>>>>
/-!
# The Mayer--Vietoris triangle of a cover by two opens, for module coefficients

Let `X` be a scheme covered by two open subschemes `U` and `V` and let `Λ` be a ring.  For every
object `K` of the derived category of sheaves of `Λ`-modules on the small étale site of `X`
there is a distinguished triangle
`j_{U ∩ V!} K|_{U ∩ V} ⟶ j_{U!} K|_U ⊕ j_{V!} K|_V ⟶ K ⟶ (j_{U ∩ V!} K|_{U ∩ V})[1]`.

## Main definitions

* `Stacks.EtaleCohomology.etaleModuleCoverComparison`: for an étale morphism factoring through
  an open immersion `j`, the canonical map `j_{W!} j_W^{-1} ⟶ j_! j^{-1}`.
* `Stacks.EtaleCohomology.etaleModuleCoverBiprod`: the functor `F ↦ j_{U!}F|_U ⊕ j_{V!}F|_V`.
* `Stacks.EtaleCohomology.etaleModuleCoverToBiprod` and
  `Stacks.EtaleCohomology.etaleModuleCoverFromBiprod`: the two maps of the Mayer--Vietoris
  sequence.

## Main results

* `Stacks.EtaleCohomology.shortExact_etaleModuleCoverShortComplex`: the resulting short complex
  of sheaves of `Λ`-modules is short exact.
* `Stacks.EtaleCohomology.exists_distTriang_etaleModuleCover`: **Stacks Project, Tag 0GKK**, the
  distinguished triangle above, for an arbitrary ring of coefficients.
* `Stacks.EtaleCohomology.isIso_of_isIso_etaleModuleInverseImage_family`: a family of morphisms
  to `X` whose images cover `X` jointly reflects isomorphisms of sheaves of modules on
  `X_étale`.
* `Stacks.EtaleCohomology.jointlyReflectIsomorphisms_etaleModuleInverseImage_residueGeometricPoint`
  — the inverse images at the residue geometric points of `X` jointly reflect isomorphisms.

## The sign

The source displays the sequence
`0 → j_{U ∩ V!}F|_{U ∩ V} → j_{U!}F|_U ⊕ j_{V!}F|_V → F → 0`
without signs.  It is exact only with a sign: on `U ∩ V` both summands restrict to `F` and the
two canonical maps to `F` agree, so an unsigned first map composes with the second to twice the
inclusion rather than to zero.  The first map below is therefore `(ι, -ι)`, the second
`(ε_U, ε_V)`; that is the corrected form, and it is what the source's own proof supports.

## Implementation notes

The proof is the one of
`StacksFrontier.AlgebraicGeometry.EtaleCohomology.ExtensionByZero.CoverTriangle`, which is the
case `Λ = ℤ`, carried out over an arbitrary ring: the four functors involved are exact, so it
suffices to produce the short exact sequence of sheaves of modules, and that is checked at the
geometric points of `X`.  Nothing in the argument is special to abelian groups — what the
coefficients have to supply is that `j_!` is exact, which is
`Stacks.EtaleCohomology.etaleModuleExtensionByZero_preservesFiniteLimits` (Tag 03S5 for module
coefficients), and that the fibre functors at a conservative family of points jointly reflect
isomorphisms, which Mathlib's
`CategoryTheory.ObjectProperty.IsConservativeFamilyOfPoints.jointlyReflectIsomorphisms` gives
for any concrete coefficient category whose forgetful functor preserves filtered colimits.

## References

* [Stacks Project, Tag 0GKK](https://stacks.math.columbia.edu/tag/0GKK)
* [Stacks Project, Tag 03S5](https://stacks.math.columbia.edu/tag/03S5)
* [Stacks Project, Tag 0F70](https://stacks.math.columbia.edu/tag/0F70)
-/
<<<<< END CoverTriangleModules.lean, module docstring >>>>>

<<<<< BEGIN CoverTriangleModules.lean, declaration docstring >>>>>
/-- **Stacks Project, Tag 0GKK.**  Let `Λ` be a ring and let `X` be a scheme with `X = U ∪ V`
for open subschemes `U` and `V`.  For every object `K` of the derived category of sheaves of
`Λ`-modules on the small étale site of `X` there is a distinguished triangle
`j_{U ∩ V!} K|_{U ∩ V} ⟶ j_{U!} K|_U ⊕ j_{V!} K|_V ⟶ K ⟶ (j_{U ∩ V!} K|_{U ∩ V})[1]`,
the first arrow being `(ι, -ι)` and the second the pair of counits of `j_! ⊣ j^{-1}`, both
induced on the derived category by exactness of the functors involved.

Correction to the source: the displayed sequence is exact only with the Mayer--Vietoris sign on
one of the two components of the first arrow, which is carried here. -/
<<<<< END CoverTriangleModules.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0GKK | fails | reading | natural | The lemma asserts only that a triangle exists and specifies no maps, so there is no sign to get wrong.

**0GKK.** "Obvious notation" fixes j_{U!} and the restrictions, not the maps. By the library's own account, the proof displays the sequence without naming maps, so nothing unsigned is asserted. The library's theorem is the printed statement. The printed proof is not pasted.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0GKK | fails | reading | natural | The unlabelled arrows allow the usual signed Mayer–Vietoris maps for every coefficient ring.

**0GKK.** On the overlap the maps \(s\mapsto(s,-s)\) and \((a,b)\mapsto a+b\) give the usual exact sequence. The library correctly computes that two plus signs would compose to multiplication by two. Its reading assigns those signs to arrows the source left unlabelled. The signed sequence supplies the asserted triangle over arbitrary \(\Lambda\).
<<<<< END Reader B >>>>>
