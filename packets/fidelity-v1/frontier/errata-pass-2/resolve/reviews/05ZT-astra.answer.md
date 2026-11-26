**Q1. The claim**

The library calls 05ZT itself “corrected.” It says that a fixed big fppf site can admit a square-zero extension as sheaf data while being too small to contain its realizing thickening. It proves realization after transporting the data to a site containing the thickened charts.

**Q2. The readers**

- **Reader A — correct** about affineness, the identification \(R\cong k\oplus k^{(\kappa)}\), and the cardinal bound from a faithfully flat chart. These give a contradiction on a fixed site *if* the oversized sheaf is admitted.
- **Reader A — correct** about the convention and its application to \(\mathcal A(X)\). Item 3 confirms the convention for this chapter. **Cannot check** its wording in other Spaces chapters from the excerpts. The convention was absent from the readers’ packet and is present in the full packet.
- **Reader A — correct** that the counterexample overlooks a source hypothesis when used to allege an erratum. The documentation itself recognizes the practice of choosing a sufficiently large site. Enlargement formalizes that choice when one starts with a site already fixed.
- **Reader B — correct** about the explicit split realization, the conditional obstruction on the smaller site, and realization on a sufficiently large site. **Correct** that the original packet omitted the convention. The claim that the interpretation rests on the library’s account is **wrong** for the full packet, which supplies the source’s own words.

**Q3. The decision**

Take \(S=B=X=\operatorname{Spec}k\) and \(f=\mathrm{id}\). The projection \(\mathcal O_X\oplus\mathcal I\to\mathcal O_X\) is a split surjection of \(\mathcal O_X\)-algebras. Its kernel is square-zero and quasi-coherent, being associated to the free module \(M=k^{(\kappa)}\). For infinite \(\kappa>|k|\),
\[
\mathcal A(X)=k\oplus M,\qquad |\mathcal A(X)|=\kappa.
\]
The basis gives the lower bound, and finite support gives the upper bound.

Any realizing \(X'\) is a scheme by 05ZR. Its underlying space is a single point, so an affine neighbourhood of that point is all of \(X'\). Its global ring must be \(\mathcal A(X)\) by the required sheaf isomorphism. A nonempty affine open \(\operatorname{Spec}C\) in an étale chart therefore maps surjectively and étale to \(X'\). The ring map \(\mathcal A(X)\to C\) is faithfully flat and hence injective, impossible with \(|C|<\kappa\).

The decisive convention requires **all rings considered** to have spectrum isomorphic to an object of the chosen big site. Here \(\mathcal A(X)\) is already a ring of sections of the **input**. The printed proof explicitly uses it in the sentence assigning \(U'=\operatorname{Spec}(\mathcal A(U))\), with \(U=X\). Its cardinality excludes it from the proposed site under that convention. On a site accommodating the ring, the same sentence produces the split thickening itself. Thus this example exposes no error in the proof of 05ZT.

**Q4. The correction**

Enlargement is natural for the library’s broader inputs. Its enlarged-site conclusion alone gives a weaker location guarantee for data already accommodated by the original site, and its documentation also reports realization on a site containing the thickened charts. The source needs no additional rank bound.

05ZT | fails | reading | natural | The chapter’s ring convention already excludes the oversized section ring, and enlargement accommodates it when the formalization admits larger inputs.