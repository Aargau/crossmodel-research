# Packet W22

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

## Stacks Project statement (tag 0BDD)

```tex
\begin{lemma}
\label{lemma-quasi-affine-after-field-extension}
Let $k$ be a field. Let $X$ be a scheme over $k$. If $X_K$ is quasi-affine
for some field extension $K/k$, then $X$ is quasi-affine.
\end{lemma}
```

Statements from the Stacks Project, GNU Free Documentation License.

## Lean declarations carrying tag 0BDD (2)

### Declaration 1

In scope:

```lean
namespace AlgebraicGeometry
open CategoryTheory CategoryTheory.Limits AlgebraicGeometry
universe u
variable (k K : Type u) [Field k] [Field K] [Algebra k K] {X : Scheme.{u}}
  (f : X ⟶ Spec (.of k))
```

```lean
@[stacks 0BDD]
public theorem isQuasiAffine_of_fieldExtension
    (h : Scheme.IsQuasiAffine
      (pullback f (Spec.map (CommRingCat.ofHom (algebraMap k K))))) :
    Scheme.IsQuasiAffine X
```

### Declaration 2

In scope:

```lean
namespace AlgebraicGeometry
open CategoryTheory CategoryTheory.Limits CommRingCat
universe u
```

```lean
@[stacks 0BDD]
theorem isQuasiAffine_of_isQuasiAffine_baseChange
    (k K : Type u) [Field k] [Field K] [Algebra k K]
    {X : Scheme.{u}} (f : X ⟶ Spec (.of k))
    (h : Scheme.IsQuasiAffine
      (pullback f (Spec.map (ofHom (algebraMap k K))))) :
    Scheme.IsQuasiAffine X
```

## Project definitions the declarations use

None found in the library.

Any identifier not defined above is Mathlib's or Lean's.
