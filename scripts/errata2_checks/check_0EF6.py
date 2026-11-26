"""Stacks 0EF6: the printed E_2 page H^p_T(H^p_{T'}(K)) versus H^p_T(H^q_{T'}(K)).
Test case: T = T' = Spec A (so H^0_T = id, H^i_T = 0 for i > 0 on every module), K = M[0], M != 0
(so H^0_{T'}(K) = M, H^q_{T'}(K) = 0 for q != 0). Model a module by its 'size' (0 or 1 = nonzero).
A first-quadrant E_2 page with columns p >= 0. d_r : E_r^{p,q} -> E_r^{p+r,q-r+1}.
Run: python -I -X utf8 check_0EF6.py"""
N = 8
def Hloc(i, size):            # H^i_{Spec A}(module of given size)
    return size if i == 0 else 0
def HK(q):                    # H^q_{T'}(M[0]) with T' = Spec A
    return 1 if q == 0 else 0
abut = {n: (1 if n == 0 else 0) for n in range(N)}   # H^n_{T cap T'}(K) = H^n(M[0])

def page(printed):
    return {(p, q): Hloc(p, HK(p if printed else q)) for p in range(N) for q in range(N)}

def e_infinity(E):
    # a term survives iff every differential in or out of it has zero source or target
    Einf = dict(E)
    for (p, q), v in E.items():
        if v == 0:
            continue
        for r in range(2, N):
            out_t = E.get((p + r, q - r + 1), 0)
            in_s = E.get((p - r, q + r - 1), 0)
            if out_t or in_s:
                Einf[(p, q)] = None   # undetermined
    return Einf

def consistent(E):
    Einf = e_infinity(E)
    if any(v is None for v in Einf.values()):
        return None
    for n in range(N - 1):
        tot = sum(Einf[(p, n - p)] for p in range(n + 1))
        if (tot > 0) != (abut[n] > 0):
            return False
    return True

printed = page(True)
fixed = page(False)
print(("ok  " if printed[(0, 1)] == 1 and printed[(0, 3)] == 1 else "FAIL") + " printed page has M at (p,q) = (0,q) for every q")
print(("ok  " if consistent(printed) is False else "FAIL") + " printed page is inconsistent with abutment H^n(M[0]) = 0 for n > 0 (no differential can kill column 0)")
print(("ok  " if consistent(fixed) is True else "FAIL") + " corrected page H^p_T(H^q_{T'}) is consistent with the abutment")
