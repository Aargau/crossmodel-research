# Packet W25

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

## Stacks Project statement (tag 0D01)

```tex
\begin{proposition}
\label{proposition-hilb}
Let $S$ be a scheme. Let $f : X \to B$ be a morphism of algebraic
spaces over $S$. If $f$ is of finite presentation and separated, then
$\Hilbfunctor_{X/B}$ is an algebraic space locally of finite
presentation over $B$.
\end{proposition}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0D01 (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.Space
open CategoryTheory CategoryTheory.Limits
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
```

```lean
@[stacks 0D01]
theorem exists_hilbertPresheafModel_isAlgebraicSpace {X : AlgebraicSpaces B S hS}
    (D : QuotSituation B S hS) (f : X ⟶ D.Y)
    (_hfp : IsFinitePresentation B S hS f.hom) (_hsep : IsSeparated B S hS f.hom)
    (N : QuotSitePresheafModel D) (halg : IsAlgebraicSpace B S hS N.presheaf)
    (hlfp : IsLocallyOfFinitePresentation B S hS N.toBase)
    (e : hilbertPresheaf f ≅ D.quotSitePresheaf)
    (he : e.hom ≫ D.quotSitePresheafToBase = hilbertPresheafToBase f) :
    ∃ M : HilbertPresheafModel f,
      IsAlgebraicSpace B S hS M.presheaf ∧
        IsLocallyOfFinitePresentation B S hS M.toBase
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry.Space
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
```

```lean
@[stacks 0D01]
theorem exists_hilbertPresheafModel_isAlgebraicSpace_of_isSeparated
    {X Y : AlgebraicSpaces B S hS} (f : X ⟶ Y)
    (hfp : IsFinitePresentation B S hS f.hom) (hsep : IsSeparated B S hS f.hom) :
    ∃ M : HilbertPresheafModel f,
      IsAlgebraicSpace B S hS M.presheaf ∧ IsLocallyOfFinitePresentation B S hS M.toBase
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
-- AlgebraicGeometry.Space.HilbertPresheafModel
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {B S hS} {X Y : AlgebraicSpaces B S hS}
structure HilbertPresheafModel (f : X ⟶ Y) where
  
  presheaf : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u
  
  iso : presheaf ⋙ uliftFunctor.{u + 1, u} ≅ hilbertPresheaf f
```

```lean
-- AlgebraicGeometry.Space.IsFinitePresentation
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsFinitePresentation (f : X ⟶ Y) : Prop :=
  IsLocallyOfFinitePresentation B S hS f ∧
    IsQuasiCompact B S hS f ∧ IsQuasiSeparated B S hS f
```

```lean
-- AlgebraicGeometry.Space.IsLocallyOfFinitePresentation
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsLocallyOfFinitePresentation (f : X ⟶ Y) : Prop :=
  HoldsOnEveryEtaleChart B S hS
    (@AlgebraicGeometry.LocallyOfFinitePresentation.{u} : MorphismProperty Scheme.{u}) f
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
-- AlgebraicGeometry.Space.QuotSitePresheafModel
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
structure QuotSitePresheafModel (D : QuotSituation B S hS) where
  
  presheaf : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u
  
  iso : presheaf ⋙ uliftFunctor.{u + 1, u} ≅ D.quotSitePresheaf
```

```lean
-- AlgebraicGeometry.Space.QuotSituation
-- in scope where it is defined:
universe u
structure QuotSituation (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    extends QuotientSituation B S hS where
  
  finitePresentation : IsFinitePresentation B S hS f.hom
```

```lean
-- AlgebraicGeometry.Space.hilbertPresheaf
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {B S hS} {X Y : AlgebraicSpaces B S hS}
def hilbertPresheaf (f : X ⟶ Y) : (BigFppfOver B S hS)ᵒᵖ ⥤ Type (u + 1) where
  obj T := HilbertFamilyOver f T.unop
  map g := TypeCat.ofHom fun x => x.baseChange g.unop
  map_id T := ConcreteCategory.hom_ext _ _ fun x => x.baseChange_id T.unop
  map_comp g h := ConcreteCategory.hom_ext _ _ fun x => (x.baseChange_comp g.unop h.unop).symm
```

```lean
-- AlgebraicGeometry.Space.hilbertPresheafToBase
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {B S hS} {X Y : AlgebraicSpaces B S hS}
def hilbertPresheafToBase (f : X ⟶ Y) : hilbertPresheaf f ⟶ Y.obj ⋙ uliftFunctor.{u + 1, u} where
  app T := TypeCat.ofHom fun x => ULift.up (yonedaEquiv x.toBase)
  naturality := by
    intro T T' g
    ext x
    exact congrArg ULift.up (yonedaEquiv_naturality x.toBase g.unop).symm
```

```lean
-- AlgebraicGeometry.Space.QuotSituation.quotSitePresheaf  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
variable (D : QuotSituation B S hS)
def quotSitePresheaf : (BigFppfOver B S hS)ᵒᵖ ⥤ Type (u + 1) where
  obj T := QuotFamilyOver D T.unop
  map g := TypeCat.ofHom fun x => x.baseChange g.unop
  map_id T := ConcreteCategory.hom_ext _ _ fun x ↦ x.baseChange_id T.unop
  map_comp g h := ConcreteCategory.hom_ext _ _ fun x ↦ (x.baseChange_comp g.unop h.unop).symm
```

```lean
-- AlgebraicGeometry.Space.QuotSituation.quotSitePresheafToBase  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
variable (D : QuotSituation B S hS)
def quotSitePresheafToBase :
    D.quotSitePresheaf ⟶ D.Y.obj ⋙ uliftFunctor.{u + 1, u} where
  app T := TypeCat.ofHom fun x => ULift.up (yonedaEquiv x.toBase.hom)
  naturality T T' g := by
    ext x
    exact congrArg ULift.up (yonedaEquiv_naturality x.toBase.hom g.unop).symm
```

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
-- AlgebraicGeometry.Space.HilbertFamilyOver
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {B S hS} {X Y : AlgebraicSpaces B S hS}
structure HilbertFamilyOver (f : X ⟶ Y) (T : BigFppfOver B S hS) where
  
  toBase : yoneda.obj T ⟶ Y.obj
  
  family : HilbertFamily f (CostructuredArrow.mk toBase)
```

```lean
-- AlgebraicGeometry.Space.HoldsOnEveryEtaleChart
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev HoldsOnEveryEtaleChart (f : F ⟶ G) : Prop :=
  ∀ (U V : BigFppfOver B S hS)
      (a : yoneda.obj U ⟶ F) (b : yoneda.obj V ⟶ G) (h : U ⟶ V),
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf a →
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf b →
    yoneda.map h ≫ b = a ≫ f →
    P ((BigFppfOver.toScheme B S hS).map h)
```

```lean
-- AlgebraicGeometry.Space.IsClosedImmersion
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsClosedImmersion {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (f : F ⟶ G) : Prop :=
  (MorphismProperty.presheaf (MorphismProperty.inverseImage
    (@AlgebraicGeometry.IsClosedImmersion.{u} : MorphismProperty Scheme.{u})
    (BigFppfOver.toScheme B S hS))) f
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
-- AlgebraicGeometry.Space.IsQuasiSeparated
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsQuasiSeparated (f : F ⟶ G) : Prop :=
  IsQuasiCompact B S hS (pullback.diagonal f)
```

30 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
