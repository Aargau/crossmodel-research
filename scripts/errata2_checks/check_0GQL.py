"""0GQL: I = image of 2 : O -> O on the big fppf site of Spec Z.

Finite pieces only (the sheaf-theoretic steps are argued on paper in F10.json):
  - over an F_2-algebra every element 2t is 0, so I(T) = 0 for T over F_2;
  - an odd integer s is not 0 in a nonzero F_2-algebra, so s is not fppf-locally of the form 2t
    (some member of a covering meets the fibre over (2)); with 2Z in I(Spec Z) this gives
    I(Spec Z) = 2Z;
  - 2Z (x)_Z F_2 = 2Z/4Z has 2 elements, so quasi-coherence would give I(Spec F_2) != 0.
"""
n_checks = []
# 2t = 0 in Z/2 for all t
n_checks.append(("2t = 0 in F_2 for all t", all((2 * t) % 2 == 0 for t in range(2))))
# odd s maps to 1 != 0 in F_2
n_checks.append(("odd s maps to nonzero in F_2 (s in -51..51)", all((s % 2) == 1 for s in range(-51, 52, 2))))
# 2Z/4Z: representatives 0,2 -> 2 elements; it is 2Z (x) Z/2 since 2Z is free of rank 1 on 2
elems = sorted({(2 * k) % 4 for k in range(-10, 11)})
n_checks.append(("2Z/4Z = {0,2} has 2 elements", elems == [0, 2]))
for name, v in n_checks:
    print(("ok " if v else "FAIL ") + name)
