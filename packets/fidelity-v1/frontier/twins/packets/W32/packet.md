# Packet W32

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

## Stacks Project statement (tag 0GBD)

```tex
\begin{lemma}
\label{lemma-base-change-property-morphisms}
Let $S$ be a scheme. Let $P$ be a local property of morphisms of
$\textit{WAdm}^{count}$ which is stable under base change.
Let $f : X \to Y$ and $g : Z \to Y$ be morphisms of locally countably indexed
formal algebraic spaces over $S$. If $f$ satisfies the equivalent conditions of
Lemma \ref{lemma-property-defines-property-morphisms}
then so does $\text{pr}_2 : X \times_Y Z \to Z$.
\end{lemma}
```

### Statements it refers to

`formal-spaces-lemma-property-defines-property-morphisms`:

```tex
\begin{lemma}
\label{lemma-property-defines-property-morphisms}
Let $S$ be a scheme. Let $f : X \to Y$ be a morphism of
locally countably indexed formal algebraic spaces over $S$.
Let $P$ be a local property of morphisms of $\textit{WAdm}^{count}$.
The following are equivalent
\begin{enumerate}
\item for every commutative diagram
$$
\xymatrix{
U \ar[d] \ar[r] & V \ar[d] \\
X \ar[r] & Y
}
$$
with $U$ and $V$ affine formal algebraic spaces, $U \to X$ and $V \to Y$
representable by algebraic spaces and \'etale, the morphism $U \to V$
corresponds to a morphism of $\textit{WAdm}^{count}$ with property $P$,
\item there exists a covering $\{Y_j \to Y\}$ as in
Definition \ref{definition-formal-algebraic-space} and for each $j$
a covering $\{X_{ji} \to Y_j \times_Y X\}$ as in
Definition \ref{definition-formal-algebraic-space}
such that each $X_{ji} \to Y_j$  corresponds
to a morphism of $\textit{WAdm}^{count}$ with property $P$, and
\item there exist a covering $\{X_i \to X\}$ as in
Definition \ref{definition-formal-algebraic-space}
and for each $i$ a factorization $X_i \to Y_i \to Y$ where $Y_i$
is an affine formal algebraic space, $Y_i \to Y$ is representable
by algebraic spaces and \'etale, and $X_i \to Y_i$ corresponds
to a morphism of $\textit{WAdm}^{count}$ with property $P$.
\end{enumerate}
\end{lemma}
```

`formal-spaces-definition-formal-algebraic-space`:

```tex
\begin{definition}
\label{definition-formal-algebraic-space}
Let $S$ be a scheme. We say a sheaf $X$ on $(\Sch/S)_{fppf}$ is a
{\it formal algebraic space} if there exist a family of maps
$\{X_i \to X\}_{i \in I}$ of sheaves such that
\begin{enumerate}
\item $X_i$ is an affine formal algebraic space,
\item $X_i \to X$ is representable by algebraic spaces and \'etale,
\item $\coprod X_i \to X$ is surjective as a map of sheaves
\end{enumerate}
and $X$ satisfies a set theoretic condition
(see Remark \ref{remark-set-theoretic}). A
{\it morphism of formal algebraic spaces}
over $S$ is a map of sheaves.
\end{definition}
```

### Terms it uses, as the same chapter defines them

"stable under base change":

```tex
\begin{situation}
\label{situation-base-change-local-property}
Let $P$ be a local property of morphisms of $\textit{WAdm}^{count}$, see
Situation \ref{situation-local-property}. We say $P$ is {\it stable under
base change} if given $B \to A$ and $B \to C$ in $\textit{WAdm}^{count}$
we have $P(B \to A) \Rightarrow P(C \to A \widehat{\otimes}_B C)$.
This makes sense as $A \widehat{\otimes}_B C$ is an object of
$\textit{WAdm}^{count}$ by Lemma \ref{lemma-completed-tensor-product}.
\end{situation}
```

"local property":

```tex
\begin{remark}[Variant for Noetherian]
\label{remark-variant-Noetherian}
Let $P$ be a property of morphisms of $\textit{WAdm}^{Noeth}$.
We say $P$ is a {\it local property} if axioms
(\ref{item-axiom-1}), (\ref{item-axiom-2}), (\ref{item-axiom-3}),
of Situation \ref{situation-local-property}
hold for morphisms of $\textit{WAdm}^{Noeth}$. In exactly the same way
we obtain a variant of Lemma \ref{lemma-property-defines-property-morphisms}
for morphisms between locally Noetherian formal algebraic spaces over $S$.
\end{remark}
```

"locally countably indexed":

```tex
\begin{definition}
\label{definition-types-formal-algebraic-spaces}
Let $S$ be a scheme. Let $X$ be a formal algebraic space over $S$.
We say $X$ is
{\it locally countably indexed},
{\it locally countably indexed and classical},
{\it locally weakly adic},
{\it locally adic*}, or
{\it locally Noetherian}
if the equivalent conditions of Lemma \ref{lemma-type-local}
hold for the corresponding property.
\end{definition}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0GBD (3)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.FormalSpace
open CategoryTheory CategoryTheory.Limits
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
```

```lean
@[stacks 0GBD]
theorem hasProperty_pullback_snd_of_isLocallyCountablyIndexed
    (P : ∀ {R₁ R₂ : Type u} [CommRing R₁] [TopologicalSpace R₁] [IsTopologicalRing R₁]
      [CommRing R₂] [TopologicalSpace R₂] [IsTopologicalRing R₂], (R₁ →+* R₂) → Prop)
    (hP : TopologicalRing.IsStableUnderBaseChange.{u} P)
    (hsrc : PropertyIsInvariantUnderSourceIso.{u}
      TopologicalRing.IsCountablyWeaklyAdmissible P)
    (htgt : PropertyIsInvariantUnderTargetIsoOn.{u}
      TopologicalRing.IsCountablyWeaklyAdmissible P)
    {X Y Z : FppfSheaf B S hS} (f : X ⟶ Y) (g : Z ⟶ Y)
    (hX : IsLocallyCountablyIndexed B S hS X) (hY : IsLocallyCountablyIndexed B S hS Y)
    (hZ : IsLocallyCountablyIndexed B S hS Z)
    (hf : HasPropertyOnEveryAffineEtaleDiagram B S hS
      TopologicalRing.IsCountablyWeaklyAdmissible P f) :
    IsLocallyCountablyIndexed B S hS (pullback f g) ∧
      HasPropertyOnEveryAffineEtaleDiagram B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
        (pullback.snd f g) ∧
      HasPropertyAfterTargetCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
        (pullback.snd f g) ∧
      HasPropertyAfterSourceCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
        (pullback.snd f g)
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 0GBD]
theorem hasProperty_pullback_snd_of_isLocalUpToIso_of_isLocallyCountablyIndexed
    (P : ∀ {R₁ R₂ : Type u} [CommRing R₁] [TopologicalSpace R₁] [IsTopologicalRing R₁]
      [CommRing R₂] [TopologicalSpace R₂] [IsTopologicalRing R₂], (R₁ →+* R₂) → Prop)
    (hloc : TopologicalRing.PropertyIsLocalUpToIso.{u} P)
    (hP : TopologicalRing.IsStableUnderBaseChange.{u} P)
    {X Y Z : FppfSheaf B S hS} (f : X ⟶ Y) (g : Z ⟶ Y)
    (hX : IsLocallyCountablyIndexed B S hS X) (hY : IsLocallyCountablyIndexed B S hS Y)
    (hZ : IsLocallyCountablyIndexed B S hS Z)
    (hf : HasPropertyOnEveryAffineEtaleDiagram B S hS
      TopologicalRing.IsCountablyWeaklyAdmissible P f) :
    IsLocallyCountablyIndexed B S hS (pullback f g) ∧
      HasPropertyOnEveryAffineEtaleDiagram B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
        (pullback.snd f g) ∧
      HasPropertyAfterTargetCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
        (pullback.snd f g) ∧
      HasPropertyAfterSourceCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
        (pullback.snd f g)
```

### Declaration 3

In scope: the same as for the previous declaration.

```lean
@[stacks 0GBD "the conditions of Stacks 0ANG for f taken as any one of them, and the \
conclusion including their equivalence for pr₂"]
theorem hasProperty_tfae_pullback_snd_of_isLocalUpToIso_of_isLocallyCountablyIndexed
    (P : ∀ {R₁ R₂ : Type u} [CommRing R₁] [TopologicalSpace R₁] [IsTopologicalRing R₁]
      [CommRing R₂] [TopologicalSpace R₂] [IsTopologicalRing R₂], (R₁ →+* R₂) → Prop)
    (hloc : TopologicalRing.PropertyIsLocalUpToIso.{u} P)
    (hP : TopologicalRing.IsStableUnderBaseChange.{u} P)
    {X Y Z : FppfSheaf B S hS} (f : X ⟶ Y) (g : Z ⟶ Y)
    (hX : IsLocallyCountablyIndexed B S hS X) (hY : IsLocallyCountablyIndexed B S hS Y)
    (hZ : IsLocallyCountablyIndexed B S hS Z)
    (hf : HasPropertyOnEveryAffineEtaleDiagram B S hS
        TopologicalRing.IsCountablyWeaklyAdmissible P f ∨
      HasPropertyAfterTargetCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P f ∨
      HasPropertyAfterSourceCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P f) :
    IsLocallyCountablyIndexed B S hS (pullback f g) ∧
      List.TFAE
        [ HasPropertyOnEveryAffineEtaleDiagram B S hS
            TopologicalRing.IsCountablyWeaklyAdmissible P (pullback.snd f g),
          HasPropertyAfterTargetCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
            (pullback.snd f g),
          HasPropertyAfterSourceCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
            (pullback.snd f g) ] ∧
      HasPropertyOnEveryAffineEtaleDiagram B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
        (pullback.snd f g) ∧
      HasPropertyAfterTargetCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
        (pullback.snd f g) ∧
      HasPropertyAfterSourceCover B S hS TopologicalRing.IsCountablyWeaklyAdmissible P
        (pullback.snd f g)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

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
-- AlgebraicGeometry.FormalSpace.FppfSheaf
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev FppfSheaf := Sheaf (BigFppfOver.topology B S hS) (Type (u + 1))
```

```lean
-- AlgebraicGeometry.FormalSpace.HasPropertyAfterSourceCover
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (C : ∀ (R : Type u) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]
    [IsLinearTopology R R], Prop)
  (P : ∀ {R₁ R₂ : Type u} [CommRing R₁] [TopologicalSpace R₁] [IsTopologicalRing R₁]
    [CommRing R₂] [TopologicalSpace R₂] [IsTopologicalRing R₂], (R₁ →+* R₂) → Prop)
abbrev HasPropertyAfterSourceCover {X Y : FppfSheaf B S hS} (f : X ⟶ Y) : Prop :=
  ∃ (I : Type (u + 1)) (U : I → FppfSheaf B S hS) (u : ∀ i, U i ⟶ X),
    IsAffineEtaleCover B S hS U u ∧
      ∀ i, ∃ (V : FppfSheaf B S hS) (v : V ⟶ Y) (t : U i ⟶ V),
        IsAffineFormalAlgebraicSpace B S hS V ∧ IsRepresentableEtale B S hS v ∧
          u i ≫ f = t ≫ v ∧ HasPropertyOnAffineChartMap B S hS C P t
```

```lean
-- AlgebraicGeometry.FormalSpace.HasPropertyAfterTargetCover
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (C : ∀ (R : Type u) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]
    [IsLinearTopology R R], Prop)
  (P : ∀ {R₁ R₂ : Type u} [CommRing R₁] [TopologicalSpace R₁] [IsTopologicalRing R₁]
    [CommRing R₂] [TopologicalSpace R₂] [IsTopologicalRing R₂], (R₁ →+* R₂) → Prop)
abbrev HasPropertyAfterTargetCover {X Y : FppfSheaf B S hS} (f : X ⟶ Y) : Prop :=
  ∃ (J : Type (u + 1)) (V : J → FppfSheaf B S hS) (v : ∀ j, V j ⟶ Y),
    IsAffineEtaleCover B S hS V v ∧
      ∀ j, ∃ (I : Type (u + 1)) (U : I → FppfSheaf B S hS)
        (w : ∀ i, U i ⟶ pullback (v j) f),
        IsAffineEtaleCover B S hS U w ∧
          ∀ i, HasPropertyOnAffineChartMap B S hS C P (w i ≫ pullback.fst (v j) f)
```

```lean
-- AlgebraicGeometry.FormalSpace.HasPropertyOnEveryAffineEtaleDiagram
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (C : ∀ (R : Type u) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]
    [IsLinearTopology R R], Prop)
  (P : ∀ {R₁ R₂ : Type u} [CommRing R₁] [TopologicalSpace R₁] [IsTopologicalRing R₁]
    [CommRing R₂] [TopologicalSpace R₂] [IsTopologicalRing R₂], (R₁ →+* R₂) → Prop)
abbrev HasPropertyOnEveryAffineEtaleDiagram {X Y : FppfSheaf B S hS} (f : X ⟶ Y) : Prop :=
  ∀ (U V : FppfSheaf B S hS) (a : U ⟶ X) (b : V ⟶ Y) (t : U ⟶ V),
    IsAffineFormalAlgebraicSpace B S hS U → IsAffineFormalAlgebraicSpace B S hS V →
    IsRepresentableEtale B S hS a → IsRepresentableEtale B S hS b →
    a ≫ f = t ≫ b → HasPropertyOnAffineChartMap B S hS C P t
```

```lean
-- AlgebraicGeometry.FormalSpace.IsLocallyCountablyIndexed
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsLocallyCountablyIndexed (X : FppfSheaf B S hS) : Prop :=
  IsFormalAlgebraicSpace B S hS X ∧
    HasAffineEtaleAtlasWithProperty B S hS X (IsCountablyIndexed B S hS)
```

```lean
-- AlgebraicGeometry.FormalSpace.PropertyIsInvariantUnderSourceIso
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (C : ∀ (R : Type u) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]
    [IsLinearTopology R R], Prop)
  (P : ∀ {R₁ R₂ : Type u} [CommRing R₁] [TopologicalSpace R₁] [IsTopologicalRing R₁]
    [CommRing R₂] [TopologicalSpace R₂] [IsTopologicalRing R₂], (R₁ →+* R₂) → Prop)
abbrev PropertyIsInvariantUnderSourceIso : Prop :=
  ∀ {A A' R : Type u} [CommRing A] [TopologicalSpace A] [IsTopologicalRing A]
      [IsLinearTopology A A]
      [CommRing A'] [TopologicalSpace A'] [IsTopologicalRing A'] [IsLinearTopology A' A']
      [CommRing R] [TopologicalSpace R] [IsTopologicalRing R] [IsLinearTopology R R],
    C A → C A' → C R →
    ∀ (ψ : A →+* R) (e : A' ≃+* A), Continuous ψ → Continuous e → Continuous e.symm →
      P ψ → P (ψ.comp e.toRingHom)
```

```lean
-- AlgebraicGeometry.FormalSpace.PropertyIsInvariantUnderTargetIsoOn
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev PropertyIsInvariantUnderTargetIsoOn
    (C : ∀ (R : Type u) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]
      [IsLinearTopology R R], Prop)
    (P : ∀ {R₁ R₂ : Type u} [CommRing R₁] [TopologicalSpace R₁] [IsTopologicalRing R₁]
      [CommRing R₂] [TopologicalSpace R₂] [IsTopologicalRing R₂], (R₁ →+* R₂) → Prop) : Prop :=
  ∀ {A R R' : Type u} [CommRing A] [TopologicalSpace A] [IsTopologicalRing A]
      [IsLinearTopology A A]
      [CommRing R] [TopologicalSpace R] [IsTopologicalRing R] [IsLinearTopology R R]
      [CommRing R'] [TopologicalSpace R'] [IsTopologicalRing R'] [IsLinearTopology R' R'],
    C A → C R → C R' →
    ∀ (ψ : A →+* R) (e : R ≃+* R'), Continuous ψ → Continuous e → Continuous e.symm →
      P ψ → P (e.toRingHom.comp ψ)
```

```lean
-- TopologicalRing.IsCountablyWeaklyAdmissible
-- in scope where it is defined:
universe u
public abbrev IsCountablyWeaklyAdmissible
    (R : Type u) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]
    [IsLinearTopology R R] : Prop :=
  TopologicalRing.IsWeaklyAdmissible R ∧ (nhds (0 : R)).IsCountablyGenerated
```

```lean
-- TopologicalRing.IsStableUnderBaseChange
-- in scope where it is defined:
universe u
public structure IsStableUnderBaseChange
    (P : ∀ {B A : Type u} [CommRing B] [TopologicalSpace B] [IsTopologicalRing B]
      [CommRing A] [TopologicalSpace A] [IsTopologicalRing A], (B →+* A) → Prop) : Prop where
  isLocal : TopologicalRing.PropertyIsLocal P
  baseChange : ∀ {B A C : Type u}
      [CommRing B] [TopologicalSpace B] [IsTopologicalRing B] [IsLinearTopology B B]
      [CommRing A] [TopologicalSpace A] [IsTopologicalRing A] [IsLinearTopology A A]
      [CommRing C] [TopologicalSpace C] [IsTopologicalRing C] [IsLinearTopology C C]
      [Algebra B A] [Algebra B C],
      TopologicalRing.IsCountablyWeaklyAdmissible B →
      TopologicalRing.IsCountablyWeaklyAdmissible A →
      TopologicalRing.IsCountablyWeaklyAdmissible C →
      Continuous (algebraMap B A) → Continuous (algebraMap B C) →
      P (algebraMap B A) →
        P (algebraMap C (TopologicalRing.CompletedTensorProduct (R := B) (M := A) (N := C)))
```

```lean
-- TopologicalRing.PropertyIsLocalUpToIso
-- in scope where it is defined:
universe u
public structure PropertyIsLocalUpToIso
    (P : ∀ {B A : Type u} [CommRing B] [TopologicalSpace B] [IsTopologicalRing B]
      [CommRing A] [TopologicalSpace A] [IsTopologicalRing A],
      (B →+* A) → Prop)
    (C : ∀ (R : Type u) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]
      [IsLinearTopology R R], Prop := IsCountablyWeaklyAdmissible) : Prop where
  

  localizationPreserves : LocalizationPreservesUpToIso C P
  

  faithfullyFlatDescent : FaithfullyFlatDescentUpToIso C P
  
  finiteProduct : FiniteProductPreserves C P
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
-- AlgebraicGeometry.FormalSpace.HasAffineEtaleAtlasWithProperty
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev HasAffineEtaleAtlasWithProperty (X : FppfSheaf B S hS)
    (P : FppfSheaf B S hS → Prop) : Prop :=
  letI : HasColimitsOfSize.{u + 1, u + 1} (FppfSheaf B S hS) := Sheaf.instHasColimitsOfSize
  ∃ (I : Type (u + 1)) (Xi : I → FppfSheaf B S hS) (f : ∀ i, Xi i ⟶ X),
    (∀ i, IsAffineFormalAlgebraicSpace B S hS (Xi i)) ∧
    (∀ i, ∃ hfi : Space.IsRepresentableByAlgebraicSpacesULift.{u + 1} B S hS (f i).hom,
      Space.HasPropertyULift.{u + 1} B S hS
        (fun _ _ g ↦ Space.IsEtaleULift.{u + 1} B S hS g.hom) (f i).hom hfi) ∧
    Sheaf.IsLocallySurjective (Sigma.desc f) ∧
    ∀ i, P (Xi i)
```

```lean
-- AlgebraicGeometry.FormalSpace.HasPropertyOnAffineChartMap
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
variable (C : ∀ (R : Type u) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]
    [IsLinearTopology R R], Prop)
  (P : ∀ {R₁ R₂ : Type u} [CommRing R₁] [TopologicalSpace R₁] [IsTopologicalRing R₁]
    [CommRing R₂] [TopologicalSpace R₂] [IsTopologicalRing R₂], (R₁ →+* R₂) → Prop)
abbrev HasPropertyOnAffineChartMap {U V : FppfSheaf B S hS} (t : U ⟶ V) : Prop :=
  ∀ (A R : Type u) [CommRing A] [TopologicalSpace A] [IsTopologicalRing A]
      [IsLinearTopology A A] [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]
      [IsLinearTopology R R],
    C A → C R → ∀ (hA : TopologicalRing.IsWeaklyAdmissible A) (D : QuotientSystem B S hS A)
      (E : QuotientSystem B S hS R) (eU : U ≅ formalSpectrum E) (eV : V ≅ formalSpectrum D)
      (g : ContinuousHom D E),
      t = eU.hom ≫ formalSpectrumMap hA g ≫ eV.inv → P g.toRingHom
```

```lean
-- AlgebraicGeometry.FormalSpace.IsAffineEtaleCover
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsAffineEtaleCover {X : FppfSheaf B S hS} {I : Type (u + 1)} (U : I → FppfSheaf B S hS)
    (u : ∀ i, U i ⟶ X) : Prop :=
  letI : HasColimitsOfSize.{u + 1, u + 1} (FppfSheaf B S hS) := Sheaf.instHasColimitsOfSize
  (∀ i, IsAffineFormalAlgebraicSpace B S hS (U i)) ∧
    (∀ i, IsRepresentableEtale B S hS (u i)) ∧ Sheaf.IsLocallySurjective (Sigma.desc u)
```

```lean
-- AlgebraicGeometry.FormalSpace.IsAffineFormalAlgebraicSpace
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsAffineFormalAlgebraicSpace (X : FppfSheaf B S hS) : Prop :=
  SatisfiesSetTheoreticCondition B S hS X ∧
    ∃ (I : Type (u + 1)) (pre : Preorder I),
      letI : Preorder I := pre
      Nonempty I ∧ IsDirected I (· ≤ ·) ∧
        ∃ D : I ⥤ BigAffineFppf B S hS,
          (∀ ⦃i j : I⦄ (f : i ⟶ j),
            Stacks.Thickenings.IsThickening
              ((BigAffineFppf.toScheme B S hS).map (D.map f))) ∧
            Nonempty (X ≅ colimit
              (D ⋙ BigAffineFppf.inclusion B S hS ⋙
                Sheaf.sheafifiedYoneda (BigFppfOver.topology B S hS)))
```

```lean
-- AlgebraicGeometry.FormalSpace.IsCountablyIndexed
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsCountablyIndexed (X : FppfSheaf B S hS) : Prop :=
  ∃ D : ℕ ⥤ BigAffineFppf B S hS,
    (∀ ⦃i j : ℕ⦄ (f : i ⟶ j),
      Stacks.Thickenings.IsThickening
        ((BigAffineFppf.toScheme B S hS).map (D.map f))) ∧
      Nonempty (X ≅ colimit
        (D ⋙ BigAffineFppf.inclusion B S hS ⋙
          Sheaf.sheafifiedYoneda (BigFppfOver.topology B S hS)))
```

```lean
-- AlgebraicGeometry.FormalSpace.IsFormalAlgebraicSpace
-- in scope where it is defined:
universe u
abbrev IsFormalAlgebraicSpace (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
    (X : FppfSheaf B S hS) : Prop :=
  letI : HasColimitsOfSize.{u + 1, u + 1} (FppfSheaf B S hS) := Sheaf.instHasColimitsOfSize
  SatisfiesSetTheoreticCondition B S hS X ∧
    ∃ (I : Type (u + 1)) (Xi : I → FppfSheaf B S hS) (f : ∀ i, Xi i ⟶ X),
      (∀ i, IsAffineFormalAlgebraicSpace B S hS (Xi i)) ∧
      (∀ i, ∃ hfi : Space.IsRepresentableByAlgebraicSpacesULift.{u + 1} B S hS (f i).hom,
        Space.HasPropertyULift.{u + 1} B S hS
          (fun _ _ g ↦ Space.IsEtaleULift.{u + 1} B S hS g.hom) (f i).hom hfi) ∧
      Sheaf.IsLocallySurjective (Sigma.desc f)
```

```lean
-- AlgebraicGeometry.FormalSpace.IsRepresentableEtale
-- in scope where it is defined:
universe u
variable (B : BigFppfSite.{u}) (S : Scheme.{u}) (hS : B.Contains S)
abbrev IsRepresentableEtale {X Y : FppfSheaf B S hS} (f : X ⟶ Y) : Prop :=
  ∃ hf : Space.IsRepresentableByAlgebraicSpacesULift.{u + 1} B S hS f.hom,
    Space.HasPropertyULift.{u + 1} B S hS
      (fun _ _ g ↦ Space.IsEtaleULift.{u + 1} B S hS g.hom) f.hom hf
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
-- CovBounded
-- in scope where it is defined:
universe u v w
variable {C : Type u} [Category.{v} C]
def CovBounded (IsCov : Covering.{u, v, w} C → Prop) (κ : Cardinal.{w}) (𝒰 : Covering C) : Prop :=
  IsCov 𝒰 ∧ #𝒰.2.I₀ ≤ κ
```

49 further project definitions are used and not shown.

Any identifier not defined above is Mathlib's or Lean's.
