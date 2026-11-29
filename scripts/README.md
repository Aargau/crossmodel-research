# Scripts

Python 3 with `mpmath` (`pip install mpmath`). Run each with `python3 <name>`.

| Script | Checks | Claims |
| --- | --- | --- |
| `check_t.py` | t-values at i/2 and ρ to 100 digits, j-relations, nomes after γ, 11-adic valuations | C004 |
| `check_deriv.py` | D t = −t·θ, weight-2 law for θ, factorization (t+16)^3 − 1728t | C004, C008 |
| `check_reversion.py` | Inverse series Q mod 11, first 60 coefficients | C006 (numerical only) |
| `check_mod11_identity.py` | The mod 11 identity through s^200, counts to 240, E4/E6 in θ and t, orbit identities | C005, C006 |
| `check_deligne_referee.py` | Point counts of y^2 = x^3 - x over F_3 and F_9 | C010 (witness in R005) |
| `check_deligne_sign.py` | Sign of the trace identity for U = A^1, by section type | C010 (R006) |
| `closure.py` | Import-closure tracer for Lean modules (used on the Mordell repository) | none |
| `check_c035_round1.py` | Constants in exact rationals, convolution identities on F_3^3, and the reviewers' three witnesses for packets R5 and D6. Standard library only | C035 (R009, R010) |
| `check_c035_tilted.py` | Tilted product functions on F_3^m: one-coordinate identities, the subspace bound on F_3^4, the sqrt(L) bound, and the truncation at L = 100 and 1000. Standard library only | C035 (lower bound on the exponent) |
| `check_c035_planted.py` | One planted-subspace set in F_3^17: progression count, large-spectrum mass, R2 inequalities for (sigma, W, W) and for a single point, m, increments. Needs `numpy`; about one minute and 6 GB | C035 ([note](../notes/c035-first-moment-question.md)) |
