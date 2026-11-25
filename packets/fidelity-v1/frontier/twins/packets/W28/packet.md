# Packet W28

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

## Stacks Project statement (tag 0EKS)

```tex
\begin{lemma}
\label{lemma-fully-faithful-alternative}
Let $A$ be a Noetherian ring. Let $f \in \mathfrak a \subset A$
be an element of an ideal of $A$. Let $U = \Spec(A) \setminus V(\mathfrak a)$.
Assume
\begin{enumerate}
\item $A$ is $f$-adically complete,
\item $H^1_\mathfrak a(A)$ and $H^2_\mathfrak a(A)$ are
annihilated by a power of $f$.
\end{enumerate}
Then the completion functor
$$
\textit{Coh}(\mathcal{O}_U)
\longrightarrow
\textit{Coh}(U, I\mathcal{O}_U),
\quad
\mathcal{F} \longmapsto \mathcal{F}^\wedge
$$
is fully faithful on the full subcategory of
finite locally free objects.
\end{lemma}
```

### Terms it uses, as the same chapter defines them

"finite locally free":

```tex
\noindent
Given a Noetherian scheme and a quasi-coherent sheaf of ideals
$\mathcal{I} \subset \mathcal{O}_X$ we will say
an object $(\mathcal{F}_n)$ of $\textit{Coh}(X, \mathcal{I})$
is {\it finite locally free} if each $\mathcal{F}_n$ is a finite
locally free $\mathcal{O}_X/\mathcal{I}^n$-module.
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0EKS (2)

### Declaration 1

In scope:

```lean
namespace Stacks.Algebraization
open CategoryTheory AlgebraicGeometry
open Stacks.LocalCohomology
open Stacks.FundamentalGroup (SectionsCompleteQuasiAffine)
universe u
variable (A : Type u) [CommRing A] [IsNoetherianRing A] (a : Ideal A) (f : A)
```

```lean
@[stacks 0EKS]
public theorem completionFullyFaithful_of_annihilated (hf : f ∈ a)
    (hcomplete : IsAdicComplete (Ideal.span {f}) A)
    (h1 : ∃ n, ∀ x : localCohomologyModule A a (Ideal.fg_of_isNoetherianRing a)
      (ModuleCat.of A A) 1, f ^ n • x = 0)
    (h2 : ∃ n, ∀ x : localCohomologyModule A a (Ideal.fg_of_isNoetherianRing a)
      (ModuleCat.of A A) 2, f ^ n • x = 0) :
    CompletionFullyFaithfulOnFiniteLocallyFree (complementZeroLocus A a : Scheme)
      (complementPrincipalIdealSheaf A a f)
```

### Declaration 2

In scope:

```lean
namespace Stacks.Algebraization
open CategoryTheory AlgebraicGeometry IsLocalRing
open Stacks.LocalCohomology
attribute [local instance] HasDerivedCategory.standard
universe u
```

```lean
@[stacks 0EKS]
public theorem completionFullyFaithfulOnFiniteLocallyFree_of_isAdicComplete_of_annihilated
    (A : Type u) [CommRing A] [IsNoetherianRing A] (a : Ideal A) (f : A) (hf : f ∈ a)
    (hcomplete : IsAdicComplete (Ideal.span {f}) A)
    (h1 : ∃ n, ∀ x : localCohomologyModule A a (Ideal.fg_of_isNoetherianRing a)
      (ModuleCat.of A A) 1, f ^ n • x = 0)
    (h2 : ∃ n, ∀ x : localCohomologyModule A a (Ideal.fg_of_isNoetherianRing a)
      (ModuleCat.of A A) 2, f ^ n • x = 0) :
    CompletionFullyFaithfulOnFiniteLocallyFree (complementZeroLocus A a : Scheme)
      (complementPrincipalIdealSheaf A a f)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- Stacks.Algebraization.CompletionFullyFaithfulOnFiniteLocallyFree
-- in scope where it is defined:
universe u
variable {Z X : Scheme.{u}} (i : Z ⟶ X) [IsImmersion i]
public abbrev CompletionFullyFaithfulOnFiniteLocallyFree
    (X : Scheme.{u}) [IsLocallyNoetherian X] (I : X.IdealSheafData) : Prop :=
  ∀ F G : AlgebraicGeometry.SheafOfModules.CoherentModules X.ringCatSheaf,
    AlgebraicGeometry.SheafOfModules.IsFiniteLocallyFree.{u, u, u} F.obj →
    AlgebraicGeometry.SheafOfModules.IsFiniteLocallyFree.{u, u, u} G.obj →
    Function.Bijective (fun f : F ⟶ G => (completionFunctor X I).map f)
```

```lean
-- Stacks.Algebraization.complementPrincipalIdealSheaf
-- in scope where it is defined:
universe u
variable (A : Type u) [CommRing A] (a : Ideal A) (f : A)
public def complementPrincipalIdealSheaf : (complementZeroLocus A a : Scheme).IdealSheafData :=
  Scheme.IdealSheafData.ofIdealTop (Ideal.span {complementTopScalars a f})
```

```lean
-- Stacks.LocalCohomology.localCohomologyModule  (possible match)
-- in scope where it is defined:
universe u v
variable {A : Type u} [CommRing A]
abbrev localCohomologyModule
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG)
    (M : ModuleCat.{v} A) (i : ℤ) : ModuleCat.{v} A :=
  (DerivedCategory.homologyFunctor (ModuleCat.{v} A) i).obj
    ((Dualizing.derivedPowerTorsionProperty A I hI).ι.obj
      ((Dualizing.localCohomologyFunctor A I hI).obj
        ((DerivedCategory.singleFunctor (ModuleCat.{v} A) 0).obj M)))
```

```lean
-- AlgebraicGeometry.SheafOfModules.CoherentModules
-- in scope where it is defined:
universe u
abbrev CoherentModules {X : Type u} [TopologicalSpace X]
    (R : Sheaf (Opens.grothendieckTopology X) RingCat.{u}) :=
  ObjectProperty.FullSubcategory (C := _root_.SheafOfModules.{u} R) (fun M => M.IsCoherent)
```

```lean
-- AlgebraicGeometry.SheafOfModules.IsFiniteLocallyFree
-- in scope where it is defined:
universe u v u₁
variable {C : Type u₁} [Category.{v} C] {J : GrothendieckTopology C}
  {R : Sheaf J RingCat.{u}}
  [∀ X, HasWeakSheafify (J.over X) AddCommGrpCat.{u}]
  [∀ X, (J.over X).WEqualsLocallyBijective AddCommGrpCat.{u}]
class IsFiniteLocallyFree (M : _root_.SheafOfModules.{u} R) : Prop where
  exists_isFiniteLocallyFreeData :
    ∃ q : _root_.SheafOfModules.LocalGeneratorsData.{u₁} M,
      q.IsLocallyFreeData ∧ q.IsFiniteType
```

```lean
-- Dualizing.derivedPowerTorsionProperty
-- in scope where it is defined:
universe u v w w' t t'
def derivedPowerTorsionProperty (A : Type u) [CommRing A] (I : Ideal A) (_hI : I.FG) :
    ObjectProperty (DerivedCategory (ModuleCat.{v} A)) :=
  fun K ↦ ∀ i : ℤ,
    IsIPowerTorsion A ((DerivedCategory.homologyFunctor (ModuleCat.{v} A) i).obj K) I
```

```lean
-- Dualizing.localCohomologyFunctor
-- in scope where it is defined:
universe u v
noncomputable def localCohomologyFunctor
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG) :
    DerivedCategory (ModuleCat.{v} A) ⥤
      PowerTorsionDerivedCategory A I hI :=
  (localCohomologyRightAdjoint A I hI).1
```

```lean
-- Stacks.Algebraization.completionFunctor
-- in scope where it is defined:
universe u
public noncomputable def completionFunctor (X : Scheme.{u})
    [AlgebraicGeometry.IsLocallyNoetherian X] (I : X.IdealSheafData) :
    AlgebraicGeometry.SheafOfModules.CoherentModules X.ringCatSheaf ⥤
      Stacks.Coherent.CoherentAdicSystems I where
  obj F := ⟨completionQuotientSystem I F.obj, completionAdicSystem_property I F⟩
  map f := ObjectProperty.homMk (completionAdicMap I f)
  map_id F := ObjectProperty.hom_ext _ (NatTrans.ext (funext fun n =>
    quotientMapOfHom_idealPowers_id I (n.unop + 1) F.obj))
  map_comp f g := ObjectProperty.hom_ext _ (NatTrans.ext (funext fun n =>
    quotientMapOfHom_idealPowers_comp I (n.unop + 1) f.hom g.hom))
```

```lean
-- ringCatSheaf  (matched by name after a dot)
-- in scope where it is defined:
universe u
abbrev ringCatSheaf (X : RingedSpace.{u}) :
    TopCat.Sheaf RingCat.{u} (X : TopCat) :=
  (sheafCompose _ (forget₂ CommRingCat RingCat.{u})).obj X.sheaf
```

```lean
-- Stacks.LocalCohomology.complementTopScalars  (possible match)
-- in scope where it is defined:
universe u
variable {A : Type u} [CommRing A] (I : Ideal A)
abbrev complementTopScalars : A →+* Γ((complementZeroLocus A I : Scheme), ⊤) :=
  ((Scheme.ΓSpecIso (CommRingCat.of A)).inv ≫ (complementZeroLocus A I).ι.appTop).hom
```

```lean
-- Dualizing.PowerTorsionDerivedCategory
-- in scope where it is defined:
universe u v w w' t t'
abbrev PowerTorsionDerivedCategory
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG) :=
  (derivedPowerTorsionProperty A I hI).FullSubcategory
```

```lean
-- Dualizing.localCohomologyRightAdjoint
-- in scope where it is defined:
universe u v
noncomputable def localCohomologyRightAdjoint
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG) :
    Σ F : DerivedCategory (ModuleCat.{v} A) ⥤
        PowerTorsionDerivedCategory A I hI,
      (derivedPowerTorsionProperty A I hI).ι ⊣ F :=
  Classical.choice (by exact localCohomologyRightAdjoint_nonempty A I hI)
```

```lean
-- IsIPowerTorsion
-- in scope where it is defined:
universe u v v₁ v₂ v₃
def IsIPowerTorsion (R : Type*) [CommSemiring R] (M : Type*) [AddCommMonoid M]
    [Module R M] (I : Ideal R) : Prop :=
  ∀ m : M, ∃ n : ℕ, 0 < n ∧ ∀ a ∈ I ^ n, a • m = 0
```

```lean
-- Stacks.Algebraization.completionAdicMap
-- in scope where it is defined:
universe u
private def completionAdicMap
    {X : Scheme.{u}} (I : X.IdealSheafData)
    {F G : AlgebraicGeometry.SheafOfModules.CoherentModules X.ringCatSheaf} (f : F ⟶ G) :
    completionQuotientSystem I F.obj ⟶ completionQuotientSystem I G.obj where
  app n := quotientMapOfHom_idealPowers I I (n.unop + 1) (n.unop + 1) le_rfl f.hom
  naturality := by
    intro i j g
    have : Epi (cokernel.π (C := X.Modules) (idealPowerMultiple I (i.unop + 1) F.obj).ι) :=
      epi_cokernelπ_submodule (M := F.obj) (idealPowerMultiple I (i.unop + 1) F.obj)
    refine (cancel_epi (cokernel.π (C := X.Modules)
      (idealPowerMultiple I (i.unop + 1) F.obj).ι)).1 ?_
    have hF := completionQuotientSystem_projection_arrow I F.obj g
    have hG := completionQuotientSystem_projection_arrow I G.obj g
    have pi := quotientMapOfHom_idealPowers_π I I (i.unop + 1) (i.unop + 1) le_rfl f.hom
    have pj := quotientMapOfHom_idealPowers_π I I (j.unop + 1) (j.unop + 1) le_rfl f.hom
    exact (Category.assoc _ _ _).symm.trans
      ((congrArg (fun k => k ≫ quotientMapOfHom_idealPowers I I (j.unop + 1) (j.unop + 1)
            le_rfl f.hom) hF).trans
        (pj.trans
          ((congrArg (fun k => f.hom ≫ k) hG.symm).trans
            ((Category.assoc _ _ _).symm.trans
              ((congrArg (fun k => k ≫ (completionQuotientSystem I G.obj).map g)
                  pi.symm).trans
                (Category.assoc _ _ _))))))
```

```lean
-- Stacks.Algebraization.completionQuotientSystem
-- in scope where it is defined:
universe u
private def completionQuotientSystem
    {X : Scheme.{u}} (I : X.IdealSheafData) (M : X.Modules) : ℕᵒᵖ ⥤ X.Modules :=
  completionIndexShift ⋙ adicQuotientSystem I M
```

```lean
-- Stacks.Coherent.CoherentAdicSystems
-- in scope where it is defined:
universe u
public abbrev CoherentAdicSystems {X : Scheme.{u}} (I : X.IdealSheafData) :=
  ObjectProperty.FullSubcategory
    (C := ℕᵒᵖ ⥤ X.Modules) (IsCoherentAdicSystem I)
```

Any identifier not defined above is Mathlib's or Lean's.
