# Packet W09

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

## Stacks Project statement (tag 060S)

```tex
\begin{lemma}
\label{lemma-locally-projective-pullback}
Let $S$ be a scheme.
Let $f : X \to Y$ be a morphism of algebraic spaces over $S$.
Let $\mathcal{G}$ be a quasi-coherent $\mathcal{O}_Y$-module.
If $\mathcal{G}$ is locally projective on $Y$, then $f^*\mathcal{G}$
is locally projective on $X$.
\end{lemma}
```

### Terms it uses, as the same chapter defines them

"locally projective":

```tex
\begin{definition}
\label{definition-locally-projective}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
Let $\mathcal{F}$ be a quasi-coherent $\mathcal{O}_X$-module.
We say $\mathcal{F}$ is {\it locally projective}
if the equivalent conditions of
Lemma \ref{lemma-locally-projective}
are satisfied.
\end{definition}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 060S (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry
namespace Space
open CategoryTheory
universe u m
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
```

```lean
@[stacks 060S]
theorem isLocallyProjective_restrictToChartScheme_modulePullback
    {X Y : AlgebraicSpaces B S hS} (f : X ⟶ Y) (G : Modules.{u, u} B S hS Y.1 Y.2)
    (hqcY : ∀ V : SmallEtale B S hS Y.1,
      (restrictToChartScheme B S hS Y.1 Y.2 G V).IsQuasicoherent)
    (hqcX : ((modulePullback B S hS f).obj G).IsQuasicoherentOnSite)
    (hsquare : ∀ (U : SmallEtale B S hS X.1) (V : SmallEtale B S hS Y.1)
        (ψ : U.1.left ⟶ V.1.left), U.1.hom ≫ f.hom = yoneda.map ψ ≫ V.1.hom →
      (restrictToChartScheme B S hS X.1 X.2 ((modulePullback B S hS f).obj G) U ≅
        (Scheme.Modules.pullback ((BigFppfOver.toScheme B S hS).map ψ)).obj
          (restrictToChartScheme B S hS Y.1 Y.2 G V)))
    (hG : ∀ V : SmallEtale B S hS Y.1,
      Scheme.Modules.IsLocallyProjective (restrictToChartScheme B S hS Y.1 Y.2 G V))
    (U : SmallEtale B S hS X.1) :
    Scheme.Modules.IsLocallyProjective
      (restrictToChartScheme B S hS X.1 X.2 ((modulePullback B S hS f).obj G) U)
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry
namespace Space
open CategoryTheory
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
```

```lean
@[stacks 060S]
theorem isLocallyProjective_restrictToChartScheme_modulePullback_of_isQuasicoherentOnSite
    {X Y : AlgebraicSpaces B S hS} (f : X ⟶ Y) (G : Modules.{u, u} B S hS Y.1 Y.2)
    (hG : G.IsQuasicoherentOnSite)
    (hproj : ∀ V : SmallEtale B S hS Y.1,
      Scheme.Modules.IsLocallyProjective (restrictToChartScheme B S hS Y.1 Y.2 G V))
    (U : SmallEtale B S hS X.1) :
    Scheme.Modules.IsLocallyProjective
      (restrictToChartScheme B S hS X.1 X.2 ((modulePullback B S hS f).obj G) U)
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
-- AlgebraicGeometry.Scheme.Modules.IsLocallyProjective
-- in scope where it is defined:
universe u m
public abbrev IsLocallyProjective {X : Scheme.{u}}
    (M : SheafOfModules.{m} X.ringCatSheaf) : Prop :=
  ∀ U : X.Opens, IsAffineOpen U →
    @Module.Projective Γ(X, U) _ (M.val.obj (.op U)) _ (M.val.obj (.op U)).isModule
```

```lean
-- AlgebraicGeometry.SmallEtale
-- in scope where it is defined:
universe u
variable (B : AlgebraicGeometry.BigEtaleSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev SmallEtale := (BigEtaleOver.IsEtaleOver B S hS).FullSubcategory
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
-- AlgebraicGeometry.Space.SmallEtale
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev SmallEtale := (IsEtaleChart B S hS F).FullSubcategory
```

```lean
-- AlgebraicGeometry.Space.modulePullback
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : AlgebraicSpaces B S hS}
noncomputable def modulePullback (f : X ⟶ Y) :
    Modules.{u, u} B S hS Y.1 Y.2 ⥤ Modules.{u, u} B S hS X.1 X.2 :=
  (smallEtaleRingedToposModulesHom B S hS f).pullbackModules
```

```lean
-- AlgebraicGeometry.Space.restrictToChartScheme
-- in scope where it is defined:
universe u m
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable def restrictToChartScheme (hF : IsAlgebraicSpace B S hS F)
    (M : Modules.{u, m} B S hS F hF) (U : SmallEtale B S hS F) :
    SheafOfModules.{max u m} (chartScheme U).ringCatSheaf := by
  letI : HasSheafify (Opens.grothendieckTopology (chartScheme U))
      AddCommGrpCat.{max u m} :=
    hasSheafifyEssentiallySmallSite _ _
  letI : (Opens.grothendieckTopology (chartScheme U)).WEqualsLocallyBijective
      AddCommGrpCat.{max u m} :=
    GrothendieckTopology.WEqualsLocallyBijective.ofEssentiallySmall _
  exact (PresheafOfModules.sheafification
      (𝟙 (chartScheme U).ringCatSheaf.obj)).obj
    ((PresheafOfModules.pushforward
        (chartSchemeRestrictionRingHom B S hS F U)).obj
      (SheafOfModules.uliftForPresentation M).val)
```

```lean
-- Modules
-- in scope where it is defined:
universe u
abbrev Modules (X : RingedSpace.{u}) : Type _ :=
  SheafOfModules.{u} (ringCatSheaf X)
```

```lean
-- CategoryTheory.Functor.FullImage.hom  (matched by name after a dot)
-- in scope where it is defined:
universe w v uI u
variable {I : Type uI} [Category.{v} I] {C : Type w} [Category.{u} C] (D : I ⥤ C)
public noncomputable def hom {j k : FullImage D} (g : j ⟶ k) : j.as ⟶ k.as := g.2.choose
```

```lean
-- SheafOfModules.IsQuasicoherentOnSite  (matched by name after a dot)
-- in scope where it is defined:
universe u v r m t
variable {C : Type u} [Category.{v} C] {J : GrothendieckTopology C}
  {R : Sheaf J RingCat.{r}}
class IsQuasicoherentOnSite (M : SheafOfModules.{m} R) : Prop where
  
  locally_hasGlobalPresentation : ∀ U : C,
    ∃ (I : Type (max u v)) (V : I → C) (f : ∀ i, V i ⟶ U),
      Sieve.ofArrows V f ∈ J U ∧ ∀ i, HasGlobalPresentation (M.over (V i))
```

```lean
-- Stacks.RelativeSpec.AlgebraSheaf.IsQuasicoherent  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {X : Scheme.{u}}
abbrev IsQuasicoherent (A : AlgebraSheaf X) : Prop := (underlyingModule A).IsQuasicoherent
```

```lean
-- AlgebraicGeometry.BigEtaleOver.IsEtaleOver
-- in scope where it is defined:
universe u
variable (B : AlgebraicGeometry.BigEtaleSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev IsEtaleOver : ObjectProperty (BigEtaleOver B S hS) :=
  fun X ↦ Etale (B.inclusion.map X.hom)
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
-- AlgebraicGeometry.Space.IsEtaleChart
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev IsEtaleChart : ObjectProperty (CostructuredArrow yoneda F) :=
  fun X ↦ (MorphismProperty.presheaf (MorphismProperty.inverseImage
    (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
    (BigFppfOver.toScheme B S hS))) X.hom
```

```lean
-- AlgebraicGeometry.Space.chartScheme
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev chartScheme {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
    {F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (U : SmallEtale B S hS F) : Scheme.{u} :=
  (BigFppfOver.toScheme B S hS).obj ((SmallEtale.toOver B S hS F).obj U)
```

```lean
-- AlgebraicGeometry.Space.chartSchemeRestrictionRingHom
-- in scope where it is defined:
universe u m
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable def chartSchemeRestrictionRingHom (U : SmallEtale B S hS F) :
    (chartScheme U).ringCatSheaf.obj ⟶
      (openChartFunctor B S hS F U).op ⋙
        (structurePresheaf B S hS F ⋙ forget₂ CommRingCat RingCat) :=
  Functor.whiskerRight (Scheme.restrictFunctorΓ (X := chartScheme U)).inv
    (forget₂ CommRingCat RingCat)
```

45 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
