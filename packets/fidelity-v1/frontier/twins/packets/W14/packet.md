# Packet W14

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

## Stacks Project statement (tag 086V)

```tex
\begin{lemma}
\label{lemma-topology-limit}
With same notation and assumptions as in Lemma \ref{lemma-inverse-limit-sets}
we have $|X| = \lim_i |X_i|$ as topological spaces.
\end{lemma}
```

### Statements it refers to

`spaces-limits-lemma-inverse-limit-sets`:

```tex
\begin{lemma}
\label{lemma-inverse-limit-sets}
Let $S$ be a scheme. Let $X = \lim_{i \in I} X_i$ be the limit of a directed
inverse system of algebraic spaces over $S$ with affine transition morphisms
(Lemma \ref{lemma-directed-inverse-system-has-limit}). If each $X_i$
is decent (for example quasi-separated or locally separated)
then $|X| = \lim_i |X_i|$ as sets.
\end{lemma}
```

`spaces-limits-lemma-directed-inverse-system-has-limit`:

```tex
\begin{lemma}
\label{lemma-directed-inverse-system-has-limit}
Let $S$ be a scheme. Let $I$ be a directed set.
Let $(X_i, f_{ii'})$ be an inverse system over $I$
in the category of algebraic spaces over $S$.
If the morphisms $f_{ii'} : X_i \to X_{i'}$ are affine, then the
limit $X = \lim_i X_i$ (as an fppf sheaf) is an algebraic space.
Moreover,
\begin{enumerate}
\item each of the morphisms $f_i : X \to X_i$ is affine,
\item for any $i \in I$ and any morphism of algebraic spaces
$T \to X_i$ we have
$$
X \times_{X_i} T = \lim_{i' \geq i} X_{i'} \times_{X_i} T.
$$
as algebraic spaces over $S$.
\end{enumerate}
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 086V (3)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.Space
open CategoryTheory CategoryTheory.Limits Cardinal
universe u
attribute [local instance] pointTopology
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {I : Type u} [Category.{u} I] [IsCofiltered I]
  (D : I ⥤ (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
```

```lean
@[stacks 086V]
theorem pointTopology_limit (hSize : #I < B.cutoff.ord.cof)
    (hHomSize : ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f)) :
    pointTopology B S hS (limit D) =
      ⨅ i : I, TopologicalSpace.induced (pointsMap B S hS (limit D) (limit.π D i))
        (pointTopology B S hS (D.obj i))
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 086V]
theorem pointTopology_limit_of_isSiteSmall (hb : IsSiteSmall B S hS D)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f)) :
    pointTopology B S hS (limit D) =
      ⨅ i : I, TopologicalSpace.induced (pointsMap B S hS (limit D) (limit.π D i))
        (pointTopology B S hS (D.obj i))
```

### Declaration 3

In scope: the same as for the previous declaration.

```lean
@[stacks 086V]
theorem isHomeomorph_pointsLimitComparison (hSize : #I < B.cutoff.ord.cof)
    (hHomSize : ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f))
    (hDecent : ∀ i, IsDecentSpace B S hS (D.obj i)) :
    IsHomeomorph (pointsLimitComparison B S hS D)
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
-- AlgebraicGeometry.Space.IsAffineHom
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsAffineHom {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (f : F ⟶ G) : Prop :=
  ∀ (Z : BigAffineFppf B S hS)
    (g : yoneda.obj ((BigAffineFppf.inclusion B S hS).obj Z) ⟶ G),
    ∃ (W : BigAffineFppf B S hS)
      (p : yoneda.obj ((BigAffineFppf.inclusion B S hS).obj W) ⟶ F)
      (q : (BigAffineFppf.inclusion B S hS).obj W ⟶
        (BigAffineFppf.inclusion B S hS).obj Z), IsPullback p (yoneda.map q) f g
```

```lean
-- AlgebraicGeometry.Space.IsDecentSpace
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
abbrev IsDecentSpace : Prop :=
  ∀ x : points B S hS F, HasQuasiCompactMonomorphicFieldRepresentative B S hS F x
```

```lean
-- AlgebraicGeometry.Space.IsSiteSmall
-- in scope where it is defined:
universe u
variable {J : Type u} [Category.{u} J] [IsCofiltered J]
variable {B : BigFppfSite.{u}} {S : Scheme.{u}} {hS : B.Contains S}
def Space.IsSiteSmall (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S) {I : Type u}
    [Category.{u} I] (D : I ⥤ (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) : Prop :=
  (#I < B.cutoff.ord.cof ∧ ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof) ∨
    ∀ ⦃i j : I⦄ (f : i ⟶ j), Mono (D.map f)
```

```lean
-- AlgebraicGeometry.Space.pointTopology
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def pointTopology (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) :
    TopologicalSpace (points B S hS F) where
  IsOpen W := ∀ (U : BigFppfOver B S hS) (a : yoneda.obj U ⟶ F),
    IsSchemeOpen B S hS U (pointsMap B S hS (yoneda.obj U) a ⁻¹' W)
  isOpen_univ := fun _ _ ↦ ⟨Set.univ, isOpen_univ, fun _ ↦ by simp⟩
  isOpen_inter := by
    rintro W₁ W₂ h₁ h₂ U a
    obtain ⟨V₁, hV₁, hmem₁⟩ := h₁ U a
    obtain ⟨V₂, hV₂, hmem₂⟩ := h₂ U a
    refine ⟨V₁ ∩ V₂, hV₁.inter hV₂, fun p ↦ ?_⟩
    simp only [Set.mem_preimage, Set.mem_inter_iff] at hmem₁ hmem₂ ⊢
    exact and_congr (hmem₁ p) (hmem₂ p)
  isOpen_sUnion := by
    intro s hs U a
    choose V hVopen hVmem using fun W : s ↦ hs W.1 W.2 U a
    refine ⟨⋃ W : s, V W, isOpen_iUnion hVopen, fun p ↦ ?_⟩
    simp only [Set.mem_preimage, Set.mem_sUnion, Set.mem_iUnion] at hVmem ⊢
    constructor
    · rintro ⟨W, hW, hpW⟩
      exact ⟨⟨W, hW⟩, (hVmem ⟨W, hW⟩ p).mp hpW⟩
    · rintro ⟨W, hpW⟩
      exact ⟨W.1, W.2, (hVmem W p).mpr hpW⟩
```

```lean
-- AlgebraicGeometry.Space.pointsLimitComparison
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable {I : Type u} [Category.{u} I] [IsCofiltered I]
  (D : I ⥤ (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable def pointsLimitComparison (y : points B S hS (limit D)) :
    {x : ∀ i, points B S hS (D.obj i) //
      ∀ {i j : I} (f : i ⟶ j), pointsMap B S hS (D.obj i) (D.map f) (x i) = x j} :=
  ⟨fun i ↦ pointsMap B S hS (limit D) (limit.π D i) y, fun {i _} f ↦ by
    rw [← Function.comp_apply (f := pointsMap B S hS (D.obj i) (D.map f)), ← pointsMap_comp,
      limit.w]⟩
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
-- AlgebraicGeometry.BigAffineFppf
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev BigAffineFppf := (IsAffineOver B S hS).FullSubcategory
```

```lean
-- AlgebraicGeometry.BigAffineFppf.inclusion
-- in scope where it is defined:
universe u v
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev inclusion : BigAffineFppf B S hS ⥤ BigFppfOver B S hS :=
  (IsAffineOver B S hS).ι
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
-- AlgebraicGeometry.Space.FieldValuedPoint.map
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
noncomputable def map {G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
    (α : F ⟶ G) (p : FieldValuedPoint B S hS F) :
    FieldValuedPoint B S hS G where
  carrier := p.carrier
  field := p.field
  contained := p.contained
  toBase := p.toBase
  value := α.app (Opposite.op (p.siteObject)) p.value
```

```lean
-- AlgebraicGeometry.Space.HasQuasiCompactMonomorphicFieldRepresentative
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u)
def HasQuasiCompactMonomorphicFieldRepresentative (x : points B S hS F) : Prop :=
  ∃ p : FieldValuedPoint B S hS F,
    p.class B S hS F = x ∧
    Mono (fieldMorphism B S hS F p) ∧
    IsQuasiCompact B S hS (fieldMorphism B S hS F p)
```

```lean
-- AlgebraicGeometry.Space.IsSchemeOpen
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
def IsSchemeOpen (U : BigFppfOver B S hS)
    (W : Set (points B S hS (yoneda.obj U))) : Prop :=
  ∃ V : Set ((BigFppfOver.toScheme B S hS).obj U), IsOpen V ∧
    ∀ p : FieldValuedPoint B S hS (yoneda.obj U),
      (p.class B S hS (yoneda.obj U) ∈ W ↔ schemePoint B S hS U p ∈ V)
```

26 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
