# Packet W26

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

## Stacks Project statement (tag 0D3A)

```tex
\begin{lemma}
\label{lemma-ample-in-neighbourhood}
(For a more general version see
Descent on Spaces, Lemma \ref{spaces-descent-lemma-ample-in-neighbourhood}).
Let $Y$ be a Noetherian scheme. Let $X$ be an algebraic space over $Y$
such that the structure morphism $f : X \to Y$ is proper.
Let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module.
Let $y \in Y$ be a point such that $X_y$ is a scheme and
$\mathcal{L}_y$ is ample on $X_y$.
Then there is an open neighbourhood $V \subset Y$
of $y$ such that $\mathcal{L}|_{f^{-1}(V)}$ is ample on $f^{-1}(V)/V$
(as in Definition \ref{definition-relatively-ample}).
\end{lemma}
```

### Statements it refers to

`spaces-descent-lemma-ample-in-neighbourhood`:

```tex
\begin{lemma}
\label{lemma-ample-in-neighbourhood}
Let $S$ be a scheme.
Let $f : X \to Y$ be a proper morphism of algebraic spaces over $S$.
Let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module.
There exists an open subspace $V \subset Y$ characterized by
the following property:
A morphism $Y' \to Y$ of algebraic spaces factors
through $V$ if and only if the pullback $\mathcal{L}'$
of $\mathcal{L}$ to $X' = Y' \times_Y X$ is ample on $X'/Y'$
(as in Divisors on Spaces, Definition
\ref{spaces-divisors-definition-relatively-ample}).
\end{lemma}
```

`spaces-divisors-definition-relatively-ample`:

```tex
\begin{definition}
\label{definition-relatively-ample}
Let $S$ be a scheme.
Let $f : X \to Y$ be a morphism of algebraic spaces over $S$.
Let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module.
We say $\mathcal{L}$ is {\it relatively ample}, or {\it $f$-relatively ample},
or {\it ample on $X/Y$}, or {\it $f$-ample} if $f : X \to Y$
is representable and for every morphism $Z \to Y$
where $Z$ is a scheme, the pullback $\mathcal{L}_Z$ of $\mathcal{L}$
to $X_Z = Z \times_Y X$ is ample on $X_Z/Z$ as in
Morphisms, Definition \ref{morphisms-definition-relatively-ample}.
\end{definition}
```

`morphisms-definition-relatively-ample`:

```tex
\begin{definition}
\label{definition-relatively-ample}
\begin{reference}
\cite[II Definition 4.6.1]{EGA}
\end{reference}
Let $f : X \to S$ be a morphism of schemes.
Let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module.
We say $\mathcal{L}$ is {\it relatively ample}, or {\it $f$-relatively ample},
or {\it ample on $X/S$}, or {\it $f$-ample} if $f : X \to S$
is quasi-compact, and if for every affine open $V \subset S$
the restriction of $\mathcal{L}$ to the open subscheme
$f^{-1}(V)$ of $X$ is ample.
\end{definition}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0D3A (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.Space
open CategoryTheory CategoryTheory.Limits Opposite MonoidalCategory
universe u
attribute [local instance] modulesMonoidalCategory
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
```

```lean
@[stacks 0D3A]
theorem exists_mem_isRelativelyAmple_openSub_of_forall_isRelativelyAmple_residueField
    {Y : BigFppfOver B S hS}
    [_root_.AlgebraicGeometry.IsNoetherian ((BigFppfOver.toScheme B S hS).obj Y)]
    {X : AlgebraicSpaces B S hS} (f : X ⟶ representedAlgebraicSpace B S hS Y)
    (hf : IsProper B S hS f.hom) (L : Modules.{u, u} B S hS X.1 X.2)
    (hL : Stacks.SheafOfModules.IsInvertible (structurePresheaf B S hS X.1)
      ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS X.1 X.2).O)).property
        L)
    (y : (BigFppfOver.toScheme B S hS).obj Y)
    (hy : ∀ ⦃X₀ : AlgebraicSpaces B S hS⦄ (p₀ : X₀ ⟶ X)
      (f₀ : X₀ ⟶ representedAlgebraicSpace B S hS
        (residueFieldObject B S hS Y y (B.residueField_spec_contains Y.left.property y))),
      IsPullback p₀ f₀ f (ObjectProperty.homMk (yoneda.map
        (residueFieldMap B S hS Y y (B.residueField_spec_contains Y.left.property y)))) →
      IsRelativelyAmple B S hS f₀ ((modulePullback B S hS p₀).obj L)) :
    ∃ V : ((BigFppfOver.toScheme B S hS).obj Y).Opens, y ∈ V ∧
      ∀ ⦃X₁ : AlgebraicSpaces B S hS⦄ (p₁ : X₁ ⟶ X)
        (f₁ : X₁ ⟶ representedAlgebraicSpace B S hS (openSub Y V)),
        IsPullback p₁ f₁ f (ObjectProperty.homMk (yoneda.map (openSubHom Y V))) →
        IsRelativelyAmple B S hS f₁ ((modulePullback B S hS p₁).obj L)
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 0D3A]
theorem exists_mem_isRelativelyAmple_openSub_of_isAmple_baseChangeModule
    {Y : BigFppfOver B S hS}
    [_root_.AlgebraicGeometry.IsNoetherian ((BigFppfOver.toScheme B S hS).obj Y)]
    {X : AlgebraicSpaces B S hS} (f : X ⟶ representedAlgebraicSpace B S hS Y)
    (hf : IsProper B S hS f.hom) (L : Modules.{u, u} B S hS X.1 X.2)
    [Stacks.SheafOfModules.IsInvertible (structureSheaf B S hS X.1 X.2).obj
      (structureRingPresheaf_isSheaf B S hS X.1 X.2) L]
    (y : (BigFppfOver.toScheme B S hS).obj Y) (U : BigFppfOver B S hS) (p : yoneda.obj U ⟶ X.1)
    (q : U ⟶ residuePointObject Y y)
    (hsq : IsPullback p (yoneda.map q) f.hom (yoneda.map (residuePointHom Y y)))
    (hamp : ∃ hL : Stacks.Ample.IsInvertibleModule ((BigFppfOver.toScheme B S hS).obj U)
      (baseChangeModule B S hS L U p), @Stacks.Ample.IsAmple _ _ hL) :
    ∃ V : ((BigFppfOver.toScheme B S hS).obj Y).Opens, y ∈ V ∧
      ∀ ⦃X₁ : AlgebraicSpaces B S hS⦄ (p₁ : X₁ ⟶ X)
        (f₁ : X₁ ⟶ representedAlgebraicSpace B S hS (openSub Y V)),
        IsPullback p₁ f₁ f (ObjectProperty.homMk (yoneda.map (openSubHom Y V))) →
        IsRelativelyAmple B S hS f₁ ((modulePullback B S hS p₁).obj L)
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
-- AlgebraicGeometry.Space.IsProper
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsProper (f : F ⟶ G) : Prop :=
  IsSeparated B S hS f ∧ IsFiniteType B S hS f ∧ UniversallyClosed B S hS f
```

```lean
-- AlgebraicGeometry.Space.IsRelativelyAmple
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def IsRelativelyAmple {X Y : AlgebraicSpaces B S hS} (f : X ⟶ Y)
    (L : Modules.{u, u} B S hS X.1 X.2) : Prop :=
  yoneda.relativelyRepresentable f.hom ∧
    ∀ (T U : BigFppfOver B S hS) (g : yoneda.obj T ⟶ Y.1) (p : yoneda.obj U ⟶ X.1) (q : U ⟶ T),
      IsPullback p (yoneda.map q) f.hom g →
        ∃ hL : Stacks.Ample.IsInvertibleModule ((BigFppfOver.toScheme B S hS).obj U)
            (baseChangeModule B S hS L U p),
          @Stacks.RelativeAmple.IsRelativelyAmple _ _ ((BigFppfOver.toScheme B S hS).map q)
            (baseChangeModule B S hS L U p) hL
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
-- AlgebraicGeometry.Space.baseChangeModule
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def baseChangeModule {X : AlgebraicSpaces B S hS} (L : Modules.{u, u} B S hS X.1 X.2)
    (U : BigFppfOver B S hS) (p : yoneda.obj U ⟶ X.1) :
    ((BigFppfOver.toScheme B S hS).obj U).Modules :=
  restrictToChartScheme B S hS (yoneda.obj U) (isAlgebraicSpace_yoneda B S hS U)
    ((modulePullback B S hS (ObjectProperty.homMk p :
        (⟨yoneda.obj U, isAlgebraicSpace_yoneda B S hS U⟩ : AlgebraicSpaces B S hS) ⟶ X)).obj L)
    (idEtaleChart B S hS U)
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
-- AlgebraicGeometry.Space.openSub
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (X : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable def openSub (A : BigFppfOver B S hS)
    (O : ((BigFppfOver.toScheme B S hS).obj A).Opens) : BigFppfOver B S hS :=
  Over.mk (B.inclusion.preimage
    (show B.inclusion.obj ⟨(O : Scheme),
        lt_of_le_of_lt (Scheme.size_coe_opens_le _ O) A.left.property⟩ ⟶
      B.inclusion.obj A.left from O.ι) ≫ A.hom)
```

```lean
-- AlgebraicGeometry.Space.openSubHom
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (X : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable def openSubHom (A : BigFppfOver B S hS)
    (O : ((BigFppfOver.toScheme B S hS).obj A).Opens) : openSub A O ⟶ A :=
  Over.homMk (B.inclusion.preimage
    (show B.inclusion.obj ⟨(O : Scheme),
        lt_of_le_of_lt (Scheme.size_coe_opens_le _ O) A.left.property⟩ ⟶
      B.inclusion.obj A.left from O.ι)) rfl
```

```lean
-- AlgebraicGeometry.Space.representedAlgebraicSpace
-- in scope where it is defined:
universe v u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev representedAlgebraicSpace (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (U : BigFppfOver B S hS) : AlgebraicSpaces B S hS :=
  ⟨yoneda.obj U, isAlgebraicSpace_yoneda B S hS U⟩
```

```lean
-- AlgebraicGeometry.Space.residueFieldMap
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def residueFieldMap (U : BigFppfOver B S hS)
    (u : U.left.1) (hu : B.Contains (Spec (.of (U.left.1.residueField u)))) :
    residueFieldObject B S hS U u hu ⟶ U :=
  Over.homMk (⟨U.left.1.fromSpecResidueField u⟩ : B.obj hu ⟶ U.left)
```

```lean
-- AlgebraicGeometry.Space.residueFieldObject
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def residueFieldObject (U : BigFppfOver B S hS) (u : U.left.1)
    (hu : B.Contains (Spec (.of (U.left.1.residueField u)))) :
    BigFppfOver B S hS :=
  Over.mk (⟨U.left.1.fromSpecResidueField u ≫ U.hom.1⟩ : B.obj hu ⟶ B.obj hS)
```

```lean
-- AlgebraicGeometry.Space.residuePointHom
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
def residuePointHom (Y : BigFppfOver B S hS) (y : (BigFppfOver.toScheme B S hS).obj Y) :
    residuePointObject Y y ⟶ Y :=
  Over.homMk (ObjectProperty.homMk
    (((BigFppfOver.toScheme B S hS).obj Y).fromSpecResidueField y)) rfl
```

```lean
-- AlgebraicGeometry.Space.residuePointObject
-- in scope where it is defined:
universe u
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
def residuePointObject (Y : BigFppfOver B S hS) (y : (BigFppfOver.toScheme B S hS).obj Y) :
    BigFppfOver B S hS :=
  siteObject B S hS (BigFppfSite.residueField_spec_contains B Y.left.2 y)
    (((BigFppfOver.toScheme B S hS).obj Y).fromSpecResidueField y ≫ Y.hom.hom)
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
-- AlgebraicGeometry.Space.structurePresheaf
-- in scope where it is defined:
universe v₁ v₂ u₁ u₂ u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
def structurePresheaf : (SmallEtale B S hS F)ᵒᵖ ⥤ CommRingCat.{u} :=
  (SmallEtale.toOver B S hS F ⋙ BigFppfOver.toScheme B S hS).op ⋙ Scheme.Γ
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
-- AlgebraicGeometry.smallEtaleRingedSite
-- in scope where it is defined:
universe u
variable (B : BigEtaleSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev smallEtaleRingedSite : RingedSite.{u + 1, u, u} where
  C := SmallEtale B S hS
  J := SmallEtale.topology B S hS
  O := SmallEtale.commRingStructureSheaf B S hS
```

```lean
-- Modules
-- in scope where it is defined:
universe u
abbrev Modules (X : RingedSpace.{u}) : Type _ :=
  SheafOfModules.{u} (ringCatSheaf X)
```

```lean
-- Stacks.Ample.IsAmple
-- in scope where it is defined:
universe v u w
variable (X : Scheme.{u}) (L : X.Modules) [IsInvertibleModule X L]
def IsAmple : Prop := IsAmpleForPowers X (tensorPowModule X L)
```

```lean
-- Stacks.Ample.IsInvertibleModule
-- in scope where it is defined:
universe v u w
abbrev IsInvertibleModule (X : Scheme.{u}) (L : X.Modules) : Prop :=
  IsInvertible X.presheaf (Stacks.SheafInternalHom.isSheaf_structureRingPresheaf X) L
```

```lean
-- Stacks.SheafOfModules.IsInvertible
-- in scope where it is defined:
universe v u w
variable {C : Type u} [Category.{v} C] {J : GrothendieckTopology C}
  (O : Cᵒᵖ ⥤ CommRingCat.{w})
  (hO : Presheaf.IsSheaf J (Stacks.SheafOfModules.TensorSheafification.structureRingPresheaf O))
class IsInvertible
    (L : SheafOfModules.{w} (Stacks.SheafOfModules.TensorSheafification.structureSheaf O hO)) : Prop
      where
  
  exists_tensorFunctor : ∃ F : SheafOfModules.{w}
    (Stacks.SheafOfModules.TensorSheafification.structureSheaf O hO) ⥤
      SheafOfModules.{w} (Stacks.SheafOfModules.TensorSheafification.structureSheaf O hO),
    F.IsEquivalence ∧ Nonempty (TensorLeftUniversal O hO L F)
```

79 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
