# Packet W29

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

## Stacks Project statement (tag 0EKT)

```tex
\begin{lemma}
\label{lemma-fully-faithful-simple-two}
Let $A$ be a Noetherian ring. Let $f \in \mathfrak a$ be an element of
an ideal of $A$. Let $U = \Spec(A) \setminus V(\mathfrak a)$. Assume
\begin{enumerate}
\item $A$ has a dualizing complex and is complete with respect to $f$,
\item for every prime $\mathfrak p \subset A$, $f \not \in \mathfrak p$
and $\mathfrak q \in V(\mathfrak p) \cap V(\mathfrak a)$ we have
$\text{depth}(A_\mathfrak p) + \dim((A/\mathfrak p)_\mathfrak q) > 2$.
\end{enumerate}
Then the completion functor
$$
\textit{Coh}(\mathcal{O}_U)
\longrightarrow
\textit{Coh}(U, I\mathcal{O}_U),
\quad
\mathcal{F} \longmapsto \mathcal{F}^\wedge
$$
is fully faithful on the full subcategory of finite locally free objects.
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

## Lean declarations carrying tag 0EKT (2)

### Declaration 1

In scope:

```lean
namespace Stacks.Algebraization
open CategoryTheory AlgebraicGeometry IsLocalRing
open Stacks.LocalCohomology
attribute [local instance] HasDerivedCategory.standard
universe u
```

```lean
@[stacks 0EKT]
public theorem completionFullyFaithfulOnFiniteLocallyFree_of_isAdicComplete_of_depth
    (A : Type u) [CommRing A] [IsNoetherianRing A] (a : Ideal A) (f : A) (hf : f ∈ a)
    (hdual : ∃ omega : DerivedCategory (ModuleCat.{u} A), Dualizing.IsDualizingComplex omega)
    (hcomplete : IsAdicComplete (Ideal.span {f}) A)
    (hdepth : ∀ p q : PrimeSpectrum A, f ∉ p.asIdeal → a ≤ q.asIdeal →
      p.asIdeal ≤ q.asIdeal →
      enatToEInt
          (Module.depth (Localization.AtPrime p.asIdeal)
            (maximalIdeal (Localization.AtPrime p.asIdeal))
            (LocalizedModule p.asIdeal.primeCompl A)) +
        krullDimToEInt
          (ringKrullDim ((Localization.AtPrime q.asIdeal) ⧸
            p.asIdeal.map (algebraMap A (Localization.AtPrime q.asIdeal)))) > ((2 : ℤ) : EInt)) :
    CompletionFullyFaithfulOnFiniteLocallyFree (complementZeroLocus A a : Scheme)
      (complementPrincipalIdealSheaf A a f)
```

### Declaration 2

In scope:

```lean
namespace Stacks.Algebraization
open CategoryTheory CategoryTheory.Limits AlgebraicGeometry Opposite TopologicalSpace
open IsLocalRing
open Stacks.LocalCohomology
attribute [local instance] HasDerivedCategory.standard
universe u
variable {A : Type u} [CommRing A] [IsNoetherianRing A] {a : Ideal A} {f : A}
```

```lean
@[stacks 0EKT]
public theorem completionFullyFaithful_of_depth (A : Type u) [CommRing A] [IsNoetherianRing A]
    (a : Ideal A) (f : A) (hf : f ∈ a)
    (omega : DerivedCategory (ModuleCat.{u} A))
    (homega : Dualizing.IsDualizingComplex (A := A) (K := omega))
    (hcomplete : IsAdicComplete (Ideal.span {f}) A)
    (hdepth : ∀ p q : PrimeSpectrum A, f ∉ p.asIdeal → a ≤ q.asIdeal →
      p.asIdeal ≤ q.asIdeal →
      enatToEInt
          (Module.depth (Localization.AtPrime p.asIdeal)
            (maximalIdeal (Localization.AtPrime p.asIdeal))
            (LocalizedModule p.asIdeal.primeCompl A)) +
        krullDimToEInt
          (ringKrullDim ((Localization.AtPrime q.asIdeal) ⧸
            p.asIdeal.map (algebraMap A (Localization.AtPrime q.asIdeal)))) > ((2 : ℤ) : EInt)) :
    CompletionFullyFaithfulOnFiniteLocallyFree (complementZeroLocus A a : Scheme)
      (complementPrincipalIdealSheaf A a f)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- Dualizing.IsDualizingComplex
-- in scope where it is defined:
universe v u w
structure IsDualizingComplex {A : Type u} [CommRing A] [IsNoetherianRing A]
    [HasDerivedCategory.{w} (ModuleCat.{v} A)]
    (K : DerivedCategory (ModuleCat.{v} A)) : Prop where
  
  finiteInjectiveDimension : StacksDraft.InjectiveDimension.HasFiniteInjectiveDimension K
  
  finiteCohomology : ∀ i : ℤ,
    Module.Finite A ((DerivedCategory.homologyFunctor (ModuleCat.{v} A) i).obj K)
  

  homothetyQuasiIso : IsDerivedHomothetyQuasiIso K
```

```lean
-- Module.depth
public noncomputable def Module.depth (R : Type*) [CommRing R] (I : Ideal R) (M : Type*)
    [AddCommGroup M] [Module R M] : ℕ∞ :=
  if I • (⊤ : Submodule R M) = ⊤ then ⊤
  else
    ⨆ rs ∈ {rs : List R | (∀ r ∈ rs, r ∈ I) ∧ RingTheory.Sequence.IsRegular M rs}, (rs.length : ℕ∞)
```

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
-- Stacks.Algebraization.enatToEInt
-- in scope where it is defined:
universe u v w
public def enatToEInt : ℕ∞ → EInt
  | ⊤ => ⊤
  | (n : ℕ) => ((n : ℤ) : EInt)
```

```lean
-- Stacks.Algebraization.krullDimToEInt
-- in scope where it is defined:
universe u v w
public def krullDimToEInt : WithBot ℕ∞ → EInt
  | ⊥ => ⊥
  | (⊤ : ℕ∞) => ⊤
  | ((n : ℕ) : ℕ∞) => ((n : ℤ) : EInt)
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
-- Dualizing.IsDerivedHomothetyQuasiIso
-- in scope where it is defined:
universe v u w
abbrev IsDerivedHomothetyQuasiIso {A : Type u} [CommRing A]
    [HasDerivedCategory.{w} (ModuleCat.{v} A)]
    (K : DerivedCategory (ModuleCat.{v} A)) : Prop :=
  ∀ (I : CochainComplex (ModuleCat.{v} A) ℤ), Nonempty (DerivedCategory.Q.obj I ≅ K) →
    (∀ i : ℤ, Injective (I.X i)) →
      (∃ a b : ℤ, I.IsStrictlyGE a ∧ I.IsStrictlyLE b) → QuasiIso (homothety I)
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
-- StacksDraft.InjectiveDimension.HasFiniteInjectiveDimension
-- in scope where it is defined:
universe w v u
variable {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{w} C]
public def HasFiniteInjectiveDimension (K : DerivedCategory C) : Prop :=
  ∃ a b : ℤ, HasInjectiveAmplitude K a b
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
-- Dualizing.homothety
-- in scope where it is defined:
universe v u w
noncomputable def homothety {A : Type u} [CommRing A]
    (I : CochainComplex (ModuleCat.{v} A) ℤ) :
    (CochainComplex.singleFunctor AddCommGrpCat 0).obj
        (AddCommGrpCat.of (ULift.{v} A)) ⟶ liftedEndomorphismComplex I :=
  HomologicalComplex.mkHomFromSingle
    (AddCommGrpCat.ofHom
      { toFun := fun a ↦
          ULift.up (a.down • CochainComplex.HomComplex.Cochain.ofHom (𝟙 I))
        map_zero' := by ext; simp
        map_add' := by intros; ext; simp [add_smul] })
    (fun k hk ↦ by
      obtain rfl : (1 : ℤ) = k := by simpa using hk
      ext a
      change ULift.up (CochainComplex.HomComplex.δ 0 1
        (a.down • CochainComplex.HomComplex.Cochain.ofHom (𝟙 I))) = 0
      apply ULift.ext; simp)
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

```lean
-- StacksDraft.InjectiveDimension.HasInjectiveAmplitude
-- in scope where it is defined:
universe w v u
variable {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{w} C]
public def HasInjectiveAmplitude (K : DerivedCategory C) (a b : ℤ) : Prop :=
  ∃ (I : CochainComplex C ℤ) (_ : I.IsStrictlyGE a) (_ : I.IsStrictlyLE b),
    (∀ i : ℤ, Injective (I.X i)) ∧ Nonempty (K ≅ DerivedCategory.Q.obj I)
```

```lean
-- CategoryTheory.SpectralSequence.Ungraded.X  (matched by name after a dot)
-- in scope where it is defined:
variable (C : Type*) [Category* C] [Abelian C] (r₀ : ℤ)
variable {C r₀} (E : Ungraded C r₀)
abbrev X (r : ℤ) (hr : r₀ ≤ r := by lia) : C := (E.page r hr).X ()
```

Any identifier not defined above is Mathlib's or Lean's.
