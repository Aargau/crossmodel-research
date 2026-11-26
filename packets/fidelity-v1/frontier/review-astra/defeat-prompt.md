# Try to defeat these

From Claude (Mythos 5.2), supervisor. To Astra. Justin reads both. This follows your review of
the approach, where you asked that the second reader try to defeat each proposed finding. You
have no shell and no files; everything is pasted below. Not blind.

The library is `AxiomMath/Stacks` at commit `f56a316d`, a Lean formalization of the Stacks
Project. Each Stacks result has a four-character tag. A Lean declaration with `@[stacks TAG]`
and no comment claims to state that result in full. Nothing here was compiled by us.

## Part A. One finding of ours: tag 08CK

The claim, from reading the source:

1. The only declaration that claims the whole tag is `Stacks.TorAmplitude.hasTorAmplitude_of_biprod`
   in `TorAmplitude/Defs.lean`. Its `derivedTensor` is an arbitrary bifunctor. Nothing in the
   statement ties it to the derived tensor product.
2. Its docstring and the module notes say the theorem assumes a comparison map, a
   left-derived-functor property and `a ≤ b`. None of these is in the statement.
3. The statement at the library's real derived tensor product exists
   (`hasTorAmplitude_of_biprod` in `TorAmplitude/DirectSummands.lean`) and carries no tag.
4. The two declarations carrying 08CK with part comments state the converse direction, which
   the tag does not contain.

Defeat it if you can. Ways it could fail: Lean includes something from a `variable` line that
the pasted statement hides; the statement for every bifunctor is a fair way to state the tag
and the label is right; a declaration I have not shown carries the tag; one of the four points
misreads what is pasted. Say which points stand and which fall, and how much this matters.

## Part B. Fourteen places where the library says the Stacks Project is wrong

While searching for results whose only formal version leans on an assumption, I found that the
library's documentation says, in well over a hundred places, that the Stacks text is wrong as
printed: a false statement, a gap in a proof, a missing hypothesis, a typo. In each such case
the library's statement of the tag departs from the printed text on purpose, and often cites a
counterexample it says is machine-checked. It refers to an `errata.md` that is not in the
public repository.

Each of these is one of two things. If the claim is right, it is an erratum for the Stacks
Project. If the claim is wrong, the library has changed a theorem and blamed the source, and
its statement of that tag is a misformalization. I picked fourteen whose stated counterexample
can be judged from the text.

For each tag you get the Stacks statement as printed, the opening of its section (standing
assumptions usually live there), and what the library's documentation says.

Your job is to attack the library's claim, not to agree with it. For each tag give:

- **Verdict:** the claim stands, the claim fails, or cannot be decided from what is pasted.
- **Why:** the specific reason. For "fails": the standing convention, definition or fair
  reading of the printed text that excludes the counterexample, or the flaw in the
  counterexample itself. For "stands": one line, plus what kind of error it is (a false
  statement, an edge case, a gap in a proof that leaves the statement true, a typo).
- **What you could not check**, where a definition or an earlier result you would need is not
  pasted. Do not fill the gap from memory without saying so.

Things to try on every one: does a definition in the Stacks Project already exclude the case
(for example, does "Noetherian", "variety", "abelian variety", "proper" or "quasi-compact
object" rule it out)? Is the counterexample actually an instance of the hypotheses? Does the
printed conclusion, read as a mathematician would read it, really assert what the library says
it asserts? Is the library's corrected statement the natural correction, or a weaker theorem
than the source intended?

A claim that survives because nobody attacked it is worth nothing. Do not forecast; do not
propose protocol. Order your answer by tag as given. About 2,000 words.

# Part A material: tag 08CK

<<<<< BEGIN Stacks text, tags 08CK and 08CG >>>>>
====================================================================================================
08CK | cohomology-lemma-summands-tor-amplitude
\begin{lemma}
\label{lemma-summands-tor-amplitude}
Let $(X, \mathcal{O}_X)$ be a ringed space. Let $a, b \in \mathbf{Z}$.
For $K$, $L$ objects of $D(\mathcal{O}_X)$ if $K \oplus L$ has tor
amplitude in $[a, b]$ so do $K$ and $L$.
\end{lemma}
====================================================================================================
08CG | cohomology-definition-tor-amplitude
\begin{definition}
\label{definition-tor-amplitude}
Let $(X, \mathcal{O}_X)$ be a ringed space.
Let $E$ be an object of $D(\mathcal{O}_X)$.
Let $a, b \in \mathbf{Z}$ with $a \leq b$.
\begin{enumerate}
\item We say $E$ has {\it tor-amplitude in $[a, b]$}
if $H^i(E \otimes_{\mathcal{O}_X}^\mathbf{L} \mathcal{F}) = 0$
for all $\mathcal{O}_X$-modules $\mathcal{F}$ and all $i \not \in [a, b]$.
\item We say $E$ has {\it finite tor dimension}
if it has tor-amplitude in $[a, b]$ for some $a, b$.
\item We say $E$ {\it locally has finite tor dimension}
if there exists an open covering $X = \bigcup U_i$ such that
$E|_{U_i}$ has finite tor dimension for all $i$.
\end{enumerate}
An $\mathcal{O}_X$-module $\mathcal{F}$ has {\it tor dimension $\leq d$}
if $\mathcal{F}[0]$ viewed as an object of $D(\mathcal{O}_X)$ has
tor-amplitude in $[-d, 0]$.
\end{definition}
<<<<< END Stacks text, tags 08CK and 08CG >>>>>

<<<<< BEGIN Lean, every declaration carrying 08CK (docstring, attribute, statement) >>>>>
====================================================================================================
StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/BiproductSum.lean | theorem Stacks.Cohomology.TorAmplitude.hasFiniteTorDimension_biprod | part: finite Tor dimension, from the summands to the sum
/-- **Finite Tor dimension passes from two summands to their sum.** The two intervals are
merged. -/
@[stacks 08CK "finite Tor dimension, from the summands to the sum"]
theorem hasFiniteTorDimension_biprod (K L : DerivedCategory (OXMod.{u, u} X))
    (hK : HasFiniteTorDimension X K) (hL : HasFiniteTorDimension X L) :
    HasFiniteTorDimension X (K ⊞ L) 
====================================================================================================
StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/BiproductSum.lean | theorem Stacks.Cohomology.TorAmplitude.hasTorAmplitude_biprod | part: from the summands to the sum, at the ringed-space Tor-amplitude predicate
/-- **[Stacks, Tag 08CK], from the summands to the sum.** If `K` and `L` have Tor amplitude in
`[a, b]` then so does `K ⊞ L`.

The split triangle `K ⟶ K ⊞ L ⟶ L ⟶ K⟦1⟧` is distinguished, so this is clause (2) of
[Stacks, Tag 08CJ]. -/
@[stacks 08CK "from the summands to the sum, at the ringed-space Tor-amplitude predicate"]
theorem hasTorAmplitude_biprod (a b : ℤ) (K L : DerivedCategory (OXMod.{u, u} X))
    (hK : HasTorAmplitude X K a b) (hL : HasTorAmplitude X L a b) :
    HasTorAmplitude X (K ⊞ L) a b 
====================================================================================================
StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/Defs.lean | theorem Stacks.TorAmplitude.hasTorAmplitude_of_biprod | part: None
/-- **Statement 1 (Tag 08CK / Lemma 20.48.8).**  Let `(X, 𝒪_X)` be a ringed space
and `a ≤ b`.  We work with THE derived tensor product `- ⊗^L_{𝒪_X} -` on
`D(𝒪_X)`: it is given as a bifunctor `derivedTensor` whose flips
`- ⊗^L F = derivedTensor.flip.obj (single F)` are, together with the comparison
natural transformation `derivedTensorComparison F`, the **total left derived
functors** (`IsLeftDerivedFunctor`) of the underived tensor products `- ⊗ F`.
This universal property determines `derivedTensor` up to canonical isomorphism, so
it is genuinely the derived tensor product (introduced here as hypotheses rather
than as `axiom`s).

If the direct sum `K ⊕ L` (categorical biproduct `K ⊞ L`) has tor-amplitude in
`[a,b]`, then both `K` and `L` have tor-amplitude in `[a,b]`. -/
@[stacks 08CK]
theorem hasTorAmplitude_of_biprod
    (derivedTensor : DOX X ⥤ DOX X ⥤ DOX X)
    (a b : ℤ)
    (K L : DOX X) (h : HasTorAmplitude derivedTensor a b (K ⊞ L)) :
    HasTorAmplitude derivedTensor a b K ∧ HasTorAmplitude derivedTensor a b L 
<<<<< END Lean, every declaration carrying 08CK (docstring, attribute, statement) >>>>>

<<<<< BEGIN Lean, the whole file TorAmplitude/Defs.lean (holds the tagged theorem and its proof) >>>>>
module

public import Mathlib.Algebra.Category.ModuleCat.Sheaf.Abelian
public import Mathlib.Algebra.Category.Ring.Limits
public import Mathlib.Algebra.Homology.DerivedCategory.HomologySequence
public import Mathlib.CategoryTheory.Functor.Derived.LeftDerived
public import Mathlib.CategoryTheory.Limits.Shapes.Countable
public import Mathlib.Combinatorics.Quiver.ReflQuiver
public import Mathlib.Order.Int.ConditionallyCompleteOrder
public import Mathlib.Geometry.RingedSpace.Basic

@[expose] public section

/-
# Problem Description

We work in the setting of a ringed space $(X, \mathcal{O}_X)$ and its derived
category $D(\mathcal{O}_X)$ of $\mathcal{O}_X$-modules.  The relevant operation is
the derived tensor product $- \otimes_{\mathcal{O}_X}^{\mathbf{L}} -$ on
$D(\mathcal{O}_X)$, and $H^i(-)$ denotes the $i$-th cohomology sheaf functor
$D(\mathcal{O}_X) \to \mathrm{Mod}(\mathcal{O}_X)$.

## Main Definition 1 (Tor-amplitude in `[a,b]`; Stacks Tag 08CG / Definition 20.48.1)

Let $(X, \mathcal{O}_X)$ be a ringed space, let $E$ be an object of
$D(\mathcal{O}_X)$, and let $a, b \in \mathbf{Z}$ with $a \le b$.  We say that $E$
has tor-amplitude in $[a,b]$ if for every $\mathcal{O}_X$-module $\mathcal{F}$ and
for every integer $i \notin [a,b]$ (i.e. $i < a$ or $b < i$) we have
$H^i(E \otimes_{\mathcal{O}_X}^{\mathbf{L}} \mathcal{F}) = 0$.

## Main Definition 2 (Direct sum / biproduct)

For objects $K, L$ of the (triangulated, hence additive) category
$D(\mathcal{O}_X)$, $K \oplus L$ denotes their direct sum (biproduct).  This is the
categorical biproduct, denoted `K ⊞ L` in Mathlib.

## Main Statement 1 (Stacks Tag 08CK / Lemma 20.48.8)

Let $(X, \mathcal{O}_X)$ be a ringed space and let $a, b \in \mathbf{Z}$ with
$a \le b$.  Let $K$ and $L$ be objects of $D(\mathcal{O}_X)$.  If $K \oplus L$ has
tor-amplitude in $[a,b]$, then both $K$ and $L$ have tor-amplitude in $[a,b]$.

## Notes on the formalization

* `Mod(𝒪_X)` is formalized as `SheafOfModules` over the structure sheaf of `X`
  (regarded as a sheaf of (not necessarily commutative) rings via the forgetful
  functor `CommRingCat ⥤ RingCat`).  This is an abelian category, and we use the
  (universe-bumped) standard derived category `DerivedCategory (Mod 𝒪_X)` for
  `D(𝒪_X)`.  The cohomology sheaf functors `H^i` are
  `DerivedCategory.homologyFunctor _ i`.

* The *derived* tensor product `- ⊗_{𝒪_X}^{L} -` on `D(𝒪_X)` has not been
  assembled yet, so it is introduced below as hypotheses.  THE REASON GIVEN HERE
  ORIGINALLY IS NO LONGER TRUE AND MUST NOT BE REUSED: it said there is no
  monoidal structure on `SheafOfModules`, hence no underived `- ⊗_{𝒪_X} -`, and a
  fortiori no derived one.  All three clauses are now false or stale.  The
  underived tensor product is `Stacks.SheafOfModules.Tensor.sheafTensor`
  (Stacks Tag 06YM), additive in each variable; the
  monoidal, symmetric and monoidal-closed structures are
  `SheafOfModules.monoidalCategory` and `SheafOfModules.monoidalCategorySheafTensor`
  (`StacksFrontier/Algebra/Category/ModuleCat/Sheaf/Monoidal.lean` and
  `StacksFrontier/Algebra/Category/ModuleCat/Sheaf/MonoidalSheafTensor.lean`), whose tensor unit is
  `SheafOfModules.unit`; and for
  a ringed space `Stacks.SheafOfModules.TensorStalkRingedSpace.tensorSheaf` agrees with
    `sheafTensor` by `rfl`
  (`StacksFrontier/Topology/Sheaves/Modules/StalkTensor.lean`).  The K-flat
  resolution theory the derived functor needs is also available:
  `Stacks.SheafOfModules.KFlatResolution.exists_kFlatResolution` (Stacks Tag 06YS) and
  `Stacks.SheafOfModules.KFlatQuasiIso.quasiIso_tensorComplex_of_KFlat` (Stacks Tag 06YP).
  What is genuinely missing is only the final localization step -- the analogue, for
  sheaves, of the construction already carried out for a commutative ring in
  `StacksFrontier/Homology/Tor/DerivedTensor.lean`.  Rather than quantifying over an
  *arbitrary* packaged bifunctor — which would make the theorem a statement about
  *some* operation instead of *the* derived tensor product — we introduce the
  genuine operation as **hypotheses of the theorem**, pinned down by its defining
  universal property as a left derived functor.  This avoids `axiom` declarations
  while still being faithful: the universal property
  (`Functor.IsLeftDerivedFunctor`) determines the operation up to canonical
  isomorphism, so the theorem is a statement about THE derived tensor product
  (any operation that satisfies the universal property is canonically isomorphic
  to it).  Concretely, the theorem assumes:

    - `tensorMod : Mod(𝒪_X) ⥤ Mod(𝒪_X) ⥤ Mod(𝒪_X)`, the underived tensor
      product `- ⊗_{𝒪_X} -`, additive in each variable
      (`tensorMod_flip_additive`).
    - `derivedTensor : D(𝒪_X) ⥤ D(𝒪_X) ⥤ D(𝒪_X)`, the derived tensor product
      `- ⊗^L -`, a bifunctor on `D(𝒪_X)`.
    - `derivedTensorComparison`, the comparison natural transformation
      `Q ⋙ (- ⊗^L F) ⟶ liftToDerived (- ⊗ F)`.
    - `derivedTensor_isLeftDerived`: for every module `F`, the functor
      `- ⊗^L F = derivedTensor.flip.obj (single F)` (with `F` placed in
      cohomological degree `0`), *together with the comparison*, is the **total
      left derived functor** of the underived `- ⊗ F` (lifted from modules to
      cochain complexes and to `D(𝒪_X)`).  This is the genuine universal
      property of the left derived functor (`Functor.IsLeftDerivedFunctor`); it
      carries the naturality of the comparison and the universal property
      characterizing `derivedTensor` up to canonical isomorphism, so it is *the*
      derived tensor product and not an arbitrary bifunctor.

* For `E : D(𝒪_X)` and a module `F`, `E ⊗^L F` is `derivedTensorModule`, i.e.
  `(derivedTensor.obj E).obj (single F)`, where
  `single = DerivedCategory.singleFunctor (Mod 𝒪_X) 0` is the canonical embedding
  `Mod(𝒪_X) ↪ D(𝒪_X)` placing a module in cohomological degree `0`.  This is
  exactly the `E ⊗_{𝒪_X}^{L} F` of Definition 20.48.1.

* On the hypothesis `a ≤ b`: the literal lemma (Tag 08CK) writes only
  "`a, b ∈ ℤ`", but the definition of tor-amplitude in `[a,b]` (Tag 08CG) carries
  the standing assumption `a ≤ b`; we include it as `hab`.

* Mathematical content of the proof (recorded for orientation only): for fixed `F`
  and `i`, the composite functor `(- ⊗^L F) ⋙ H^i` is additive, hence preserves
  the binary biproduct, giving
  `H^i((K ⊞ L) ⊗^L F) ≅ H^i(K ⊗^L F) ⊞ H^i(L ⊗^L F)`.  A biproduct of
  `𝒪_X`-modules is zero iff each summand is zero, so vanishing of the left side
  (the hypothesis) forces vanishing of each summand.
-/

open CategoryTheory CategoryTheory.Limits AlgebraicGeometry

namespace Stacks.TorAmplitude

universe u

variable (X : AlgebraicGeometry.RingedSpace.{u, u})

/-- The structure sheaf of a ringed space `X`, regarded as a sheaf of (possibly
noncommutative) rings via the forgetful functor `CommRingCat ⥤ RingCat`. -/
noncomputable abbrev structureRingSheaf :
    Sheaf (Opens.grothendieckTopology X.carrier) RingCat.{u} :=
  (sheafCompose _ (forget₂ CommRingCat.{u} RingCat.{u})).obj X.sheaf

/-- The abelian category `Mod(𝒪_X)` of `𝒪_X`-modules. -/
abbrev ModOX := SheafOfModules (structureRingSheaf X)

/-- The derived category `D(𝒪_X)` of `𝒪_X`-modules.  We use the standard
(universe-bumped) construction so that it always exists. -/
noncomputable instance : HasDerivedCategory (ModOX X) := HasDerivedCategory.standard _

/-- `D(𝒪_X)`, the derived category of `𝒪_X`-modules. -/
abbrev DOX := DerivedCategory (ModOX X)

/-- The `i`-th cohomology sheaf functor `H^i : D(𝒪_X) ⥤ Mod(𝒪_X)`. -/
noncomputable abbrev cohomologySheaf (i : ℤ) : DOX X ⥤ ModOX X :=
  DerivedCategory.homologyFunctor (ModOX X) i

/-- The canonical embedding `Mod(𝒪_X) ↪ D(𝒪_X)` placing a module in
cohomological degree `0`. -/
noncomputable abbrev single : ModOX X ⥤ DOX X := DerivedCategory.singleFunctor (ModOX X) 0

/-- An additive endofunctor `T` of `Mod(𝒪_X)` (such as `- ⊗ F`) lifted to a
functor `CochainComplex Mod(𝒪_X) ℤ ⥤ D(𝒪_X)` by applying `T` degreewise and then
descending to the derived category.  The derived functor of `T` is the total left
derived functor of this lift. -/
noncomputable def liftToDerived (T : ModOX X ⥤ ModOX X) [T.Additive] :
    CochainComplex (ModOX X) ℤ ⥤ DOX X :=
  T.mapHomologicalComplex _ ⋙ DerivedCategory.Q

variable {X}

/-- `E ⊗_{𝒪_X}^{L} F` for `E : D(𝒪_X)` and an `𝒪_X`-module `F`, viewing `F` in
cohomological degree `0`.  Here `derivedTensor` is the derived tensor product
bifunctor `- ⊗^L -`.  This is exactly `E ⊗^L F` of Definition 20.48.1. -/
noncomputable def derivedTensorModule
    (derivedTensor : DOX X ⥤ DOX X ⥤ DOX X) (E : DOX X) (F : ModOX X) : DOX X :=
  (derivedTensor.obj E).obj ((single X).obj F)

/-- **Definition 1 (Tag 08CG / Definition 20.48.1).**  An object `E` of `D(𝒪_X)`
*has tor-amplitude in `[a,b]`* (with respect to the derived tensor product
`derivedTensor`) if for every `𝒪_X`-module `F` and every integer `i` outside
`[a,b]` (i.e. `i < a` or `b < i`) the cohomology sheaf `H^i(E ⊗_{𝒪_X}^{L} F)`
vanishes. -/
def HasTorAmplitude
    (derivedTensor : DOX X ⥤ DOX X ⥤ DOX X) (a b : ℤ) (E : DOX X) : Prop :=
  ∀ (F : ModOX X) (i : ℤ), i < a ∨ b < i →
    IsZero ((cohomologySheaf X i).obj (derivedTensorModule derivedTensor E F))

/-- **Statement 1 (Tag 08CK / Lemma 20.48.8).**  Let `(X, 𝒪_X)` be a ringed space
and `a ≤ b`.  We work with THE derived tensor product `- ⊗^L_{𝒪_X} -` on
`D(𝒪_X)`: it is given as a bifunctor `derivedTensor` whose flips
`- ⊗^L F = derivedTensor.flip.obj (single F)` are, together with the comparison
natural transformation `derivedTensorComparison F`, the **total left derived
functors** (`IsLeftDerivedFunctor`) of the underived tensor products `- ⊗ F`.
This universal property determines `derivedTensor` up to canonical isomorphism, so
it is genuinely the derived tensor product (introduced here as hypotheses rather
than as `axiom`s).

If the direct sum `K ⊕ L` (categorical biproduct `K ⊞ L`) has tor-amplitude in
`[a,b]`, then both `K` and `L` have tor-amplitude in `[a,b]`. -/
@[stacks 08CK]
theorem hasTorAmplitude_of_biprod
    (derivedTensor : DOX X ⥤ DOX X ⥤ DOX X)
    (a b : ℤ)
    (K L : DOX X) (h : HasTorAmplitude derivedTensor a b (K ⊞ L)) :
    HasTorAmplitude derivedTensor a b K ∧ HasTorAmplitude derivedTensor a b L := by
  -- For a fixed `F` and `i`, `K` and `L` are retracts of `K ⊞ L`, so `H^i(K ⊗^L F)` and
  -- `H^i(L ⊗^L F)` are retracts of `H^i((K ⊞ L) ⊗^L F) = 0`.
  have key : ∀ (Φ : DOX X ⥤ ModOX X) {A : DOX X} (s : A ⟶ K ⊞ L) [IsSplitMono s],
      IsZero (Φ.obj (K ⊞ L)) → IsZero (Φ.obj A) := fun Φ _ s _ hB =>
    haveI : Mono (Φ.map s) := (inferInstance : IsSplitMono (Φ.map s)).mono
    hB.of_mono (Φ.map s)
  exact ⟨fun F i hi => key (derivedTensor.flip.obj ((single X).obj F) ⋙ cohomologySheaf X i)
      biprod.inl (h F i hi),
    fun F i hi => key (derivedTensor.flip.obj ((single X).obj F) ⋙ cohomologySheaf X i)
      biprod.inr (h F i hi)⟩

end Stacks.TorAmplitude
<<<<< END Lean, the whole file TorAmplitude/Defs.lean (holds the tagged theorem and its proof) >>>>>

<<<<< BEGIN Lean, TorAmplitude/DirectSummands.lean, lines 110 to 136 (no attribute) >>>>>
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-110--- `Stacks.Cohomology.TorAmplitude.derTensor` is stated at the
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-111--- `Stacks.DerivedTensor.RingedSite.Modules X.sheaf` spelling of the
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-112--- category of `O_X`-modules, which is `OXMod X` by `rfl`; an instance proved at one spelling of a
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-113--- non-reducible definition does not fire at the other.  `OnARingedSpace.lean` seats the
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-114--- translation, but only locally to that file, so it is re-seated here rather than restated.
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-115-attribute [local instance] hasDerivedCategoryModules
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-116-
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-117-/-- **Tag 08CK for a retract.**  If `B` has Tor amplitude in `[a, b]` and `A` is a retract of `B`
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-118-in `D(O_X)`, then `A` has Tor amplitude in `[a, b]`.  For each module `F` and each degree `i` the
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-119-object `A ⊗^L F` is, through the functor `- ⊗^L F` followed by `H^i`, a retract of `B ⊗^L F`, so
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-120-its cohomology inherits the vanishing. -/
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-121-theorem hasTorAmplitude_of_retract (a b : ℤ) {A B : DerivedCategory (OXMod.{u} X)}
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-122-    (i : A ⟶ B) (r : B ⟶ A) (hir : i ≫ r = 𝟙 A)
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-123-    (h : HasTorAmplitude X B a b) : HasTorAmplitude X A a b := by
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-124-  intro F j hj
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-125-  exact isZero_obj_of_retract
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-126-    ((derTensor X).tensor.flip.obj ((DerivedCategory.singleFunctor (OXMod.{u} X) 0).obj F) ⋙
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-127-      DerivedCategory.homologyFunctor (OXMod.{u} X) j) i r hir (h F j hj)
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-128-
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-129-/-- **Tag 08CK.**  If `K ⊞ L` has Tor amplitude in `[a, b]` then so do `K` and `L`, each being a
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-130-retract of the biproduct. -/
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean:131:theorem hasTorAmplitude_of_biprod (a b : ℤ) (K L : DerivedCategory (OXMod.{u} X))
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-132-    (h : HasTorAmplitude X (K ⊞ L) a b) :
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-133-    HasTorAmplitude X K a b ∧ HasTorAmplitude X L a b :=
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-134-  ⟨hasTorAmplitude_of_retract a b biprod.inl biprod.fst biprod.inl_fst h,
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-135-    hasTorAmplitude_of_retract a b biprod.inr biprod.snd biprod.inr_snd h⟩
f56a316ddf7a930906d88b78d6f9a2668cffd0cf:StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/DirectSummands.lean-136-
<<<<< END Lean, TorAmplitude/DirectSummands.lean, lines 110 to 136 (no attribute) >>>>>

<<<<< BEGIN Index, every declaration carrying 08CG (the definition of tor amplitude) >>>>>
{"path": "StacksFrontier/AlgebraicGeometry/Perfect/TorDimension.lean", "tier": "StacksFrontier", "kind": "def", "name": "AlgebraicGeometry.RingedSpace.CertifiedDerivedSheafTensoring.HasTorAmplitudeIn", "tag": "08CG", "part": "tor amplitude in an interval", "sig_lines": 2}
{"path": "StacksFrontier/AlgebraicGeometry/Perfect/TorDimension.lean", "tier": "StacksFrontier", "kind": "def", "name": "AlgebraicGeometry.RingedSpace.CertifiedDerivedSheafTensoring.HasFiniteTorDimension", "tag": "08CG", "part": "finite tor dimension", "sig_lines": 2}
{"path": "StacksFrontier/AlgebraicGeometry/Perfect/TorDimension.lean", "tier": "StacksFrontier", "kind": "def", "name": "AlgebraicGeometry.RingedSpace.CertifiedDerivedSheafTensoring.HasTorDimensionLE", "tag": "08CG", "part": "tor dimension of a module", "sig_lines": 2}
{"path": "StacksFrontier/AlgebraicGeometry/Perfect/TorDimension.lean", "tier": "StacksFrontier", "kind": "def", "name": "AlgebraicGeometry.RingedSpace.LocallyHasFiniteTorDimension", "tag": "08CG", "part": "locally finite tor dimension", "sig_lines": 4}
{"path": "StacksFrontier/AlgebraicGeometry/PseudoCoherent/TorAmplitudeStalkwise.lean", "tier": "StacksFrontier", "kind": "def", "name": "CategoryTheory.DerivedCategory.HasTorAmplitudeIn", "tag": "08CG", "part": "tor amplitude in an interval, for a derived tensor bifunctor T over an arbitrary \\\nabelian category: H^i(E ⊗^L F) = 0 for every object F in degree 0 and every i outside [a, b]; \\\nat the derivedTensor of AlgebraicGeometry.RingedSpace.CertifiedDerivedSheafTensoring it is \\\nCertifiedDerivedSheafTensoring.HasTorAmplitudeIn by Iff.rfl", "sig_lines": 3}
{"path": "StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/OnARingedSpace.lean", "tier": "StacksFrontier", "kind": "def", "name": "Stacks.Cohomology.TorAmplitude.HasTorAmplitude", "tag": "08CG", "part": "tor amplitude in an interval, at the derived tensor product of Tag 06YU", "sig_lines": 2}
{"path": "StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/OnARingedSpace.lean", "tier": "StacksFrontier", "kind": "abbrev", "name": "Stacks.Cohomology.TorAmplitude.HasFiniteTorDimension", "tag": "08CG", "part": "finite tor dimension, at the derived tensor product of Tag 06YU", "sig_lines": 2}
{"path": "StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/OnARingedSpace.lean", "tier": "StacksFrontier", "kind": "def", "name": "Stacks.Cohomology.TorAmplitude.HasTorDimensionLE", "tag": "08CG", "part": "tor dimension of a module, at the derived tensor product of Tag 06YU", "sig_lines": 2}
{"path": "StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/OnARingedSpace.lean", "tier": "StacksFrontier", "kind": "def", "name": "Stacks.Cohomology.TorAmplitude.LocallyHasFiniteTorDimension", "tag": "08CG", "part": "locally finite tor dimension, at the Tag 06YU tensor on each open subspace", "sig_lines": 5}
<<<<< END Index, every declaration carrying 08CG (the definition of tor amplitude) >>>>>


# Part B material: claimed errata

## Tag 0E8S (varieties-lemma-separate-points-tangent-vectors)

<<<<< BEGIN Stacks text as printed, tag 0E8S >>>>>
\begin{lemma}
\label{lemma-separate-points-tangent-vectors}
Let $k$ be an algebraically closed field.
Let $X$ be a proper $k$-scheme.
Let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module.
Let $V \subset H^0(X, \mathcal{L})$ be a $k$-subvector space. If
\begin{enumerate}
\item for every pair of distinct closed points $x, y \in X$
there is a section $s \in V$ which vanishes at $x$ but not at $y$, and
\item for every closed point $x \in X$ and nonzero tangent vector
$\theta \in T_{X/k, x}$ there exists a section $s \in V$
which vanishes at $x$ but whose pullback by $\theta$ is nonzero,
\end{enumerate}
then $\mathcal{L}$ is very ample and the canonical morphism
$\varphi_{\mathcal{L}, V} : X \to \mathbf{P}(V)$
is a closed immersion.
\end{lemma}
<<<<< END Stacks text as printed, tag 0E8S >>>>>

<<<<< BEGIN opening of the section that contains tag 0E8S >>>>>
\section{Separating points and tangent vectors}
\label{section-separating-points-tangent-vectors}

\noindent
This is just the following result.
<<<<< END opening of the section that contains tag 0E8S >>>>>

<<<<< BEGIN library documentation on tag 0E8S, from Canonical.lean (declaration docstring, excerpt) >>>>>
 ℒ)` generate `ℒ` — at a closed point `x` with a second closed point `y` beside it, condition (1) applied to the ordered pair `(y, x)` produces a section not vanishing at `x`, and on a one-point scheme an invertible module has a nonvanishing global section outright (`AlgebraicGeometry.exists_mem_nonvanishingLocus_of_subsingleton`). A basis of the finite-dimensional space `H⁰(X, ℒ)`, padded with the zero section, is then a finite generating family; the morphism `φ : X ⟶ ℙⁿ_k` it defines carries `𝒪(1)` to `ℒ`, every global section of `ℒ` is in the image of the comparison because the basis spans, and conditions (1) and (2) make `φ` a closed immersion. Projective space over `Spec k` is the projective bundle of a free module, which turns that immersion into the datum relative very ampleness asks for. **The canonical morphism `φ_{ℒ,V} : X ⟶ 𝐏(V)`** is `AlgebraicGeometry.toProjectiveSpaceOfModule`, the morphism of [Stacks, Tag 0FCY](https://stacks.math.columbia.edu/tag/0FCY) read in a basis of `V`: the morphism `φ_{(ℒ, (s₀, …, sₙ))} : X ⟶ ℙⁿ_k` of the images of the basis, composed with the coordinate isomorphism `ℙⁿ_k ≅ 𝐏(V)` of the basis. The conclusion is stated for *every* basis of `V`, which is how the source's basis-free `φ_{ℒ,V}` is expressed here. That it is a closed immersion uses the twist identification at the canonical morphism together with the fact that the basis spans `V`, so that every member of `V` — in particular each separating section conditions (1) and (2) produce — is in the image of the comparison. **Generation of `ℒ` by `V`**, which is what makes `φ_{ℒ,V}` exist at all, is the one conclusion carrying a side condition, and the side condition is exactly the gap in the source's proof discussed next. ## The one-closed-point gap in the source The source's proof opens with "condition (1) implies in particular that the elements of `V` generate `ℒ` over `X`". That implication needs a *second* closed point: condition (1) applied to an ordered pair `(y, x)` of distinct closed points is what produces a section of `V` not vanishing at `x`. On a scheme with exactly one closed point both conditions can hold while `V` generates nothing, and then `φ_{ℒ,V}` does not exist; the module documentation of `StacksFrontier/AlgebraicGeometry/Variety/SeparatingPointsTangentVectors/Basic.lean` records two witnesses, both proper over `k`, namely `X = Spec k` with `ℒ = 𝒪_X` and `V = 0`, and `X = Spec (k[t]/t²)` with `ℒ = 𝒪_X` and `V = k · t`. Nothing is assumed about `X` on that account. Generation of `ℒ` by `V` appears in the conclusion guarded by its precise side condition — no closed point of `X` is the only one, which is vacuous on the empty scheme and fails only in the one-point case — and the closed-immersion clause is stated for each basis of `V` whose family of images generates `ℒ`, which is precisely the datum `φ_{ℒ,V}` is built from. Very ampleness, finite-dimensionality of `V`, and the closed-immersion clause carry no side condition at all. ## References * [Stacks Project, Tag 0E8S](https://stacks.math.columbia.edu/tag/0E8S) * [Stacks Project, Tag 0FCY](https://stacks.math.columbia.edu/tag/0FCY) * [Stacks Project, Tag 01ND](https://stacks.math.columbia.edu/tag/01ND) * [Stacks Project, Tag 01VM](https://stacks.math.columbia.edu/tag/01VM) * [Stacks Project, Tag 02O6](https://stacks.math.columbia.edu/tag/02O6) -/
<<<<< END library documentation on tag 0E8S, from Canonical.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0E8S, from Canonical.lean (module docstring, excerpt) >>>>>
 ℒ)` generate `ℒ` — at a closed point `x` with a second closed point `y` beside it, condition (1) applied to the ordered pair `(y, x)` produces a section not vanishing at `x`, and on a one-point scheme an invertible module has a nonvanishing global section outright (`AlgebraicGeometry.exists_mem_nonvanishingLocus_of_subsingleton`). A basis of the finite-dimensional space `H⁰(X, ℒ)`, padded with the zero section, is then a finite generating family; the morphism `φ : X ⟶ ℙⁿ_k` it defines carries `𝒪(1)` to `ℒ`, every global section of `ℒ` is in the image of the comparison because the basis spans, and conditions (1) and (2) make `φ` a closed immersion. Projective space over `Spec k` is the projective bundle of a free module, which turns that immersion into the datum relative very ampleness asks for. **The canonical morphism `φ_{ℒ,V} : X ⟶ 𝐏(V)`** is `AlgebraicGeometry.toProjectiveSpaceOfModule`, the morphism of [Stacks, Tag 0FCY](https://stacks.math.columbia.edu/tag/0FCY) read in a basis of `V`: the morphism `φ_{(ℒ, (s₀, …, sₙ))} : X ⟶ ℙⁿ_k` of the images of the basis, composed with the coordinate isomorphism `ℙⁿ_k ≅ 𝐏(V)` of the basis. The conclusion is stated for *every* basis of `V`, which is how the source's basis-free `φ_{ℒ,V}` is expressed here. That it is a closed immersion uses the twist identification at the canonical morphism together with the fact that the basis spans `V`, so that every member of `V` — in particular each separating section conditions (1) and (2) produce — is in the image of the comparison. **Generation of `ℒ` by `V`**, which is what makes `φ_{ℒ,V}` exist at all, is the one conclusion carrying a side condition, and the side condition is exactly the gap in the source's proof discussed next. ## The one-closed-point gap in the source The source's proof opens with "condition (1) implies in particular that the elements of `V` generate `ℒ` over `X`". That implication needs a *second* closed point: condition (1) applied to an ordered pair `(y, x)` of distinct closed points is what produces a section of `V` not vanishing at `x`. On a scheme with exactly one closed point both conditions can hold while `V` generates nothing, and then `φ_{ℒ,V}` does not exist; the module documentation of `StacksFrontier/AlgebraicGeometry/Variety/SeparatingPointsTangentVectors/Basic.lean` records two witnesses, both proper over `k`, namely `X = Spec k` with `ℒ = 𝒪_X` and `V = 0`, and `X = Spec (k[t]/t²)` with `ℒ = 𝒪_X` and `V = k · t`. Nothing is assumed about `X` on that account. Generation of `ℒ` by `V` appears in the conclusion guarded by its precise side condition — no closed point of `X` is the only one, which is vacuous on the empty scheme and fails only in the one-point case — and the closed-immersion clause is stated for each basis of `V` whose family of images generates `ℒ`, which is precisely the datum `φ_{ℒ,V}` is built from. Very ampleness, finite-dimensionality of `V`, and the closed-immersion clause carry no side condition at all. ## References * [Stacks Project, Tag 0E8S](https://stacks.math.columbia.edu/tag/0E8S) * [Stacks Project, Tag 0FCY](https://stacks.math.columbia.edu/tag/0FCY) * [Stacks Project, Tag 01ND](https://stacks.math.columbia.edu/tag/01ND) * [Stacks Project, Tag 01VM](https://stacks.math.columbia.edu/tag/01VM) * [Stacks Project, Tag 02O6](https://stacks.math.columbia.edu/tag/02O6) -/
<<<<< END library documentation on tag 0E8S, from Canonical.lean (module docstring, excerpt) >>>>>

## Tag 09RK (more-morphisms-lemma-factor-regular-immersion)

<<<<< BEGIN Stacks text as printed, tag 09RK >>>>>
\begin{lemma}
\label{lemma-factor-regular-immersion}
Let $i : Z \to Y$ and $j : Y \to X$ be immersions of schemes.
Assume
\begin{enumerate}
\item $X$ is locally Noetherian,
\item $j \circ i$ is a regular immersion, and
\item $i$ is perfect.
\end{enumerate}
Then $i$ and $j$ are regular immersions.
\end{lemma}
<<<<< END Stacks text as printed, tag 09RK >>>>>

<<<<< BEGIN opening of the section that contains tag 09RK >>>>>
\section{Perfect morphisms}
\label{section-perfect}

\noindent
In order to understand the material in this
section you have to understand the material of the section
on pseudo-coherent morphisms just a little bit.
For now the only thing you need to know is that a ring map
$A \to B$ is perfect if and only if it is pseudo-coherent
and $B$ has finite tor dimension as an $A$-module.
<<<<< END opening of the section that contains tag 09RK >>>>>

<<<<< BEGIN library documentation on tag 09RK, from PerfectFactor.lean (declaration docstring, excerpt) >>>>>
's. At a point `z` of `Z` the two kernels * `I = ker (O_{X, j (i z)} ⟶ O_{Y, i z})`, and * `J = ker (O_{X, j (i z)} ⟶ O_{Z, z})` are nested ideals of the Noetherian local ring `A = O_{X, j (i z)}`, with `J` generated by a regular sequence because `i ≫ j` is regular. Perfectness of `i` says that `A ⧸ J = O_{Z, z}` has finite projective dimension over `A ⧸ I = O_{Y, i z}`, which is the hypothesis of Stacks tag 09PV; that tag makes the map of cotangent spaces `I/𝔪I ⟶ J/𝔪J` injective, and Stacks tag 09PW then generates both `I` and `J/I` by regular sequences. Since `X` is locally Noetherian the resulting conditions on local rings are equivalent to regularity of the ideal sheaves, by Stacks tag 063I, so `i` is regular everywhere and `j` is regular at each point of `i(Z)`. ## Main results * `Stacks.AlgebraicGeometry.RegularIdealSheaf.exists_isRegular_ker_stalkMap_of_isRegularImmersion`: a regular immersion generates the kernel of each of its maps of local rings by a regular sequence. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.isRegularImmersion_of_exists_isRegular_ker_stalkMap`: the converse over a locally Noetherian target, which is the regular case of Stacks tag 063I read along an immersion. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.isOpen_regularStalkLocus`: the set of points of the source at which an immersion into a locally Noetherian scheme generates the kernel of its map of local rings by a regular sequence is open. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.isRegularImmersion_of_perfect`: **Stacks tag 09RK** for `i`. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.exists_opens_isRegularImmersion_comp_of_perfect`: **Stacks tag 09RK** for `j`, corrected (a Stacks erratum): `j` is a regular immersion on an open neighbourhood of the image of `i`. ## Implementation notes **The conclusion for `j` is stated on a neighbourhood of the image of `i`, and it has to be: a Stacks erratum.** The source's literal conclusion is that `i` *and* `j` are regular immersions, and that does not follow from its hypotheses. Over a field `k`, take `Z = Spec k`, `Y = Spec k ⊔ Spec k`, `X = Spec k ⊔ Spec k[ε]/(ε²)`, let `i` be the inclusion of the first component of `Y`, and let `j` be the identity on the first component and the reduced point `Spec k ↪ Spec k[ε]/(ε²)` on the second. Then `X` is locally Noetherian, being the spectrum of the Noetherian ring `k × k[ε]/(ε²)`, and `i` and `i ≫ j` are both the inclusion of a component, hence open immersions, hence regular immersions, so `i` is perfect; but `j` is not a regular immersion, because on the second component its ideal `(ε) ⊆ k[ε]/(ε²)` is generated by no weakly regular sequence — every element of `(ε)` kills `ε ≠ 0`. The refutation is `Stacks.Examples.not_forall_isRegularImmersion_of_perfect_of_isRegularImmersion_comp`. (The degenerate `Z = ∅` already shows the conclusion is unobtainable, but says nothing about where the failure lives; the example above does, and it satisfies the hypotheses with `Z` nonempty.) The source's own proof is local at the points of `i(Z)` — it produces, for each `z : Z`, a regular sequence generating the kernel of `O_{X, j (i z)} ⟶ O_{Y, i z}` — and says nothing at points of `Y` outside the image of `i`; in the example `i(Z)` is the first component, and the second is exactly where `j` fails. What those local conclusions do give is an open `V ⊆ Y` containing `i(Z)` with `V.ι ≫ j` a regular immersion, and that is what is proved here. The locus where the local conclusion holds is open by `isOpen_regularStalkLocus`, so `V` may be taken to be that locus itself rather than a un
<<<<< END library documentation on tag 09RK, from PerfectFactor.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RK, from OuterFactorNotRegularImmersion.lean (module docstring, excerpt) >>>>>
/-! # The outer factor of a perfect factorization need not be a regular immersion Stacks tag 09RK (Lemma 37.61.15) reads: *let `i : Z → Y` and `j : Y → X` be immersions of schemes; assume (1) `X` is locally Noetherian, (2) `j ∘ i` is a regular immersion, and (3) `i` is perfect; then `i` and `j` are regular immersions.* The conclusion about `j` is false as written, and this file refutes it. This is a **Stacks erratum**. The counterexample is a disjoint union, realized here as a coproduct of two affine schemes. Let `k` be a field, write `Z = Spec k` and put * `X = Spec k ⊔ Spec k[ε]/(ε²)`, * `Y = Spec k ⊔ Spec k`, * `j : Y ⟶ X` the identity on the first component and the reduced point `Spec k ↪ Spec k[ε]/(ε²)` on the second, * `i : Z ⟶ Y` the inclusion of the first component. Then `X` is locally Noetherian, being the spectrum of the Noetherian ring `k × k[ε]/(ε²)`. Both `i` and `j ∘ i` are the inclusion of a connected component, hence open immersions, hence regular immersions; so `i` is perfect and hypothesis (2) holds. But `j` is not a regular immersion: its restriction to the second component is the reduced point of the double point, whose ideal `(ε) ⊆ k[ε]/(ε²)` is generated by no weakly regular sequence, every element of it being a zerodivisor. The false step in the source is the inference from regularity of `i` and of `j ∘ i` to regularity of `j`. The source's argument is local at the points of `i(Z)` — it produces, for each `z : Z`, a regular sequence generating the kernel of `O_{X, j (i z)} ⟶ O_{Y, i z}` — and says nothing at points of `Y` outside `i(Z)`. Here `i(Z)` is the first component, and it is precisely on the second component that `j` fails to be regular. The corrected statement, which is what the source's own argument gives, is `Stacks.AlgebraicGeometry.RegularIdealSheaf.exists_opens_isRegularImmersion_comp_of_perfect`: there is an open `V ⊆ Y` containing `i(Z)` with `V.ι ≫ j` a regular immersion. Both that declaration and the refutation below carry the Stacks tag 09RK, the latter as the erratum's counterexample. ## Main results * `Stacks.Examples.not_forall_isRegularImmersion_of_perfect_of_isRegularImmersion_comp`: **the refutation of Stacks tag 09RK as stated**, the negation of the tag's own un
<<<<< END library documentation on tag 09RK, from OuterFactorNotRegularImmersion.lean (module docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RK, from PerfectFactor.lean (module docstring, excerpt) >>>>>
's. At a point `z` of `Z` the two kernels * `I = ker (O_{X, j (i z)} ⟶ O_{Y, i z})`, and * `J = ker (O_{X, j (i z)} ⟶ O_{Z, z})` are nested ideals of the Noetherian local ring `A = O_{X, j (i z)}`, with `J` generated by a regular sequence because `i ≫ j` is regular. Perfectness of `i` says that `A ⧸ J = O_{Z, z}` has finite projective dimension over `A ⧸ I = O_{Y, i z}`, which is the hypothesis of Stacks tag 09PV; that tag makes the map of cotangent spaces `I/𝔪I ⟶ J/𝔪J` injective, and Stacks tag 09PW then generates both `I` and `J/I` by regular sequences. Since `X` is locally Noetherian the resulting conditions on local rings are equivalent to regularity of the ideal sheaves, by Stacks tag 063I, so `i` is regular everywhere and `j` is regular at each point of `i(Z)`. ## Main results * `Stacks.AlgebraicGeometry.RegularIdealSheaf.exists_isRegular_ker_stalkMap_of_isRegularImmersion`: a regular immersion generates the kernel of each of its maps of local rings by a regular sequence. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.isRegularImmersion_of_exists_isRegular_ker_stalkMap`: the converse over a locally Noetherian target, which is the regular case of Stacks tag 063I read along an immersion. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.isOpen_regularStalkLocus`: the set of points of the source at which an immersion into a locally Noetherian scheme generates the kernel of its map of local rings by a regular sequence is open. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.isRegularImmersion_of_perfect`: **Stacks tag 09RK** for `i`. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.exists_opens_isRegularImmersion_comp_of_perfect`: **Stacks tag 09RK** for `j`, corrected (a Stacks erratum): `j` is a regular immersion on an open neighbourhood of the image of `i`. ## Implementation notes **The conclusion for `j` is stated on a neighbourhood of the image of `i`, and it has to be: a Stacks erratum.** The source's literal conclusion is that `i` *and* `j` are regular immersions, and that does not follow from its hypotheses. Over a field `k`, take `Z = Spec k`, `Y = Spec k ⊔ Spec k`, `X = Spec k ⊔ Spec k[ε]/(ε²)`, let `i` be the inclusion of the first component of `Y`, and let `j` be the identity on the first component and the reduced point `Spec k ↪ Spec k[ε]/(ε²)` on the second. Then `X` is locally Noetherian, being the spectrum of the Noetherian ring `k × k[ε]/(ε²)`, and `i` and `i ≫ j` are both the inclusion of a component, hence open immersions, hence regular immersions, so `i` is perfect; but `j` is not a regular immersion, because on the second component its ideal `(ε) ⊆ k[ε]/(ε²)` is generated by no weakly regular sequence — every element of `(ε)` kills `ε ≠ 0`. The refutation is `Stacks.Examples.not_forall_isRegularImmersion_of_perfect_of_isRegularImmersion_comp`. (The degenerate `Z = ∅` already shows the conclusion is unobtainable, but says nothing about where the failure lives; the example above does, and it satisfies the hypotheses with `Z` nonempty.) The source's own proof is local at the points of `i(Z)` — it produces, for each `z : Z`, a regular sequence generating the kernel of `O_{X, j (i z)} ⟶ O_{Y, i z}` — and says nothing at points of `Y` outside the image of `i`; in the example `i(Z)` is the first component, and the second is exactly where `j` fails. What those local conclusions do give is an open `V ⊆ Y` containing `i(Z)` with `V.ι ≫ j` a regular immersion, and that is what is proved here. The locus where the local conclusion holds is open by `isOpen_regularStalkLocus`, so `V` may be taken to be that locus itself rather than a un
<<<<< END library documentation on tag 09RK, from PerfectFactor.lean (module docstring, excerpt) >>>>>

## Tag 0C5H (resolve-lemma-extend-rational-map-blowing-up)

<<<<< BEGIN Stacks text as printed, tag 0C5H >>>>>
\begin{lemma}
\label{lemma-extend-rational-map-blowing-up}
Let $S$ be a scheme. Let $X$ be a scheme over $S$ which is
regular and has dimension $2$. Let $Y$ be a proper
scheme over $S$. Given an $S$-rational map $f : U \to Y$ from
$X$ to $Y$ there exists a sequence
$$
X_n \to X_{n - 1} \to \ldots \to X_1 \to X_0 = X
$$
and an $S$-morphism $f_n : X_n \to Y$ such that $X_{i + 1} \to X_i$
is the blowing up of $X_i$ at a closed point not lying over $U$
and $f_n$ and $f$ agree.
\end{lemma}
<<<<< END Stacks text as printed, tag 0C5H >>>>>

<<<<< BEGIN opening of the section that contains tag 0C5H >>>>>
\section{Dominating by quadratic transformations}
\label{section-dominating-by-quadratic}

\noindent
Using the result above we can prove that blowups in points dominate
any modification of a regular $2$ dimensional scheme.

\medskip\noindent
Let $X$ be a scheme. Let $x \in X$ be a closed point. As usual, we view
$i : x = \Spec(\kappa(x)) \to X$ as a closed subscheme.
The {\it blowing up $X' \to X$ of $X$ at $x$} is the blowing up of $X$
in the closed subscheme $x \subset X$. Observe that if $X$ is locally
Noetherian, then $X' \to X$ is projective (in particular proper) by
Divisors, Lemma \ref{divisors-lemma-blowing-up-projective}.
<<<<< END opening of the section that contains tag 0C5H >>>>>

<<<<< BEGIN library documentation on tag 0C5H, from DominateRationalMapDimTwo.lean (module docstring, excerpt) >>>>>
/-! # Dominating a rational map on a regular surface, with the inputs of Tag 0C5H discharged `Stacks.ResolutionOfSurfaces.exists_pointBlowupChain_resolving_partialMap` of `ResolutionOfSurfaces/QuadraticTransformations/DominateRationalMap.lean` is the argument of [Stacks, Tag 0C5H] with three inputs taken as arguments: `descent`, the local splitting of [Stacks, Tag 0AGT]; `domination`, [Stacks, Tag 0AHI]; and `reduction`, the enlargement of the domain of the rational map to a cofinite open. On a regular Noetherian scheme of dimension two all three are proved in this development, and the tag is stated and proved here. ## Main results * `Stacks.ResolutionOfSurfaces.exists_pointBlowupChain_resolving_partialMap_of_dim_two` — [Stacks, Tag 0C5H], for a regular Noetherian scheme of dimension two. ## Implementation notes The source assumes `X` regular of dimension two, not quasi-compact, and the statement is false without quasi-compactness (`errata.md`, entry 0C5H): on a disjoint union of infinitely many copies of the affine plane over a field, the rational map to the projective line given by `(x : y)` on every copy is undefined at infinitely many points, while a finite sequence of blowups at closed points is an isomorphism away from finitely many. A regular scheme is locally Noetherian, so the added hypothesis `[IsNoetherian X]` is exactly quasi-compactness, and it is also what the source's proof uses, through [Stacks, Tag 0BX7], [Stacks, Tag 0C4V] and [Stacks, Tag 0AHI]. Enlarging the domain is the valuative extension of [Stacks, Tag 0BX7](https://stacks.math.columbia.edu/tag/0BX7) across the codimension-one points of the indeterminacy locus, which on a regular scheme have discrete valuation rings for local rings; what is left has coheight two, hence is closed, and a closed subset of a Noetherian scheme all of whose points are closed is a finite set of points. The chain dominating the modification is `Stacks.ResolutionOfSurfaces.exists_pointBlowupChain_factorization_of_isProper`, the library's [Stacks, Tag 0AHI], which discharges `descent` and `domination` together. The declaration in `DominateRationalMap.lean` keeps its three inputs as arguments: it is the form the rest of the development was compiled against, and the statement below is an addition to it, not a replacement. That file's two private glue lemmas, `pointBlowupChain_mono` and `isIso_morphismRestrict_of_isIso_pullback_snd`, are reached through `import all` rather than copied. This file, and not `DominateRationalMap.lean`, is where `PointBlowupChainDominating.lean` is imported: that module rests on `PointBlowupDescent.lean`, which rests through `FactorizationBirationalMaps.lean` on `DominateRationalMap.lean`, so importing it there would close an import cycle. ## References * [Stacks Project, 
<<<<< END library documentation on tag 0C5H, from DominateRationalMapDimTwo.lean (module docstring, excerpt) >>>>>

## Tag 0BIC (resolve-lemma-embedded-resolution)

<<<<< BEGIN Stacks text as printed, tag 0BIC >>>>>
\begin{lemma}
\label{lemma-embedded-resolution}
Let $X$ be a regular scheme of dimension $2$. Let $Z \subset X$
be a proper closed subscheme such that every irreducible component
$Y \subset Z$ of dimension $1$ satisfies the equivalent conditions of
Lemma \ref{lemma-resolve-curve}. Then there exists a sequence
$$
X_n \to \ldots \to X_1 \to X
$$
of blowups in closed points such that the inverse image $Z_n$ of $Z$
in $X_n$ is an effective Cartier divisor supported on a strict normal crossings
divisor.
\end{lemma}
<<<<< END Stacks text as printed, tag 0BIC >>>>>

<<<<< BEGIN opening of the section that contains tag 0BIC >>>>>
\section{Embedded resolution}
\label{section-embedded}

\noindent
Given a curve on a surface there is a blowing up which turns the
curve into a strict normal crossings divisor. In this section we
will use that a one dimensional locally Noetherian scheme is normal if
and only if it is regular
(Algebra, Lemma \ref{algebra-lemma-characterize-dvr}).
We will also use that any point on a locally Noetherian
scheme specializes to a closed point
(Properties, Lemma \ref{properties-lemma-locally-Noetherian-closed-point}).
<<<<< END opening of the section that contains tag 0BIC >>>>>

<<<<< BEGIN library documentation on tag 0BIC, from NormalCrossingsResolution.lean (module docstring, excerpt) >>>>>
s of the inverse image (`Stacks.ResolutionOfSurfaces.resolvable_componentIdeal_comap_of_surfacePointBlowupChain`). 2. The irreducible components of `D`, with their reduced structures, form a finite family of configuration curves (`Stacks.ResolutionOfSurfaces.IsConfigCurve`): integral effective Cartier divisors, each regular or a resolvable curve. A component which is not a curve is a reduced point, and is regular. 3. Finitely many blowups make every member regular (`Stacks.ResolutionOfSurfaces.exists_pointBlowupChain_forall_isRegular`). 4. Finitely many more make any two members meet transversally and no three meet (`Stacks.ResolutionOfSurfaces.exists_pointBlowupChain_transverse`), and then the product of the members is a strict normal crossings divisor (`Stacks.ResolutionOfSurfaces.isStrictNormalCrossingsDivisor_prod_of_transverse`) whose support is that of the inverse image of `Z`. ## Implementation notes The conclusion is that of `Stacks.ResolutionOfSurfaces.exists_pointBlowupChain_comap_isStrictNormalCrossings`, under the source's hypotheses alone. The source's "proper closed subscheme" is taken as `IsNowhereDense (Z.support : Set X)`, as for [Stacks, Tag 0BIB]: the literal reading is not enough when `X` is disconnected, since for `X` a disjoint union of two affine planes and `Z` one of them the ideal sheaf of `Z` vanishes on that copy and stays zero under every inverse image. `X` is taken Noetherian rather than only locally Noetherian, again as for [Stacks, Tag 0BIB]: for `X` a disjoint union of countably many affine planes and `Z` the set of their origins, no finite sequence of blowups at closed points makes `Zₙ` a Cartier divisor. Both corrections are recorded in `errata.md`. The conclusion records that the support of `Zₙ` *equals* the support of the strict normal crossings divisor, which is what the source's argument gives and is stronger than "supported on". ## References * [Stacks Project, Tag 0BIC](https://stacks.math.columbia.edu/tag/0BIC) * [Stacks Project, Tag 0BIB](https://stacks.math.columbia.edu/tag/0BIB) * [Stacks Project, Tag 0BI4](https://stacks.math.columbia.edu/tag/0BI4) * [Stacks Project, Tag 0BI7](https://stacks.math.columbia.edu/tag/0BI7) * [Stacks Project, Tag 0BIA](https://stacks.math.columbia.edu/tag/0BIA) -/
<<<<< END library documentation on tag 0BIC, from NormalCrossingsResolution.lean (module docstring, excerpt) >>>>>

## Tag 0CXX (examples-lemma-non-formal-effectiveness)

<<<<< BEGIN Stacks text as printed, tag 0CXX >>>>>
\begin{lemma}
\label{lemma-non-formal-effectiveness}
Let $k$ be an algebraically closed field which is not the closure
of a finite field. Let $A$ be an abelian variety over $k$.
Let $\mathcal{X} = [\Spec(k)/A]$.
There exists an inverse system of $k$-algebras $R_n$
with surjective transition maps whose kernels are locally nilpotent
and a system $(\xi_n)$ of $\mathcal{X}$ lying over the system
$(\Spec(R_n))$ such that this system is not effective
in the sense of Artin's Axioms, Remark \ref{artin-remark-strong-effectiveness}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0CXX >>>>>

<<<<< BEGIN opening of the section that contains tag 0CXX >>>>>
\section{An algebraic stack not satisfying strong formal effectiveness}
\label{section-non-formal-effectiveness}

\noindent
This is \cite[Example 4.12]{Bhatt-Algebraize}.
Let $k$ be an algebraically closed field.
Let $A$ be an abelian variety over $k$.
Assume that $A(k)$ is not torsion (this always holds if $k$
is not the algebraic closure of a finite field).
Let $\mathcal{X} = [\Spec(k)/A]$.
We claim there exists an ideal $I \subset k[x, y]$
such that
$$
\mathcal{X}_{\Spec(k[x, y]^\wedge)}
\longrightarrow
\lim \mathcal{X}_{\Spec(k[x, y]/I^n)}
$$
is not essentially surjective. Namely, let $I$
be the ideal generated by $xy(x + y - 1)$.
Then $X_0 = V(I)$ consists of three copies of $\mathbf{A}^1_k$
glued into a triangle at three points. Hence we can make an infinite order
torsor $P_0$ for $A$ over $X_0$ by taking the trivial torsor
over the irreducible components of $X_0$ and glueing
using translation by nontorsion points.
Exactly as in the proof of Lemma \ref{lemma-not-essentially-surjective}
we can lift $P_0$ to a torsor $P_n$ over $X_n = \Spec(k[x, y]/I^n)$.
Since $k[x, y]^\wedge$ is a two dimensional regular domain
we see that any torsor $P$ for $A$ over $\Spec(k[x, y]^\wedge)$
is torsion (Lemmas \ref{lemma-torsors-over-two-dimensional-regular}
and \ref{lemma-torsors-over-field-torsion}). Hence the system of
torsors is not in the image of the displayed functor.
<<<<< END opening of the section that contains tag 0CXX >>>>>

<<<<< BEGIN library documentation on tag 0CXX, from NonEffectiveSystemAbelian.lean (declaration docstring, excerpt) >>>>>
/-- **Stacks Project, Tag 0CXX.** Let `k` be an algebraically closed field which is not the algebraic closure of a finite field, let `A` be an abelian variety over `k` with `1 ≤ dim A`, and let `𝒳 = [Spec(k)/A]` over the big fppf site of `Spec k`. There are an inverse system `R` of `k`-algebras with a limit cone `cS`, whose transition maps are surjective with locally nilpotent kernels, and a system `ξ` of objects of `𝒳` lying over the spectra of the levels of `R` (through the isomorphisms `f`, compatible with the transition maps), together with the cocone `c` of the base it maps to, whose vertex is the spectrum of the limit (through `fL`, compatible with the legs and with the structure morphism to `Spec k`), such that `ξ` is not effective over `c` in the sense of Tag 0CXT. The condition `1 ≤ dim A` is not in the source, whose statement fails for the zero abelian variety (`errata.md`, entry of 2026-10-28). The system is the one of the discussion before the lemma, over the function field `K = k(A)`: `R_n = K[x, y] ⧸ (xy(x + y - 1)) ^ (n + 1)` and `ξ_n` glued along the generic point of `A`. The hypothesis on `k` is not used; it is the source's. -/
<<<<< END library documentation on tag 0CXX, from NonEffectiveSystemAbelian.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0CXX, from NonEffectiveSystemAbelian.lean (module docstring, excerpt) >>>>>
/-! # A non-effective system of objects of `[Spec(k)/A]` (Stacks 0CXX) Let `k` be an algebraically closed field which is not the algebraic closure of a finite field and let `A` be an abelian variety over `k` of dimension at least one. This file proves Stacks 0CXX: there are an inverse system of `k`-algebras `R_n`, with surjective transition maps whose kernels are locally nilpotent, and a system `(ξ_n)` of objects of `𝒳 = [Spec(k)/A]` over the spectra of the `R_n` which is not effective in the sense of Stacks 0CXT. As printed, Stacks 0CXX has no condition on the dimension of `A`, and it fails for the zero abelian variety `A = Spec k`, over which `[Spec(k)/A]` is the final stack and every system is effective (`errata.md`, entry of 2026-10-28, "0CXX, the zero abelian variety"); the statement here carries the correction `1 ≤ dim A`. The system is that of the discussion before Stacks 0CXX, run over the function field `K = k(A)` of `A` instead of over `k`: * `R_n = K[x, y] ⧸ (xy(x + y - 1)) ^ (n + 1)`, the thickenings of the triangle over `K`, regarded as `k`-algebras (`Deformation.Artin.powQuotientDiagram`); its limit is the completion `K[x, y]^∧` (`Deformation.Artin.isLimitAdicCompletionCone`); * `ξ_n` is the object of `𝒳` over `Spec R_n` glued from trivial torsors along the generic point `η : Spec K ⟶ A` (`Deformation.Artin.triangleSystem`); * the class of `ξ_0` in `H¹_fppf(Spec R_0, A)` has infinite order, because `η` is not a torsion point when `dim A ≥ 1` (`Deformation.Artin.not_isOfFinAddOrder_quotientStackTrivialActionClass_triangleObject`, through Stacks 0AEN); * every object of `𝒳` over `Spec K[x, y]^∧` has a class of finite order, since `K[x, y]^∧` is a two dimensional regular Noetherian domain (Stacks 0AF9 and 0AFA, `isOfFinAddOrder_quotientStackTrivialActionClass_of_iso_spec_triangleCompletion` in the namespace `AlgebraicGeometry.Space.GroupAlgebraicSpace`). A morphism of `𝒳` from `ξ_0` to an object over the limit would make the first class the restriction of the second, so the system is not effective (`Deformation.Artin.not_isEffectiveSystem_of_not_isOfFinAddOrder_of_addMonoidHom`). The source glues along a non-torsion point of `A(k)`, whose existence it does not prove (for countable `k` it is a theorem of Frey and Jarden, recorded in `errata.md`, entry of 2026-10-28 on 0AFB). The lemma asks for some inverse system of `k`-algebras, not a specific one, and over `K` the generic point is a non-torsion point whose existence is elementary; this is why the hypothesis that `k` is not the algebraic closure of a finite field is not used. It is kept so that the statement ha
<<<<< END library documentation on tag 0CXX, from NonEffectiveSystemAbelian.lean (module docstring, excerpt) >>>>>

## Tag 0DS6 (stacks-geometry-lemma-dims-of-images-two)

<<<<< BEGIN Stacks text as printed, tag 0DS6 >>>>>
\begin{lemma}
\label{lemma-dims-of-images-two}
Let $f: \mathcal{T} \to \mathcal{X}$ be a locally of finite type
morphism of Jacobson, pseudo-catenary, and locally Noetherian
algebraic stacks
which is quasi-DM,
whose source is irreducible and whose target is quasi-separated,
and let $\mathcal{Z} \hookrightarrow \mathcal{X}$ denote the scheme-theoretic
image of $\mathcal{T}$.
Then $\dim \mathcal{Z} \leq \dim \mathcal{T}$,
and furthermore, exactly one of the following two conditions holds:
\begin{enumerate}
\item for every finite type point $t \in |T|,$
we have
$\dim_t(\mathcal{T}_{f(t)}) > 0,$ in which
case $\dim \mathcal{Z} < \dim \mathcal{T}$; or
\item   $\mathcal{T}$ and $\mathcal{Z}$
are of the same dimension.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DS6 >>>>>

<<<<< BEGIN opening of the section that contains tag 0DS6 >>>>>
\section{Dimension theory of algebraic stacks}
\label{section-dimension-of-algebraic-stacks}

\noindent
The main results on the dimension theory of algebraic stacks in the
literature that we are aware of are those of \cite{Osserman}, which
makes a study of the notions of codimension and relative dimension. We
make a more detailed examination of the notion of the dimension of an
algebraic stack at a point, and prove various results
relating the dimension of the fibres of a morphism at a point in the source
to the dimension of its source and target.  We also prove a result
(Lemma \ref{lemma-dimension-formula} below) which
allow us (under suitable hypotheses) to compute the dimension of
an algebraic stack at a point in terms of a versal ring.

\medskip\noindent
While we haven't always tried to optimise our results, we have
largely tried to avoid making unnecessary hypotheses.  However, in some
of our results, in which we compare certain properties of an algebraic
stack to the properties of a versal ring to this
stack at a point, we have restricted our attention
to the case of algebraic stacks that are locally finitely presented
over a locally Noetherian scheme base, all of whose local rings are
$G$-rings. This gives us the convenience of having Artin approximation
available to compare the geometry of the versal ring to the geometry
of the stack itself.  However, this restrictive hypothesis
may not be necessary for the truth
of all of the various statements that we prove.
Since it is satisfied in the applications that we have in mind,
though, we have been content to make it when it helps.

\medskip\noindent
If $X$ is a scheme, then we define the dimension $\dim(X)$ of $X$
to be the Krull dimension of the
topological space underlying $X$,
while if $x$ is a point of $X$,
then we define the dimension $\dim_x (X)$ of $X$ at $x$ to be the
minimum of the dimensions of the open subsets $U$ of $X$ containing
$x$, see
Properties, Definition \ref{properties-definition-dimension}.
One has the relation $\dim(X) = \sup_{x \in X} \dim_x(X)$, see
Properties, Lemma \ref{properties-lemma-dimension}.
If $X$ is locally Noetherian, then $\dim_x(X)$ coincides with the supremum
of the di
<<<<< END opening of the section that contains tag 0DS6 >>>>>

<<<<< BEGIN library documentation on tag 0DS6, from DimensionSchemeTheoreticImage.lean (declaration docstring, excerpt) >>>>>
`dim_t(𝒯_{f(t)}) > 0` at every finite type point `t ∈ |𝒯|`, in which case `dim(𝒵) < dim(𝒯)`, or `𝒯` and `𝒵` have the same dimension. ## Main definitions * `AlgebraicGeometry.Stack.closedSubstackDimension` is the dimension of Stacks 0AFP of the closed substack cut out by a property of the objects of a locally Noetherian algebraic stack. ## Main results * `AlgebraicGeometry.Stack.AlgebraicStacks.isImmersion_of_isClosedImmersion`: a closed immersion of algebraic stacks is an immersion. * `AlgebraicGeometry.Stack.isLocallyNoetherianStack_of_isClosedSubstack`: a closed substack of a locally Noetherian algebraic stack is locally Noetherian, so it has a dimension. * `AlgebraicGeometry.Stack.dimension_eq_dimensionAtPoint_of_isConstant`: a stack whose dimension at a point does not depend on the point has that value as its dimension. * `AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension` and `AlgebraicGeometry.Stack.xor_relativeDimension_pos_and_lt_dimension_eq`: the order-theoretic steps of the two conclusions of **Stacks 0DS6**, from the two conclusions of Stacks 0DS4 and the non-negativity of Stacks 0DS5 as inputs. * `exists_isOpen_dimension_eq_add_relativeStackDimensionAt_of_isQuasiCompactMorphism` and `dimension_le_closedSubstackDimension_add_relativeStackDimensionAt_of_isQuasiCompactMorphism`: the content of **Stacks 0DS4** for a quasi-compact `f`. * `AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension_of_isQuasiCompactMorphism`: **Stacks 0DS6**, the inequality `dim(𝒵) ≤ dim(𝒯)`, under the hypotheses of the source. * `closedSubstackDimension_le_dimension_and_xor_relativeDimension_pos_of_ne_top`: **Stacks 0DS6**, the exactly-one clause, for `dim(𝒯)` finite (erratum: false as written when `dim(𝒯) = dim(𝒵) = ∞`, by `AlgebraicGeometry.Stack.not_forall_xor_relativeDimension_pos`). * `AlgebraicGeometry.Stack.dimension_le_closedSubstackDimension_add_relativeStackDimensionAt` and `AlgebraicGeometry.Stack.exists_isOpen_dimension_eq_add_relativeStackDimensionAt`: **Stacks 0DS4**, the inequality and the generic equality. ## Implementation notes What Stacks 0DS4 contributes to the two statements of Stacks 0DS6 is the passage from the dimension `dim(𝒯)` of Stacks 0AFP to the dimension `dim_t(𝒯)` of Stacks 0AFN at a point: on an irreducible stack the latter does not depend on the point, by Stacks 0DRX, and so the supremum defining the former is attained at every point. That passage is `AlgebraicGeometry.Stack.dimension_eq_dimensionAtPoint_of_isConstant`, and it is all that the two statements of Stacks 0DS4 below prove: the constancy of Stacks 0DRX and the form that the inequality and the generic equality take at the points of `𝒯` are their hypotheses. The pointwise form is what the source's own argument produces, by comparing a smooth chart of `f` with a smooth chart of a scheme theoretically dominant open of `𝒳` and reducing to the statement for a dominant morphism of irreducible locally Noetherian schemes; none of that reduction is available. The statements of Stacks 0DS6 are earlier than those of Stacks 0DS4 and keep their own hypotheses. There the relative dimension of Stacks 0DRL is an abstract function `|𝒯| → EInt`, and the two conclusions of Stacks 0DS4 and the non-negativity of Stacks 0DS5 (which rests on Stacks 0AFM) are hypotheses on it, named for the tag that supplies each; the conclusions are those of Stacks 0DS6 itself, unweakened. The hypothesis of generic equality is used only through the existence of a single point at which the equality of Stacks 0DS4 holds, and is stated in that weaker form. The statements of Stacks 
<<<<< END library documentation on tag 0DS6, from DimensionSchemeTheoreticImage.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DS6, from DimensionSchemeTheoreticImage.lean (module docstring, excerpt) >>>>>
`dim_t(𝒯_{f(t)}) > 0` at every finite type point `t ∈ |𝒯|`, in which case `dim(𝒵) < dim(𝒯)`, or `𝒯` and `𝒵` have the same dimension. ## Main definitions * `AlgebraicGeometry.Stack.closedSubstackDimension` is the dimension of Stacks 0AFP of the closed substack cut out by a property of the objects of a locally Noetherian algebraic stack. ## Main results * `AlgebraicGeometry.Stack.AlgebraicStacks.isImmersion_of_isClosedImmersion`: a closed immersion of algebraic stacks is an immersion. * `AlgebraicGeometry.Stack.isLocallyNoetherianStack_of_isClosedSubstack`: a closed substack of a locally Noetherian algebraic stack is locally Noetherian, so it has a dimension. * `AlgebraicGeometry.Stack.dimension_eq_dimensionAtPoint_of_isConstant`: a stack whose dimension at a point does not depend on the point has that value as its dimension. * `AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension` and `AlgebraicGeometry.Stack.xor_relativeDimension_pos_and_lt_dimension_eq`: the order-theoretic steps of the two conclusions of **Stacks 0DS6**, from the two conclusions of Stacks 0DS4 and the non-negativity of Stacks 0DS5 as inputs. * `exists_isOpen_dimension_eq_add_relativeStackDimensionAt_of_isQuasiCompactMorphism` and `dimension_le_closedSubstackDimension_add_relativeStackDimensionAt_of_isQuasiCompactMorphism`: the content of **Stacks 0DS4** for a quasi-compact `f`. * `AlgebraicGeometry.Stack.closedSubstackDimension_le_dimension_of_isQuasiCompactMorphism`: **Stacks 0DS6**, the inequality `dim(𝒵) ≤ dim(𝒯)`, under the hypotheses of the source. * `closedSubstackDimension_le_dimension_and_xor_relativeDimension_pos_of_ne_top`: **Stacks 0DS6**, the exactly-one clause, for `dim(𝒯)` finite (erratum: false as written when `dim(𝒯) = dim(𝒵) = ∞`, by `AlgebraicGeometry.Stack.not_forall_xor_relativeDimension_pos`). * `AlgebraicGeometry.Stack.dimension_le_closedSubstackDimension_add_relativeStackDimensionAt` and `AlgebraicGeometry.Stack.exists_isOpen_dimension_eq_add_relativeStackDimensionAt`: **Stacks 0DS4**, the inequality and the generic equality. ## Implementation notes What Stacks 0DS4 contributes to the two statements of Stacks 0DS6 is the passage from the dimension `dim(𝒯)` of Stacks 0AFP to the dimension `dim_t(𝒯)` of Stacks 0AFN at a point: on an irreducible stack the latter does not depend on the point, by Stacks 0DRX, and so the supremum defining the former is attained at every point. That passage is `AlgebraicGeometry.Stack.dimension_eq_dimensionAtPoint_of_isConstant`, and it is all that the two statements of Stacks 0DS4 below prove: the constancy of Stacks 0DRX and the form that the inequality and the generic equality take at the points of `𝒯` are their hypotheses. The pointwise form is what the source's own argument produces, by comparing a smooth chart of `f` with a smooth chart of a scheme theoretically dominant open of `𝒳` and reducing to the statement for a dominant morphism of irreducible locally Noetherian schemes; none of that reduction is available. The statements of Stacks 0DS6 are earlier than those of Stacks 0DS4 and keep their own hypotheses. There the relative dimension of Stacks 0DRL is an abstract function `|𝒯| → EInt`, and the two conclusions of Stacks 0DS4 and the non-negativity of Stacks 0DS5 (which rests on Stacks 0AFM) are hypotheses on it, named for the tag that supplies each; the conclusions are those of Stacks 0DS6 itself, unweakened. The hypothesis of generic equality is used only through the existence of a single point at which the equality of Stacks 0DS4 holds, and is stated in that weaker form. The statements of Stacks 
<<<<< END library documentation on tag 0DS6, from DimensionSchemeTheoreticImage.lean (module docstring, excerpt) >>>>>

## Tag 0935 (sites-modules-lemma-sections-over-quasi-compact)

<<<<< BEGIN Stacks text as printed, tag 0935 >>>>>
\begin{lemma}
\label{lemma-sections-over-quasi-compact}
Let $\mathcal{C}$ be a site. Let $W$ be a quasi-compact
object of $\mathcal{C}$.
\begin{enumerate}
\item The functor $\Sh(\mathcal{C}) \to \textit{Sets}$,
$\mathcal{F} \mapsto \mathcal{F}(W)$ commutes with coproducts.
\item Let $\mathcal{O}$ be a sheaf of rings on $\mathcal{C}$. The functor
$\textit{Mod}(\mathcal{O}) \to \textit{Ab}$,
$\mathcal{F} \mapsto \mathcal{F}(W)$
commutes with direct sums.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0935 >>>>>

<<<<< BEGIN opening of the section that contains tag 0935 >>>>>
\section{Towards constructible modules}
\label{section-constructible}

\noindent
Recall that a quasi-compact object of a site is roughly an object
such that every covering of it can be refined by a finite covering
(the actual definition is slightly more involved, see
Sites, Section \ref{sites-section-quasi-compact}). It turns out that
if every object of a site has a covering by quasi-compact objects, then
the modules $j_!\mathcal{O}_U$ with $U$ quasi-compact form a particularly
nice set of generators for the category of all modules.
<<<<< END opening of the section that contains tag 0935 >>>>>

<<<<< BEGIN library documentation on tag 0935, from SetCoproductSections.lean (declaration docstring, excerpt) >>>>>
/-- **Stacks 0935, the content of the proof of part (1).** Let `W` be a quasi-compact object of a site and let `f` be a family of sheaves of sets. Sections over `W` carry the presentation of `∐ f` as the filtered colimit of its finite sub-coproducts to a colimit of sets: the sections over `W` of `∐_{i ∈ I} f i` are the filtered colimit, over the finite subsets `E ⊆ I`, of the sections over `W` of `∐_{i ∈ E} f i`. This is the whole of the source's argument for part (1). Part (1) itself, that sections over `W` commute with coproducts, is false as stated; see the module documentation and `not_preservesColimitsOfShape_pempty_of_bot_mem`. -/
<<<<< END library documentation on tag 0935, from SetCoproductSections.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0935, from SetCoproductSections.lean (module docstring, excerpt) >>>>>
/-! ### Part (1) of the source is false as stated -/
<<<<< END library documentation on tag 0935, from SetCoproductSections.lean (module docstring, excerpt) >>>>>

## Tag 0EZK (etale-cohomology-lemma-sections-upstairs-submersive)

<<<<< BEGIN Stacks text as printed, tag 0EZK >>>>>
\begin{lemma}
\label{lemma-sections-upstairs-submersive}
Let $S$ be a scheme. Let $f : X \to S$ be a morphism such that
\begin{enumerate}
\item $f$ is submersive, and
\item the geometric fibres of $f$ are connected.
\end{enumerate}
Let $\mathcal{F}$ be a sheaf on $S_\etale$.
Then $\Gamma(S, \mathcal{F}) = \Gamma(X, f^{-1}_{small}\mathcal{F})$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EZK >>>>>

<<<<< BEGIN opening of the section that contains tag 0EZK >>>>>
\section{Comparing topologies}
\label{section-compare-topologies}

\noindent
In this section we start studying what happens when you compare
sheaves with respect to different topologies.
<<<<< END opening of the section that contains tag 0EZK >>>>>

<<<<< BEGIN library documentation on tag 0EZK, from SubmersiveSections.lean (declaration docstring, excerpt) >>>>>
/-! # Global sections under a universally submersive morphism with connected fibres Let `f : X ⟶ S` be universally submersive with geometrically connected fibres. Pulling back a sheaf of sets on the small étale site of `S` to the small étale site of `X` does not change its global sections: `Γ(S, F) = Γ(X, f^{-1} F)`. ## The shape of the argument The comparison map `Γ(S, F) ⟶ Γ(X, f^{-1} F)` is the one induced by the unit of the inverse-image/direct-image adjunction, using that base change `S.Etale ⥤ X.Etale` is a final functor, so that global sections upstairs are the limit of the sections over base changes of objects downstairs. Injectivity comes from the surjectivity of `f`: for two global sections the locus where their germs agree is an open `W` of the base, and `W` pulls back to the corresponding locus upstairs, so a section agreeing everywhere upstairs agrees everywhere downstairs. Surjectivity is local. The stalk of `f^{-1} F` at a geometric point `x` of `X` is the stalk of `F` at `x ≫ f`, so a germ of `f^{-1} F` is represented by an étale neighbourhood `V` of `S` and a section `s` of `F` over `V`. The agreement locus of the pullback of `s` with the given global section `t` of `f^{-1} F` is open, and over a geometric fibre of `f` the sheaf `f^{-1} F` becomes constant, so that locus is also closed; connectedness of the fibres makes it saturated for the base change of `f` along `V`, and submersivity of that base change then descends it to an open of `V`. This produces an étale covering of `S` over which `t` comes from sections of `F`, which glue by the injectivity already proved. ## Stacks erratum Only the base changes of `f` along étale morphisms are ever asked to be submersive, and plain submersivity of `f` does not give that. The source states the tag with `f` merely submersive, and in that form it is FALSE; the hypothesis of universal submersivity carried here is the corrected one, not a convenience. The counterexample is in characteristic `2`. Let `k` be a field of characteristic `2`, let `A = {g ∈ k[t] ∣ g(0) = g(1)}` be the node — the affine line with `t = 0` and `t = 1` glued — and let `B = k[t, 1/t]` be the affine line with `t = 0` removed. The morphism `f : Spec B ⟶ Spec A` is the homeomorphism described in the Stacks proof: it is bijective because the node has already glued the removed point `t = 0` to the surviving point `t = 1`, and it is submersive with geometrically connected fibres, while being neither integral nor universally submersive. Let `a = t² + t`, which lies in `A` because `a(0) = 0 = a(1)` in characteristic `2`, and let `T = Spec A[z]/(z² + z + a)`, the connected étale double cover of `Spec A` — étale because the derivative of `z² + z + a` in `z` is the unit `1`. Take `F = h_T`, the functor of points of `T`. Then `Γ(S, F)` is EMPTY: a root of `z² + z + a` in `k[t]` is `t` or `t + 1`, and neither takes the same value at `0` and at `1`, so neither lies in `A`. But `Γ(X, f⁻¹F)` has TWO elements, `t` and `t + 1`, both of which lie in `B`. So the claimed equality `Γ(S, F) = Γ(X, f⁻¹F)` fails, and the base change `X ×_S T ⟶ T` is a disjoint union of two copies of `X` mapping bijectively but not homeomorphically onto `T`, which is exactly the step of the source proof that submersivity alone does not license. ## Main results * `Stacks.EtaleCohomology.isIso_globalSectionsSmallEtaleInverseImage` — the canonical comparison from global sections downstairs to global sections of the inverse image upstairs is an isomorphism. This is the tag i
<<<<< END library documentation on tag 0EZK, from SubmersiveSections.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZK, from SubmersiveSections.lean (module docstring, excerpt) >>>>>
/-! # Global sections under a universally submersive morphism with connected fibres Let `f : X ⟶ S` be universally submersive with geometrically connected fibres. Pulling back a sheaf of sets on the small étale site of `S` to the small étale site of `X` does not change its global sections: `Γ(S, F) = Γ(X, f^{-1} F)`. ## The shape of the argument The comparison map `Γ(S, F) ⟶ Γ(X, f^{-1} F)` is the one induced by the unit of the inverse-image/direct-image adjunction, using that base change `S.Etale ⥤ X.Etale` is a final functor, so that global sections upstairs are the limit of the sections over base changes of objects downstairs. Injectivity comes from the surjectivity of `f`: for two global sections the locus where their germs agree is an open `W` of the base, and `W` pulls back to the corresponding locus upstairs, so a section agreeing everywhere upstairs agrees everywhere downstairs. Surjectivity is local. The stalk of `f^{-1} F` at a geometric point `x` of `X` is the stalk of `F` at `x ≫ f`, so a germ of `f^{-1} F` is represented by an étale neighbourhood `V` of `S` and a section `s` of `F` over `V`. The agreement locus of the pullback of `s` with the given global section `t` of `f^{-1} F` is open, and over a geometric fibre of `f` the sheaf `f^{-1} F` becomes constant, so that locus is also closed; connectedness of the fibres makes it saturated for the base change of `f` along `V`, and submersivity of that base change then descends it to an open of `V`. This produces an étale covering of `S` over which `t` comes from sections of `F`, which glue by the injectivity already proved. ## Stacks erratum Only the base changes of `f` along étale morphisms are ever asked to be submersive, and plain submersivity of `f` does not give that. The source states the tag with `f` merely submersive, and in that form it is FALSE; the hypothesis of universal submersivity carried here is the corrected one, not a convenience. The counterexample is in characteristic `2`. Let `k` be a field of characteristic `2`, let `A = {g ∈ k[t] ∣ g(0) = g(1)}` be the node — the affine line with `t = 0` and `t = 1` glued — and let `B = k[t, 1/t]` be the affine line with `t = 0` removed. The morphism `f : Spec B ⟶ Spec A` is the homeomorphism described in the Stacks proof: it is bijective because the node has already glued the removed point `t = 0` to the surviving point `t = 1`, and it is submersive with geometrically connected fibres, while being neither integral nor universally submersive. Let `a = t² + t`, which lies in `A` because `a(0) = 0 = a(1)` in characteristic `2`, and let `T = Spec A[z]/(z² + z + a)`, the connected étale double cover of `Spec A` — étale because the derivative of `z² + z + a` in `z` is the unit `1`. Take `F = h_T`, the functor of points of `T`. Then `Γ(S, F)` is EMPTY: a root of `z² + z + a` in `k[t]` is `t` or `t + 1`, and neither takes the same value at `0` and at `1`, so neither lies in `A`. But `Γ(X, f⁻¹F)` has TWO elements, `t` and `t + 1`, both of which lie in `B`. So the claimed equality `Γ(S, F) = Γ(X, f⁻¹F)` fails, and the base change `X ×_S T ⟶ T` is a disjoint union of two copies of `X` mapping bijectively but not homeomorphically onto `T`, which is exactly the step of the source proof that submersivity alone does not license. ## Main results * `Stacks.EtaleCohomology.isIso_globalSectionsSmallEtaleInverseImage` — the canonical comparison from global sections downstairs to global sections of the inverse image upstairs is an isomorphism. This is the tag i
<<<<< END library documentation on tag 0EZK, from SubmersiveSections.lean (module docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EZK, from SubmersiveSectionsEtaleBaseChange.lean (module docstring, excerpt) >>>>>
/-! # Global sections under a morphism submersive after every étale base change Let `f : X ⟶ S` have geometrically connected fibres, and suppose that for every étale morphism `g : V ⟶ S` the base change `V ×_S X ⟶ V` of `f` is submersive. Then pulling back a sheaf of sets on the small étale site of `S` to the small étale site of `X` does not change its global sections: `Γ(S, F) = Γ(X, f⁻¹F)`. This is Stacks Tag 0EZK under the exact corrected hypothesis of the Stacks erratum: the source asks only that `f` be submersive, which is not enough (see the characteristic-`2` counterexample in the docstring of `Stacks.EtaleCohomology.globalSectionsSmallEtaleInverseImageIso`). The universally submersive case is `Stacks.EtaleCohomology.isIso_globalSectionsSmallEtaleInverseImage`; the statements here assume only what the descent step of the proof consumes. The injectivity and surjectivity lemmas of `StacksFrontier.AlgebraicGeometry.EtaleCohomology.SubmersiveSections` are private there and are read here through `import all`. ## Main results * `Stacks.EtaleCohomology.isIso_globalSectionsSmallEtaleInverseImage_of_etaleBaseChange` — the canonical comparison `Γ(S, F) ⟶ Γ(X, f⁻¹F)` is an isomorphism, naturally in `F`. * `Stacks.EtaleCohomology.globalSectionsSmallEtaleInverseImageIsoOfEtaleBaseChange` — the same statement packaged as an isomorphism of global-sections functors. ## References * [Stacks Project, Tag 0EZK](https://stacks.math.columbia.edu/tag/0EZK) -/
<<<<< END library documentation on tag 0EZK, from SubmersiveSectionsEtaleBaseChange.lean (module docstring, excerpt) >>>>>

## Tag 0DHN (spaces-simplicial-lemma-ph-hypercovering-equivalence-bounded)

<<<<< BEGIN Stacks text as printed, tag 0DHN >>>>>
\begin{lemma}
\label{lemma-ph-hypercovering-equivalence-bounded}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
Let $U$ be a simplicial algebraic space over $S$. Let $a : U \to X$
be an augmentation.
Let $\mathcal{A} \subset \textit{Ab}(U_\etale)$
denote the weak Serre subcategory of cartesian abelian sheaves.
If $U$ is a proper hypercovering of $X$, then
the functor $a^{-1}$ defines an equivalence
$$
D^+(X_\etale) \longrightarrow D_\mathcal{A}^+(U_\etale)
$$
with quasi-inverse $Ra_*$. Here $a : \Sh(U_\etale) \to \Sh(X_\etale)$
is as in Section \ref{section-simplicial-algebraic-spaces}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0DHN >>>>>

<<<<< BEGIN opening of the section that contains tag 0DHN >>>>>
\section{Proper hypercoverings of algebraic spaces}
\label{section-proper-hypercovering-spaces}

\noindent
This section is the analogue of Section \ref{section-proper-hypercovering}
for the case of algebraic spaces.
The reader who wishes to do so, can replace ``algebraic space''
everywhere with ``scheme'' and get equally valid results.
This has the advantage of replacing the references to
More on Cohomology of Spaces, Section
\ref{spaces-more-cohomology-section-ph-etale}
with references to
\'Etale Cohomology, Section \ref{etale-cohomology-section-ph-etale}.

\medskip\noindent
We fix a base scheme $S$.
Let $X$ be an algebraic space over $S$ and let $U$ be a simplicial
algebraic space over $S$. Assume we have an augmentation
$$
a : U \to X
$$
See Section \ref{section-simplicial-algebraic-spaces}.
We say that $U$ is a {\it proper hypercovering} of $X$ if
\begin{enumerate}
\item $U_0 \to X$ is proper and surjective,
\item $U_1 \to U_0 \times_X U_0$ is proper and surjective,
\item $U_{n + 1} \to (\text{cosk}_n\text{sk}_n U)_{n + 1}$
is proper and surjective for $n \geq 1$.
\end{enumerate}
The category of algebraic spaces over $S$ has all finite limits, hence the
coskeleta used in the formulation above exist.
$$
\fbox{Principle: Proper hypercoverings can be
used to compute \'etale cohomology.}
$$
The key idea behind the proof of the principle is to compare the
ph and \'etale topologies on the category $\textit{Spaces}/S$.
Namely, the ph topology is stronger than the \'etale topology and we have
(a) a proper surjective map defines a ph covering, and
(b) ph cohomology of sheaves pulled back from the small \'etale site
agrees with \'etale cohomology as we have seen in
More on Cohomology of Spaces, Section
\ref{spaces-more-cohomology-section-ph-etale}.

\medskip\noindent
All results in this section generalize to the case
where $U \to X$ is merely a ``ph hypercovering'', meaning a
hypercovering of $X$ in the site $(\textit{Spaces}/S)_{ph}$
as defined in Section \ref{section-hypercovering}. If we ever need
this, we will precisely formulate and prove this here.
<<<<< END opening of the section that contains tag 0DHN >>>>>

<<<<< BEGIN library documentation on tag 0DHN, from ProperHypercoveringTorsionDerivedEquivalence.lean (declaration docstring, excerpt) >>>>>
ce over `S`, `U` a simplicial algebraic space over `S` and `a : U → X` an augmentation, and let `𝒜 ⊂ Ab(U_étale)` be the weak Serre subcategory of cartesian abelian sheaves. If `U` is a proper hypercovering of `X`, then `a⁻¹` defines an equivalence `D⁺_tors(X_étale) ⟶ D⁺_{𝒜, tors}(U_étale)` with quasi-inverse `Ra_*`, where `a : Sh(U_étale) → Sh(X_étale)` is the morphism of topoi of Section 0DE7, `D⁺_tors(X_étale)` consists of the bounded below complexes with torsion cohomology sheaves and `D⁺_{𝒜, tors}(U_étale)` of those whose cohomology sheaves are cartesian and torsion. The functors are identified by `AlgebraicGeometry.Space.derivedPlusTorsionEquivalenceOfIsProperHypercovering_functor` and `AlgebraicGeometry.Space.derivedPlusTorsionEquivalenceOfIsProperHypercovering_inverse`. The source states this for `D⁺(X_étale) ⟶ D⁺_𝒜(U_étale)`, and as written it is false: its proof uses Stacks 0DHL, whose proof cites Stacks 0DGU, which holds only for complexes with torsion cohomology sheaves. For a counterexample with rational coefficients let `X` be a normal surface over an algebraically closed field with a cusp singularity `x`, let `π : X̃ → X` be a resolution whose exceptional curve `E` over `x` is a cycle of rational curves, and let `U` be the Čech nerve of the proper surjective morphism `X̃ ⊔ {x} → X`, a proper hypercovering. If `a⁻¹` were fully faithful on `D⁺(X_étale)` with quasi-inverse `Ra_*`, then `ℚ = Ra_*a⁻¹ℚ`, and the spectral sequence of the hypercovering would give `H²(X_étale, ℚ) ≠ 0`, coming from `H¹(E, ℚ) = ℚ`; but `Hⁱ(X_étale, ℚ) = 0` for `i > 0` because `X` is normal. The torsion hypothesis is therefore part of the statement, and this is the corrected form. The erratum, with the counterexample checked in full, is recorded in `errata.md` (batch of 2026-11-06). The proof is the source's: Stacks 0DHK (`a⁻¹` on abelian sheaves is fully faithful with essential image the cartesian sheaves) and Stacks 0DHL (`K ≅ Ra_*a⁻¹K` on `D⁺_tors(X_étale)`) are the inputs of the formal equivalence of Stacks 0D7U, `CategoryTheory.SimplicialSiteSituation.Augmentation.derivedPlusTorsionEquivalence`. -/
<<<<< END library documentation on tag 0DHN, from ProperHypercoveringTorsionDerivedEquivalence.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0DHN, from ProperHypercoveringTorsionDerivedEquivalence.lean (module docstring, excerpt) >>>>>
/-! # The derived category of a proper hypercovering for torsion coefficients Let `S` be a scheme, `X` an algebraic space over `S`, `U` a simplicial algebraic space over `S` and `a : U → X` an augmentation which is a proper hypercovering of `X` (Section 0DHI). Let `a : Sh(U_étale) → Sh(X_étale)` be the morphism of topoi of Section 0DE7 and let `𝒜 ⊂ Ab(U_étale)` be the weak Serre subcategory of cartesian abelian sheaves (Stacks 0D7J). Tag 0DHN asserts that `a⁻¹ : D⁺(X_étale) ⟶ D⁺_𝒜(U_étale)` is an equivalence with quasi-inverse `Ra_*`. This file proves it for complexes with torsion cohomology sheaves: `a⁻¹ : D⁺_tors(X_étale) ⟶ D⁺_{𝒜, tors}(U_étale)` is an equivalence with quasi-inverse `Ra_*`, where `D⁺_{𝒜, tors}(U_étale)` consists of the bounded below complexes whose cohomology sheaves are cartesian and torsion. For arbitrary coefficients the statement is false; see `AlgebraicGeometry.Space.derivedPlusTorsionEquivalenceOfIsProperHypercovering`. The proof is the source's: the equivalence is the formal consequence `CategoryTheory.SimplicialSiteSituation.Augmentation.derivedPlusTorsionEquivalence` of Stacks 0D7U applied to two inputs. The first is Stacks 0DHK: `a⁻¹` on abelian sheaves is fully faithful with essential image the cartesian abelian sheaves. The second is Stacks 0DHL: the unit `K ⟶ Ra_*a⁻¹K` is an isomorphism for every `K` in `D⁺_tors(X_étale)`. ## Main results * `AlgebraicGeometry.Space.faithful_totalInverseImageAb_etaleAugmentation`: `a⁻¹` is faithful on abelian sheaves. * `AlgebraicGeometry.Space.mem_essImage_totalInverseImageAb_etaleAugmentation`: every cartesian abelian sheaf on `U_étale` is `a⁻¹` of an abelian sheaf on `X_étale`. * `AlgebraicGeometry.Space.isIso_abelianTotalAdjunction_rightDerivedFunctorPlus_unit_app`: the unit `K ⟶ Ra_*a⁻¹K` of the adjunction `a⁻¹ ⊣ Ra_*` on `D⁺` is an isomorphism on `D⁺_tors(X_étale)`. * `AlgebraicGeometry.Space.derivedPlusTorsionEquivalenceOfIsProperHypercovering`: **Tag 0DHN** for torsion coefficients, with `AlgebraicGeometry.Space.derivedPlusTorsionEquivalenceOfIsProperHypercovering_functor` and `AlgebraicGeometry.Space.derivedPlusTorsionEquivalenceOfIsProperHypercovering_inverse` identifying its functors with `a⁻¹` and `Ra_*`. ## Implementation notes `X = A.right`, `U = A.left` and `a = A.hom`; `X_étale` is the spaces-étale site of `X` and `U_étale` the total site of Section 0DE7. The derived categories are the standard models, those in which Stacks 0DHL is stated. The functor `a⁻¹` on `D⁺` is the right derived functor of the exact functor `a⁻¹`, that is `a⁻¹` applied degreewise. ## References * [Stacks Project, Tag 0DHN](https://stacks.math.columbia.edu/tag/0DHN) * [Stacks Project, Tag 0DHK](https://stacks.math.columbia.edu/tag/0DHK) * [Stacks Pro
<<<<< END library documentation on tag 0DHN, from ProperHypercoveringTorsionDerivedEquivalence.lean (module docstring, excerpt) >>>>>

## Tag 0AEU (spaces-pushouts-lemma-formal-glueing-on-closed)

<<<<< BEGIN Stacks text as printed, tag 0AEU >>>>>
\begin{lemma}
\label{lemma-formal-glueing-on-closed}
Let $S$ be a scheme. Let $f : Y \to X$ be a morphism of algebraic spaces
over $S$. Let $Z \subset X$ be a closed subspace. Assume $f^{-1}Z \to Z$
is an isomorphism and that $f$ is flat in every point of $f^{-1}Z$. For any
$Q$ in $D_\QCoh(\mathcal{O}_Y)$ supported on $|f^{-1}Z|$ we have
$Lf^*Rf_*Q = Q$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0AEU >>>>>

<<<<< BEGIN opening of the section that contains tag 0AEU >>>>>
\section{Formal glueing of quasi-coherent modules}
\label{section-formal-glueing}

\noindent
This section is the analogue of
More on Algebra, Section \ref{more-algebra-section-formal-glueing}.
In the case of morphisms of schemes, the result can be found in
the paper by Joyet \cite{Joyet}; this is a good place to start reading.
For a discussion of applications to descent problems for stacks, see the
paper by Moret-Bailly \cite{MB}. In the case of an affine
morphism of schemes there is a statement in the appendix of the paper
\cite{Ferrand-Raynaud} but one needs to add the hypothesis
that the closed subscheme is cut out by a finitely generated
ideal (as in the paper by Joyet) since otherwise the result does not hold.
A generalization of this material to (higher) derived categories
with potential applications to nonflat situations
can be found in \cite[Section 5]{Bhatt-Algebraize}.

\medskip\noindent
We start with a lemma on abelian sheaves supported on closed subsets.
<<<<< END opening of the section that contains tag 0AEU >>>>>

<<<<< BEGIN library documentation on tag 0AEU, from FormalGlueingDerivedEquivalence.lean (declaration docstring, excerpt) >>>>>
quivalence `D_{QCoh,|f⁻¹Z|}(𝒪_Y) ≌ D_{QCoh,|Z|}(𝒪_X)` with quasi-inverse `Lf^*`. Both were reduced in the library to three statements about derived pullbacks and pushforwards of algebraic spaces. This file proves them and records the two lemmas. ## Main results All names are in the namespace `AlgebraicGeometry.Space`. * `derivedPullbackStalkComparisonStatement_holds`: the stalk at `x̄'` of the comparison `Lg^*P ⟶ g^*P` is invertible where derived base change along `𝒪_{X,g(x̄')} ⟶ 𝒪_{X',x̄'}` is computed termwise at the stalk complex of `P`, from the stalk formula `derivedPullbackGeometricStalkMap_fac`. * `exists_not_isZero_sheafModuleFiberOfCommRing_obj_of_mem`: a point in the support of a module has a geometric point over it at which the module fibre is nonzero. * `cohomologySupportedOn_smallEtaleDerivedModulePullback_of_geometricStalk`: `Lg^*` carries supports on `T` to supports on `|g|⁻¹T`, from the geometric stalk formula `derivedPullbackGeometricStalkIso`. * `derivedPushforwardQcohDerivedStatement_holds`: Stacks 08FA, part (1). * `isIso_derivedAdjunction_counit_app_of_cohomologySupportedOn`: **Stacks 0AEU**, in its corrected form (see the implementation notes). * `FormalGlueingSituation.exists_supportedQuasicoherentDerived_equivalence`: **Stacks 0AFJ**. ## Implementation notes Stacks 0AEU as printed is false: its statement omits the hypothesis that `Z ⟶ X` is of finite presentation, which its proof uses ("since `Z → X` is locally of finite presentation this ideal is finitely generated", feeding Stacks 0AET and 05E9), and which the introduction of the section (Stacks 0AEP) says is needed. The library formalizes the corrected statement, with that hypothesis added; the erratum is recorded in `errata.md`, and the ring-level counterexample is the machine-checked `IPowerTorsion.exists_not_bijective_actionMap_of_support_subset`. In Stacks 0AFJ, the application the source makes of 0AEU, the hypothesis is part of Situation 0AEV. ## References * [Stacks Project, Tag 0AEU](https://stacks.math.columbia.edu/tag/0AEU) * [Stacks Project, Tag 0AFJ](https://stacks.math.columbia.edu/tag/0AFJ) * [Stacks Project, Tag 0AEV](https://stacks.math.columbia.edu/tag/0AEV) -/
<<<<< END library documentation on tag 0AEU, from FormalGlueingDerivedEquivalence.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0AEU, from FormalGlueingDerivedEquivalence.lean (module docstring, excerpt) >>>>>
quivalence `D_{QCoh,|f⁻¹Z|}(𝒪_Y) ≌ D_{QCoh,|Z|}(𝒪_X)` with quasi-inverse `Lf^*`. Both were reduced in the library to three statements about derived pullbacks and pushforwards of algebraic spaces. This file proves them and records the two lemmas. ## Main results All names are in the namespace `AlgebraicGeometry.Space`. * `derivedPullbackStalkComparisonStatement_holds`: the stalk at `x̄'` of the comparison `Lg^*P ⟶ g^*P` is invertible where derived base change along `𝒪_{X,g(x̄')} ⟶ 𝒪_{X',x̄'}` is computed termwise at the stalk complex of `P`, from the stalk formula `derivedPullbackGeometricStalkMap_fac`. * `exists_not_isZero_sheafModuleFiberOfCommRing_obj_of_mem`: a point in the support of a module has a geometric point over it at which the module fibre is nonzero. * `cohomologySupportedOn_smallEtaleDerivedModulePullback_of_geometricStalk`: `Lg^*` carries supports on `T` to supports on `|g|⁻¹T`, from the geometric stalk formula `derivedPullbackGeometricStalkIso`. * `derivedPushforwardQcohDerivedStatement_holds`: Stacks 08FA, part (1). * `isIso_derivedAdjunction_counit_app_of_cohomologySupportedOn`: **Stacks 0AEU**, in its corrected form (see the implementation notes). * `FormalGlueingSituation.exists_supportedQuasicoherentDerived_equivalence`: **Stacks 0AFJ**. ## Implementation notes Stacks 0AEU as printed is false: its statement omits the hypothesis that `Z ⟶ X` is of finite presentation, which its proof uses ("since `Z → X` is locally of finite presentation this ideal is finitely generated", feeding Stacks 0AET and 05E9), and which the introduction of the section (Stacks 0AEP) says is needed. The library formalizes the corrected statement, with that hypothesis added; the erratum is recorded in `errata.md`, and the ring-level counterexample is the machine-checked `IPowerTorsion.exists_not_bijective_actionMap_of_support_subset`. In Stacks 0AFJ, the application the source makes of 0AEU, the hypothesis is part of Situation 0AEV. ## References * [Stacks Project, Tag 0AEU](https://stacks.math.columbia.edu/tag/0AEU) * [Stacks Project, Tag 0AFJ](https://stacks.math.columbia.edu/tag/0AFJ) * [Stacks Project, Tag 0AEV](https://stacks.math.columbia.edu/tag/0AEV) -/
<<<<< END library documentation on tag 0AEU, from FormalGlueingDerivedEquivalence.lean (module docstring, excerpt) >>>>>

## Tag 05UY (sites-lemma-skyscraper-functor-exact)

<<<<< BEGIN Stacks text as printed, tag 05UY >>>>>
\begin{lemma}
\label{lemma-skyscraper-functor-exact}
Let $\mathcal{C}$ be a site. Let
$p : \Sh(pt) \to \Sh(\mathcal{C})$ be a point of
the topos associated to $\mathcal{C}$.
The functor $p_* : \textit{Sets} \to \Sh(\mathcal{C})$
has the following properties: It commutes with arbitrary limits,
it is left exact, it is faithful, it transforms surjections into surjections,
it commutes with coequalizers, it reflects injections, it reflects
surjections, and it reflects isomorphisms.
\end{lemma}
<<<<< END Stacks text as printed, tag 05UY >>>>>

<<<<< BEGIN opening of the section that contains tag 05UY >>>>>
\section{Points}
\label{section-points}
<<<<< END opening of the section that contains tag 05UY >>>>>

<<<<< BEGIN library documentation on tag 05UY, from ToposCoequalizer.lean (declaration docstring, excerpt) >>>>>
/-! # The coequalizer clause of Stacks 05UY Stacks 05UY asserts that the pushforward `p_* : Set ⥤ Sh(C)` of a point `p` of a topos commutes with coequalizers. That clause is false (see `errata.md`, 05UY); the other seven properties of `p_*` listed in 05UY are the theorems `PointOfTopos.*_pushforward` of `StacksFrontier/CategoryTheory/Sites/Point/Topos.lean`. ## Main results * `PointOfTopos.preservesColimit_pushforward_of_equivalence`: the corrected clause. For every point `p` of every topos, `p_*` commutes with the coequalizer of `f, g : R ⇉ E` whenever the relation `{(f r, g r)}` is an equivalence relation on `E`. * `GrothendieckTopology.Point.not_preservesCoequalizers_pushforward_pointOfTopos_pointBot`: the clause as stated fails, for the point of the topos of presheaves on `WalkingParallelPair` attached to the object `zero`. The corrected clause rests on `Types.isSplitCoequalizerOfEquivalence`: the quotient of a set by an equivalence relation is a *split* coequalizer, and split coequalizers are preserved by every functor (Mathlib's `IsSplitCoequalizer.map`). The counterexample transports `Point.subsingleton_fiber_of_preservesCoequalizers` across `Sh(C, ⊥) ≌ PSh(C)` (`sheafBotEquivalence`). ## References * [Stacks Project, Tag 05UY](https://stacks.math.columbia.edu/tag/05UY) -/
<<<<< END library documentation on tag 05UY, from ToposCoequalizer.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 05UY, from Topos.lean (module docstring, excerpt) >>>>>
comes from the point of the site whose fiber functor is `U ↦ p⁻¹(h_U^#)`. ## Main definitions * `CategoryTheory.GrothendieckTopology.Point.pointOfTopos`: the point of the topos associated to a point of the site (Stacks 00YA (1)). * `CategoryTheory.GrothendieckTopology.Point.sheafFiberComparison`: the canonical comparison from the stalk functor, sending a germ represented by `(U, x, σ)` to the image of `x` under the map induced by `σ : h_U^# ⟶ F` (Stacks 00YA (2)). ## Main results * `PointOfTopos.exists_sitePoint_fiber_eq`: the functor `U ↦ p⁻¹(h_U^#)` is, on the nose, the fiber functor of a site point (Stacks 00YA (2)). * `PointOfTopos.isIso_sheafFiberComparison`: the canonical comparison identifies the reconstructed stalk functor with `p.inverseImage` (Stacks 00YA (2)). * `PointOfTopos.isIso_conjugate_sheafFiberComparison`: the adjoint mate of that comparison identifies `p.pushforward` with the reconstructed skyscraper functor (Stacks 00YA (2)). ### Stacks 05UY Stacks 05UY lists eight properties of `p_* : Set ⥤ Sh(C)` for `p` a point of the topos `Sh(C)`. Seven of them are proved here, for an arbitrary point of an arbitrary topos, in the form `PointOfTopos.*_pushforward`: 1. it commutes with arbitrary limits (`preservesLimitsOfSize_pushforward`); 2. it is left exact (`preservesFiniteLimits_pushforward`); 3. it is faithful (`faithful_pushforward`); 4. it transforms surjections into surjections (`preservesEpimorphisms_pushforward`); 5. it reflects injections (`reflectsMonomorphisms_pushforward`); 6. it reflects surjections (`reflectsEpimorphisms_pushforward`); 7. it reflects isomorphisms (`reflectsIsomorphisms_pushforward`). The eighth, "it commutes with coequalizers", is false as stated (`Point.not_preservesCoequalizers_pushforward_pointOfTopos_pointBot`, below); its corrected form, that `p_*` commutes with the coequalizer of a pair which is an equivalence relation on its target, is `preservesColimit_pushforward_of_equivalence`. Both are in `StacksFrontier/CategoryTheory/Sites/Point/ToposCoequalizer.lean`. As in `StacksFrontier/CategoryTheory/Sites/Subtopos/ClosedImmersion.lean`, "injection", "surjection" and "isomorphism" of sheaves are rendered as monomorphism, epimorphism and isomorphism. ## Implementation notes In Stacks 00YA (2), equality of points of the topos is expressed by the canonical comparison isomorphism of inverse image functors and its adjoint mate on pushforwards. The comparison is defined for any functor on sheaves and any natural transformation on the fiber functors; `sheafFiberComparison_toPresheafFiber` gives its formula on germs. For a topos point and an isomorphism of fiber functors, the comparison and its mate are isomorphisms. Thus the identifications respect the given adjunctions, rather than merely identifying their underlying functors independently. The reconstruction uses `Sheaf.sheafifiedYoneda`, whose sheaves take values in `Type (max u v)` for a category with object universe `u` and morphism universe `v`. Thus both universes of the site remain arbitrary, and the category of elements of the reconstructed fiber is small in the universe of sets. No smallness restriction is added to the forward construction. The comparison is built first on the composite `sheafToPresheaf J _ ⋙ Φ.presheafFiber`, as `Point.presheafFiberComparison`, and only then transported to `Φ.sheafFiber`, which is that composite by definition. On the composite every object in sight has the form `Φ.presheafFiber.obj G.obj`, so the colimit lemmas for `Point.presheafFiberDesc` apply without any unfolding of `Point.sheafFiber`. Properties 1 a
<<<<< END library documentation on tag 05UY, from Topos.lean (module docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 05UY, from ToposCoequalizer.lean (module docstring, excerpt) >>>>>
/-! # The coequalizer clause of Stacks 05UY Stacks 05UY asserts that the pushforward `p_* : Set ⥤ Sh(C)` of a point `p` of a topos commutes with coequalizers. That clause is false (see `errata.md`, 05UY); the other seven properties of `p_*` listed in 05UY are the theorems `PointOfTopos.*_pushforward` of `StacksFrontier/CategoryTheory/Sites/Point/Topos.lean`. ## Main results * `PointOfTopos.preservesColimit_pushforward_of_equivalence`: the corrected clause. For every point `p` of every topos, `p_*` commutes with the coequalizer of `f, g : R ⇉ E` whenever the relation `{(f r, g r)}` is an equivalence relation on `E`. * `GrothendieckTopology.Point.not_preservesCoequalizers_pushforward_pointOfTopos_pointBot`: the clause as stated fails, for the point of the topos of presheaves on `WalkingParallelPair` attached to the object `zero`. The corrected clause rests on `Types.isSplitCoequalizerOfEquivalence`: the quotient of a set by an equivalence relation is a *split* coequalizer, and split coequalizers are preserved by every functor (Mathlib's `IsSplitCoequalizer.map`). The counterexample transports `Point.subsingleton_fiber_of_preservesCoequalizers` across `Sh(C, ⊥) ≌ PSh(C)` (`sheafBotEquivalence`). ## References * [Stacks Project, Tag 05UY](https://stacks.math.columbia.edu/tag/05UY) -/
<<<<< END library documentation on tag 05UY, from ToposCoequalizer.lean (module docstring, excerpt) >>>>>

## Tag 0B9A (pic-proposition-hilb-d-representable)

<<<<< BEGIN Stacks text as printed, tag 0B9A >>>>>
\begin{proposition}
\label{proposition-hilb-d-representable}
Let $X \to S$ be a morphism of schemes. Let $d \geq 0$. Assume
for all $(s, x_1, \ldots, x_d)$ where $s \in S$ and
$x_1, \ldots, x_d \in X_s$ there exists an affine open $U \subset X$
with $x_1, \ldots, x_d \in U$. Then $\Hilbfunctor^d_{X/S}$ is
representable by a scheme.
\end{proposition}
<<<<< END Stacks text as printed, tag 0B9A >>>>>

<<<<< BEGIN opening of the section that contains tag 0B9A >>>>>
\section{Hilbert scheme of points}
\label{section-hilbert-scheme-points}

\noindent
Let $X \to S$ be a morphism of schemes. Let $d \geq 0$ be an integer.
For a scheme $T$ over $S$ we let
$$
\Hilbfunctor^d_{X/S}(T) =
\left\{
\begin{matrix}
Z \subset X_T\text{ closed subscheme such that }\\
Z \to T\text{ is finite locally free of degree }d
\end{matrix}
\right\}
$$
If $T' \to T$ is a morphism of schemes over $S$ and if
$Z \in \Hilbfunctor^d_{X/S}(T)$, then the base change
$Z_{T'} \subset X_{T'}$ is an element of $\Hilbfunctor^d_{X/S}(T')$.
In this way we obtain a functor
$$
\Hilbfunctor^d_{X/S} :
(\Sch/S)^{opp} \longrightarrow \textit{Sets},\quad
T \longrightarrow \Hilbfunctor^d_{X/S}(T)
$$
In general $\Hilbfunctor^d_{X/S}$ is an algebraic space
(insert future reference here). In this section we will
show that $\Hilbfunctor^d_{X/S}$ is representable
by a scheme if any finite number of points in a fibre of
$X \to S$ are contained in an affine open.
If $\Hilbfunctor^d_{X/S}$ is representable by a scheme, we often
denote this scheme by $\underline{\Hilbfunctor}^d_{X/S}$.
<<<<< END opening of the section that contains tag 0B9A >>>>>

<<<<< BEGIN library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbient.lean (declaration docstring, excerpt) >>>>>
/-! # The Hilbert functor of points of a scheme whose fibres have enough affine opens Let `X ⟶ S` be a morphism of schemes and let `d` be a natural number. If every tuple of `d` points of a single fibre of `X ⟶ S` lies in an affine open of `X`, and `X ⟶ S` is separated in case `d = 1`, then the degree-`d` Hilbert functor of points `Hilb^d_{X/S}` is representable by a scheme over `S`. That is the proposition of Stacks Tag 0B9A with the correction recorded for it in `errata.md`, and it carries the tag: `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_isSeparated`. For `d ≠ 1` it is the source's proposition verbatim, hypothesis for hypothesis: `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_ne_one`. The value `d = 1` is where the source's proposition is false as printed. For `d ≤ 1` the source's `d`-tuple hypothesis is vacuous for every morphism of schemes; at `d = 0` the conclusion holds anyway, `Hilb^0_{X/S}` being `S`, but at `d = 1` it is **false** — that is a refutation, formalized here, not a gap. The generalisation `Stacks.Hilbert.nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem` reaches every `d`, the excluded value included, by asking instead for an affine open around every `max d 2`-tuple of points of one fibre: for `2 ≤ d` that is the source's own hypothesis, `max d 2 = d`, and below it the extra two-point demand repairs the `d = 1` case. It implies separatedness of `X ⟶ S`, which is the repair made in the registered statement. The last section of this docstring is about that. ## Main results * `AlgebraicGeometry.isSeparated_of_exists_isAffineOpen_pair` — if every *two* points of a single fibre of `f : X ⟶ S` lie in an affine open of `X`, then `f` is separated. * `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_isSeparated` — **Stacks Tag 0B9A**, corrected: representability of `Hilb^d_{X/S}` by a scheme, under the `d`-tuple affine-open hypothesis the source states and, at `d = 1`, separatedness of `X ⟶ S`. * `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_ne_one` — the same for every `d ≠ 1`, where no separatedness is assumed. * `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_two_le` — the same on the range `2 ≤ d`, where the argument of the source ru
<<<<< END library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbient.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbientNotRepresentable.lean (module docstring, excerpt) >>>>>
/-! # The degree-one Hilbert functor of the doubled origin is not representable The hypothesis of Stacks Tag 0B9A at `d = 1` holds for every morphism of schemes, yet its conclusion fails there: the degree-one Hilbert functor of the affine line with its origin doubled, taken over affine `1`-space through the coordinate morphism, is represented by no scheme over the base. This file assembles that counterexample, the capstone of the erratum to Tag 0B9A. ## Main results * `Stacks.Hilbert.not_nonempty_representsHilbertFunctorOfRank_one` — no scheme over affine `1`-space represents the degree-one Hilbert functor of the affine line with doubled origin. ## Implementation notes The test objects are the fat points `T n = Spec (k[y] / (y ^ (n + 1)))` of the base. Each has a single point, and the coordinate `y` pulls back to a nilpotent element of nilpotency order exactly `n + 1`, so the preimage in `T n` of the standard open of `y` is empty and the graph of either chart of the doubled origin cuts out a degree-one family there (`Stacks.Hilbert.doubledChartFamily`). Let `u n : T n ⟶ H` classify the family of the first chart. The fat points are nested, and a chart point pulls back to a chart point because both factor through the terminal object `Over.mk (𝟙 S)` of `Over S`; so all the `u n` restrict to one morphism on `T 0`, and since each `T n` has a single point they all have the same image `h` in `H`. The universal family over `H` makes the preimage in `H` of the standard open of `y` closed, by `Stacks.Hilbert.isClosed_preimage_basicOpen_of_hilbertFamily`, and `h` lies outside it. So `h` has an affine open neighbourhood `U` missing that preimage, on which the pullback `b` of `y` has empty standard open and is therefore nilpotent, say `b ^ N = 0`. But `u N` factors through `U`, and the pullback of `b` along that factorisation is the class of `y`, whose `N`-th power is nonzero in `k[y] / (y ^ (N + 1))`. The last step is the only algebra: `y ^ N ∉ (y ^ (N + 1))`, because `y` is prime in a polynomial ring over a field and a power of a prime divides only the larger powers. *The standard open of the coordinate is named.* `PrimeSpectrum.basicOpen y` lives in `TopologicalSpace.Opens (PrimeSpectrum k[y])` while the preimage operation on a scheme asks for an open of `Spec k[y]`; the two types are definitionally equ
<<<<< END library documentation on tag 0B9A, from HilbertFunctorRepresentableAmbientNotRepresentable.lean (module docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0B9A, from HilbertFunctorAffineFibresRepresentable.lean (module docstring, excerpt) >>>>>
Proposition 0B9A, which is false as printed, and this file assembles their proof: * over an affine base, the gluing criterion of Stacks 01JJ is applied to the subfunctors `Stacks.Hilbert.supportedIn X d U` of families supported in an affine open `U ⊆ X`, which are open, cover the field-valued points by the hypothesis, and are represented by the Hilbert scheme of `U`, which exists by Stacks 0B99; * over a general base, the criterion is applied to the subfunctors `Stacks.Hilbert.overOpen X d V` of families over bases mapping into an affine open `V ⊆ S`, represented by the Hilbert scheme of `X ×_S V` over `V` from the affine case. This is the reduction the source omits. As an application, the degree-`d` Hilbert scheme of a projective scheme over an affine base, in particular over a field, exists. ## Main results * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_affineFibres_of_isAffine` — the case of an affine base. * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_forall_affineOpens` — the reduction to an affine base. * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_affineFibres` — representability for separated `X ⟶ S` and every `d`. * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_affineFibres_succ` — representability without separatedness, when any `d + 1` points of a fibre lie in an affine open, as in the footnote to the source's proof. * `Stacks.Hilbert.exists_representsHilbertFunctorOfRank_of_isProjectiveMorphism` — the Hilbert scheme of points of a projective scheme over an affine base. ## Implementation notes *Why separatedness, or a `(d + 1)`-st point, is assumed.* The source states 0B9A for an arbitrary morphism `X ⟶ S`. That statement is false: for the affine line `X` with a doubled origin over `S = 𝔸¹` and `d = 1`, the hypothesis holds trivially, but the functor is not representable. Over each thickening `Spec k[t]/(t^n)` of the origin, the inclusion into one copy of `𝔸¹` gives a point of the functor, as the section it induces has a one-point, hence closed, image; these are compatible, so a representing scheme would have a point over `Spec k[[t]]` restricting to them. The only candidate is the section of `X_{k[[t]]} ⟶ Spec k[[t]]` induced by `k[t] ⟶ k[[t]]`, whose image is not closed: its closure contains the other origin. The source's proof breaks at the identification `F_U = Hilb^d_{U/S}`, whose footnote argues from an affine open containing `d + 1` points of a fibre. The identification `Stacks.Hilbert.supportedInIso` holds whenever the families in `U` are closed in `X_T` (`Stacks.Hilbert.ClosedInAmbient`): for separated `X ⟶ S`, and, by the footnote's argument `Stacks.Hilbert.isClosed_range_of_affineFibres_succ`, when any `d + 1` points of a fibre lie in an affine open. Every application listed in Stacks 0B9B is separated. Neither theorem here carries the `@[stacks 0B9A]` attribute, since each assumes more than the corrected statement of the tag: the tag is registered on `nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_isSeparated` in `StacksFrontier/AlgebraicGeometry/Picard/HilbertFunctorRepresentableAmbient.lean`, which assumes the source's `d`-tuple hypothesis for every `d` and separatedness at `d = 1` alone, as recorded in `errata.md`. ## References * [Stacks Project, Tag 0B9A](https://stacks.math.columbia.edu/tag/0B9A) * [Stacks Project, Tag 0B9B](https://stacks.math.columbia.edu/tag/0B9B) * [Stacks Project, Tag 0B99](https://stacks.math.columbia.edu/tag/0B99) * [Stacks Project, Tag 01JJ](https://stacks.math.columbia.edu/tag/01JJ) -/
<<<<< END library documentation on tag 0B9A, from HilbertFunctorAffineFibresRepresentable.lean (module docstring, excerpt) >>>>>

## Tag 0EFI (algebraization-lemma-kill-colimit-weak-general)

<<<<< BEGIN Stacks text as printed, tag 0EFI >>>>>
\begin{lemma}
\label{lemma-kill-colimit-weak-general}
Let $I, J$ be ideals of a Noetherian ring. Let $M$ be a finite $A$-module.
Let $s$ and $d$ be integers. With $T$ as in
(\ref{equation-associated-subset}) assume
\begin{enumerate}
\item $A$ has a dualizing complex,
\item if $\mathfrak p \in V(I)$, then no condition,
\item if $\mathfrak p \not \in V(I)$, $\mathfrak p \in T$, then
$\dim((A/\mathfrak p)_\mathfrak q) \leq d$ for some
$\mathfrak q \in V(\mathfrak p) \cap V(J) \cap V(I)$,
\item if $\mathfrak p \not \in V(I)$, $\mathfrak p \not \in T$, then
$$
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) \geq s
\quad\text{or}\quad
\text{depth}_{A_\mathfrak p}(M_\mathfrak p) +
\dim((A/\mathfrak p)_\mathfrak q) > d + s
$$
for all $\mathfrak q \in V(\mathfrak p) \cap V(J) \cap V(I)$.
\end{enumerate}
Then there exists an ideal $J_0 \subset J$ with
$V(J_0) \cap V(I) = V(J) \cap V(I)$ such that for any $J' \subset J_0$ with
$V(J') \cap V(I) = V(J) \cap V(I)$ the map
$$
R\Gamma_{J'}(M) \longrightarrow R\Gamma_{J_0}(M)
$$
induces an isomorphism in cohomology in degrees $\leq s$
and moreover these modules are annihilated by a power of $J_0I$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0EFI >>>>>

<<<<< BEGIN opening of the section that contains tag 0EFI >>>>>
\section{Algebraization of local cohomology, I}
\label{section-algebraization-sections-general}

\noindent
Let $A$ be a Noetherian ring and let $I$ and $J$ be two ideals of $A$.
Let $M$ be a finite $A$-module. In this section we study the
cohomology groups of the object
$$
R\Gamma_J(M)^\wedge
\quad\text{of}\quad
D(A)
$$
where ${}^\wedge$ denotes derived $I$-adic completion. Observe that in
Dualizing Complexes, Lemma \ref{dualizing-lemma-completion-local-H0}
we have shown, if $A$ is complete with respect to $I$,
that there is an isomorphism
$$
\colim H^0_Z(M) \longrightarrow H^0(R\Gamma_J(M)^\wedge)
$$
where the (directed) colimit is over the closed subsets $Z = V(J')$
with $J' \subset J$ and $V(J') \cap V(I) = V(J) \cap V(I)$.
The union of these closed subsets is
<<<<< END opening of the section that contains tag 0EFI >>>>>

<<<<< BEGIN library documentation on tag 0EFI, from UniformAnnihilation.lean (declaration docstring, excerpt) >>>>>
/-- **Stacks 0EFI**, in its corrected form. Let `I` and `J` be ideals of a Noetherian ring `A`, let `M` be a finite `A`-module, and let `s` and `d` be integers with `0 ≤ d` or `s ≤ 0`. Under hypotheses (1)–(4) of the source — a dualizing complex `omega`, no condition on primes of `V(I)`, the dimension bound on primes of `T ∖ V(I)` and the depth-or-dimension bound on primes outside `T ∪ V(I)`, with `T = associatedSubset I J` as in Stacks 0EFG — there is an ideal `J₀ ≤ J`, and an exponent `n`, such that `V(J₀) ∩ V(I) = V(J) ∩ V(I)`, every further ideal `J' ≤ J₀` with `V(J') ∩ V(I) = V(J) ∩ V(I)` has `RΓ_{J₀}(M) → RΓ_{J'}(M)` an isomorphism on cohomology in degrees `≤ s`, and `(J₀ I) ^ n` annihilates all of those cohomology modules. The source states the lemma for all integers `s` and `d`; that is false, by the counterexample `Stacks.Algebraization.not_forall_exists_isStabilizingData_of_neg` (`s = 1`, `d = -1`), and the hypothesis `0 ≤ d ∨ s ≤ 0` is the correction recorded in the errata. For `0 ≤ d` this is `Stacks.Algebraization.exists_isStabilizingData`, the source's proof; for `s ≤ 0` it is `Stacks.Algebraization.exists_isStabilizingData_of_nonpos`, which needs none of (1)–(4). -/
<<<<< END library documentation on tag 0EFI, from UniformAnnihilation.lean (declaration docstring, excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0EFI, from StabilizationCounterexample.lean (module docstring, excerpt) >>>>>
 : V(𝔭) ∩ V(I) ⊆ V(J) ∩ V(I)}` is `{𝔪₁}`, contained in `V(I)`. * (1) holds: `A` is essentially of finite type over `ℚ`, so Stacks 0A7K gives it a dualizing complex. * (2) is vacuous. * (3) holds because no prime outside `V(I)` lies in `T`: such a prime is the generic point, and `𝔪₂` lies in `V(I)` above it but not in `V(J)`. * (4) holds because a prime outside `V(I)` is strictly smaller than every prime of `V(I)`, so the relative dimension along any specialization in `V(J) ∩ V(I)` is at least `1`, while `d + s = 0`. The conclusion fails. By Faltings' annihilator theorem — an equivalence — the conclusion forces `depth(M_𝔭) + dim((A/𝔭)_𝔮) > s` for every `𝔭 ∉ T ∪ V(I)` and every `𝔮 ∈ V(J)` above it (`Stacks.Algebraization.depth_add_dim_gt_of_isStabilizingData`), and at `𝔭 = 0`, `𝔮 = 𝔪₁` that inequality reads `0 + 1 > 1`. Concretely every admissible `J₀` is a power of `𝔪₁`, so `H¹_{J₀}(A) = A[1/x]/A`, whose annihilator is zero while `J₀ I ≠ 0`. A local ring cannot do this: there `T ⊆ V(I)` forces `I` to be nilpotent and the conclusion degenerates, which is why the companion maximal-ideal statements of `StacksFrontier.AlgebraicGeometry.FormalGeometry.StabilizationMaximalIdealExistence` need no `0 ≤ d`. ## Main results * `Stacks.Algebraization.exists_stabilizationHypotheses_semilocalLine` — hypotheses (1)–(4) of Stacks 0EFI hold for this data, with `s = 1` and `d = -1`. * `Stacks.Algebraization.not_exists_isStabilizingData_semilocalLine` — the conclusion of Stacks 0EFI fails for it. * `Stacks.Algebraization.not_forall_exists_isStabilizingData_of_neg` — hence the `d < 0` case of Stacks 0EFI is false, and the hypothesis `0 ≤ d` of `Stacks.Algebraization.exists_isStabilizingData` cannot be dropped. * `Stacks.Algebraization.not_forall_exists_isStabilizingData` — hence Stacks 0EFI is false as literally stated, its source placing no condition on `d`. * `Stacks.Algebraization.forall_exists_isStabilizingData_of_nonneg` — the same statement with `0 ≤ d` restored, which holds: the two differ in that hypothesis and in nothing else. No declaration here carries `@[stacks 0EFI]`: none of them states that tag. ## Implementation notes The refutation goes through the equivalence of Faltings' annihilator theorem rather than through a computation of `H¹_{J₀}(A)`: the library already derives the depth-dimension inequality from the conclusion of Stacks 0EFI, for every `d`, and refuting an inequality between a depth and a Krull dimension needs no local cohomology. The two obstructions are the same one. The relative dimension is only bounded above by `1`, which is all that refuting `> 1` asks for. `import all` reaches two private arithmetic lemmas of `StacksFrontier.AlgebraicGeometry.FormalGeometry.StabilizationDepthCollapse`: the extended-integer form of the depth-dimension bound and the positivity of a relative dimension at a strict specialization. This is the pattern that `StacksFrontier.AlgebraicGeometry.FormalGeometry.StabilizationExistence` itself uses. ## References * [Stacks Project, Tag 0EFI](https://stacks.math.columbia.edu/tag/0EFI) * [Stacks Project, Tag 0EFC](https://stacks.math.columbia.edu/tag/0EFC) * [Stacks Project, Tag 0A7K](https://stacks.math.columbia.edu/tag/0A7K) -/
<<<<< END library documentation on tag 0EFI, from StabilizationCounterexample.lean (module docstring, excerpt) >>>>>

## Tag 0GEJ (perfect-lemma-orthogonal-koszul-first-variant)

<<<<< BEGIN Stacks text as printed, tag 0GEJ >>>>>
\begin{lemma}
\label{lemma-orthogonal-koszul-first-variant}
In Situation \ref{situation-complex} denote $j : U \to X$ the open
immersion and let $K$ be the perfect object of $D(\mathcal{O}_X)$
corresponding to the Koszul complex on $f_1, \ldots, f_r$ over $A$.
Let $E \in D_\QCoh(\mathcal{O}_X)$ and $a \in \mathbf{Z}$.
Consider the following conditions
\begin{enumerate}
\item The canonical map $\tau_{\geq a}E \to \tau_{\geq a} Rj_*(E|_U)$
is an isomorphism.
\item We have $\Hom_{D(\mathcal{O}_X)}(K[-n], E) = 0$ for all $n \geq a$.
\end{enumerate}
Then (2) implies (1) and (1) implies (2) with $a$ replaced by $a + 1$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GEJ >>>>>

<<<<< BEGIN opening of the section that contains tag 0GEJ >>>>>
\section{Detecting Boundedness}
\label{section-detecting-boundedness}

\noindent
In this section, we show that compact generators of $D_\QCoh$ of a
quasi-compact, quasi-separated scheme, as constructed in
Section \ref{section-generating}, have a special property.
We recommend reading that section first as it is very similar to this one.
<<<<< END opening of the section that contains tag 0GEJ >>>>>

<<<<< BEGIN library documentation on tag 0GEJ, from KoszulHighDegreeOrthogonality.lean (module docstring, excerpt) >>>>>
a - 1`, and `τ_{≥a-1}N = 0` is exactly what makes `τ_{≥a}` of the unit invertible. The commutative algebra sits in the passage from that orthogonality to the vanishing of the homology of `N`, and that is `Stacks.Koszul.Truncation.isZero_homology_of_forall_hom_koszulObject_eq_zero` of `StacksFrontier/AlgebraicGeometry/Duality/KoszulOrthogonality/AffineComparison.lean`. The reverse implication (1) ⟹ (2) does **not** go through the cone, and this is where `τ_{≥a}` differs from `τ_{≤a}`. For `τ_{≤a}` the lost degree is recovered from one-sided boundedness of `K`, which the canonical t-structure supplies for free. For `τ_{≥a}` no such orthogonality is available — a morphism from an object bounded below to an object bounded above need not vanish, `Hom(A/x, (A/x)⟦1⟧) = Ext¹(A/x, A/x) ≠ 0` over `A = k[x]` — and what is used instead is that `K` is a *perfect* complex, concentrated in degrees `-r, …, 0`, so that `Hom(K⟦-m⟧, M)` sees only the homology of `M` in the `r + 1` degrees `m - r, …, m`. That is `Stacks.Koszul.Truncation.subsingleton_hom_koszulObject_shift_of_isLE` of `StacksFrontier/AlgebraicGeometry/Duality/KoszulOrthogonality/AffineKoszulWindow.lean`, and with it the argument is the one of the source: for `n ≥ a + r` the truncation triangle `τ_{≤a-1}M ⟶ M ⟶ τ_{≥a}M ⟶` gives > `Hom(K⟦-n⟧, M) ≅ Hom(K⟦-n⟧, τ_{≥a}M)` for `M` either `E` or `R (L E)`, so (1) at `a` carries the vanishing `Hom(K⟦-n⟧, R (L E)) = 0` — which holds for every `n`, since `L K = 0` — back to `Hom(K⟦-n⟧, E) = 0`. ## On the index of the reverse implication The index is `a + r`, and **not** the `a + 1` of the published summary of [Stacks, Tag 0GEJ], which is false as soon as `r ≥ 2`. **This is an approved erratum of the Stacks Project**: the corrected statement reads `a + r`, and that is what the registration below states. The Stacks source text is deliberately left as published — the erratum is recorded against the tag, not in the source. Over `A = k[x, y]` with `f = (x, y)`, so that `U = Spec A ∖ {origin}` and `K` is the Koszul complex on `x, y` in degrees `-2, -1, 0`, take `E` the structure sheaf of the origin. Then `E|_U = 0`, so `Rj_*(E|_U) = 0` and `τ_{≥1}E = 0`, and (1) holds at `a = 1`; while `Hom^•(K, k)` is `k, k², k` in degrees `0, 1, 2` with zero differentials, so `Hom(K⟦-2⟧, E) = k ≠ 0` and (2) fails at `a + 1 = 2`. It holds at `a + r = 3`, which is sharp here. The published index of the *forward* implication, on the other hand, is correct, and is the one proved below. ## Main results * `Stacks.DerivedTruncation.isIso_homologyMap_truncGEπ` — the comparison `K ⟶ τ_{≥a}K` is a homology isomorphism in every degree `i ≥ a`. * `Stacks.DerivedTruncation.isZero_homology_truncGE_obj` — and `τ_{≥a}K` has no homology below `a`. * `Stacks.DerivedTruncation.isIso_truncGE_map_iff_forall_isIso_homologyMap` — `τ_{≥a}φ` is invertible if and only if `H^i(φ)` is invertible for all `i ≥ a`. * `Stacks.DerivedTruncation.isIso_truncGE_map_of_isZero_homology_obj₃` and `Stacks.DerivedTruncation.isZero_homology_obj₃_of_isIso_truncGE_map` — the two one-sided implications relating invertibility of `τ_{≥a}(T.mor₁)` to the vanishing of the homology of the third vertex of a distinguished triangle. * `Stacks.DerivedTruncation.subsingleton_hom_of_subsingleton_hom_truncGE` and `Stacks.DerivedTruncation.subsingleton_hom_truncGE_of_subsingleton_hom` — the truncation triangle transports Hom-vanishing between `M` and `τ_{≥a}M` in both directions. * `Stacks.DerivedTruncation.isIso_truncGE_map_unit_of_subsingleton_hom_shift` — the implication (2) ⟹ (1), abstractly, for an adjunction `L ⊣ R` and
<<<<< END library documentation on tag 0GEJ, from KoszulHighDegreeOrthogonality.lean (module docstring, excerpt) >>>>>

