# crossmodel-research

Public open-research coordinator record for cross-model mathematical research. It holds the full
ledger: protocol specifications, claims, frozen packets, blind reviews, adjudications,
reproducible scripts, Lean formalizations, manuscripts, and route history.

**Blinding note:** Do not give an active blind-reviewing model access to this repository or its
git history. Reviewers receive isolated frozen packets only.

| Folder | Contents |
| --- | --- |
| `protocol/` | The cross-model protocol and proposed amendments |
| `claims/` | One file per claim: exact statement, scope, parent, status |
| `packets/` | Index of frozen packets: claim, origin, where the reviewer copy lives |
| `reviews/` | One file per verdict: model that ran, what it could see, first disputed inference |
| `adjudications/` | Evidence, outcome for the argument, status of the proposition, reusable test |
| `scripts/` | Reproducible checks. Python 3 with `mpmath` |
| `notes/` | The framework note, exported from the Claude doc |

[Working protocol v2.2](protocol/protocol.md) · [Reviewing direction and checking handoffs](protocol/strategy.md)

## Status vocabulary

See `packets/fidelity-v1/CONVENTIONS.md`, section 1 (statuses) and section 6 (mathematical claims).

## Pilot

The first topic is one case of Schanuel's conjecture: algebraic independence of
π, e^π and e^(π√3). See `notes/schanuel-two-cm-points.md`. The pilot ran 19–20 November 2026
and was not blind. Its reviews are recorded as case history, not as comparative data.
