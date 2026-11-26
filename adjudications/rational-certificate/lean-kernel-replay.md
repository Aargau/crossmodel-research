# Kernel replay of the sparse-cube proof

## Board theorem

The printed proposition is compared by type ascription with the exact public Lean statement, SHA-256 `d5694f032963d43413315562a8d917094d74e35df63cfe250710fadc9bd29064`. It preserves the three real signs, the support-cardinality bound on each input, nonvanishing of the signed sum, and positivity of the root. The final declaration is `PEqualNP.Outside.L_gct_234`. [Exact type comparison](../../lean/Verify.lean) · [Public statement](https://data.pequalnp.com/data/lemma/L-gct-234.3830c091c201.json)

A fresh process running `leanchecker --from-export` from the Lean distribution replayed the full standalone export and printed `Lean default kernel accepts the solution` with exit 0 in 405.9 seconds. Nanoda 0.4.17 checked all **19,942 declarations** in the transitive export with zero errors and exit code 0. The check took 354.92 seconds. Its permitted and reported axioms were exactly `propext`, `Classical.choice`, and `Quot.sound`. [Raw external-checker transcript](lean-nanoda-final.txt)

The transitive proof export from the final build contains 324,778,005 bytes, SHA-256 `8e73cd3df00998554074974ffa86c8cce9aad11b9da6fcd79a8e9d632a2f1446`. The zstd-compressed standalone export is 42,211,603 bytes, SHA-256 `8cc5ef5a4b129a4a3c915205e5526ca2dc26811cce347c0390c751f180b835da`. A decompression reproduced the raw export hash. The hashes on this page identify the observed exports. The source-level mathematical statement is bound to the separate public-statement hash above.

```sh
lake build
lake env lean Verify.lean
lake env leanexport SparseCubes -- PEqualNP.Outside.L_gct_234 > L_gct_234.ndjson
lake env leanchecker --from-export L_gct_234.ndjson
python -B ../scripts/check_lean_sparse_cube_export.py L_gct_234.ndjson PEqualNP.Outside.L_gct_234
```

## Toolchain

The project pins Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, and mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The replay used the Windows x86-64 release build. Nanoda 0.4.17 implements Lean type checking independently in Rust. The four installed executable hashes matched the corresponding decompressed members of the official Lean release ZIP. The comparison read those members by HTTP range. [Lean release](https://github.com/leanprover/lean4/releases/tag/v4.36.0) · [Nanoda source](https://github.com/ammkrn/nanoda_lib)

| Executable | Observed SHA-256 |
| --- | --- |
| `lean.exe` | `f567cc855e5f8006f65076bc813711d581edbae54f1d1d138462e7114351b532` |
| `leanexport.exe` | `9e5cbe27d714a7c16dc3e35881a6a66c871ec4339c1bb15f640f8998aa0ddcc5` |
| `leanchecker.exe` | `51f6b4098bb0d5b4a4de5c5f8501fac0c53d7236137b3f32d56b7e2717d05853` |
| `nanoda_bin.exe` | `a76bed8bc1091842ea7f85996464687ca3945edc6f8194237bf6963503d2d31b` |

## Chart certificates

Both chart implications have six hypotheses, the vanishing of the explicit residual polynomials of orders four through nine at arbitrary real values of the five chart coordinates. Their conclusion is the vanishing of the discriminant times the variance norm. The source contains the cofactors as integer data, regenerated from the archived witnesses. A Lean soundness proof interprets nested integer coefficient lists as real polynomials and proves the interpretation preserves addition and multiplication. Lean's kernel checks the two products over the integers. For the larger product, 38 coefficient checks cover seven powers of the first variable. Lean also verifies the list lengths that establish coverage. [Checker and soundness proof](../../lean/SparseCubes/CertificateKernel.lean) · [Zero-curvature theorem](../../lean/SparseCubes/Certificate0.lean) · [Nonzero-curvature theorem](../../lean/SparseCubes/Certificate1.lean)

A fresh regeneration reproduced all 11 generated chart files byte for byte. Lean reported exactly `propext`, `Classical.choice`, and `Quot.sound` for each chart theorem. The separate Rust run takes the transitive proof export as input and rejects any other axiom. With `Quot.sound` removed as a negative control, the zero-curvature export was rejected with exit 1 and the forbidden axiom was named. In a separate control, increasing the magnitude of the first archived zero-curvature cofactor coefficient by one changed a single natural-number literal in the export. Lean rejected the altered proof at the exact product assertion `total_checked` with exit 1. Nanoda failed its definitional-equality check with exit 101.

| Exported theorem | Bytes | Export SHA-256 | Nanoda |
| --- | ---: | --- | --- |
| `SparseCubes.Certificate.w0_excludes` | 33,308,775 | `202ea69dcb6dbd01d9ddde6bafb82eefcec2fc987bc3035feabbfac7a10a88d8` | 7,793 declarations, zero errors |
| `SparseCubes.Certificate.w1_excludes` | 59,355,380 | `6603d45e508636d585c74381d0d96f18cb8c6fd8fcdf011459fb8b1cca02e1a4` | 8,529 declarations, zero errors |

The zero-curvature export also passed a fresh execution of `leanchecker --from-export`. A separate attempt to replay four project modules simultaneously with the Windows module-replay command terminated with an access violation. All reported export checks use the standalone NDJSON path.

Run these commands from the [Lean project](../../lean). On Windows, PowerShell 7.4 or newer preserves native stdout bytes when redirecting the export. The Python wrapper confirms that the final theorem in the supplied export has the requested name, reports the SHA-256 hashes, and requires a clean Nanoda verdict. Its settings enable natural-number and string kernel extensions and hard-fail on unpermitted axioms. [Replay wrapper](../../scripts/check_lean_sparse_cube_export.py)

```sh
lake build SparseCubes.Certificate0 SparseCubes.Certificate1
lake env leanexport SparseCubes.Certificate1 -- SparseCubes.Certificate.w1_excludes > w1.ndjson
lake env leanchecker --from-export w1.ndjson
python -B ../scripts/check_lean_sparse_cube_export.py w1.ndjson SparseCubes.Certificate.w1_excludes
```
