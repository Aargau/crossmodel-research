# Packet W15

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

## Stacks Project statement (tag 08B0)

```tex
\begin{lemma}
\label{lemma-spell-out-theorem-formal-functions}
Let $A$ be a ring. Let $I \subset A$ be an ideal. Assume $A$ is
Noetherian and complete with respect to $I$.
Let $f : X \to \Spec(A)$ be a proper morphism of algebraic spaces.
Let $\mathcal{F}$ be a coherent sheaf on $X$. Then
$$
H^p(X, \mathcal{F}) = \lim_n H^p(X, \mathcal{F}/I^n\mathcal{F})
$$
for all $p \geq 0$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 08B0 (3)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.Space
open CategoryTheory Stacks.IntertwinedFiltration Stacks.Cohomology.SiteModules
open scoped IsMulCommutative
attribute [local instance 5000] SheafOfModules.instAbelian
universe u
attribute [local instance] hasInjectiveResolutions_modules
variable {B : BigFppfSite.{u}} {A : Type u} [CommRing A] {hA : B.Contains (Spec (.of A))}
  {X : AlgebraicSpaces B (Spec (.of A)) hA} [IsNoetherianRing A]
  (f : X ⟶ schemeSpace (baseObject A B hA)) (hf : IsProper B (Spec (.of A)) hA f.hom)
  (F : Modules.{u, u} B (Spec (.of A)) hA X.1 X.2) [IsCoherent B (Spec (.of A)) hA X.1 X.2 F]
  (I : Ideal A) (p : ℕ)
```

```lean
@[stacks 08B0]
theorem bijective_cohomologyToIdealQuotientLimit [IsAdicComplete I A] :
    Function.Bijective
      (C1573.cohomologyToIdealQuotientLimit (baseRingHom A B hA X.1 X.2) F I p)
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry.Space
universe u
```

```lean
@[stacks 08B0]
theorem cohomologyToIdealQuotientLimit_bijective_of_isAdicComplete {B : BigFppfSite.{u}}
    {A : Type u} [CommRing A] [IsNoetherianRing A] {hA : B.Contains (Spec (.of A))}
    {X : AlgebraicSpaces B (Spec (.of A)) hA} (f : X ⟶ schemeSpace (baseObject A B hA))
    (hf : IsProper B (Spec (.of A)) hA f.hom) (F : Modules.{u, u} B (Spec (.of A)) hA X.1 X.2)
    [IsCoherent B (Spec (.of A)) hA X.1 X.2 F] (I : Ideal A) [IsAdicComplete I A] (p : ℕ) :
    Function.Bijective
      (C1573.cohomologyToIdealQuotientLimit (baseRingHom A B hA X.1 X.2) F I p)
```

### Declaration 3

In scope:

```lean
namespace AlgebraicGeometry.Space.C1573
open CategoryTheory Stacks.IntertwinedFiltration Stacks.IntertwinedFiltration.C1573
open Stacks.Cohomology.SiteModules
open scoped IsMulCommutative
attribute [local instance 5000] SheafOfModules.instAbelian
universe u
attribute [local instance] hasInjectiveResolutions_modules
variable {B : BigFppfSite.{u}} {A : Type u} [CommRing A] {hA : B.Contains (Spec (.of A))}
  {X : AlgebraicSpaces B (Spec (.of A)) hA} [IsNoetherianRing A]
  (f : X ⟶ schemeSpace (baseObject A B hA)) (hf : IsProper B (Spec (.of A)) hA f.hom)
  (F : Modules.{u, u} B (Spec (.of A)) hA X.1 X.2) [IsCoherent B (Spec (.of A)) hA X.1 X.2 F]
  (I : Ideal A) (p : ℕ)
```

```lean
-- registered with: add_to_stacks 08B0 AlgebraicGeometry.Space.C1573.bijective_cohomologyToIdealQuotientLimit
theorem bijective_cohomologyToIdealQuotientLimit [IsAdicComplete I A] :
    Function.Bijective
      (cohomologyToIdealQuotientLimit (baseRingHom A B hA X.1 X.2) F I p)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.AlgebraicSpaces
-- in scope where it is defined:
universe v u
abbrev AlgebraicSpaces (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S) :=
  ObjectProperty.FullSubcategory
    (fun F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u => IsAlgebraicSpace B S hS F)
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
-- AlgebraicGeometry.Space.C1573.cohomologyToIdealQuotientLimit
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
  {X : AlgebraicSpaces B S hS} {A : Type u} [CommRing A]
  (φ : A →+* ↥(GlobalSectionRing
    ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS X.1 X.2).O))))
  (F : Modules.{u, u} B S hS X.1 X.2) (I : Ideal A) (p : ℕ)
def cohomologyToIdealQuotientLimit :
    cohomologyRes φ p F →ₗ[A] cohomologyIdealQuotientLimit φ F I p :=
  towerLimitLift _ _ (cohomologyIdealQuotientProj φ F I p)
    (fun _ _ h => cohomologyIdealQuotientTr_comp_proj φ F I p h)
```

```lean
-- AlgebraicGeometry.Space.IsCoherent
-- in scope where it is defined:
universe u v w m
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) (hF : IsAlgebraicSpace B S hS F)
class IsCoherent (M : Modules.{u, m} B S hS F hF) : Prop
    extends SheafOfModules.IsQuasicoherentOnSite M, SheafOfModules.IsCoherentOnSite M
```

```lean
-- AlgebraicGeometry.Space.IsProper
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsProper (f : F ⟶ G) : Prop :=
  IsSeparated B S hS f ∧ IsFiniteType B S hS f ∧ UniversallyClosed B S hS f
```

```lean
-- AlgebraicGeometry.Space.Modules
-- in scope where it is defined:
universe u m
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable abbrev Modules (hF : IsAlgebraicSpace B S hS F) := SheafOfModules.{m}
  ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS F hF).O))
```

```lean
-- AlgebraicGeometry.Space.baseObject
-- in scope where it is defined:
universe u
variable (A : Type u) [CommRing A] (I : Ideal A) (B : BigFppfSite.{u})
  (hS : B.Contains (Spec (.of A))) (hSn : ∀ n, B.Contains (adicThickening A I n))
abbrev baseObject : BigFppfOver B (Spec (.of A)) hS := Over.mk (𝟙 (B.obj hS))
```

```lean
-- AlgebraicGeometry.Space.baseRingHom
-- in scope where it is defined:
universe u w
variable (A : Type u) [CommRing A] (B : BigFppfSite.{u})
    (hA : B.Contains (Spec (.of A)))
    (X : (BigFppfOver B (Spec (.of A)) hA)ᵒᵖ ⥤ Type u)
    (hX : IsAlgebraicSpace B (Spec (.of A)) hA X)
def baseRingHom :
    A →+* Stacks.Cohomology.SiteModules.GlobalSectionRing
      ((Stacks.SheafOfModules.Tensor.ringSheaf
        (smallEtaleRingedSite B (Spec (.of A)) hA X hX).O)) where
  toFun a := ⟨(fun U =>
    (((Scheme.ΓSpecIso (.of A)).inv ≫
      Scheme.Γ.map ((B.inclusion.map
        ((SmallEtale.toOver B (Spec (.of A)) hA X).obj U.unop).hom).op)).hom a)),
    by
      intro U V g
      let T := SmallEtale.toOver B (Spec (.of A)) hA X
      have hw :
          B.inclusion.map (T.map g.unop).left ≫
              B.inclusion.map (T.obj U.unop).hom =
            B.inclusion.map (T.obj V.unop).hom := by
        simpa only [← Functor.map_comp] using
          congrArg B.inclusion.map (Over.w (T.map g.unop))
      change (((Scheme.ΓSpecIso (.of A)).inv ≫
        (B.inclusion.map (T.obj U.unop).hom).appTop ≫
        (B.inclusion.map (T.map g.unop).left).appTop).hom a) =
        (((Scheme.ΓSpecIso (.of A)).inv ≫
          (B.inclusion.map (T.obj V.unop).hom).appTop).hom a)
      rw [← Scheme.Hom.comp_appTop, hw]⟩
  map_one' := Subtype.ext <| funext fun _ => RingHom.map_one _
  map_mul' a b := Subtype.ext <| funext fun _ => RingHom.map_mul _ a b
  map_zero' := Subtype.ext <| funext fun _ => RingHom.map_zero _
  map_add' a b := Subtype.ext <| funext fun _ => RingHom.map_add _ a b
```

```lean
-- AlgebraicGeometry.schemeSpace
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
def schemeSpace (U : BigFppfOver B S hS) : AlgebraicSpaces B S hS :=
  ⟨yoneda.obj U, isAlgebraicSpace_yoneda B S hS U⟩
```

```lean
-- Modules
-- in scope where it is defined:
universe u
abbrev Modules (X : RingedSpace.{u}) : Type _ :=
  SheafOfModules.{u} (ringCatSheaf X)
```

```lean
-- AlgebraicGeometry.BigFppfOver
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev BigFppfOver := Over (B.obj hS)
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
-- AlgebraicGeometry.SchemeBelow
-- in scope where it is defined:
universe u
public abbrev SchemeBelow (κ : Cardinal.{u}) := (schemeSizeBelow κ).FullSubcategory
```

```lean
-- AlgebraicGeometry.Space.C1573.cohomologyIdealQuotientLimit
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
  {X : AlgebraicSpaces B S hS} {A : Type u} [CommRing A]
  (φ : A →+* ↥(GlobalSectionRing
    ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS X.1 X.2).O))))
  (F : Modules.{u, u} B S hS X.1 X.2) (I : Ideal A) (p : ℕ)
abbrev cohomologyIdealQuotientLimit :=
  towerLimit (fun n => cohomologyIdealQuotient φ F I p n)
    (fun _ _ h => cohomologyIdealQuotientTr φ F I p h)
```

```lean
-- AlgebraicGeometry.Space.C1573.cohomologyIdealQuotientProj
-- in scope where it is defined:
universe u v w
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
  {X : AlgebraicSpaces B S hS} {A : Type u} [CommRing A]
  (φ : A →+*
    ↥(GlobalSectionRing
      ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS X.1 X.2).O))))
  (F : Modules.{u, u} B S hS X.1 X.2) (I : Ideal A) (p : ℕ)
abbrev cohomologyIdealQuotientProj (n : ℕ) :
    cohomologyRes φ p F →ₗ[A] cohomologyIdealQuotient φ F I p n :=
  cohomologyResMap φ p (idealQuotientπ φ F (I ^ n))
```

```lean
-- AlgebraicGeometry.Space.IsFiniteType
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsFiniteType (f : X ⟶ Y) : Prop :=
  IsLocallyOfFiniteType B S hS f ∧ IsQuasiCompact B S hS f
```

```lean
-- AlgebraicGeometry.Space.IsSeparated
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsSeparated (f : F ⟶ G) : Prop :=
  IsClosedImmersion B S hS (pullback.diagonal f)
```

```lean
-- AlgebraicGeometry.Space.SmallEtale.toOver
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev toOver : SmallEtale B S hS F ⥤ BigFppfOver B S hS :=
  inclusion B S hS F ⋙ CostructuredArrow.proj yoneda F
```

```lean
-- AlgebraicGeometry.Space.UniversallyClosed
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev UniversallyClosed (f : F ⟶ G) : Prop :=
  ∀ (Z : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u), IsAlgebraicSpace B S hS Z →
    ∀ g : Z ⟶ G, IsClosedMorphism B S hS (pullback.fst g f)
```

```lean
-- AlgebraicGeometry.Space.cohomologyRes
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
variable {X : AlgebraicSpaces B S hS} {A : Type u} [CommRing A]
  (φ : A →+* ↥(GlobalSectionRing
    ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS X.1 X.2).O))))
variable (p : ℕ)
abbrev cohomologyRes (M : Modules.{u, u} B S hS X.1 X.2) : ModuleCat.{u + 1} A :=
  (ModuleCat.restrictScalars φ).obj ((spaceCohomology B S hS X p).obj M)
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
-- AlgebraicGeometry.adicThickening
-- in scope where it is defined:
universe u
public abbrev adicThickening (A : Type u) [CommRing A] (I : Ideal A) (n : ℕ) :
    Scheme.{u} := Spec (.of (A ⧸ I ^ (n + 1)))
```

49 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
