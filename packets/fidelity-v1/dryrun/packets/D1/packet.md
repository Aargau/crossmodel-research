# Packet D1

## Question

Does the Lean statement say what the Stacks tag says? Answer one of: faithful; more general;
weaker; different statement; cannot determine from this packet. For weaker or different, name
the first discrepancy: the added hypothesis, the missing clause or the changed conclusion. For
cannot determine, name the identifier whose meaning you need. State the narrowest conclusion
your evidence supports and what would change your verdict.

The proof is machine-checked and is not in question. Proofs, comments and docstrings have been removed.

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

Statement from the Stacks Project, GNU Free Documentation License.

## Lean statement

```lean
@[stacks 0EXN]
theorem IsCyclotomicExtension.finrank_dvd_totient
    (K L : Type*) (n : ℕ) [Field K] [Field L] [Algebra K L] [IsCyclotomicExtension {n} K L] :
    Module.finrank K L ∣ φ n
```

## Context in scope

```lean
open Nat IntermediateField
```

## Project definitions the statement uses

None found in the same file or its direct project imports. Every other identifier is Mathlib's or is defined further away in the library.
