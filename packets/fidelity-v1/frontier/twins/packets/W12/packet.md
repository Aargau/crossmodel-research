# Packet W12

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

## Stacks Project statement (tag 0803)

```tex
\begin{lemma}
\label{lemma-closed-subscheme-proj-finite-type}
Let $S$ be a quasi-compact and quasi-separated scheme.
Let $\mathcal{A}$ be a quasi-coherent graded $\mathcal{O}_S$-algebra.
Let $p : X = \underline{\text{Proj}}_S(\mathcal{A}) \to S$ be the relative
Proj of $\mathcal{A}$. Let $i : Z \to X$ be a closed subscheme.
Let $U \subset S$ be an open. Assume that
\begin{enumerate}
\item $p$ is quasi-compact,
\item $i$ of finite presentation,
\item $U \cap p(i(Z)) = \emptyset$,
\item $U$ is quasi-compact,
\item $\mathcal{A}_n$ is a finite type $\mathcal{O}_S$-module for all $n$.
\end{enumerate}
Then there exists a $d > 0$ and a quasi-coherent finite type
$\mathcal{O}_S$-submodule $\mathcal{F} \subset \mathcal{A}_d$ with (a)
$Z = \underline{\text{Proj}}_S(\mathcal{A}/\mathcal{F}\mathcal{A})$
and (b) the support of $\mathcal{A}_d/\mathcal{F}$ is disjoint from $U$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0803 (2)

### Declaration 1

In scope:

```lean
namespace Stacks.AlgebraicGeometry.RelativeProjGradedIdeal
open CategoryTheory CategoryTheory.Limits AlgebraicGeometry TopologicalSpace Opposite
open Stacks.AlgebraicGeometry.RelativeProj
open Stacks.AlgebraicGeometry.RelativeProjBridge
open Stacks.AlgebraicGeometry.RelativeProjMapDomain
open Stacks.AlgebraicGeometry.RelativeProjTwists
universe u
attribute [local instance_reducible] AlgebraicGeometry.Scheme.Modules
variable {S : Scheme.{u}} (A : SheafGradedAlgebra S)
variable (D : TwistData A) {Z : Scheme.{u}} (i : Z ⟶ (relativeProj A).scheme)
```

```lean
@[stacks 0803]
theorem exists_finiteType_presentation_supp (U : S.Opens)
    [CompactSpace S] [QuasiSeparatedSpace S] [IsClosedImmersion i]
    [QuasiCompact (relativeProj A).toBase]
    (hi : AlgebraicGeometry.FinitePresentation i)
    (hU : (U : Set S) ∩ Set.range (i ≫ (relativeProj A).toBase).base = ∅)
    (hUc : IsCompact (U : Set S))
    (hA : ∀ n : ℕ, SheafOfModules.IsFiniteType.{u, u, u} (A.piece (n : ℤ))) :
    ∃ d : ℕ, 0 < d ∧ ∃ ℱ : (A.piece (d : ℤ)).Submodule,
      ℱ.toSheafOfModules.IsQuasicoherent ∧
        SheafOfModules.IsFiniteType.{u, u, u} ℱ.toSheafOfModules ∧
          (U : Set S) ∩ (⟨(cokernel ℱ.ι).val, (cokernel ℱ.ι).isSheaf⟩ :
              RingedSpace.ModuleSheaf.{u} S.toRingedSpace).supp = ∅ ∧
            Nonempty (DegreeQuotientPresentation A i ℱ)
```

### Declaration 2

In scope:

```lean
namespace Stacks.AlgebraicGeometry.RelativeProjTwists
open CategoryTheory CategoryTheory.Limits AlgebraicGeometry TopologicalSpace Opposite
open Stacks.AlgebraicGeometry.RelativeProj
open Stacks.AlgebraicGeometry.RelativeProjBridge
open Stacks.AlgebraicGeometry.RelativeProjGradedIdeal
attribute [local instance_reducible] AlgebraicGeometry.Scheme.Modules
universe u
variable {S : Scheme.{u}}
```

```lean
@[stacks 0803]
public theorem exists_finiteType_presentation_supp (A : SheafGradedAlgebra S) {Z : Scheme.{u}}
    (i : Z ⟶ (relativeProj A).scheme) (U : S.Opens)
    [CompactSpace S] [QuasiSeparatedSpace S] [IsClosedImmersion i]
    [QuasiCompact (relativeProj A).toBase]
    (hi : AlgebraicGeometry.FinitePresentation i)
    (hU : (U : Set S) ∩ Set.range (i ≫ (relativeProj A).toBase).base = ∅)
    (hUc : IsCompact (U : Set S))
    (hA : ∀ n : ℕ, SheafOfModules.IsFiniteType.{u, u, u} (A.piece (n : ℤ))) :
    ∃ d : ℕ, 0 < d ∧ ∃ ℱ : (A.piece (d : ℤ)).Submodule,
      ℱ.toSheafOfModules.IsQuasicoherent ∧
        SheafOfModules.IsFiniteType.{u, u, u} ℱ.toSheafOfModules ∧
          (U : Set S) ∩ (⟨(cokernel ℱ.ι).val, (cokernel ℱ.ι).isSheaf⟩ :
              RingedSpace.ModuleSheaf.{u} S.toRingedSpace).supp = ∅ ∧
            Nonempty (DegreeQuotientPresentation A i ℱ)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- AlgebraicGeometry.FinitePresentation
-- in scope where it is defined:
universe u
public abbrev FinitePresentation {X S : Scheme.{u}} (f : X ⟶ S) : Prop :=
  LocallyOfFinitePresentation f ∧ QuasiCompact f ∧ QuasiSeparated f
```

```lean
-- AlgebraicGeometry.RingedSpace.ModuleSheaf
-- in scope where it is defined:
universe u
structure ModuleSheaf (X : RingedSpace.{u, u}) where
  
  toPresheaf : PresheafOfModules.{u} X.presheafRing
  
  isSheaf : TopCat.Presheaf.IsSheaf (X := X.carrier) toPresheaf.presheaf
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProjGradedIdeal.DegreeQuotientPresentation
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}}
public structure DegreeQuotientPresentation (A : SheafGradedAlgebra S) {Z : Scheme.{u}}
    (i : Z ⟶ (relativeProj A).scheme) {d : ℕ} (ℱ : (A.piece (d : ℤ)).Submodule)
    extends GradedQuotientPresentation A i where
  
  kernel : IsQuotientByDegreeSubmodule A ℱ hom
```

```lean
-- AlgebraicGeometry.RingedSpace.ModuleSheaf.supp  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {X : AlgebraicGeometry.RingedSpace.{u, u}}
noncomputable def supp (F : ModuleSheaf X) : Set X.carrier :=
  {x | ∃ a : F.abPresheaf.stalk x, a ≠ 0}
```

```lean
-- AssociatedGraded.piece  (matched by name after a dot)
-- in scope where it is defined:
variable {A M : Type*} [CommRing A] [AddCommGroup M] [Module A M]
abbrev piece (I : Ideal A) (n : ℕ) : Type _ :=
  (power (M := M) I n) ⧸ (power (M := M) I (n + 1)).comap
    (Submodule.subtype (power (M := M) I n))
```

```lean
-- SheafOfModules.supp  (matched by name after a dot)
-- in scope where it is defined:
universe u
noncomputable def supp {X : TopCat.{u}} {R : TopCat.Sheaf RingCat.{u} X}
    (F : SheafOfModules.{u} R) : Set X :=
  {x | ∃ a : (show TopCat.Presheaf Ab.{u} X from F.val.presheaf).stalk x, a ≠ 0}
```

```lean
-- Stacks.AlgebraicGeometry.Coherator.val  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {X : Scheme.{u}}
variable (F : X.Modules) [F.IsQuasicoherent]
  (N : ∀ U : X.affineOpens, Submodule Γ(X, U.1) Γ(F, U.1)) (hN : IsCompatible F N)
def val {W : X.Opens} (z : Γ(gabberModule F N hN, W)) : Γ(F, W) :=
  (show ↥(localSections F N W) from z).1
```

```lean
-- Stacks.AlgebraicGeometry.NonnegTruncation.piece  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}}
variable (A : SheafOfModules.GradedAlgebra.{u, u} S.ringCatSheaf)
def piece : ℤ → SheafOfModules.{u} S.ringCatSheaf
  | .ofNat n => A.piece (.ofNat n)
  | .negSucc _ => 0
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProj.GradedAlgebra.toBase  (matched by name after a dot)
-- in scope where it is defined:
universe u w w'
variable {S : Scheme.{u}} (𝒜 : GradedAlgebra S)
public def toBase (U : S.AffineZariskiSite) : 𝒜.projOver U ⟶ S :=
  Proj.toSpecZero (𝒜.grading U) ≫ Spec.map (𝒜.strZero U) ≫ U.2.fromSpec
```

```lean
-- Stacks.AlgebraicGeometry.TorsionQuasicoherent.val  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {X : Scheme.{u}}
variable [IsIntegral X] (F : X.Modules) [F.IsQuasicoherent]
noncomputable def val {W : X.Opens} (z : Γ(torsionModule F, W)) : Γ(F, W) :=
  z.1
```

```lean
-- Stacks.NonvanishingSpelling.toSheafOfModules  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable (X : Scheme.{u}) (M : X.Modules)
abbrev toSheafOfModules : SheafOfModules.{u} (_root_.structureSheaf X.toRingedSpace.sheaf) := M
```

```lean
-- Stacks.RelativeProj.Data.toBase  (matched by name after a dot)
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}} {A σ : S.affineOpens → Type u} [∀ U, CommRing (A U)]
  [∀ U, SetLike (σ U) (A U)] [∀ U, AddSubgroupClass (σ U) (A U)]
  (𝒜 : ∀ U, ℕ → σ U) [∀ U, GradedRing (𝒜 U)]
variable {𝒜} (d : Data 𝒜)
def toBase : d.relativeProj ⟶ S := d.gluingData.toBase
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProj.relativeProj  (possible match)
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}} (A : SheafGradedAlgebra S)
public def relativeProj : RelativeProjData A where
  scheme := RelativeProjGlue.relativeProj A.toGradedAlgebra
  toBase := RelativeProjGlue.relativeProjToBase A.toGradedAlgebra
  chart U hU := RelativeProjGlue.chart A.toGradedAlgebra ⟨U, hU⟩
  chart_isPullback U hU := (RelativeProjGlue.isPullback_chart A.toGradedAlgebra ⟨U, hU⟩).flip
  chart_transition U V h hU hV :=
    RelativeProjGeneral.transition_comp_chart_of_le_opens A.toGradedAlgebra
      (U := ⟨U, hU⟩) (V := ⟨V, hV⟩) h _
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProjBridge.SheafGradedAlgebra  (possible match)
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}}
public structure SheafGradedAlgebra (S : Scheme.{u}) where
  
  piece : ℤ → S.Modules
  
  mul (i j : ℤ) : SheafBilinearMap (piece i) (piece j) (piece (i + j))
  
  one (U : S.Opens) : Γ(piece 0, U)
  
  one_res {U V : S.Opens} (h : U ≤ V) :
    (piece 0).presheaf.map (homOfLE h).op (one V) = one U
  
  mul_assoc (i j k : ℤ) (U : S.Opens) (a : Γ(piece i, U)) (b : Γ(piece j, U))
      (c : Γ(piece k, U)) :
    HEq ((mul (i + j) k).app U ((mul i j).app U a b) c)
      ((mul i (j + k)).app U a ((mul j k).app U b c))
  
  one_mul (i : ℤ) (U : S.Opens) (a : Γ(piece i, U)) :
    HEq ((mul 0 i).app U (one U) a) a
  
  mul_one (i : ℤ) (U : S.Opens) (a : Γ(piece i, U)) :
    HEq ((mul i 0).app U a (one U)) a
  
  mul_comm (i j : ℤ) (U : S.Opens) (a : Γ(piece i, U)) (b : Γ(piece j, U)) :
    HEq ((mul i j).app U a b) ((mul j i).app U b a)
  
  negative_isZero (n : ℤ) (hn : n < 0) : IsZero (piece n)
  
  isQuasicoherent (n : ℤ) : (piece n).IsQuasicoherent
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProjTwists.TwistData  (possible match)
-- in scope where it is defined:
universe u w
variable {S : Scheme.{u}} (A : SheafGradedAlgebra S)
variable {A}
variable (A)
public structure TwistData where
  
  algebra : SchemeGradedAlgebra (relativeProj A).scheme
  
  isQuasicoherent (n : ℤ) : (algebra.piece n).IsQuasicoherent
  
  mul_comm (i j : ℤ) (V : (relativeProj A).scheme.Opensᵒᵖ)
      (a : (algebra.piece i).val.obj V) (b : (algebra.piece j).val.obj V) :
    HEq ((algebra.mul i j).app V a b) ((algebra.mul j i).app V b a)
  
  chartData : ChartData A algebra
  
  isGradedChartIso : IsGradedChartIso chartData
  
  ψ (n : ℕ) : A.piece (n : ℤ) ⟶
    (Scheme.Modules.pushforward (relativeProj A).toBase).obj (algebra.piece (n : ℤ))
  
  ψ_one (U : S.Opens) :
    (ψ 0).val.app (op U) (A.one U) =
      algebra.one.eval (op ((relativeProj A).toBase ⁻¹ᵁ U))
  
  ψ_mul (U : S.Opens) (n m : ℕ) (a : A.sectionPieces U n) (b : A.sectionPieces U m) :
    HEq
      ((ψ (n + m)).val.app (op U)
        ((Int.natCast_add n m).symm ▸ (A.mul (n : ℤ) (m : ℤ)).app U a b))
      ((algebra.mul (n : ℤ) (m : ℤ)).app
        (op ((relativeProj A).toBase ⁻¹ᵁ U))
          ((ψ n).val.app (op U) a) ((ψ m).val.app (op U) b))
  

  ψ_chart (U : S.Opens) (hU : IsAffineOpen U) (n : ℕ) (a : A.sectionPieces U n) :
    letI := chartData.chart_isOpenImmersion U hU
    chartData.mapSection U hU (n : ℤ) ⊤
      (degreeSection (A.grading U) n
        ⟨DirectSum.of (A.sectionPieces U) n a, A.of_mem_grading U a⟩) =
      (chartData.chart_range U hU).symm ▸ ((ψ n).val.app (op U) a)
```

```lean
-- AssociatedGraded.power
-- in scope where it is defined:
variable {A M : Type*} [CommRing A] [AddCommGroup M] [Module A M]
def power (I : Ideal A) (n : ℕ) : Submodule A M := I ^ n • ⊤
```

```lean
-- SheafOfModules.GradedAlgebra
-- in scope where it is defined:
universe w t a m p v u
variable {C : Type u} [Category.{v} C] {J : GrothendieckTopology C} {R : Sheaf J RingCat.{t}}
structure GradedAlgebra (R : Sheaf J RingCat.{t}) where
  
  piece : ℤ → SheafOfModules.{a} R
  
  mul (i j : ℤ) : BilinearMap (piece i) (piece j) (piece (i + j))
  
  one : (piece 0).sections
  
  mul_assoc (i j k : ℤ) (U : Cᵒᵖ) (x : (piece i).val.obj U) (y : (piece j).val.obj U)
      (z : (piece k).val.obj U) :
    HEq ((mul (i + j) k).app U ((mul i j).app U x y) z)
      ((mul i (j + k)).app U x ((mul j k).app U y z))
  
  one_mul (i : ℤ) (U : Cᵒᵖ) (x : (piece i).val.obj U) :
    HEq ((mul 0 i).app U (one.eval U) x) x
  
  mul_one (i : ℤ) (U : Cᵒᵖ) (x : (piece i).val.obj U) :
    HEq ((mul i 0).app U x (one.eval U)) x
```

```lean
-- Stacks.AlgebraicGeometry.Coherator.gabberModule
-- in scope where it is defined:
universe u
variable {X : Scheme.{u}}
variable (F : X.Modules) [F.IsQuasicoherent]
  (N : ∀ U : X.affineOpens, Submodule Γ(X, U.1) Γ(F, U.1)) (hN : IsCompatible F N)
def gabberModule : X.Modules := (sheafSubmodule F N hN).toSheafOfModules
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProj.GradedAlgebra
-- in scope where it is defined:
universe u w w'
public structure GradedAlgebra (S : Scheme.{u}) where
  
  ring : S.AffineZariskiSite → CommRingCat.{u}
  
  grading (U : S.AffineZariskiSite) : ℕ → AddSubgroup (ring U)
  
  gradedRing (U : S.AffineZariskiSite) : GradedRing (grading U)
  
  str (U : S.AffineZariskiSite) : Γ(S, U.toOpens) ⟶ ring U
  
  str_mem (U : S.AffineZariskiSite) (r : Γ(S, U.toOpens)) : str U r ∈ grading U 0
  
  res {U V : S.AffineZariskiSite} (h : U.toOpens ≤ V.toOpens) : grading V →+*ᵍ grading U
  
  res_id (U : S.AffineZariskiSite) : res (le_refl U.toOpens) = GradedRingHom.id (grading U)
  
  res_comp {U V W : S.AffineZariskiSite} (hUV : U.toOpens ≤ V.toOpens)
      (hVW : V.toOpens ≤ W.toOpens) :
    res (hUV.trans hVW) = (res hUV).comp (res hVW)
  
  res_str {U V : S.AffineZariskiSite} (h : U.toOpens ≤ V.toOpens) (r : Γ(S, V.toOpens)) :
    res h (str V r) = str U (S.presheaf.map (homOfLE h).op r)
  

  isLocalization (U : S.AffineZariskiSite) (f : Γ(S, U.toOpens)) :
    letI : Algebra (ring U) (ring (U.basicOpen f)) :=
      (res (S.basicOpen_le f)).toRingHom.toAlgebra
    IsLocalization.Away (str U f) (ring (U.basicOpen f))
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProj.RelativeProjData
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}} (A : SheafGradedAlgebra S)
public structure RelativeProjData where
  
  scheme : Scheme.{u}
  
  toBase : scheme ⟶ S
  
  chart (U : S.Opens) (hU : IsAffineOpen U) :
    AlgebraicGeometry.Proj (A.grading U) ⟶ scheme
  
  chart_isPullback (U : S.Opens) (hU : IsAffineOpen U) :
    IsPullback (chart U hU) (projInclusionToOpen A U hU) toBase U.ι
  
  chart_transition (U V : S.Opens) (h : U ≤ V) (hU : IsAffineOpen U) (hV : IsAffineOpen V) :
    projInclusionMap A U V h hU hV ≫ chart V hV = chart U hU
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProjBridge.SheafBilinearMap
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}}
public structure SheafBilinearMap (M N P : S.Modules) where
  
  app (U : S.Opens) : Γ(M, U) →+ Γ(N, U) →+ Γ(P, U)
  
  map_smul_left (U : S.Opens) (r : Γ(S, U)) (x : Γ(M, U)) (y : Γ(N, U)) :
    app U (r • x) y = r • app U x y
  
  map_smul_right (U : S.Opens) (r : Γ(S, U)) (x : Γ(M, U)) (y : Γ(N, U)) :
    app U x (r • y) = r • app U x y
  
  naturality {U V : S.Opens} (h : U ≤ V) (x : Γ(M, V)) (y : Γ(N, V)) :
    P.presheaf.map (homOfLE h).op (app V x y) =
      app U (M.presheaf.map (homOfLE h).op x) (N.presheaf.map (homOfLE h).op y)
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProjGlue.chart
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}} (𝒜 : GradedAlgebra S)
public abbrev chart (U : S.AffineZariskiSite) : 𝒜.projOver U ⟶ relativeProj 𝒜 :=
  colimit.ι (relativeGluingData 𝒜).functor U
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProjGlue.relativeProj
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}} (𝒜 : GradedAlgebra S)
public abbrev relativeProj : Scheme.{u} := (relativeGluingData 𝒜).glued
```

```lean
-- Stacks.AlgebraicGeometry.RelativeProjGlue.relativeProjToBase
-- in scope where it is defined:
universe u
variable {S : Scheme.{u}} (𝒜 : GradedAlgebra S)
public abbrev relativeProjToBase : relativeProj 𝒜 ⟶ S := (relativeGluingData 𝒜).toBase
```

47 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
