# Packet W24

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

## Stacks Project statement (tag 0C1I)

```tex
\begin{lemma}
\label{lemma-no-in-between-over-k}
Let $k$ be an algebraically closed field. Let $k \subset A$ be a ring
extension such that $A$ has exactly two $k$-sub algebras, then
either $A = k \times k$ or $A = k[\epsilon]$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0C1I (2)

### Declaration 1

In scope:

```lean
namespace Algebra
universe u v
```

```lean
@[stacks 0C1I]
theorem algEquiv_prod_or_dualNumber_of_natCard_subalgebra_eq_two
    (k : Type u) (A : Type v) [Field k] [IsAlgClosed k] [CommRing A] [Algebra k A]
    (h : Nat.card (Subalgebra k A) = 2) :
    Nonempty (A ≃ₐ[k] k × k) ∨ Nonempty (A ≃ₐ[k] DualNumber k)
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 0C1I]
theorem algEquiv_prod_or_dualNumber_of_no_intermediateSubalgebra
    (k : Type u) (A : Type v) [Field k] [IsAlgClosed k] [CommRing A] [Algebra k A]
    (h_ne : (⊥ : Subalgebra k A) ≠ ⊤)
    (h : ∀ B : Subalgebra k A, B = ⊥ ∨ B = ⊤) :
    Nonempty (A ≃ₐ[k] k × k) ∨ Nonempty (A ≃ₐ[k] DualNumber k)
```

## Project definitions the declarations use

None found in the library.

Any identifier not defined above is Mathlib's or Lean's.
