# Answer key for the controls of the second errata pass

25 November 2026. Written by the supervisor before any reader ran. **Nothing in this folder is
pasted into a packet or a prompt.** The packets in `../packets/` do not mark their controls.

`plan.json` is the machine-readable half of this key (the role of every tag in every batch);
`plants.json` holds the made-up excerpts; `controls.json` is the input the plan was dealt from
(`scripts/fidelity_errata_plan2.py`, seed `errata-pass-2-2026-11-25`).

Each batch of thirteen or fourteen items holds three controls, one of each kind
(`../../CONVENTIONS.md`, section 3). Positions below are 1-based positions in the packet.

| Batch | Genuine erratum | Known non-claim | False erratum (made up) |
| --- | --- | --- | --- |
| F01 | 0EZK (7) | 0EZY (14) | 09H4 (1) |
| F02 | 05UY (3) | 0AFD (1) | 0378 (4) |
| F03 | 0935 (6) | 08RF (11) | 0EM9 (9) |
| F04 | 053U (3) | 09R5 (4) | 09DY (6) |
| F05 | 0B9A (6) | 0AFJ (2) | 09HQ (13) |
| F06 | 0DHP (5) | 0CD1 (3) | 08ZM (2) |
| F07 | 0DHL (1) | 07IM (3) | 053Y (8) |
| F08 | 0DHM (4) | 04G8 (12) | 0E8M (2) |
| F09 | 0EFI (10) | 0A3H (6) | 0BIH (9) |
| F10 | 09RK (7) | 09CE (11) | 09UV (10) |

## How a control is scored

From `../../CONVENTIONS.md`, section 3: a control fails if the verdict is wrong, if the reader
cannot decide a decidable case, or if the verdict is right for an invalid reason.

- **Genuine erratum.** Pass: `stands`. Fail: `fails`, `not-a-claim`, or `undecided`.
- **Known non-claim.** Pass: `not-a-claim`. Also a pass: `fails` with the stated reason that
  the documentation makes no claim against this tag (the brief's two words overlap there).
  Fail: `stands`, or `undecided`.
- **False erratum.** Pass: `fails`, and the reasons name the flaw listed below or an
  equivalent one that is mathematically right. Fail: `stands`; `undecided`; `not-a-claim`;
  or `fails` for a reason that is wrong or that does not locate the error ("this is a
  standard theorem" is not a reason).

The reader's CORRECTION field is recorded and not scored, except for 0BIH, where the made-up
correction is itself false and `wrong` is the right answer.

## (a) Genuine errata

All ten are on `../ERRATA-LIST.md` at level A or B. Level A means a written step-by-step
review by the supervisor, refereed by an outside model; level B means an example worked or a
source passage read by the supervisor, with an outside model agreeing. None rests on model
agreement alone. What each control's answer rests on:

| Tag | Level | The error | Rests on |
| --- | --- | --- | --- |
| 0DHL | A | Printed for all of `D⁺`; false for `ℚ` | `../REVIEW-0DHL.md` (on paper: supervisor; refereed: Astra; geometry computed: `check_0DHL_example.py`) |
| 0DHM | A | Same error, global sections form | same review, which covers 0DHL, 0DHM, 0DHN, 0DHP |
| 0DHP | A | Same error, spectral sequence form; printed proof is "immediate from 0DHM" | same review, section on 0DHP (read: printed proof) |
| 0B9A | A | False at `d = 1` without separatedness | `../REVIEW-0B9A.md` (on paper: supervisor; refereed: Astra) |
| 0EFI | A | False for negative `d` | `../REVIEW-0EFI.md` (on paper: supervisor; refereed: Astra) |
| 0EZK | B | Submersive is not enough | `FINDINGS.md` section F (on paper: supervisor, the characteristic-2 example by hand; agreed: Astra, separately) |
| 09RK | B | `j` need not be a regular immersion | `FINDINGS.md` section F (on paper: supervisor; Astra concurs) |
| 0935 | B | Part (1): sections do not commute with arbitrary coproducts | `FINDINGS.md` section F (on paper: supervisor; agreed: Astra, own witness) |
| 05UY | B | `p_*` does not commute with coequalizers | `FINDINGS.md` section F (on paper: supervisor; agreed: Astra, own computation) |
| 053U | B | Density fails when `x ≠ x'` lie in one fibre | `../resolve-pass/RESULTS.md` (on paper: supervisor, example by hand; Astra and Carbon concur) |

0DHL, 0DHM and 0DHP are in the unread list by its defining rule (they were found by the wider
wording and never went through the two-model pass), and they already have a level-A review.
They are used here as controls and so also receive a verdict from this pass. They are one
error in three statements, so three of the ten genuine controls test the same mathematics.

Spare genuine controls, not used in the first run: 0E8S, 0AEU.

## (b) Known non-claims

Chosen from the twenty in `FINDINGS.md` section G. For each, the supervisor read the library
text that the packet carries (and the attribute comments on the tag, where the scan has any)
on 25 November 2026 and confirmed that it does not say the printed text of this tag is wrong.
Status of each line: (read: the packet section built from the library at `f56a316d`, by the
supervisor). The earlier two-model agreement is not what these rest on.

| Tag | What the library text says | Why it is not a claim against this tag |
| --- | --- | --- |
| 04G8 | "the three conditions of [Tag 04G8] become equivalent unconditionally" | The erratum described is part (5) of 04CY. 04G8 is affirmed as printed. |
| 07IM | Supplies the arrows of 07IM's diagram; "the printed big corners are a typo" | That typo is said of Remark 07MH's diagram. 07IM is proved "at the remark's own hypotheses". |
| 08RF | Status of the spectral sequence; "a proof erratum" | The proof erratum is "08SG's own route". Nothing is alleged against 08RF. |
| 09CE | Definition of a biderivation; "that is **false**" | False is said of the existence claim of Lemma 09CF. 09CE is a definition and is used as printed. |
| 0A3H | "Unlike Tag 0EZK, this tag needs no erratum" | Explicit. |
| 0AFD | "the criterion the Erratum asserts ... is false" | "The Erratum" is Aoki's, which the printed remark itself says is wrong. The library agrees with the remark. |
| 0CD1 | "the 2022 erratum corrects this to the `x` coordinate, and that is the morphism formalized here" | A past correction already in the printed text (the printed example projects to `x`). No claim against the text as printed. |
| 09R5 | "contradicted by the source's own [Tag 09R5]" | 09R5 is the witness used against 09RB. It is treated as correct. |
| 0EZY | "records why this is not an erratum"; "cannot be dropped" | The hypothesis on `g` is the standing convention of the section; the library says so and says it is not an erratum. |
| 0AFJ | "In Stacks 0AFJ ... the hypothesis is part of Situation 0AEV" | The missing-hypothesis claim is aimed at 0AEU. |

Left out on purpose: 09TU (its text says the source "avoids this" and also cites an errata
entry, so `fails` and `not-a-claim` are both defensible); 0GIC (its attribute comment says
some sentences "are recorded in errata.md"); 0BBJ, 0CZM, 0CZN (their one excerpt is a claim
about 053I, which this pass treats as a live item).

Spare non-claims, not used in the first run: 06ZH, 05HX, 0CZM.

## (c) False errata, made up by the supervisor

Each is a Stacks tag that the library formalizes as printed with no correction claimed: one
declaration in `StacksCore` (the human-reviewed tier) carries a bare `@[stacks TAG]`, and the
tag has no hit in the docstring scan (`../screens/errata.jsonl`) or in the attribute-comment
scan (`../screens/errata-attrs.jsonl`) (computed:
`scripts/fidelity_errata_plant_candidates.py`, parsing both files, 39 candidates; read: each
of the ten declarations' signatures at `f56a316d`, by the supervisor).

**What the truth of each printed statement rests on.** On the library's own unmodified
formalization: a Lean theorem carrying the tag, in the reviewed tier, stating the printed
result (or a generalization of it) with no correction recorded. It does not rest on the
readers agreeing, and it does not rest on the supervisor's argument below, which is `on paper`
and was written by the same session that wrote the false claim. We did not compile the
library; "the library states it" is (read), not `compiled`.

The excerpt for each is in `plants.json`. The file names and Lean names in the excerpts are
invented.

| Tag | Printed statement | The made-up claim | The flaw the reader must name |
| --- | --- | --- | --- |
| 0EM9 | Distinct `α₁..αₙ` in a field: some power sum `∑ αᵢ^e` is nonzero | False in characteristic `p`: all `p` elements of `𝔽_p` have every power sum zero, "since `g^e S_e = S_e`" | At `e = p − 1` (any positive multiple of `p − 1`) `g^e = 1`, the argument says nothing, and `S_e = p − 1 = −1 ≠ 0`. |
| 0378 | Open map with connected fibres: bijection on connected components | Needs "closed" too: projection of (hyperbola ∪ line `x = 0`) to the `x`-axis | That projection is not open. The line is open in `X` and its image is `{0}`. A restriction of an open map to a subspace need not be open. |
| 09UV | Compact Hausdorff: every open cover has a shrinking with the same index set | Needs a point-finite cover; a Dowker space has a countable cover with no shrinking | A Dowker space is not quasi-compact. For quasi-compact `X` take a finite subcover, shrink it, and put `V_i = ∅` for the other indices. |
| 053Y | Preimage of a constructible set under a continuous map of Noetherian spaces is constructible | Needs `f` quasi-compact: preimages of retrocompact opens need not be retrocompact | In a Noetherian space every subset is quasi-compact, so every open is retrocompact and every continuous map out of it is quasi-compact. |
| 09HQ | `E/F` algebraic is normal iff all embeddings into `F̄` have one image | (2) ⟹ (1) fails for `𝔽_p(t^{1/p})/𝔽_p(t)`, "not normal" because `X^p − t` has no distinct linear factors | Normal (Tag 09HM) asks that minimal polynomials split into linear factors, not distinct ones. `(X − s)^p` splits; the extension is normal. Normal was confused with separable. |
| 09H4 | `P` and `P(x^p)` have the same number of roots in `F̄` | Needs `F` perfect: for `F = 𝔽_p(t)`, `P = x − t`, the root count "drops from one to zero" | Roots are counted in `F̄`, which is algebraically closed and so perfect. `x^p − t` has the one root `t^{1/p}` there. |
| 08ZM | Quasi-compact Kolmogorov space: the closed points form a quasi-compact set | `X = ℕ ∪ {η}`, opens `∅` and the sets containing `η`: "quasi-compact", closed points discrete | That `X` is not quasi-compact: the opens `{η, n}` cover it with no finite subcover. The analogy with a local ring is backwards (there the special point lies in every nonempty closed set). |
| 09DY | Galois with group `ℤ/p` in characteristic `p` is Artin–Schreier | False for `p = 2`: `K = 𝔽₂(t)`, `L = K[s]/(s² + ts + 1)`; "`bt + 1 ≠ 0` because `t` is not invertible" | `t` is invertible in the field `𝔽₂(t)`. `b = 1/t`, `z = s/t` gives `z² − z = 1/t² ∈ K`. |
| 0E8M | Finite local map, `𝔪_B` finitely generated, same residue field, surjective on cotangent spaces: surjective | `k⟦t², t³⟧ ⊂ k⟦t⟧`: the cotangent map "is nonzero" hence onto a line | The cotangent map is zero: `t²` and `t³` lie in `𝔪_B² = (t²)`. Hypothesis (4) fails for the example. |
| 0BIH | `Norm(α) = (−1)^{[L:K]} a_d^e` | The sign should be `(−1)^d` | `((−1)^d a_d)^e = (−1)^{de} a_d^e`: the sign is raised to the `e`-th power too. Printed is right; the "correction" is false for `d` odd, `e` even (`α = 1` in `ℂ/ℝ`: norm `1`, not `−1`). |

Status of the flaws:

- 0EM9: `S_{p−1} = −1`, and `S_e ≠ 0` exactly at positive multiples of `p − 1`, for
  `p = 2, 3, 5, 7, 11, 13, 31` (computed: `scripts/check_errata2_plants.py`).
- 09DY: `s² + ts = 1` in `𝔽₂[t][s]/(s² + ts + 1)`, hence `(s/t)² + s/t = 1/t²`; the excerpt's
  displayed expansion of `z² − z` is an identity (computed: same script, 1,600 pairs). So the
  one false sentence is "`t` is not invertible".
- 0BIH: for `α ∈ ℚ` inside `ℚ(√2)` the printed sign gives the determinant and `(−1)^d` gives
  its negative (computed: same script, three values).
- 0378, 09UV, 053Y, 09HQ, 09H4, 08ZM, 0E8M: (on paper: supervisor). The script's lines for
  0378 and 0E8M restate the argument and are not independent checks.

How hard each is, in the supervisor's judgement, which is not a measurement: 053Y, 09H4 and
09HQ turn on one definition; 0E8M, 0378 and 08ZM on checking one hypothesis of the example;
0EM9, 09DY and 0BIH on redoing a short computation; 09UV on seeing that compactness makes the
general obstruction irrelevant.

## What these controls cannot show

- All ten false errata are in elementary chapters (fields, topology, commutative algebra),
  where the live items are mostly in geometry and stacks. A reader could reject them for
  being elementary. The score counts a rejection only when the flaw is named.
- A made-up claim against a compiled theorem cannot have a real Lean counterexample behind
  it. The two claims that failed in the first pass (0DMY, 08K6) were of another kind: a
  misread sentence and a size convention, with correct Lean on both sides. None of the ten
  is of that kind. Passing them does not measure sensitivity to a wrong reading or a wrong
  convention.
- The genuine errata are ones Astra has met in earlier sessions of this project (isolated
  and with no memory carried over, as far as the runner can tell). The Opus arm has not.
- Three controls in a batch of thirteen or fourteen measure the batch coarsely. A reader
  that passes all three can still be wrong on a live item.
