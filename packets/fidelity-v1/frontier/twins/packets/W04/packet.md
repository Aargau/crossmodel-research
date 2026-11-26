# Packet W04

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

## Stacks Project statement (tag 023M)

```tex
\begin{lemma}
\label{lemma-ff-exact}
Suppose that $R \to A$ is faithfully flat, see
Algebra, Definition \ref{algebra-definition-flat}.
Then for any $R$-module $M$ the extended cochain complex
(\ref{equation-extended-complex}) is exact.
\end{lemma}
```

### Statements it refers to

`algebra-definition-flat`:

```tex
\begin{definition}
\label{definition-flat}
Let $R$ be a ring.
\begin{enumerate}
\item An $R$-module $M$ is called {\it flat} if whenever
$N_1 \to N_2 \to N_3$ is an exact sequence of $R$-modules
the sequence $M \otimes_R N_1 \to M \otimes_R N_2 \to M \otimes_R N_3$
is exact as well.
\item An $R$-module $M$ is called {\it faithfully flat} if the
complex of $R$-modules
$N_1 \to N_2 \to N_3$ is exact if and only if
the sequence $M \otimes_R N_1 \to M \otimes_R N_2 \to M \otimes_R N_3$
is exact.
\item A ring map $R \to S$ is called {\it flat} if
$S$ is flat as an $R$-module.
\item A ring map $R \to S$ is called {\it faithfully flat} if
$S$ is faithfully flat as an $R$-module.
\end{enumerate}
\end{definition}
```

Referred to but not shown: `descent-equation-extended-complex`.

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 023M (3)

### Declaration 1

In scope:

```lean
namespace Stacks.Descent
open CategoryTheory CategoryTheory.Limits CategoryTheory.Arrow AlgebraicTopology
open scoped TensorProduct
universe u v w
variable (R : Type u) (A : Type v) (M : Type w) [CommRing R] [CommRing A] [Algebra R A]
  [AddCommGroup M] [Module R M]
attribute [local instance] ULift.algebra'
```

```lean
@[stacks 023M]
theorem amitsurExtendedCochainComplex_acyclic_of_faithfullyFlat [Module.FaithfullyFlat R A] :
    (amitsurExtendedCochainComplex R A M).Acyclic
```

### Declaration 2

In scope:

```lean
namespace AlgebraicTopology
open CategoryTheory
open scoped TensorProduct
universe u v w z u₁ u₂ v₁ v₂
```

```lean
@[stacks 023M]
theorem amitsurExtendedCochainComplex_acyclic_of_faithfullyFlat
    (R : Type u) (A : Type v) (M : Type w) [CommRing R] [CommRing A] [Algebra R A]
    [AddCommGroup M] [Module R M] [Module.FaithfullyFlat R A] :
    (amitsurExtendedCochainComplex R A M).Acyclic
```

### Declaration 3

In scope:

```lean
namespace ModuleCat
universe u w v
variable (R A : Type u) [CommRing R] [CommRing A] [Algebra R A]
open CategoryTheory TensorProduct
open scoped ChangeOfRings
```

```lean
@[stacks 023M "degrees −1 and 0"]
noncomputable def baseExtensionUnitEquiv
    (h : Algebra.UniversallyInjective R A) (M : ModuleCat.{max u w} R) :
    M ≃ₗ[R] invariantSubmodule R A
      ((baseExtension.{u, u, w} R A).functor.obj M) :=
  LinearEquiv.ofBijective (baseExtensionUnitMap R A M)
    (baseExtensionUnitMap_bijective R A h M)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- Algebra.UniversallyInjective
-- in scope where it is defined:
universe u v
def Algebra.UniversallyInjective (R : Type u) [CommRing R] (S : Type u) [CommRing S]
    [Algebra R S] : Prop :=
  _root_.UniversallyInjective (Algebra.linearMap R S)
```

```lean
-- ModuleCat.baseExtension
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def baseExtension : BaseExtension.{u, v, w} R A where
  functor := canonicalFunctor R A
  comparison := extensionComparison R A
  transition_tmul M a b m := rfl
  naturality g := by
    dsimp only [canonicalFunctor, canonicalDatum, canonicalMap, extensionComparison]
    apply ModuleCat.hom_ext
    ext m
    induction m using TensorProduct.inductionOn with
    | add x y hx hy => simp_all
    | tmul a m => rfl
```

```lean
-- ModuleCat.baseExtensionUnitMap
-- in scope where it is defined:
universe u w v
variable (R A : Type u) [CommRing R] [CommRing A] [Algebra R A]
noncomputable def baseExtensionUnitMap (M : ModuleCat.{max u w} R) :
    M →ₗ[R] invariantSubmodule R A
      ((baseExtension.{u, u, w} R A).functor.obj M) := by
  let D := (baseExtension.{u, u, w} R A).functor.obj M
  let g : M →ₗ[R] restrictModule R A D.module :=
    (restrictionEquiv R A M).symm.toLinearMap.comp
      (TensorProduct.mk R A M (1 : A))
  exact LinearMap.codRestrict (invariantSubmodule R A D) g fun m => by
    have ht := (baseExtension.{u, u, w} R A).transition_tmul
      M (1 : A) (1 : A) m
    change D.transition
      (((baseExtension.{u, u, w} R A).comparison M).inv
        ((1 : A) ⊗ₜ[R, algebraMap R A] m) ⊗ₜ[R] (1 : A)) =
      (1 : A) ⊗ₜ[R] (show restrictModule R A D.module from
        ((baseExtension.{u, u, w} R A).comparison M).inv
          ((1 : A) ⊗ₜ[R, algebraMap R A] m)) at ht
    have hi : ((baseExtension.{u, u, w} R A).comparison M).inv
        ((1 : A) ⊗ₜ[R, algebraMap R A] m) =
      (show D.module from (1 : A) ⊗ₜ[R] m) := by
      change (TensorProduct.congr (algebraRestrictionEquiv R A)
        (LinearEquiv.refl R M)).symm ((1 : A) ⊗ₜ[R] m) = (1 : A) ⊗ₜ[R] m
      rfl
    rw [hi] at ht
    have hg : g m = (show restrictModule R A D.module from
        (1 : A) ⊗ₜ[R] m) := by
      rfl
    change D.transitionRestrictScalars R A
      ((g m) ⊗ₜ[R] (1 : A)) = (1 : A) ⊗ₜ[R] (g m)
    rw [hg]
    simpa [DescentData.transitionRestrictScalars] using ht
```

```lean
-- ModuleCat.invariantSubmodule
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def invariantSubmodule (D : DescentData.{u, v, w} R A) :
    Submodule R (restrictModule R A D.module) where
  carrier := {m | D.transitionRestrictScalars R A (m ⊗ₜ[R] (1 : A)) =
    (1 : A) ⊗ₜ[R] m}
  zero_mem' := by simp
  add_mem' {x y} hx hy := by
    simp only [Set.mem_ofPred_eq] at hx hy ⊢
    rw [add_tmul, map_add, tmul_add, hx, hy]
  smul_mem' r x hx := by
    simp only [Set.mem_ofPred_eq] at hx ⊢
    rw [← smul_tmul', map_smul, hx, tmul_smul]
```

```lean
-- AlgebraicTopology.amitsurExtendedCochainComplex  (possible match)
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) (M : Type w) [CommRing R] [CommRing A] [Algebra R A]
  [AddCommGroup M] [Module R M]
noncomputable def amitsurExtendedCochainComplex :
    CochainComplex (ModuleCat.{max u v w} R) ℕ :=
  extendedAlternatingCofaceMapComplex (amitsurAugmentation R A M)
    (ModuleCat.of R (ULift.{max u v} M))
    ((ModuleCat.restrictScalars (algebraMap R (ULift.{v} R))).map
      (ModuleCat.ofHom ((ULift.moduleEquiv : ULift.{max u v} M ≃ₗ[ULift.{v} R] M).trans
        (TensorProduct.lid (ULift.{v} R) M).symm).toLinearMap))
```

```lean
-- AlgebraicTopology.amitsurAugmentation
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) (M : Type w) [CommRing R] [CommRing A] [Algebra R A]
  [AddCommGroup M] [Module R M]
noncomputable def amitsurAugmentation :
    CosimplicialObject.Augmented (ModuleCat.{max u v w} R) :=
  (CosimplicialObject.Augmented.whiskeringObj _ _
    (tensorModuleFunctor (ULift.{v} R) M ⋙
      ModuleCat.restrictScalars (algebraMap R (ULift.{v} R)))).obj
    (algebraMapArrow R A).augmentedCechConerve
```

```lean
-- AlgebraicTopology.extendedAlternatingCofaceMapComplex
-- in scope where it is defined:
universe u v w
def extendedAlternatingCofaceMapComplex {C : Type u} [Category.{v} C] [Preadditive C]
    (X : CosimplicialObject.Augmented C) (Y : C) (e : Y ⟶ X.left) :
    CochainComplex C ℕ :=
  CochainComplex.augment ((alternatingCofaceMapComplex C).obj X.right)
    (e ≫ X.hom.app (.mk 0)) (by
      calc
        (e ≫ X.hom.app (.mk 0)) ≫ _ =
            e ≫ (X.hom.app (.mk 0) ≫ _) := Category.assoc _ _ _
        _ = e ≫ 0 := congrArg (e ≫ ·) (augmentation_condition X)
        _ = 0 := comp_zero)
```

```lean
-- ModuleCat.BaseExtension
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
structure BaseExtension where
  
  functor : ModuleCat.{max v w} R ⥤ DescentData.{u, v, max v w} R A
  
  comparison (M : ModuleCat.{max v w} R) :
    (functor.obj M).module ≅
      (ModuleCat.extendScalars.{u, v, max v w} (algebraMap R A)).obj M
  
  transition_tmul (M : ModuleCat.{max v w} R) (a b : A) (m : M) :
    (functor.obj M).transition
        ((comparison M).inv (a ⊗ₜ[R, algebraMap R A] m) ⊗ₜ[R] b) =
      a ⊗ₜ[R]
        (show restrictModule R A (functor.obj M).module from
          (comparison M).inv (b ⊗ₜ[R, algebraMap R A] m))
  
  naturality {M N : ModuleCat.{max v w} R} (g : M ⟶ N) :
    (functor.map g).hom ≫ (comparison N).hom =
      (comparison M).hom ≫
        (ModuleCat.extendScalars.{u, v, max v w} (algebraMap R A)).map g
```

```lean
-- ModuleCat.DescentData
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
structure DescentData where
  
  module : ModuleCat.{w} A
  
  transition : (restrictModule R A module ⊗[R] A) ≃ₗ[A ⊗[R] A]
    (A ⊗[R] restrictModule R A module)
  
  cocycle : (transition12 R A module transition).comp (transition01 R A module transition) =
    transition02 R A module transition
```

```lean
-- ModuleCat.DescentData.transitionRestrictScalars
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def transitionRestrictScalars (D : DescentData.{u, v, w} R A) :
    (restrictModule R A D.module ⊗[R] A) ≃ₗ[R]
      (A ⊗[R] restrictModule R A D.module) :=
  D.transition.restrictScalars R
```

```lean
-- ModuleCat.algebraRestrictionEquiv
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def algebraRestrictionEquiv :
    A ≃ₗ[R] (ModuleCat.restrictScalars (algebraMap R A)).obj (ModuleCat.of A A) where
  toFun x := x
  invFun x := x
  left_inv _ := rfl
  right_inv _ := rfl
  map_add' _ _ := rfl
  map_smul' r x := (IsScalarTower.algebraMap_smul A r x).symm
```

```lean
-- ModuleCat.canonicalDatum
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
abbrev canonicalDatum (M : ModuleCat.{max v w} R) :
    DescentData.{u, v, max v w} R A where
  module := ModuleCat.of A (A ⊗[R] M)
  transition := canonicalTransition R A M
  cocycle := by
    apply LinearMap.ext
    intro z
    induction z using TensorProduct.inductionOn with
    | add u v hu hv => rw [map_add, map_add, hu, hv]
    | tmul x c =>
      induction x using TensorProduct.inductionOn with
      | add u v hu hv => rw [add_tmul, map_add, map_add, hu, hv]
      | tmul y b =>
        obtain ⟨y, rfl⟩ := (restrictionEquiv R A M).symm.surjective y
        induction y using TensorProduct.inductionOn with
        | add u v hu hv =>
          rw [map_add (restrictionEquiv R A M).symm, add_tmul, add_tmul,
            map_add, map_add, hu, hv]
        | tmul a m => rfl
```

```lean
-- ModuleCat.canonicalFunctor
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def canonicalFunctor :
    CategoryTheory.Functor (ModuleCat.{max v w} R)
      (DescentData.{u, v, max v w} R A) where
  obj := canonicalDatum R A
  map := canonicalMap R A
  map_id M := by
    apply DescentData.Hom.ext
    dsimp only [canonicalMap, canonicalDatum]
    apply ModuleCat.hom_ext
    change LinearMap.baseChange A (𝟙 M : M ⟶ M).hom = LinearMap.id
    ext x
    rfl
  map_comp g h := by
    apply DescentData.Hom.ext
    dsimp only [canonicalMap, canonicalDatum]
    apply ModuleCat.hom_ext
    change LinearMap.baseChange A (g ≫ h).hom =
      (LinearMap.baseChange A h.hom).comp (LinearMap.baseChange A g.hom)
    ext x
    rfl
```

```lean
-- ModuleCat.canonicalMap
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def canonicalMap {M N : ModuleCat.{max v w} R} (g : M ⟶ N) :
    canonicalDatum R A M ⟶ canonicalDatum R A N where
  hom := ModuleCat.ofHom (LinearMap.baseChange A g.hom)
  comm := by
    apply LinearMap.ext
    intro z
    induction z using TensorProduct.inductionOn with
    | add u v hu hv => rw [map_add, map_add, hu, hv]
    | tmul x b =>
      obtain ⟨x, rfl⟩ := (restrictionEquiv R A M).symm.surjective x
      induction x using TensorProduct.inductionOn with
      | add u v hu hv =>
        rw [map_add (restrictionEquiv R A M).symm, add_tmul, map_add, map_add, hu, hv]
      | tmul a m => rfl
```

```lean
-- ModuleCat.extensionComparison
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def extensionComparison (M : ModuleCat.{max v w} R) :
    ModuleCat.of A (A ⊗[R] M) ≅
      (ModuleCat.extendScalars.{u, v, max v w} (algebraMap R A)).obj M :=
  LinearEquiv.toModuleIso (show (A ⊗[R] M) ≃ₗ[A]
      (ModuleCat.extendScalars.{u, v, max v w} (algebraMap R A)).obj M from {
    toFun := TensorProduct.congr (algebraRestrictionEquiv R A) (LinearEquiv.refl R M)
    invFun := (TensorProduct.congr (algebraRestrictionEquiv R A)
      (LinearEquiv.refl R M)).symm
    left_inv := (TensorProduct.congr (algebraRestrictionEquiv R A)
      (LinearEquiv.refl R M)).left_inv
    right_inv := (TensorProduct.congr (algebraRestrictionEquiv R A)
      (LinearEquiv.refl R M)).right_inv
    map_add' := (TensorProduct.congr (algebraRestrictionEquiv R A)
      (LinearEquiv.refl R M)).map_add
    map_smul' := by
      intro a x
      induction x using TensorProduct.inductionOn with
      | add x y hx hy =>
        rw [smul_add, map_add, hx, hy, map_add]
        exact (smul_add _ _ _).symm
      | tmul b m => rfl })
```

```lean
-- ModuleCat.restrictModule
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
abbrev restrictModule (N : ModuleCat.{w} A) : ModuleCat.{w} R :=
  (ModuleCat.restrictScalars (algebraMap R A)).obj N
```

```lean
-- ModuleCat.restrictionEquiv
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def restrictionEquiv (M : ModuleCat.{max v w} R) :
    restrictModule R A (ModuleCat.of A (A ⊗[R] M)) ≃ₗ[R] (A ⊗[R] M) where
  toFun x := x
  invFun x := x
  left_inv _ := rfl
  right_inv _ := rfl
  map_add' _ _ := rfl
  map_smul' r x := by
    change (algebraMap R A r) • (show A ⊗[R] M from x) =
      r • (show A ⊗[R] M from x)
    exact IsScalarTower.algebraMap_smul A r (show A ⊗[R] M from x)
```

```lean
-- AlgebraicTopology.algebraMapArrow
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) (M : Type w) [CommRing R] [CommRing A] [Algebra R A]
  [AddCommGroup M] [Module R M]
def algebraMapArrow : Arrow (CommAlgCat.{max u v} (ULift.{v} R)) := by
  letI : Algebra (ULift.{v} R) (ULift.{u} A) := ULift.algebra' R (ULift.{u} A)
  exact Arrow.mk (CommAlgCat.ofHom (Algebra.ofId (ULift.{v} R) (ULift.{u} A)))
```

```lean
-- AlgebraicTopology.tensorModuleFunctor
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) (M : Type w) [CommRing R] [CommRing A] [Algebra R A]
  [AddCommGroup M] [Module R M]
def tensorModuleFunctor : CommAlgCat.{v} R ⥤ ModuleCat.{max v w} R where
  obj S := ModuleCat.of R (TensorProduct R S M)
  map f := ModuleCat.ofHom (LinearMap.rTensor M f.hom.toLinearMap)
  map_id S := by
    apply ModuleCat.hom_ext
    apply TensorProduct.ext
    ext s m
    rfl
  map_comp f g := by
    apply ModuleCat.hom_ext
    apply TensorProduct.ext
    ext s m
    rfl
```

```lean
-- ModuleCat.canonicalTransition
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def canonicalTransition (M : ModuleCat.{max v w} R) :
    (restrictModule R A
          (ModuleCat.of A (A ⊗[R] M)) ⊗[R] A) ≃ₗ[A ⊗[R] A]
      (A ⊗[R] restrictModule R A
          (ModuleCat.of A (A ⊗[R] M))) where
  toFun := ((TensorProduct.congr (restrictionEquiv R A M) (LinearEquiv.refl R A)) ≪≫ₗ
    TensorProduct.rightComm R A M A ≪≫ₗ TensorProduct.assoc R A A M ≪≫ₗ
    TensorProduct.congr (LinearEquiv.refl R A) (restrictionEquiv R A M).symm)
  invFun := (((TensorProduct.congr (restrictionEquiv R A M) (LinearEquiv.refl R A)) ≪≫ₗ
    TensorProduct.rightComm R A M A ≪≫ₗ TensorProduct.assoc R A A M ≪≫ₗ
    TensorProduct.congr (LinearEquiv.refl R A) (restrictionEquiv R A M).symm)).symm
  left_inv := (((TensorProduct.congr (restrictionEquiv R A M) (LinearEquiv.refl R A)) ≪≫ₗ
    TensorProduct.rightComm R A M A ≪≫ₗ TensorProduct.assoc R A A M ≪≫ₗ
    TensorProduct.congr (LinearEquiv.refl R A) (restrictionEquiv R A M).symm)).left_inv
  right_inv := (((TensorProduct.congr (restrictionEquiv R A M) (LinearEquiv.refl R A)) ≪≫ₗ
    TensorProduct.rightComm R A M A ≪≫ₗ TensorProduct.assoc R A A M ≪≫ₗ
    TensorProduct.congr (LinearEquiv.refl R A) (restrictionEquiv R A M).symm)).right_inv
  map_add' := (((TensorProduct.congr (restrictionEquiv R A M) (LinearEquiv.refl R A)) ≪≫ₗ
    TensorProduct.rightComm R A M A ≪≫ₗ TensorProduct.assoc R A A M ≪≫ₗ
    TensorProduct.congr (LinearEquiv.refl R A) (restrictionEquiv R A M).symm)).map_add
  map_smul' x y := by
    induction x using TensorProduct.inductionOn with
    | add x y hx hy => simp_all only [add_smul, map_add, RingHom.id_apply]
    | tmul a b =>
      induction y using TensorProduct.inductionOn with
      | add x y hx hy => rw [smul_add, map_add, hx, hy, map_add, smul_add]
      | tmul n c =>
        obtain ⟨n, rfl⟩ := (restrictionEquiv R A M).symm.surjective n
        induction n using TensorProduct.inductionOn with
        | add x y hx hy =>
          rw [map_add, add_tmul, smul_add, map_add, map_add, hx, hy, smul_add]
        | tmul d m => rfl
```

```lean
-- ModuleCat.transition01
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def transition01 (N : ModuleCat.{w} A)
    (e : (restrictModule R A N ⊗[R] A) ≃ₗ[A ⊗[R] A]
      (A ⊗[R] restrictModule R A N)) :
    ((restrictModule R A N ⊗[R] A) ⊗[R] A) →ₗ[R]
      ((A ⊗[R] restrictModule R A N) ⊗[R] A) :=
  (e.toLinearMap.restrictScalars R).rTensor A
```

```lean
-- ModuleCat.transition02
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def transition02 (N : ModuleCat.{w} A)
    (e : (restrictModule R A N ⊗[R] A) ≃ₗ[A ⊗[R] A]
      (A ⊗[R] restrictModule R A N)) :
    ((restrictModule R A N ⊗[R] A) ⊗[R] A) →ₗ[R]
      ((A ⊗[R] A) ⊗[R] restrictModule R A N) :=
  (TensorProduct.rightComm R A (restrictModule R A N) A).toLinearMap.comp
    (((e.toLinearMap.restrictScalars R).rTensor A).comp
      (TensorProduct.rightComm R (restrictModule R A N) A A).toLinearMap)
```

```lean
-- ModuleCat.transition12
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def transition12 (N : ModuleCat.{w} A)
    (e : (restrictModule R A N ⊗[R] A) ≃ₗ[A ⊗[R] A]
      (A ⊗[R] restrictModule R A N)) :
    ((A ⊗[R] restrictModule R A N) ⊗[R] A) →ₗ[R]
      ((A ⊗[R] A) ⊗[R] restrictModule R A N) :=
  (TensorProduct.assoc R A A (restrictModule R A N)).symm.toLinearMap.comp
    (((e.toLinearMap.restrictScalars R).lTensor A).comp
      (TensorProduct.assoc R A (restrictModule R A N) A).toLinearMap)
```

```lean
-- ModuleCat.DescentData.Hom.comp  (matched by name after a dot)
-- in scope where it is defined:
universe u v w
variable (R : Type u) (A : Type v) [CommRing R] [CommRing A] [Algebra R A]
def Hom.comp {D E F : DescentData.{u, v, w} R A}
    (g : Hom R A D E) (h : Hom R A E F) : Hom R A D F where
  hom := g.hom ≫ h.hom
  comm := by
    rw [restrictHom_comp, LinearMap.rTensor_comp, LinearMap.lTensor_comp,
      ← LinearMap.comp_assoc, h.comm, LinearMap.comp_assoc, g.comm, ← LinearMap.comp_assoc]
```

Any identifier not defined above is Mathlib's or Lean's.
