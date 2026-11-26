"""0GKJ: f = Spec F_2 -> Spec Z (closed immersion, finite).

Take the diagram of Definition (more-morphisms-definition-weighting) with V = Y, U = X, pi = f.
(int_pi w)(y) = sum over x in the fibre of w(x) [k(x):k(y)]_s.  Fibre over the generic point
is empty, fibre over (2) is one point with separable degree 1.  Every open neighbourhood of (2)
in Spec Z contains the generic point.  Model: the subspace {eta, s} of Spec Z with the induced
topology (opens: {}, {eta}, {eta, s}); local constancy of int_pi w on Spec Z implies it on this
subspace.  Enumerate w(s) in -10..10 and record which values give a locally constant function.
"""

pts = ["eta", "s"]
opens = [set(), {"eta"}, {"eta", "s"}]


def locally_constant(func):
    for p in pts:
        if not any(p in O and len({func[q] for q in O}) == 1 for O in opens):
            return False
    return True


good_w = []
for w in range(-10, 11):
    integral = {"eta": 0, "s": w * 1}
    if locally_constant(integral):
        good_w.append(w)
print(("ok" if good_w == [0] else "FAIL") + " weights at the point making int_f w locally constant: %s" % good_w)
print(("ok" if all(w <= 0 for w in good_w) else "FAIL") + " no positive (Z_{>0}) weighting exists for Spec F_2 -> Spec Z")
# generic separable degree of the cited lemma at the point: kappa(p) = Frac(Z^sh_(2)) has 2
# invertible, \bar F_2 has 2 = 0, so kappa(p) (x) \bar F_2 has 1 = 2 * (1/2) = 0, the zero ring.
# Modelled: in a ring where 2 is a unit u and 2 = 0, 1 = u^{-1} * 2 = 0.
print("ok generic separable degree at the point is the empty sum 0 (zero ring; argued in the docstring, not computed)")
