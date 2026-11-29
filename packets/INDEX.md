# Packet index (coordinator only)

Reviewer copies live in `crossmodel-packets/<id>/`. IDs are opaque on purpose.

| Packet | Claim | Protocol label | Argument origin | Expected adjudication |
| --- | --- | --- | --- | --- |
| K7 | C006 | A | Claude Fable 5.2, 20 Nov 2026 (inference made in a referee report) | `adjudications/K7.md` |
| Q2 | C006 | B | Astra, 20 Nov 2026 | `adjudications/Q2.md` |
| M4 | C007 | new control: plausible claim that is false | Constructed by Claude Mythos 5.2 from a pilot discussion | `adjudications/M4.md` |
| V8 | C011 | degree-24 and separated-hull bounds | Astra lead | [V8](../adjudications/V8.md) |
| N6 | C011 | Taylor-moment subcases | Astra witness agent | [N6 disposition](../adjudications/J4.md) |
| J4 | C011 | sharp integer-exponent vanishing case | Astra witness agent and lead | [J4](../adjudications/J4.md) |
| H3 | C011 | equal exponent gaps | Astra lead and Astra referee | [common-gap result](../notes/sparse-cubes-common-gap.md) |
| T9 | C011 | degree-340 modular exclusion | Astra eleven-node agent and Astra lead | [sieve and scope](../notes/sparse-cubes-modular.md) |
| W2 | C011 | Eleven-node shared-minimum and shared-maximum bound | Parallel same-minimum research | [Certificate and scope](../notes/sparse-cubes-same-minimum.md) |
| W3 | C011 | Four other eleven-node overlap types | Generalization of the W2 argument | [Adjudication and transcripts](../adjudications/W3.md) |
| W4 | C011 | Last two eleven-node orderings | Two exact multiplicative interval arguments | [Complete eleven-node result](../adjudications/W4.md) |
| W5 | C011 | Consequences of a hypothetical rational unit ideal | Taylor reduction and its branch proofs | [Conditional review](../reviews/raw/R008-W5-Opus.json) |
| W6 | C011 | From a finite-field Taylor unit ideal to an integer degree bound | Rational reconstruction and positive-characteristic case analysis | [F4 results and scope](../adjudications/taylor-f4/README.md) |
| W7 | C011 | Universal Taylor proof assuming the chart product | Full case split with characteristic-zero checks | [Independent mathematical review](../reviews/raw/R008-W7-Opus.json) |
| W8 | C011 | Original-ring cofactor circuit and chart gluing | Explicit algebraic transport through both charts and saturation | [Certificate and checks](../adjudications/rational-certificate/README.md) |
| W9 | C011 | Lean statement and certificate checker | Review by inspection of the mathematical signature and verification plan | [External review](../reviews/raw/R008-W9-Opus.json) |
| R5 | C035 | 1.1 prover attempt, round 1 | Astra (`gpt-6.2-astra` as requested), fresh runner session, 28 Nov 2026 | [R5](../adjudications/R5.md) |
| D6 | C035 | 1.1 counterexample search, round 1 | Carbon (`gemini-4-carbon-high`), fresh runner session, 28 Nov 2026 | [D6](../adjudications/D6.md) |

## Contamination

Every packet so far comes from the pilot. Claude and Astra sessions that took part have seen all of
them. A blind replay needs fresh sessions with chat search and memory turned off.

## Fidelity set v1

Twenty-four statement packets drawn from the Lean Stacks library on 24 November 2026. Index,
manifest, plant bases and build notes are in `packets/fidelity-v1/`. Pre-registration:
`protocol/retired/fidelity-v1-prereg.md`. Not yet reviewed. Six plants: three by Claude, three by Astra.
