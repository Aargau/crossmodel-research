# Packet W10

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

## Stacks Project statement (tag 06FP)

```tex
\begin{remark}
\label{remark-composition}
Let $\mathcal{P}$ be a property of morphisms of algebraic spaces
which is smooth local on the source-and-target and stable under composition.
Then the property of morphisms of algebraic stacks defined in
Definition \ref{definition-P}
is stable under composition. Namely, let $f : \mathcal{X} \to \mathcal{Y}$
and $g : \mathcal{Y} \to \mathcal{Z}$ be morphisms of algebraic stacks
having property $\mathcal{P}$. Choose an algebraic space $W$ and a
surjective smooth morphism $W \to \mathcal{Z}$. Choose an algebraic space
$V$ and a surjective smooth morphism $V \to \mathcal{Y} \times_\mathcal{Z} W$.
Finally, choose an algebraic space $U$ and a surjective and smooth morphism
$U \to \mathcal{X} \times_\mathcal{Y} V$. Then the morphisms
$V \to W$ and $U \to V$ have property $\mathcal{P}$ by definition.
Whence $U \to W$ has property $\mathcal{P}$ as we assumed that
$\mathcal{P}$ is stable under composition. Thus, by definition again,
we see that $g \circ f : \mathcal{X} \to \mathcal{Z}$ has
property $\mathcal{P}$.
\end{remark}
```

### Statements it refers to

`stacks-morphisms-definition-P`:

```tex
\begin{definition}
\label{definition-P}
Let $\mathcal{P}$ be a property of morphisms of algebraic spaces
which is smooth local on the source-and-target.
We say a morphism $f : \mathcal{X} \to \mathcal{Y}$ of algebraic stacks
{\it has property $\mathcal{P}$} if the equivalent conditions of
Lemma \ref{lemma-local-source-target}
hold.
\end{definition}
```

`stacks-morphisms-lemma-local-source-target`:

```tex
\begin{lemma}
\label{lemma-local-source-target}
Let $\mathcal{P}$ be a property of morphisms of algebraic spaces
which is smooth local on the source-and-target.
Let $f : \mathcal{X} \to \mathcal{Y}$ be a morphism of algebraic stacks.
Consider commutative diagrams
$$
\xymatrix{
U \ar[d]_a \ar[r]_h & V \ar[d]^b \\
\mathcal{X} \ar[r]^f & \mathcal{Y}
}
$$
where $U$ and $V$ are algebraic spaces and the vertical arrows are smooth.
The following are equivalent
\begin{enumerate}
\item for any diagram as above such that in addition
$U \to \mathcal{X} \times_\mathcal{Y} V$ is smooth
the morphism $h$ has property $\mathcal{P}$, and
\item for some diagram as above with $a : U \to \mathcal{X}$ surjective
the morphism $h$ has property $\mathcal{P}$.
\end{enumerate}
If $\mathcal{X}$ and $\mathcal{Y}$ are representable by algebraic spaces,
then this is also equivalent to $f$ (as a morphism of algebraic spaces)
having property $\mathcal{P}$. If $\mathcal{P}$ is also preserved under
any base change, and fppf local on the base, then for morphisms $f$
which are representable by algebraic spaces this
is also equivalent to $f$ having property $\mathcal{P}$ in the sense
of
Properties of Stacks,
Section \ref{stacks-properties-section-properties-morphisms}.
\end{lemma}
```

### Terms it uses, as the same chapter defines them

"smooth local on the source-and-target":

```tex
\noindent
Given a property of morphisms of algebraic spaces which is
{\it smooth local on the source-and-target}, see
Descent on Spaces,
Definition \ref{spaces-descent-definition-local-source-target}
we may use it to define a corresponding
property of morphisms of algebraic stacks, namely by imposing either of
the equivalent conditions of the lemma below.
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 06FP (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.Stack
open CategoryTheory
universe u w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
```

```lean
@[stacks 06FP]
theorem hasPropertyOnSomeSmoothDiagram_comp
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u))
    (hP : Space.IsSmoothLocalOnSourceAndTarget B S hS P)
    (hcomp : ∀ {U V W : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u},
      IsAlgebraicSpace B S hS U → IsAlgebraicSpace B S hS V → IsAlgebraicSpace B S hS W →
      ∀ (p : U ⟶ V) (q : V ⟶ W), P p → P q → P (p ≫ q))
    {𝒳 𝒴 𝒵 : CatFiberedInGroupoids.{u, u, u + 1, u + 1} (BigFppfOver B S hS)}
    (h𝒳 : IsAlgebraicStack.{u, w} B S hS 𝒳.val)
    (h𝒴 : IsAlgebraicStack.{u, w} B S hS 𝒴.val)
    (h𝒵 : IsAlgebraicStack.{u, w} B S hS 𝒵.val)
    (f : 𝒳 ⟶ 𝒴) (g : 𝒴 ⟶ 𝒵)
    (hf : HasPropertyOnSomeSmoothDiagram B S hS P f)
    (hg : HasPropertyOnSomeSmoothDiagram B S hS P g) :
    HasPropertyOnSomeSmoothDiagram B S hS P (f ≫ g)
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry.Stack
open CategoryTheory CategoryTheory.Limits
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
```

```lean
@[stacks 06FP]
theorem hasPropertyOnSomeSmoothDiagram_comp_of_precomp
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u))
    (hprecomp : ∀ {X₀ Y₀ Z₀ : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X₀) (_hY : IsAlgebraicSpace B S hS Y₀)
      (_hZ : IsAlgebraicSpace B S hS Z₀) (p : X₀ ⟶ Y₀) (q : Y₀ ⟶ Z₀),
      Space.IsSmooth B S hS p → P q → P (p ≫ q))
    (hcomp : ∀ {X₀ Y₀ Z₀ : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X₀) (_hY : IsAlgebraicSpace B S hS Y₀)
      (_hZ : IsAlgebraicSpace B S hS Z₀) (p : X₀ ⟶ Y₀) (q : Y₀ ⟶ Z₀),
      P p → P q → P (p ≫ q))
    [(spaceProperty B S hS P).IsStableUnderBaseChange]
    {𝒳 𝒴 𝒵 : CatFiberedInGroupoids.{u, u, u + 1, u + 1} (BigFppfOver B S hS)}
    (f : 𝒳 ⟶ 𝒴) (g : 𝒴 ⟶ 𝒵)
    (hf : HasPropertyOnSomeSmoothDiagram B S hS P f)
    (hg : HasPropertyOnSomeSmoothDiagram B S hS P g) :
    HasPropertyOnSomeSmoothDiagram B S hS P (f ≫ g)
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
-- AlgebraicGeometry.Space.IsSmooth
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsSmooth (f : X ⟶ Y) : Prop :=
  HoldsOnEveryEtaleChart B S hS
    (@AlgebraicGeometry.Smooth.{u} : MorphismProperty Scheme.{u}) f
```

```lean
-- AlgebraicGeometry.Space.IsSmoothLocalOnSourceAndTarget
-- in scope where it is defined:
universe u
structure IsSmoothLocalOnSourceAndTarget
    (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u)) : Prop where
  
  precomp :
    ∀ {X Y Z : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X)
      (_hY : IsAlgebraicSpace B S hS Y)
      (_hZ : IsAlgebraicSpace B S hS Z)
      (f : X ⟶ Y) (g : Y ⟶ Z),
      IsSmooth B S hS f → P g → P (f ≫ g)
  
  pullbackSnd_of_smooth :
    ∀ {X Y Y' : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X)
      (_hY : IsAlgebraicSpace B S hS Y)
      (_hY' : IsAlgebraicSpace B S hS Y')
      (f : X ⟶ Y) (g : Y' ⟶ Y),
      P f → IsSmooth B S hS g → P (pullback.snd f g)
  

  iff_forall_exists_smooth_neighborhood :
    ∀ {X Y : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
      (_hX : IsAlgebraicSpace B S hS X)
      (_hY : IsAlgebraicSpace B S hS Y)
      (f : X ⟶ Y),
      P f ↔
        ∀ x : points B S hS X,
          ∃ (U V : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
            (_hU : IsAlgebraicSpace B S hS U)
            (_hV : IsAlgebraicSpace B S hS V)
            (a : U ⟶ X) (b : V ⟶ Y) (h : U ⟶ V)
            (u : points B S hS U),
            IsSmooth B S hS a ∧
              IsSmooth B S hS b ∧
              pointsMap B S hS U a u = x ∧
              h ≫ b = a ≫ f ∧ P h
```

```lean
-- AlgebraicGeometry.Stack.HasPropertyOnSomeSmoothDiagram
-- in scope where it is defined:
universe u w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev HasPropertyOnSomeSmoothDiagram
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u))
    {𝒳 𝒴 : CatFiberedInGroupoids.{u, u, u + 1, u + 1} (BigFppfOver B S hS)} (f : 𝒳 ⟶ 𝒴) :
    Prop :=
  ∃ (U V : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
    (_hU : IsAlgebraicSpace B S hS U)
    (_hV : IsAlgebraicSpace B S hS V)
    (a : fibredCategory B S hS U ⟶ 𝒳)
    (b : fibredCategory B S hS V ⟶ 𝒴)
    (h : U ⟶ V),
      Nonempty ((associatedMap B S hS h).1 ≫ b ≅ a ≫ f) ∧
      IsRelativelySmooth B S hS a ∧
      IsSurjectiveOnObjects B S hS
        (fibredCategory B S hS U).val.p 𝒳.val.p
        (CatFiberedInGroupoids.homFunctor a) ∧
      IsRelativelySmooth B S hS b ∧ P h
```

```lean
-- AlgebraicGeometry.Stack.spaceProperty
-- in scope where it is defined:
universe u w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev spaceProperty
    (P : MorphismProperty ((BigFppfOver B S hS)ᵒᵖ ⥤ Type u)) :
    MorphismProperty (AlgebraicSpaces B S hS) :=
  fun _ _ g => P g.hom
```

```lean
-- CategoryTheory.CatFiberedInGroupoids  (possible match)
-- in scope where it is defined:
universe v₁ v₂ u₁ u₂
variable {𝒞 : Type u₁} [Category.{v₁} 𝒞]
abbrev CatFiberedInGroupoids (𝒞 : Type u₁) [Category.{v₁} 𝒞] :=
  Bicategory.InducedBicategory (BasedCategory.{v₂, u₂} 𝒞)
    (Subtype.val (p := fun 𝒳 : BasedCategory.{v₂, u₂} 𝒞 ↦ 𝒳.p.IsFiberedInGroupoids))
```

```lean
-- AlgebraicGeometry.AlgebraicSpaces
-- in scope where it is defined:
universe v u
abbrev AlgebraicSpaces (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S) :=
  ObjectProperty.FullSubcategory
    (fun F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u => IsAlgebraicSpace B S hS F)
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
-- AlgebraicGeometry.Space.points
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev points : Type (u + 1) :=
  Quot (FieldValuedPoint.HasCommonExtension B S hS F)
```

```lean
-- AlgebraicGeometry.Space.pointsMap
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable def pointsMap {G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
    (α : F ⟶ G) : points B S hS F → points B S hS G :=
  Quot.map (FieldValuedPoint.map B S hS F α)
    (fun _ _ h ↦ FieldValuedPoint.hasCommonExtension_map B S hS F α h)
```

```lean
-- AlgebraicGeometry.Stack.IsRelativelySmooth
-- in scope where it is defined:
universe u v w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsRelativelySmooth
    {𝒳 𝒴 : CatFiberedInGroupoids.{u, v, u + 1, w} (BigFppfOver B S hS)} (f : 𝒳 ⟶ 𝒴) : Prop :=
  ∃ hf : IsRepresentableByAlgebraicSpaces B S hS f.hom,
    HasRelativeProperty.{u, v, w, u} B S hS (Space.smoothMorphismProperty B S hS) f hf
```

```lean
-- AlgebraicGeometry.Stack.IsSurjectiveOnObjects
-- in scope where it is defined:
universe u uX uY uZ vX vY vZ v w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def IsSurjectiveOnObjects
    {X : Type uX} [Category.{vX} X] {Y : Type uY} [Category.{vY} Y]
    (pX : X ⥤ BigFppfOver B S hS) (pY : Y ⥤ BigFppfOver B S hS) (F : X ⥤ Y) : Prop :=
  ∀ (U : BigFppfOver B S hS), IsFieldObject B S hS U →
    ∀ (y : Y), pY.obj y = U →
      ∃ (V : BigFppfOver B S hS),
        IsFieldObject B S hS V ∧
          ∃ (f : V ⟶ U) (x : X), pX.obj x = V ∧
            ∃ α : F.obj x ⟶ y, pY.IsHomLift f α
```

```lean
-- AlgebraicGeometry.Stack.associatedMap
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def associatedMap
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (a : F ⟶ G) :
    {f : fibredCategory B S hS F ⟶ fibredCategory B S hS G //
      ∀ x : (fibredCategory B S hS F).val.obj,
      HEq ((CatFiberedInGroupoids.homFunctor f).obj x).fiber
          (Discrete.mk (a.app (Opposite.op x.base)
            (Discrete.as (show Discrete (F.obj (Opposite.op x.base)) from x.fiber))))} := by
  let f : (fibredCategory B S hS F).val.obj ⥤ (fibredCategory B S hS G).val.obj :=
    { obj X := ⟨X.base, Discrete.mk (a.app (Opposite.op X.base) X.fiber.as)⟩
      map {X Y} g := {
        base := g.base
        fiber := Discrete.eqToHom (by
          calc
            a.app (Opposite.op X.base) X.fiber.as =
                a.app (Opposite.op X.base)
                  (F.map g.base.op Y.fiber.as) :=
                    congrArg (a.app (Opposite.op X.base)) (Discrete.eq_of_hom g.fiber)
            _ = G.map g.base.op (a.app (Opposite.op Y.base) Y.fiber.as) := by
                    have hn := congrFun
                      (congrArg (fun q => TypeCat.homEquiv q) (a.naturality g.base.op))
                      Y.fiber.as
                    simpa only [TypeCat.homEquiv_apply, ConcreteCategory.comp_apply] using hn) }
      map_id X := by
        refine Pseudofunctor.CoGrothendieck.Hom.ext _ _ (by rfl) ?_
        apply Discrete.hom_eq
      map_comp f₁ f₂ := by
        refine Pseudofunctor.CoGrothendieck.Hom.ext _ _ (by rfl) ?_
        apply Discrete.hom_eq }
  let bf : (fibredCategory B S hS F).val ⥤ᵇ (fibredCategory B S hS G).val := ⟨f, rfl⟩
  exact ⟨(CatFiberedInGroupoids.homEquivBasedFunctor _ _).symm bf, fun _ => HEq.rfl⟩
```

```lean
-- AlgebraicGeometry.Stack.fibredCategory
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def fibredCategory
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) :
    CatFiberedInGroupoids (BigFppfOver B S hS) :=
  CatFiberedInGroupoids.mk (presheafOfGroupoids (F ⋙ typeToGrpd))
    (isFiberedInGroupoids_presheafOfGroupoids (F ⋙ typeToGrpd))
```

```lean
-- CategoryTheory.CatFiberedInGroupoids.homFunctor
-- in scope where it is defined:
universe v₁ v₂ u₁ u₂
variable {𝒞 : Type u₁} [Category.{v₁} 𝒞]
variable {P : BasedCategory.{v₂, u₂} 𝒞 → Prop}
  {𝒳 𝒴 : Bicategory.InducedBicategory (BasedCategory.{v₂, u₂} 𝒞) (Subtype.val (p := P))}
abbrev homFunctor (G : 𝒳 ⟶ 𝒴) : 𝒳.val.obj ⥤ 𝒴.val.obj :=
  G.hom.toFunctor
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

30 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
