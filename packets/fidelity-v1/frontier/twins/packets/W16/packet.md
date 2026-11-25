# Packet W16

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

## Stacks Project statement (tag 08E2)

```tex
\begin{lemma}
\label{lemma-direct-image-coherent}
Let $S$ be a Noetherian scheme. Let $f : X \to S$ be a morphism of schemes
which is locally of finite type. Let $E$ be an object of
$D^b_{\textit{Coh}}(\mathcal{O}_X)$ such that the support of $H^i(E)$
is proper over $S$ for all $i$.
Then $Rf_*E$ is an object of $D^b_{\textit{Coh}}(\mathcal{O}_S)$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 08E2 (3)

### Declaration 1

In scope:

```lean
namespace Stacks.AlgebraicGeometry.ProperSupportCoherent
open AlgebraicGeometry CategoryTheory CategoryTheory.Limits CategoryTheory.ObjectProperty
open CategoryTheory.Pretriangulated
universe u
attribute [local instance 2000] HasDerivedCategory.standard
attribute [local instance 2000] HomotopyCategory.Plus.instHasPointwiseRightDerivedFunctorQuasiIso
attribute [local instance] isWeakSerreClass_isCoherent
variable {X S : Scheme.{u}} (f : X ⟶ S)
```

```lean
@[stacks 08E2]
theorem derivedCategoryBBounded_derivedPushforward_of_isProperOver_supp_unconditional
    [IsNoetherian S] [LocallyOfFiniteType f] (E : DerivedCategory X.Modules)
    (hcoh : ∀ j : ℤ, ((DerivedCategory.homologyFunctor X.Modules j).obj E).IsCoherent)
    (hsupp : ∀ j : ℤ, IsProperOver f
      ⟨SheafOfModules.supp ((DerivedCategory.homologyFunctor X.Modules j).obj E),
        @SheafOfModules.isClosed_supp _ _ _ (hcoh j).isFiniteType⟩)
    (a b : ℤ) (hGE : E.IsGE a) (hLE : E.IsLE b) :
    DerivedCategoryB.derivedCategoryBBounded (fun N : S.Modules => N.IsCoherent)
      ((derivedPushforwardModules f).obj E)
```

### Declaration 2

In scope:

```lean
namespace Stacks.AlgebraicGeometry.ProperSupportCoherent
open AlgebraicGeometry CategoryTheory CategoryTheory.Limits CategoryTheory.ObjectProperty
universe u
attribute [local instance 10000] HasDerivedCategory.standard
attribute [local instance 2000] HomotopyCategory.Plus.instHasPointwiseRightDerivedFunctorQuasiIso
```

```lean
@[stacks 08E2]
theorem derivedCategoryBBounded_derivedPushforward_of_properSupp {X S : Scheme.{u}} (f : X ⟶ S)
    [IsNoetherian S] [LocallyOfFiniteType f] (E : DerivedCategory X.Modules)
    (hcoh : ∀ j : ℤ, ((DerivedCategory.homologyFunctor X.Modules j).obj E).IsCoherent)
    (hsupp : ∀ j : ℤ, IsProperOver f
      ⟨SheafOfModules.supp ((DerivedCategory.homologyFunctor X.Modules j).obj E),
        @SheafOfModules.isClosed_supp _ _ _ (hcoh j).isFiniteType⟩)
    (a b : ℤ) (hGE : E.IsGE a) (hLE : E.IsLE b) :
    DerivedCategoryB.derivedCategoryBBounded (fun N : S.Modules => N.IsCoherent)
      ((derivedPushforwardModules f).obj E)
```

### Declaration 3

In scope:

```lean
namespace Stacks.AlgebraicGeometry.ProperSupportCoherent
open AlgebraicGeometry CategoryTheory CategoryTheory.Limits TopologicalSpace
universe u
attribute [local instance 10000] HasDerivedCategory.standard
attribute [local instance 2000] HomotopyCategory.Plus.instHasPointwiseRightDerivedFunctorQuasiIso
variable {X S : Scheme.{u}} (f : X ⟶ S) [IsLocallyNoetherian S] [LocallyOfFiniteType f]
  (F : X.Modules) [F.IsQuasicoherent] [F.IsFiniteType]
```

```lean
@[stacks 08E2]
theorem derivedCategoryBBounded_derivedPushforward [IsNoetherian S]
    (E : DerivedCategory X.Modules)
    (hcoh : ∀ j : ℤ, ((DerivedCategory.homologyFunctor X.Modules j).obj E).IsCoherent)
    (hsupp : ∀ j : ℤ, IsProperOver f
      ⟨SheafOfModules.supp ((DerivedCategory.homologyFunctor X.Modules j).obj E),
        @SheafOfModules.isClosed_supp _ _ _ (hcoh j).isFiniteType⟩)
    (a b : ℤ) (hGE : E.IsGE a) (hLE : E.IsLE b) :
    DerivedCategoryB.derivedCategoryBBounded (fun N : S.Modules => N.IsCoherent)
      ((derivedPushforwardModules f).obj E)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- DerivedCategoryB.derivedCategoryBBounded
-- in scope where it is defined:
universe w w' v v' u u'
variable {A : Type*} [Category A] [Abelian A] [HasDerivedCategory A]
def derivedCategoryBBounded (B : ObjectProperty A) : ObjectProperty (DerivedCategory A) :=
  fun X => IsBounded X ∧ derivedCategoryB B X
```

```lean
-- SheafOfModules.supp
-- in scope where it is defined:
universe u
noncomputable def supp {X : TopCat.{u}} {R : TopCat.Sheaf RingCat.{u} X}
    (F : SheafOfModules.{u} R) : Set X :=
  {x | ∃ a : (show TopCat.Presheaf Ab.{u} X from F.val.presheaf).stalk x, a ≠ 0}
```

```lean
-- AlgebraicGeometry.Space.IsFiniteType  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsFiniteType (f : X ⟶ Y) : Prop :=
  IsLocallyOfFiniteType B S hS f ∧ IsQuasiCompact B S hS f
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
-- Stacks.RelativeSpec.AlgebraSheaf.IsQuasicoherent  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {X : Scheme.{u}}
abbrev IsQuasicoherent (A : AlgebraSheaf X) : Prop := (underlyingModule A).IsQuasicoherent
```

```lean
-- AlgebraicGeometry.IsProperOver  (possible match)
-- in scope where it is defined:
universe u v
public abbrev IsProperOver {X S : Scheme.{u}} (f : X ⟶ S) [LocallyOfFiniteType f]
    (Z : Closeds X) : Prop :=
  IsProper ((Scheme.IdealSheafData.vanishingIdeal Z).subschemeι ≫ f)
```

```lean
-- AlgebraicGeometry.derivedPushforwardModules  (possible match)
-- in scope where it is defined:
universe u
variable {X S : Scheme.{u}} (f : X ⟶ S) [QuasiCompact f] [QuasiSeparated f]
abbrev derivedPushforwardModules : DerivedCategory X.Modules ⥤ DerivedCategory S.Modules :=
  RingedSpace.derivedPushforward f.toLRSHom.toShHom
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
-- AlgebraicGeometry.RingedSpace.derivedPushforward
-- in scope where it is defined:
universe u w
variable {X Y : RingedSpace.{u, u}} (f : X ⟶ Y)
public def derivedPushforward
    [HasDerivedCategory.{w} (SheafOfModules.{u} (structureSheafRing X))]
    [HasDerivedCategory.{w} (SheafOfModules.{u} (structureSheafRing Y))] :
    DerivedCategory (SheafOfModules.{u} (structureSheafRing X)) ⥤
      DerivedCategory (SheafOfModules.{u} (structureSheafRing Y)) :=
  (pushforwardToDerivedCategory f).totalRightDerived DerivedCategory.Qh
    (HomotopyCategory.quasiIso (SheafOfModules.{u} (structureSheafRing X)) (ComplexShape.up ℤ))
```

```lean
-- AlgebraicGeometry.Space.IsLocallyOfFiniteType
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsLocallyOfFiniteType (f : X ⟶ Y) : Prop :=
  HoldsOnEveryEtaleChart B S hS
    (@AlgebraicGeometry.LocallyOfFiniteType : MorphismProperty Scheme.{u}) f
```

```lean
-- AlgebraicGeometry.Space.IsQuasiCompact
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsQuasiCompact (f : F ⟶ G) : Prop :=
  ∀ (Z : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u),
    IsAlgebraicSpace B S hS Z →
    IsQuasiCompactSpace B S hS Z →
    ∀ (g : Z ⟶ G),
      IsQuasiCompactSpace B S hS (pullback g f)
```

```lean
-- DerivedCategoryB.IsBounded
-- in scope where it is defined:
universe w w' v v' u u'
variable {A : Type*} [Category A] [Abelian A] [HasDerivedCategory A]
def IsBounded (X : DerivedCategory A) : Prop :=
  IsBoundedBelow X ∧ IsBoundedAbove X
```

```lean
-- DerivedCategoryB.derivedCategoryB
-- in scope where it is defined:
universe w w' v v' u u'
variable {A : Type*} [Category A] [Abelian A] [HasDerivedCategory A]
def derivedCategoryB (B : ObjectProperty A) : ObjectProperty (DerivedCategory A) :=
  fun X => ∀ n : ℤ, B ((DerivedCategory.homologyFunctor A n).obj X)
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
-- Stacks.RelativeSpec.AlgebraSheaf
-- in scope where it is defined:
universe u
abbrev AlgebraSheaf (X : Scheme.{u}) := Under X.sheaf
```

```lean
-- Stacks.RelativeSpec.AlgebraSheaf.underlyingModule
-- in scope where it is defined:
universe u
variable {X : Scheme.{u}}
noncomputable def underlyingModule (A : AlgebraSheaf X) : X.Modules :=
  (SheafOfModules.restrictScalars.{u} (structureMap A)).obj (SheafOfModules.unit (ringSheaf A))
```

```lean
-- AlgebraicGeometry.BigEtaleSite.Contains  (matched by name after a dot)
-- in scope where it is defined:
universe u
public abbrev Contains (B : BigEtaleSite.{u}) (X : AlgebraicGeometry.Scheme.{u}) : Prop :=
  X.size < B.cutoff
```

```lean
-- AlgebraicGeometry.BigFppfSite.Contains  (matched by name after a dot)
-- in scope where it is defined:
universe u v
abbrev Contains (B : BigFppfSite.{u}) (X : Scheme.{u}) : Prop := X.size < B.cutoff
```

```lean
-- AlgebraicGeometry.BigEtaleSite
-- in scope where it is defined:
universe u
public structure BigEtaleSite where
  
  S₀ : Set Scheme.{u}
  
  small_S₀ : Small.{u} S₀
  
  cutoff : Cardinal.{u}
  
  aleph0_lt_cutoff : ℵ₀ < cutoff
  
  cutoff_isStrongPrelimit : cutoff.IsStrongPrelimit
  
  aleph0_lt_cutoff_cof : ℵ₀ < cutoff.ord.cof
  
  mem_cutoff_of_mem : ∀ X ∈ S₀, X.size < cutoff
  
  initialCoverings : Set (Covering (SchemeBelow cutoff))
  
  small_initialCoverings : Small.{u + 1} initialCoverings
  
  initial_objects_mem : ∀ 𝒰 ∈ initialCoverings,
    (schemeBelowInclusion cutoff).obj 𝒰.1 ∈ S₀ ∧
      ∀ i, (schemeBelowInclusion cutoff).obj (𝒰.2.X i) ∈ S₀
  
  initialCoverings_etale : ∀ 𝒰 ∈ initialCoverings, IsEtaleCovering 𝒰
  
  coveringBound : Cardinal.{u + 1}
  
  coveringOrdinal : Ordinal.{u + 1}
  
  coveringOrdinal_isSuccLimit : Order.IsSuccLimit coveringOrdinal
  
  initialCoverings_bounded : ∀ 𝒰 ∈ initialCoverings,
    CovBounded IsEtaleCovering coveringBound 𝒰
  
  coverings_isSite : IsSite (CovBounded (IsEtaleCovering (κ := cutoff)) coveringBound)
  
  exists_covering_rep : ∀ 𝒰 : Covering (SchemeBelow cutoff), IsEtaleCovering 𝒰 →
    ∃ 𝒱 : Covering (SchemeBelow cutoff),
      CovBounded IsEtaleCovering coveringBound 𝒱 ∧ Covering.CombEquiv 𝒰 𝒱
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
-- AlgebraicGeometry.IsFppfCovering
-- in scope where it is defined:
universe u v
def IsFppfCovering {κ : Cardinal.{u}} (E : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  E.2.presieve₀ ∈ Scheme.fppfPrecoverage.comap (schemeBelowInclusion κ) E.1
```

```lean
-- AlgebraicGeometry.RingedSpace.pushforwardToDerivedCategory
-- in scope where it is defined:
universe u w
variable {X Y : RingedSpace.{u, u}} (f : X ⟶ Y)
public def pushforwardToDerivedCategory
    [HasDerivedCategory.{w} (SheafOfModules.{u} (structureSheafRing Y))] :
    HomotopyCategory (SheafOfModules.{u} (structureSheafRing X)) (ComplexShape.up ℤ) ⥤
      DerivedCategory (SheafOfModules.{u} (structureSheafRing Y)) :=
  (modulePushforward f).mapHomotopyCategory (ComplexShape.up ℤ) ⋙ DerivedCategory.Qh
```

15 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
