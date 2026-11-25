# Packet W23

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

## Stacks Project statement (tag 0BLM)

```tex
\begin{lemma}
\label{lemma-lift-purity}
In Situation \ref{situation-local-lefschetz}.
Let $V$ be finite \'etale over $U$. Assume
\begin{enumerate}
\item $A$ has depth $\geq 3$,
\item $V_0 = V \times_U U_0$ is equal to $Y_0 \times_{X_0} U_0$
for some $Y_0 \to X_0$ finite \'etale.
\end{enumerate}
Then $V = Y \times_X U$ for some $Y \to X$ finite \'etale.
\end{lemma}
```

### Statements it refers to

`pione-situation-local-lefschetz`:

```tex
\begin{situation}
\label{situation-local-lefschetz}
Let $(A, \mathfrak m)$ be a Noetherian local ring and $f \in \mathfrak m$.
We set $X = \Spec(A)$ and $X_0 = \Spec(A/fA)$ and we
let $U = X \setminus \{\mathfrak m\}$ and
$U_0 = X_0 \setminus \{\mathfrak m\}$ be the punctured spectrum of
$A$ and $A/fA$.
\end{situation}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0BLM (3)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry
namespace LocalLefschetzSituation
open CategoryTheory CategoryTheory.Limits IsLocalRing
open Stacks.FundamentalGroup Stacks.RelativeSpec
open Stacks.LocalCohomology (localCohomologyModule)
open Stacks.Algebraization (enatToEInt krullDimToEInt)
attribute [local instance 2000] HasDerivedCategory.standard
universe u
```

```lean
@[stacks 0BLM]
public theorem exists_finiteEtale_extension_of_three_le_depth_self
    (S : LocalLefschetzSituation.{u})
    (hdepth : 3 ≤ Module.depth S.A (maximalIdeal S.A) S.A)
    (V : Scheme.{u}) (pi : V ⟶ S.U) [IsFinite pi] [Etale pi]
    (Y₀ : Scheme.{u}) (f₀ : Y₀ ⟶ S.X₀) [IsFinite f₀] [Etale f₀]
    (g₀ : pullback pi S.U₀ToU ⟶ Y₀)
    (h₀ : IsPullback (pullback.snd pi S.U₀ToU) g₀ S.U₀Open.ι f₀) :
    ∃ (Y : Scheme.{u}) (p : Y ⟶ S.X) (g : V ⟶ Y),
      IsFinite p ∧ Etale p ∧ IsPullback pi g S.UOpen.ι p
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry
namespace LocalLefschetzSituation
open CategoryTheory CategoryTheory.Limits IsLocalRing
open Stacks.FundamentalGroup Stacks.RelativeSpec
open Stacks.LocalCohomology (complementZeroLocus localCohomologyModule)
open Stacks.Algebraization (CompletionFullyFaithfulOnFiniteLocallyFree
  complementPrincipalIdealSheaf)
attribute [local instance 2000] HasDerivedCategory.standard
universe u
```

```lean
@[stacks 0BLM "the unrestricted Stacks 0BLS is carried as a named general hypothesis"]
public theorem exists_finiteEtale_extension_of_three_le_depth
    (S : LocalLefschetzSituation.{u})
    (hdepth : 3 ≤ Module.depth S.A (maximalIdeal S.A) S.A)
    (hLiftFromHypersurface : ∀ T : LocalLefschetzSituation.{u},
      (∃ n : ℕ, ∀ x : localCohomologyModule T.A (maximalIdeal T.A)
        (Ideal.fg_of_isNoetherianRing (maximalIdeal T.A)) (ModuleCat.of T.A T.A) 1,
        T.f ^ n • x = 0) →
      (∃ n : ℕ, ∀ x : localCohomologyModule T.A (maximalIdeal T.A)
        (Ideal.fg_of_isNoetherianRing (maximalIdeal T.A)) (ModuleCat.of T.A T.A) 2,
        T.f ^ n • x = 0) →
      ∀ (W : Scheme.{u}) (ρ : W ⟶ T.U), IsFinite ρ → Etale ρ →
      ∀ (Z₀ : Scheme.{u}) (q₀ : Z₀ ⟶ T.X₀), IsFinite q₀ → Etale q₀ →
      ∀ e₀ : pullback ρ T.U₀ToU ⟶ Z₀,
        IsPullback (pullback.snd ρ T.U₀ToU) e₀ T.U₀Open.ι q₀ →
        ∃ (Z : Scheme.{u}) (q : Z ⟶ T.X) (e : W ⟶ Z),
          IsFinite q ∧ Etale q ∧ IsPullback ρ e T.UOpen.ι q)
    (V : Scheme.{u}) (pi : V ⟶ S.U) [IsFinite pi] [Etale pi]
    (Y₀ : Scheme.{u}) (f₀ : Y₀ ⟶ S.X₀) [IsFinite f₀] [Etale f₀]
    (g₀ : pullback pi S.U₀ToU ⟶ Y₀)
    (h₀ : IsPullback (pullback.snd pi S.U₀ToU) g₀ S.U₀Open.ι f₀) :
    ∃ (Y : Scheme.{u}) (p : Y ⟶ S.X) (g : V ⟶ Y),
      IsFinite p ∧ Etale p ∧ IsPullback pi g S.UOpen.ι p
```

### Declaration 3

In scope:

```lean
namespace AlgebraicGeometry
namespace LocalLefschetzSituation
open CategoryTheory CategoryTheory.Limits IsLocalRing
universe u
variable (S : LocalLefschetzSituation.{u})
```

```lean
@[stacks 0BLM]
theorem exists_finiteEtale_lift_of_three_le_depth
    (hdepth : 3 ≤ Module.depth S.A (maximalIdeal S.A) S.A)
    (V : Scheme.{u}) (pi : V ⟶ S.U) [IsFinite pi] [Etale pi]
    (Y₀ : Scheme.{u}) (f₀ : Y₀ ⟶ S.X₀) [IsFinite f₀] [Etale f₀]
    (g₀ : pullback pi S.U₀ToU ⟶ Y₀)
    (h₀ : IsPullback (pullback.snd pi S.U₀ToU) g₀ S.U₀Open.ι f₀) :
    ∃ (Y : Scheme.{u}) (p : Y ⟶ S.X) (g : V ⟶ Y),
      IsFinite p ∧ Etale p ∧ IsPullback pi g S.UOpen.ι p
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.LocalLefschetzSituation
-- in scope where it is defined:
universe u
structure LocalLefschetzSituation where
  
  A : Type u
  
  [commRing : CommRing A]
  
  [isNoetherianRing : IsNoetherianRing A]
  
  [isLocalRing : IsLocalRing A]
  
  f : A
  
  f_mem_maximalIdeal : f ∈ IsLocalRing.maximalIdeal A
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
-- pullback
-- in scope where it is defined:
universe u
noncomputable def pullback {X Y : RingedSpace.{u}} (f : X ⟶ Y) :
    Modules Y ⥤ Modules X :=
  SheafOfModules.pullback.{u} (toRingCatSheafHom f)
```

```lean
-- AlgebraicGeometry.LocalLefschetzSituation.U  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable (S : LocalLefschetzSituation.{u})
abbrev U : Scheme.{u} :=
  S.UOpen.toScheme
```

```lean
-- AlgebraicGeometry.LocalLefschetzSituation.U₀ToU  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable (S : LocalLefschetzSituation.{u})
def U₀ToU : S.U₀ ⟶ S.U :=
  S.X₀ToX ∣_ S.UOpen
```

```lean
-- AlgebraicGeometry.LocalLefschetzSituation.X₀  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable (S : LocalLefschetzSituation.{u})
abbrev X₀ : Scheme.{u} :=
  Spec (.of S.quotientRing)
```

```lean
-- CategoryTheory.SpectralSequence.Ungraded.Hom.f  (matched by name after a dot)
-- in scope where it is defined:
variable (C : Type*) [Category* C] [Abelian C] (r₀ : ℤ)
variable {C r₀} (E : Ungraded C r₀)
variable {E} {E' : Ungraded C r₀}
abbrev Hom.f (φ : E ⟶ E') (r : ℤ) (hr : r₀ ≤ r := by lia) : E.X r ⟶ E'.X r := (φ.hom r hr).f ()
```

```lean
-- Stacks.Algebraization.AlgebraizationSituation.U  (matched by name after a dot)
-- in scope where it is defined:
universe u
public def U (S : AlgebraizationSituation) : S.X.Opens :=
  ⟨(PrimeSpectrum.zeroLocus (S.a : Set S.A))ᶜ,
    (PrimeSpectrum.isClosed_zeroLocus (S.a : Set S.A)).isOpen_compl⟩
```

```lean
-- Stacks.DirectLimit.UnramifiedDescent.A  (matched by name after a dot)
-- in scope where it is defined:
variable {ι : Type*} [Preorder ι] [IsDirected ι (· ≤ ·)] [Nonempty ι]
variable (G : ι → Type*) [∀ i, CommRing (G i)]
variable (f : (i j : ι) → i ≤ j → G i →+* G j)
variable [DirectedSystem G (fun i j h => f i j h)]
variable (O : ι)
variable (B₀ C₀ : Type*) [CommRing B₀] [CommRing C₀]
variable [Algebra (G O) B₀] [Algebra (G O) C₀]
variable (φ₀ : B₀ →ₐ[G O] C₀)
abbrev A := Ring.DirectLimit G (fun i j h => f i j h)
```

```lean
-- Stacks.Thickenings.CartesianFiniteTypeMorphism.f  (matched by name after a dot)
-- in scope where it is defined:
universe u
abbrev f (S : CartesianFiniteTypeMorphism.{u}) : S.X ⟶ S.Y := S.morphism.left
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
-- CategoryTheory.SpectralSequence.Ungraded
-- in scope where it is defined:
variable (C : Type*) [Category* C] [Abelian C] (r₀ : ℤ)
abbrev Ungraded := SpectralSequence C (fun _ ↦ ComplexShape.refl Unit) r₀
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
-- Modules
-- in scope where it is defined:
universe u
abbrev Modules (X : RingedSpace.{u}) : Type _ :=
  SheafOfModules.{u} (ringCatSheaf X)
```

```lean
-- Stacks.Algebraization.AlgebraizationSituation
-- in scope where it is defined:
universe u
public structure AlgebraizationSituation where
  
  A : Type u
  
  [commRingA : CommRing A]
  
  [noetherianA : IsNoetherianRing A]
  
  I : Ideal A
  
  a : Ideal A
  
  I_le_a : I ≤ a
```

```lean
-- Stacks.Thickenings.CartesianFiniteTypeMorphism
-- in scope where it is defined:
universe u
structure CartesianFiniteTypeMorphism where
  
  X : Scheme.{u}
  
  X' : Scheme.{u}
  
  Y : Scheme.{u}
  
  Y' : Scheme.{u}
  
  i : X ⟶ X'
  
  j : Y ⟶ Y'
  
  morphism : Arrow.mk i ⟶ Arrow.mk j
  
  sourceThickening : IsThickening i
  
  targetThickening : IsThickening j
  
  [locallyOfFiniteType_left : LocallyOfFiniteType morphism.left]
  
  [locallyOfFiniteType_right : LocallyOfFiniteType morphism.right]
  
  cartesian : IsPullback morphism.left i j morphism.right
```

```lean
-- toRingCatSheafHom
-- in scope where it is defined:
universe u
noncomputable def toRingCatSheafHom {X Y : RingedSpace.{u}} (f : X ⟶ Y) :
    ringCatSheaf Y ⟶
      ((Opens.map f.hom.base).sheafPushforwardContinuous _ _ _).obj
        (ringCatSheaf X) where
  hom := Functor.whiskerRight f.hom.c _
```

```lean
-- AlgebraicGeometry.LocalLefschetzSituation.UOpen  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable (S : LocalLefschetzSituation.{u})
abbrev UOpen : S.X.Opens :=
  Stacks.Divisors.puncturedSpectrum S.A
```

```lean
-- AlgebraicGeometry.LocalLefschetzSituation.U₀  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable (S : LocalLefschetzSituation.{u})
abbrev U₀ : Scheme.{u} :=
  S.U₀Open.toScheme
```

```lean
-- AlgebraicGeometry.LocalLefschetzSituation.X₀ToX  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable (S : LocalLefschetzSituation.{u})
def X₀ToX : S.X₀ ⟶ S.X :=
  Spec.map (CommRingCat.ofHom (Ideal.Quotient.mk S.principalIdeal))
```

```lean
-- AlgebraicGeometry.LocalLefschetzSituation.quotientRing  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable (S : LocalLefschetzSituation.{u})
abbrev quotientRing : Type u :=
  S.A ⧸ S.principalIdeal
```

```lean
-- CategoryTheory.SpectralSequence.Ungraded.X  (matched by name after a dot)
-- in scope where it is defined:
variable (C : Type*) [Category* C] [Abelian C] (r₀ : ℤ)
variable {C r₀} (E : Ungraded C r₀)
abbrev X (r : ℤ) (hr : r₀ ≤ r := by lia) : C := (E.page r hr).X ()
```

```lean
-- Dualizing.PowerTorsionDerivedCategory
-- in scope where it is defined:
universe u v w w' t t'
abbrev PowerTorsionDerivedCategory
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG) :=
  (derivedPowerTorsionProperty A I hI).FullSubcategory
```

6 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
