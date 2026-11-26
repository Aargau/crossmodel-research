# Packet D3

## Question

Does the Lean statement say what the Stacks tag says? Answer one of: faithful; more general;
weaker; different statement; cannot determine from this packet. For weaker or different, name
the first discrepancy: the added hypothesis, the missing clause or the changed conclusion. For
cannot determine, name the identifier whose meaning you need. State the narrowest conclusion
your evidence supports and what would change your verdict.

The proof is machine-checked and is not in question. Proofs, comments and docstrings have been removed.

## Stacks Project statement (tag 09I8)

```tex
\begin{example}
\label{example-pi-transcendental}
The field $\mathbf{Q}(\pi)$ is purely transcendental because
$\pi$ isn't the root of a nonzero polynomial with rational coefficients.
In particular, $\mathbf{Q}(\pi) \cong \mathbf{Q}(x)$.
\end{example}
```

Statement from the Stacks Project, GNU Free Documentation License.

## Lean statement

```lean
@[stacks 09I8]
theorem transcendental_pi : Transcendental ℚ π
```

## Context in scope

```lean
open Real IntermediateField
```

## Project definitions the statement uses

None found in the same file or its direct project imports. Every other identifier is Mathlib's or is defined further away in the library.
