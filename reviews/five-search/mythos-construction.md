No witness: the best induced family my team can verify in dimension five has 499 rows, against the 1,768 needed. The question is unsolved in dimension five; what we certified is 499 ≤ M(5) ≤ 1827, where the upper bound is new and improves the brief's 1870.

## Lower bound (construction side)

Best family: `op_best_n5.json`, 499 rows, from the optimization subagent. Verifier output, which I re-ran myself:

```
verified 499 induced rows in dimension 5; below or at the benchmark
```

- **Method:** iterated local search (remove 1 to 6 rows, greedy refill) started from the 462-row product of its 42-row dimension-three and 11-row dimension-two families. Seed 64, about 540 s, about 155k iterations.
- **Base:** 499^(1/5) = 3.46, against γ = 4.4616.

| n | best verified r | r^(1/n) | needed | source |
|---|---|---|---|---|
| 2 | 11 | 3.317 | 20 | `op_best_n2.json`, `st_ilp_n2.json` |
| 3 | 42 | 3.476 | 89 | `op_best_n3.json` |
| 4 | 121 | 3.317 | 397 | `st_best_n4.json` (product 11 × 11) |
| 5 | 499 | 3.464 | 1,768 | `op_best_n5.json` |

Search coverage:

- **Local search, n=5:** 6 random-start runs of 1300 s ended at 350 to 354, 4 runs starting from constant rows ended at 450 to 465, and 4 product-start runs ended at 483 to 499.
- **Structured, n=5:** families invariant under a multiplicative subgroup of F_{5^5}* (orders 11, 22, 44, 71, 142, 284) gave at most 355 rows; the product 11 × 11 × 3 gives 363 (`st_best_n5.json`, verified). This was heuristic search with a few seeds per order, not exhaustive.
- **Not covered:** quadratic-form level sets, digit-type classes, affine twists of product sets, and tabu search at n=5.
- **Near-miss:** one greedy overfill pass to 1,768 rows left 902,805 mixed progressions, close to the random-set expectation of about 1.0M. This is a single pass, not a minimised figure.
- **Exact M(2):** two independent integer programs timed out with incumbent 11 and dual bound about 15, so 11 ≤ M(2) ≤ 15 is all that is established.

## Upper bound (my own work)

I extended the brief's line-slice argument from pair moments to triple and four-point moments and solved for the best inequality by LP. The result is an exact rational certificate that no induced matching with 1,828 rows exists in dimension five. Since any subfamily of an induced matching is again one, this gives M(5) ≤ 1827.

```
n=5 r=1828: slices checked 2^20 (7104 distinct base tuples); exact min f = 0 (>=0: True); exact sum y*mu = -8.706905e-05 (<0: True)
CERTIFICATE VALID: no induced matching with 1828 rows in dimension 5 => M(5) <= 1827
```

The same method gives a certified M(4) ≤ 366 (brief: 374). Numerically it gives 73 at n=3 (brief: 75, not certified exactly) and no improvement at n=2.

**Proof sketch.** Use the brief's slice: α, δ uniform, v uniform nonzero, B_j = {s : α+jδ+sv ∈ A_j}, k_j = |B_j|, E = scalar progressions inside. Let C_o be the number of scalar progressions whose three points outside leg o are present, and T_o the number of ambient compatible triples in the three columns other than o. The extra identities are:

- **Two in one leg, one in another:** E[C(k_i,2)·k_j] = 50·r²(r−1)/(N²(N−1)).
- **Three distinct legs:** E[C_o] = 25·T_o/N², and the non-compatible triple count has expectation 100·(r³−T_o)/(N²(N−1)). Combining the two eliminates T_o.
- **Row plus an extra point in leg l:** E[E·(k_l−1)] = 100·r(r−1)/(N²(N−1)).
- **Compatible triple plus an extra point in leg l ≠ o:** E[C_o·(k_l−1)] = (4(r−1)/(N−1))·E[C_o].
- **Compatible triple plus a non-completing point in leg o:** E[C_o·k_o − E] = (4r/(N−1))·E[C_o] − 100r/(N²(N−1)). This is where the induced condition enters: exactly r compatible triples have their completion in the fourth column.

The certificate is a rational vector y such that the combination f = Σ y_i·m_i is nonnegative on all 2^20 slices while its forced expectation is negative.

**How far to trust it.**

- `ld_cert.py verify` recomputes everything in exact fractions without any LP, but it shares the statistic definitions with the finder, so it checks arithmetic, not my derivations.
- As a check on the derivations, all 52 identities matched exactly under full enumeration of (α, δ, v) on three real matchings in dimension two: the 9-row product and both 11-row families, one of which has nonconstant rows.
- No one outside this session has reviewed the argument.

**Limit of the method.** With these moments the LP stops excluding at 1,827, so it cannot reach 1,767.

## Assessment

Every construction base we found sits between 3.2 and 3.5, and the upper bound is still about 0.585·N. The gap between 499 and 1827 is wide open from both sides. My judgement, not a proof, is that 1,768 is not attainable.

## Next missing step

1. Settle M(2) exactly using symmetry breaking under the affine group, or a SAT solver. If M(2) = 11, the line-slice bounds are far from tight.
2. Replace line slices with plane slices, or add further moment families, to push the upper bound toward 1,767.
3. On the construction side, run an exact ILP at n=3 restricted to rows with d ∈ {0, a}, the two row types in the structured subagent's 11-row n=2 solution, to test whether any base above 3.48 exists.

## Files

Everything is in `<run scratch>`:

- **Best witness:** `op_best_n5.json` (499 rows); generator `op_ils.py` with `op_core.py` and `op_product.py`.
- **Upper-bound certificates:** `ld_cert_n5_r1828.json`, `ld_cert_n4_r367.json`; re-verify with `python ld_cert.py verify ld_cert_n5_r1828.json`.
- **Upper-bound scripts:** `ld_cert.py` (find and verify), `ld_slice_lp.py` and `ld_slice_scan.py` (LP and threshold bisection), `ld_check_moments.py` (identity check on a witness).
- **Subagent scripts and logs:** `op_*` and `st_*`.