# Referee report: four-colored progression matchings, subrank of four-form tensors, and the dimension-five supplement

## Bottom line

- **Correctness.** I found no mathematical error in either manuscript.
  - The matching paper is proved as written.
  - The subrank theorem is proved as written, conditional on one published external theorem. Its large-prime part has no computable threshold.
  - In the supplement, 745 and 1758 are proved by hand, and 1563 rests on a program I ran and read. The bound 1488 is conditional on two SAT exclusions that I could not replay and that have no proof traces.
- **Ordinary sets and Erdős 142.** Nothing follows.
- **Ranking.** Subrank paper first, matching paper second, supplement as a record only.

## What was checked, and how

| Evidence | Items |
|---|---|
| Derived by hand | Matching: Theorem 1, the whole p=5 optimization, the p=7 masses, marginals, prefix gaps and Pinsker chain, Theorem 3, §6. Subrank: Lemma 1, the continuum density and constant, the marginal repair, the collision case analysis, the degree lift, the p=3 case. Supplement: 745, the nine-mark lemma and 1758, both plane-counting arguments, the case-2 expectation identity. |
| Executed (Python 3.14.7, Node 24.22.1), all passed | `check_four_ap_seven_optimizer.py`, `check_four_ap_product_laws.py`, `check_four_ap_norm.py`, `check_direct_moments.py` (p ≤ 19), `check_prime_range.py` (all 24 primes), `check_four_ap_five_full_line.py`, `check_four_ap_five_plane.js` |
| Not executed | `check_four_ap_five_sat.py` (python-sat not installed). `plane_search.js`, `check_four_ap_five_incidence.py`, `constant_rows.py` and the OR-Tools recipe were blocked by this session's command permissions. |
| Statements read in primary sources (not proofs) | Král'–Serra–Vena Thm 1; Christandl–Vrana–Zuiddam Thm 1.2.4; Arunachalam–Vrana–Zuiddam Thm 1.3; Lovász–Sauermann Thms 1.2–1.4; Naslund Lemma 11; Mimura–Tokushige Def 4.2; Karingula–Lovett (22 Sep 2026); Führer–Taranchuk Cor 6.1 |
| Not inspected | Blasiak et al., Kleinberg–Sawin–Speyer, Pebody, Norin, Raissi et al., Christandl–Fawzi–Ta–Zuiddam. erdosproblems.com/142 returned 403; I used a mirror for the statement. |

## Verdicts by headline

| Headline | Correctness | Value |
|---|---|---|
| Matching Thm 1 (fourth completions) | Proved as written | Routine adaptation of Kleinberg–Sawin–Speyer |
| Matching Thm 2 (rate ≥ Γ_{p,3} at p=5,7) | Proved; p=7 uses exact arithmetic I executed | Modest: two primes |
| Rational checkpoints, p=11,13 | Executed, pass | Record |
| Matching Thm 3 (norm transfer, all p ≥ 5) | Proved as written | Neat, but weaker than Γ_{p,3} wherever compared |
| Partition-rank consequence | Proved; a one-line corollary | Relevant to Karingula–Lovett's question |
| Subrank, large primes | Proved, conditional on the Christandl–Vrana–Zuiddam theorem; no computable p₀ | Moderate: a barrier result |
| Subrank, progression forms, 5 ≤ p ≤ 101 | Conditional on the same theorem plus a computation I executed | Same |
| 745 rows | Proved | None new: a section of Führer–Taranchuk's set |
| M₅(5) ≤ 1758 | Proved by hand | Record |
| M₅(n) ≤ (5ⁿ+1)/2, so 1563 and 7813 | Conditional on the plane enumeration (executed, code read) | Record |
| M₅(5) ≤ 1488 | Case 2 verified; case 1 conditional on two SAT claims not replayed | Record, not yet citable |

## 1. Matching paper

Write L_p for the growth rate of the largest four-colored matching and Γ_{p,3} for the three-colored sum-free rate.

- **Collision rank.** Two edges survive jointly only if two linear forms (1,ℓ), (1,ℓ′) vanish. I checked all four collision cases (shared a, b, c, or fourth word). In each case ℓ−ℓ′ is a nonzero integer vector with entries at most 2(p−1) < q, so the probability is q⁻².
- **Competitor counts.** First-three conflicts are counted over all joint types, which is where entropy maximality is used. Fourth-word conflicts need only be counted among the designated type, because every retained row has that type. The inducedness argument is sound.
- **p=5.** I recomputed the root enclosure, all interval bounds, the orbit table, max η < 0.22 and the rational example (4.45965…). The symmetric law is the unique entropy maximizer because four orbit masses match three free marginal parameters.
- **p=7.** I recomputed the seven orbit masses, both marginals and the prefix gap 1310463/17697004. The χ² bound is thin (about 1.96·10⁻⁵ against 2·10⁻⁵ by my estimate) but the exact check passes.
- **Norm transfer.** Sound for every p ≥ 5. Its rate is 4.3786 at p=5 against 4.4616, and about 0.815p against 0.841p for large p. It is the paper's best bound only for p ≥ 17.
- **Clean subclass versus unrestricted.** With clean first-three columns the rate is exactly Γ_{p,3} at p=5,7. The unrestricted rate lies in [Γ_{p,3}, p], and no upper bound below p is known. The "sharpness" lives inside a subclass defined to make the three-color bound apply.

## 2. Subrank paper

- **Modular zero estimate.** The recurrence, the nonvanishing left endpoint, the exclusion of adjacent zeros and the degree-(t−1) continuant are all correct. The O(p^{5/3}) count has an absolute constant. The data suggest the truth is nearer O(p).
- **Marginal repair.** Correct and uniform in the forms. The inverse bound comes from a compactness argument, so the threshold p₀ is not computable from the proof.
- **Entropy slack.** The bound C ≤ 16552/10491 ≈ 1.5777 < 4^{1/3} ≈ 1.5874 is right. My evaluation of the series gives C ≈ 1.570. The certified margin is 0.0088 bits, so the method only just works; say so.
- **External theorem.** The formula used matches both sources. The original is stated for the monomial subexponent of a tight tensor; the restatement is for induced matchings. I did not audit its proof.
- **Degree lift.** Correct. Characteristic p enters only through vanishing power sums, which kill everything below total degree 2(p−1).
- **Finite versus uniform.** The 24 certificates cover progression forms only. Nothing is proved for progression forms with 101 < p < p₀, nor for other forms below p₀.
- **A corollary the paper does not state.** Subrank is at most partition rank, so the standard 0/1 progression tensor in characteristic p has partition rank p^{n−o(n)}. This is the paper's main selling point.

## 3. Finite supplement

- **745.** Correct: every line meets the set in at most three points. It is the central hyperplane section of Führer–Taranchuk's six-dimensional set, which the note should say.
- **1758.** I verified every case of the hand proof, including the four table rows.
- **Why "no full line" gives at most 8 slots.** The notes assert this from enumeration. I checked it by hand: exactly two nine-mark patterns (up to symmetry) pass the rooted test without a full column, and both contain the rows (1,1,1,1) and (1,2,3,4), which collide.
- **Why a 47-slot plane forces a row.** The solver claim is that no plane slice has 47 slots, no full line and no progression with independent start and step. So a deficit-one plane contains such a progression. Inducedness makes it a family row other than the root.
- **Why the row counts once.** Its start and step span exactly one plane through the root. So at most 1488 planes have deficit one, and 485·16 = 7760 > 5·1488 = 7440 gives the contradiction.
- **Local to ambient.** Every constraint in the encodings is a necessary condition on a slice of any ambient family. The symmetries used (plane linear maps, and the 32 column actions preserving positions {0,1,2,3}) do preserve progressions, independence and line-fullness.
- **Case 2.** The expectation identity is correct. The needed fact that a size-five fibre never lies in a three-row block follows from the nine-mark bound.
- **Replay versus proof trace.** A replay re-runs a solver and trusts its "UNSAT". A verified trace is a DRAT/LRAT certificate checked by an independent checker. The submission has neither for me: no trace exists, and I could not replay.
- **Discrepancies.**
  - The note says 2,227 cases at 48 slots; the Python replay asserts 2,207. The two programs probably canonicalize differently.
  - The conflict counts in the table belong to the in-house JavaScript solver.
  - The title "1,768" is ⌈Γ₅,₃⁵⌉ and is never explained.
  - The 1715-bound script is unreferenced.
  - The "independent row verifier" is absent.
  - Γ⁷ ≈ 35190.0003 by my hand computation, so the "target 35,191" is right but rests on a 3·10⁻⁴ margin and needs a certified enclosure.

## 4. Sets, removal, and Erdős 142

- **Removal lemma.** Its hypotheses hold here: two equations of rank 2 in four variables over F_q with q = pⁿ, and exactly r ≤ q solutions. Deleting εq points per column must kill all r rows, and each deleted point kills one row. So M_p(n) = o(pⁿ), with no usable rate and no exponential saving.
- **Ordinary sets.** Lower bounds for colored matchings give no sets. The upper bound (5ⁿ+1)/2 equals the trivial three-points-per-line count for sets, so it carries no information about them.
- **Erdős 142.** The problem asks for an asymptotic formula for r_k(N) in the integers. Nothing here bears on it.
- **Extraction cost.** At p=5 the known rate ranges are: sets [3.824, 5], colored matchings [4.4616, 5], and exactly 5 for the linear subrank. No result in the submission converts one level to the next.

## 5. Prior work, audience, value

- **Matching paper.**
  - *Nearest prior work.* Kleinberg–Sawin–Speyer with Norin and Pebody, and Lovász–Sauermann. These give three clean columns but do not control the fourth, so they do not imply the result. Mimura–Tokushige note that slice rank gives nothing for this system.
  - *Audience.* Polynomial-method and removal-lemma specialists.
  - *Strongest objection.* A lower bound for a quantity with no nontrivial upper bound, proved at two primes by case-specific numerics.
  - *Merits a specialist's time* after changes: prove the entropy inequality for all p, and position it as "four-term removal has an exponent no better than the three-term one".
- **Subrank paper.**
  - *Nearest prior work.* Karingula–Lovett's maximal slice rank for all weightings. Neither result implies the other.
  - *Audience.* Asymptotic-spectrum and tensor-barrier specialists.
  - *Strongest objection.* One weighting, one characteristic, no computable threshold.
  - *Merits time now*, once the partition-rank corollary is stated.
- **Supplement.** A record only. Six dimensions of screening say little about an asymptotic rate.
- **Recommendation.** Do not shelve the subrank paper. Hold the matching paper as a standalone; it is stronger merged with the subrank paper as a two-sided note on Karingula–Lovett's question. Do not circulate the 1488 note without proof traces.
- **Scope of the search.** My searches for overlapping work covered: subrank of progression or MDS-code tensors, colored four-term matchings, partition rank of progression tensors, and follow-ups to Karingula–Lovett. They found nothing, which is weak evidence only.

## 6. Closing items

**Strongest defensible claims.**
- *Matching:* for p = 5 and 7 the four-colored matching number of four-term progressions in F_pⁿ is at least Γ_{p,3}^{n−o(n)}, which is optimal among matchings with clean first-three columns. For every prime p ≥ 5 it is at least (pΓ_{p,4})^{n/2−O(√n)}. Both bound from below the partition rank of every tensor supported exactly on progressions.
- *Subrank:* granting the published higher-order Coppersmith–Winograd theorem, the 0/1 tensor of a four-coordinate, two-dimensional MDS code over F_p has asymptotic subrank exactly p in characteristic p. This holds for all sufficiently large p (threshold not computable) and, for progression forms, for 5 ≤ p ≤ 101.

**Corrections before contacting anyone.**
1. State the partition-rank corollary in the subrank paper, and the gap 101 < p < p₀.
2. Say which form of the external theorem is used.
3. Say in the matching abstract that the norm rate is smaller than Γ_{p,3}.
4. Credit the 745 set to Führer–Taranchuk.
5. Reconcile 2,227 with 2,207.
6. Explain or change the "1,768" title.
7. Produce checked proof traces, or two independent solver families, for the 48- and 47-slot claims.
8. Remove or reference the orphan scripts.

**Unresolved.**
- Whether L_p equals Γ_{p,3}, equals p, or lies strictly between.
- The entropy inequality for all primes.
- The minimum partition rank over all weightings.
- The subrank in other characteristics.
- A computable p₀.
- The two SAT exclusions.

**Three questions the investigator must answer personally.**
1. What exactly fails in the construction if the fourth marginal has less entropy than the first three, why do you have only p = 5 and 7, and do you expect L_p to equal Γ_{p,3}?
2. Can you state the external theorem from memory (its P, R, Q and rank), say where characteristic p is used, and explain why your matching in the monomial basis says nothing about matchings among actual progressions or about other weightings?
3. For 1488: what did the solver refute, why is each constraint forced in every ambient family, how do the symmetry cases cover everything, and what would convince a reader who distrusts the solver?

Signed: Claude, independent referee, 1 December 2026.

Sources:
- [Král'–Serra–Vena, removal lemma](https://arxiv.org/abs/0809.1846) ([HTML rendering](https://ar5iv.labs.arxiv.org/html/0809.1846))
- [Karingula–Lovett, limitations of the slice rank method](https://arxiv.org/abs/2609.27044)
- [Arunachalam–Vrana–Zuiddam, asymptotic induced matching number](https://arxiv.org/abs/1905.03148)
- [Christandl–Vrana–Zuiddam, graph tensors](https://ar5iv.labs.arxiv.org/html/1609.07476)
- [Lovász–Sauermann, k-multicolored sum-free problem](https://ar5iv.labs.arxiv.org/html/1804.08837)
- [Naslund, partition rank](https://ar5iv.labs.arxiv.org/html/1701.04475)
- [Mimura–Tokushige, linear equations over a finite field](https://ar5iv.labs.arxiv.org/html/1909.10509)
- [Führer–Taranchuk, large line-free sets](https://arxiv.org/abs/2403.18611)
- [Green–Tao, progressions of length 4 in finite field geometries revisited](https://arxiv.org/abs/1205.1330)
- [Erdős problem 142, formal-conjectures mirror](https://google-deepmind.github.io/formal-conjectures/FormalConjectures/ErdosProblems/142.html)