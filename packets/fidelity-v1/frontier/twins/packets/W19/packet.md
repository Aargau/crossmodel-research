# Packet W19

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

## Stacks Project statement (tag 0A3M)

```tex
\begin{lemma}
\label{lemma-top-cohomology-coherent}
Let $X$ be a separated scheme of finite type over a field $k$.
Let $\mathcal{F}$ be a coherent sheaf of $\mathcal{O}_X$-modules.
Then $\dim_k H^d(X, \mathcal{F}) < \infty$ where $d = \dim(X)$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0A3M (5)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
universe u
variable (k : Type u) [Field k] {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
```

```lean
@[stacks 0A3M "the case `dim X = 0`, in every degree and without the separatedness hypothesis"]
theorem finiteDimensional_cohomologyOverField_of_finiteType_of_dimension_zero
    [LocallyOfFiniteType f] [QuasiCompact f] (hdim : topologicalKrullDim (X : Type u) = 0)
    (F : X.Modules) [F.IsCoherent] (n : ℕ) :
    FiniteDimensional k (cohomologyOverField k f F n)
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 0A3M "the case of an affine `X`"]
theorem finiteDimensional_topCohomology_of_isAffine [IsAffine X] [LocallyOfFiniteType f]
    [QuasiCompact f] [IsSeparated f] (F : X.Modules) [F.IsCoherent] (d : ℕ)
    (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d)
```

### Declaration 3

In scope:

```lean
namespace AlgebraicGeometry
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
universe u
```

```lean
@[stacks 0A3M]
theorem finiteDimensional_cohomologyOverField_topologicalKrullDim (k : Type u) [Field k]
    {X : Scheme.{u}} (f : X ⟶ Spec (.of k)) [LocallyOfFiniteType f] [QuasiCompact f]
    [IsSeparated f] (F : X.Modules) (hF : _root_.SheafOfModules.IsCoherent F) (d : ℕ)
    (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d)
```

### Declaration 4

In scope:

```lean
namespace AlgebraicGeometry.TopDegreeFiniteness
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
universe u
variable (k : Type u) [Field k]
```

```lean
@[stacks 0A3M]
theorem finiteDimensional_topCohomology_of_isSeparated {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
    [LocallyOfFiniteType f] [QuasiCompact f] [IsSeparated f] (F : X.Modules) [F.IsCoherent]
    (d : ℕ) (hd : topologicalKrullDim X = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d)
```

### Declaration 5

In scope:

```lean
namespace AlgebraicGeometry
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
universe u
variable (k : Type u) [Field k]
```

```lean
@[stacks 0A3M "the full statement: for X separated and of finite type over a field k, F a \
  coherent O_X-module and d = dim X, the k-vector space H^d(X, F) is finite-dimensional"]
theorem finiteDimensional_topCohomology_of_isSeparated {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
    [LocallyOfFiniteType f] [QuasiCompact f] [IsSeparated f] (F : X.Modules) [F.IsCoherent]
    (d : ℕ) (hd : topologicalKrullDim (X : Type u) = (d : WithBot ℕ∞)) :
    FiniteDimensional k (cohomologyOverField k f F d)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.cohomologyOverField
-- in scope where it is defined:
universe u
public noncomputable def cohomologyOverField (k : Type u) [Field k] {X : Scheme.{u}}
    (f : X ⟶ Spec (.of k)) (F : X.Modules) (n : ℕ) : ModuleCat.{u} k :=
  (ModuleCat.restrictScalars
    ((Scheme.ΓSpecIso (.of k)).inv ≫ f.appLE ⊤ ⊤ (by simp)).hom).obj
    ((SheafOfModules.evaluation X.ringCatSheaf (op (⊤ : X.Opens))).rightDerived n |>.obj F)
```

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

```lean
-- AlgebraicGeometry.Space.structureSheaf
-- in scope where it is defined:
universe v₁ v₂ u₁ u₂ u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
def structureSheaf (_hF : IsAlgebraicSpace B S hS F) :
    Sheaf (SmallEtale.topology B S hS F) CommRingCat.{u} :=
  structureSheaf' B S hS F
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

```lean
-- IsSite
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def IsSite (IsCov : Covering.{u, v, w} C → Prop) : Prop :=
  IsoCond IsCov ∧ CompositionCond IsCov ∧ BaseChangeCond IsCov
```

```lean
-- AlgebraicGeometry.BigEtaleSite.Contains  (matched by name after a dot)
-- in scope where it is defined:
universe u
public abbrev Contains (B : BigEtaleSite.{u}) (X : AlgebraicGeometry.Scheme.{u}) : Prop :=
  X.size < B.cutoff
```

```lean
-- AlgebraicGeometry.BigEtaleSite.obj  (matched by name after a dot)
-- in scope where it is defined:
universe u
public abbrev obj (B : BigEtaleSite.{u}) (X : AlgebraicGeometry.Scheme.{u})
    (hX : B.Contains X) : B.Scheme := ⟨X, hX⟩
```

2 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
