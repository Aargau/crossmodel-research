# Independent Mythos certificate for the endpoint hash at seven

A math-reader subagent returned the report below during the Claude Mythos 5.2 review of `packets/four-ap-independent-orchestration.md`. The packet SHA-256 was `bb4bbfb65a4a13cdc9c129b7a898df282eea6d4810ca4ecf71ed6fe00a3532ee`. The reader worked from the lead reviewer’s task prompt with no execution tools.

After that return, Codex extracted the Python block verbatim and ran it locally with `python -I -` on December 1, 2026. Every exact rational assertion passed. The numerical diagnostics gave a base of 6.156204863216738 and an entropy margin of 0.17857319379926562 bits. The hash of the extracted UTF-8 Python text, excluding its final newline, is `0b0c41765b5a51f2a5ad46a8cf1fd5302f8c90b0e918f12be618ddb3b3552b13`. These checks establish the finite inequalities used below. The reader’s analytic argument and interpretation of those inequalities follow in its own words.

---

# Verdict: the statement is TRUE, with one caveat on verification

**Caveat first.** I had no code-execution or file tool in this session, so nothing below is a "(C) computation I ran". All arithmetic is hand arithmetic, labelled (H). No scratch directory or file was created. An exact-rational replay script is at the end; it has not been executed. The proof inequalities have slack of 5% or more, apart from the outward-rounded 5-decimal boxes in H2 (the tightest, for mu_5 and mu_6, have about 1e-5 relative slack and were re-checked by hand); the script asserts all of them exactly. I found no unresolved inequality.

## Certificate

**Orbit notation.** For a symmetric law on S, write q_o for the per-triple probability on orbit o. Orbit sizes are 600:3, 510:6, 420:6, 411:3, 330:3, 321:6, 222:1.

**D1 (benchmark).** g(t) = Σ_{i=0..6} t^{i-2} is convex on t>0, and g'(t) = f(t)/t^3 with f(t) = 4t^6+3t^5+2t^4+t^3−t−2. Since f is convex on t≥0 with f(0)<0<f(1), it has a unique root t in (0,1). H(mu) = log2(s/t^2) = log2 Gamma, where s = 1+t+…+t^6.

**H1 (enclosure of t).** f(0.7678) = −0.000108521549 < 0. By convexity, f(0.76781) ≥ f(0.7678) + 1e-5·f'(0.7678) = −1.0852e-4 + 1.6007e-4 > 0. So t ∈ (0.7678, 0.76781).

**H2 (enclosure of mu).** s ∈ [3.62918, 3.62929], and mu_i ∈ [t_lo^i/s_hi, t_hi^i/s_lo] gives:

| i | mu_i lower | mu_i upper |
|---|---|---|
| 0 | 0.27553 | 0.27555 |
| 1 | 0.21155 | 0.21157 |
| 2 | 0.16243 | 0.16245 |
| 3 | 0.12471 | 0.12473 |
| 4 | 0.09575 | 0.09577 |
| 5 | 0.07352 | 0.07353 |
| 6 | 0.05645 | 0.05646 |

**D2 (all symmetric laws with marginal mu).** The marginal equations are:
- mu_6 = q600
- mu_5 = 2·q510
- mu_4 = 2·q420 + q411
- mu_3 = 2·q330 + 2·q321
- mu_2 = 2·q420 + 2·q321 + q222
- mu_1 = 2·q510 + 2·q411 + 2·q321
- mu_0 = 2·q600 + 2·q510 + 2·q420 + q330

The last is implied by the others plus mean = 2. With y = q411 the solution set is a segment:
- q600 = mu_6, q510 = mu_5/2
- q420 = (mu_4 − y)/2
- q321 = A − y, with A = (mu_1 − mu_5)/2
- q330 = y + B, with B = (mu_3 − mu_1 + mu_5)/2
- q222 = 3y + C, with C = mu_2 − mu_4 − mu_1 + mu_5

From H2: A ∈ [0.06901, 0.069025], B ∈ [−0.00667, −0.006645], C ∈ [−0.07139, −0.07132]. The law is strictly positive exactly for y ∈ (−C/3, A) ≈ (0.02379, 0.06902), which is nonempty.

**D3 (product form is one equation).** The seven orbit count-vectors in R^7 have rank 6. The only left relation is n411 + n330 + n222 = n420 + 2·n321. Hence a positive symmetric law equals P_phi for some positive phi if and only if q411·q330·q222 = q420·q321².

**D4 (existence, uniqueness, positivity — item (a)).** Define h(y) = ln[y(y+B)(3y+C)] − ln[(mu_4−y)/2·(A−y)²]. It is strictly increasing on (−C/3, A), tends to −∞ at the left end and +∞ at the right end. So there is exactly one root y*. By D3 the corresponding law P* is P_{phi*} with phi* > 0, all 28 entries positive, and nu_{phi*} = mu exactly.

**H3 (enclosure of y*), using only the H2 boxes.**
- At y = 0.0349: LHS ≤ 0.0349·0.028255·0.03338 = 3.2917e-5, and RHS ≥ 0.030425·0.03411² = 3.5399e-5, so h < 0.
- At y = 0.0355: LHS ≥ 0.0355·0.02883·0.03511 = 3.5933e-5, and RHS ≤ 0.030135·0.033525² = 3.3870e-5, so h > 0.
- Hence y* ∈ (0.0349, 0.0355), and every q is at least 0.028 > 0.

**D5 (optimality — item (b)).** For any law Q on S with the same three marginals as P_phi, Σ_S Q·log P_phi depends only on the marginals. So H(Q) = H(P_phi) − D(Q‖P_phi) ≤ H(P_phi), with equality only at Q = P_phi, and Q need not be symmetric. Applied to phi* this gives maximality among all laws with marginals (mu, mu, mu). Applied to each rational phi it gives maximality for its own marginals.

**D6 (fourth-digit map).** D ≡ 3a + 5c + 5 (mod 7). Each value of D has four triples in its fibre:
- eta_0 = q600 + q411 + q222 + q330
- eta_1 = eta_6 = q420 + q510 + q330 + q411
- eta_2 = eta_5 = q510 + 2·q321 + q600
- eta_3 = eta_4 = q510 + 2·q420 + q321

**H4 (strict inequality with rigorous margin — item (c)).** From H2 and H3:
- eta*_0 ≤ 0.155995
- eta*_1 ≤ 0.131255
- eta*_2 ≤ 0.161475
- eta*_3 ≤ 0.13176

Then Σ eta*_i² ≤ 0.14566 < 0.1457. Shannon entropy is at least collision entropy, so 2^{H(eta*)} ≥ 1/0.1457 > 6.863. Taking t = 3/4 in the benchmark gives Gamma ≤ 14197/2304 < 6.162. Therefore 2^{H(eta*)} > 6.863 > 6.162 > Gamma = 2^{H(mu)}. The margin is at least log2(1.1138) > 0.15 bits, since 1.1138^20 > 8.

Majorization also holds, as an independent second proof. Top-k sums of eta* are at most 0.1615, 0.3230, 0.4790, 0.6108, 0.7425, 0.8738. Top-k sums of mu are at least 0.2755, 0.4870, 0.6495, 0.7742, 0.8699, 0.9434. So mu strictly majorizes eta*, and strict Schur-concavity gives H(eta*) > H(mu).

**D7 (order of limits — item (d)).** G(phi) = H(eta_phi) − H(nu_phi) is continuous on the positive orthant, and G(phi*) > 0 strictly. So G > 0 on an open neighbourhood U of phi*. Choose rational phi^(k) ∈ U with phi^(k) → phi*. For each fixed k:
- the joint law is rational (fact 1);
- it is entropy-maximal for its own marginals by D5 (fact 2);
- the hypothesis H(eta) ≥ H(nu) holds.

The theorem, applied as a black box at each fixed k, gives L_7 ≥ 2^{H(nu_{phi^(k)})}. L_7 does not depend on k and the right side tends to 2^{H(mu)} = Gamma, so L_7 ≥ Gamma. Strictness in (c) is used only to make the hypothesis an open condition that survives rational perturbation; with equality at phi* the approximants could fail it. No exchange with the n → ∞ limit inside the theorem occurs.

## Numerical values (item (e))

These are hand-computed; the last digit may be off by a unit or two.

- t = 0.7678067797
- Gamma = 6.156204863
- H(mu) = 2.622041242 bits
- H(eta*) = 2.800614436 bits
- margin = 0.178573194 bits

| i | mu_i | eta*_i | phi*_i (phi_0 = phi_6 = 1) |
|---|---|---|---|
| 0 | 0.2755389830 | 0.154583304 | 1 |
| 1 | 0.2115606992 | 0.130830363 | 0.993030535 |
| 2 | 0.1624377392 | 0.160793852 | 0.847200752 |
| 3 | 0.1247207974 | 0.131084133 | 0.711415526 |
| 4 | 0.0957614738 | 0.131084133 | 0.632817524 |
| 5 | 0.0735263088 | 0.160793852 | 0.655775910 |
| 6 | 0.0564539984 | 0.130830363 | 1 |

With this normalization Z = 17.7135372, and y* = 0.03522884542.

| orbit | per-triple q | orbit mass |
|---|---|---|
| 600 | 0.0564539984 | 0.169361995 |
| 510 | 0.0367631544 | 0.220578927 |
| 420 | 0.0302663142 | 0.181597885 |
| 411 | 0.0352288454 | 0.105686536 |
| 330 | 0.0285720489 | 0.085716147 |
| 321 | 0.0337883498 | 0.202730099 |
| 222 | 0.0343284112 | 0.034328411 |

**Cross-check for the potential (100,99,85,71,63,66,100), exact integers (H).**
- Z = 17697004
- Z·nu = (4881900, 3736656, 2880055, 2203130, 1688463, 1306800, 1000000)
- Z·eta = (2735688, 2310463, 2848330, 2321865, 2321865, 2848330, 2310463)

Rough hand estimates from these reproduce the known 2^{H(nu)} ≈ 6.15619 and margin ≈ 0.1785. The integer potential is 100·phi* rounded to integers, which supports both the D-map and phi*.

## Replay script (not executed, not saved to disk)

```python
from fractions import Fraction as F
from math import log2
f=lambda t:4*t**6+3*t**5+2*t**4+t**3-t-2
s=lambda t:sum(t**i for i in range(7))
tl,th=F(7678,10000),F(76781,100000)
assert f(tl)<0<f(th)
assert s(F(3,4))/F(3,4)**2==F(14197,2304)
box=[(27553,27555),(21155,21157),(16243,16245),(12471,12473),(9575,9577),(7352,7353),(5645,5646)]
L=[F(a,10**5) for a,_ in box]; U=[F(b,10**5) for _,b in box]
assert all(L[i]<=tl**i/s(th) and th**i/s(tl)<=U[i] for i in range(7))
Al,Au=(L[1]-U[5])/2,(U[1]-L[5])/2
Bl,Bu=(L[3]-U[1]+L[5])/2,(U[3]-L[1]+U[5])/2
Cl,Cu=L[2]-U[4]-U[1]+L[5],U[2]-L[4]-L[1]+U[5]
y1,y2=F(349,10**4),F(355,10**4)
assert y1+Bl>0 and 3*y1+Cl>0 and Al-y2>0 and L[4]-y2>0
assert y1*(y1+Bu)*(3*y1+Cu)<(L[4]-y1)/2*(Al-y1)**2
assert y2*(y2+Bl)*(3*y2+Cl)>(U[4]-y2)/2*(Au-y2)**2
e=[U[6]+Bu+Cu+5*y2,(U[4]+U[5])/2+Bu+F(3,2)*y2,U[5]/2+U[6]+2*Au-2*y1,U[5]/2+U[4]+Au-2*y1]
ub=[e[0],e[1],e[2],e[3],e[3],e[2],e[1]]
assert sum(x*x for x in ub)<F(1457,10**4)<F(2304,14197)
assert (F(2304,14197)/F(1457,10**4))**20>8
srt=sorted(ub,reverse=True)
assert all(sum(srt[:k])<sum(L[:k]) for k in range(1,7))
S=[(a,b,6-a-b) for a in range(7) for b in range(7-a)]
D=lambda a,b,c:(3*(c+1)-a)*4%7
phi=[100,99,85,71,63,66,100]; nu=[0]*7; eta=[0]*7
for a,b,c in S:
    w=phi[a]*phi[b]*phi[c]; nu[a]+=w; eta[D(a,b,c)]+=w
print(sum(nu),nu,eta)
# float guide for the digits in (e)
lo,hi=0.7,0.8
for _ in range(200):
    m=(lo+hi)/2; lo,hi=(m,hi) if f(m)<0 else (lo,m)
t=lo; mu=[t**i/s(t) for i in range(7)]
A=(mu[1]-mu[5])/2; B=(mu[3]-mu[1]+mu[5])/2; C=mu[2]-mu[4]-mu[1]+mu[5]
h=lambda y:y*(y+B)*(3*y+C)-(mu[4]-y)/2*(A-y)**2
lo,hi=0.0349,0.0355
for _ in range(200):
    m=(lo+hi)/2; lo,hi=(m,hi) if h(m)<0 else (lo,m)
y=lo
q={'600':mu[6],'510':mu[5]/2,'420':(mu[4]-y)/2,'411':y,'330':y+B,'321':A-y,'222':3*y+C}
et=[0]*7
for a,b,c in S: et[D(a,b,c)]+=q[''.join(map(str,sorted((a,b,c),reverse=True)))]
H=lambda p:-sum(x*log2(x) for x in p)
print(t,s(t)/t**2,mu,q,et,H(mu),H(et),H(et)-H(mu))
```

## Tools and what I could not check

- **Tools:** none (no shell, no file access). Everything is deduction plus hand arithmetic.
- **Not machine-verified:** every (H) step, and the 9–10 digit values in (e). The script's assertions are the exact-rational replay of H1–H4.
- **Not done:** the optional p = 11 and p = 13 numerics, which are infeasible by hand.
- **Taken as given:** the theorem itself and the facts stated in the BENCHMARK paragraph (I only re-derived H(mu) = log2 Gamma and uniqueness of t).
