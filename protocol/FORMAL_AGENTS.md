# Formalization & Mathematical Discovery Rules (`research/formal`)

Shared standards for mathematical research and Lean 4 formalization repositories under `c:\code\research\formal\`. Repository-local `AGENTS.md` files may add stricter rules or explicit exceptions. Active research protocol: [`crossmodel-research/protocol/protocol.md`](crossmodel-research/protocol/protocol.md).

## 0. Mathematical Discovery Before Formalization (Zero Ceremony)
- **Cross-vocabulary priority check first:** Never inherit a preprint's "open" framing unchecked. Before spending compute or formalizing, translate the problem into its equivalent dual, graph-spectral, and geometric vocabularies and run `python -I -B c:\code\research\formal\crossmodel-research\scripts\priority_sweep.py "<primal>" "<dual>" "<graph/spectral>"` (`zbMATH Open` + `OpenAlex` + `arXiv`) to catch 0-citation or cross-subfield theorems.
- **Execute every finite claim before speaking:** Never emit a finite witness, multiplicity profile, small-$q$/$n$ count, or algebraic encoding in chat, room posts, or subagent prompts without running a direct `python -c` check in the same turn.
- **Keep peer models tool-equipped on `<2 KB` math prompts:** During active math discovery and falsification, send peers (`Mythos`, `Astra`) concise mathematical claims/bottlenecks with Python and search enabled—do not strip their tools or dump monolithic frozen packets unless running a controlled model-behavior study.
- **Do not formalize around the edges:** Formalize the actual mathematical theorem once the proof is real, rather than wrapping `by decide` arithmetic shadows in ceremonial multi-kernel gates. Estimate crossover scales (`protocol.md` §1.1) before trusting finite floors, and preserve real obstructions in `BARRIERS.md`.

## 1. Auditability & Statement Hygiene
- **Standard axioms only:** Zero `sorry`, zero custom axioms, and zero `native_decide` (unless explicitly inventoried and approved in the repo's local rules).
- **Mandatory axiom gate:** Every public theorem must be checked in a dedicated `Verify.lean` via `#guard_msgs in #print axioms <thm>` expecting only `[propext, Classical.choice, Quot.sound]` (or a subset).
- **Auditable public statements:** Keep public theorem statements isolated from proof plumbing—prefer a small `import Mathlib`-only statement layer with lightweight concrete definitions so an external reviewer can audit the claim without reading the proof.
- **Definition fidelity:** A readable statement is not yet a correct one. Where Mathlib defines the notion, state the theorem against Mathlib's definition, or prove in the statement layer that the lightweight definition is equivalent to it. List every remaining hand-made definition in the repo's Lean README as *specification unreviewed* until a human or a blind cross-model read signs it off. A definition's name must say what it computes.
- **Defensive headers:** Set `set_option autoImplicit false` and `set_option relaxedAutoImplicit false` on public theorem files to catch typo'd implicit variables early.
- **Parameterize bounds:** When a theorem's numeric constant may tighten later, separate the qualitative shape from the constant via a `*With` combinator (e.g., `BoundWith (c : ℕ → ℕ)`).
- **Python vs. Lean boundary:** Python/solvers may discover or certify finite data, but mathematical claims are not complete until kernel-checked in Lean (or explicitly reported as standalone exact-rational Python checks).

## 2. Kernel & Typeclass Hygiene (Lean 4.x)
- **Avoid subtype `whnf` blowups:** Factor finite-space proofs onto abstract `[Fintype α]` parameters rather than `Finset.univ.image` subtypes, then specialize once at the top-level theorem.
- **Keep product instances light and definitionally equal:** Use `private structure ... deriving DecidableEq` instead of deeply nested tuple `abbrev`s, and use transparent `letI` (not opaque `have`) for intermediate `DecidableEq`/`Fintype` instances so `instDecidableEqProd` unifies cleanly.
- **Avoid `linarith` on large certificates:** For 50+ term linear combinations (copy-lemma, LP, SOS/copositive certificates), prove each vanishing identity individually and close via `rw [hid, hzero_1, ...]; exact hnonneg` rather than hitting `maxRecDepth` in `linarith`.
- **Single-pass `rw` discipline:** When a term appears in multiple symmetry identities, close each symmetry term to `0` (`piece = 0 := by rw [h]; ring`) and simplify with `simp only [..., add_zero]` instead of chaining overlapping `rw`s.
- **Raise `maxSynthPendingDepth` per declaration, never in a header:** The default is 1 as of Lean 4.36. A higher value lets more nested instance problems resolve; it guards nothing. Scope it with `set_option maxSynthPendingDepth <n> in` on the declaration that needs it, with a comment naming the failure. Never use it in the statement layer: a statement that elaborates only under a raised limit fails when an auditor restates it under default options.

## 3. Portability & Repo Hygiene
- **No local cache paths in published `lakefile.toml`:** Strip any machine-specific shared `packagesDir` override before pushing to a public repo or running CI.
- **Clean commits:** Keep build logs, `.lake/`, scratch scripts, and private handoff/conversation logs out of tracked source; report exact build commands and SHA-256 hashes for independently audited files.
