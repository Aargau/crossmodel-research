## Verdicts

| # | Offered for | Verdict | Item |
|---|---|---|---|
| 1 | whole tag | **Falls short**, as written | Two extra hypotheses on `P`: `hsrc` and `htgt` |
| 2 | whole tag | **Cannot determine**; nothing visible falls short | "`P` is local" is carried by `hloc` and by `hP.isLocal`, and neither can be inspected |
| 3 | named part | Both named features are **stated**; whether it states the tag is **cannot determine** | Same open item as 2 |

**Together:** not determinable from this packet. Declaration 3 alone implies Declaration 2, so together they state the tag exactly when `PropertyIsLocalUpToIso P ∧ PropertyIsLocal P` asks no more than Stacks' "P is a local property".

## What matches in all three

- **Setting:** `X`, `Y`, `Z` are sheaves with `IsLocallyCountablyIndexed`, and `f`, `g` are arbitrary morphisms. There are no extra hypotheses on the spaces or on `g`.
- **pr₂:** `pullback.snd f g` has to be Mathlib's categorical pullback. The project `pullback` listed takes one morphism of ringed spaces and cannot typecheck here.
- **The three conditions:** `HasPropertyOnEveryAffineEtaleDiagram`, `HasPropertyAfterTargetCover` and `HasPropertyAfterSourceCover` match conditions (1), (2), (3) of the lemma clause by clause.
- **Stable under base change:** the `baseChange` field matches the Situation, `P(B → A) ⇒ P(C → A ⊗̂_B C)`.
- **Hypothesis on `f` in 1 and 2:** only condition (1) is assumed. That is not a shortfall, since any `f` satisfying "the equivalent conditions" satisfies (1).
- **Conclusion:** all three conditions for pr₂, plus `X ×_Y Z` locally countably indexed. That is the tag or more.

## Declaration 1

`hsrc` and `htgt` say `P ψ → P (ψ ∘ e)` and `P ψ → P (e ∘ ψ)` for a bicontinuous ring isomorphism `e` between countably weakly admissible rings. The tag lists only "local" and "stable under base change". So as written this is 0GBD for isomorphism-invariant `P`.

The shortfall is of the mildest kind. Stacks presupposes this invariance: "corresponds to a morphism of WAdm^count with property P" is only well defined for such `P`. So no `P` the lemma is meant for is excluded.

The verdict becomes "states it" if `PropertyIsLocal` already implies both hypotheses, or if tacit isomorphism-invariance is credited to the tag. If `PropertyIsLocalUpToIso` implies them, as its name suggests, Declaration 1 is at least as general as Declaration 2 and the two should get the same verdict.

## Declaration 2

The one hypothesis I cannot check is locality, and it is missing on both sides:

- **Stacks side:** the packet's entry for "local property" is the Noetherian-variant remark. It points to axioms (1)–(3) of a Situation that is not reproduced.
- **Lean side:** `PropertyIsLocal` is not shown. `PropertyIsLocalUpToIso` is shown only as three fields whose definitions are not shown.

The declaration also demands both predicates. My lean is that it states the tag: the three field names line up with three axioms, and "UpToIso" reads as "completions taken up to isomorphism", which is how Stacks means them. That is inference from names, not evidence.

## Declaration 3

The comment names two features and both are visibly there: `hf` is the disjunction of the three conditions, and the conclusion contains the `List.TFAE` together with each condition. Its hypotheses on `P` are identical to Declaration 2's, so the same open item applies.

- It is not a complementary part. It implies Declaration 2 outright, so it is the strongest of the three.
- The `TFAE` conjunct is logically idle, because three propositions that are each asserted are trivially equivalent. The real gain over Declaration 2 is the disjunctive hypothesis.

## What would change the verdicts

- **Declarations 2, 3 and "together":** seeing `PropertyIsLocal`, `LocalizationPreservesUpToIso`, `FaithfullyFlatDescentUpToIso` and `FiniteProductPreserves` next to the Situation's axioms.
  - If their conjunction is those axioms with completions up to isomorphism, 2 and 3 state the tag and together the answer is yes.
  - If any of them demands more, 2 and 3 fall short on `hloc`.
- **Declaration 1:** a proof or definition showing `PropertyIsLocal` implies `hsrc` and `htgt`.
- **Secondary, assumed sound:** `HasPropertyOnAffineChartMap` quantifies over all presentations through the unshown `QuotientSystem` and `formalSpectrum`. If some affine étale chart had no presentation, the conditions would hold vacuously there.