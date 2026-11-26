# Packet W17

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

## Stacks Project statement (tag 096T)

```tex
\begin{lemma}
\label{lemma-ind-zariski-implies}
Let $A \to B$ be ind-Zariski. Then $A \to B$ identifies local rings,
\end{lemma}
```

### Terms it uses, as the same chapter defines them

"identifies local rings":

```tex
\begin{definition}
\label{definition-local-isomorphism}
Let $\varphi : A \to B$ be a ring map.
\begin{enumerate}
\item We say $A \to B$ is a {\it local isomorphism} if for every prime
$\mathfrak q \subset B$ there exists a $g \in B$, $g \not \in \mathfrak q$
such that $A \to B_g$ induces an open immersion $\Spec(B_g) \to \Spec(A)$.
\item We say $A \to B$ {\it identifies local rings} if for every prime
$\mathfrak q \subset B$ the canonical map
$A_{\varphi^{-1}(\mathfrak q)} \to B_\mathfrak q$ is an isomorphism.
\end{enumerate}
\end{definition}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 096T (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry.ProEtale
open CategoryTheory
universe u v w
```

```lean
@[stacks 096T]
theorem identifiesLocalRings_of_isIndZariski
    (A : Type u) (B : Type v) [CommRing A] [CommRing B] [Algebra A B]
    (h : IsIndZariski.{u, v, w} A B) :
    Algebra.IdentifiesLocalRings A B
```

### Declaration 2

In scope:

```lean
open CategoryTheory CategoryTheory.Limits
universe u v w
```

```lean
@[stacks 096T]
theorem Algebra.IdentifiesLocalRings.of_isIndZariski {A : Type u} {B : Type v} [CommRing A]
    [CommRing B] [Algebra A B] (h : Algebra.IsIndZariski A B) :
    Algebra.IdentifiesLocalRings A B
```

## Project definitions the declarations use

Found anywhere in the library, followed three levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant. "Matched by name after a dot" means the name is used as `x.name`, and this is a project definition with that name; which one Lean picks depends on the type of `x`.

```lean
-- Algebra.IdentifiesLocalRings
abbrev IdentifiesLocalRings (R S : Type*) [CommSemiring R] [CommSemiring S] [Algebra R S] :
    Prop :=
  ∀ (q : Ideal S) [q.IsPrime],
    Function.Bijective (Localization.localRingHom (q.comap (algebraMap R S)) q (algebraMap R S) rfl)
```

```lean
-- Algebra.IsIndZariski
-- in scope where it is defined:
universe u v
abbrev IsIndZariski (A : Type u) (B : Type v) [CommRing A] [CommRing B] [Algebra A B] : Prop :=
  (CommAlgCat.localIso.{u, max u v} A).ind.{max u v} (CommAlgCat.of A (ULift.{u} B))
```

```lean
-- AlgebraicGeometry.ProEtale.IsIndZariski
-- in scope where it is defined:
universe u v w
abbrev IsIndZariski (A : Type u) (B : Type v) [CommRing A] [CommRing B] [Algebra A B] : Prop :=
  ObjectProperty.ind.{w} (fun C : CommAlgCat.{max u v} A => Algebra.IsLocalIso A C)
    (CommAlgCat.of A (ULift.{u} B))
```

```lean
-- CommAlgCat.localIso
-- in scope where it is defined:
universe u v
abbrev localIso (R : Type u) [CommRing R] : ObjectProperty (CommAlgCat.{v} R) :=
  fun S ↦ Algebra.IsLocalIso R S
```

Any identifier not defined above is Mathlib's or Lean's.
