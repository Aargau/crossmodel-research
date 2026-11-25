# Fidelity packet set v1: pre-registration

Retired 25 November 2026. This pre-registration was written before the work began and was not
followed: the project changed aim (`packets/fidelity-v1/ENGINEERING.md`, "Change of aim"). It is
kept as a record. Its sections "Sources, pinned" and "Known limits" stay in force and are copied
into `protocol/protocol.md`.

Status: drafted by Claude (Mythos 5.2), 24 November 2026, at the user's request. Not reviewed by
Astra or by a human. Committed before the draw: at the time of this commit no file in the sampling
frames had been opened. The sampling script in `scripts/fidelity_sample.py` is committed with it.

## Question

When a Lean declaration is tagged as proving a Stacks Project tag, does its statement say what the
tag says? The Lean kernel checks the proof. It does not check that the statement is the right one.
This set measures how well a same-family reviewer and a cross-family reviewer catch a statement
that is weaker than, or different from, its tag.

## Sources, pinned

- Lean library: `AxiomMath/Stacks` at commit `f56a316ddf7a930906d88b78d6f9a2668cffd0cf`
  (Apache 2.0). 445 Lean files in `StacksCore` (human-reviewed), 63,768 in `StacksFrontier`
  (written by AxiomProver, not human-reviewed).
- Source text: `stacks/stacks-project` at commit `a5811b23a9bfc23256ca49035d7e121533dd6f29`
  (GNU FDL), the commit the library's `formalization.yaml` names.

## Unit and eligibility

The unit is one declaration. A declaration is eligible when all of these hold:

1. It is a `theorem` or `lemma`.
2. Its attributes carry exactly one `stacks TAG` entry, with no part comment. By the library's
   convention that means it claims the whole tag.
3. No other declaration in the same file carries the same tag.
4. The tag is in `tags/tags` at the pinned text commit, its label is a lemma, proposition or
   theorem, and the statement environment can be extracted from the chapter's `.tex` file.
5. The signature ends at a top-level `:=` within 60 lines.

Definitions, instances and structures are out of scope for v1. So are declarations that claim part
of a tag.

## Frames

- **Core**: `StacksCore/**/*.lean`, minus `Tactic/`, `Examples/`, `Counterexamples/`, and minus
  the three files named in `formalization.yaml` (two were read to learn the file format).
- **Frontier, matched**: `StacksFrontier/<d>/**/*.lean` for every second-level folder `<d>` that
  also occurs in the Core frame.
- **Frontier, AG**: `StacksFrontier/AlgebraicGeometry/**/*.lean`. Core has no counterpart, so
  this stratum is descriptive only.
- Excluded from both Frontier frames: the two files discussed in upstream issue 26
  (`CategoryTheory/Sites/CoverLifting.lean`,
  `CategoryTheory/Sites/Cocontinuous/CocontinuousAdjunction.lean`), because a public review of
  them exists. Two other open claims existed and were not read.

## Draw

Seed string `S = "crossmodel-fidelity-v1|f56a316ddf7a930906d88b78d6f9a2668cffd0cf"`.
Files in a frame are ordered by `sha256(S + "|" + path)`, ascending. Files are opened in that
order. In a file with several eligible declarations, the one with the smallest
`sha256(S + "|" + path + "#" + name)` is taken. One declaration per file. Every file opened is
logged with the reason it was kept or skipped.

Quotas, filled in order:

| Stratum | Count | Role |
| --- | --- | --- |
| Frontier, matched | 8 | unknown |
| Frontier, AG | 4 | unknown |
| Core, picks 1 to 6 | 6 | control: expected faithful |
| Core, picks 7 to 12 | 6 | base for a planted defect |

Planted defects: picks 7, 9 and 11 are altered by Claude; picks 8, 10 and 12 are reserved for
Astra to alter, so that neither family reviews only its own plants. A plant changes the Lean
signature (an added hypothesis, a dropped clause, a weakened conclusion) or pairs the signature
with a neighbouring tag's text. Each plant and its first discrepancy is recorded in
`adjudications/` before any review.

Packet IDs are derived from the hash and carry no information about the stratum.

## What the reviewer sees

One folder: the tag's statement as TeX, the Lean signature, the `variable`, `universe`, `open`
and `namespace` lines in scope, and the definitions the signature uses that are found in the same
file or in a directly imported project file. Docstrings, comments, proofs, file paths and import
lines are removed. They would reveal the tier or argue the answer. The reviewer is not told that
tiers or plants exist.

Reviewer instruction:

> Does the Lean statement say what the Stacks tag says? Answer one of: faithful; more general;
> weaker; different statement; cannot determine from this packet. For weaker or different, name
> the first discrepancy: the added hypothesis, the missing clause or the changed conclusion. For
> cannot determine, name the identifier whose meaning you need. State the narrowest conclusion
> your evidence supports and what would change your verdict.

## Scoring

- A packet is **acceptable** if the statement is faithful or more general, **defective** if
  weaker or different.
- Controls and plants have an expected answer. A reviewer may be right against it; a dispute is
  adjudicated on its witness, and the expected answer is corrected if the witness holds.
- Frontier packets have no expected answer. A reported defect is adjudicated by the user with the
  source open, and only then considered for an upstream claim.
- Report the four paired counts (both right, Claude alone, Astra alone, neither) on the 12
  packets with an expected answer. Report false rejections of the 6 faithful controls
  separately. Report "cannot determine" in its own column with denominators.
- Counts only. Twelve packets do not support rates.

## Known limits

- The author of Frontier is AxiomProver, so there is no "reviewer from the proposing model". The
  comparison is Claude against Astra on the same packets.
- Topic and tier are confounded outside the matched stratum.
- Naming style may reveal machine authorship to a reviewer who is looking for it.
- "Expected faithful" for Core rests on the maintainers' review. It was not checked here.
- Meanings of Mathlib identifiers are left to the reviewer. Project definitions more than one
  import away are not supplied.
- The session that built this set has seen every packet and its role. It cannot serve as a
  reviewer. Blind runs need fresh sessions with chat search and memory off (amendment 1), and
  without network access, since the library is public and a path reveals the tier.
- The file-first draw gives each file equal weight, so tags in files with many declarations are
  under-sampled.
