# crossmodel-research (coordinator)

Private coordinator record for cross-model mathematical research. It holds the full ledger:
claims, frozen packets, reviews, adjudications, expected answers and route history.

**Do not give a reviewing model access to this repository.** Reviewers get folders copied out of
`crossmodel-packets`, with no git history.

| Folder | Contents |
| --- | --- |
| `protocol/` | The cross-model protocol and proposed amendments |
| `claims/` | One file per claim: exact statement, scope, parent, status |
| `packets/` | Index of frozen packets: claim, origin, where the reviewer copy lives |
| `reviews/` | One file per verdict: model that ran, what it could see, first disputed inference |
| `adjudications/` | Evidence, outcome for the argument, status of the proposition, reusable test |
| `scripts/` | Reproducible checks. Python 3 with `mpmath` |
| `notes/` | The framework note, exported from the Claude doc |

## Status vocabulary

- Proposition: `open`, `proved`, `refuted`, `proved (AI-checked only)`.
- Argument: `passes`, `fails at <step>`, `valid but vacuous`.
- Evidence: `exact`, `numerical`, `heuristic`, `from memory`, `sourced`.

## Pilot

The first topic is one case of Schanuel's conjecture: algebraic independence of
π, e^π and e^(π√3). See `notes/schanuel-two-cm-points.md`. The pilot ran 19–20 November 2026
and was not blind. Its reviews are recorded as case history, not as comparative data.
