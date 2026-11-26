# Packet W05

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

## Stacks Project statement (tag 03FX)

```tex
\begin{lemma}
\label{lemma-cover-by-union-affines}
Let $S$ be a scheme.
Let $X$ be an algebraic space over $S$.
There exists a surjective \'etale morphism $U \to X$ where
$U$ is a disjoint union of affine schemes.
We may in addition assume each of these affines
maps into an affine open of $S$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 03FX (3)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry
open CategoryTheory CategoryTheory.Limits
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
```

```lean
@[stacks 03FX]
theorem IsAlgebraicSpace.exists_etale_surjective_coproduct_affine_cover
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) (hF : IsAlgebraicSpace B S hS F) :
    ∃ (U : BigFppfOver B S hS)
      (f : yoneda.obj U ⟶ F)
      (I : Type u) (Y : I → Scheme.{u})
      (e : (∐ Y) ≅ (BigFppfOver.toScheme B S hS).obj U),
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Surjective.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Etale.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (∀ i, IsAffine (Y i)) ∧
      (∀ i, ∃ (V : S.Opens), IsAffineOpen V ∧
        ∀ y : Y i,
          (Sigma.ι Y i ≫ e.hom ≫ B.inclusion.map U.hom) y ∈ V)
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 03FX "the cover may be taken separated"]
theorem IsAlgebraicSpace.exists_etale_surjective_isSeparated_cover
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) (hF : IsAlgebraicSpace B S hS F) :
    ∃ (U : BigFppfOver B S hS) (f : yoneda.obj U ⟶ F),
      Scheme.IsSeparated ((BigFppfOver.toScheme B S hS).obj U) ∧
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Surjective.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Etale.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f
```

### Declaration 3

In scope:

```lean
namespace AlgebraicGeometry.Space
open CategoryTheory CategoryTheory.Limits
universe u
```

```lean
@[stacks 03FX]
theorem exists_etale_surjective_coproduct_affine_cover
    (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
    (hF : IsAlgebraicSpace B S hS F) :
    ∃ (U : BigFppfOver B S hS)
      (f : yoneda.obj U ⟶ F)
      (I : Type u) (Y : I → Scheme.{u})
      (e : (∐ Y) ≅ (BigFppfOver.toScheme B S hS).obj U),
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Surjective.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (MorphismProperty.presheaf (MorphismProperty.inverseImage
        (@Etale.{u} : MorphismProperty Scheme.{u})
        (BigFppfOver.toScheme B S hS))) f ∧
      (∀ i, IsAffine (Y i)) ∧
      (∀ i, ∃ (V : S.Opens), IsAffineOpen V ∧
        ∀ y : Y i,
          (Sigma.ι Y i ≫ e.hom ≫ B.inclusion.map U.hom) y ∈ V)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.BigFppfOver
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev BigFppfOver := Over (B.obj hS)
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

```lean
-- AlgebraicGeometry.BigFppfSite.Contains  (matched by name after a dot)
-- in scope where it is defined:
universe u v
abbrev Contains (B : BigFppfSite.{u}) (X : Scheme.{u}) : Prop := X.size < B.cutoff
```

```lean
-- AlgebraicGeometry.BigFppfSite.obj  (matched by name after a dot)
-- in scope where it is defined:
universe u v
def obj (B : BigFppfSite.{u}) {X : Scheme.{u}} (hX : B.Contains X) : B.Schemes := ⟨X, hX⟩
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
-- AlgebraicGeometry.BigFppfOver.forget
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev forget : BigFppfOver B S hS ⥤ B.Schemes :=
  Over.forget (B.obj hS)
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
-- AlgebraicGeometry.SchemeBelow
-- in scope where it is defined:
universe u
public abbrev SchemeBelow (κ : Cardinal.{u}) := (schemeSizeBelow κ).FullSubcategory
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
-- AlgebraicGeometry.BigEtaleSite.Scheme  (matched by name after a dot)
-- in scope where it is defined:
universe u
public abbrev Scheme (B : BigEtaleSite.{u}) := SchemeBelow B.cutoff
```

```lean
-- AlgebraicGeometry.BigFppfSite.Schemes  (matched by name after a dot)
-- in scope where it is defined:
universe u v
abbrev Schemes (B : BigFppfSite.{u}) := SchemeBelow B.cutoff
```

```lean
-- AlgebraicGeometry.Scheme.size  (matched by name after a dot)
-- in scope where it is defined:
universe u
noncomputable def Scheme.size (S : Scheme.{u}) : Cardinal.{u} :=
  max Cardinal.aleph0
    (max (Cardinal.mk S.affineOpens)
      (⨆ U : S.affineOpens, Cardinal.mk Γ(S, U.1)))
```

```lean
-- AlgebraicGeometry.IsEtaleCovering
-- in scope where it is defined:
universe u
public abbrev IsEtaleCovering {κ : Cardinal.{u}}
    (𝒰 : Covering.{u + 1, u, u + 1} (SchemeBelow κ)) : Prop :=
  (𝒰.2.map (schemeBelowInclusion κ)).presieve₀ ∈
    Scheme.etalePrecoverage ((schemeBelowInclusion κ).obj 𝒰.1)
```

```lean
-- AlgebraicGeometry.schemeBelowInclusion
-- in scope where it is defined:
universe u
public abbrev schemeBelowInclusion (κ : Cardinal.{u}) : SchemeBelow κ ⥤ Scheme.{u} :=
  (schemeSizeBelow κ).ι
```

```lean
-- AlgebraicGeometry.schemeSizeBelow
-- in scope where it is defined:
universe u
public abbrev schemeSizeBelow (κ : Cardinal.{u}) : ObjectProperty Scheme.{u} :=
  fun X => X.size < κ
```

4 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
