# Packet D2

## Question

Does the Lean statement say what the Stacks tag says? Answer one of: faithful; more general;
weaker; different statement; cannot determine from this packet. For weaker or different, name
the first discrepancy: the added hypothesis, the missing clause or the changed conclusion. For
cannot determine, name the identifier whose meaning you need. State the narrowest conclusion
your evidence supports and what would change your verdict.

The proof is machine-checked and is not in question. Proofs, comments and docstrings have been removed.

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

Statement from the Stacks Project, GNU Free Documentation License.

## Lean statement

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

## Context in scope

```lean
open scoped TensorProduct
universe u v w
variable {k : Type u} {A : Type v} [Field k] [Ring A] [Algebra k A]
variable (k A)
```

## Project definitions the statement uses

None found in the same file or its direct project imports. Every other identifier is Mathlib's or is defined further away in the library.
