# Packet W07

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

## Stacks Project statement (tag 05B3)

```tex
\begin{lemma}
\label{lemma-finite-over-finite-module}
Let $f : X \to Y$ be a morphism of schemes.
Let $\mathcal{F}$ be a quasi-coherent $\mathcal{O}_X$-module.
Assume $f$ is a finite morphism.
Then $\mathcal{F}$ is an $\mathcal{O}_X$-module of finite type
if and only if $f_*\mathcal{F}$ is an $\mathcal{O}_Y$-module of finite
type.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 05B3 (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry
universe u
open CategoryTheory TopologicalSpace
open Stacks.AlgebraicGeometry
variable {X Y : Scheme.{u}}
```

```lean
@[stacks 05B3]
theorem isFiniteType_iff_pushforward_isFiniteType (f : X ⟶ Y) [IsFinite f] (F : X.Modules)
    [F.IsQuasicoherent] :
    F.IsFiniteType ↔ ((Scheme.Modules.pushforward f).obj F).IsFiniteType
```

### Declaration 2

In scope:

```lean
namespace Stacks.AlgebraicGeometry.FinitePushforwardCoherent
open CategoryTheory AlgebraicGeometry TopologicalSpace
open Stacks.AlgebraicGeometry.CoherentFinite
open Stacks.AlgebraicGeometry.CoherentTFAE
universe u
variable {X Y : Scheme.{u}} (f : Y ⟶ X) (F : Y.Modules)
```

```lean
@[stacks 05B3]
theorem isFiniteType_pushforward_iff [IsFinite f] [F.IsQuasicoherent] :
    F.IsFiniteType ↔ ((Scheme.Modules.pushforward f).obj F).IsFiniteType
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- Modules  (matched by name after a dot)
-- in scope where it is defined:
universe u
abbrev Modules (X : RingedSpace.{u}) : Type _ :=
  SheafOfModules.{u} (ringCatSheaf X)
```

```lean
-- PresheafOfModules.IsFiniteType  (matched by name after a dot)
-- in scope where it is defined:
universe u v w m
variable {C : Type u} [Category.{v} C] {R : Cᵒᵖ ⥤ RingCat.{w}}
class IsFiniteType (J : GrothendieckTopology C) (M : PresheafOfModules.{m} R) : Prop where
  
  exists_generators : ∃ (I : Type u) (U : I → C), J.CoversTop U ∧
    ∀ i, ∃ (n : ℕ) (s : Fin n → M.obj (op (U i))), Generates J M s
```

```lean
-- PresheafOfModules.Generates
-- in scope where it is defined:
universe u v w m
variable {C : Type u} [Category.{v} C] {R : Cᵒᵖ ⥤ RingCat.{w}}
def Generates (J : GrothendieckTopology C) (M : PresheafOfModules.{m} R)
    {U : C} {n : ℕ} (s : Fin n → M.obj (op U)) : Prop :=
  ∀ (V : C) (f : V ⟶ U) (t : M.obj (op V)),
    ∃ S : Sieve V, S ∈ J V ∧ ∀ (W : C) (g : W ⟶ V), S g →
      ∃ a : Fin n → R.obj (op W),
        ∑ i, a i • M.restrictₛₗ (g ≫ f).op (s i) = M.restrictₛₗ g.op t
```

```lean
-- ringCatSheaf
-- in scope where it is defined:
universe u
abbrev ringCatSheaf (X : RingedSpace.{u}) :
    TopCat.Sheaf RingCat.{u} (X : TopCat) :=
  (sheafCompose _ (forget₂ CommRingCat RingCat.{u})).obj X.sheaf
```

Any identifier not defined above is Mathlib's or Lean's.
