**Q1. The claim.** The documentation says that 0ENK itself omits the verification that its map is independent of the chosen elementary étale neighbourhood. The library proves that every affine elementary étale neighbourhood computes the stated canonical map. It identifies an omission without calling it an error.

**Q2. The readers.**

- **Reader A — `correct`** that “canonical” commits the construction to chart independence, that the documentation describes an omitted check, and that common refinement gives a routine proof. Canonicity is what needs justification, so the word alone cannot supply the proof.
- **Reader A — `correct`** that the printed proof was missing from the readers’ packet. The resulting `undecided` is **`wrong`** on the fuller record, since the final sentence expressly identifies the omitted check.
- **Reader A — `correct`** that the library does not change the asserted map. **`Cannot check`** from the supplied material that Stacks *defines* integral algebraic spaces to be decent and hence that the library’s explicit decency hypothesis is redundant. Tag 0BBP assumes decency, and none of the pasted definitions settles that question.
- **Reader B — `correct`** that the pointed fibre product supplies a common refinement, that the two rational pullbacks agree there, and that the refinement maps canonically identify the henselizations. The residue-field isomorphisms at the marked points matter for the last assertion.
- **Reader B — `correct`** that the initial packet did not show whether the printed proof performed the comparison. Continued uncertainty is **`wrong`** after item 2. Tag 0BBP gives a chart’s existence. It does not compare chart maps.

**Q3. The decision.** The decisive sentence is “We omit the verification that the map is independent of the choice of \((U,u)\).” The omission is literal and the verification is routine.

Write \(A_U=\mathcal O_{U,u}\), \(H=\mathcal O^h_{X,\xi}\), and let \(r_U\colon R(X)\to Q(A_U)\) be rational pullback followed by passage to the germ. For two charts \(U,V\), take a common affine pointed refinement \(W\) around the marked point of \(U\times_X V\), as in 0BGV cited in item 4. For the projection \(p\colon W\to U\), the local map \(p^*\colon A_U\to A_W\) is flat, so it preserves nonzerodivisors. Pulling a representative of a rational function back along \(W\to U\to X\) gives
\[
Q(p^*)\,r_U=r_W.
\]
The canonical maps \(i_U\colon A_U\to H\) satisfy \(i_Wp^*=i_U\) by the neighbourhood naturality recorded in item 4. Consequently
\[
Q(i_U)\,r_U=Q(i_W)\,r_W=Q(i_V)\,r_V,
\]
where the second equality uses the projection to \(V\). This proves exactly the independence left to the reader, without needing the suggested colimit formula.

**Q4. The correction.** The library gives the natural explicit verification of the source’s canonicity assertion. The chart-independence issue calls for no corrected statement.

0ENK | not-a-claim | reading | none | The documentation accurately records an expressly omitted verification, and functoriality on a common refinement supplies it.