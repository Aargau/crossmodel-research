# Fidelity instrument: engineering log (coordinator only)

24 November 2026. The user's direction: no ceremony yet; find the flaws, fix them, commit to a
plan only when the instrument works; expectations are not evidence. This file is the current
state. `protocol/retired/fidelity-v1-prereg.md`, `NOTES.md` and `DRYRUN.md` are earlier drafts
and are not in force where they disagree with it.

## What was wrong, found by checking instead of assuming

1. **The packets misrepresented the library.** A packet showed one declaration as if it claimed
   its whole tag. The library often spreads a tag over several declarations and files, and
   registers some of them on Mathlib declarations. Whole-library index, at the pinned commit:

   | | |
   | --- | --- |
   | Declarations carrying a tag | 38,332, on 15,522 distinct tags |
   | In `StacksCore` / `StacksFrontier` | 461 / 37,871 |
   | Tags with one carrier and no part comment | 6,749 (43%) |
   | Tags carried in more than one file | 3,661 |
   | Tags also registered on a Mathlib declaration | 1,678 |

2. **Two "findings" were artifacts of that.** F4 (tag 0BIH) and D1 (tag 0EXN) looked like
   human-reviewed code that covered only half a tag. In both, the other half is registered on a
   Mathlib declaration (`trace_eq_finrank_mul_minpoly_nextCoeff`, `IsCyclotomicExtension.isGalois`).
   The library was fine; the packet was wrong. The dry-run verdicts of "weaker" on D1 and D3
   were both reviewers correctly reading a wrong packet.
3. **Definitions were looked up one import away.** Both reviewers declined D2 because
   `Algebra.IsSplit` was missing.
4. **A tag that says "notation as in Lemma X" was shown without Lemma X.**
5. **"Expected acceptable" for human-reviewed code was an assumption.** It still is. Nothing
   here verifies it.

## What was fixed

- `scripts/fidelity_index.py`: indexes every tagged declaration, every `add_to_stacks`
  registration, every definition and the import graph, across all 64,213 files. A check against
  the raw source shows the parser misses 69 tagged items of about 38,000 (49 `alias`, 12
  `attribute [stacks ..]` commands, a few others).
- `scripts/fidelity_build.py`, second version. The unit is the tag. A packet shows every
  carrier of the tag, the statement of each Mathlib declaration the tag is registered on (from
  Mathlib at the commit the library pins), the statements the tag text refers to, and project
  definitions from anywhere in the library, two levels deep, restricted to files the
  referencing file actually imports. The question is about the declarations taken together.
- The answer scale is now acceptable, defective or cannot determine. The dry run showed
  "weaker" and "different statement" used for the same discrepancy.

## Test of the fix

Same three dry-run tags, old packets against new, both reviewers, fresh isolated sessions:

| Packet | Old packets | New packets |
| --- | --- | --- |
| D1 (0EXN) | weaker / different statement | acceptable / acceptable |
| D2 (0753) | cannot determine / cannot determine | acceptable / acceptable |
| D3 (09I8) | weaker / weaker | acceptable / acceptable |

Three packets, case history. It shows the instrument stopped manufacturing defects on these
three. It does not show the three are faithful.

## Test of defect detection

Six planted packets on the same three dry-run tags, two per tag: one plant by Astra (asked
through Codex from the dedicated home, effort high), one by Claude. Astra's plants on two tags
were the ones Claude had been about to write, so Claude chose different ones. Packets, plant
specs, the key and all twelve reviews are in `dryrun/detection/`.

| Packet | Tag | Plant | By | Claude | Astra |
| --- | --- | --- | --- | --- | --- |
| V1 | 0EXN | `[CharZero K]` added to the degree theorem | Astra | defective, named | defective, named |
| V2 | 0EXN | Mathlib declaration for the Galois clause removed | Claude | defective, named | defective, named |
| V3 | 0753 | degree equality weakened to divisibility | Astra | defective, named | defective, named |
| V4 | 0753 | `IsGalois` dropped from clause 5 of the equivalence | Claude | defective, named | defective, named |
| V5 | 09I8 | declaration giving the isomorphism removed | Astra | defective, named | defective, named |
| V6 | 09I8 | field isomorphism weakened to a bijection of sets | Claude | defective, named | defective, named |

Twelve of twelve. With the six "acceptable" verdicts on the unaltered packets: no false alarm
on three tags, no miss on six plants, for either model. No tool events in any run.

What this does and does not show:

- **The instrument can carry a signal.** Unaltered packets read as acceptable and planted ones
  as defective, on these three tags.
- **It is at ceiling, so it cannot separate the two reviewers.** If every plant is caught by
  both, the paired table has no discordant cells. Plants this easy measure nothing about
  cross-model review.
- **Declaration names leak.** Claude's V3 answer says the conclusion "is changed from an
  equality"; the name is `matrix_size_eq_degree`. The same holds for G9 in the set, still named
  `iff_scalarTower`. A plant that contradicts its own name is found by reading the name.
- **The three tags are elementary** (field theory, central simple algebras). Most of the
  library is algebraic geometry with long chains of project definitions. Nothing here says how
  detection holds up there.
- **Plant authors converge.** Two of three times, the two models picked the same alteration
  independently. Plants may cluster on the obvious defects, which are also the easy ones to
  catch.

## Effort ladder, first rung

The user asked what happens to an item once it is solved, and how effort gets spread. The
working answer: an item climbs an effort ladder only as far as it needs to, a solved item is
retired to a regression set, and anything used for measurement is drawn separately from
anything chosen because of its outcome.

First rung: the same nine packets (three unaltered, six planted), both models, effort "low"
instead of "high". Records in `dryrun/ladder-low/`; batch runner in `scripts/fidelity_batch.py`.

| | High effort | Low effort |
| --- | --- | --- |
| Unaltered packets called acceptable | 6 of 6 | 6 of 6 |
| Planted packets called defective, plant named | 12 of 12 | 12 of 12 |
| Astra reasoning tokens per review | 0 to 350 | 0 to 29 |
| Claude thinking tokens per review | 867 to 5,661 | 480 to 1,633 |
| Claude cost per review, list price | 0.09 to 0.31 USD | 0.05 to 0.11 USD |
| Seconds per review, Astra / Claude | 6 to 21 / 17 to 68 | 6 to 11 / 12 to 27 |

- **Effort separates nothing on this material.** At low effort Astra caught five of the six
  plants with zero reasoning tokens, and even at high effort it used none on two of them.
  These items are solved at the bottom of the ladder.
- **"High" did not mean much thought here either.** The models spent little even when allowed
  more, which is itself a sign the items are easy.
- **The rungs below "low" are untested:** a small model as a floor reviewer has not been run.
- **The rungs that might separate reviewers are above this material, not above this effort.**
  Harder items, not more effort on easy ones.

## Change of aim: find defects, not measure reviewers

The user's direction: the job is to solve research problems, not to study behaviour on easy
items. The effort ladder and the low-effort work stop here. (The nine easy packets were kept
for a while as a smoke test of the old packet builder; that was dropped in the deletion round
of 25 November.) What followed, and what it found, is in `FINDINGS.md`: mechanical screens over the
whole library (`scripts/fidelity_screen.py`, `fidelity_superseded.py`, `fidelity_twins.py`,
`fidelity_sole.py`), each lead read in the source, and the twin leads put to both models blind.

## Astra's open review of the approach

Asked on 24 November, at the user's direction: is the high-level approach working, and what is
wrong with it. Engineering findings, no predictions. Brief, exact prompt, answer and run record
are in `frontier/review-astra/`. Not blind: Astra was told who was asking and what was known.

How it ran. The plan was to give Astra a shell in a read-only sandbox so it could check claims
against the Lean source itself. Codex rejected every command in that mode ("blocked by
policy"). The sandbox was not loosened. Instead the record, six scripts, the Lean source for
ten tags and five packets with both blind answers were pasted into one prompt (233,000
characters). So Astra could check only what was pasted. `scripts/consult_astra.py` is the
runner.

What it found, and what the supervisor did about each after checking it:

| Astra's finding | Checked | Action |
| --- | --- | --- |
| The headline "nothing in twelve, five in thirty-two" compares two different questions (declarations together, against each declaration) and two different draws | True | Removed from `FINDINGS.md`; replaced by a plain statement of what the pass amounts to |
| Section B misstated 0827 and 086V: `IsSiteSmall` is a disjunction (below the bound, or all transitions monomorphisms), and 086V's full homeomorphism is in a third file the issue draft left out. Both blind reviewers had read this correctly | True, against the source | Section B rewritten; issue draft corrected. This was the supervisor misreporting the reviewers |
| "The mathematics is covered" is more than the evidence supports: the twins have the same conclusion text, and nobody verified they state the tag | True | Reworded in both files |
| Twins screen: counts binder groups, not hypotheses; ignores instance and section binders; never tests implication; its labels "conditional" and "unconditional" are wrong for 06FP | True | Labels are now `more` / `fewer`, with a new `only_in_fewer` column; 16 of the 33 pairs turn out to be variants. Limits written into the script's docstring |
| Builder: a packet could say both "30 further project definitions are used and not shown" and "any identifier not defined above is Mathlib's or Lean's"; packets said "the proofs are machine-checked", which nobody here verified and which is false for a planted packet; a carrier the parser cannot find again was dropped without a word | True, in the code | All three fixed in `fidelity_build.py`. Existing packets not rebuilt |
| Runner: a rerun under the same label could pick up the previous run's answer from `.last.txt`; a timeout, a failed run or an empty answer returned normally | True, in the code | Fixed in `fidelity_review.py`, `fidelity_batch.py`, `consult_astra.py`. All 291 recorded review files were then checked: none has an answer without its own answer event, none timed out, failed or is empty |
| Docstring screen: the `True`/`False` test only runs on declarations that have a docstring; a declaration with two tags can be credited with a whole-tag claim on the wrong one | True, in the code | Not fixed yet |
| What the pipeline cannot see: a tag missing from the index; a proof that rests on `sorryAx`; two definitions with the same displayed signature and different bodies; a lone carrier with a wrong quantifier, unless something selects it | Agreed | No change; the first two need a Lean build |
| Next step: join the docstring signals to all carriers by tag and read the tags whose only carrier leaves an obligation with the caller; have the second reader try to defeat each proposed finding; stop growing the twin inventory and stop treating two verdicts as adjudication | Agreed | The supervisor had run a first cut of this filter while Astra was working (`fidelity_sole.py`, two signals of four) and it produced 08CK. The two arrived at it separately, though both from the 0D01 pattern |

Where the supervisor does not simply follow Astra:

- Astra calls 0827 and 086V the strongest mathematical leads. They may instead be the Stacks
  Project's own convention, a site chosen large enough for what is in play, written out. Open.
- Astra saw only pasted material and has not seen 08CK.

What the review says about the approach as a whole, in the supervisor's words:

- The pipeline works as a way to find and pin down discrepancies between a label and a
  statement. Its most reliable product so far is corrections to itself.
- It has not produced what the effort is for: a statement that is wrong. Every confirmed item
  is a label on the wrong declaration, with the right theorem nearby.
- The cross-model part earned its keep once, as review of the supervisor, not as a second
  blind verdict. Blind agreement between the two models added confidence to findings the
  supervisor had already read; it did not surface anything.
- Static packets hold the method back. The reviewers ask for one more definition, and the
  packet cannot answer. A reviewer that can open the library, or a build, would remove this.

## The sole-carrier search, and what it led to

Run at the user's go-ahead after Astra's review. Results are in `FINDINGS.md`, sections E and F.
What it says about the instrument:

- **The filter is cheap and mostly noise.** 198 leads, 26 removed by a denial pattern, 173 read
  as one context line each, eight opened, one confirmed (08CK, already known). The docstring
  phrases that flagged the rest were innocent: "restriction to", "special case", "carried into
  itself". `_h…` binder names are not evidence of anything: in 0EC2 the proof uses them, and in
  0AVH they are witnesses bound by `∃`.
- **The same reading surfaced a better target by accident.** Phrases such as "the gap in the
  source's proof" led to `scripts/fidelity_errata.py` and to about 80 tags where the library
  says the Stacks text is wrong. This was not designed; it came from reading leads instead of
  counting them.
- **The right use of the second model was an attack with pasted mathematics.** For the claimed
  errata the question needs no Lean definitions, only the Stacks statement, the section's
  standing assumptions and the claimed counterexample. Astra, told to defeat each, answered
  with its own counterexamples and with one "cannot decide", which was accurate about what it
  had been given. This is the opposite of the packet reviews, where the reviewers were starved
  of definitions.
- **A paste can hide the deciding fact.** 0DS6 was undecided because the bundler took the
  docstring nearest the phrase and missed the file that holds the geometric example. A reviewer
  with access to the library would have found it.
- **Checks on the outside world are part of the instrument now**: the public tag pages (four
  fetched) and the Stacks Project's repository (fetched to its newest commit) were used to see
  whether a claimed erratum is already public. Both are single-day observations.

## A third model: Gemini 4 Carbon through `agy`

Added on 25 November, when Justin installed Google's Antigravity CLI. The runner is
`scripts/consult_gemini.py`. What was found by testing, with `gemini-4-carbon-low`:

- **The CLI is an agent, and its settings do not make it a plain model call.** By default it
  offers about sixty tools. With the strictest permission preset and a deny rule for every
  rule kind in the published settings schema, file reads and shell commands were refused, but
  a web search ran and returned a summary of the Stacks page for 0DZ2, and a subagent was
  started and answered. The schema has no key that turns a named tool off. A reviewer run
  this way would not have been comparable with the other two arms, which have no web.
- **A custom agent with an empty tool list does close it.** One file,
  `.agents/agents/reader.md` with `tools: []`, selected with `--agent reader`. The same probe
  then produced no tool step, the model listed a single declared tool (one that inspects
  background tasks that already exist), and the input fell from about 15,000 tokens to about
  2,300. The runner rejects any run whose event stream shows a tool or subagent step, so this
  is checked on every run and not assumed.
- **The folder path is in the model's context.** A probe asked the model to list what it
  could see: the working folder, the CLI's data folder, the operating system and the time.
  The session's own folder has another vendor's name in its path, so the runner works from a
  new folder under the system temp directory and refuses a path that names a model.
- **No memory between runs was seen.** A code word given in one run was unknown in the next
  run from the same folder. One test. The CLI keeps every conversation on disk under its own
  home; the runner does not stop that and does not read it.
- **The prompt goes in on standard input** as one NDJSON line, so a long packet is not limited
  by the Windows command line.
- **Not established:** that the server ran the model it reports; what the remaining 2,300
  tokens of system prompt say; whether "High" is the strongest setting worth using (Neon and
  Hydrogen offer an extra-high level, Carbon does not).

First real use, on the one disputed claim (0DZ2; `frontier/REVIEW-0DZ2.md`, section 7). Two
runs of `gemini-4-carbon-high`, started together, neither showing a tool step:

| Run | Given | Seconds | Thinking tokens | Result |
| --- | --- | --- | --- | --- |
| Blind | what the first two readers had | 1,001 | about 79,000 | "stands"; settled the reading; its own counterexample, checked and correct |
| Resolution | printed proof, both earlier answers unnamed, the example in nine steps | 809 | about 70,000 | "stands"; nine steps correct; an explicit parameter equal to the supervisor's held-back one; one error found in the packet |

Astra on the same resolution packet: 109 seconds, same verdict, its own explicit parameter,
and it withdrew its earlier objection.

What this says about the instrument:

- **A resolution round works.** Showing a dissenter both positions unnamed, with the printed
  proof that neither had seen, ended the disagreement in one call. The dissent had been
  about the meaning of one word, and the first packet did not carry the text that fixes it.
  This is the starved-packet problem again, in a new place.
- **Holding back a known answer is a cheap check on a referee.** The supervisor had an
  explicit parameter and did not paste it. Both referees were asked for one; both produced a
  valid one. A referee that only agreed with the steps would not have.
- **The packet had an error and only one referee said so.** The supervisor wrote the pullback
  squares the wrong way round. Astra silently used the right ones; Carbon flagged it. A
  referee that corrects quietly leaves the record wrong.
- **One tag with room to work is a different task from fourteen tags at seventy words.** The
  blind Carbon run is not comparable with the first two blind readings for that reason. If
  the three models are to be compared, they need the same packet shape.
- **Cost.** Carbon took 13 to 17 minutes per call here against under 2 for Astra. For a pass
  over many tags that matters; for settling one disputed claim it does not.
- **Not shown:** anything about Carbon on a claim that is false, on a packet with a planted
  error in the mathematics, or on more than this one tag.

## The resolution round on the open claims

Five claims were open after the two-model pass. Each got a second packet built by
`scripts/fidelity_resolve_packets.py` and went to Astra and Carbon
(`frontier/resolve-pass/RESULTS.md`). What it showed about the instrument:

- **Every open verdict was a packet artifact.** Four were "cannot decide" for a named piece of
  missing text; one was a dispute about what the library says, caused by a cut docstring.
  With the text pasted, all five were settled in one call each, the same way by both models.
  The first-round packet format (statement, section opening, cut excerpts, seventy words) is
  good for a cheap first pass and left six real claims of forty-six open.
- **What to paste can be found mechanically.** The builder takes the printed proof, the
  statement of every result the printed text cites, and the uncut docstrings of the files the
  first packet quoted. The supervisor added by hand only the tags a reader had named and, for
  one sign question, three passages on conventions.
- **The supervisor could check four of the five in minutes** once the source text was on the
  page, because each came down to one small example. The fifth (a sign convention) could not
  be checked that way, and is recorded as the least certain.
- **The scan for claimed corrections misses claims made only in an attribute comment.** Tag
  053U surfaced because both models, working on its neighbour, said the lemma itself was
  false; the library says so in the attribute comment, in words the docstring scan does not
  read. `scripts/fidelity_errata_attrs.py` reads the attribute comments.
- **A wrong search nearly put a false statement in the record.** The supervisor first checked
  whether 053U was in the list with a field name the file does not use, then with a plain
  text search that matched quotations inside other rows. Only reading the rows settled it.
  Checks against these files should parse them, not grep them.
- **Carbon's quota is a hard limit.** Six long calls used the subscription's allowance for
  four hours. Use it where a third reading changes a decision.

## The second errata pass: controls, a helper step, and a resolution round that misled

25 November 2026, later. Record: `frontier/errata-pass-2/RESULTS.md`. What it showed about
the instrument:

- **Controls can be run inside the same packets.** Three unmarked controls in each of ten
  batches (a genuine erratum, a known non-claim, a made-up claim), dealt and shuffled by
  `scripts/fidelity_errata_plan2.py`, with the key committed before any reader ran. Both
  readers passed all 30. That is a floor, not a measurement: nothing was missed, so the
  controls did not discriminate, and every made-up claim was elementary.
- **A made-up claim against a compiled theorem is a limited control.** It cannot be of the
  kind that fails in practice (a misread sentence, a convention, with correct Lean on both
  sides). Readers sometimes noticed the cited Lean theorem could not say what the excerpt
  claimed. A better control would be a real library note of the failing kind whose answer
  is settled by a human; there are seven such notes now.
- **A helper that is not blind, with a script per claim, does different work from a
  reader.** One Opus subagent per batch read both answers and the pinned sources, named the
  settling object for every live item and wrote 48 check scripts; the supervisor reran them
  (`scripts/errata2_checks/run_all.py`). It found the deciding source text in every case
  where a reader had quoted a convention or a definition from memory. It is one more reading
  from the same family as one reader, not a third arm.
- **A resolution round can agree on the wrong answer.** For 0GQ1 both resolution readers
  called a gap in a proof that says in so many words "see remark below for a direct
  argument"; the packet builder pastes what a proof cites by `\ref` and had no way to fetch
  "the remark below". With the remark pasted both reversed. The builder should paste the
  environment that follows a proof when the proof points forward; not done.
- **Bugs found in the resolution builder.** A packet section was cut at a "## Tag" that
  occurs inside a flattened docstring (fixed). The reference pattern skips labels with
  capital letters (not fixed).
- **One Astra run made tool calls.** `list_mcp_resources` and `list_mcp_resource_templates`,
  both returning empty lists, in a 989-second run on the hardest packet. The blind settings
  do not switch that call off, and `consult_astra.py` records tool steps without rejecting
  the run. The Gemini runner rejects any run with a tool step; the Astra runners should too.
- **Helpers can stall.** One helper waited on a permission prompt until it was answered by
  hand. Later helpers were told to keep each shell call to one plain command and none
  stalled.
- **Cost.** Twenty reader runs, thirty resolution runs, ten helper sessions of roughly 200 to
  260 thousand tokens each. Astra took 2 to 5 minutes a packet, Opus 5 to 9.

## Still wrong or unknown

- **No ground truth for "faithful".** Two models agreeing is agreement. A plant has a known
  defect by construction; an unaltered declaration has no known answer.
- **Plants are not type-checked.** No Lean build exists here. B7's truth rests on an argument
  (locally closed sets are constructible in a Noetherian space), not on being a special case of
  the original, whose hypothesis is constructibility in a space that need not be Noetherian.
- **Mathlib definitions are not expanded.** Reviewers read `IsCyclotomicExtension` and the like
  from memory.
- **Ambiguous short names.** A name reached through an `open` may be the project's or
  Mathlib's (`norm` in F4). The packet marks these "possible match"; it cannot resolve them
  without Lean.
- **Section-level standing assumptions** in the Stacks text are not captured; only `\\ref`
  targets are.
- **The 24 drawn tags were chosen by the old rule** (one file, one theorem, no part comment).
  With the tag as the unit and a full index, the natural frame is the list of tags. Not redrawn.
- **Astra's model identity** in the record is what was requested, not what the server
  confirmed, and an `exec` host is still offered to it.
- **The old expected adjudications** for the six unaltered controls say "expected acceptable".
  Read them as "no known answer".
