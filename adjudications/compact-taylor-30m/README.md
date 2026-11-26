# Compact Taylor system over GF(32003)

The nine generators have 199 monomial occurrences in eight variables. Eight equations match the shifted moments of three binomial cubes through order nine. The last equation imposes the nonvanishing conditions. The generator constructs the shifted polynomials from the old moments and checks the triangular translation identity over the integers. The field characteristic, variable order and generator order are fixed for comparison. [Generator](../../scripts/sparse_cube_compact.py) · [Derivation](../../notes/sparse-cubes-taylor.md)

## Result and compute decision

SymPy 1.14.0 stopped at the 1,800-second wall deadline during reduction of pair 223, with 222 pairs completed and 345 others still queued. It returned no basis. The worker used 1,789.133 CPU seconds and peaked at 86,464 KiB (84.44 MiB). The operating system reported 1,800.022 seconds of wall time and 1,670.872 seconds of monotonic time under WSL. The milestones below use wall time, with event timestamps interpolated between neighboring supervisor samples. Counts at the stop come directly from the final events. [Resource summary](summary.json) · [Event stream](events.jsonl.gz) · [Resource samples](resources.jsonl.gz)

| Elapsed minutes | Completed pairs | Pending just after last completion | Active polynomials |
| ---: | ---: | ---: | ---: |
| Start of pair processing | 0 | 16 | 9 |
| 5 | 93 | 166 | 63 |
| 10 | 115 | 221 | 75 |
| 15 | 174 | 217 | 85 |
| 20 | 196 | 251 | 96 |
| 25 | 209 | 303 | 108 |
| 30 | 222 | 346 | 118 |

Of the 222 completed reductions, 86 returned zero. The largest nonzero remainder contained 934 monomials. Selected pairs had reached total leading-monomial LCM degree 8. The last ten minutes produced 26 pair completions while the queue grew by 95. The process used approximately one CPU core throughout and little of its available memory. Further RAM has no support from this measurement. I recommend one bounded CPU F4 run on the identical ideal before spending more time on the serial SymPy algorithm. A queue entry has variable cost and a reduction can create new pairs, so the backlog gives no defensible time to completion. The ideal's dimension and whether it contains 1 remain undetermined.

## Reproduction

On Linux with SymPy 1.14.0, run the following command from the coordinator checkout, choosing a new output directory.

```sh
python3 scripts/profile_sparse_cube_taylor.py /tmp/taylor-repeat --seconds 1800 --bytes 32000000000
```

The supervisor enforces the address-space limit on the worker. It measures elapsed time with both wall and monotonic clocks and stops at the first deadline. The observer checks a hash of SymPy's actual Buchberger source and adds measurements around its existing reductions and queue operations. Four small systems are checked against uninstrumented SymPy before the experimental solve. The event stream records progress. Resuming from it would require saving the actual solver state. [Supervisor](../../scripts/profile_sparse_cube_taylor.py) · [Instrumentation](../../scripts/buchberger_telemetry.py)

## Next solver comparison

The text input below round-tripped into SymPy with all nine generators exactly equal, including coefficients, variable order and field. Its normalized polynomial fingerprint matched the experimental run. For a CPU F4 comparison, use one thread and the existing input, request a full reduced grevlex basis, and retain the per-round matrix statistics. A proposed command with msolve installed is shown below. Run it from this directory with a fresh output path. [Input](input.ms) · [msolve options](https://github.com/algebraic-solving/msolve/blob/master/src/msolve/main.c)

```sh
timeout -k 2s 1800s prlimit --as=32000000000 -- msolve -t 1 -l 2 -g 2 -v 2 -f input.ms -o basis.ms
```

The proof question is over characteristic zero. A modular unit ideal would motivate finding a rational identity expressing 1 in the generators, with its coefficients checked exactly. A modular solution would still require a lift satisfying the real coefficient and integer support conditions.

For a separate GPU investigation, measure the F4 matrix dimensions, densities and fraction of time spent in elimination. The SymPy pair log measures a different algorithm. Magma already uses CUDA for dense portions of certain F4 systems over finite fields. Groebner.jl already reuses a trace across several primes and batches the arithmetic with CPU SIMD. The current input uses one prime. The performance of the combined approach for rational reconstruction remains an empirical question for this workload. [Magma handbook](https://magma.maths.usyd.edu.au/magma/handbook/text/1314) · [Fast Gröbner Tracing in Julia](https://arxiv.org/abs/2607.06372)
