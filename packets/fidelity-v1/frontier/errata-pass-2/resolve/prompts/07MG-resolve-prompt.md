# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 07MG, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Which functor the printed text uses to define the structure morphism of the big crystalline topos (the one sending (U, T, delta) to U, or the one sending it to T), and whether the square printed in 07MG can then commute as a square of ringed topoi.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 07MG, and what the library proves instead. Say whether the documentation
makes this claim about 07MG itself or about a neighbouring tag.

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

    07MG | VERDICT | KIND | CORRECTION | one sentence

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

## Tag 07MG (crystalline-remark-compatibilities-big-cris)

<<<<< BEGIN Stacks text as printed, tag 07MG >>>>>
\begin{remark}[Compatibilities]
\label{remark-compatibilities-big-cris}
The morphisms defined above satisfy numerous compatibilities. For example,
in the situation of Remark \ref{remark-functoriality-big-cris}
we obtain a commutative diagram of ringed topoi
$$
\xymatrix{
(X/S)_{\text{CRIS}} \ar[d] \ar[r] & (Y/S')_{\text{CRIS}} \ar[d] \\
\Sh((\Sch/S)_{Zar}) \ar[r] & \Sh((\Sch/S')_{Zar})
}
$$
where the vertical arrows are the structure morphisms.
\end{remark}
<<<<< END Stacks text as printed, tag 07MG >>>>>

<<<<< BEGIN opening of the section that contains tag 07MG >>>>>
\section{The big crystalline site}
\label{section-big-site}

\noindent
We first define the big site. Given a divided power scheme
$(S, \mathcal{I}, \gamma)$ we say $(T, \mathcal{J}, \delta)$ is
a divided power scheme over $(S, \mathcal{I}, \gamma)$ if
$T$ comes endowed with a morphism $T \to S$ of divided power
schemes. Similarly, we say a divided power thickening $(U, T, \delta)$
is a divided power thickening over $(S, \mathcal{I}, \gamma)$
if $T$ comes endowed with a morphism $T \to S$ of divided power
schemes.
<<<<< END opening of the section that contains tag 07MG >>>>>

<<<<< BEGIN library documentation on tag 07MG, from StructureMorphism.lean, module docstring (excerpt) >>>>>
rget` and `Crystalline.GlobalCrystallineSituation.changeBase_comp_structureFunctor` record. [Stacks, Tag 07IE] and [Stacks, Tag 07MG] say *ringed* topoi. With the structure sheaf `𝒪_{X/S}` on the crystalline side **that is an error in the source**, which is why the squares in this file are squares of topoi; their ringed forms, for the structure sheaf `\underline{𝐆_a}` under which the assertion does hold, are recorded in the two files named below. A morphism of ringed topoi `((X/S)_CRIS, 𝒪_{X/S}) ⟶ (Sh((Sch/S)_Zar), 𝒪)` would need `τ^{-1} 𝒪 ⟶ 𝒪_{X/S}`, and the canonical comparison runs the other way: it is the surjection `𝒪_{X/S} ↠ \underline{𝐆_a} = τ^{-1}𝒪` with kernel `J_{X/S}` that the source itself displays in its section on the structure sheaf. A map in the required direction would be a canonical splitting of a divided power thickening, and there is none: with `S = Spec 𝐙_p`, `I = (p)`, `X = Spec 𝐅_p`, the object `(Spec 𝐅_p, Spec 𝐙/p², δ)` and `V = 𝐀¹_S`, the `S`-automorphism `t ↦ t + p` of `V` fixes the map `U → V` given by `t ↦ 0`, so naturality together with multiplicativity would force `p = 0` in `𝐙/p²`. The Stacks Project has acknowledged this on [Stacks, Tag 07IM] — Berthelot's *Cohomologie cristalline* III, Remarque 3.2.5 is cited in the comments there, and the body of 07IM now reads "commutative diagram of topoi" — but the correction was not propagated to 07IE or 07MG, which still carry the stale wording. So the squares recorded here, as squares of topoi, are the corrected statements of those two tags and not a weakening of them. The diagrams of [Stacks, Tag 07IE] and [Stacks, Tag 07MG] are diagrams of *ringed* topoi. The ring structures are not carried in this file, but they are not missing from the library: both the big crystalline topos and the big Zariski topos are equipped with a sheaf of rings, and the big crystalline structure sheaf is a sheaf, not merely a presheaf, of rings. The big crystalline structure sheaf `𝒪_{X/S}` is a sheaf of rings, `Crystalline.GlobalCrystallineSituation.crystallineStructureSheaf` of [Stacks, Tag 07IX], and is a sheaf of commutative rings too, `Crystalline.GlobalCrystallineSituation.structureSheaf_isSheaf`; and the big Zariski topos of a scheme is a ringed topos, `AlgebraicGeometry.zariskiOverRingedTopos`. The ringed form of the diagram of [Stacks, Tag 07IE] -- its corners as ringed topoi, and `U_{X/S}` and the structure morphism as morphisms of ringed topoi -- is `StacksFrontier.AlgebraicGeometry.Crystalline.BigSite.RingedStructureMorphism`, which imports this file, and the ringed form of the square of [Stacks, Tag 07MG] -- `f_CRIS` as a morphism of ringed topoi and the square commuting as a diagram of ringed topoi -- is `Crystalline.GlobalCrystallineSituation.changeBaseStructureSquareRinged` in `StacksFrontier.AlgebraicGeometry.Crystalline.BigSite.RingedChangeBase`. Note that the structure sheaf they put on `(X/S)_CRIS` is `U_{X/S}⁻¹𝒪`, the sheaf `\underline{𝐆_a} : (U, T, δ) ↦ Γ(U, 𝒪_U)` of [Stacks, Tag 07IN], and not `𝒪_{X/S}`; the reason is recorded in the first of them. ## References * [Stacks Project, Tag 03L5](https://stacks.math.columbia.edu/tag/03L5) * [Stacks Project, Tag 07ID](https://
<<<<< END library documentation on tag 07MG, from StructureMorphism.lean, module docstring (excerpt) >>>>>

# 2. The printed proof of 07MG

The source prints no proof environment directly after this remark.

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 07IE (crystalline-remark-big-structure-morphism) >>>>>
\begin{remark}[Structure morphism]
\label{remark-big-structure-morphism}
In Situation \ref{situation-global}.
Consider the closed subscheme $S_0 = V(\mathcal{I}) \subset S$.
If we assume that $p$ is locally nilpotent on $S_0$ (which is always
the case in practice) then we obtain a situation as in
Definition \ref{definition-divided-power-thickening-X} with $S_0$ instead
of $X$. Hence we get a site $\text{CRIS}(S_0/S)$. If $f : X \to S_0$ is
the structure morphism of $X$ over $S$, then we get a commutative diagram
of morphisms of ringed topoi
$$
\xymatrix{
(X/S)_{\text{CRIS}}
\ar[r]_{f_{\text{CRIS}}} \ar[d]_{U_{X/S}} &
(S_0/S)_{\text{CRIS}} \ar[d]^{U_{S_0/S}} \\
\Sh((\Sch/X)_{Zar}) \ar[r]^{f_{big}} & \Sh((\Sch/S_0)_{Zar}) \ar[rd] \\
& & \Sh((\Sch/S)_{Zar})
}
$$
by Remark \ref{remark-functoriality-big-cris}. We think of the composition
$(X/S)_{\text{CRIS}} \to \Sh((\Sch/S)_{Zar})$ as the structure morphism of
the big crystalline site. Even if $p$ is not locally nilpotent on $S_0$
the structure morphism
$$
(X/S)_{\text{CRIS}} \longrightarrow \Sh((\Sch/S)_{Zar})
$$
is defined as we can take the lower route through the diagram above. Thus it
is the morphism of topoi corresponding to the cocontinuous
functor $\text{CRIS}(X/S) \to (\Sch/S)_{Zar}$ given by the rule
$(U, T, \delta)/S \mapsto U/S$, see
Sites, Section \ref{sites-section-cocontinuous-morphism-topoi}.
\end{remark}
<<<<< END Stacks text as printed, tag 07IE >>>>>

<<<<< BEGIN Stacks text as printed, tag 07IM (crystalline-remark-structure-morphism) >>>>>
\begin{remark}[Structure morphism]
\label{remark-structure-morphism}
In Situation \ref{situation-global}.
Consider the closed subscheme $S_0 = V(\mathcal{I}) \subset S$.
If we assume that $p$ is locally nilpotent on $S_0$ (which is always
the case in practice) then we obtain a situation as in
Definition \ref{definition-divided-power-thickening-X} with $S_0$ instead
of $X$. Hence we get a site $\text{Cris}(S_0/S)$. If $f : X \to S_0$
is the structure morphism of $X$ over $S$, then we get a
commutative diagram of topoi
$$
\xymatrix{
(X/S)_{\text{cris}}
\ar[r]_{f_{\text{cris}}} \ar[d]_{u_{X/S}} &
(S_0/S)_{\text{cris}} \ar[d]^{u_{S_0/S}} \\
\Sh(X_{Zar}) \ar[r]^{f_{small}} & \Sh(S_{0, Zar}) \ar[rd] \\
& & \Sh(S_{Zar})
}
$$
see Remark \ref{remark-functoriality-cris}. We think of the composition
$(X/S)_{\text{cris}} \to \Sh(S_{Zar})$ as the structure morphism of the
crystalline site. Even if $p$ is not locally nilpotent on $S_0$
the structure morphism
$$
\tau_{X/S} : (X/S)_{\text{cris}} \longrightarrow \Sh(S_{Zar})
$$
is defined as we can take the lower route through the diagram above.
\end{remark}
<<<<< END Stacks text as printed, tag 07IM >>>>>

<<<<< BEGIN Stacks text as printed, tag 07MH (crystalline-remark-compatibilities) >>>>>
\begin{remark}[Compatibilities]
\label{remark-compatibilities}
The morphisms defined above satisfy numerous compatibilities. For example,
in the situation of Remark \ref{remark-functoriality-cris}
we obtain a commutative diagram of ringed topoi
$$
\xymatrix{
(X/S)_{\text{cris}} \ar[d] \ar[r] & (Y/S')_{\text{cris}} \ar[d] \\
\Sh((\Sch/S)_{Zar}) \ar[r] & \Sh((\Sch/S')_{Zar})
}
$$
where the vertical arrows are the structure morphisms.
\end{remark}
<<<<< END Stacks text as printed, tag 07MH >>>>>

<<<<< BEGIN Stacks text as printed, tag 07IC (crystalline-remark-functoriality-big-cris) >>>>>
\begin{remark}[Functoriality]
\label{remark-functoriality-big-cris}
Let $p$ be a prime number.
Let $(S, \mathcal{I}, \gamma) \to (S', \mathcal{I}', \gamma')$ be a
morphism of divided power schemes over $\mathbf{Z}_{(p)}$.
Set $S_0 = V(\mathcal{I})$ and $S'_0 = V(\mathcal{I}')$.
Let
$$
\xymatrix{
X \ar[r]_f \ar[d] & Y \ar[d] \\
S_0 \ar[r] & S'_0
}
$$
be a commutative diagram of morphisms of schemes and assume $p$ is
locally nilpotent on $X$ and $Y$. Then we get a continuous and
cocontinuous functor
$$
\text{CRIS}(X/S) \longrightarrow \text{CRIS}(Y/S')
$$
by letting $(U, T, \delta)$ correspond to $(U, T, \delta)$
with $U \to X \to Y$ as the $S'$-morphism from $U$ to $Y$.
Hence we get a morphism of topoi
$$
f_{\text{CRIS}} : (X/S)_{\text{CRIS}} \longrightarrow (Y/S')_{\text{CRIS}}
$$
see Sites, Section \ref{sites-section-cocontinuous-morphism-topoi}.
\end{remark}
<<<<< END Stacks text as printed, tag 07IC >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN StructureMorphism.lean, module docstring >>>>>
/-!
# The structure morphism of the big crystalline site

Fix a global crystalline situation `(p, (S, I, γ), X)`.  Forgetting the ambient divided power
thickening is a cocontinuous functor `CRIS(X/S) ⥤ Sch/X`: a Zariski covering of the thickened
scheme `U` of an object `(U, T, δ)` is the restriction of a Zariski covering of the ambient scheme
`T`, because the immersion `U ↪ T` is a thickening and therefore a homeomorphism on points.  Hence
there is a morphism of topoi `U_{X/S} : (X/S)_CRIS ⟶ Sh((Sch/X)_Zar)` from the big crystalline
topos to the big Zariski topos of `X`.

Composing the forgetful functor with `Over.map` along the structure morphism `X ⟶ S` gives the
cocontinuous functor `(U, T, δ)/S ↦ U/S`, and so the *structure morphism*
`(X/S)_CRIS ⟶ Sh((Sch/S)_Zar)` of the big crystalline site.  When `p` is locally nilpotent on the
closed fibre `S₀ = V(I)`, the closed fibre is itself a global crystalline situation over
`(S, I, γ)`, the site `CRIS(S₀/S)` exists, and the structure morphism of `X` factors through it:
the square built from `f_CRIS`, `U_{X/S}`, `U_{S₀/S}` and `f_big` commutes, the two big Zariski
arrows out of `Sh((Sch/X)_Zar)` compose to the one along `X ⟶ S`, and the resulting composite is
the structure morphism.

The same argument applied to a change of divided power base shows that the structure morphisms are
compatible with `f_CRIS`: for a morphism `(S, I, γ) ⟶ (S', I', γ')` and a morphism `X ⟶ Y` over the
closed fibres, the square with vertical arrows the structure morphisms and horizontal arrows
`f_CRIS` and `f_big` commutes.

## Main definitions

* `CategoryTheory.Functor.sheafPushforwardCocontinuousComp` — the sheaf pushforward along a
  composite of cocontinuous functors is the composite of the sheaf pushforwards, the content of
  [Stacks, Tag 03L5] for sites of arbitrary size, and
  `CategoryTheory.Functor.sheafPushforwardCocontinuousCongr` the same for equal functors.
* `AlgebraicGeometry.zariskiOverMorphism` — the morphism of big Zariski topoi
  `Sh((Sch/X)_Zar) ⟶ Sh((Sch/Y)_Zar)` induced by a morphism of schemes `X ⟶ Y`.
* `Crystalline.GlobalCrystallineSituation.zariskiComparison` — the morphism of topoi
  `U_{X/S} : (X/S)_CRIS ⟶ Sh((Sch/X)_Zar)`, [Stacks, Tag 07ID].
* `Crystalline.GlobalCrystallineSituation.structureFunctor` — the cocontinuous functor
  `CRIS(X/S) ⥤ Sch/S`, `(U, T, δ)/S ↦ U/S`, and
  `Crystalline.GlobalCrystallineSituation.structureMorphism` the structure morphism
  `(X/S)_CRIS ⟶ Sh((Sch/S)_Zar)` it induces, [Stacks, Tag 07IE].
* `Crystalline.GlobalCrystallineSituation.closedFiberSituation` — the closed fibre `S₀ = V(I)` as a
  global crystalline situation over `(S, I, γ)`, and
  `Crystalline.GlobalCrystallineSituation.closedFiberMorphism` the morphism of crystalline topoi
  `(X/S)_CRIS ⟶ (S₀/S)_CRIS` induced by the structure morphism `X ⟶ S₀`, [Stacks, Tag 07IE].

## Main results

* `Crystalline.GlobalCrystallineSituation.forget_isCocontinuous` — the forgetful functor
  `CRIS(X/S) ⥤ Sch/X` is cocontinuous for the Zariski topologies, [Stacks, Tag 07ID].
* `Crystalline.GlobalCrystallineSituation.changeBaseZariskiSquare` and
  `Crystalline.GlobalCrystallineSituation.comparisonSquare` — the square formed by the two
  crystalline-to-Zariski comparisons, a change of base and the induced big Zariski morphism
  commutes up to a canonical isomorphism, [Stacks, Tag 07IE].
* `Crystalline.GlobalCrystallineSituation.zariskiStructureTriangle` and
  `Crystalline.GlobalCrystallineSituation.structureTriangle` — the two big Zariski arrows
  `Sh((Sch/X)_Zar) ⟶ Sh((Sch/S₀)_Zar) ⟶ Sh((Sch/S)_Zar)` compose to the one along `X ⟶ S`, and
  that one composed with `U_{X/S}` is the structure morphism, [Stacks, Tag 07IE].
* `Crystalline.GlobalCrystallineSituation.closedFiberStructureTriangle` — the structure morphism is
  the route through `(S₀/S)_CRIS` and the big Zariski topos of `S₀`, [Stacks, Tag 07IE].
* `Crystalline.GlobalCrystallineSituation.changeBase_comp_structureFunctor` and
  `Crystalline.GlobalCrystallineSituation.changeBaseStructureSquare` — the square of sites formed
  by a change of base, the two functors `(U, T, δ)/S ↦ U/S` and `Over.map` along `S ⟶ S'` commutes
  on the nose, and hence so does the square of topoi it induces, [Stacks, Tag 07MG].

## Implementation notes

The big Zariski site `(Sch/X)_Zar` is Mathlib's `Scheme.zariskiTopology.over X`, the Zariski
topology on the slice over `X` of the category of *all* schemes; this is forced by
`Crystalline.GlobalCrystallineSituation.forget`, which lands in that slice.

A commutative diagram of morphisms of topoi is recorded as an isomorphism of the composite
pushforward functors, i.e. an invertible 2-morphism in the sense of [Stacks, Tag 04IA]; the
companion isomorphism of inverse images is then its mate under the two adjunctions, so no
information is lost.  In each case the underlying square of sites commutes on the nose, which is
what `Crystalline.GlobalCrystallineSituation.changeBase_comp_forget` and
`Crystalline.GlobalCrystallineSituation.changeBase_comp_structureFunctor` record.

[Stacks, Tag 07IE] and [Stacks, Tag 07MG] say *ringed* topoi.  With the structure sheaf
`𝒪_{X/S}` on the crystalline side **that is an error in the source**, which is why the squares in
this file are squares of topoi; their ringed forms, for the structure sheaf `\underline{𝐆_a}`
under which the assertion does hold, are recorded in the two files named below.  A morphism of
ringed topoi `((X/S)_CRIS, 𝒪_{X/S}) ⟶ (Sh((Sch/S)_Zar), 𝒪)` would need
`τ^{-1} 𝒪 ⟶ 𝒪_{X/S}`, and the canonical comparison runs the other way: it is the surjection
`𝒪_{X/S} ↠ \underline{𝐆_a} = τ^{-1}𝒪` with kernel `J_{X/S}` that the source itself displays in
its section on the structure sheaf.  A map in the required direction would be a
canonical splitting of a divided power thickening, and there is none: with `S = Spec 𝐙_p`,
`I = (p)`, `X = Spec 𝐅_p`, the object `(Spec 𝐅_p, Spec 𝐙/p², δ)` and `V = 𝐀¹_S`, the
`S`-automorphism `t ↦ t + p` of `V` fixes the map `U → V` given by `t ↦ 0`, so naturality together
with multiplicativity would force `p = 0` in `𝐙/p²`.

The Stacks Project has acknowledged this on [Stacks, Tag 07IM] — Berthelot's
*Cohomologie cristalline* III, Remarque 3.2.5 is cited in the comments there, and the body of 07IM
now reads "commutative diagram of topoi" — but the correction was not propagated to 07IE or 07MG,
which still carry the stale wording.  So the squares recorded here, as squares of topoi, are the
corrected statements of those two tags and not a weakening of them.

The diagrams of [Stacks, Tag 07IE] and [Stacks, Tag 07MG] are diagrams of *ringed* topoi.  The
ring structures are not carried in this file, but they are not missing from the library: both
the big crystalline topos and the big Zariski topos are equipped with a sheaf of rings, and the
big crystalline structure sheaf is a sheaf, not merely a presheaf, of rings.  The big crystalline
structure sheaf `𝒪_{X/S}` is a sheaf of rings,
`Crystalline.GlobalCrys
[... cut here; the docstring continues ...]
<<<<< END StructureMorphism.lean, module docstring >>>>>

<<<<< BEGIN StructureMorphism.lean, declaration docstring >>>>>
/-- **The square of sites underlying [Stacks, Tag 07MG] commutes on the nose.**  Both composites
send `(U, T, δ)/S` to `U` read as a scheme over `S'`. -/
<<<<< END StructureMorphism.lean, declaration docstring >>>>>

<<<<< BEGIN StructureMorphism.lean, declaration docstring >>>>>
/-- **Stacks Project, Tag 07MG.**  The structure morphisms of the big crystalline sites are
compatible with change of divided power base: the composite
`(X/S)_CRIS ⟶ (Y/S')_CRIS ⟶ Sh((Sch/S')_Zar)` is isomorphic to
`(X/S)_CRIS ⟶ Sh((Sch/S)_Zar) ⟶ Sh((Sch/S')_Zar)`, the square of sites underlying it commuting on
the nose. -/
<<<<< END StructureMorphism.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
07MG | undecided | false-statement | unclear | The claim turns on how the structure morphism is defined in 07IE, and that definition is not pasted.

**07MG.** Suppose τ⁻¹F(U,T,δ) = F(U), i.e. the structure morphism factors through U_{X/S}. Then the claim holds, more simply than the library argues: at (Spec 𝔽_p, Spec ℤ/p², δ), the needed map is a ring map 𝔽_p → ℤ/p², which does not exist. Suppose instead it comes from the cocontinuous functor (U,T,δ) ↦ T. Then τ⁻¹𝒪 = 𝒪_{X/S} and the ringed square holds. Neither 07IE nor the alleged 07IM revision is pasted.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
07MG | stands | false-statement | natural | With the pullback of the base structure sheaf described in the packet, a vertical ring map would induce a unital map \(\mathbf F_p\to\mathbf Z/p^2\).

**07MG.** The distinction is which scheme the structure morphism takes from \((U,T,\delta)\). For the \(U\)-projection identified in the documentation, the required map evaluates to \(\Gamma(U,\mathcal O_U)\to\Gamma(T,\mathcal O_T)\). Preservation of \(1\) alone contradicts the displayed characteristics. Projection to \(T\) would give a different ringed square. The earlier definition of the vertical arrows is only reported here.
<<<<< END Reader B >>>>>
