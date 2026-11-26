# Packet W30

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

## Stacks Project statement (tag 0EY1)

```tex
\begin{lemma}
\label{lemma-descend-finite-presentation-variant}
For a scheme $T$ denote $\mathcal{C}_T$ the full subcategory of
schemes $W$ over $T$ such that $W$ is quasi-compact and quasi-separated
and such that the structure morphism $W \to T$ is
locally of finite presentation.
Let $S = \lim S_i$ be a directed limit of schemes with affine
transition morphisms. Then there is an equivalence
of categories
$$
\colim \mathcal{C}_{S_i} \longrightarrow \mathcal{C}_S
$$
given by the base change functors.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0EY1 (3)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry
namespace LimitDescent
universe v uI u
open CategoryTheory CategoryTheory.Limits CategoryTheory.InitiallySmall TopologicalSpace
variable {I : Type u} [Category.{u} I] (D : I ⥤ Scheme.{u}) (c : Cone D)
```

```lean
@[stacks 0EY1 "essential surjectivity, arbitrary stages"]
public theorem exists_model_of_locallyOfFinitePresentation
    {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
    (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {i j : Iᵒᵖ} (a : i ⟶ j), IsAffineHom (D.map a)]
    (c : Cone D) (hc : IsLimit c) (X : Over c.pt)
    (hXqc : CompactSpace X.left) (hXqs : QuasiSeparatedSpace X.left)
    (hX : LocallyOfFinitePresentation X.hom) :
    ∃ (i : I) (Xᵢ : Over (D.obj (.op i))),
      CompactSpace Xᵢ.left ∧ QuasiSeparatedSpace Xᵢ.left ∧
        LocallyOfFinitePresentation Xᵢ.hom ∧
        Nonempty (X ≅ (Over.pullback (c.π.app (.op i))).obj Xᵢ)
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry.LimitDescent
universe v u
open CategoryTheory CategoryTheory.Limits Opposite
attribute [local simp] CategoryTheory.Limits.pullback.lift_fst
  CategoryTheory.Limits.pullback.lift_snd CategoryTheory.Limits.pullback.lift_fst_assoc
  CategoryTheory.Limits.pullback.lift_snd_assoc
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
  (c : Cone D) (hc : IsLimit c)
```

```lean
@[stacks 0EY1]
public theorem isEquivalence_baseChangeComparison :
    (baseChangeComparison D c hc).IsEquivalence
```

### Declaration 3

In scope:

```lean
namespace AlgebraicGeometry.LimitDescent
universe v u
open CategoryTheory CategoryTheory.Limits Opposite
attribute [local simp] CategoryTheory.Limits.pullback.lift_fst
  CategoryTheory.Limits.pullback.lift_snd CategoryTheory.Limits.pullback.lift_fst_assoc
  CategoryTheory.Limits.pullback.lift_snd_assoc
attribute [local instance] finallySmall_of_essentiallySmall
```

```lean
@[stacks 0EY1]
public theorem isEquivalence_baseChangeComparison_of_directedSet
    {I : Type u} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)]
    (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
    (c : Cone D) (hc : IsLimit c) :
    (baseChangeComparison D c hc).IsEquivalence
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.LimitDescent.baseChangeComparison
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
  (c : Cone D) (hc : IsLimit c)
noncomputable def baseChangeComparison :
    (colimit (stageDiagram D) : Cat.{max v (u + 1), max v (u + 1)}) ⥤ CatQcqsLfp c.pt :=
  (colimit.desc (stageDiagram D) (limitCocone D c hc)).toFunctor ⋙ AsSmall.down
```

```lean
-- AlgebraicGeometry.LimitDescent.CatQcqsLfp
-- in scope where it is defined:
universe v u
abbrev CatQcqsLfp (T : Scheme.{u}) := (IsQcqsLfp T).FullSubcategory
```

```lean
-- AlgebraicGeometry.LimitDescent.limitCocone
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
  (c : Cone D) (hc : IsLimit c)
noncomputable def limitCocone : Cocone (stageDiagram D) where
  pt := Cat.of (AsSmall.{max v (u + 1)} (CatQcqsLfp c.pt))
  ι :=
    { app := fun j => (toLimit D c hc j ⋙ AsSmall.up).toCatHom
      naturality := fun j j' h => Cat.ext (by
        change Stage.up D (leOfHom h) ⋙ toLimit D c hc j' ⋙ AsSmall.up =
          (toLimit D c hc j ⋙ AsSmall.up) ⋙ 𝟭 _
        rw [Functor.comp_id, ← Functor.assoc, toLimit_up D c hc (leOfHom h)]) }
```

```lean
-- AlgebraicGeometry.LimitDescent.stageDiagram
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
noncomputable def stageDiagram : I ⥤ Cat.{max v (u + 1), max v (u + 1)} where
  obj j := Cat.of (Stage D j)
  map h := (Stage.up D (leOfHom h)).toCatHom
  map_id j := Cat.ext (Stage.up_refl D j)
  map_comp h h' := Cat.ext (Stage.up_trans D (leOfHom h) (leOfHom h'))
```

```lean
-- AlgebraicGeometry.LimitDescent.IsQcqsLfp
-- in scope where it is defined:
universe v u
def IsQcqsLfp (T : Scheme.{u}) : ObjectProperty (Over T) := fun X =>
  CompactSpace X.left ∧ QuasiSeparatedSpace X.left ∧ LocallyOfFinitePresentation X.hom
```

```lean
-- AlgebraicGeometry.LimitDescent.Stage
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
structure Stage (j : I) where
  
  src : I
  
  le : src ≤ j
  
  obj : Over (D.obj (op src))
  
  property : IsQcqsLfp (D.obj (op src)) obj
```

```lean
-- AlgebraicGeometry.LimitDescent.Stage.up
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
noncomputable def Stage.up {j j' : I} (hjj' : j ≤ j') : Stage D j ⥤ Stage D j' where
  obj o := ⟨o.src, o.le.trans hjj', o.obj, o.property⟩
  map {o o'} f := Stage.homMk D (conjIter (stageMap D o.le) (stageMap D o'.le)
    (stageMap D hjj') (stageMap D (o.le.trans hjj')) (stageMap D (o'.le.trans hjj'))
    (stageMap_comp D o.le hjj').symm (stageMap_comp D o'.le hjj').symm f.down)
  map_id _ := Stage.hom_ext D (conjIter_id _ _ _ _ _)
  map_comp _ _ := Stage.hom_ext D (conjIter_comp _ _ _ _ _ _ _ _ _ _ _ _)
```

```lean
-- AlgebraicGeometry.LimitDescent.toLimit
-- in scope where it is defined:
universe v u
variable {I : Type v} [Preorder I] [Nonempty I] [IsDirected I (· ≤ ·)] [FinallySmall.{u} I]
  (D : Iᵒᵖ ⥤ Scheme.{u}) [∀ {a b : Iᵒᵖ} (t : a ⟶ b), IsAffineHom (D.map t)]
  (c : Cone D) (hc : IsLimit c)
noncomputable def toLimit (j : I) : Stage D j ⥤ CatQcqsLfp c.pt where
  obj o := ⟨(Over.pullback (c.π.app (op o.src))).obj o.obj,
    isQcqsLfp_pullback_π D c hc o.src o.property⟩
  map {o o'} f := ObjectProperty.homMk (conjIter (stageMap D o.le) (stageMap D o'.le)
    (c.π.app (op j)) (c.π.app (op o.src)) (c.π.app (op o'.src))
    (c.w (homOfLE o.le).op) (c.w (homOfLE o'.le).op) f.down)
  map_id _ := ObjectProperty.hom_ext _ (conjIter_id _ _ _ _ _)
  map_comp _ _ := ObjectProperty.hom_ext _ (conjIter_comp _ _ _ _ _ _ _ _ _ _ _ _)
```

Any identifier not defined above is Mathlib's or Lean's.
