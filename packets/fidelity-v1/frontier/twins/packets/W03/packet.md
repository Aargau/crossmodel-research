# Packet W03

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

## Stacks Project statement (tag 01XD)

```tex
\begin{lemma}
\label{lemma-cech-cohomology-quasi-coherent}
Let $X$ be a scheme.
Let $\mathcal{U} : X = \bigcup_{i \in I} U_i$ be an open covering such that
$U_{i_0 \ldots i_p}$ is affine open for all $p \ge 0$ and all
$i_0, \ldots, i_p \in I$.
In this case for any quasi-coherent sheaf $\mathcal{F}$ we have
$$
\check{H}^p(\mathcal{U}, \mathcal{F}) = H^p(X, \mathcal{F})
$$
as $\Gamma(X, \mathcal{O}_X)$-modules for all $p$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 01XD (3)

### Declaration 1

In scope:

```lean
namespace Stacks.Cohomology.Affine
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
open AlgebraicGeometry
universe u
open Stacks.Cohomology.CechAcyclic Stacks.Cohomology.CechDerived
```

```lean
@[stacks 01XD]
public theorem isIso_cechCohomologyToCohomology_of_isAffineOpen
    (X : Scheme.{u}) {I : Type u} (U : X.Opens) (Ui : I → X.Opens) (hU : U = ⨆ i, Ui i)
    (haffine : ∀ (r : ℕ) (s : Fin (r + 1) → I), IsAffineOpen (⨅ k, Ui (s k)))
    (F : X.Modules) [F.IsQuasicoherent] (p : ℕ) :
    IsIso ((cechCohomologyToCohomology X.ringCatSheaf U Ui hU (p : ℤ)).app F)
```

### Declaration 2

In scope:

```lean
namespace Stacks.Cohomology.CechAffineCover
open CategoryTheory CategoryTheory.Limits Opposite TopologicalSpace
open AlgebraicGeometry
open Stacks.Cohomology.CechDerived
universe u
attribute [local instance] HasDerivedCategory.standard
variable (X : Scheme.{u})
variable {I : Type u} (U : X.Opens) (Ui : I → X.Opens) (hU : U = ⨆ i, Ui i)
```

```lean
@[stacks 01XD]
theorem isIso_cechCohomologyToCohomology_app_of_isAffineOpen
    (haff : ∀ (r : ℕ) (s : Fin (r + 1) → I), IsAffineOpen (⨅ k, Ui (s k)))
    (F : X.Modules) [F.IsQuasicoherent] (p : ℕ) :
    IsIso ((cechCohomologyToCohomology X.ringCatSheaf U Ui hU (p : ℤ)).app F)
```

### Declaration 3

In scope:

```lean
namespace Stacks.Cohomology.Cech
open CategoryTheory CategoryTheory.Limits AlgebraicGeometry Opposite TopologicalSpace
universe u
attribute [local instance] HasDerivedCategory.standard
```

```lean
@[stacks 01XD]
public theorem isIso_cechCohomologyToCohomology_app_of_isAffineOpen (X : Scheme.{u})
    {I : Type u} (U : I → X.Opens) (hU : IsOpenCover U)
    (hUaffine : ∀ (p : ℕ) (i : Fin (p + 1) → I), IsAffineOpen (⨅ j, U (i j)))
    (F : X.Modules) [F.IsQuasicoherent] (p : ℕ) :
    IsIso ((Stacks.Cohomology.CechDerived.cechCohomologyToCohomology X.ringCatSheaf
      (⊤ : X.Opens) U hU.symm (p : ℤ)).app F)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- ringCatSheaf  (matched by name after a dot)
-- in scope where it is defined:
universe u
abbrev ringCatSheaf (X : RingedSpace.{u}) :
    TopCat.Sheaf RingCat.{u} (X : TopCat) :=
  (sheafCompose _ (forget₂ CommRingCat RingCat.{u})).obj X.sheaf
```

```lean
-- Stacks.Cohomology.CechDerived.cechCohomologyToCohomology  (possible match)
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  {I : Type u} (U : Opens X) (Ui : I → Opens X) (hU : U = ⨆ i, Ui i)
variable [HasSheafify (Opens.grothendieckTopology X) AddCommGrpCat.{u}]
  [(Opens.grothendieckTopology X).WEqualsLocallyBijective AddCommGrpCat.{u}]
  [EnoughInjectives (SheafOfModules.{u} O)]
def cechCohomologyToCohomology (p : ℤ) :
    (cechComplexPlusFunctor O U Ui hU ⋙ DerivedCategory.Plus.Q ⋙
        DerivedCategory.Plus.homologyFunctor _ p) ⟶
      (derivedGlobalSectionsFunctor O U ⋙
        DerivedCategory.Plus.homologyFunctor _ p) :=
  (Functor.associator _ _ _).inv ≫
    Functor.whiskerRight (cechToDerivedGlobalSections O U Ui hU) _
```

```lean
-- Stacks.Cohomology.CechDerived.cechComplexPlusFunctor
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  {I : Type u} (U : Opens X) (Ui : I → Opens X) (hU : U = ⨆ i, Ui i)
def cechComplexPlusFunctor :
    SheafOfModules.{u} O ⥤ CochainComplex.Plus (ModuleCat.{u} (SectionRing O U)) :=
  ObjectProperty.lift _ (cechComplexIntFunctor O U Ui hU) (fun F ↦ ⟨0, by
    change CochainComplex.IsStrictlyGE
      (((cechComplexNatFunctor O U Ui hU).obj F).extend embeddingUpNat) 0
    infer_instance⟩)
```

```lean
-- Stacks.Cohomology.CechDerived.cechToDerivedGlobalSections
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  {I : Type u} (U : Opens X) (Ui : I → Opens X) (hU : U = ⨆ i, Ui i)
variable [HasSheafify (Opens.grothendieckTopology X) AddCommGrpCat.{u}]
  [(Opens.grothendieckTopology X).WEqualsLocallyBijective AddCommGrpCat.{u}]
  [EnoughInjectives (SheafOfModules.{u} O)]
def cechToDerivedGlobalSections :
    cechComplexPlusFunctor O U Ui hU ⋙ DerivedCategory.Plus.Q ⟶
      derivedGlobalSectionsFunctor O U where
  app F := ObjectProperty.homMk (cechComparison O U Ui hU (InjectiveResolution.of F))
  naturality _ _ f := ObjectProperty.hom_ext _
    (cechComparison_naturality O U Ui hU f (InjectiveResolution.of _)
      (InjectiveResolution.of _))
```

```lean
-- Stacks.Cohomology.CechDerived.derivedGlobalSectionsFunctor
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  {I : Type u} (U : Opens X) (Ui : I → Opens X) (hU : U = ⨆ i, Ui i)
variable [HasSheafify (Opens.grothendieckTopology X) AddCommGrpCat.{u}]
  [(Opens.grothendieckTopology X).WEqualsLocallyBijective AddCommGrpCat.{u}]
  [EnoughInjectives (SheafOfModules.{u} O)]
def derivedGlobalSectionsFunctor :
    SheafOfModules.{u} O ⥤ DerivedCategory.Plus (ModuleCat.{u} (SectionRing O U)) :=
  DerivedCategory.Plus.singleFunctor (SheafOfModules.{u} O) 0 ⋙
    (SheafOfModules.evaluation.{u} O (op U)).rightDerivedFunctorPlus
```

```lean
-- Stacks.Cohomology.CechTotalComparison.cechComplexPlusFunctor  (possible match)
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  (𝒰 : CechExactFunctor.CechOpenCover.{u, u} (TopCat.of X))
def cechComplexPlusFunctor :
    Modules.{u} O ⥤ CochainComplex.Plus (SectionModules.{u} O 𝒰) :=
  ObjectProperty.lift _ (cechComplexIntFunctor.{u} O 𝒰) (fun F ↦ ⟨0, by
    change CochainComplex.IsStrictlyGE
      (((presheafCechComplexFunctor.{u, u, u, u} O.obj 𝒰.U 𝒰.obj 𝒰.le).obj F).extend
        embeddingUpNat) 0
    infer_instance⟩)
```

```lean
-- Stacks.Cohomology.CechDerived.cechComparison
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  {I : Type u} (U : Opens X) (Ui : I → Opens X) (hU : U = ⨆ i, Ui i)
variable [HasSheafify (Opens.grothendieckTopology X) AddCommGrpCat.{u}]
  [(Opens.grothendieckTopology X).WEqualsLocallyBijective AddCommGrpCat.{u}]
  [EnoughInjectives (SheafOfModules.{u} O)]
variable {F G : SheafOfModules.{u} O} (f : F ⟶ G) (JF : InjectiveResolution F)
  (JG : InjectiveResolution G)
def cechComparison {F : SheafOfModules.{u} O} (J : InjectiveResolution F) :
    DerivedCategory.Q.obj ((cechComplexIntFunctor O U Ui hU).obj F) ⟶
      ((derivedGlobalSectionsFunctor O U).obj F).obj :=
  DerivedCategory.Q.map (cechBetaRes O U Ui hU J) ≫
    inv (DerivedCategory.Q.map (cechAlphaRes O U Ui hU J)) ≫
    injectiveResolutionToDerivedGlobalSections O U F J
```

```lean
-- Stacks.Cohomology.CechDerived.cechComplexIntFunctor
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  {I : Type u} (U : Opens X) (Ui : I → Opens X) (hU : U = ⨆ i, Ui i)
def cechComplexIntFunctor :
    SheafOfModules.{u} O ⥤ CochainComplex (ModuleCat.{u} (SectionRing O U)) ℤ :=
  cechComplexNatFunctor O U Ui hU ⋙
    embeddingUpNat.extendFunctor (ModuleCat.{u} (SectionRing O U))
```

```lean
-- Stacks.Cohomology.CechDerived.cechComplexNatFunctor
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  {I : Type u} (U : Opens X) (Ui : I → Opens X) (hU : U = ⨆ i, Ui i)
def cechComplexNatFunctor :
    SheafOfModules.{u} O ⥤ CochainComplex (ModuleCat.{u} (SectionRing O U)) ℕ :=
  cechComplexFunctorOfCover.{u, u, u} (R := O) (ι := I) U Ui hU
```

```lean
-- Stacks.Cohomology.CechExactFunctor.CechOpenCover
-- in scope where it is defined:
universe u r v w c a ch ah p m j
public structure CechOpenCover (X : TopCat.{u}) where
  
  ι : Type w
  
  U : Opens X
  
  obj : ι → Opens X
  
  le : ∀ i, obj i ≤ U
  
  covers : ⨆ i, obj i = U
```

```lean
-- Stacks.Cohomology.CechComparison.Modules  (possible match)
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  (𝒰 : CechExactFunctor.CechOpenCover.{u, u} (TopCat.of X))
abbrev Modules := PresheafOfModules.{u} O.obj
```

```lean
-- Stacks.Cohomology.CechComparison.SectionModules  (possible match)
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  (𝒰 : CechExactFunctor.CechOpenCover.{u, u} (TopCat.of X))
abbrev SectionModules := ModuleCat.{u} (O.obj.obj (op 𝒰.U))
```

```lean
-- Stacks.Cohomology.CechExactFunctor.presheafCechComplexFunctor  (possible match)
-- in scope where it is defined:
universe u r v w c a ch ah p m j
variable {X : Type u} [TopologicalSpace X]
public noncomputable def presheafCechComplexFunctor
    (R : (Opens X)ᵒᵖ ⥤ RingCat.{r}) (U : Opens X) {ι : Type w}
    (obj : ι → Opens X) (le : ∀ i, obj i ≤ U) :
    PresheafOfModules.{max v w} R ⥤
      CochainComplex (ModuleCat.{max v w} (R.obj (op U))) ℕ :=
  sectionsOverFunctor R U ⋙
    CategoryTheory.cechComplexFunctor (fun i ↦ Over.mk (homOfLE (le i)))
```

```lean
-- Stacks.Cohomology.CechSheaf.SectionRing  (possible match)
-- in scope where it is defined:
universe uX uR uM uI
variable {X : Type uX} [TopologicalSpace X]
  {R : Sheaf (Opens.grothendieckTopology X) RingCat.{uR}}
  {ι : Type uI} [UnivLE.{uI, uM}]
public abbrev SectionRing (R : Sheaf (Opens.grothendieckTopology X) RingCat.{uR})
    (V : Opens X) := R.obj.obj (op V)
```

```lean
-- Stacks.Cohomology.CechTotalComparison.cechComparison  (possible match)
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  (𝒰 : CechExactFunctor.CechOpenCover.{u, u} (TopCat.of X))
variable {F G : Modules.{u} O} (f : F ⟶ G) (JF : InjectiveResolution F)
  (JG : InjectiveResolution G)
noncomputable def cechComparison {F : Modules.{u} O} (J : InjectiveResolution F) :
    DerivedCategory.Q.obj ((cechComplexIntFunctor.{u} O 𝒰).obj F) ⟶
      ((rightDerivedCechFunctor.{u} O 𝒰).obj
        ((DerivedCategory.Plus.singleFunctor (Modules.{u} O) 0).obj F)).obj :=
  DerivedCategory.Q.map (cechBetaRes.{u} O 𝒰 J) ≫
    inv (DerivedCategory.Q.map (cechAlphaRes.{u} O 𝒰 J)) ≫
    injectiveResolutionToRightDerived.{u} O 𝒰 F J
```

```lean
-- Stacks.Cohomology.CechTotalComparison.cechComplexIntFunctor  (possible match)
-- in scope where it is defined:
universe u
variable {X : Type u} [TopologicalSpace X]
  (O : Sheaf (Opens.grothendieckTopology X) RingCat.{u})
  (𝒰 : CechExactFunctor.CechOpenCover.{u, u} (TopCat.of X))
def cechComplexIntFunctor :
    Modules.{u} O ⥤ CochainComplex (SectionModules.{u} O 𝒰) ℤ :=
  presheafCechComplexFunctor.{u, u, u, u} O.obj 𝒰.U 𝒰.obj 𝒰.le ⋙
    embeddingUpNat.extendFunctor _
```

Any identifier not defined above is Mathlib's or Lean's.
