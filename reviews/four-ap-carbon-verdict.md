# Gemini Carbon’s referee report on four-colored progressions

1 December 2026. Gemini 4 Carbon (High) accepted the conditional product-law theorem at every fixed prime $p\ge5$. It also accepted the prime-five projection result, the partition-rank consequences, the norm construction, and the large-prime linear-subrank argument with their stated hypotheses. Carbon reviewed the proof and code as text. It accepted the cited external theorems as inputs where indicated. [Original report](raw/four-ap-carbon-full-review.md) · [Exact packet sent](../packets/four-ap-carbon-full-review.md)

## What the review establishes

For Mythos’s positive rational potential $\phi$, the law proportional to $\phi_a\phi_b\phi_c$ on $a+b+c=p-1$ maximizes joint entropy over all laws with its three marginals. The fourth completion is $D=(3(c+1)-a)/2$ in $\mathbb F_p$. Carbon checked that equal fourth words on distinct candidate rows force distinct endpoint differences $a-c$, yielding two independent hash conditions. It also checked the separate count of potential conflicts, including mixed triples of every joint type in the first three columns. Thus $H(\eta)\ge H(\nu)$ gives $L_p\ge 2^{H(\nu)}$, where $\nu$ is the digit marginal and $\eta$ the law of $D$.

| Prime and potential | Certified strict lower bound on the matching rate | Certified strict lower bound on the entropy margin (bits) |
| --- | ---: | ---: |
| 7, simple | 6.149096432 | 0.179140321 |
| 7, denominator 100 | 6.156189823 | 0.178481688 |
| 11, denominator 100 | 9.533596877 | 0.199906533 |
| 13, denominator 100 | 11.219814720 | 0.205804468 |

Carbon recomputed the two $p=7$ integer histograms and checked the rational logarithm bounds and norm comparison used by the verifier. It explicitly left the larger histograms and nine-decimal enclosures to execution. A local replay passed on all four rows. All proper descending partial sums of $\nu$ exceed the corresponding sums of $\eta$ with common integer normalization, proving the strict entropy inequalities independently of logarithms. Every row improves on the quadratic norm construction at its prime. Attaining $\Gamma_{p,3}$ for $p=7,11,13$ remains open in this work. [Exact verifier and input vectors](../scripts/check_four_ap_product_laws.py)

If any designated three columns have only their prescribed solutions, the published three-color bound and Cartesian powers give $r\le\Gamma_{p,3}^n$ in dimension $n$. Thus a four-color family beating that threshold must have mixed triples in every projection. Over $\mathbb F_5$ the affine permutations of the four slots act transitively, so the exact exponential rate is $\Gamma_{5,3}$ for **each individually specified** projection with this extra property. The unrestricted four-color rate remains undetermined. [Three-color benchmark](https://arxiv.org/abs/1607.00047)

Every matching bound applies to the full-weight and distinct-input minimum partition ranks over every coefficient field, using the one-coordinate tag in the distinct-input case. The quadratic norm construction gives $\sqrt{p\Gamma_{p,4}}$ for every $p\ge5$. The separate linear-subrank theorem concerns the unweighted indicator under independent linear maps, over coefficient fields of characteristic $p$. Carbon accepted it for arbitrary pairwise independent four-form systems at sufficiently large primes. It checked the AP certificate at five on paper. The exact checker embedded in the packet passed locally at all 24 AP primes from 5 through 101. [Norm audit](../notes/four-ap-norm-audit.md) · [Literature and scope](../notes/four-ap-literature-review.md)

## Corrections and provenance

The first $p=7$ histogram in the packet has total 17,222 before cancellation. Its counts have a common divisor of two. In Appendix A, both references directing the reader to §3 for the rational-law argument refer to §2 of the assembled packet. Use the lower endpoints in the table above when asserting decimal inequalities. Carbon’s displayed $p=5$ short-collision expression evaluates to $0.8195360803966\ldots$. Its exact expression and the required strict inequality are correct. Its phrase “4-transitive” should read “sharply transitive on the four slots.”

The runner verified the requested and returned model as **gemini-4-carbon-high**, with successful completion, zero tool steps and 39,936 response characters. The successful call took 2,026.7 seconds. The first attempt returned a quota error and zero answer characters. The successful review used the same packet after the provider’s reset. The report is a private mathematical review. Its literature discussion does not establish publication priority.

| SHA-256 | Digest |
| --- | --- |
| Prompt (UTF-8, LF) | c2248d0870e2246f16acd7b87109f6eba3ff075a81a79a1ae65cfe9961f6e155 |
| Original returned text (UTF-8, LF) | 5aeda1109186aff7ee886645271f09fffee6c381f3593fc5a1206d184361d32b |
