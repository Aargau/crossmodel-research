**Result: r = 1768 is impossible in dimension five. M(5) ≤ 1758, and more generally M(n) ≤ floor(1 + 9(5^n − 1)/16) for every n ≥ 1.**

The proof is a counting identity plus one exact integer enumeration of 65,536 cases. Three independent implementations (mine and both subagents') agree on the enumeration, and the adversarial audit found no gap. My initial guess that the constant was 12 was wrong; it is 13, which still suffices.

## Theorem and proof

Let R be an induced family of r > 0 rows in G = F_5^n, with columns A_0..A_3 and N = 5^n. Then 16(r − 1) ≤ 9(N − 1).

1. **Rooted line profile.** Fix a row (a,d) in R and v in G\{0}. Put B_j = {s in F_5 : a + jd + sv in A_j}. Then 0 is in every B_j.
2. **Lifting.** If (b,h) in F_5^2 has b + jh in B_j for all j, then (a + bv) + j(d + hv) is in A_j for all j. Since the rows are the only progressions in the column product, (a + bv, d + hv) is a row.
3. **Disjointness.** Distinct (b,h) lift to distinct rows because v ≠ 0. Entries within a column are distinct, so two distinct scalar progressions in the product of the B_j never share a leg-j entry, for any j. Call such a configuration admissible.
4. **Finite lemma (enumeration).** For all B_0..B_3 ⊆ F_5 that each contain 0 and are admissible, |B_0| + |B_1| + |B_2| + |B_3| ≤ 13. Of the 16^4 = 65,536 configurations, 13,647 are admissible, and 64 attain 13.
5. **Exact double count.** Fix j and a row with leg-j entry x. Each y in A_j\{x} equals x + sv for exactly 4 pairs (s ≠ 0, v ≠ 0). So the sum of |B_j| over v ≠ 0 is (N − 1) + 4(r − 1).
6. **Conclusion.** Summing over j, rows and v gives 4r[(N − 1) + 4(r − 1)] ≤ 13r(N − 1), hence r ≤ 1 + 9(N − 1)/16.

No thinning or probability is needed, and rows with d = 0 or v parallel to d need no special treatment.

A maximizer you can check by hand: B_0 = B_1 = {0,1}, B_2 = F_5, B_3 = {0,1,2,4}. Its only progressions are the constants at 0 and 1, and the total is 13.

| n | rows needed | brief's bound | new bound |
|---:|---:|---:|---:|
| 1 | 5 | 3 | 3 |
| 2 | 20 | 15 | 14 |
| 3 | 89 | 75 | 70 |
| 4 | 397 | 374 | 352 |
| 5 | 1,768 | 1,870 | 1,758 |

## Verification

Replay with `python lead_certificate.py` in the scratch directory. Its output:

```
Part A: 65536 configurations, 13647 admissible, max total size = 13
Part B [constant rows on {0,1,2}]: n=1 r=3: identity ok, all 12 rooted profiles admissible, max profile size 12
Part B [square of 1D example]: n=2 r=9: identity ok, all 216 rooted profiles admissible, max profile size 12
Part B [cube of 1D example]: n=3 r=27: identity ok, all 3348 rooted profiles admissible, max profile size 12
Part B [greedy random seed 0]: n=2 r=9: identity ok, all 216 rooted profiles admissible, max profile size 11
Part B [greedy random seed 1]: n=2 r=8: identity ok, all 192 rooted profiles admissible, max profile size 12
Part B [greedy random seed 2]: n=2 r=8: identity ok, all 192 rooted profiles admissible, max profile size 11
n=5: M(n) <= floor(7033/4) = 1758; rows needed 1768; excluded: True
```

Part A is the only computational input to the proof. Part B is a sanity check of steps 2, 3 and 5 on real matchings. The independent re-enumerations are `lead_rooted1d.py`, `li_rooted1d.py`, `li_check.py` and `gs_enum1d.py`.

## What this does and does not show

- **It does not address L versus γ.** The bound is (9/16)·5^n, exponential base five. It settles only the n = 5 target.
- **The frontier moves to n = 6.** There the bound is 8,789, against roughly 7,888 rows needed (γ^6 from the brief's decimal value, not certified by rational bisection), so n = 6 is not excluded.
- **The line method looks exhausted at density 9/16.** Leg weights cannot beat 13, since the 64 maximizers average 3.25 in every leg. Adding all further provable line moments left the n = 5 threshold at 1758; that part is a floating-point LP, not a certificate.

## Incomplete side results

- **M(2) is not determined: 10 ≤ M(2) ≤ 14.** The audit agent found a 10-row induced matching in F_5^2, beating the product bound of 9. It is frozen in `gs_r10_matching.json`, and `verify.py --witness` prints `verified 10 induced rows in dimension 2; below or at the benchmark`. The exact MILP hit its time limit with incumbent 10 and dual bound 14.
- **The planar rooted constant K2 is not determined: 53 ≤ K2 ≤ 58.** Both agents' MILPs timed out. The upper end 58 is just the line bound and gives 1758 again. A proved K2 ≤ 57 would give M(5) ≤ 1725, and K2 = 53 would give 1595; neither is proved.

## Next missing step

Resolve K2, or a leg-balanced version of it, with a longer run or symmetry breaking under GL_2(F_5) validated against the whole feasible set. Separately, a total of 13 forces a full line of five collinear points of some A_j through the row's point, so any bound on how often that happens would lower the constant directly.

Everything is in `<run scratch>/`; the subagents' scripts carry the prefixes `li_` and `gs_`.