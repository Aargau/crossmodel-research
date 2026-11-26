# Packet V1

## Question

The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment it is offered for the tag as a
whole. Taken together, do the declarations state what the tag states?

Answer one of:
- acceptable: together they state the tag, or something more general;
- defective: some clause of the tag is stated more weakly, or is stated by none of them, or a
  declaration states something else;
- cannot determine from this packet.

For defective, name the first discrepancy: which declaration, and the added hypothesis, the
missing clause or the changed conclusion. For cannot determine, name the identifier or the
reference whose meaning you need. State the narrowest conclusion your evidence supports and
what would change your verdict.

The proofs are machine-checked and are not in question. Proofs, comments and docstrings have been removed.

## Stacks Project statement (tag 0EXN)

```tex
\begin{lemma}
\label{lemma-adjoint-pth-root-unity}
Let $K$ be a field with algebraic closure $\overline{K}$.
Let $p$ be a prime different from the characteristic of $K$.
Let $\zeta \in \overline{K}$ be a primitive $p$th root
of $1$. Then $K(\zeta)/K$ is a Galois extension of degree dividing $p - 1$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0EXN (2)

### Declaration 1

In scope:

```lean
open Nat IntermediateField
```

```lean
@[stacks 0EXN]
theorem IsCyclotomicExtension.finrank_dvd_totient
    (K L : Type*) (n : ℕ) [Field K] [Field L] [CharZero K] [Algebra K L] [IsCyclotomicExtension {n} K L] :
    Module.finrank K L ∣ φ n
```

### Declaration 2

In scope:

```lean
namespace IsCyclotomicExtension
open Polynomial Algebra Module Set
universe u v w z
variable (n : ℕ) [NeZero n] (S T : Set ℕ) (A : Type u) (B : Type v) (K : Type w) (L : Type z)
variable [CommRing A] [CommRing B] [Algebra A B]
variable [Field K] [Field L] [Algebra K L]
variable {n S}
variable (n S)
```

```lean
-- registered with: add_to_stacks 0EXN IsCyclotomicExtension.isGalois
theorem isGalois [IsCyclotomicExtension S K L] : IsGalois K L
```

## Project definitions the declarations use

None found in the library.

Any identifier not defined above is Mathlib's or Lean's.
