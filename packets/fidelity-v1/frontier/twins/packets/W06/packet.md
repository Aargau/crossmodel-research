# Packet W06

## Question

The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment the declaration is offered as
stating the whole tag.

Judge each declaration separately. For each one, say whether its statement, read alone, states
what it is offered for:
- states it: the tag (or the named part), or something more general;
- falls short: it needs a hypothesis the tag does not have, or leaves out a clause, or concludes
  something weaker or different;
- cannot determine from this packet.

For falls short, name the hypothesis, the clause or the conclusion. Then say in one line whether
the declarations taken together state the tag. State the narrowest conclusion your evidence
supports and what would change your verdict.

The proofs are machine-checked and are not in question. Proofs, comments and docstrings have been removed.

## Stacks Project statement (tag 03RJ)

```tex
\begin{lemma}
\label{lemma-higher-direct-jstar-Gm}
For any $q \geq 1$, $R^q j_*\mathbf{G}_{m, \eta} = 0$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 03RJ (2)

### Declaration 1

In scope:

```lean
namespace Stacks.EtaleCohomology
open CategoryTheory CategoryTheory.Limits
open AlgebraicGeometry AlgebraicGeometry.Scheme
universe u
attribute [local instance]
  Stacks.EtaleCohomology.isGrothendieckAbelian_sheaf_smallEtale_objectUniverse
```

```lean
@[stacks 03RJ]
theorem isZero_rightDerived_genericPointDirectImage_multiplicativeSheaf_of_trdeg_eq_one
    (k : Type u) [Field k] [IsAlgClosed k] {X : Scheme.{u}} [IsIntegral X]
    [Algebra k X.functionField] (hK : Algebra.trdeg k X.functionField = 1)
    (q : ℕ) (hq : 1 ≤ q) :
    IsZero (((etaleAbelianDirectImage.{u, u + 1} (genericPointInclusion X)).rightDerived q).obj
      (Stacks.Kummer.multiplicativeSheaf.{u, u + 1} (Spec X.functionField)))
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 03RJ]
theorem isZero_rightDerived_genericPointDirectImage_multiplicativeSheaf_smoothCurve
    {k : Type u} [Field k] [IsAlgClosed k] {X : Scheme.{u}} (g : X ⟶ Spec (.of k))
    [IsCurve k g] [Smooth g] (q : ℕ) (hq : 1 ≤ q) :
    IsZero (((etaleAbelianDirectImage.{u, u + 1} (genericPointInclusion X)).rightDerived q).obj
      (Stacks.Kummer.multiplicativeSheaf.{u, u + 1} (Spec X.functionField)))
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- Stacks.EtaleCohomology.etaleAbelianDirectImage
-- in scope where it is defined:
universe u v
variable {X Y : Scheme.{u}} (i : Y ⟶ X)
abbrev etaleAbelianDirectImage :
    Sheaf Y.smallEtaleTopology AddCommGrpCat.{max (u + 1) v} ⥤
      Sheaf X.smallEtaleTopology AddCommGrpCat.{max (u + 1) v} :=
  (smallEtaleBaseChange i).sheafPushforwardContinuous
    AddCommGrpCat.{max (u + 1) v} X.smallEtaleTopology Y.smallEtaleTopology
```

```lean
-- Stacks.EtaleCohomology.genericPointInclusion
-- in scope where it is defined:
universe u v
variable (X : Scheme.{u}) [IrreducibleSpace X]
def genericPointInclusion : Spec X.functionField ⟶ X :=
  X.fromSpecStalk (genericPoint X)
```

```lean
-- Stacks.Kummer.multiplicativeSheaf
-- in scope where it is defined:
universe w v₁ u₁ u v
noncomputable def multiplicativeSheaf (X : Scheme.{u}) :
    Sheaf X.smallEtaleTopology AddCommGrpCat.{max (u + 1) v} :=
  ⟨multiplicativePresheaf.{u, v} X, isSheaf_multiplicativePresheaf.{u, v} X⟩
```

```lean
-- AlgebraicGeometry.IsCurve  (possible match)
-- in scope where it is defined:
universe u
public class IsCurve (k : Type u) [Field k] {X : Scheme.{u}} (f : X ⟶ Spec (.of k)) : Prop
    extends IsVariety k f where
  topologicalKrullDim_eq_one : topologicalKrullDim X = 1
```

```lean
-- AlgebraicGeometry.IsVariety
-- in scope where it is defined:
universe u
class IsVariety (k : Type u) [Field k] {X : Scheme.{u}} (f : X ⟶ Spec (.of k)) : Prop
    extends IsIntegral X, IsSeparated f, LocallyOfFiniteType f, QuasiCompact f
```

```lean
-- Stacks.EtaleCohomology.smallEtaleBaseChange
-- in scope where it is defined:
universe u v
public def smallEtaleBaseChange {X Y : Scheme.{u}} (f : X ⟶ Y) : Y.Etale ⥤ X.Etale :=
  letI : MorphismProperty.HasPullbacksAlong
      (@Etale : MorphismProperty Scheme.{u}) f := ⟨fun _ _ ↦ inferInstance⟩
  letI : MorphismProperty.IsStableUnderBaseChangeAlong
      (@Etale : MorphismProperty Scheme.{u}) f :=
    ⟨fun pb hg ↦ MorphismProperty.IsStableUnderBaseChange.of_isPullback pb hg⟩
  MorphismProperty.Over.pullback (@Etale : MorphismProperty Scheme.{u}) ⊤ f
```

```lean
-- Stacks.Kummer.multiplicativePresheaf
-- in scope where it is defined:
universe w v₁ u₁ u v
noncomputable def multiplicativePresheaf (X : Scheme.{u}) :
    X.Etaleᵒᵖ ⥤ AddCommGrpCat.{max (u + 1) v} :=
  (Scheme.Etale.forget X ⋙ Over.forget X).op ⋙ Scheme.Γ ⋙
    forget₂ CommRingCat CommMonCat ⋙ CommMonCat.units ⋙
    commGroupAddCommGroupEquivalence.functor ⋙ AddCommGrpCat.uliftFunctor.{max (u + 1) v, u}
```

Any identifier not defined above is Mathlib's or Lean's.
