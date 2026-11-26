# Packet W13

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

## Stacks Project statement (tag 0827)

```tex
\begin{lemma}
\label{lemma-descend-opens}
Notation and assumptions as in Situation \ref{situation-descent}.
For any quasi-compact open subspace $U \subset X$ there exists an $i$
and a quasi-compact open $U_i \subset X_i$ whose inverse image in $X$ is $U$.
\end{lemma}
```

### Statements it refers to

`spaces-limits-situation-descent`:

```tex
\begin{situation}
\label{situation-descent}
Let $S$ be a scheme. Let $X = \lim_{i \in I} X_i$ be the limit of a directed
inverse system of algebraic spaces over $S$ with affine transition morphisms
(Lemma \ref{lemma-directed-inverse-system-has-limit}).
We assume that $X_i$ is quasi-compact and quasi-separated for all $i \in I$.
We also choose an element $0 \in I$.
\end{situation}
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

## Lean declarations carrying tag 0827 (2)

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
@[stacks 0827]
theorem exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq (hSize : #I < B.cutoff.ord.cof)
    (hHomSize : ∀ i j : I, #(i ⟶ j) < B.cutoff.ord.cof)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f))
    (U : Subfunctor (limit D)) (hU : IsOpenSubspace B S hS U)
    (hUqc : IsQuasiCompactSpace B S hS U.toFunctor) :
    ∃ (i : I) (V : Subfunctor (D.obj i)), IsOpenSubspace B S hS V ∧
      IsQuasiCompactSpace B S hS V.toFunctor ∧ V.preimage (limit.π D i) = U
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 0827]
theorem exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq_of_isSiteSmall (hb : IsSiteSmall B S
    hS D)
    (hD : ∀ i, IsAlgebraicSpace B S hS (D.obj i))
    (hAffine : ∀ {i j : I} (f : i ⟶ j), IsAffineHom B S hS (D.map f))
    (U : Subfunctor (limit D)) (hU : IsOpenSubspace B S hS U)
    (hUqc : IsQuasiCompactSpace B S hS U.toFunctor) :
    ∃ (i : I) (V : Subfunctor (D.obj i)), IsOpenSubspace B S hS V ∧
      IsQuasiCompactSpace B S hS V.toFunctor ∧ V.preimage (limit.π D i) = U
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
-- AlgebraicGeometry.Space.IsOpenSubspace
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsOpenSubspace {F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (G : Subfunctor F) : Prop :=
  IsAlgebraicSpace B S hS G.toFunctor ∧ IsOpenImmersion B S hS G.ι
```

```lean
-- AlgebraicGeometry.Space.IsQuasiCompactSpace
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (P : MorphismProperty Scheme.{u})
    {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u}
abbrev IsQuasiCompactSpace (F : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u) : Prop :=
  ∃ (U : BigFppfOver B S hS) (f : yoneda.obj U ⟶ F),
    CompactSpace ((BigFppfOver.toScheme B S hS).obj U) ∧
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Surjective.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf f ∧
    IsEtale B S hS f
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
-- AlgebraicGeometry.Space.IsEtale
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsEtale {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (f : F ⟶ G) : Prop :=
  ∀ (U : BigFppfOver B S hS) (φ : yoneda.obj U ⟶ F),
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf φ →
    (MorphismProperty.inverseImage
      (@AlgebraicGeometry.Etale.{u} : MorphismProperty Scheme.{u})
      (BigFppfOver.toScheme B S hS)).presheaf (φ ≫ f)
```

```lean
-- AlgebraicGeometry.Space.IsOpenImmersion
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsOpenImmersion {F G : (BigFppfOver B S hS)ᵒᵖ ⥤ Type u} (f : F ⟶ G) : Prop :=
  (MorphismProperty.presheaf (MorphismProperty.inverseImage
    (@AlgebraicGeometry.IsOpenImmersion.{u} : MorphismProperty Scheme.{u})
    (BigFppfOver.toScheme B S hS))) f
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

12 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
