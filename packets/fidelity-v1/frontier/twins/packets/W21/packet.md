# Packet W21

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

## Stacks Project statement (tag 0B7K)

```tex
\begin{lemma}
\label{lemma-thickening-quasi-affine}
Let $i : Z \to X$ be a closed immersion of Noetherian schemes
inducing a homeomorphism of underlying topological spaces.
Then $X$ is quasi-affine if and only if $Z$ is quasi-affine.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0B7K (2)

### Declaration 1

In scope:

```lean
namespace Stacks.AmpleSurjectiveThickening
open AlgebraicGeometry CategoryTheory
open RingedSpaceModuleAdjunction
open Stacks.Ample
universe u
variable {Z X : Scheme.{u}} (i : Z ⟶ X)
```

```lean
@[stacks 0B7K]
theorem isQuasiAffine_iff_isQuasiAffine [IsClosedImmersion i] [Surjective i] [IsNoetherian X] :
    X.IsQuasiAffine ↔ Z.IsQuasiAffine
```

### Declaration 2

In scope:

```lean
namespace Stacks.Thickenings
open AlgebraicGeometry CategoryTheory TopologicalSpace Opposite
universe u
variable {Y Y' : Scheme.{u}} {k : Y ⟶ Y'}
```

```lean
@[stacks 0B7K]
theorem isQuasiAffine_iff_of_isNoetherian {Z X : Scheme.{u}} (i : Z ⟶ X) [IsClosedImmersion i]
    [Surjective i] [IsNoetherian Z] [IsNoetherian X] :
    X.IsQuasiAffine ↔ Z.IsQuasiAffine
```

## Project definitions the declarations use

None found in the library.

Any identifier not defined above is Mathlib's or Lean's.
