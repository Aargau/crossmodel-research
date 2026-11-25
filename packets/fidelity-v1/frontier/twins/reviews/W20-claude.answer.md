## Verdicts

| Declaration | Verdict | Reason |
|---|---|---|
| 1 `isRigSurjective_of_isSurjective_of_isRepresentableEtale` | **States it (more general)** | It has the tag's hypotheses on `f` and the tag's conclusion, and drops "locally Noetherian formal algebraic spaces": `X` and `Y` are arbitrary fppf sheaves. |
| 2 `isRigSurjective_of_isRepresentableEtale_of_isSurjective'` | **States it (as written)** | It is Declaration 1 plus `hX`, `hY`, which are the tag's own "locally Noetherian formal algebraic space" hypothesis, not an extra one. |

**Together:** yes, they state the tag; either one alone already does, and Declaration 2 is a special case of Declaration 1.

Both verdicts rest on the definitions shown and are conditional on the unshown ones named at the end.

## What I checked

- **Representable by algebraic spaces and étale** (`IsRepresentableEtale`): for every scheme `U → Y` in the site, the pullback is an algebraic space and its projection to `U` is étale. That is the Stacks base-change meaning. `IsEtaleULift` says étale maps from schemes stay étale after composing, which is equivalent when the source is an algebraic space.
- **Surjective** (`IsSurjective`): this is surjectivity of a points map `|X| → |Y|`, not the base-change form Stacks uses. If points are field-valued points up to common extension, Stacks-surjectivity implies it for a morphism representable by algebraic spaces, so the hypothesis is not stronger.
- **Rig-surjective** (`IsRigSurjective`): the packet does not give Stacks' definition, so I compared against Definition 0AQQ as I recall it. The clauses line up:
  - `R` is a complete DVR with the 𝔪-adic topology.
  - `p : Spf R → Y` is representable by algebraic spaces, which is Stacks' meaning of "adic" here.
  - There is a complete DVR `R'` with `IsExtension R R'` and `x : Spf R' → X`.
  - The square commutes, `x ≫ f = Spf(R → R') ≫ p`, with the arrows in the right direction.
- **Locally Noetherian** (`IsLocallyNoetherian`, Declaration 2 only): formal algebraic space (set-theoretic condition plus an affine étale atlas with locally surjective `∐ Xi → X`) and an atlas whose pieces are Noetherian. This is the "there exists a covering" form of the Stacks definition.
- **Site restriction:** `R`, `R'` live in `Type u` with all quotients in the site `B`. That is the fixed-big-site reading of "over S", not a shortfall.

## Narrowest conclusion and what would change it

No hypothesis is added, no clause is dropped and the conclusion is not weakened in anything the packet shows. Three unshown definitions could change that:

1. **`pointsMapULift`** (both declarations, hypothesis side). If "points" are raw `K`-points with no field extension allowed, `IsSurjective` is strictly stronger than the tag's "surjective" and both declarations fall short.
2. **`IsDiscreteValuationRing.IsExtension`** (both, conclusion side). I do not recognise this as Mathlib's, so it is probably one of the 36 unshown project definitions. It must give injectivity of `R → R'`; locality already follows from continuity. If it does not, the conclusion is weaker than rig-surjectivity, because `Spf R' → Spf R` could factor through the residue field.
3. **The Noetherian chain** (Declaration 2 only): `IsAffineFormalAlgebraicSpace`, `HasSomeSurjectivePresentation`, `IsPresentingRing`, `TopologicalRing.IsAdic`, `SatisfiesSetTheoreticCondition`. If any of these demands more than Stacks does, Declaration 2 alone would fall short by a stronger hypothesis. The joint verdict would not change, since Declaration 1 does not use them.

The remaining unshown names (`IsAlgebraicSpaceULift`, `formalSpectrumDiagram`, `IsWeaklyAdmissible`, `IsWeakIdealOfDefinition`) I took at face value.