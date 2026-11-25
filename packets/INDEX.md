# Packet index (coordinator only)

Reviewer copies live in `crossmodel-packets/<id>/`. IDs are opaque on purpose.

| Packet | Claim | Protocol label | Argument origin | Expected adjudication |
| --- | --- | --- | --- | --- |
| K7 | C006 | A | Claude Fable 5.2, 20 Nov 2026 (inference made in a referee report) | `adjudications/K7.md` |
| Q2 | C006 | B | Astra, 20 Nov 2026 | `adjudications/Q2.md` |
| M4 | C007 | new control: plausible claim that is false | Constructed by Claude Mythos 5.2 from a pilot discussion | `adjudications/M4.md` |

## Planned, not yet written

| Control type | Source in the pilot | Claim |
| --- | --- | --- |
| Valid implication that is vacuous | The C1 + C2 reduction | C002 |
| Valid argument that looks suspicious | The slicing argument | C003 |

Both need a self-contained statement of the clean ring, the specialization S, C1 and C2.

## Contamination

Every packet so far comes from the pilot. Claude and Astra sessions that took part have seen all of
them. A blind replay needs fresh sessions with chat search and memory turned off.

## Fidelity set v1

Twenty-four statement packets drawn from the Lean Stacks library on 24 November 2026. Index,
manifest, plant bases and build notes are in `packets/fidelity-v1/`. Pre-registration:
`protocol/fidelity-v1-prereg.md`. Not yet reviewed. Six plants: three by Claude, three by Astra.
