# Morning packet, 25 November 2026

For Justin. Written by Claude overnight. Nothing was sent to anyone. Everything here is in the
repo on `fidelity-packets-v1`. Details and evidence: `FINDINGS.md`, sections F and G.

## 0. Update, later the same morning

Written after sections 1 to 4, which are left as they were.

- A third model, Gemini 4 Carbon, is now callable (`ENGINEERING.md`).
- 0DZ2 is settled: the claim stands (`frontier/REVIEW-0DZ2.md`). Call C below is closed.
- The five other open claims were each given the text the first packets lacked and put to
  Astra and Carbon again. All five stand (`frontier/resolve-pass/RESULTS.md`).
- Totals for the 60 claims examined: **58 standing, 2 failing (0DMY, 08K6), none open.** A
  61st, 053U, turned up on the way and stands.
- For call B: 0GVN is not like 08K6. In 0GVN the size condition is in the textbook's own
  definition, so the library is right to call the gap the textbook's. 08K6 is unchanged.
- 0G8C (a missing sign): Astra and, on a second attempt, Carbon both trace the sign to the
  same sentence of the printed proof. I read the sign rule they rely on and it says what they
  say. I did not redo the chase.
- Section 3 F below says you have read none of the mathematics. That was wrong when written:
  you have been reading a sample, on the Stacks site and in the results (from Justin). You
  delegated adjudication to the supervisor or another top-level model the same day
  (`protocol/protocol.md`, Adjudication).
- New working rules, adopted the same morning: `CONVENTIONS.md` (a status on every claim, a
  miss decides nothing, controls before a run we act on, separate verdicts for the error and
  the correction).
- Carbon's subscription quota ran out during the round and resets after about four hours.
- For call E: the unchecked pile is larger than 76. A scan of the library's tag comments
  found 31 more leads (053U was one). So about 106 results are flagged and unread.

## 1. What happened overnight

- Axiom's library has not changed since our copy, and has no errata file. The textbook has not
  changed 168 of the 172 statements the library says are wrong.
- A wider search found 159 results with a claimed correction, not 80.
- The library marks its correction in the tag comment for 125 statements and leaves about 15
  unmarked.
- Both models attacked 66 of the claims. 46 turned out to be real claims; 38 survived both
  models; 2 failed under both; 6 are open.
- With the earlier fourteen: 60 claims examined, 52 standing, 2 failing, 6 open. Three of the
  52 have had a full line-by-line review (0DHL, 0B9A, 0EFI).

## 2. Where the whole effort stands

- The library's claims about the textbook mostly hold up. That is evidence for Axiom's work,
  from two readers with no stake in it.
- We have found no wrong theorem in the library. What we have found there: unmarked or
  misplaced tags (about 20), two result statements restricted by the size of its universe
  (0827, 086V), and now two entries in its errata that do not hold (0DMY, 08K6).
- None of it is compiled in Lean by us, and no mathematician has read any of it.

## 3. Judgement calls for you

Each is framed as the claim, the two readings, and what follows from each.

**A. 0DMY: is this worth telling Axiom?**
The textbook says "if `X` is geometrically reduced and connected, then `A = k`". The library
reads this as "geometrically reduced, and also connected", shows that version false, and logs
a textbook error. Both models and I read it as "geometrically reduced and geometrically
connected", which is true and is what the library proves.
- If you agree with us: the library's theorem is fine and its errata list has one spurious
  entry. Worth one line to Axiom.
- If you think the sentence is honestly ambiguous: then it is a wording suggestion for the
  textbook, not an error, and still not an erratum.

**B. 08K6 and the size question (with 0827, 086V, 084Y, 0GVN).**
The library works inside a universe of fixed size. Some results are then only true for objects
below that size. For 09TU its documentation says so and says the textbook is fine. For 08K6 it
calls the same thing a textbook error.
- One reading: this is a modelling choice and only the labelling is inconsistent. Then we ask
  Axiom to mark every size-restricted statement and not call any of them a textbook error.
- Other reading: a statement that is only proved below a size bound does not formalize the
  textbook result, and the tag should say "partial". This is the stricter view, and Astra's.
- I lean to the first, said firmly. You may see it differently.

**C. 0DZ2: the one real disagreement. (Settled after this packet was written; no decision
needed. The claim stands: see `frontier/REVIEW-0DZ2.md`. The totals are now 53 standing, 2
failing, 5 open. The text below is as first written.)**
The two models disagree on the mathematics. I checked the textbook's proof and it supports the
library's reading of the statement, so Astra's objection falls. The claim then rests on a
counterexample one model built and nobody verified.
- Options: a full review like 0DHL; or use this as the first job for the Google model, as a
  third reader who has seen neither answer.

**D. Who tells the Stacks Project?**
The errors are Axiom's finds. The public tag pages show no comments and the text is unchanged.
- Ask Axiom first whether they have reported them (the draft does this by asking for the
  errata file). This is what I would do.
- Or report a few ourselves, crediting Axiom. Faster, but it steps on their work.

**E. The 76 newly found claims.**
The same two-model pass would take another ten model calls or so. It is the cheapest way to
look for more entries like 0DMY and 08K6.

**F. Is the message to Axiom ready?**
`frontier/UPSTREAM-ISSUE-DRAFT.md` is the draft. It has an addendum from last night that is
not yet folded into the text. You have not read any of the mathematics yourself; the three
full reviews (`frontier/REVIEW-0DHL.md`, `REVIEW-0B9A.md`, `REVIEW-0EFI.md`) are the place to
start if you want to.

## 4. What I would do next, in order

1. You read the draft and decide A, B and D.
2. A third reader on 0DZ2 (C), since you now have one.
3. The pass on the 76 (E).
4. Then send.
