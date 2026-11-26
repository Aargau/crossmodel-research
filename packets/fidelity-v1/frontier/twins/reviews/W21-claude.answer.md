## Verdicts for tag 0B7K

**Declaration 1 (`isQuasiAffine_iff_isQuasiAffine`): states it**, in a formally more general form.
- **Homeomorphism:** `[IsClosedImmersion i] [Surjective i]` is equivalent to the tag's "closed immersion inducing a homeomorphism". A closed immersion is a closed embedding on underlying spaces, and a surjective closed embedding is a homeomorphism; conversely a homeomorphism is surjective.
- **Noetherian:** only `[IsNoetherian X]` is assumed, while the tag assumes both schemes Noetherian. Dropping the hypothesis on `Z` loses nothing and adds nothing, because a closed subscheme of a Noetherian scheme is Noetherian.
- **Conclusion:** `X.IsQuasiAffine ↔ Z.IsQuasiAffine` is the tag's biconditional, with both directions and no omitted clause.

**Declaration 2 (`isQuasiAffine_iff_of_isNoetherian`): states it**, essentially verbatim.
- The hypotheses are the same as Declaration 1 plus `[IsNoetherian Z]`, which the tag also has.
- The conclusion is the same biconditional.
- The section variables `Y Y' k` do not appear in the statement, so they add no hypotheses.

**Taken together:** they state the tag. Each one does so alone, and Declaration 2 is a special case of Declaration 1 with one redundant hypothesis, so the pair is a duplicate rather than a split.

## Narrowest conclusion and what would change it

The verdict rests on reading the three predicates as Mathlib's, as the packet asserts, and on my recollection of their definitions, which the packet does not reproduce:
- **`IsNoetherian X`** is `AlgebraicGeometry.IsNoetherian` (locally Noetherian and quasi-compact, which is the Stacks definition). The root module-theoretic `IsNoetherian R M` cannot be meant, since it takes two type arguments and would not elaborate as a binder here.
- **`Surjective i`** is `AlgebraicGeometry.Surjective`, i.e. surjective on underlying points.
- **`X.IsQuasiAffine`** is `AlgebraicGeometry.Scheme.IsQuasiAffine` (quasi-compact, and `X ⟶ Spec Γ(X, ⊤)` is an open immersion). This is equivalent to the Stacks definition: quasi-compact and isomorphic to an open subscheme of an affine scheme.

The verdict would change if any of these turned out differently:
- **Shadowing:** `open Stacks.Ample` or an enclosing `Stacks.*` namespace supplies a project-local `IsNoetherian`, `Surjective` or `IsQuasiAffine`. The packet says none was found.
- **Definition drift:** the Mathlib version in use defines `Scheme.IsQuasiAffine` or `IsNoetherian` differently from the above.
- **Hidden hypotheses:** an `include` or extra `variable` line, not shown in the packet, adds hypotheses to either statement.