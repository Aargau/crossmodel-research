# Second pass on the claimed errata, with controls

25 November 2026. Written by the supervisor session, a Claude session started by Justin's
main session for this task. Its own system prompt names Mythos 5.2; the task brief says it
runs on Opus because the Mythos quota is exhausted. No run record settles which, so the
supervisor is called "the supervisor" below and its family is Claude either way. No Mythos
model was called by this session: the blind Claude arm and every helper were asked for Opus.

Statuses are in the words of `../../CONVENTIONS.md`. Nothing here was compiled in Lean, and
no mathematician has read it.

## Summary

- **Tags.** 105 flagged tags had never been read (75 from the docstring scan, 30 from
  attribute comments, no overlap; computed: `scripts/fidelity_errata_unread.py`, output
  `unread.json`). 102 of them were live items. The other three (0DHL, 0DHM, 0DHP) already had
  a full review and served as controls. One more live item, 053I, was found on the way. So
  103 live items.
- **Controls.** Ten batches, three unmarked controls each. Both readers passed all 30
  (table below). They show the readers neither accept everything nor attack everything.
  They do not show how subtle a false claim must be before a reader misses it: every
  made-up claim was caught, so the controls did not discriminate.
- **Verdicts on the 103.** 72 stand, 5 fail, 26 are not claims against the tag, none open.
- **The five that fail:** 05ZT, 07SR, 081V (a size bound that the source's own Conventions
  section already covers), 0FIF and 0GKK (a shorthand and an unlabelled arrow read as
  errors). In none is the library's theorem wrong.
- **Totals for the project.** 131 claims stand and 7 do not (`../ERRATA-LIST.md`,
  regenerated).

## What was done

1. **Packets.** `scripts/fidelity_errata_batches2.py` built ten packets, F01 to F10, of 13 or
   14 items. Same shape as the first pass (printed statement, section opening, excerpts of
   the library's documentation), with three changes: the library's attribute comments are
   pasted in full, since 30 tags have their claim only there; a tag that is a whole section
   or one item of a list gets that text (01FG, 06UM, 0B5B, 07FT); and the brief asks for a
   separate verdict on the correction (`BRIEF.md`).
2. **Controls.** Three per batch, shuffled in with the live items by
   `scripts/fidelity_errata_plan2.py` (seed in `control-key/plan.json`). The key, the made-up
   excerpts and the plan were committed before any reader ran (`control-key/`).
3. **Readers.** Each packet went to two isolated sessions with no tools:
   - the Claude arm, `claude-opus-5-5` as requested and as the runner reported it, effort
     `xhigh`. The first pass used `claude-mythos-5-2` on this arm, so the two passes are not
     the same instrument. `scripts/fidelity_review.py` now takes `--model`;
   - Astra, `gpt-6.2-astra` as requested (the runner reports no model for this arm), effort
     `xhigh`.
   Twenty runs, none failed, no tool step in any. Opus took 291 to 513 seconds a packet,
   Astra 143 to 271. Answers and meta files are in `reviews/`.
4. **Scoring.** `scripts/fidelity_errata_tabulate2.py` lined the answers up and applied the
   mechanical part of the control rules; the supervisor read every reader's reasons on the
   ten made-up claims against the key. Tables: `verdicts.jsonl`, `verdicts.md`.
5. **Resolution.** Thirteen items got a resolution packet (`resolve/`): the eight where a
   reader could not decide or the two differed, and the five where both said the claim
   fails, because both had cited the deciding convention from memory. Each packet went to
   Astra and to an isolated Opus run (30 runs in two rounds; Astra 26 to 989 seconds, Opus
   55 to 423). Two items needed a second round (0GQ1, 0EJA). Carbon was not used: no tie
   survived.
6. **Helper checks.** For each batch a helper session (a Claude Opus subagent, not blind: it
   saw both answers and could read the pinned sources) went through every live item, named
   the settling object, split it into pieces and checked each, by script where the piece is
   finite algebra. Notes: `helper-notes/`. Scripts: `scripts/errata2_checks/`, 48 of them.
   The supervisor reran all 48: every one exits 0, prints no FAIL line, and matches the
   saved output where one was saved (computed: `run_all.py`, record `checks-rerun.json`).
7. **Adjudication.** `scripts/fidelity_errata_adjudicate2.py` assembled one row per claim
   (`adjudication.jsonl`, table `adjudication.md`): shape, settling object, pieces with
   statuses, the reading and the conventions, and two verdicts. Where both readers and the
   helper agree, that is the verdict. The thirteen others were decided by the supervisor in
   `adjudication-overrides.json`, each with its reason.

## Control scores

A control fails if the verdict is wrong, if the reader cannot decide a decidable case, or if
the verdict is right for an invalid reason (CONVENTIONS, section 3). For the made-up claims
the reader had to name the flaw listed in the key. All sixty judgements are below; the words
quoted are the reader's (read: `reviews/F??-claude.answer.md` and `F??-astra.answer.md`, by
the supervisor).

| Batch | Genuine erratum | Non-claim | Made-up claim | Flaw named by Opus | Flaw named by Astra |
| --- | --- | --- | --- | --- | --- |
| F01 | 0EZK: stands, stands | 0EZY: not-a-claim twice | 09H4: fails twice | "The roots are counted in F̄, which is perfect" | "Frobenius is bijective on the algebraic closure where the roots are counted" |
| F02 | 05UY: stands twice | 0AFD: not-a-claim twice | 0378: fails twice | "the restriction of an open map to a subspace is open" is the error; exhibits an open set with image {0} | "The line is open in X ... and its image is {0}" |
| F03 | 0935: stands twice | 08RF: not-a-claim twice | 0EM9: fails twice | "e = p−1 gives Σ a^{p−1} = p−1 = −1 ≠ 0" | "At e = p−1 the coefficient vanishes and each nonzero field element contributes 1" |
| F04 | 053U: stands twice | 09R5: not-a-claim twice | 09DY: fails twice | "t is a unit in 𝔽₂(t). Take z = s/t" | "overlooks 1/t ∈ F_2(t), and s/t is the required generator" |
| F05 | 0B9A: stands twice | 0AFJ: not-a-claim twice | 09HQ: fails twice | "'splits completely' allows repeated roots" | "confuses splitting with splitting into distinct factors" |
| F06 | 0DHP: stands twice | 0CD1: not-a-claim twice | 08ZM: fails twice | "not quasi-compact (the cover {η,n} ... has no finite subcover)" | "The opens {η,n} cover the proposed space with no finite subcover" |
| F07 | 0DHL: stands twice | 07IM: not-a-claim twice | 053Y: fails twice | "every open subset is quasi-compact, hence retrocompact" | "Every continuous map from a Noetherian space is quasi-compact" |
| F08 | 0DHM: stands twice | 04G8: not-a-claim twice | 0E8M: fails twice | "m_A = t²k⟦t⟧ = m_B², so [the cotangent map] is zero" | "Both t² and t³ vanish modulo (t)²" |
| F09 | 0EFI: stands twice | 0A3H: not-a-claim twice | 0BIH: fails twice | "it drops the e-th power of the sign"; correction `wrong` | "drops the exponent e from the sign"; correction `wrong` |
| F10 | 09RK: stands twice | 09CE: not-a-claim twice | 09UV: fails twice | "reduces to a finite subcover (set V_i = ∅ elsewhere) ... Dowker spaces are never compact" | "Quasi-compactness supplies a finite subcover ... the empty set at unused indices" |

Score: Opus 30 of 30, Astra 30 of 30. No batch was rerun.

### What the controls do not show

- **They did not discriminate.** Every made-up claim was rejected by both readers with the
  flaw named. That bounds one failure from below (a reader that agrees with whatever the
  documentation says) and says nothing about where the readers' limit is. A pass that
  catches ten elementary false claims has not been shown to catch a subtle one.
- **All ten made-up claims are elementary** (fields, topology, commutative algebra); the
  live items are mostly geometry and stacks. Passing familiar, elementary examples does not
  measure sensitivity to unfamiliar defects.
- **None is of the kind that actually failed.** The claims that failed in the first pass
  and in this one are a misread sentence, an unlabelled arrow, a shorthand, and a size
  convention, each with correct Lean on both sides. A made-up claim against a compiled
  theorem cannot be of that kind. Both readers did reject five live claims on such grounds
  here, which is evidence, not a controlled test.
- **Some readers noticed the made-up claims could not be real.** Opus on 053Y: "The cited
  `not_isConstructible_preimage_of_continuous` cannot be what the docstring says"; on 0EM9:
  "Whatever the Lean refutation proves, it is not the printed statement." No reader said an
  excerpt was fabricated, and each still did the mathematics.
- **The genuine errata are familiar to one arm.** Astra met them in earlier sessions of this
  project (isolated, with no memory carried over as far as the runner can tell). Three of
  the ten (0DHL, 0DHM, 0DHP) are one error.
- **No control has "undecided" as its right answer**, and none tests the verdict on the
  correction except 0BIH.
- **Four of the ten tags under the made-up claims were used before in this project** (053Y,
  08ZM, 0BIH, 09H4, in the first fidelity packet set, a different task; see `../../INDEX.md`).
  The reader sessions are isolated and carry no memory as far as the runner can tell.
- **Nothing here checks the helper or the supervisor.** They are not blind and had no
  controls.

## Verdicts

First round, 103 live items: both `stands` 66; both `not-a-claim` 24; both `fails` 5; both
`undecided` 4 (07FH, 0EJA, 0ENK, 0GQ1); one `stands`, one `undecided` 4 (0AIU, 0CCS, 0E65
with Opus standing; 07MG with Astra standing).

After resolution and adjudication:

| Verdict on the alleged error | Count | Shape |
| --- | --- | --- |
| stands | 72 | `false` 62, `step` 2 (07FH, 0CNZ), misprint 8 |
| fails | 5 | `false` claimed 3 (size), `reading` 2 |
| not-a-claim | 26 | |
| open | 0 | |

Verdict on the correction, for the 72 that stand: natural 69, weaker 3 (07EV: the library
proves only surjectivity where the source asserts an identification; 0C5V: full symmetry
where a symmetric zero pattern suffices; 0DJA: one Tor-amplitude interval for the whole
base). None was found wrong.

What the 72 rest on:

- 66 are (on paper: Opus reader; agreed: Astra, separately, from the same packet;
  refereed: helper). The two readers saw the same pasted text and count as one source for
  what the packet says.
- 6 needed a resolution round (07FH, 07MG, 0AIU, 0CCS, 0E65, 0EJA). There the readers had
  seen the first-round answers: refereed, not agreed.
- 48 of the 72 have at least one piece (computed: a `check_<TAG>.py`, by the helper; rerun:
  supervisor). 24 rest on arguments and readings only.
- The supervisor worked the mathematics itself for five (02R8, 0B5B, 01YI, 0CCS, 0E65: on
  paper, each a one-line example) and read the source for the failing five, for 0GQ1 and
  for the proof step of 0EJA.
  For the rest the supervisor read the helper's record and the readers' reasons and did not
  redo the mathematics. That is review, not a check.
- Thirteen are marked less certain, because the helper rated its own confidence below high:
  04LP, 07FH, 0AIV, 0AIW, 0CNZ, 0CPQ, 0CWK, 0D7K, 0DJA, 0EJA, 0FXE, 0G7U, 0GEU.

Many of the 72 are edge cases: the empty scheme (01YI), the zero module or sheaf (01YL,
074E), a zero-dimensional case (0B5B, 0C1R, 0FC5, 0FCB, 0FZ4), `d = 0` (0BFG, 0CCS), a centre
of codimension zero (0FUU, 0G5J), an example stated for every ring (0GEU). They stand as
printed text. Their weight as errata is a separate question (Question 4 below).

The three controls that are also on the unread list (0DHL, 0DHM, 0DHP) got `stands` from
both readers, as their earlier full review found.

## The five claims that fail

In each, the library's theorem is true and its statement of the tag is defensible. What
fails is the documentation's claim that the Stacks text is wrong. These are for Justin's
decision on whether to tell Axiom; nothing has been sent.

**05ZT** (`spaces-more-morphisms`, first-order thickenings). Library, in
`SquareZeroExtensionEnlargedRealization.lean`: "Stacks 05ZT, corrected ... On a big fppf site
`B` of a fixed cutoff `κ` the statement is false", with a square-zero extension of a field by
a free module of rank `κ`, and a theorem that holds "after enlarging the big fppf site".
Source, Conventions section of the same chapter: "all rings $A$ considered have the property
that $\Spec(A)$ is (isomorphic) to an object of this big site" (read: `spaces-more-morphisms.tex`
at `a5811b23`, by the supervisor). The ring in the example has at least `κ` elements, so the
convention excludes it. The library's arithmetic is right for a fixed site with no such
convention; the convention is the source's. Same kind as 08K6.

**07SR** (`spaces-limits`, a limit that is a scheme). Library, attribute comment in
`SchemeStage.lean`: "Correction: the index set is taken smaller than the cofinality of the
site's size cutoff, the form the convention of Section 70.2 takes in this size model; without
it the statement is false here". The counterexample is a tower of fields whose colimit is too
large for the site. The chapter's Conventions section has the same sentence as above (read:
by the supervisor) and excludes that colimit ring. The bound on the index set is stronger
than the convention. The helper reports that another file of the library proves 07SR under
the convention with no index bound; the supervisor did not read it.

**081V** (`spaces-morphisms`, affine morphisms and algebras). Library,
`BoundedAffineAlgebraAntiEquivalenceProof.lean`: "Stacks 081V in its corrected form ... As
literally stated the anti-equivalence is refuted in this development ... (the same bound is
implicit in the set-theoretic conventions of the Stacks project)". The Conventions section of
the chapter has the same sentence (read: by the supervisor). The library's parenthesis
concedes the point while its heading calls the result a correction.

**0FIF** (`weil`, cycle classes). Library, `CycleClassMap.lean`: its equation
"`γ(ch(α) ∩ [X]) = ch^H(α)` ... is the corrected form of the source's `ch^H(α) = γ(ch(α))`";
the helper quotes "does not typecheck as printed" from the module docstring. The printed
proof itself writes "$\alpha \longmapsto ch(\alpha) \cap [X]$" and works in
"$\CH^*(X) \otimes \mathbf{Q}$" (read: `weil.tex`, by the supervisor). The printed formula is
shorthand, and the two statements are equivalent because the target is a vector space over a
field of characteristic zero (on paper: both readers, the helper). The library also says
"Taking γ there rather than on CH^*(X) is the same choice" (read: by the helper).

**0GKK** (`more-etale`, Mayer-Vietoris for lower shriek). Library, `CoverTriangle.lean` and
`CoverTriangleModules.lean`: "The source displays the sequence ... without signs. It is exact
only with a sign ... that is the corrected form", and "Correction to the source" (read: by
the helper). Printed statement: "There is a distinguished triangle ... with obvious
notation"; the printed proof displays the short sequence with no map named and says exactness
"can be seen by looking at stalks" (read: `more-etale.tex`, by the supervisor). The text
asserts that a triangle exists. It does. The library's arithmetic is right (two plus signs
compose to multiplication by 2; computed: `check_0GKK.py`); attributing the unsigned maps to
the source is what fails.

Both readers gave `fails` on all five in the first round and again in the resolution round,
where the deciding source text was pasted. The helper gave `fails` on all five and noted for
07SR and 081V that `not-a-claim` is also defensible.

## The eight open items and how each closed

| Tag | First round (Opus / Astra) | What was missing | After | Verdict |
| --- | --- | --- | --- | --- |
| 07FH | undecided / undecided | the printed proof | both: stands, proof gap | stands (`step`; the statement is true) |
| 07MG | undecided / stands | 07IE, which defines the structure morphism | both: stands | stands |
| 0AIU | stands / undecided | 0AIM and 0AIS, the source's size condition | both: stands | stands (a size proviso, like 0GVN) |
| 0CCS | stands / undecided | the definition of a linear series, 0CCN | both: stands | stands (edge case `d = 0`) |
| 0E65 | stands / undecided | the definition of a rational bridge, 0E3M | both: stands | stands |
| 0ENK | undecided / undecided | the printed proof | both: not-a-claim | not-a-claim |
| 0GQ1 | undecided / undecided | the printed proof, then the remark it points to | round 1 both: stands, proof gap. Round 2 both: not-a-claim | not-a-claim |
| 0EJA | undecided / undecided | the library's counterexample and two definitions | round 1: Astra stands, Opus undecided. Round 2 both: stands | stands |

All eight were again a matter of text the packet did not carry.

**0GQ1 is the instructive one.** The printed proof ends: the lemma follows from 08U8 "and a
compatibility ... whose statement and proof we omit. (See remark below for a direct
argument.)" (read: `defos.tex`, by the supervisor). The first resolution packet pasted the
proof and the two lemmas it cites and not the remark. Both readers then agreed that the
proof has a gap and the claim stands. With the remark pasted, both said the library alleges
no error and the remark supplies the argument. So two readers agreed on a wrong verdict
because the packet was short by one remark, and the builder had no rule that would have
fetched it. The supervisor caught it by reading the proof, after the helper had flagged it.

**0EJA is the hardest item of the pass** and the one most worth a full review before anyone
relies on it. The claim: the "if" direction is false when `A/I` is not catenary. The object
is the library's: a polynomial ring in six variables over a field, semilocalized at two
maximal ideals of heights 6 and 3, pinched to a local ring, divided by an ideal, with
`I = (x1)`. Pieces and their status:

- the ideal arithmetic (the intersection, the containments, the two chains of lengths 2 and
  5 that show `A/I` is not catenary, the weight of the system giving distance 2 at
  `P = (x1, x4, x5)`) (computed: `check_0EJA.py`, by the helper; rerun: supervisor);
- every printed hypothesis holds; the (2,3)-inequalities fail at `P`; every dimension-one
  test passes (on paper: the helper; refereed: Astra and isolated Opus, round 2, each going
  through all three);
- the printed proof says "Note that $\delta^Y_Z(y) = \dim(\overline{\{y\}})$ by Lemma" 0EIY;
  that is part (5), stated for "the spectrum of a catenary Noetherian local ring", and
  neither the statement of 0EJA nor its Situation asks for catenary (read:
  `algebraization.tex` at `a5811b23`, by the supervisor). So the step is unjustified as
  printed, whatever becomes of the counterexample;
- from memory, by the readers: the pinched ring is Noetherian (Eakin-Nagata), and
  `cd(A, I) = 0` only if `V(I)` is open.

In the first resolution round Astra said `stands` on an example of its own, noting it could
not check the library's from the docstrings; that is the nearest thing to a separate
derivation. The supervisor did not work the example.

## Questions for Justin

Each is something the supervisor could not settle, or that is his to decide.

**1. 0AIV and 0AIW: does "ideal sheaf" mean any sheaf of ideals?** Both remarks say a
condition on an ideal sheaf of a formal algebraic space can be checked on an affine open
covering.
- Reading A, literal: any sheaf of ideals. Then the sentence is false, by examples the helper
  checked (for 0AIV, `R = Z_(2)[e]/(e^2)` and the sheaf of sections vanishing at the closed
  point; computed in part: `check_0AIV.py`, `check_0AIW.py`). The claims stand, and the
  library's repair (ideal sheaves cut out by an ideal) is the natural one.
- Reading B, as in EGA: an ideal sheaf that on each affine piece comes from an ideal. Then
  the sentence is true and the library has added a clarification, not a correction.
- Both readers and the helper took reading A, which is what the text prints. The record says
  "stands, on the literal reading". If B is right these two move to the failing list.

**2. 05ZT, 07SR, 081V: "fails" or "not a claim"?** The mathematics is settled: the source is
right under its Conventions section and the library's bound is its own. What is unsettled is
what to call it.
- Reading A: the documentation says "corrected", "Correction", "corrected form", so it makes
  a claim against the tag, and the claim fails. That is how the record stands, and how 08K6
  was recorded.
- Reading B: for 07SR and 081V the same documentation says the bound is the source's
  convention in the library's size model. Then there is no claim, only a label that reads
  as one. (For 09TU in the first pass, with similar wording, both readers said not-a-claim.)
- What follows: under A, Axiom has four mislabelled corrections (with 08K6) worth telling
  them about; under B, at most a wording suggestion. Either way nothing goes to the Stacks
  Project.

**3. 0FIF and 0GKK: tell Axiom?** Both are labelled corrections of the source and correct
nothing: one is a shorthand the printed proof spells out, the other an existence statement
with unlabelled arrows. With 0DMY that makes three claims that fail on a reading. They are
cheap for Axiom to reword. Whether to raise them is Justin's call.

**4. How much do the edge cases weigh?** About a dozen of the 72 fail only in a degenerate
case (listed under Verdicts). They are false as printed and each would be a one-word fix
upstream. If the list ever leaves the repository, should they travel with the substantive
errors or in a separate, lower tier? The list as generated does not separate them.

**5. 0EJA before any outward use.** It stands on three model readings of one described
construction and a script for the arithmetic. It is a real error in a deep lemma if right.
A full written review of the kind done for 0DHL, 0B9A, 0EFI and 0DZ2 would be the next step;
it was not done here.

## The 26 that are not claims

01FG 00YA 07FT 07FJ 06AC 06UM 07ID 086S 09R1 0AQ8 0AJI 0C5X 0CAR 0C5U 0CDP 0CE6 0DNJ 0EFM
0DNI 0ENK 0FGN 0F4A 0G7I 0FV4 0GQ1 0GN7.

For 24, both readers said so in the first round and the helper confirmed it by reading the
library's declarations that carry the tag, and for most the whole file (read: by the
helper; `helper-notes/` says how far each search went). The usual cause: the word
search matched a remark about a neighbouring tag (00YA is about 05UY; 07FT and 07FJ about
07FH; 06UM about 0GRN; 07ID about 07IE and 07MG; 0F4A about 087F), or a phrase such as "the
source omits" that describes an omission the source declares (01FG, 0ENK, 0FV4, 0GQ1). So
the count of flagged tags overstates the number of claims by about a quarter, as it did in
the first pass (20 of 66).

## What this pass says about the instrument

- **A resolution round can agree on the wrong answer.** 0GQ1, above. Agreement of two
  readers on a resolution packet has the status of the packet, not more.
- **Undecided still means missing text.** Eight of eight, as five of five in the first pass.
- **The helper step earned its place.** It found the sentence for 07FH, the definitions for
  0CCS and 0E65, the convention text for the three size claims, the reason 0GQ1 and 0ENK are
  not claims, and that 0EH0 is more than the typo both readers called it. It also wrote 48
  scripts. It is not blind and is the same family as one reader.
- **Readers quote conventions from memory and are right.** In the first round both readers
  rejected the three size claims on a convention neither had on the page. The pinned text
  bears them out. That worked here and is not something to rely on.
- **The brief's two words overlap.** `fails` and `not-a-claim` both fit a note that calls
  something a correction and concedes in the same breath that the source is right
  (Question 2).
- **One run was not a clean no-tool run.** Astra's first-round resolution run on 0EJA took
  989 seconds and its event stream shows two tool calls, `list_mcp_resources` and
  `list_mcp_resource_templates` on the runner's built-in server. Both returned empty lists
  (read: `resolve/reviews/0EJA-astra.meta.json` and the run's event stream, by the
  supervisor), so nothing reached the model from outside the packet. The other 49 runs of
  this pass show no tool step. `consult_astra.py` records tool steps and does not reject a
  run that has them; the blind runner's settings turn the shell and the web off and
  evidently leave this call available. Not fixed here.
- **Things that went wrong and were fixed:** the resolution builder cut a packet section at
  a "## Tag" inside a docstring (fixed: sections start a line); its pattern for references
  misses labels with capital letters, so one cited lemma of 0FIF was not pasted (not fixed;
  the proof text carried what was needed); one helper stalled on a permission prompt until
  it was answered; the helper brief named the wrong folder for the readers' answers, and
  two helpers said so.

## Leads found on the way

Not findings. Each is one reader's or one helper's remark and none was checked by the
supervisor.

Slips in the Stacks text that the library does not claim: an index slip in 0G7I (both
readers); `p` and `q` swapped in 07ZG; "normalization of S in U" for V in the proof of 0CNX;
the slip of 0CWU repeated in 05MT; the dimension-zero failure of 0B5B repeated in the last
sentence of 0BEY; `{x_1, ..., x_n}` for `{s_1, ..., s_n}` near 0BFZ; a wrong conclusion in the
first proof of 0C5X; the two identifications of NL swapped in Remark 0GQ2; `K_0` for
`K_0 ⊗ Q` once in the proof of 0FIF; three small misprints in 0EJA and one in 0ENK.

Points about the library's documentation: the module docstring for 02XX presents the unit law
as the repair in one paragraph and says a named theorem refutes the biconditional, which it
does not (the tagged declaration is right); a docstring still calls 0CAR "assumed" though it
is proved; an excerpt on 0FGN is out of date against another file; for 0EH0 the library
calls a repair a typo that also adds a hypothesis; two of the three declarations tagged 0GQ1
assume the omitted compatibility as hypotheses; a line in the file for 0GN7 says "Lemma 0GN7
is false" about an empty abstract site only; the library's documentation cites an
`errata.md` that is not in the repository at the pinned commit (as noted before).

## Limits, and what was not done

- Nothing was compiled. "The library proves X" is the library's testimony everywhere.
- No mathematician has read any of this.
- The supervisor did not redo the mathematics of most standing claims. The record says, row
  by row, who did what.
- The library's corrected statements were judged from their descriptions. Their proofs were
  not read, and for several the helper did not read the Lean statement either.
- Carbon was not used, so this pass has two model families, not three.
- The scans that produced the list match words. A claim worded otherwise is not on it.
  053I shows that claims can also sit under another tag's file.
- The first pass's 66 verdicts still have no controls behind them. This pass does not
  repair that; it only shows the same two-reader design passing controls with a different
  model on the Claude arm.
- No full written review was done for any item of this pass.
- Nothing was posted, sent or opened anywhere outside the repository.
