# Packet V6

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

## Stacks Project statement (tag 09I8)

```tex
\begin{example}
\label{example-pi-transcendental}
The field $\mathbf{Q}(\pi)$ is purely transcendental because
$\pi$ isn't the root of a nonzero polynomial with rational coefficients.
In particular, $\mathbf{Q}(\pi) \cong \mathbf{Q}(x)$.
\end{example}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 09I8 (4)

### Declaration 1

In scope:

```lean
open Real IntermediateField
```

```lean
@[stacks 09I8]
noncomputable def adjoinPiAlgEquivRatFunc : ℚ⟮π⟯ ≃ RatFunc ℚ :=
  (RatFunc.algEquivOfTranscendental _ transcendental_pi |>.symm).toEquiv
```

### Declaration 2

In scope: the same as for the previous declaration.

```lean
@[stacks 09I8]
instance purelyTranscendental_adjoinPi : PurelyTranscendental ℚ ℚ⟮π⟯
```

### Declaration 3

In scope: the same as for the previous declaration.

```lean
@[stacks 09I8]
theorem transcendental_pi : Transcendental ℚ π
```

### Declaration 4

In scope:

```lean
open IntermediateField
```

```lean
@[stacks 09I8 "immediate generalization"]
theorem Transcendental.purelyTranscendental_adjoin
    {k K : Type*} [Field k] [Field K] [Algebra k K] {x : K} (hx : Transcendental k x) :
    PurelyTranscendental k k⟮x⟯
```

## Project definitions the declarations use

Found anywhere in the library, followed two levels deep. "Possible" means the short name is reached through an `open`, so a Mathlib declaration of the same name may be the one meant.

```lean
-- PurelyTranscendental
class PurelyTranscendental (k K : Type*) [Field k] [Field K] [Algebra k K] : Prop where
  exists_basis (k K) : ∃ s : Set K, AlgebraicIndepOn k id s ∧ adjoin k s = ⊤
```

Any identifier not defined above is Mathlib's or Lean's.
