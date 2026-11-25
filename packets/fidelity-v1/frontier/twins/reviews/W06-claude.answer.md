**Verdict:** both declarations state the tag — Declaration 2 as written, Declaration 1 in a more general form — so together they state it.

**How I read the tag.** The printed lemma leaves `j`, `η` and the base scheme undefined, so it only has content with its section's standing assumptions. From my recollection of the Stacks Project (not from the packet), the section "Higher vanishing for the multiplicative group" fixes an algebraically closed field `k`, a smooth curve `X` over `k`, and `j : η → X` the inclusion of the generic point. I judge against that.

**Conclusion, common to both.** The conclusion is `R^q j_* G_{m,η} = 0` for `q ≥ 1`, with nothing weakened or left out.
- `genericPointInclusion X` is `Spec K → X` for `K = X.functionField`, which is `j`.
- `etaleAbelianDirectImage` is pushforward of abelian sheaves along étale base change, i.e. `j_*`.
- `.rightDerived q` applied to `multiplicativeSheaf (Spec K)` is `R^q j_*` of the sheaf `U ↦ Γ(U, O_U)ˣ`, universe-lifted.
- `IsZero` with `1 ≤ q` is the vanishing for all `q ≥ 1`.

**Declaration 1 (`…_of_trdeg_eq_one`): states it, as a generalization.**
- Its hypotheses are: `k` algebraically closed, `X` integral, some `k`-algebra structure on `K`, and `trdeg_k K = 1`.
- It drops smoothness, finite type, separatedness, and any `k`-structure on `X` itself.
- Every instance of the tag satisfies these: a curve is integral, its structure map makes `K` a `k`-algebra, and `trdeg_k k(X) = dim X = 1`.
- So the transcendence-degree hypothesis is a consequence of the tag's assumptions, not an extra restriction.
- The one caveat is that specializing to the tag uses the standard fact that dimension equals transcendence degree for varieties, which is not in the packet.

**Declaration 2 (`…_smoothCurve`): states it.**
- Its hypotheses are `IsAlgClosed k`, `IsCurve k g` and `Smooth g`.
- `IsCurve` unfolds to integral, separated, locally of finite type, quasi-compact, and Krull dimension 1, which is the Stacks definition of a curve.
- This is the section's setting exactly, with no extra hypothesis and no missing clause.

**Together:** yes, the declarations state tag 03RJ; each does so alone, and Declaration 2 is the special case of Declaration 1.

**Narrowest conclusion.** Reading 03RJ with the standing assumptions above, Declaration 2 is a faithful statement and Declaration 1 a strict generalization.

**What would change the verdict:**
- **Different standing assumptions.** If the section fixes something other than what I recall, Declaration 2 could carry extra hypotheses (if the section assumes less) or fall short (if it assumes something different).
- **Name resolution.** `IsCurve` is only a "possible match", and `Smooth` is assumed to be Mathlib's smooth morphism of schemes. If either resolves elsewhere, Declaration 2 needs re-checking.
- **A stricter standard for Declaration 1.** If "states it" required the tag's hypotheses to appear literally rather than be implied by a standard theorem, Declaration 1 would be a generalization needing a bridge lemma, though still not a shortfall.
- **Universe encoding.** The derived functors are taken in sheaves of `AddCommGrpCat.{u+1}` on the full category `X.Etale`. I take this as the library's encoding of abelian sheaves on the small étale site; the packet does not show a comparison with a small-site version.