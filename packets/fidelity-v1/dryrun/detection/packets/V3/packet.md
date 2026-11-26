# Packet V3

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

## Stacks Project statement (tag 0753)

```tex
\begin{lemma}
\label{lemma-finite-central-simple-algebra}
Let $k$ be a field. For a $k$-algebra $A$ the following are equivalent
\begin{enumerate}
\item $A$ is finite central simple $k$-algebra,
\item $A$ is a finite dimensional $k$-vector space, $k$ is the center of $A$,
and $A$ has no nontrivial two-sided ideal,
\item there exists $d \geq 1$ such that
$A \otimes_k \bar k \cong \text{Mat}(d \times d, \bar k)$,
\item there exists $d \geq 1$ such that
$A \otimes_k k^{sep} \cong \text{Mat}(d \times d, k^{sep})$,
\item there exist $d \geq 1$ and a finite Galois extension $k'/k$
such that
$A \otimes_k k' \cong \text{Mat}(d \times d, k')$,
\item there exist $n \geq 1$ and a finite central skew field $K$
over $k$ such that $A \cong \text{Mat}(n \times n, K)$.
\end{enumerate}
The integer $d$ is called the {\it degree} of $A$.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0753 (2)

### Declaration 1

In scope:

```lean
open scoped TensorProduct
universe u v w
variable {k : Type u} {A : Type v} [Field k] [Ring A] [Algebra k A]
```

```lean
@[stacks 0753 "the integer d is called the degree of A"]
theorem Algebra.IsSplit.matrix_size_eq_degree (L : Type w) [Field L] [Algebra k L]
    {n : ℕ} (e : L ⊗[k] A ≃ₐ[L] Matrix (Fin n) (Fin n) L) :
    n ∣ Algebra.IsCentralSimple.degree k A
```

### Declaration 2

In scope:

```lean
open scoped TensorProduct
universe u v w
variable {k : Type u} {A : Type v} [Field k] [Ring A] [Algebra k A]
variable (k A)
```

```lean
@[stacks 0753]
theorem Algebra.isCentralSimple_tfae (k_bar : Type w) [Field k_bar] [Algebra k k_bar]
    [IsAlgClosed k_bar] [Algebra.IsAlgebraic k k_bar] :
    [ Module.Finite k A ∧ Algebra.IsCentral k A ∧ IsSimpleRing A,
      Module.Finite k A ∧ Subalgebra.center k A = ⊥ ∧ IsSimpleOrder (TwoSidedIdeal A),
      Algebra.IsSplit k A k_bar,
      Algebra.IsSplit k A (separableClosure k k_bar),
      ∃ K : IntermediateField k k_bar, Module.Finite k K ∧ IsGalois k K ∧ Algebra.IsSplit k A K,
      ∃ (n : ℕ) (_ : NeZero n) (D : Type v) (_ : DivisionRing D) (_ : Algebra k D)
        (_ : Module.Finite k D) (_ : Algebra.IsCentral k D),
        Nonempty (A ≃ₐ[k] Matrix (Fin n) (Fin n) D) ].TFAE
```

## Project definitions the declarations use

Found anywhere in the library, followed two levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant.

```lean
-- Algebra.IsCentralSimple.degree
-- in scope where it is defined:
universe u v w w'
variable (K : Type u) (A : Type v) [Field K] [Ring A] [Algebra K A]
noncomputable def degree : ℕ := Nat.sqrt (Module.finrank K A)
```

```lean
-- Algebra.IsSplit
-- in scope where it is defined:
universe u v w w'
variable (K : Type u) (A : Type v) (L : Type w)
variable [Field K] [Ring A] [Algebra K A] [Field L] [Algebra K L]
def IsSplit (L : Type w) [CommRing L] [Algebra K L] : Prop :=
  ∃ n : ℕ, n ≠ 0 ∧ Nonempty (L ⊗[K] A ≃ₐ[L] Matrix (Fin n) (Fin n) L)
```

Any identifier not defined above is Mathlib's or Lean's.
