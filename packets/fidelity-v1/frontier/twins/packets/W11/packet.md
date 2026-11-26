# Packet W11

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

## Stacks Project statement (tag 072E)

```tex
\begin{lemma}
\label{lemma-cech-to-cohomology-relative-modules}
Let $f : \mathcal{U} \to \mathcal{X}$ and
$g : \mathcal{X} \to \mathcal{Y}$
be composable $1$-morphisms of categories fibred
in groupoids over $(\Sch/S)_{fppf}$. Let
$\tau \in \{Zar, \etale, smooth, syntomic, \linebreak[0] fppf\}$.
Assume
\begin{enumerate}
\item $\mathcal{F}$ is an object of
$\textit{Mod}(\mathcal{X}_\tau, \mathcal{O}_\mathcal{X})$,
\item for every object $x$ of $\mathcal{X}$ there exists a covering
$\{x_i \to x\}$ in $\mathcal{X}_\tau$ such that each $x_i$ is isomorphic
to $f(u_i)$ for some object $u_i$ of $\mathcal{U}$,
\item the category $\mathcal{U}$ has equalizers, and
\item the functor $f$ is faithful.
\end{enumerate}
Then there is a first quadrant spectral sequence in
$\textit{Mod}(\mathcal{Y}_\tau, \mathcal{O}_\mathcal{Y})$
$$
E_1^{p, q} = R^q(g \circ f_p)_*f_p^{-1}\mathcal{F}
\Rightarrow
R^{p + q}g_*\mathcal{F}
$$
where all higher direct images are computed in the $\tau$-topology.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 072E (2)

### Declaration 1

In scope:

```lean
namespace Stacks.RelativeCech
open AlgebraicGeometry CategoryTheory CategoryTheory.Limits
attribute [local instance] Stack.hasSheafify_associatedTopology_of_essentiallySmall
  Stack.wEqualsLocallyBijective_associatedTopology_of_essentiallySmall
universe u v₁ v₂ v₃ w₁ w₂ w₃ a
variable (B : AlgebraicGeometry.BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
  {𝒰 : Type v₁} [Category.{w₁} 𝒰] {𝒳 : Type v₂} [Category.{w₂} 𝒳]
  {𝒴 : Type v₃} [Category.{w₃} 𝒴]
  (p : 𝒰 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (q : 𝒳 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (r : 𝒴 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (f : 𝒰 ⥤ 𝒳) (g : 𝒳 ⥤ 𝒴) (τ : AlgebraicGeometry.SiteKind)
  (hp : p.IsFiberedInGroupoids) (hq : q.IsFiberedInGroupoids) (hr : r.IsFiberedInGroupoids)
  (hf : p.IsFibredOneMorphism q f) (hg : q.IsFibredOneMorphism r g)
```

```lean
@[stacks 072E]
public theorem nonempty_modulePushforwardSpectralSequenceData
    [f.Faithful] [HasEqualizers 𝒰]
    (hcover : ∀ x : 𝒳, ∃ R : Presieve x,
      Sieve.generate R ∈ AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ x ∧
        ∀ ⦃y : 𝒳⦄ (k : y ⟶ x), R k → ∃ z : 𝒰, Nonempty (y ≅ f.obj z))
    (𝓕 : SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (moduleRingSheaf B S hS q hq τ)) :
    Nonempty (ModulePushforwardSpectralSequenceData.{u, v₁, v₂, v₃, w₁, w₂, w₃, a}
      B S hS p q r f g τ hp hq hr hf hg 𝓕)
```

### Declaration 2

In scope:

```lean
namespace Stacks.RelativeCech
open AlgebraicGeometry CategoryTheory CategoryTheory.Limits
open ZeroObject
universe u v₁ v₂ v₃ w₁ w₂ w₃ a
variable (B : AlgebraicGeometry.BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
  {𝒰 : Type v₁} [Category.{w₁} 𝒰] {𝒳 : Type v₂} [Category.{w₂} 𝒳]
  {𝒴 : Type v₃} [Category.{w₃} 𝒴]
  (p : 𝒰 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (q : 𝒳 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (r : 𝒴 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (f : 𝒰 ⥤ 𝒳) (g : 𝒳 ⥤ 𝒴) (τ : AlgebraicGeometry.SiteKind)
  (hp : p.IsFiberedInGroupoids) (hq : q.IsFiberedInGroupoids) (hr : r.IsFiberedInGroupoids)
  (hf : p.IsFibredOneMorphism q f) (hg : q.IsFibredOneMorphism r g)
```

```lean
@[stacks 072E]
public theorem exists_modulePushforwardSpectralSequenceData
    [f.Faithful] [HasEqualizers 𝒰]
    (hcover : ∀ x : 𝒳, ∃ R : Presieve x,
      Sieve.generate R ∈ AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ x ∧
        ∀ ⦃y : 𝒳⦄ (k : y ⟶ x), R k → ∃ z : 𝒰, Nonempty (y ≅ f.obj z))
    (hRightAdjoint : ∀ n : ℕ, (PresheafOfModules.pushforward.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}
      (AlgebraicGeometry.Stack.ringStructureSheafCoreHom B S hS
        (Tuple.projection q f n ⋙ q) q (Tuple.projection q f n) (B.baseTopology τ)
        (tupleProjection_comp_isFiberedInGroupoids B S hS p q f hp hq hf n) hq rfl
        (B.baseTopology_le_topology τ)).hom).IsRightAdjoint)
    [∀ (n : ℕ) (G : (Tuple q f n)ᵒᵖ ⥤ AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}),
      (Tuple.projection q f n).op.HasPointwiseLeftKanExtension G]
    [HasSheafify (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ)
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [(AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ).WEqualsLocallyBijective
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [HasSheafify (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS r τ)
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [(AlgebraicGeometry.BigFppfOver.associatedTopology B S hS r τ).WEqualsLocallyBijective
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [∀ n : ℕ, HasSheafify (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS
      (Tuple.projection q f n ⋙ q) τ) AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [∀ n : ℕ, (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS
      (Tuple.projection q f n ⋙ q) τ).WEqualsLocallyBijective
        AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [∀ n : ℕ, EnoughInjectives (SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}
      (moduleRingSheaf B S hS (Tuple.projection q f n ⋙ q)
        (tupleProjection_comp_isFiberedInGroupoids B S hS p q f hp hq hf n) τ))]
    [EnoughInjectives (SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (moduleRingSheaf B S hS q hq τ))]
    (𝓕 : SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (moduleRingSheaf B S hS q hq τ)) :
    Nonempty (ModulePushforwardSpectralSequenceData.{u, v₁, v₂, v₃, w₁, w₂, w₃, a}
      B S hS p q r f g τ hp hq hr hf hg 𝓕)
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
-- AlgebraicGeometry.BigFppfOver.associatedTopology
-- in scope where it is defined:
universe u v w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev associatedTopology {𝒳 : Type v} [Category.{w} 𝒳]
    (p : 𝒳 ⥤ BigFppfOver B S hS) (τ : SiteKind) : GrothendieckTopology 𝒳 :=
  p.inheritedTopology (baseOverTopology B S hS τ)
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
-- AlgebraicGeometry.SiteKind
-- in scope where it is defined:
universe u v w
public inductive SiteKind where
  
  | zariski
  
  | etale
  
  | smooth
  
  | syntomic
  
  | fppf
```

```lean
-- AlgebraicGeometry.Stack.ringStructureSheafCoreHom
-- in scope where it is defined:
universe u v₁ v₂ w₁ w₂ t
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
  {𝒳 : Type v₁} [Category.{w₁} 𝒳] {𝒴 : Type v₂} [Category.{w₂} 𝒴]
  (p : 𝒳 ⥤ BigFppfOver B S hS) (q : 𝒴 ⥤ BigFppfOver B S hS) (F : 𝒳 ⥤ 𝒴)
  (τ : GrothendieckTopology B.Schemes)
noncomputable def ringStructureSheafCoreHom
    (hp : p.IsFiberedInGroupoids) (hq : q.IsFiberedInGroupoids) (hcomp : F ⋙ q = p)
    (hτ : τ ≤ B.topology) :
    letI : p.IsFibered := hp.isFibered
    letI : q.IsFibered := hq.isFibered
    letI := ((hq.isFibredOneMorphism hcomp).isContinuous_and_isCocontinuous_inheritedTopology
      (τ.over (B.obj hS))).1
    ringStructureSheafCore B S hS p hp τ hτ ⟶
      (F.sheafPushforwardContinuous RingCat.{u}
        (associatedTopology B S hS p τ) (associatedTopology B S hS q τ)).obj
        (ringStructureSheafCore B S hS q hq τ hτ) := by
  let : p.IsFibered := hp.isFibered
  let : q.IsFibered := hq.isFibered
  let := ((hq.isFibredOneMorphism hcomp).isContinuous_and_isCocontinuous_inheritedTopology
    (τ.over (B.obj hS))).1
  refine eqToHom ?_
  cases hcomp
  rfl
```

```lean
-- Stacks.RelativeCech.ModulePushforwardSpectralSequenceData
-- in scope where it is defined:
universe u v₁ v₂ v₃ w₁ w₂ w₃ a
variable (B : AlgebraicGeometry.BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
  {𝒰 : Type v₁} [Category.{w₁} 𝒰] {𝒳 : Type v₂} [Category.{w₂} 𝒳]
  {𝒴 : Type v₃} [Category.{w₃} 𝒴]
  (p : 𝒰 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (q : 𝒳 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (r : 𝒴 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (f : 𝒰 ⥤ 𝒳) (g : 𝒳 ⥤ 𝒴) (τ : AlgebraicGeometry.SiteKind)
  (hp : p.IsFiberedInGroupoids) (hq : q.IsFiberedInGroupoids) (hr : r.IsFiberedInGroupoids)
  (hf : p.IsFibredOneMorphism q f) (hg : q.IsFibredOneMorphism r g)
public structure ModulePushforwardSpectralSequenceData
    [HasSheafify (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ)
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [(AlgebraicGeometry.BigFppfOver.associatedTopology B S hS q τ).WEqualsLocallyBijective
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [HasSheafify (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS r τ)
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [(AlgebraicGeometry.BigFppfOver.associatedTopology B S hS r τ).WEqualsLocallyBijective
      AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [∀ n : ℕ, HasSheafify (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS
      (Tuple.projection q f n ⋙ q) τ) AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    [∀ n : ℕ, (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS
      (Tuple.projection q f n ⋙ q) τ).WEqualsLocallyBijective
        AddCommGrpCat.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}]
    (𝓕 : SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (moduleRingSheaf B S hS q hq τ)) where
  

  enoughInjectives (n : ℕ) : EnoughInjectives (SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a}
    (moduleRingSheaf B S hS (Tuple.projection q f n ⋙ q)
      (tupleProjection_comp_isFiberedInGroupoids B S hS p q f hp hq hf n) τ))
  

  enoughInjectivesSource :
    EnoughInjectives (SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (moduleRingSheaf B S hS q hq τ))
  

  sequence : CohomologicalSpectralSequence
    (SheafOfModules.{max u v₁ w₁ v₂ w₂ v₃ w₃ a} (moduleRingSheaf B S hS r hr τ)) 1
  

  pageOneIso (i j : ℕ) :
    letI := enoughInjectives i
    letI := moduleDirectImage_additive.{u, max v₁ v₂ w₂, v₃, max w₁ w₂, w₃,
      max u v₁ w₁ v₂ w₂ v₃ w₃ a} B S hS (Tuple.projection q f i ⋙ q) r
      (tupleProjection_comp_isFiberedInGroupoids B S hS p q f hp hq hf i) hr
      (Tuple.projection q f i ⋙ g)
      (tupleProjection_comp_g_comp_eq B S hS q r f g hg i) τ
    (sequence.page 1).X ((i : ℤ), (j : ℤ)) ≅
      ((moduleDirectImage.{u, max v₁ v₂ w₂, v₃, max w₁ w₂, w₃,
          max u v₁ w₁ v₂ w₂ v₃ w₃ a} B S hS (Tuple.projection q f i ⋙ q) r
  -- (truncated)
```

```lean
-- Stacks.RelativeCech.Tuple
-- in scope where it is defined:
universe vU vX vC uU uX uC w
variable {U : Type uU} {X : Type uX} {C : Type uC}
    [Category.{vU} U] [Category.{vX} X] [Category.{vC} C]
    (p : X ⥤ C) (f : U ⥤ X)
public structure Tuple (n : ℕ) where
  
  target : X
  
  source : Fin (n + 1) → U
  
  comparison : ∀ i, f.obj (source i) ≅ target
  
  comparison_lift : ∀ i, p.IsHomLift (𝟙 (p.obj target)) (comparison i).hom
```

```lean
-- Stacks.RelativeCech.Tuple.projection
-- in scope where it is defined:
universe vU vX vC uU uX uC w
variable {U : Type uU} {X : Type uX} {C : Type uC}
    [Category.{vU} U] [Category.{vX} X] [Category.{vC} C]
    (p : X ⥤ C) (f : U ⥤ X)
public def projection (n : ℕ) : Tuple p f n ⥤ X where
  obj a := a.target
  map g := g.target
  map_id _ := rfl
  map_comp _ _ := rfl
```

```lean
-- Stacks.RelativeCech.moduleRingSheaf
-- in scope where it is defined:
universe u v w
variable (B : AlgebraicGeometry.BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public noncomputable abbrev moduleRingSheaf {𝒜 : Type v} [Category.{w} 𝒜]
    (p : 𝒜 ⥤ AlgebraicGeometry.BigFppfOver B S hS) (hp : p.IsFiberedInGroupoids)
    (τ : AlgebraicGeometry.SiteKind) :
    Sheaf (AlgebraicGeometry.BigFppfOver.associatedTopology B S hS p τ) RingCat.{u} :=
  AlgebraicGeometry.Stack.ringStructureSheafCore B S hS p hp (B.baseTopology τ)
    (B.baseTopology_le_topology τ)
```

```lean
-- AlgebraicGeometry.BigFppfSite.baseTopology  (matched by name after a dot)
-- in scope where it is defined:
universe u v w
variable (B : BigFppfSite.{u})
public def baseTopology : SiteKind → GrothendieckTopology B.Schemes
  | .zariski => B.zariskiTopology
  | .etale => B.etaleTopology
  | .smooth => B.smoothTopology
  | .syntomic => B.syntomicTopology
  | .fppf => B.topology
```

```lean
-- CategoryTheory.Functor.IsFiberedInGroupoids  (matched by name after a dot)
structure IsFiberedInGroupoids {𝒮 𝒞 : Type*} [Category 𝒮] [Category 𝒞]
    (p : 𝒮 ⥤ 𝒞) : Prop where
  


  exists_lift : ∀ {V U : 𝒞} (f : V ⟶ U) (x : 𝒮), p.obj x = U →
    ∃ (y : 𝒮) (φ : y ⟶ x), p.IsHomLift f φ
  


  unique_lift : ∀ {x y z : 𝒮} (φ : y ⟶ x) (ψ : z ⟶ x) (f : p.obj z ⟶ p.obj y),
    f ≫ p.map φ = p.map ψ → ∃! χ : z ⟶ y, p.map χ = f ∧ χ ≫ φ = ψ
```

```lean
-- CategoryTheory.Functor.IsFibredOneMorphism  (matched by name after a dot)
-- in scope where it is defined:
universe v₁ v₂ v₃ u₁ u₂ u₃
variable {𝒞 : Type u₁} [Category.{v₁} 𝒞] {𝒳 : Type u₂} [Category.{v₂} 𝒳]
  {𝒴 : Type u₃} [Category.{v₃} 𝒴]
structure IsFibredOneMorphism (p : 𝒳 ⥤ 𝒞) (q : 𝒴 ⥤ 𝒞) (G : 𝒳 ⥤ 𝒴) : Prop where
  
  comp_eq : G ⋙ q = p
  
  map_isStronglyCartesian : ∀ {R T : 𝒞} (f : R ⟶ T) {a b : 𝒳} (φ : a ⟶ b),
    p.IsStronglyCartesian f φ → q.IsStronglyCartesian f (G.map φ)
```

```lean
-- AlgebraicGeometry.BigFppfOver.baseOverTopology
-- in scope where it is defined:
universe u v w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
public abbrev baseOverTopology (τ : SiteKind) :
    GrothendieckTopology (BigFppfOver B S hS) :=
  (B.baseTopology τ).over (B.obj hS)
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
-- AlgebraicGeometry.Stack.associatedTopology
-- in scope where it is defined:
universe u v w
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev associatedTopology {X : Type v} [Category.{w} X] (p : X ⥤ BigFppfOver B S hS)
    (τ : GrothendieckTopology B.Schemes) : GrothendieckTopology X :=
  p.inheritedTopology (τ.over (B.obj hS))
```

```lean
-- AlgebraicGeometry.Stack.ringStructureSheafCore
-- in scope where it is defined:
universe u v w r
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
noncomputable def ringStructureSheafCore {X : Type v} [Category.{w} X]
    (p : X ⥤ BigFppfOver B S hS) (hp : p.IsFiberedInGroupoids)
    (τ : GrothendieckTopology B.Schemes) (hτ : τ ≤ B.topology) :
    Sheaf (associatedTopology B S hS p τ) RingCat.{u} := by
  let J := τ.over (B.obj hS)
  have hId : (𝟭 (BigFppfOver B S hS)).inheritedTopology J ≤ J :=
    Precoverage.toGrothendieck_le_iff_le_toPrecoverage.2 fun _ _ hR => by simpa using hR.2
  let Oid : Sheaf ((𝟭 (BigFppfOver B S hS)).inheritedTopology J) RingCat.{u} :=
    ⟨(baseRingStructureSheaf B S hS τ hτ).obj,
      (baseRingStructureSheaf B S hS τ hτ).property.of_le hId⟩
  letI : p.IsFibered := hp.isFibered
  letI : (𝟭 (BigFppfOver B S hS)).IsFibered :=
    Functor.isFiberedInGroupoids_id.isFibered
  letI := ((Functor.isFibredOneMorphism_id p).isContinuous_and_isCocontinuous_inheritedTopology
    J).1
  exact ⟨p.op ⋙ Oid.obj, p.op_comp_isSheaf _ _ Oid⟩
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
-- Stacks.RelativeCech.moduleDirectImage
-- in scope where it is defined:
universe u v₁ v₂ w₁ w₂ t
variable (B : AlgebraicGeometry.BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
  {𝒜 : Type v₁} [Category.{w₁} 𝒜] {ℬ : Type v₂} [Category.{w₂} ℬ]
  (p : 𝒜 ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (q : ℬ ⥤ AlgebraicGeometry.BigFppfOver B S hS)
  (hp : p.IsFiberedInGroupoids) (hq : q.IsFiberedInGroupoids)
  (F : 𝒜 ⥤ ℬ) (hF : F ⋙ q = p) (τ : AlgebraicGeometry.SiteKind)
public noncomputable def moduleDirectImage :
    SheafOfModules.{max v₁ w₂ t}
        (moduleRingSheaf B S hS p hp τ) ⥤
      SheafOfModules.{max v₁ w₂ t}
        (moduleRingSheaf B S hS q hq τ) :=
  letI : p.IsFibered := hp.isFibered
  letI : q.IsFibered := hq.isFibered
  letI := ((hq.isFibredOneMorphism hF).isContinuous_and_isCocontinuous_inheritedTopology
    (AlgebraicGeometry.BigFppfOver.baseOverTopology B S hS τ)).1
  letI := ((hq.isFibredOneMorphism hF).isContinuous_and_isCocontinuous_inheritedTopology
    (AlgebraicGeometry.BigFppfOver.baseOverTopology B S hS τ)).2
  SheafOfModules.directImageOfEq.{u, max v₁ w₂ t} F _ _ _
    (ringStructureSheafCore_eq_pushforward B S hS p q hp hq F hF τ)
```

```lean
-- AlgebraicGeometry.BigEtaleSite.Contains  (matched by name after a dot)
-- in scope where it is defined:
universe u
public abbrev Contains (B : BigEtaleSite.{u}) (X : AlgebraicGeometry.Scheme.{u}) : Prop :=
  X.size < B.cutoff
```

25 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
