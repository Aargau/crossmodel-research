# Packet W18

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

## Stacks Project statement (tag 09MW)

```tex
\begin{lemma}
\label{lemma-ample-on-reduction}
Let $i : Z \to X$ be a closed immersion of schemes
inducing a homeomorphism of underlying topological spaces.
Let $\mathcal{L}$ be an invertible sheaf on $X$.
Then $i^*\mathcal{L}$ is ample on $Z$, if and only if $\mathcal{L}$
is ample on $X$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 09MW (3)

### Declaration 1

In scope:

```lean
namespace Stacks.AmpleThickeningAscent
open AlgebraicGeometry CategoryTheory
open RingedSpaceModuleAdjunction
open Stacks.Ample
open Stacks.Thickenings
open Stacks.AmpleLocallyClosed (pullbackModule)
open Stacks.RelativeAmple (IsRelativelyAmple)
universe u
```

```lean
@[stacks 09MW]
theorem isAmple_modulePullback_iff {Z X : Scheme.{u}} (i : Z ⟶ X) [IsClosedImmersion i]
    (hi : IsHomeomorph i.base) (L : X.Modules) [IsInvertibleModule X L] :
    IsAmple Z ((modulePullback i.toLRSHom.toShHom).obj L) ↔ IsAmple X L
```

### Declaration 2

In scope:

```lean
namespace Stacks.AmpleThickeningLimit
open AlgebraicGeometry CategoryTheory
open RingedSpaceModuleAdjunction
open Stacks.Ample Stacks.AmpleTheory
universe u
variable {Z X : Scheme.{u}} (i : Z ⟶ X) (L : X.Modules) [IsInvertibleModule X L]
```

```lean
@[stacks 09MW "the implication `L` ample ⟹ `i^* L` ample"]
theorem isAmple_modulePullback [IsClosedImmersion i] (_hi : IsHomeomorph i.base)
    (hL : IsAmple X L) :
    IsAmple Z ((modulePullback i.toLRSHom.toShHom).obj L)
```

### Declaration 3

In scope:

```lean
namespace Stacks.AmpleThickeningLimit
open AlgebraicGeometry CategoryTheory CategoryTheory.Limits Opposite
open RingedSpaceModuleAdjunction
open Stacks.Ample Stacks.AmpleTheory
universe u
variable {Z X : Scheme.{u}} (i : Z ⟶ X) (L : X.Modules) [IsInvertibleModule X L]
```

```lean
@[stacks 09MW]
theorem isAmple_modulePullback_iff_of_isHomeomorph [IsClosedImmersion i]
    (hi : IsHomeomorph i.base) :
    IsAmple Z ((modulePullback i.toLRSHom.toShHom).obj L) ↔ IsAmple X L
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.Space.Modules  (matched by name after a dot)
-- in scope where it is defined:
universe u m
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable abbrev Modules (hF : IsAlgebraicSpace B S hS F) := SheafOfModules.{m}
  ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS F hF).O))
```

```lean
-- Modules  (matched by name after a dot)
-- in scope where it is defined:
universe u
abbrev Modules (X : RingedSpace.{u}) : Type _ :=
  SheafOfModules.{u} (ringCatSheaf X)
```

```lean
-- RingedSpaceModuleAdjunction.modulePullback  (possible match)
-- in scope where it is defined:
universe u
noncomputable def modulePullback {X Y : RingedSpace.{u, u}} (f : X ⟶ Y) :
    SheafOfModules.{u} (structureSheafRing Y) ⥤ SheafOfModules.{u} (structureSheafRing X) :=
  letI : (SheafOfModules.pushforward (structureSheafHom f)).IsRightAdjoint :=
    modulePushforward_isRightAdjoint f
  SheafOfModules.pullback (structureSheafHom f)
```

```lean
-- Stacks.Ample.IsAmple  (possible match)
-- in scope where it is defined:
universe v u w
variable (X : Scheme.{u}) (L : X.Modules) [IsInvertibleModule X L]
def IsAmple : Prop := IsAmpleForPowers X (tensorPowModule X L)
```

```lean
-- Stacks.Ample.IsInvertibleModule  (possible match)
-- in scope where it is defined:
universe v u w
abbrev IsInvertibleModule (X : Scheme.{u}) (L : X.Modules) : Prop :=
  IsInvertible X.presheaf (Stacks.SheafInternalHom.isSheaf_structureRingPresheaf X) L
```

```lean
-- AlgebraicGeometry.BigFppfOver
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev BigFppfOver := Over (B.obj hS)
```

```lean
-- AlgebraicGeometry.BigFppfSite
-- in scope where it is defined:
universe u v
structure BigFppfSite where
  
  initialSchemes : Set Scheme.{u}
  
  initialSchemes_small : Small.{u} initialSchemes
  
  cutoff : Cardinal.{u}
  
  aleph0_lt_cutoff : ℵ₀ < cutoff
  

  cutoff_isStrongPrelimit : Cardinal.IsStrongPrelimit cutoff
  
  aleph0_lt_cutoff_cof : ℵ₀ < cutoff.ord.cof
  
  initialSchemes_mem : ∀ X ∈ initialSchemes, X.size < cutoff
  
  initialCoverings : Set (Covering (SchemeBelow cutoff))
  
  initialCoverings_small : Small.{u + 1} initialCoverings
  

  initialCoverings_supported :
    ∀ E ∈ initialCoverings, CoveringSupportedOn initialSchemes E
  
  coveringBound : Cardinal.{u + 1}
  
  coveringOrdinal : Ordinal.{u + 1}
  
  coveringOrdinal_isSuccLimit : Order.IsSuccLimit coveringOrdinal
  
  initialCoverings_mem : ∀ E ∈ initialCoverings,
    CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E
  
  coverings_isSite : IsSite (CovBounded (IsFppfCovering (κ := cutoff)) coveringBound)
  
  fppf_has_representative : ∀ E : Covering (SchemeBelow cutoff), IsFppfCovering E →
    ∃ E' : Covering (SchemeBelow cutoff),
      CovBounded (IsFppfCovering (κ := cutoff)) coveringBound E' ∧ Covering.CombEquiv E E'
```

```lean
-- AlgebraicGeometry.IsAlgebraicSpace
-- in scope where it is defined:
universe u
structure IsAlgebraicSpace (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) : Prop where
  
  isSheaf : Presheaf.IsSheaf (BigFppfOver.topology B S hS) F
  
  diagonal_representable : yoneda.relativelyRepresentable (diag F)
  
  exists_atlas : ∃ (U : BigFppfOver B S hS) (f : yoneda.obj U ⟶ F),
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Surjective.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Etale.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f
```

```lean
-- AlgebraicGeometry.Space.smallEtaleRingedSite
-- in scope where it is defined:
universe u m
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
def smallEtaleRingedSite (hF : IsAlgebraicSpace B S hS F) : RingedSite.{u + 1, u, u} where
  C := SmallEtale B S hS F
  J := SmallEtale.topology B S hS F
  O := structureSheaf B S hS F hF
```

```lean
-- RingedSpaceModuleAdjunction.structureSheafHom
-- in scope where it is defined:
universe u
variable {X Y : RingedSpace.{u, u}} (f : X ⟶ Y)
noncomputable def structureSheafHom : structureSheafRing Y ⟶
    ((opensMap f).sheafPushforwardContinuous RingCat.{u}
        (Opens.grothendieckTopology Y.carrier)
        (Opens.grothendieckTopology X.carrier)).obj (structureSheafRing X) :=
  ObjectProperty.homMk (whiskerRight f.hom.c (forget₂ CommRingCat RingCat))
```

```lean
-- Stacks.Ample.IsAmpleForPowers
-- in scope where it is defined:
universe u
variable {X : Scheme.{u}} {M N : X.Modules}
def IsAmpleForPowers (X : Scheme.{u}) (pow : ℤ → X.Modules) : Prop :=
  CompactSpace X ∧ ∀ x : X, ∃ n : ℕ, 1 ≤ n ∧ ∃ s : Γ(pow (n : ℤ), ⊤), ∃ U : X.Opens,
    (U : Set X) = nonvanishingLocus (pow (n : ℤ)) s ∧ x ∈ U ∧ IsAffineOpen U
```

```lean
-- Stacks.Ample.tensorPowModule
-- in scope where it is defined:
universe v u w
variable (X : Scheme.{u}) (L : X.Modules) [IsInvertibleModule X L]
noncomputable def tensorPowModule (n : ℤ) : X.Modules :=
  tensorPow X.presheaf (Stacks.SheafInternalHom.isSheaf_structureRingPresheaf X) L n
```

```lean
-- Stacks.SheafOfModules.Tensor.ringSheaf
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C] {J : GrothendieckTopology C}
  (R : Sheaf J CommRingCat.{w})
def ringSheaf : Sheaf J RingCat.{w} :=
  letI := Stacks.hasSheafCompose_forget₂_commRingCat.{w, v, u} J
  ⟨R.obj ⋙ forget₂ CommRingCat RingCat,
    ((sheafCompose J (forget₂ CommRingCat RingCat)).obj R).property⟩
```

```lean
-- ringCatSheaf
-- in scope where it is defined:
universe u
abbrev ringCatSheaf (X : RingedSpace.{u}) :
    TopCat.Sheaf RingCat.{u} (X : TopCat) :=
  (sheafCompose _ (forget₂ CommRingCat RingCat.{u})).obj X.sheaf
```

```lean
-- structureSheafRing
-- in scope where it is defined:
universe u
noncomputable def structureSheafRing (X : RingedSpace.{u, u}) :
    Sheaf (Opens.grothendieckTopology X.carrier) RingCat.{u} :=
  ⟨(⟨X.presheaf, X.IsSheaf⟩ :
      Sheaf (Opens.grothendieckTopology X.carrier) CommRingCat.{u}).obj ⋙
        forget₂ CommRingCat RingCat,
    (Presheaf.isSheaf_iff_isSheaf_comp _ X.presheaf (forget₂ CommRingCat RingCat)).mp X.IsSheaf⟩
```

```lean
-- AlgebraicGeometry.SheafOfModules.IsInvertible  (possible match)
-- in scope where it is defined:
universe v u w
variable {C : Type u} [Category.{v} C] {J : GrothendieckTopology C}
  (O : Cᵒᵖ ⥤ CommRingCat.{w})
  (hO : Presheaf.IsSheaf J (Stacks.SheafOfModules.TensorSheafification.structureRingPresheaf O))
public abbrev IsInvertible
    (L : _root_.SheafOfModules.{w} (Stacks.SheafOfModules.TensorSheafification.structureSheaf O hO))
      : Prop :=
  Stacks.SheafOfModules.IsInvertible O hO L
```

```lean
-- AlgebraicGeometry.BigFppfOver.toScheme
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev toScheme : BigFppfOver B S hS ⥤ Scheme.{u} :=
  forget B S hS ⋙ B.inclusion
```

```lean
-- AlgebraicGeometry.BigFppfOver.topology
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev topology : GrothendieckTopology (BigFppfOver B S hS) :=
  B.topology.over (B.obj hS)
```

```lean
-- AlgebraicGeometry.CoveringSupportedOn
-- in scope where it is defined:
universe u v
def CoveringSupportedOn {κ : Cardinal.{u}} (S₀ : Set Scheme.{u})
    (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.1.1 ∈ S₀ ∧ ∀ i, (E.2.X i).1 ∈ S₀
```

```lean
-- AlgebraicGeometry.IsFppfCovering
-- in scope where it is defined:
universe u v
def IsFppfCovering {κ : Cardinal.{u}} (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.2.presieve₀ ∈ Scheme.fppfPrecoverage.comap (schemeBelowInclusion κ) E.1
```

```lean
-- AlgebraicGeometry.RingedSite
-- in scope where it is defined:
universe u v w
structure RingedSite where
  
  C : Type u
  
  [category : Category.{v} C]
  
  J : GrothendieckTopology C
  
  O : Sheaf J CommRingCat.{w}
```

```lean
-- AlgebraicGeometry.SchemeBelow
-- in scope where it is defined:
universe u
public abbrev SchemeBelow (κ : Cardinal.{u}) := (schemeSizeBelow κ).FullSubcategory
```

```lean
-- AlgebraicGeometry.Space.SmallEtale
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev SmallEtale := (IsEtaleChart B S hS F).FullSubcategory
```

```lean
-- AlgebraicGeometry.Space.SmallEtale.topology
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev topology : GrothendieckTopology (SmallEtale B S hS F) :=
  (precoverage B S hS F).toGrothendieck
```

15 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
