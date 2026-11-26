# Packet W01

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

## Stacks Project statement (tag 009F)

```tex
\begin{lemma}
\label{lemma-directed-colimits-sections}
Let $X$ be a topological space. Let $I$ be a directed set.
Let $(\mathcal{F}_i, \varphi_{ii'})$ be a system of sheaves of sets
over $I$, see
Categories, Section \ref{categories-section-posets-limits}.
Let $U \subset X$ be an open subset.
Consider the canonical map
$$
\Psi :
\colim_i \mathcal{F}_i(U)
\longrightarrow
\left(\colim_i \mathcal{F}_i\right)(U)
$$
\begin{enumerate}
\item If all the transition maps are injective then
$\Psi$ is injective for any open $U$.
\item If $U$ is quasi-compact, then $\Psi$ is injective.
\item If $U$ is quasi-compact and all the transition maps are injective
then $\Psi$ is an isomorphism.
\item If $U$ has a cofinal system of open coverings
$\mathcal{U} : U = \bigcup_{j\in J} U_j$ with
$J$ finite and $U_j \cap U_{j'}$ quasi-compact
for all $j, j' \in J$, then $\Psi$ is bijective.
\end{enumerate}
\end{lemma}
```

Referred to but not shown: `categories-section-posets-limits`.

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 009F (5)

### Declaration 1

In scope:

```lean
namespace DirectedColimitOfSheaves
open CategoryTheory CategoryTheory.Limits TopologicalSpace TopCat Opposite
universe u v w
variable {X : TopCat.{u}}
variable {I : Type v} [Category.{w} I] (F : I ⥤ TopCat.Sheaf (Type u) X)
variable [Small.{u} I]
variable [IsFiltered I]
```

```lean
@[stacks 009F]
theorem bijective_canonicalMap_of_hasFiniteCompactCofinalCovers (U : Opens X)
    (hU : HasFiniteCompactCofinalCovers (X := X) U) :
    Function.Bijective (canonicalMap F U)
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 009F]
theorem bijective_canonicalMap_of_isCompact_of_hasInjectiveTransitions
    (hInj : HasInjectiveTransitions F) (U : Opens X)
    (hU : IsCompact (U : Set X)) :
    Function.Bijective (canonicalMap F U)
```

### Declaration 3

In scope:

```lean
namespace DirectedColimitOfSheaves
open CategoryTheory CategoryTheory.Limits TopologicalSpace TopCat Opposite
universe u v w
variable {X : TopCat.{u}}
variable {I : Type v} [Category.{w} I] (F : I ⥤ TopCat.Sheaf (Type u) X)
variable [Small.{u} I]
```

```lean
@[stacks 009F]
noncomputable def canonicalMap (U : Opens X) :
    (colimitPresheaf F).obj (op U) ⟶ (colimitSheaf F).obj.obj (op U) :=
  (TopCat.Presheaf.toSheafify (colimitPresheaf F)).app (op U)
```

### Declaration 4

In scope:

```lean
namespace DirectedColimitOfSheaves
open CategoryTheory CategoryTheory.Limits TopologicalSpace TopCat Opposite
universe u v w
variable {X : TopCat.{u}}
variable {I : Type v} [Category.{w} I] (F : I ⥤ TopCat.Sheaf (Type u) X)
variable [Small.{u} I]
variable [IsFiltered I]
```

```lean
@[stacks 009F]
theorem injective_canonicalMap_of_hasInjectiveTransitions
    (hInj : HasInjectiveTransitions F) (U : Opens X) :
    Function.Injective (canonicalMap F U)
```

### Declaration 5

In scope: the same as for the previous declaration.

```lean
@[stacks 009F]
theorem injective_canonicalMap_of_isCompact (U : Opens X)
    (hU : IsCompact (U : Set X)) :
    Function.Injective (canonicalMap F U)
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- DirectedColimitOfSheaves.HasFiniteCompactCofinalCovers
-- in scope where it is defined:
universe u v w
variable {X : TopCat.{u}}
def HasFiniteCompactCofinalCovers (U : Opens X) : Prop :=
  ∀ {J : Type u} (V : J → Opens X),
    (∀ j, V j ≤ U) → (U ≤ ⨆ j, V j) →
      ∃ (K : Type u) (_ : Finite K) (W : K → Opens X),
        (∀ k, W k ≤ U) ∧
        (U ≤ ⨆ k, W k) ∧
        (∀ k, ∃ j, W k ≤ V j) ∧
        (∀ k k', IsCompact ((W k ⊓ W k') : Set X))
```

```lean
-- DirectedColimitOfSheaves.HasInjectiveTransitions
-- in scope where it is defined:
universe u v w
variable {X : TopCat.{u}}
variable {I : Type v} [Category.{w} I] (F : I ⥤ TopCat.Sheaf (Type u) X)
def HasInjectiveTransitions : Prop :=
  ∀ ⦃i i' : I⦄ (f : i ⟶ i') (V : Opens X),
    Function.Injective (((presheafSystem F).map f).app (op V))
```

```lean
-- DirectedColimitOfSheaves.colimitPresheaf
-- in scope where it is defined:
universe u v w
variable {X : TopCat.{u}}
variable {I : Type v} [Category.{w} I] (F : I ⥤ TopCat.Sheaf (Type u) X)
variable [Small.{u} I]
noncomputable def colimitPresheaf : TopCat.Presheaf (Type u) X :=
  colimit (presheafSystem F)
```

```lean
-- DirectedColimitOfSheaves.colimitSheaf
-- in scope where it is defined:
universe u v w
variable {X : TopCat.{u}}
variable {I : Type v} [Category.{w} I] (F : I ⥤ TopCat.Sheaf (Type u) X)
variable [Small.{u} I]
noncomputable def colimitSheaf : TopCat.Sheaf (Type u) X :=
  TopCat.Presheaf.sheafify (colimitPresheaf F)
```

```lean
-- DirectedColimitOfSheaves.presheafSystem
-- in scope where it is defined:
universe u v w
variable {X : TopCat.{u}}
variable {I : Type v} [Category.{w} I] (F : I ⥤ TopCat.Sheaf (Type u) X)
noncomputable def presheafSystem : I ⥤ TopCat.Presheaf (Type u) X :=
  F ⋙ sheafToPresheaf (Opens.grothendieckTopology X) (Type u)
```

Any identifier not defined above is Mathlib's or Lean's.
