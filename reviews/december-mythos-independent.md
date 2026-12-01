# Review of the two manuscripts and the exact benchmark at seven

**Bottom line.** No invalid step was found in either manuscript, and the endpoint-hash construction does attain the three-colour benchmark at seven: L_7 ≥ Γ_{7,3} ≈ 6.15620. Nothing was machine-run and no source was opened: neither I nor any of the three readers had code execution or web access. Every check below is hand deduction or hand arithmetic.

**Labels.** [direct] = I verified it by hand myself. [relayed] = a delegate's hand work that I did not fully redo. [not replayed] = needs a machine run. [memory] = literature recalled, not opened.

## Delegates used

| Reader | Material given | Tools it reported |
|---|---|---|
| math-reader A | §1–§4, App. A, B, D (matching paper) | none (no code, no web) |
| math-reader B | App. C and both scripts (subrank paper) | none |
| math-reader C | the seven problem, stated neutrally | none |

- None was given my conclusions.
- I ran no challenge round. The three reads and my own agreed on every overlapping number, and a second round without a runtime could not add the missing machine replays.

## Paper 1: four-coloured matchings

### Verdicts

- **Hashing (§2), proved** [direct; A concurs]. Steps 1–6 are correct, including the integer equality on U, the degree counts, survival ⇔ A=C∈B, the collision cases and the order of limits.
- **Norm transfer (App. B), proved given Lovász–Sauermann** [direct; A concurs]. The retention probability, the converse d/x∈{z, z̄}, the pruning of vx, the nonvanishing of norms and the shell disjointness all check.
  - The form of the Lovász–Sauermann error term is [memory]. If it is only o(n), write exp(−o(m)); the finite inequality is unaffected.
- **Five (App. A), proved: L_5 ≥ Γ_{5,3} ≈ 4.4616** [direct; A concurs]. Every interval, the orbit table, max η < .22 (actual bound .2198, tight but valid) and the cubing check hold.
- **Checkpoints (§3, App. D).**
  - Rows 1 and 2: exact vectors and strict majorization [direct]. Row 2 has Z = 17697004 and differences 2033570, 2921896, 3066263, 2947528, 2314126, 1310463, 0.
  - Rows 3 and 4: strict majorization [relayed; I spot-checked several ν entries, one η entry and both totals].
  - Table decimals agree to about 8 digits by hand [relayed]; the ninth decimal and the verifier's output are [not replayed].
  - The verifier's logic is sound [direct]. Its p=11 norm assertion is tight (about 9.300991 against 9.301) [relayed].

### Answers to the questions in §3

- Strict Schur concavity does certify H(η) > H(ν). It gives the sign only, which is all the theorem needs.
- No optimality of the potential is ever used, because step 1 is an identity for every positive φ. Verification is exact integer vectors plus majorization.
- A limiting step is needed to reach Γ_{p,3}, since the optimal marginal is irrational. The checkpoints alone give L_7 > 6.15618, L_11 > 9.5335 and L_13 > 11.2198, each below Γ_{p,3}.

### Wording corrections (no mathematical defect)

1. **Partition-rank conventions.** M_p(n) ≤ D_rank(n) does not follow. Constant rows and cross-column repeated entries sit at unprescribed positions, so the restriction need not be diagonal. Replace with: "M_p(n) ≤ F(n) ≤ p^n and D_rank(n) ≤ F(n) ≤ D_rank(n+1), hence M_p(n−1) ≤ D_rank(n); both minima have growth rate at least L_p, over any fixed field."
2. **Step 6.** State the deletion rule explicitly: delete a candidate if another surviving edge of U shares one of its first three vertices, or another surviving candidate of V shares its fourth word. This gives injectivity of all four columns.
3. **Theorem.** The same proof with log₂ q = n(h − min(s, s₄) + ε) gives L_p ≥ 2^{min(H(ν), H(η))} unconditionally.
4. **Projections.**
   - A family with more than Γ_{p,3}^n rows has a mixed triple in each of the four projections, and its completion lies outside the omitted column.
   - At p=5 the affine position maps transfer the subclass rate Γ_{5,3} to every projection.
   - For p>5 only t ↦ 3−t is available, so projections (0,1,3) and (0,2,3) have only the upper bound.

### Manuscript plan

- **Headline.** L_p ≥ √(pΓ_{p,4}) for all primes p ≥ 5, and L_p ≥ Γ_{p,3} for p = 5 and 7. The latter is optimal among families with a clean three-term projection (any projection at 5; (0,1,2) or (1,2,3) at 7).
- **Do not claim.** A determination of L_p (no upper bound below p is known), a single-set 4-AP-free construction, or anything about linear subrank.
- **Abstract.** We study families of four-term progressions in F_p^n whose four columns are injective and support no further progression, with growth rate L_p. A norm-shell lift of the Lovász–Sauermann four-coloured sum-free families gives L_p ≥ √(pΓ_{p,4}) for every prime p ≥ 5. The Kleinberg–Sawin–Speyer endpoint hash with a fourth-column collision count gives L_p ≥ 2^{min(H(ν), H(η))} for every positive rational potential. This equals the three-colour benchmark Γ_{p,3} at p = 5 and 7, and exact rational certificates come within 10⁻⁴ of it at 11 and 13. The bounds transfer to partition rank of 4-AP tensors under both conventions.
- **Theorem.**
  - (A) M_p(m) ≥ (pΓ_{p,4})^{m/2} e^{−o(m)}.
  - (B) L_p ≥ 2^{min(H(ν_φ), H(η_φ))}.
  - (C) L_5 ≥ Γ_{5,3}, L_7 ≥ Γ_{7,3}, L_11 > 9.5335, L_13 > 11.2198.
  - (D) F(n) ≥ M_p(n) and D_rank(n) ≥ M_p(n−1).
- **Prior-art collision** [memory; no search possible].
  - Kleinberg–Sawin–Speyer, arXiv:1607.00047: steps 2–6 on three columns are their construction.
  - Pebody and Norin proved existence of the optimal symmetric law for all p; neither is cited.
  - Only the fourth-column entropy condition is a candidate novelty.
  - For App. B: Lin–Wolf (2010), after Rankin, used quadratic values along progressions for k-AP-free sets.
- **Uninspected dependency.** "Karingula–Lovett, arXiv 2609.27044" postdates my knowledge and could not be opened. It is not load-bearing, since tagging is proved directly above.
- **Most valuable question.** Does H(η*) ≥ H(μ) (or μ ≻ η*) hold at the optimizer for every prime p ≥ 11? That would give L_p ≥ Γ_{p,3} for all p.

## Paper 2: asymptotic linear subrank

### Verdicts

- **Uniform large-prime argument, proved** [direct; B concurs]. The zeros lemma, the continuum density, the marginal repair and the Gram identity all check.
  - C ≤ 16552/10491 holds; C ≈ 1.5700 by hand, so C³/4 ≈ 0.967, a 3% margin.
  - p_0 is ineffective: the earliest non-quantitative step is the compactness proof of "‖f‖ ≤ M‖Gf‖".
- **Characteristic hypothesis, essential.** The Vandermonde change of basis and the vanishing power sums need char K = p. Over ℂ the Fourier transform sends T_L to a tensor of the same four-form type, so the argument says nothing there.
- **Hypergraph theorem, unverified dependency** [memory].
  - The form used is the conservative reading and reproduces Strassen's bound at k=3. The three entropy bounds and R_0 = (p⁴+p²)/2 are correct [direct].
  - The exact statement and the pairing "Theorem 1.2.4 / arXiv:1609.07476" must be checked against the source.
- **Lifting, proved** [direct]. The degree-class pigeonhole excludes off-slice support, and the upper bound p is correct.
- **Finite checks.** Both scripts compute what the text needs [direct code review].
  - A common potential is legitimate because the Klein four-group acts on the support transitively on legs, and the script verifies each leg anyway.
  - p=5 was worked independently by me and by B with identical results: 6 missing points, support 79, R = 281, short ≈ 0.8195, long ≈ 0.5740.
  - Primes 7–101 are [not replayed].

### Corrections of scope

- **Prime.** The theorem holds for p ≥ p_0 (unspecified) and all forms. The finite claim covers AP forms at 5–101 only, with nothing claimed for AP primes between 101 and p_0.
  - Projectively equivalent quadruples are also covered, which is every quadruple at p=5 but not the cross-ratio class {3,5} at p=7 [relayed].
- **Text.** The inequality p·R_0²·c³ ≤ 1 fails at p=5 (≈ 1.096). The text should say the finite certificate uses the true pair count R, not R_0.
- **Model.** This is subrank under independent linear maps after a basis change. It yields no matching in F_p^n, no 4-AP-free set, and no bound on F(n), which ranges over all coefficient patterns.

### Manuscript plan

- **Abstract.** For four pairwise independent linear forms in two variables over F_p and any field K of characteristic p, the tensor T_L has asymptotic subrank exactly p for all p beyond an absolute, ineffective threshold. For the progression forms the same is certified at the primes 5 to 101 by exact computation. The proof degenerates to the bottom degree slice, bounds its missing coefficients by O(p^{5/3}) per digit, builds a uniform-marginal law with collision constant C < 4^{1/3}, and applies the Christandl–Vrana–Zuiddam tight-hypergraph bound. Restriction-monotone methods applied to this tensor in characteristic p therefore give no exponential saving.
- **Theorem.** As claimed, with "absolute but ineffective p_0", "char K = p", and the finite statement restricted as above.
- **Prior-art collision** [memory]. Arunachalam–Vrana–Zuiddam, arXiv:1905.03148, uses the same template (a uniform-marginal law plus rank-by-rank counting) for balanced binary strings. That the Croot–Lev–Pach degree count is trivial for 4-APs is folklore. I recall no prior statement of full asymptotic subrank for these tensors.
- **Most valuable question.** What is the asymptotic subrank of the 4-AP tensor over ℂ or in characteristic ≠ p? Second: can the zeros lemma be made quantitative enough to bring p_0 down to 101?

## Seven: proved, L_7 ≥ Γ_{7,3}

My derivation and reader C's were independent and agree to five digits; C also gave the collision-entropy device in step 4. No unresolved inequality remains.

1. **Root.** f(t) = 4t⁶+3t⁵+2t⁴+t³−t−2 has one sign change, f(.7678) ≈ −1.09·10⁻⁴ and f(.7679) ≈ +1.49·10⁻³. So t ≈ 0.7678068 and Γ_{7,3} ≈ 6.1562049.
2. **Positivity.** Symmetric laws with marginal μ form a segment in y, the per-triple mass on orbit 411:
   - q600 = μ6, q510 = μ5/2, q420 = (μ4−y)/2, q321 = A−y, q330 = y+B, q222 = 3y+C;
   - A = (μ1−μ5)/2, B = (μ3−μ1+μ5)/2, C = μ2−μ4−μ1+μ5;
   - all masses are positive exactly for y in about (.0238, .0690).
3. **Optimality.** Such a law is of product form exactly when q411·q330·q222 = q420·q321², since the orbit count matrix has rank 6. The log-ratio is strictly increasing with limits ∓∞, so there is a unique y*. With the interval data, the sign is negative at .0345 and positive at .0360, each with about 14% slack; y* ≈ .0352288. The KL identity then makes this law entropy-maximal among all joint laws with margins (μ, μ, μ), and each rational φ is maximal for its own margins.
4. **Fourth entropy.** With D = 3a+5c+5 mod 7:
   - η0 = μ6+B+C+5y, η1 = η6 = (μ4+μ5)/2+B+3y/2, η2 = η5 = μ5/2+μ6+2A−2y, η3 = η4 = μ5/2+μ4+A−2y;
   - interval bounds give Ση*² < 3/20, so 2^{H(η*)} > 20/3 > 14197/2304 = Z(¾)(¾)⁻² ≥ Γ_{7,3};
   - independently, μ strictly majorizes η*: top-k sums of η* are at most .163, .325, .484, .617, .749, .881, against at least .275, .486, .649, .774, .869, .943 for μ.
   - The actual margin is about 0.17857 bits.
5. **Limits.** H(η_φ) − H(ν_φ) is continuous and strictly positive at φ*, so it stays positive at rational φ^(k) → φ*. Apply the theorem at each fixed k (n → ∞, then ε → 0), then let k → ∞. L_7 does not depend on k, so L_7 ≥ lim 2^{H(ν_k)} = Γ_{7,3}.

Replay script (exact rationals; not executed in this session, each assertion evaluated by hand):

```python
from fractions import Fraction as F
f = lambda t: 4*t**6+3*t**5+2*t**4+t**3-t-2
s = lambda t: sum(t**i for i in range(7))
tl, th = F(7678, 10000), F(7679, 10000)
assert f(tl) < 0 < f(th)
L = [tl**i/s(th) for i in range(7)]; U = [th**i/s(tl) for i in range(7)]
Al, Au = (L[1]-U[5])/2, (U[1]-L[5])/2
Bl, Bu = (L[3]-U[1]+L[5])/2, (U[3]-L[1]+U[5])/2
Cl, Cu = L[2]-U[4]-U[1]+L[5], U[2]-L[4]-L[1]+U[5]
y1, y2 = F(345, 10**4), F(360, 10**4)
assert y1+Bl > 0 and 3*y1+Cl > 0 and Al-y2 > 0 and L[4]-y2 > 0
assert y1*(y1+Bu)*(3*y1+Cu) < (L[4]-y1)/2*(Al-y1)**2
assert y2*(y2+Bl)*(3*y2+Cl) > (U[4]-y2)/2*(Au-y2)**2
e = [U[6]+Bu+Cu+5*y2, (U[4]+U[5])/2+Bu+F(3, 2)*y2,
     U[5]/2+U[6]+2*Au-2*y1, U[5]/2+U[4]+Au-2*y1]
ub = sorted([e[0], e[1], e[1], e[2], e[2], e[3], e[3]], reverse=True)
assert sum(x*x for x in ub) < F(3, 20) and F(20, 3) > F(14197, 2304)
assert s(F(3, 4))/F(3, 4)**2 == F(14197, 2304)
assert all(sum(ub[:k]) < sum(L[:k]) for k in range(1, 7))
print("seven certificate passed")
```

For 11 and 13 the first unresolved inequality is H(η*) ≥ H(μ) at the exact optimizer, together with its positivity. The kernel is higher-dimensional there, so it needs a machine enclosure.

## What still needs a runtime or a library

- Run the App. D verifier (ninth decimals, rows 3–4, the tight p=11 norm assertion).
- Run both subrank scripts for primes 7–101.
- Run the seven script above.
- Open the sources: the Lovász–Sauermann error term, the exact tight-hypergraph theorem, Naslund Lemma 11, the Blasiak et al. constant, and the Karingula–Lovett preprint.
