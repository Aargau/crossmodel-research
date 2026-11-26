**Verdicts**

| # | Offered for | Verdict |
|---|---|---|
| 1 | whole tag | **States it** |
| 2 | the implication `L` ample ⟹ `i^*L` ample | **States it** (the named part) |
| 3 | whole tag | **States it** (same statement as 1) |

**Together:** yes, they state the tag; 1 or 3 alone already does, and 2 is a consequence of either.

**Why**

- **Declarations 1 and 3:** the hypotheses are exactly the tag's and the conclusion is the same iff.
  - `i : Z ⟶ X` with `[IsClosedImmersion i]` is the closed immersion.
  - `IsHomeomorph i.base` is the homeomorphism of underlying spaces.
  - `L : X.Modules` with `[IsInvertibleModule X L]` is the invertible sheaf.
  - The conclusion is `IsAmple Z (i^*L) ↔ IsAmple X L`, with no added hypothesis and no dropped clause.
  - The two differ only in binder order and namespace.
- **Declaration 2:** it concludes `IsAmple Z (i^*L)` from `IsAmple X L`, which is the labelled direction. `_hi` looks unused, but it is the tag's own hypothesis, so it is not an extra one.
- **Pullback:** `modulePullback f` is `SheafOfModules.pullback (structureSheafHom f)`, the left adjoint of pushforward, so it is the real `i^*` and goes from modules on `X` to modules on `Z`.
- **Ample:** `IsAmple` unfolds to `IsAmpleForPowers`, which matches the Stacks definition clause by clause: `X` quasi-compact, and for every `x` some `n ≥ 1` and `s ∈ Γ(X, L^{⊗n})` with `x ∈ X_s` and `X_s` affine.
- **Invertibility of `i^*L`:** `IsAmple Z (i^*L)` needs this as an instance. `IsInvertibleModule` is Prop-valued and the statement elaborates, so it comes from the library and hides no assumption.

**Narrowest conclusion**

The statements match the tag as far down as the packet shows. I have not verified that the leaf notions are the standard ones, because these are not shown:

- `Stacks.SheafOfModules.IsInvertible`
- `tensorPow`
- `nonvanishingLocus`
- the `Γ(·, ⊤)` notation

`IsAmple`, `IsInvertibleModule` and `modulePullback` are also only "possible" matches reached through `open`.

**What would change the verdict**

- **`IsInvertible` stronger than Stacks-invertible** (for example, globally trivial): all three would fall short by an extra hypothesis.
- **`nonvanishingLocus` not the Stacks `X_s`:** all three would conclude something about a different notion. `X_s` is the set where `s ∉ 𝔪_x L_x`; a definition by "germ ≠ 0" would differ exactly on non-reduced schemes, which is the case this lemma is about.
- **`tensorPow L n` not `L^{⊗n}` for `n ≥ 1`:** same consequence as the previous point.
- **`IsAmple` or `modulePullback` resolving to a different declaration** than the ones shown: the comparison would have to be redone.