# Packet W20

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

## Stacks Project statement (tag 0AQU)

```tex
\begin{lemma}
\label{lemma-etale-covering-rig-surjective}
Let $S$ be a scheme. Let $f : X \to Y$ be a morphism of locally Noetherian
formal algebraic spaces which is representable by algebraic spaces, \'etale,
and surjective. Then $f$ is rig-surjective.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0AQU (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.FormalSpace
open CategoryTheory CategoryTheory.Limits Opposite
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
open Cardinal
```

```lean
@[stacks 0AQU]
theorem isRigSurjective_of_isSurjective_of_isRepresentableEtale {X Y : FppfSheaf B S hS}
    (f : X ⟶ Y) (hf : IsRepresentableEtale B S hS f) (hsurj : IsSurjective B S hS f) :
    IsRigSurjective B S hS f
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry.FormalSpace
open Cardinal
universe u
open CategoryTheory CategoryTheory.Limits AlgebraicGeometry
attribute [local instance] sheaf_hasColimits
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
```

```lean
@[stacks 0AQU]
theorem isRigSurjective_of_isRepresentableEtale_of_isSurjective'
    {X Y : FppfSheaf B S hS} (f : X ⟶ Y)
    (hX : IsLocallyNoetherian B S hS X) (hY : IsLocallyNoetherian B S hS Y)
    (hf : IsRepresentableEtale B S hS f) (hsurj : IsSurjective B S hS f) :
    IsRigSurjective B S hS f
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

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
-- AlgebraicGeometry.FormalSpace.FppfSheaf
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev FppfSheaf := Sheaf (BigFppfOver.topology B S hS) (Type (u + 1))
```

```lean
-- AlgebraicGeometry.FormalSpace.IsLocallyNoetherian
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsLocallyNoetherian (X : FppfSheaf B S hS) : Prop :=
  IsFormalAlgebraicSpace B S hS X ∧
    HasAffineEtaleAtlasWithProperty B S hS X (IsNoetherian B S hS)
```

```lean
-- AlgebraicGeometry.FormalSpace.IsRepresentableEtale
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsRepresentableEtale {X Y : FppfSheaf B S hS} (f : X ⟶ Y) : Prop :=
  ∃ hf : Space.IsRepresentableByAlgebraicSpacesULift.{u + 1} B S hS f.hom,
    Space.HasPropertyULift.{u + 1} B S hS
      (fun _ _ g ↦ Space.IsEtaleULift.{u + 1} B S hS g.hom) f.hom hf
```

```lean
-- AlgebraicGeometry.FormalSpace.IsRigSurjective
-- in scope where it is defined:
universe u
abbrev IsRigSurjective (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : FppfSheaf B S hS} (f : X ⟶ Y) : Prop :=
  ∀ (R : Type u) [CommRing R] [IsDomain R] [IsDiscreteValuationRing R] [TopologicalSpace R]
    [IsTopologicalRing R] [IsLinearTopology R R],
    IsAdic (IsLocalRing.maximalIdeal R) → IsAdicComplete (IsLocalRing.maximalIdeal R) R →
      ∀ (hR : TopologicalRing.IsWeaklyAdmissible R) (D : QuotientSystem B S hS R)
        (p : formalSpectrum D ⟶ Y),
        Space.IsRepresentableByAlgebraicSpacesULift.{u + 1} B S hS p.hom →
          ∃ (R' : Type u) (_ : CommRing R') (_ : IsDomain R') (_ : IsDiscreteValuationRing R')
            (_ : Algebra R R') (_ : IsDiscreteValuationRing.IsExtension R R')
            (_ : TopologicalSpace R') (_ : IsTopologicalRing R') (_ : IsLinearTopology R' R'),
            IsAdic (IsLocalRing.maximalIdeal R') ∧
              IsAdicComplete (IsLocalRing.maximalIdeal R') R' ∧
                ∃ (D' : QuotientSystem B S hS R') (e : ContinuousHom D D')
                  (x : formalSpectrum D' ⟶ X),
                  e.toRingHom = algebraMap R R' ∧ x ≫ f = formalSpectrumMap hR e ≫ p
```

```lean
-- AlgebraicGeometry.FormalSpace.IsSurjective
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsSurjective {X Y : FppfSheaf B S hS} (f : X ⟶ Y) : Prop :=
  Space.IsSurjectiveULift.{u + 1} B S hS f.hom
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
-- AlgebraicGeometry.FormalSpace.ContinuousHom
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
  {A : Type u} [CommRing A] [TopologicalSpace A]
variable {C : Type u} [CommRing C] [TopologicalSpace C]
public structure ContinuousHom (D : QuotientSystem B S hS A)
    (E : QuotientSystem B S hS C) where
  
  toRingHom : A →+* C
  continuous : Continuous toRingHom
  overS : ∀ (J : { I : Ideal A // TopologicalRing.IsWeakIdealOfDefinition I })
      (K : { I : Ideal C // TopologicalRing.IsWeakIdealOfDefinition I })
      (h : J.1 ≤ Ideal.comap toRingHom K.1),
    Spec.map (CommRingCat.ofHom (Ideal.quotientMap K.1 toRingHom h)) ≫
      D.overS J = E.overS K
```

```lean
-- AlgebraicGeometry.FormalSpace.HasAffineEtaleAtlasWithProperty
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev HasAffineEtaleAtlasWithProperty (X : FppfSheaf B S hS)
    (P : FppfSheaf B S hS → Prop) : Prop :=
  letI : HasColimitsOfSize.{u + 1, u + 1} (FppfSheaf B S hS) := Sheaf.instHasColimitsOfSize
  ∃ (I : Type (u + 1)) (Xi : I → FppfSheaf B S hS) (f : ∀ i, Xi i ⟶ X),
    (∀ i, IsAffineFormalAlgebraicSpace B S hS (Xi i)) ∧
    (∀ i, ∃ hfi : Space.IsRepresentableByAlgebraicSpacesULift.{u + 1} B S hS (f i).hom,
      Space.HasPropertyULift.{u + 1} B S hS
        (fun _ _ g ↦ Space.IsEtaleULift.{u + 1} B S hS g.hom) (f i).hom hfi) ∧
    Sheaf.IsLocallySurjective (Sigma.desc f) ∧
    ∀ i, P (Xi i)
```

```lean
-- AlgebraicGeometry.FormalSpace.IsFormalAlgebraicSpace
-- in scope where it is defined:
universe u
abbrev IsFormalAlgebraicSpace (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (X : FppfSheaf B S hS) : Prop :=
  letI : HasColimitsOfSize.{u + 1, u + 1} (FppfSheaf B S hS) := Sheaf.instHasColimitsOfSize
  SatisfiesSetTheoreticCondition B S hS X ∧
    ∃ (I : Type (u + 1)) (Xi : I → FppfSheaf B S hS) (f : ∀ i, Xi i ⟶ X),
      (∀ i, IsAffineFormalAlgebraicSpace B S hS (Xi i)) ∧
      (∀ i, ∃ hfi : Space.IsRepresentableByAlgebraicSpacesULift.{u + 1} B S hS (f i).hom,
        Space.HasPropertyULift.{u + 1} B S hS
          (fun _ _ g ↦ Space.IsEtaleULift.{u + 1} B S hS g.hom) (f i).hom hfi) ∧
      Sheaf.IsLocallySurjective (Sigma.desc f)
```

```lean
-- AlgebraicGeometry.FormalSpace.IsNoetherian
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsNoetherian (X : FppfSheaf B S hS) : Prop :=
  HasSomeSurjectivePresentation B S hS X ∧
    ∃ (A : Type u) (_ : CommRing A) (_ : TopologicalSpace A) (_ : IsTopologicalRing A)
      (_ : IsLinearTopology A A),
      IsPresentingRing B S hS A X ∧ IsNoetherianRing A ∧ TopologicalRing.IsAdic A
```

```lean
-- AlgebraicGeometry.FormalSpace.QuotientSystem
-- in scope where it is defined:
universe u
public structure QuotientSystem (B : BigFppfSite.{u})
    (S : Scheme.{u}) (hS : B.Contains S) (A : Type u)
    [CommRing A] [TopologicalSpace A] where
  
  inSite : ∀ J : { I : Ideal A // TopologicalRing.IsWeakIdealOfDefinition I },
    B.Contains (Spec (.of (A ⧸ J.1)))
  
  overS : ∀ J : { I : Ideal A // TopologicalRing.IsWeakIdealOfDefinition I },
    Spec (.of (A ⧸ J.1)) ⟶ S
  compatible : ∀ (J L : { I : Ideal A // TopologicalRing.IsWeakIdealOfDefinition I })
      (h : J.1 ≤ L.1),
    Spec.map (CommRingCat.ofHom (Ideal.Quotient.factor h)) ≫ overS J = overS L
```

```lean
-- AlgebraicGeometry.FormalSpace.formalSpectrum
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
  {A : Type u} [CommRing A] [TopologicalSpace A]
public def formalSpectrum (D : QuotientSystem B S hS A) :
    Sheaf (BigFppfOver.topology B S hS) (Type (u + 1)) :=
  colimit (formalSpectrumDiagram D)
```

```lean
-- AlgebraicGeometry.FormalSpace.formalSpectrumMap
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
  {A : Type u} [CommRing A] [TopologicalSpace A]
variable {C : Type u} [CommRing C] [TopologicalSpace C]
public noncomputable def formalSpectrumMap
    {D : QuotientSystem B S hS A} {E : QuotientSystem B S hS C}
    [IsTopologicalRing A] [IsLinearTopology A A]
    (hA : TopologicalRing.IsWeaklyAdmissible A)
    (f : ContinuousHom D E) : formalSpectrum E ⟶ formalSpectrum D :=
  Classical.choose (existsUnique_formalSpectrumMap hA f)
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
-- AlgebraicGeometry.Space.HasPropertyULift
-- in scope where it is defined:
universe w u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev HasPropertyULift (P : MorphismProperty (AlgebraicSpacesULift.{w} B S hS))
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type (max w u)} (a : F ⟶ G)
    (ha : IsRepresentableByAlgebraicSpacesULift.{w} B S hS a) : Prop :=
  ∀ (U : BigFppfOver B S hS) (ξ : (uliftYoneda.{w}).obj U ⟶ G),
    P (ObjectProperty.homMk (pullback.fst ξ a) :
      (⟨pullback ξ a, ha U ξ⟩ : AlgebraicSpacesULift.{w} B S hS) ⟶
        (⟨(uliftYoneda.{w}).obj U, isAlgebraicSpaceULift_uliftYoneda.{w} B S hS U⟩ :
          AlgebraicSpacesULift.{w} B S hS))
```

```lean
-- AlgebraicGeometry.Space.IsEtaleULift
-- in scope where it is defined:
universe w u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsEtaleULift {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type (max w u)} (f : F ⟶ G) : Prop :=
  ∀ (U : BigFppfOver B S hS) (φ : (uliftYoneda.{w}).obj U ⟶ F),
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).relative (uliftYoneda.{w}) φ →
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).relative (uliftYoneda.{w}) (φ ≫ f)
```

```lean
-- AlgebraicGeometry.Space.IsRepresentableByAlgebraicSpacesULift
-- in scope where it is defined:
universe w u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsRepresentableByAlgebraicSpacesULift
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type (max w u)} (a : F ⟶ G) : Prop :=
  ∀ (U : BigFppfOver B S hS) (ξ : (uliftYoneda.{w}).obj U ⟶ G),
    IsAlgebraicSpaceULift.{w} B S hS (pullback ξ a)
```

```lean
-- AlgebraicGeometry.Space.IsSurjectiveULift
-- in scope where it is defined:
universe w u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsSurjectiveULift {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type (max w u)} (f : X ⟶ Y) : Prop :=
  Function.Surjective (pointsMapULift.{w} B S hS X f)
```

```lean
-- CovBounded
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def CovBounded (IsCov : Covering.{u, v, w} C → Prop) (κ : Cardinal.{w}) (𝒰 : Covering C) : Prop :=
  IsCov 𝒰 ∧ #𝒰.2.I₀ ≤ κ
```

```lean
-- Covering
-- in scope where it is defined:
universe u v w
abbrev Covering (C : Type u) [Category.{v} C] : Type (max u v (w + 1)) :=
  (U : C) × PreZeroHypercover.{w} U
```

```lean
-- Covering.CombEquiv
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def CombEquiv (𝒰 𝒱 : Covering.{u, v, w} C) : Prop :=
  ∃ h : 𝒰.1 = 𝒱.1, PreZeroHypercover.CombinatoriallyEquivalent (h ▸ 𝒰.2) 𝒱.2
```

36 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
