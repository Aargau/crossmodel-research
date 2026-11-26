## Verdicts

**Declaration 1 (`isZero_rightDerived_pushforward_of_isAffineHom`): states it.**
**Declaration 2 (`isZero_rightDerivedPlus_pushforward`): states it.**

**Together:** yes, they state the tag; each one alone already does, and they are the same proposition up to binder order, so the second is a duplicate rather than a complement.

## Why

Matching the statement against the tag clause by clause (identical for both declarations):

| Tag | Lean |
|---|---|
| `f : X → S` a morphism of schemes | `{X S : Scheme.{u}} (f : X ⟶ S)` |
| `F` a quasi-coherent `O_X`-module | `(F : X.Modules) [F.IsQuasicoherent]` |
| `f` affine | `[IsAffineHom f]` |
| `R^i f_* F = 0` for all `i > 0` | `(i : ℤ) (hi : 0 < i)`, `IsZero (((Scheme.Modules.pushforward f).rightDerivedPlus i).obj F)` |

- **No extra hypotheses.** The only binders are the tag's own. The remaining requirements of `rightDerivedPlus` (`Additive`, `EnoughInjectives`, `HasDerivedCategory`) are not binders of the theorem, so they are filled by instance resolution, not assumed. The differing local instances in the two scopes only affect how those are found.
- **No missing clause.** The index `i` ranges over all positive integers, and nothing restricts `S`, `X` or `F` further (no separatedness, quasi-compactness or Noetherian condition).
- **The conclusion is the right object.** The one project definition, `rightDerivedPlus i`, is "object in degree 0, then `RF` on `D⁺`, then `H^i`". That is how the Stacks Project itself defines `R^i F`. It is applied to pushforward on all of `X.Modules`, not on a quasi-coherent subcategory, which is what the tag means.
- **`IsZero` for `= 0`** is the standard rendering.

## What this rests on, and what would change it

The narrowest conclusion I can support is that the statements have exactly the tag's shape, given that the Mathlib names mean what they say. I am reading those by name; their source is not in the packet. The verdict would drop to "falls short" or "cannot determine" if any of these turned out otherwise:

- **`rightDerivedFunctorPlus`** is not the total right derived functor on `D⁺`. The packet lists no project definition for it, so I take it as Mathlib's.
- **`F.IsQuasicoherent`** is stricter than the Stacks notion of locally having a presentation, for example through a universe bound on index sets that is not harmless for schemes.
- **`Scheme.Modules.pushforward`, `IsAffineHom` or `X.Modules`** resolve through the `open`s to something non-standard. The packet lists no such shadowing project definitions.
- **The `Abelian` or `HasDerivedCategory` instance** picked up in the statement is a non-canonical one. `HasDerivedCategory.standard` is the expected one, and `IsZero` does not depend on the choice up to equivalence.