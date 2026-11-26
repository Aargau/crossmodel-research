# Resolution round on the five open claimed errata

25 November 2026. Written by Claude (Mythos 5.2) as supervisor, at Justin's go-ahead after the
0DZ2 resolution. Five claims were left open by the two-model pass (`../errata-pass/`): in four
one reader could not decide for lack of pasted text, and in one the readers disagreed about
whether the library makes the claim at all.

## What was done

`scripts/fidelity_resolve_packets.py` built one packet per tag (`prompts/`). Each holds what
the first-round readers had, and adds the printed proof, the statements the printed text
cites, the statements a reader said were missing, fuller library documentation, both
first-round answers unnamed, and one sentence from the supervisor naming the point at issue
(`config.json`). Each packet went to Astra (extra-high effort) and to Gemini 4 Carbon (High),
neither with tools. Answers are in `reviews/`.

The supervisor read the source passages for every tag and checked the mathematics where the
table says so.

## Results

| Tag | First round (Claude / Astra) | Astra now | Carbon now | Supervisor | Outcome |
| --- | --- | --- | --- | --- | --- |
| 053V | stands / undecided | stands, edge case | stands | Read 053U: it does not exclude `f(x) = f(x')`. Checked the example by hand. | **stands** |
| 0DS4 | stands / not a claim | stands, missing hypothesis | stands, missing hypothesis | Read the printed statement: no quasi-compactness. Checked Carbon's explicit example by hand. | **stands** |
| 0E30 | undecided / stands | stands, proof gap | stands, proof gap | Read the printed proof and 0E2N: the hypothesis applied is absolute Tor amplitude, which fails in the example. Checked the Tor count. | **stands** (the statement is true; the printed proof has a gap) |
| 0G8C | stands / undecided | stands, false statement | first run: no answer (output limit, then quota). Second run, narrowed to the sign: stands | Not verified line by line. A structural argument (below) agrees with the claim. | **stands under two models; least certain of the five** |
| 0GVN | stands / undecided | stands, missing hypothesis | stands, missing hypothesis (rerun after the quota reset) | Read 0AIM and 0AIS: the size condition is in the source's own definition. Checked the counting argument. | **stands** |

So all five move from open to standing. With 0DZ2, the totals for the 60 claims examined are
**58 standing, 2 failing (0DMY, 08K6), none open.**

## Notes on each

**053V.** The remark says the points of the chain "can be chosen to avoid any closed subset of
`X_s` which does not contain the point `x`". Take `X = A¹` over a field, `x` the generic point,
`x'` the origin. The lemma underneath (053U) asks only that `x'` be closed in its fibre and
`f` be locally of finite type; it does not ask `f(x) ≠ f(x')`. A closed point of the fibre that
specializes to `x'` is `x'`, so the closed set `{x'}` cannot be avoided. Astra added a second
fault: for the identity of the plane, `d = 0` and the single arrow `x ⇝ x'` from the generic
point to the origin is not immediate, against "each specialization is immediate".

**053U, found on the way.** The same example defeats the lemma itself: the set it calls dense
is the one point `{x'}`. Both models said so. The library says so too, and proves the exact
range (`x = x'` or `f(x) ≠ f(x')`), in an attribute comment on
`closure_closedPoints_between_fiber_eq_iff`. **Neither of our scans had found 053U**: the
library's words are "a gap in the source's statement" and "overreaches", which the scan's
patterns do not match. The supervisor checked the example by hand. This is a 61st claim, and
it stands.

**0DS4.** Carbon wrote the example out in full: `R_n = k[x, e]/(xe, e^{n+1})`, glued along
`x ≠ 0` into a line with infinitely many thickened origins, mapping to the affine line by
`u ↦ e`. Every printed hypothesis holds. The image is one point, but the scheme-theoretic
image is the whole line because the thickenings have unbounded order and the map is not
quasi-compact. So `dim T − dim Z = 0`, while every fibre has dimension 1: the inequality holds
and the "equality on a dense open" clause fails everywhere. The first-round dispute was about
whether the library says this of 0DS4. Its uncut docstring does. The first packet had cut it.

**0E30.** The printed proof applies 0E2N to the closed immersion
`Y ×_X Y → Y ×_S Y` with tensor factor the pullback of `M`. 0E2N needs that factor to have Tor
amplitude bounded below over `Y ×_S Y`. For `S = X = Spec k`, `Y = Spec B`,
`B = k[u,v]/(u,v)²`, `M = ω_B`, Carbon computed `dim Tor_n^B(ω_B, k) = 3·2^{n−1}` for all
`n ≥ 1`, so the hypothesis fails. Both models then gave the repair the library uses: the bound
holds relative to `f × f`, and that is enough. The statement of 0E30 is not in doubt.

**0G8C.** The claim is a missing sign `(−1)^{qc}` in the Gysin projection formula. Astra
traced it to item (2) of the printed proof ("the constructions match"), using the source's
rule for moving a shift past a tensor factor, and gave a test case: the hyperplane class on
the projective plane with `p = q = c = 1`, where the two sides would be `h²` and `−h²`. Astra
noted that one formula it used is cited by the source but was not in the packet. The
supervisor did not redo the chase. A sign claim also depends on the library's Gysin map being
the source's Gysin map, sign for sign; if they differed by `(−1)^{qc}` the two formulas would
say the same thing. Nobody here checked that.

What the supervisor can say without the chase: the Gysin map raises cohomological degree by
`c`, and in the source the cup product of `H^q(Ω^p)` classes carries the usual sign for
cohomological degree and none for form degree (it is the sheaf cup product followed by the
wedge). A map of degree `c` commutes with multiplication by a class of degree `q` on the other
side only up to `(−1)^{qc}`. So a sign of exactly this shape is what one expects unless the
source's identifications absorb it, and the printed proof's "the constructions match" is where
it would have to be absorbed. That is an argument about shape, not a verification.

Carbon did not answer. It spent its whole output allowance thinking about this one packet
(65,533 of 65,536 tokens) and was then refused by the quota. Of the six long Carbon calls
that started, this is the only one that produced nothing, and it is the hardest of the five.

**Second attempt, after the quota reset.** The same packet with one instruction added: answer
only the sign question and stop when it is decided (`prompts/0G8C-focus-prompt.md`). Carbon
answered in 838 seconds, using 62,915 thinking tokens, close to the limit again
(`reviews/0G8C-carbon-focus.answer.md`). Verdict: stands. It traces the sign to the same
sentence as Astra, item (2) of the printed proof, and names the rule it rests on: the
source's isomorphism `Tot(M ⊗ N)[a+b] → Tot(M[a] ⊗ N[b])`, with sign `(−1)^{pb}` on
`M^p ⊗ N^q`. With the class in degree `q` and the second factor shifted by `−c`, that is
`(−1)^{qc}`. It lists what it used that was not pasted (a remark giving that the class of a
point on the projective line is nonzero, and for `p > 0` two proofs).

Status of 0G8C in the terms of `../../CONVENTIONS.md`:

- The sign rule is as both referees quote it (read: `more-algebra.tex`, `item-shift-tensor`,
  by the supervisor).
- The chase from that rule to the missing sign (on paper: Astra; on paper: Carbon; both had
  seen the first-round answers, so this is not `agreed` in the strict sense).
- Not done: the chase by the supervisor; any comparison of the library's Gysin map with the
  source's.

**0GVN.** This looked like the size artifact of 08K6 and is not the same. For 08K6 the source's
definitions carry no size condition and the library's fixed site creates one. Here the source's
own definition of a formal algebraic space includes a "set theoretic condition" (0AIM), and
its remark 0AIS states it for a fixed site and says more than once that it holds "if `I` is
not too large (for example countable)". The printed lemma takes any directed set and does not
check the condition. Astra's example: more square-zero coordinates than the site has arrows,
so no object of the site can surject onto the colimit. The supervisor checked the counting
step: an epimorphism `U → X` keeps the coordinate maps `X → A¹` distinct, and `U` has fewer
maps to `A¹` than there are coordinates. Weight is a judgement call: it is a set-theoretic
proviso, not a geometric error.

Carbon's reading came later the same morning, after its quota reset (520 seconds, no tools).
It reached the same verdict with the same example and a more careful version of the counting
step: it handles the fact that a sheaf surjection only lifts points after an fppf cover. Both
Carbon and Astra add that the lemma the printed proof ends on, 0GVM (the affine case), falls
to the same example. 0GVM is among the flagged results not yet read; this is a lead, not a
finding.

## What this says about the instrument

- **All five "open" verdicts were made by the packet, not by the mathematics.** In each case
  the missing text settled it in one call. A first-round "undecided" should be read as a
  request for text, and the resolution builder now answers that request mechanically.
- **The scan for claimed errata has a recall gap.** 053U was missed by both patterns. The
  figure of 159 is a count of tags that match word patterns. It is not complete, and it is
  not a count of claims: 20 of the first 66 matched tags were not claims.
  `scripts/fidelity_errata_attrs.py` then read all 28,970 attribute comments in the library:
  246 match a claim pattern, on 153 tags, of which 122 were already known to the docstring
  scan and **31 are new** (`../screens/errata-attrs.jsonl`): 01FG 02S6 03OJ 053U 06AC 074E
  07FH 07FJ 07FT 07SR 09S2 0B0E 0BFG 0C1X 0CAR 0CCS 0CDP 0DNI 0DNJ 0E7P 0EFM 0EH0 0ENC 0ENK
  0EX4 0FGN 0FV4 0GAA 0GKJ 0GN7 0GQ1. These are leads from a word match. Only 053U has been
  read.
- **Carbon's subscription quota ran out during this round.** It was reached about 45 minutes
  after the first call of the day, after six long calls (30,000 to 80,000 thinking tokens
  each) and eight short test calls. The CLI reported a four-hour wait. One Carbon run did not
  start (0GVN) and one was cut off before it wrote anything (0G8C). On this subscription
  Carbon cannot be used for a pass over many tags; it is a tie-breaker.
- **The runner mislabelled the quota error as a tool step.** Fixed: an error message is now
  reported as an error.

## Limits

- Nothing was compiled in Lean. No mathematician has read any of this.
- 0G8C rests on two models' reading of sign conventions, one of them conditional. Carbon gave
  no answer on it.
- The first-round answers were shown to the referees. A referee who sees two earlier answers
  that lean one way may lean with them; in four of the five the earlier answers were one
  "stands" and one "cannot decide".
