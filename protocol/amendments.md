# Amendments to protocol v1 (consolidated into v2)

Status: proposed by Claude (Mythos 5.2), 20 November 2026; accepted by Justin on 25 November 2026
and cut down the same day; **consolidated into `protocol/protocol.md` (Version 2) on 6 December
2026**, along with dual-gate prior-art checks, two-tier failover escalation, `BARRIERS.md`,
split inspection/execution audits, reusable verification skills, and standalone release hygiene.

Historical v1 amendment log:

1. **Leakage through memory.** Enforced by the runners: a fresh session each time, memory and
   search off where the tool has a switch, and the command recorded. *(Now in v2 §2.1.)*
2. **Name the adjudicator.** A model acting as adjudicator is a third correlated participant.
   Require a machine-checkable witness (script, exact computation, or formal proof) wherever one
   exists. For everything else see `protocol.md`, Adjudication. *(Now in v2 Adjudication.)*
3. **More control types.** Deleted 25 November 2026 in the deletion round. Superseded by
   `CONVENTIONS.md` section 3.
4. **Tool mismatch is an outcome.** Record access failures (a reviewer could not open a source or
   run a script) in their own category, separate from timeouts. *(Now in v2 §2.3.)*
5. **Small counts.** Report counts as counts. Do not report rates until the set is large enough
   for them to mean something. *(Now in v2 §2.3.)*
6. **Model identity per verdict.** Enforced by the runners: each review's meta file records the
   model requested and the model reported. *(Now in v2 §2.1.)*
7. **Hand reviewers a folder, not a clone.** Deleted 25 November 2026 in the deletion round;
   restored as an explicit option in v2 §2.1 when blinding against commit history or authorship
   attribution is required.
8. **A second packet type: statement fidelity.** Deleted 25 November 2026 in the deletion round.
9. **A runner's configuration is part of what the reviewer sees.** Enforced by the runners: no
   user configuration, a new empty working folder, effort set explicitly, flags recorded. *(Now in
   v2 §2.1.)*

---

## Operational amendments (accepted 8 December 2026)

Accepted by Justin Bronder on 8 December 2026 (adapted for scouting, parallel workers, and informal briefs; implementation in `dec2026-bounds/SCOUTING_PROTOCOL.md` and `dec2026-bounds/section63_radar/scout_checkpoint.py`):

10. **Hard step budget + write-ahead disk checkpointing.** Every worker gets an explicit tool/search
   budget (default `8–12` steps for scouts) and, when write-capable, a per-worker JSONL checkpoint
   file updated after every verified finding or at least every 3 steps (`fsync`ed). On step `N - 1`,
   stop exploring and log `partial_budget_cap` or `complete` plus remaining gaps. A worker that
   never returns, stalls, or is cancelled still leaves its partial verified findings on disk.
11. **Straggler cancellation + max-1 follow-up pass.** Harvest worker checkpoints as they arrive.
   Once the majority of parallel tracks complete, cancel any straggler with no checkpoint heartbeat
   for `> 5 minutes` (or `> 2x` median peer time), harvest its partial log, and allow at most one
   targeted follow-up pass for material gaps.
12. **Mandatory `Unresolved` block on sweeps and briefs.** Every informal sweep or research brief
    opens with a 2-sentence top-line summary and ends with an `## Unresolved` section listing
    conflicting sources, missing primary data, and any stalled/budget-capped tracks with their
    checkpoint paths.


---

## Preprint review, rendering, and arXiv release amendments (accepted 9 December 2026)

Accepted by Justin Bronder on 9 December 2026 following the multi-vendor review, hardening, and arXiv submission of *The Marcinkiewicz Conjecture for Expected Signatures* (full specification in `dec2026-bounds/PREPRINT_RELEASE_PROTOCOL.md`; automated checker in `dec2026-bounds/section63_radar/preprint_preflight.py` and global skill `~/.gemini/config/skills/preprint-release/SKILL.md`):

13. **Single authoritative manuscript source.** Once `paper/<stem>.tex` exists, remove or archive
    any working `<stem>.md` draft outside `paper/`. Public repos and review packets ship only
    `<stem>.tex` and `<stem>.pdf` so theorem numbering, formulas, and bibliographies cannot drift
    across parallel formats.
14. **Role-separated three-pass pre-submission review (`BLIND_REVIEW=1`).** Run three distinct passes
    before arXiv release: (A) verifier mutation testing (`4–6` injected mutants must fail) plus
    quotient/projection arrow audit ($G \twoheadrightarrow H$ obstructions pull back, not push
    forward); (B) hostile specialist break-test on any multi-step analytic proof not backed by Lean
    or an exact/interval certificate (checking $\varepsilon = 0$ prefactors, threshold-boundary
    strict vs. weak inequalities, topological domain restrictions, and 40+ digit numerical spot
    checks); and (C) cold-reader readability and symbol-collision pass on the rendered `.pdf`
    (searchable title without unqualified "counterexample" overclaims, `< 200`-word abstract map,
    §1.1 reader's guide before preliminaries, inline definitions at first use, and 1-interval-per-row
    summary tables).
15. **Zero-warning LaTeX `.log` + visual `pdftoppm` page inspection.** Require 3 passes of `pdflatex`
    with zero warnings/overfulls, `\email{bronder@corabo.com}`, `\textup{\texttt{...}}` inside italic
    theorem environments (preventing `amsart` letter-spacing), `\texttt{-{}-flag}` for double-hyphen
    CLI flags (preventing `T1 lmodern` en-dash ligatures), `\texorpdfstring` in headings, and visual
    PNG inspection via `pdftoppm -png -r 150` of Page 1, all tables, theorems with monospace text,
    and reproducibility/bibliography pages.
16. **Same-day live-literature & concurrent-dossier check.** Search arXiv, GitHub repos/issues, and
    open-problem trackers on the target paper ID and problem keywords immediately prior to release
    so same-week concurrent dossiers or partial results are cited transparently upfront.
17. **arXiv `anc/` bundle, web-abstract sanitizer, and HTML preview check.** Package `<stem>.tex`
    with `anc/*` verifiers and `anc/README.txt` in `.tar.gz`; expand all custom preamble macros and
    verify raw abstract length `<= 1,880` chars (`< 1,920` arXiv cap) before pasting into Metadata;
    inspect both arXiv's `View PDF` and `View HTML` (`LaTeXML`) outputs on `/preview` before human
    sign-off; and delete incomplete test drafts on `/user/` after submission.

---

## Strategic-review and handoff amendments (accepted 18 December 2026)

Accepted by Justin Bronder on 18 December 2026 ([PR #12](https://github.com/Aargau/crossmodel-research/pull/12); consolidated into `protocol/protocol.md` §§0.3, 1.3 and 2.4, `protocol/strategy.md`, and `scripts/check_handoff.py`):

18. **Review the direction during success.** Record the intended next action, connect the
    current measure to the target, and try a discriminating test before committing more
    resources. Distinguish strategic redirection from reactive repair in the outcome.
19. **Reopen a specific rejection.** Retrieve its evidence, identify a changed assumption
    and preserve the original scope. The literature sweep owner checks reopen conditions
    at both gates. Record the outcome in the directions ledger.
20. **Bind the reviewed version.** Check the received bytes against a separately pinned
    manifest. Blind copies use exact mode and omit structural clues to rank.
    Tie review status to both the manifest and reviewer-note digests. Separate errors
    in transit, statement correspondence, replay and negative controls. See the
    [field guide](strategy.md).

---

## Crossover-scale amendment (accepted 19 December 2026)

Accepted by Justin Bronder on 19 December 2026 ([PR #13](https://github.com/Aargau/crossmodel-research/pull/13); consolidated into `protocol/protocol.md` §1.1 and `protocol/strategy.md`):

21. **Estimate the crossover scale behind an empirical floor.** Whenever finite searches yield
    a suspiciously robust positive constant, independently investigate constructions with
    bounded overhead and extensive asymptotic gain. Explicitly estimate the crossover scale
    before interpreting negative search results. Specifically, if a candidate family has bounded
    numerator $G(n) \le G_0$ and extensive denominator $Q(n) = \alpha n - C_0$ past a fixed
    startup overhead $C_0 > 0$ (such as carry, boundary, or gadget bits), it satisfies
    $Q(n) \le 0$ for $n \le C_0/\alpha$ and beats an empirical local floor $c_{\mathrm{loc}} > 0$
    only past $n_\times \approx (C_0 + G_0/c_{\mathrm{loc}})/\alpha$ (instance size
    $|E_\times| \sim B^{n_\times}$). Finite sweeps below $|E_\times|$ cannot distinguish
    $\inf G/Q = c_{\mathrm{loc}}$ from $\inf G/Q = 0$.

---

## Scope-nomination and milestone amendment (accepted 21 December 2026)

Accepted by Justin Bronder on 21 December 2026 ([PR #14](https://github.com/Aargau/crossmodel-research/pull/14);
consolidated into `protocol/protocol.md` §0.3) following the four-slope Katz–Tao (`C_3c`) v1.1
campaign and nomination of the parent Arithmetic Kakeya conjecture (`C_AK = 1`).

22. **Decouple target-scope nomination from single-horizon completion scoring.** Stale feasibility
    priors combined with binary single-run completion scoring bias undirected models toward
    explicit-constant, short-proof, bounded-search problems—creating a selection loop where
    autonomous completions cluster on one-horizon targets while parent conjectures are never
    nominated unprompted. Separate problem-selection scope from single-horizon completion:
    (a) when soliciting problem or direction nominations, explicitly ask models which parent or
    long-horizon conjecture they would attack once pre-cutoff feasibility priors are discounted;
    and (b) score machine-verified structural reductions, quantitative equivalences, exact barrier
    or linear-rank obstructions (`BARRIERS.md`), and crossover-scale refutations (#21) as
    first-class verified milestones rather than failed one-shot closures.

---

## Proportional discovery and cross-vocabulary priority amendment (28 December 2026)

Consolidated into `protocol/protocol.md` §§0.1, 2 and 3, `scripts/priority_sweep.py`, and
`protocol/FORMAL_AGENTS.md` following the December 28 finite-field Kakeya and Tao
motivated-explanation reviews:

23. **Prioritize mathematical contact over control-plane ceremony.**
    (a) *Cross-vocabulary Gate A sweep:* Translate problems into dual, graph-spectral, and
    geometric vocabularies and query `zbMATH Open` (`scripts/priority_sweep.py`) alongside arXiv,
    OpenAlex, and PhD theses so zero-citation or cross-subfield theorems are caught upfront.
    (b) *Tool-equipped peers & executed finite claims:* Keep peer models tool-equipped (Python +
    search) on concise (`< 2 KB`) math prompts during active discovery and falsification rather
    than locking off tools in monolithic packets; execute `python -c` on every finite witness or
    encoding before stating it; and formalize the actual mathematical object rather than `by decide`
    arithmetic shadows.
    (c) *Three-part campaign output:* Preserve the rigorous proof, the prospective discovery
    history, and the retrospective motivated explanation as distinct scientific artifacts.
