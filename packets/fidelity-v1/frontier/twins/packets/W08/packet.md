# Packet W08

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

## Stacks Project statement (tag 05VB)

```tex
\begin{lemma}
\label{lemma-stalk-flat}
Let $(\mathcal{C}, \mathcal{O})$ be a ringed site.
Let $p$ be a point of $\mathcal{C}$.
If $\mathcal{F}$ is a flat $\mathcal{O}$-module, then
$\mathcal{F}_p$ is a flat $\mathcal{O}_p$-module.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 05VB (2)

### Declaration 1

In scope:

```lean
namespace Stacks
namespace SheafOfModules
open CategoryTheory CategoryTheory.Limits Opposite
universe w v u
variable {C : Type u} [Category.{v} C] [LocallySmall.{max v w} C]
  {J : GrothendieckTopology C}
  [J.HasSheafCompose (forget₂ CommRingCat.{max v w} RingCat.{max v w})]
  [J.WEqualsLocallyBijective AddCommGrpCat.{max v w}]
  [HasSheafify J AddCommGrpCat.{max v w}]
```

```lean
@[stacks 05VB]
theorem isFlatModuleStalk_of_isFlat (Φ : J.Point.{max v w})
    (O : Sheaf J CommRingCat.{max v w})
    (F : _root_.SheafOfModules.{max v w} (commRingSheafToRingSheaf O)) (hF : IsFlat F) :
    IsFlatModuleStalk Φ O F
```

### Declaration 2

In scope:

```lean
namespace Stacks
open CategoryTheory CategoryTheory.Limits Opposite
universe w' v' u' v u w
variable {C : Type u} [Category.{v} C] {J : GrothendieckTopology C}
  [LocallySmall.{max v w} C]
  [J.HasSheafCompose (forget₂ CommRingCat.{max v w} RingCat.{max v w})]
  [J.WEqualsLocallyBijective AddCommGrpCat.{max v w}]
  [HasWeakSheafify J AddCommGrpCat.{max v w}]
  {O : Sheaf J CommRingCat.{max v w}}
```

```lean
@[stacks 05VB]
theorem isFlatModuleStalk_of_isFlat
    (F : _root_.SheafOfModules.{max v w} (commRingSheafToRingSheaf O))
    (hF : SheafOfModules.IsFlat F) (Φ : J.Point.{max v w}) :
    IsFlatModuleStalk Φ O F
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.SheafOfModules.IsFlat
-- in scope where it is defined:
universe v u w z z₁
variable {C : Type u} [Category.{v} C]
variable {J : GrothendieckTopology C}
  [J.HasSheafCompose (forget₂ CommRingCat.{w} RingCat.{w})]
  [J.WEqualsLocallyBijective AddCommGrpCat.{w}]
  [HasWeakSheafify J AddCommGrpCat.{w}]
abbrev IsFlat {O : Sheaf J CommRingCat.{w}}
    [J.WEqualsLocallyBijective AddCommGrpCat.{z}]
    [HasWeakSheafify J AddCommGrpCat.{z}]
    (F : _root_.SheafOfModules.{z} (Stacks.SheafOfModules.Tensor.ringSheaf O)) : Prop :=
  exactFunctor _ _ ((Stacks.SheafOfModules.Tensor.sheafTensor.{u, v, w, z, z} O).flip.obj F)
```

```lean
-- Stacks.IsFlat
-- in scope where it is defined:
universe v u w z z₁ t
variable {C : Type u} [Category.{v} C]
variable {O : Cᵒᵖ ⥤ CommRingCat.{w}}
abbrev IsFlat (F : PresheafOfModules.{z} (ringPresheaf O)) : Prop :=
  exactFunctor (PresheafOfModules.{z} (ringPresheaf O)) _ (tensorRight F)
```

```lean
-- Stacks.IsFlatModuleStalk
-- in scope where it is defined:
universe w v u
variable {C : Type u} [Category.{v} C] [LocallySmall.{w} C]
  {J : GrothendieckTopology C}
variable (Φ : J.Point.{w})
variable (O : Sheaf J CommRingCat.{w})
  [J.HasSheafCompose (forget₂ CommRingCat.{w} RingCat.{w})]
noncomputable abbrev IsFlatModuleStalk
    (F : SheafOfModules.{w} (commRingSheafToRingSheaf O)) : Prop :=
  letI : Module ((Φ.presheafFiber (A := CommRingCat.{w})).obj O.obj) (moduleStalk Φ O F) :=
    (moduleStalk Φ O F).isModule
  Module.Flat ((Φ.presheafFiber (A := CommRingCat.{w})).obj O.obj) (moduleStalk Φ O F)
```

```lean
-- Stacks.SheafOfModules.IsFlat
-- in scope where it is defined:
universe v u w z z₁ t
variable {C : Type u} [Category.{v} C]
variable {O : Cᵒᵖ ⥤ CommRingCat.{w}}
variable {J : GrothendieckTopology C}
  [J.HasSheafCompose (forget₂ CommRingCat.{w} RingCat.{w})]
abbrev IsFlat {O : Sheaf J CommRingCat.{w}}
    [J.WEqualsLocallyBijective AddCommGrpCat.{z}]
    [HasWeakSheafify J AddCommGrpCat.{z}]
    (F : _root_.SheafOfModules.{z} (Stacks.SheafOfModules.Tensor.ringSheaf O)) : Prop :=
  exactFunctor _ _ ((Stacks.SheafOfModules.Tensor.sheafTensor.{u, v, w, z, z} O).flip.obj F)
```

```lean
-- Stacks.commRingSheafToRingSheaf
-- in scope where it is defined:
universe v u w z z₁ t
variable {C : Type u} [Category.{v} C]
variable {O : Cᵒᵖ ⥤ CommRingCat.{w}}
variable {J : GrothendieckTopology C}
  [J.HasSheafCompose (forget₂ CommRingCat.{w} RingCat.{w})]
abbrev commRingSheafToRingSheaf (O : Sheaf J CommRingCat.{w}) : Sheaf J RingCat.{w} :=
  (sheafCompose J (forget₂ CommRingCat RingCat)).obj O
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
-- Stacks.SheafOfModules.Tensor.sheafTensor
-- in scope where it is defined:
universe v u w z z₁ z₂
universe siteUniverse morphismUniverse coefficientUniverse leftUniverse rightUniverse
variable {C : Type siteUniverse} [Category.{morphismUniverse} C] {J : GrothendieckTopology C}
  (R : Sheaf J CommRingCat.{coefficientUniverse})
variable [J.WEqualsLocallyBijective AddCommGrpCat.{max leftUniverse rightUniverse}]
  [HasWeakSheafify J AddCommGrpCat.{max leftUniverse rightUniverse}]
noncomputable def sheafTensor :
    SheafOfModules.{leftUniverse} (ringSheaf R) ⥤ SheafOfModules.{rightUniverse} (ringSheaf R) ⥤
      SheafOfModules.{max leftUniverse rightUniverse} (ringSheaf R) :=
  SheafOfModules.forget.{leftUniverse} (ringSheaf R) ⋙
    PresheafOfModules.tensorBifunctor.{morphismUniverse, siteUniverse, coefficientUniverse,
      leftUniverse, rightUniverse} R.obj ⋙
    (Functor.whiskeringLeft
      (SheafOfModules.{rightUniverse} (ringSheaf R))
      (PresheafOfModules.{rightUniverse} (ringSheaf R).obj)
      (PresheafOfModules.{max leftUniverse rightUniverse} (ringSheaf R).obj)).obj
        (SheafOfModules.forget.{rightUniverse} (ringSheaf R)) ⋙
    (Functor.whiskeringRight
      (SheafOfModules.{rightUniverse} (ringSheaf R))
      (PresheafOfModules.{max leftUniverse rightUniverse} (ringSheaf R).obj)
      (SheafOfModules.{max leftUniverse rightUniverse} (ringSheaf R))).obj
        (sheafification R)
```

```lean
-- Stacks.moduleStalk
-- in scope where it is defined:
universe w v u
variable {C : Type u} [Category.{v} C] [LocallySmall.{w} C]
  {J : GrothendieckTopology C}
variable (Φ : J.Point.{w})
variable (O : Sheaf J CommRingCat.{w})
  [J.HasSheafCompose (forget₂ CommRingCat.{w} RingCat.{w})]
noncomputable abbrev moduleStalk (F : SheafOfModules.{w} (commRingSheafToRingSheaf O)) :
    ModuleCat.{w} ((Φ.presheafFiber (A := CommRingCat.{w})).obj O.obj) :=
  (sheafModuleFiberOfCommRing Φ O).obj F
```

```lean
-- Stacks.ringPresheaf
-- in scope where it is defined:
universe v u w
variable {C : Type u} [Category.{v} C]
abbrev ringPresheaf (O : Cᵒᵖ ⥤ CommRingCat.{w}) : Cᵒᵖ ⥤ RingCat.{w} :=
  O ⋙ forget₂ CommRingCat RingCat
```

```lean
-- Stacks.tensorRight
-- in scope where it is defined:
universe v u w z z₁ t
variable {C : Type u} [Category.{v} C]
variable {O : Cᵒᵖ ⥤ CommRingCat.{w}}
noncomputable def tensorRight (F : PresheafOfModules.{z} (ringPresheaf O)) :
    PresheafOfModules.{z₁} (ringPresheaf O) ⥤
      PresheafOfModules.{max z₁ z} (ringPresheaf O) where
  obj G := tensorObj G F
  map {G H} φ :=
    { app := fun X ↦ ModuleCat.ofHom (TensorProduct.map (φ.app X).hom LinearMap.id)
      naturality := by
        intro X Y f
        apply ModuleCat.hom_ext
        apply TensorProduct.ext
        ext x y
        change ((tensorMap G F f ≫
          (ModuleCat.restrictScalars ((ringPresheaf O).map f).hom).map
            (ModuleCat.ofHom (TensorProduct.map (φ.app Y).hom LinearMap.id)))
              (x ⊗ₜ[(ringPresheaf O).obj X] y)) =
          ((ModuleCat.ofHom (TensorProduct.map (φ.app X).hom LinearMap.id) ≫
            tensorMap H F f) (x ⊗ₜ[(ringPresheaf O).obj X] y))
        change φ.app Y (G.map f x) ⊗ₜ[(ringPresheaf O).obj Y] F.map f y =
          H.map f (φ.app X x) ⊗ₜ[(ringPresheaf O).obj Y] F.map f y
        exact congrArg₂ (fun a b ↦ a ⊗ₜ[(ringPresheaf O).obj Y] b)
          (PresheafOfModules.naturality_apply φ f x) rfl }
  map_id G := by
    apply PresheafOfModules.hom_ext
    intro X
    apply ModuleCat.hom_ext
    apply TensorProduct.ext
    ext x y
    rfl
  map_comp φ ψ := by
    apply PresheafOfModules.hom_ext
    intro X
    apply ModuleCat.hom_ext
    apply TensorProduct.ext
    ext x y
    rfl
```

```lean
-- PresheafOfModules.tensorBifunctor
-- in scope where it is defined:
universe v u w z z₁ z₂
variable {C : Type u} [Category.{v} C]
variable {O : Cᵒᵖ ⥤ CommRingCat.{w}}
  {F F' : PresheafOfModules.{z} (O ⋙ forget₂ CommRingCat RingCat)}
  {G G' : PresheafOfModules.{z₁} (O ⋙ forget₂ CommRingCat RingCat)}
noncomputable def tensorBifunctor :
    PresheafOfModules.{z} (O ⋙ forget₂ CommRingCat RingCat) ⥤
      PresheafOfModules.{z₁} (O ⋙ forget₂ CommRingCat RingCat) ⥤
        PresheafOfModules.{max z z₁} (O ⋙ forget₂ CommRingCat RingCat) where
  obj left :=
    { obj := fun right ↦ tensorObj left right
      map := fun rightHom ↦ tensorHom (𝟙 left) rightHom
      map_id := fun right ↦ tensorHom_id left right
      map_comp := fun rightHom rightHom' ↦ by
        rw [tensorHom_comp, Category.id_comp] }
  map leftHom :=
    { app := fun right ↦ tensorHom leftHom (𝟙 right)
      naturality := fun right right' rightHom ↦ by
        simp only [tensorHom_comp, Category.id_comp, Category.comp_id] }
  map_id left := NatTrans.ext (funext fun right ↦ tensorHom_id left right)
  map_comp leftHom leftHom' := NatTrans.ext (funext fun right ↦ by
    dsimp
    rw [tensorHom_comp, Category.id_comp])
```

```lean
-- Stacks.sheafModuleFiberOfCommRing
-- in scope where it is defined:
universe w v u
variable {C : Type u} [Category.{v} C] [LocallySmall.{w} C]
  {J : GrothendieckTopology C}
variable (Φ : J.Point.{w})
variable (O : Sheaf J CommRingCat.{w})
  [J.HasSheafCompose (forget₂ CommRingCat.{w} RingCat.{w})]
noncomputable def sheafModuleFiberOfCommRing :
    SheafOfModules.{w} (commRingSheafToRingSheaf O) ⥤
      ModuleCat.{w} ((Φ.presheafFiber (A := CommRingCat.{w})).obj O.obj) :=
  sheafModuleFiber Φ (commRingSheafToRingSheaf O) ⋙
    ModuleCat.restrictScalars.{w} (commRingSheafFiberIso Φ O).inv.hom
```

```lean
-- Stacks.tensorMap
-- in scope where it is defined:
universe v u w z z₁ t
variable {C : Type u} [Category.{v} C]
variable {O : Cᵒᵖ ⥤ CommRingCat.{w}}
noncomputable def tensorMap
    (G : PresheafOfModules.{z₁} (ringPresheaf O))
    (F : PresheafOfModules.{z} (ringPresheaf O))
    {X Y : Cᵒᵖ} (f : X ⟶ Y) :
    ModuleCat.of ((ringPresheaf O).obj X) (G.obj X ⊗[(ringPresheaf O).obj X] F.obj X) ⟶
      (ModuleCat.restrictScalars ((ringPresheaf O).map f).hom).obj
        (ModuleCat.of ((ringPresheaf O).obj Y) (G.obj Y ⊗[(ringPresheaf O).obj Y] F.obj Y)) := by
  let T := (ModuleCat.restrictScalars ((ringPresheaf O).map f).hom).obj
    (ModuleCat.of ((ringPresheaf O).obj Y) (G.obj Y ⊗[(ringPresheaf O).obj Y] F.obj Y))
  letI : Module ((ringPresheaf O).obj X) T := T.isModule
  let l : (G.obj X ⊗[(ringPresheaf O).obj X] F.obj X) →ₗ[(ringPresheaf O).obj X] T :=
    { toFun := TensorProduct.map (G.restrictₛₗ f) (F.restrictₛₗ f)
      map_add' := map_add _
      map_smul' := by
        intro r x
        exact (TensorProduct.map (G.restrictₛₗ f) (F.restrictₛₗ f)).map_smulₛₗ r x }
  exact ConcreteCategory.ofHom l
```

```lean
-- Stacks.tensorObj
-- in scope where it is defined:
universe v u w z z₁ t
variable {C : Type u} [Category.{v} C]
variable {O : Cᵒᵖ ⥤ CommRingCat.{w}}
noncomputable def tensorObj
    (G : PresheafOfModules.{z₁} (ringPresheaf O))
    (F : PresheafOfModules.{z} (ringPresheaf O)) :
    PresheafOfModules.{max z₁ z} (ringPresheaf O) where
  obj X := ModuleCat.of ((ringPresheaf O).obj X) (G.obj X ⊗[(ringPresheaf O).obj X] F.obj X)
  map f := ModuleCat.tensorRestrictMap ((ringPresheaf O).map f).hom
    (G.restrictₛₗ f) (F.restrictₛₗ f)
  map_id X := by
    apply ModuleCat.hom_ext
    apply TensorProduct.ext
    ext x y
    change tensorMap G F (𝟙 X) (x ⊗ₜ[(ringPresheaf O).obj X] y) = _
    rw [tensorMap_tmul]
    simp
    rfl
  map_comp f g := by
    apply ModuleCat.hom_ext
    apply TensorProduct.ext
    ext x y
    change tensorMap G F (f ≫ g) (x ⊗ₜ[(ringPresheaf O).obj _] y) = _
    rw [tensorMap_tmul, G.map_comp_apply, F.map_comp_apply]
    change (G.map g (G.map f x) ⊗ₜ[(ringPresheaf O).obj _] F.map g (F.map f y)) =
      (G.map g (G.map f x) ⊗ₜ[(ringPresheaf O).obj _] F.map g (F.map f y))
    rfl
```

Any identifier not defined above is Mathlib's or Lean's.
