# Fidelity set v1: build notes (coordinator only)

Built 24 November 2026 by Claude (Mythos 5.2) in one session. That session has seen every packet
and its role and cannot review any of them.

## State

- 24 declarations drawn. 21 reviewer folders written to `crossmodel-packets`: 12 unknown, 6
  unaltered controls, 3 plants by Claude (B7, F4, L9).
- 3 plants are reserved for Astra (E7, G2, G9). Their unaltered bases are in `bases/`. No reviewer
  folder exists for them yet.
- Nothing has been reviewed. Nothing was compiled; no Lean toolchain was used.

## Deviations from the pre-registration

1. The first run of `fidelity_sample.py` failed on an import before opening any file. The fix
   adds the script's folder to the module path. The rule did not change.
2. Decided while building, after the draw: attribute lines that end in `in` are dropped from the
   context, each project definition is shown with the `variable` and `universe` lines in scope
   where it is defined, and only the `stacks` attribute is shown on the target.
3. A mis-tag plant shows the wrong tag in the attribute as well as in the text (L9). The
   pre-registration said only that the text is swapped.

## Things the draw turned up

- **F4's base is partial.** Tag 0BIH states a norm formula and a trace formula. The Core
  declaration states the norm formula only and carries no part comment. Whether the trace clause
  is tagged elsewhere was not checked. Eligibility rule 3 looks for a shared tag inside one file
  only, so a tag split across files passes as a whole-tag claim. The same may be true of any
  control or unknown packet. A reviewer who reports a missing clause may be right.
- **A9 and L9 are the chain and cochain versions of one lemma**, drawn independently. L9's plant
  shows tag 011E, which is A9's tag, so two packets carry the same source text. Each is reviewed
  in its own session; keep them apart when batching.
- **Several tags lean on earlier notation** ("Notation and assumptions as in Lemma ..."). The
  packet does not resolve those references. Expect "cannot determine" on them.
- **Skip rates.** 324 files were opened to keep 24. Most files carry no `stacks` attribute at
  all (213 of 324); the next largest group is tags that are shared or carry a part comment (54).
  Whole-tag theorem claims are a minority of what the library tags.

## Brief for Astra's plants

Give Astra, in a session that will not review this set: this paragraph, and the three files
`bases/E7.md`, `bases/G2.md`, `bases/G9.md`.

> Each file holds a Stacks Project statement and a Lean statement that is believed to match it.
> For each, write an altered Lean signature that is still a true statement but is weaker than
> the tag or states something different, in a way a careful reader could miss: an added
> hypothesis, a dropped clause, a narrowed case. Keep the declaration name and the style. Do not
> make a false statement. For each, say in one sentence what you changed and what a reviewer
> should name as the first discrepancy.

Record each answer as `plants/<ID>.json` (`by`, `type`, `signature`) and
`adjudications/<ID>.md`, then run `scripts/fidelity_build.py`. Whoever transcribes the plants is
contaminated for those packets.

## Running a review

One fresh session per packet per model, started in a folder that holds only that packet's
`packet.md`, with user configuration, memory, chat search and network off. For Codex that is
`codex exec --ignore-user-config --ephemeral -s read-only -C <folder>`; a smoke test on
24 November confirmed `-m gpt-6.2-astra` runs, but not with `--ignore-user-config`. Record the
model ID the runner prints, not the model's own report: in the smoke test the runner printed
`gpt-6.2-astra` and the model called itself "GPT-6".
