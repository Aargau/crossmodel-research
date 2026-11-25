## Verdicts

| # | Offered for | Verdict |
|---|---|---|
| 1 | essential surjectivity, arbitrary stages | **States it** (slightly more general) |
| 2 | whole tag | **Cannot determine from this packet**; nothing visible falls short |
| 3 | whole tag | **Cannot determine from this packet**, for the same reason as 2 |

**Together:** undetermined for that one reason. If the unseen hom-sets of `Stage D j` are what their usage suggests, Declaration 2 or 3 alone states the tag and Declaration 1 adds only a part of it.

## Declaration 1

- **Hypotheses:** these are the tag's: a nonempty directed preorder, affine transition maps, a limit cone, and `X` over `c.pt` that is quasi-compact, quasi-separated and locally of finite presentation. Nothing is assumed about the stages `S_i`.
- **Conclusion:** there is an `i` and an `Xᵢ` in `C_{S_i}` with `X ≅ Xᵢ ×_{S_i} S` in `Over c.pt`. That is exactly essential surjectivity of the base change functor.
- **`FinallySmall.{u} I`:** this is not an extra hypothesis. For `I : Type u` it holds automatically, which is how Declaration 3 gets it through `finallySmall_of_essentiallySmall`. With `I : Type v` the statement covers more index sets than the tag.

## Declarations 2 and 3

Declaration 3 is Declaration 2 at `v = u`, which is the tag's own setting. Declaration 2 is the universe generalisation. Neither adds a hypothesis the tag lacks.

What the packet shows matches the tag:

- **Codomain:** `CatQcqsLfp c.pt` is exactly `C_S`.
- **Domain, on objects:** `Stage D j` has objects `(src ≤ j, W ∈ C_{S_src})`, and `Stage.up` only relaxes the bound. So the colimit's objects are pairs `(i, W_i ∈ C_{S_i})`.
- **Functor, on objects:** `toLimit` sends such a pair to `W_i ×_{S_i} S`. The essential-surjectivity half is therefore the tag's, and coincides with Declaration 1.
- **Using `Stage D j` instead of `C_{S_j}`:** this is not a defect in itself. Base change is only a pseudofunctor, `Stage` is a strict replacement, and a directed colimit in `Cat` is computed on objects and on morphisms.

What the packet does not show decides the other half:

- **Missing definitions:** the `Category (Stage D j)` instance (hom type, composition), `conjIter`, `stageMap` and `Stage.homMk` are absent.
- **The closing line is wrong here:** it says undefined identifiers are Mathlib's. That cannot hold for `Stage.homMk`, `Stage.hom_ext`, `toLimit_up` or `isQcqsLfp_pullback_π`, which are about project structures. As far as I know, `conjIter` and `stageMap` are not Mathlib names either.
- **Why it matters:** "full and faithful" is the tag's clause only if `Hom_{Stage D j}(o, o')` is `Hom_{S_j}` between the base changes of `o.obj` and `o'.obj` to `S_j`, and `conjIter` is base change conjugated by the canonical pullback isomorphisms.
- **What the usage suggests:** `f.down` is fed to `conjIter (stageMap D o.le) (stageMap D o'.le) …`, and the result is a map between `Over.pullback` objects. That points to the expected definition, but it is an inference.

## Narrowest conclusion and what would change it

- **Supported by the packet:** Declaration 1 states its part. Declarations 2 and 3 assert that a functor out of a colimit whose objects are pairs `(i, W_i)`, acting on objects by base change to `S`, is an equivalence. Their morphism-level content is not pinned down.
- **Would move 2 and 3 to "states it":** the `Category (Stage D j)` instance and `conjIter` being as described above. Then Declaration 3 states the tag exactly and Declaration 2 more generally.
- **Would move 2 and 3 to "falls short":** homs in `Stage D j` being anything else, for example maps over `S_src` not base-changed to `S_j`. Then the domain is not `colim C_{S_i}` and the conclusion is a different full-faithfulness statement.
- **Would change Declaration 1:** only if `Over.pullback` or the three scheme predicates resolved to project-local definitions rather than Mathlib's, which the packet says they do not.