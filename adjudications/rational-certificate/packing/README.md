# Packing the curved-chart certificate

The public row for `L-gct-234` currently accepts one Lean source file of at most 524,288 bytes. Its only project import is `PEqualNP.Defs`. The row does not enable child reductions. The existing multi-file proof passed both Lean and Nanoda using its original expanded witness. The two smaller witnesses below have exact arithmetic checks. A complete one-file proof with either witness still needs a Lean reconstruction and a timed kernel check. [Desk row](https://pequalnp-desk.pequalnp.workers.dev/desk/row?gap=L-gct-234) · [Checker](https://github.com/open-goat/pequalnp-proofs/blob/782aae22da0a706b952b9667985ac1f59e85da70/.github/workflows/authoritative.yml#L161-L196) · [Original kernel replay](../lean-kernel-replay.md)

The expanded curved-chart data file is 3,061,455 bytes. Replacing every sufficiently long decimal numeral with the shorter of decimal and hexadecimal produced 2,559,894 bytes. Lean 4.36.0 checked definitional equality for all fourteen data definitions. The two algebraic encodings use different solutions of the same weight-21 coefficient equations.

| Data included | Lean source bytes | Arithmetic check |
| --- | ---: | --- |
| [386 signed seeds and a support mask](W1Seeds.lean) | 115,489 | Recover all 5,018 integer numerators and check all 8,048 original equations |
| [Three cofactor blocks](W1Suffix.lean) | 188,907 | Decode 624 terms, recover the other three cofactors, check the entire six-generator identity over the rationals |

## Recovery from 386 seeds

Order all cofactor monomials of allowable weight lexicographically within each of the six generators. Bit zero of the mask refers to the first of the 8,007 columns. Start with the integer equations on the supported columns. Take the shortest active row, breaking ties by row index. In that row, take the column with the fewest active incidences, breaking ties by column index. If the row length exceeds 24, substitute the next supplied seed value. Otherwise eliminate the column by exact integer row combinations. Reverse substitution recovers the eliminated coefficients.

The run used 4,632 pivots and 386 supplied values. The decoder regenerates the matrix from the four-frequency recurrence and checks the original equations after reconstruction. The decompressed JSON matched the independently reconstructed witness byte for byte, SHA-256 `07e06fd4435e27393424a66b535318d01389dec9967580a0328cc2c3f69c7212`. A separate polynomial expansion checked the identity over the integers. The Python timings on this workstation were about one minute. Kernel timing for that decoder is open.

```sh
python -B scripts/recover_sparse_cube_packed_witness.py adjudications/rational-certificate/packing/W1Seeds.lean recovered.json.gz
python -B scripts/check_sparse_cube_independent_identity.py recovered.json.gz
```

## Recovery from three cofactor blocks

The five low hexadecimal digits of each natural number encode the five monomial exponents. The higher bits encode the sign and magnitude of the numerator. A pinned Lean decoder reproduced the denominator and every exponent, sign, and coefficient of the input. The independently regenerated generators are denoted by $G_4,\ldots,G_9$.

Modulo the first two generators, the polynomial ring is free over `Q[b,e,j]` on `1, d, c, c*d`. The two monic leading monomials are $d^2$ and $c^2$. Form the matrix of multiplication by $G_6$ on those four coordinates and reduce the residual $D H-C_7G_7-C_8G_8-C_9G_9$. The determinant is a nonzero polynomial with 1,048 terms. All four Cramer numerators divided exactly in the polynomial ring. Lifting the remaining zero normal form through $G_4,G_5$ gave cofactors of 2,847 and 1,191 terms, accompanying 631 terms in the reconstructed $C_6$. The checker expanded the final identity exactly. Changing one suffix numerator by one made an exact division fail.

With Singular on PATH, run from the repository root.

```sh
python -B scripts/check_sparse_cube_three_cofactor_recovery.py adjudications/rational-certificate/packing/W1Suffix.lean
```

The normal-form calculation with a full standard basis of the first three generators also gave zero. Its 37 explicit basis elements occupied 2,090,489 bytes of Singular text. The exact lifts occupied another 8,943,230 bytes. The four-coordinate calculation avoids shipping those polynomials.

A first Lean timing used one Cramer equation at $b=3,e=2$ while keeping $j$ indeterminate. The determinant, supplied quotient and numerator had degrees 18, 11 and 29. Lean checked the entire integer polynomial product with ordinary `decide` and reported zero axioms. Two synchronous runs took 100 and 111 milliseconds for the theorem command. This measures multiplication on one specialization. Full polynomial division and normal-form recovery still need their own kernel timings. [Runnable Lean benchmark](CramerSlice.lean)

## Space for a single file

Twelve constant and linear components of moments four through nine occurred both as integer coefficient tables and as real Horner expressions. The shared variant defines the real components by evaluation of the existing tables. Their twelve comparison lemmas become reflexive equalities. This saves 72,280 source bytes. Generate the variant in a scratch destination with the following command.

```sh
python -B scripts/generate_lean_sparse_cube_chart_steps.py --shared-moment-output scratch/SparseCubes
```

Using the original expanded certificate, Lean 4.36 recompiled both changed modules and their dependent curved-chart steps, then checked the final board proposition by type ascription. The reported axioms were `propext`, `Classical.choice`, and `Quot.sound`. The default generator reproduced all thirteen original recurrence files byte for byte.

The rest of the existing theorem sources with that change total 294,729 bytes, excluding the old curved-chart data file. Counting the corresponding six generator definitions, a freshly scaled target, and each alternative packet gives the following source budgets. They are component sums. Integrating the decoder, qualifying names and adapting the proof for the desk still affect the final file.

| Encoding | Counted components | Bytes left out of 524,288 |
| --- | ---: | ---: |
| Seeds | 429,376 | 94,912 |
| Three cofactors | 502,986 | 21,302 |

The next benchmark is a pinned Lean kernel replay of an actual Cramer division and of the normal-form arithmetic on the curved chart. The existing proof and the two packet declarations elaborate separately. The board's base checker gives this row 20 minutes on two cores by default. [Checker time budget](https://github.com/open-goat/pequalnp-proofs/blob/782aae22da0a706b952b9667985ac1f59e85da70/.github/workflows/authoritative.yml#L336-L341)
