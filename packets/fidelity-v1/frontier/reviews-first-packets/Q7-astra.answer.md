**acceptable.** Declaration 4 states \((1)\leftrightarrow(2)\) and \((2)\leftrightarrow(3)\), which give the full equivalence. Declarations 1–3 include their attributed implications.

The `IsColimit` witness follows from the directed affine presentation. The coordinate ring of \(X\) is the filtered colimit of the coordinate rings of the \(X_i\), and filtered colimits of commutative rings are computed on underlying sets. The equation `p ≫ t = (Functor.const Iᵒᵖ).map f` ensures the presentation is over \(Y\).

For the singleton family indexed by `Unit`, `IsStandardVCovering` asks for exactly the displayed lift along an injective local map of valuation rings. An additional requirement such as finite residue degree would change clause (1) and the verdict.