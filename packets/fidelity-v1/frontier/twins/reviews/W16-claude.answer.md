**Verdict:** all three declarations state the whole tag, and together they state it too. They are the same proposition three times, so one alone would do. This rests on a few definitions the packet does not show, listed at the end.

## What the shared statement says

The three theorem signatures are identical, and they match the tag clause for clause:

| Tag 08E2 | Lean |
|---|---|
| S Noetherian | `[IsNoetherian S]` |
| f locally of finite type | `[LocallyOfFiniteType f]` |
| E in D^b_Coh(O_X) | `hcoh` (every H^j(E) coherent), plus `a b`, `hGE`, `hLE` (bounded) |
| Supp H^i(E) proper over S for all i | `hsupp`: the support (points with non-zero stalk) with its reduced induced structure is proper over S |
| Rf_*E in D^b_Coh(O_S) | `derivedCategoryBBounded IsCoherent (Rf_*E)`, which unfolds to `IsBounded ∧ ∀ n, H^n coherent` |

The pushforward is the total right derived functor of f_* on the unbounded derived category, which is the tag's Rf_*.

There is no hidden hypothesis on f. `derivedPushforwardModules` is defined in a scope with `[QuasiCompact f] [QuasiSeparated f]`, but its body does not use them, and a `def` only picks up section variables it uses. Declaration 2 confirms this: its signature is self-contained and has only Noetherian and locally-of-finite-type, from which quasi-compactness cannot be synthesized.

## Each declaration

1. **Declaration 1: states it.** The only section variables are `X S f`. The `_unconditional` name, the `isWeakSerreClass_isCoherent` local instance and the priority 2000 do not change the statement.

2. **Declaration 2: states it.** Everything is in the signature, with no section variables.

3. **Declaration 3: states it.** The `variable` line looks like it adds hypotheses, but it does not:
   - `[LocallyOfFiniteType f]` is auto-included and is the tag's own hypothesis.
   - `[IsLocallyNoetherian S]` is auto-included but redundant, since `IsNoetherian S` implies it.
   - `F`, `[F.IsQuasicoherent]` and `[F.IsFiniteType]` are not included, because `F` does not appear in the theorem's signature.

The differing priorities on `HasDerivedCategory.standard` (2000 versus 10000) cannot change the proposition. `(derivedPushforwardModules f).obj E` only typechecks if `E` lives in the same derived category the abbreviation was built with.

## Narrowest conclusion and what would change it

On what is visible, the three are one proposition (declaration 3 with one redundant instance argument), and it matches the tag with no added hypothesis, missing clause or weaker conclusion. I am taking the following at their names, because they are among the 15 definitions not shown:

- **`IsCoherent` on `X.Modules` / `S.Modules`:** it appears in both the hypothesis and the conclusion, so if it is not coherence, one side or the other falls short.
- **`IsBoundedBelow` / `IsBoundedAbove`:** if they mean something other than cohomology vanishing outside a range, the conclusion changes.
- **`modulePushforward`:** if it is not f_*, the functor is not the tag's Rf_*.
- **Name resolution:** `IsProperOver` and `derivedPushforwardModules` are flagged as possible matches; a different declaration under either name would need re-reading.
- **An unshown `include F` in declaration 3's file:** this would add `F` as a dummy argument. The zero module satisfies it, so the theorem would be no weaker, but it would be an extra argument the tag does not have.