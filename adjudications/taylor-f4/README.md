# CPU F4 comparison and degree bound

The subsequent rational computation supplies a single characteristic-zero cofactor identity for these original nine generators and proves the multiplicity bound in all degrees. This page records the earlier finite-field experiments. [Rational certificate and proof](../rational-certificate/README.md)

msolve 0.11.0 returned the reduced grevlex basis `[1]` for the nine Taylor generators over GF(32003). On a one-thread replay the process completed in 2.09 seconds wall time and peaked at 35,072 KiB of resident memory (34.25 MiB). Its basis matched the original run byte for byte. SymPy's instrumented Buchberger run had reached its 30-minute limit on the same input. The unit ideal excludes solutions of these nine equations over the algebraic closure of the prime field. [Original input and baseline](../compact-taylor-30m/README.md) · [Basis](basis-32003.ms) · [F4 log](f4-32003.log) · [Resource record](f4-32003-summary.json)

The solver reduced 5,808 pairs. Its largest reported matrix was 10,024 by 13,295 with 2.237% nonzero entries. In the replay it spent 1.22 seconds in linear algebra, 60.3% of its internal F4 time. These are statistics for the entire matrix. The log does not isolate its dense subblocks. This size of single-prime calculation offers little end-to-end time to recover with a GPU. [50 ms resource samples](f4-32003-resources.jsonl) · [Replay log](f4-32003.log)

## Extending the integer degree bound

Reducing the original **integer** equations at the prime 2,147,483,647 also gave `[1]`, in 2.22 seconds. The largest absolute integer coefficient in the input is 40,986. Reusing the signed residues printed for the smaller prime as integer coefficients would change the problem. I rebuilt all nine polynomials over the integers and checked that reduction at 32,003 reproduced the baseline input term for term. [Integer input](integer-input.ms) · [Large-prime basis](basis-2147483647.ms) · [Large-prime F4 log](f4-2147483647.log)

If the expanded exponents remain distinct at either prime, the moment kernel forces block coefficients that can be consistently reduced there. The additional finite-field argument covers zero masses and equal means after reduction. In the remaining case the nine Taylor equations would have a solution. Thus any integer-support counterexample must have a modular exponent collision. In particular, if all input degrees are at most **715,827,882**, all raw nodes lie between zero and 2,147,483,646 and no such collision can occur. This holds for arbitrary real coefficients and positive real roots. The coordinator ran the exact stratum controls at both primes and obtained an independent Singular basis of 1 at 32,003. Claude Opus 5.5 reviewed the specialization proof and its exceptional primes by inspection. [Proof](../../notes/sparse-cubes-prime-strata.md) · [Exact stratum checks](check-strata.txt) · [Independent finite-field run](singular-32003.log) · [W6 review](../../reviews/raw/R008-W6-Opus.json)

At 2,147,483,647, msolve's second exact linear-algebra kernel (sparse/dense, `-l 1`) reproduced the same basis byte for byte in 3.65 solver seconds. Both runs use msolve. Independent Singular runs on this larger prime timed out, whereas Singular returned 1 at 32,003. [Second kernel log](second-kernel-2147483647.log) · [Additional check outcomes](additional-checks.json)

## Characteristic zero

The `msolve -g 2` run with characteristic-zero input printed `[1]`. Its own log records a modular computation beginning with the prime 1,230,766,379. No identity expressing 1 in the original rational generators was emitted. Checking that each generator reduces to zero modulo the proposed basis is automatic for `[1]`. [Candidate output](candidate-qq.ms) · [Rational-input log](candidate-qq.log)

The W5 reviewer independently checked that a *verified* rational unit ideal for the original integer system, together with the other Taylor branches, would establish the full mathematical statement. A portable certificate would be polynomials `h_i` and a nonzero integer `N` with `sum(h_i*f_i) = N`, checked exactly. [Conditional reduction review](../../reviews/raw/R008-W5-Opus.json) · [Taylor branches](../../notes/sparse-cubes-taylor.md)

Direct rational `slimgb` in Singular 4.3.2 exhausted its time allocation without returning a basis. Its supervisor recorded 930.24 seconds of wall time and peak RSS of 2,832,296 KiB. The 850-second timeout used the WSL monotonic clock. Singular warned that the optional optimized polynomial procedures were missing for that run. A second attempt used those procedures and omitted the saturation variable, with the aim of reducing a power of the product `p(1-p)v1 v2 v3` by the resulting basis. It reached its time limit before returning that basis. Neither experiment supplies the missing rational identity. [Exact Singular input](rational.sing) · [Direct run summary](rational-singular-summary.json) · [Direct run transcript](rational-singular.log) · [Second attempt](qq-unsat-summary.json)

## Certificate work

A one-minute Singular pilot tracking transformation coefficients at 32,003 also timed out. The next computation should measure whether a modern F4 implementation can export a checked cofactor vector at one prime. If that succeeds, measure the vector size before attempting the same construction across primes with rational reconstruction. Acceptance requires exact expansion against the original integer generators to give a nonzero constant. [Pilot outcomes](additional-checks.json)

## Reproduction

The run used the official Linux x86 non-AVX512 binary. Its SHA-256 is `0ab3b9461ce12bd8ecfd9702a661eac3188a966a470022251c30fc91a01ded0a`. The ZIP SHA-256 is `b2ee0d55b79c04fec5b245839aaf8191bd8e9d8ff84191cfafca070c2f4e2781`. A control with the two polynomials xy and xy−1 returned the expected basis `[1]`. The comparison used one thread, exact sparse linear algebra, a fresh output path, a 1,800-second wall limit and a 32,000,000,000-byte address-space limit. [Release](https://msolve.lip6.fr/binaries/index.html) · [Solver options](https://github.com/algebraic-solving/msolve/blob/master/src/msolve/main.c)

From this directory in Linux with msolve on PATH, the following computes the first basis. To reproduce the larger prime, change only line two of a copy of `integer-input.ms` from 0 to 2147483647, then supply that copy as the input file.

```sh
timeout -k 2s 1800s prlimit --as=32000000000 -- msolve -t 1 -l 2 -g 2 -v 2 -f ../compact-taylor-30m/input.ms -o replay.ms
```
