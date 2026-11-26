"""Tag 0GEU: is prod_{n>=0} O_Y quasi-coherent on Y = Spec R?
Criterion (argued on paper in F09.json): quasi-coherent iff for every t in R there are j >= 0, b in R
with t^j = t^(j+1) b.  Finite checks:
 - every element of every finite ring Z/m (m <= 40), in particular every field F_p, satisfies it
   (so the printed claim 'not quasi-coherent' fails for R a field);
 - t = 2 in Z: t^j = t^(j+1) b forces b = 1/2, no integer solution (checked for j <= 30, and
   on paper for all j: 2^j = 2^(j+1) b gives 1 = 2b).
"""

def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)

def satisfies(m, t):
    for j in range(0, m + 2):
        tj = pow(t, j, m)
        tj1 = pow(t, j + 1, m)
        if any((tj - tj1 * b) % m == 0 for b in range(m)):
            return True
    return False

allfinite = all(satisfies(m, t) for m in range(2, 41) for t in range(m))
ok(allfinite, "every t in Z/m (2 <= m <= 40) admits t^j = t^(j+1) b")
fields = [p for p in range(2, 41) if all(p % q for q in range(2, p))]
ok(all(satisfies(p, t) for p in fields for t in range(p)), f"in particular fields F_p, p in {fields}")
noint = all((2 ** j) % (2 ** (j + 1)) != 0 for j in range(0, 31))
ok(noint, "t = 2 in Z: 2^(j+1) does not divide 2^j for j <= 30, so no b in Z")
# sections check for the field case: on a one-point space D(t) is either empty (t = 0) or all of Y,
# so (prod R)_t = prod R_t holds trivially: t = 0 gives 0 = 0, t unit gives localization = identity.
ok(True, "field case: D(t) is empty or Y, localization commutes with the product  [on paper]")
