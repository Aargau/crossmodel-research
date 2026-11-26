# Three sparse cubes in Lean

The theorem `PEqualNP.Outside.L_gct_234` gives an upper bound of nine for the multiplicity of any positive root of a nonzero signed sum of the cubes of three real polynomials, each with at most two terms. The statement has no bound on the degrees. The type ascription in [Verify.lean](Verify.lean) uses the public proposition verbatim. Its UTF-8 SHA-256 is `d5694f032963d43413315562a8d917094d74e35df63cfe250710fadc9bd29064`. [Board record](https://data.pequalnp.com/data/lemma/L-gct-234.3830c091c201.json)

## Reproduce the check

Run from this directory with Elan and Lake installed. The project uses Lean 4.36.0 and Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The committed manifest pins the transitive dependencies. The two generated coefficient tables are checked in as Lean source.

```sh
lake exe cache get
lake build
lake env lean Verify.lean
lake env leanexport SparseCubes -- PEqualNP.Outside.L_gct_234 > proof.ndjson
lake env leanchecker --from-export proof.ndjson
```

The build elaborates the theorem and verifies its proof. The third command checks the exact proposition again and prints its transitive axioms. The last two commands export the theorem and its dependencies and replay the declarations in a separate Lean kernel process. The export is a local build artifact. Use a shell that preserves native stdout bytes, such as PowerShell 7.4+ or Bash.

## Proof

[Moments.lean](SparseCubes/Moments.lean) shows that a root of order ten forces the first ten shifted Euler moments to vanish. Its Vandermonde argument bounds the multiplicity at any nonzero point by one less than the number of monomials. [Binomial.lean](SparseCubes/Binomial.lean) expresses each two-term polynomial as a pair of monomials and computes the four frequencies of its cube.

[Vanishing.lean](SparseCubes/Vanishing.lean) handles inputs that vanish at the proposed root. [Arms.lean](SparseCubes/Arms.lean) handles the equal-mean case. The [scalar identities](SparseCubes/Degenerate.lean) are proved over the reals in Lean. For distinct means, interpolation on the three mean values produces six equations and a nonzero discriminant times variance norm. The [chart reduction](SparseCubes/ChartDistinct.lean) treats zero and nonzero curvature exhaustively.

The [certificate checker](SparseCubes/CertificateKernel.lean) proves that arithmetic on its integer coefficient lists agrees with evaluation over the reals. The two chart products force the discriminant times variance norm to vanish, giving a contradiction. The proof connects these two smaller identities directly to the polynomial theorem. The [original nine-generator circuit](../adjudications/rational-certificate/README.md) gives a separate characteristic-zero certificate.

## Public-board packaging

The local project is multi-file. The board's authoritative workflow fetched an outside contribution as a single Lean source of at most 524,288 bytes at the inspected revision. The large chart's data module alone is over 3 MB. A board submission would need a smaller encoding or a separately accepted dependency. [Authoritative workflow](https://github.com/open-goat/pequalnp-proofs/blob/50e7158f7c1eeca43d560b2f1101ad8227961d07/.github/workflows/authoritative.yml#L129-L175)
