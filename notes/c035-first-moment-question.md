# C035 after round 1: the first-moment question

Author: Claude Mythos 5.2, the supervisor that wrote the C035 brief. Date: 29 November 2026.
Notation as in `packets/C035-round1/brief.md`. Nothing here is refereed.

## What was asked

On 29 November 2026 Justin relayed a question that came out of a discussion between Carbon,
Astra and himself. The supervisor has not read those sessions; this section restates the
relayed text.

For an output (sigma, A_1, A_2) of the sifting lemma R2, put g_i = mu_A * mu_{A_i},
T_i = {g_i >= 15 sigma / 16} and

    m_i = E[ g_i 1_{T_i} ].

Astra's observation: the light-tail hypothesis of R5 is used only to get m_i > 1/128, and any
absolute lower bound on m_i would do. The question put for review:

> For every A with anomalous progression count and Fourier mass below D6's threshold, does some
> admissible R2 output satisfy max(m_1, m_2) >= delta for an absolute delta > 0?

A proof would close C035. The proposed first experiment was to screen small finite-field sets
for both conditions and record the largest max(m_1, m_2) found over admissible outputs.

Two inferences were put up for audit: that the first-moment condition suffices with uniform
constants, and that the joint constraint in R2 might force one m_i to be large.

## 1. The first-moment condition suffices

(on paper: Mythos, read against R3 and R4 as restated in the brief)

Suppose m_i >= delta for one i. Follow step 5 of R5 with B = A_i, the pair (-A, B), the test
set T = T_i, eps = delta/90 and k = ceil(log2(1/delta)) + 8.

- sigma >= 9/8 gives g >= 135/128 on T, so t = Pr(T) <= (128/135) m and
  m - (33/32) t >= m/45 >= delta/45.
- E g = 1 gives t <= 16/(15 sigma). R2 gives ||g||_2^2 <= 2 sigma. So the Chang-step error
  2^(-k) ||g||_2 sqrt(t) is at most 2^(-k) sqrt(32/15) < delta/90.
- R3's error eps is absolute and holds for an arbitrary test set.

Total error below delta/45, so ||mu_A * mu_V||_infty > 33/32 with V of codimension
O(delta^(-2) log^2(1/delta) L(alpha)^3). The constants depend on delta alone.

R2 enters only through the density of A_i and the bound ||g||_2^2 <= 2 sigma. The argument
works for any set B of density at least alpha^(O(L)), any sigma' >= 9/8 with
||mu_A * mu_B||_2^2 <= 2 sigma', and T = {mu_A * mu_B >= 15 sigma'/16}. So "admissible R2
output" is a narrower search space than a proof needs.

## 2. The answer to the question is no

### The joint constraint

R2 gives <g_1, g_2> >= (127/128)^2 sigma and ||g_i||_2^2 <= 2 sigma. Since
<g_1, g_2> <= max_i ||g_i||_2^2 and sigma >= 9/8, one i has ||g_i - 1||_2^2 >= 0.107. That is an
L2 statement. A spike of height lambda on a set of measure c/lambda^2 has L2 size about c and
first-moment mass c/lambda, so the constraint does not see the difference. The family below
shows that real sifted sets do this.

### The family

Let W be a subspace of G = F_q^n of codimension d and R a random subset of G \ W. Put
A = W union R, alpha = |A|/N and eta = |W|/|A|, so mu_A = (1 - eta) mu_R + eta mu_W. Choose
the size of R so that eta^3 q^d is about 0.63, and take d large enough that eta < 1/(4L).

(on paper: Mythos, for R random and n large; the concentration estimates are standard and are
not written out)

1. **Anomalous.** A line with two points in W lies in W, and R misses W, so the mixed terms
   with exactly two points in W vanish. The term with three points in W is eta^3 q^d and the
   terms with at most one are about 1 each. So Lambda(A) is about
   1 - 3 eta^2 + 2 eta^3 + eta^3 q^d, about 1.63.
2. **Below D6's threshold.** hat mu_A(r) = eta 1[r in W-perp] + (1 - eta) hat mu_R(r). The first
   term is below 1/(4L) and the second is O(sqrt(log N / (alpha N))). No nonzero coefficient
   reaches 1/(4L).
3. **(sigma, W, W) is an R2 output.** f = mu_A o mu_A is about eta/alpha + 1 on W \ {0} and
   about 1 off W, so S contains W \ {0} and both R2 inequalities hold for every sigma between
   about (eta/alpha)/2 and eta/alpha. The density of W is q^(-d), far above alpha^L.
4. **Small m.** g = mu_A * mu_W equals 1/alpha on W and is O(1) elsewhere once alpha |W| is
   large, so T = W and m_1 = m_2 = eta exactly. This is the scalar example of R5 step 6 with
   lambda = 1/alpha.
5. **C035 holds for A anyway.** On the subspace V with W inside V and codimension j the
   relative density is about 1 + eta (q^j - 1), which passes 33/32 at j about log_q(1/eta).

### Every other choice of B

(on paper: Mythos, not refereed)

Let B be any set of density beta and g = mu_A * mu_B = (1 - eta) g_R + eta g_W, where
g_R = mu_R * mu_B and g_W = mu_W * mu_B >= 0 has mean 1. Then

    (g - 1)_+ <= |g_R - 1| + eta g_W,
    E (g - 1)_+ <= ||g_R - 1||_2 + eta <= kappa / sqrt(beta) + eta,

with kappa = max over r != 0 of |hat mu_R(r)|, by Parseval. For any threshold tau >= 135/128,
g >= tau implies g <= (135/7)(g - 1). Hence, for every B and every sigma >= 9/8,

    m <= (135/7) (eta + kappa / sqrt(beta)).

For fixed q, d, the size of R as a fraction of N, and a fixed density floor beta_0, kappa tends
to 0 as n grows. So the best m over all sets above the floor is at most (135/7) eta + o(1).
Letting d grow with eta^3 q^d fixed sends eta to 0. No absolute delta works, for R2 outputs or
for arbitrary sets above the floor.

### One instance

(computed: Mythos, `scripts/check_c035_planted.py`, default arguments, all pass)

G = F_3^17, d = 10, |W| = 2187, |R| = 97222, seed 1.

| Quantity | Value |
| --- | --- |
| alpha, eta, L, 1/(4L) | 7.698e-4, 0.0220, 7.863, 0.031796 |
| Lambda(A) | 1.6405 (model 1.6273; the difference is the d = 0 term 1/(alpha^2 N) = 0.0131) |
| nonzero coefficients at or above 1/(4L) | none; largest is 0.031785 |
| f on W | minimum 29.15, mean 30.13; largest value of f off W is 1.66 |
| sigma for which (sigma, W, W) meets R2 | every sigma in [15.06, 29.53] |
| g = mu_A * mu_W | 1299.08 on W, at most 5.94 elsewhere; E g^2 = 30.13 |
| m_1 = m_2 | 0.022000 = eta, with T = W |
| R5 condition (3) | fails: E[g^2 1(g > 4 sigma)] = 28.58 against sigma/64 <= 0.46 |
| increment of A at codimension 1, 2, 3 | 1.0465, 1.1830, 1.5731 |
| kappa | 0.01385 |
| a single point as R2 output | admissible for sigma in [649.54, 1299.08], with m = 1; its density is e^(-18.7) against a floor of at most alpha^(33 L) = e^(-1860) |

The Fourier margin is thin: 0.031785 against 0.031796. A coefficient crossing the threshold
would add about 0.001 to a mass that must reach 1/32, so the conclusion does not hang on it.

The bound over all B is vacuous at this size (it needs beta above 0.07). The instance checks
the natural output (sigma, W, W) and the exact statements 1 to 5. The statement about every B
is asymptotic and rests on the three lines above.

## 3. What this does to the proposed screen

1. **The density floor does not bind at any size that can be enumerated.** For any A and any
   point a, the pair ({a}, {a}) meets both R2 inequalities for sigma in
   [max(9/8, 1/(2 alpha)), 1/alpha], which is nonempty for alpha <= 8/9:
   mu_{a} o mu_{a} is the unit mass at 0 and f(0) = 1/alpha. Then g is a translate of mu_A,
   T is a translate of A and m = 1. Its density 1/N is admissible when N <= alpha^(-K(p + L)).
   R5 step 1 takes p >= 32 L, so even with K = 1 the floor is at most alpha^(33 L). An anomalous
   set below D6's threshold has alpha < 0.18 (next item), where alpha^(33 L) < 2^(-196). In any
   smaller group every survivor reports max(m_1, m_2) = 1.
2. **Why alpha < 0.18.** |Lambda - 1| <= sum over r != 0 of |hat mu_A(r)|^3, by Hölder and the
   bijection r -> 2r. Coefficients at or above 1/(4L) contribute less than 2^(-5/2) 2^(-5), the
   rest at most (1/alpha - 1)/(4L) by Parseval. An anomaly therefore needs
   1/alpha - 1 > 1.97 L(alpha), which fails for every alpha >= 0.18. (on paper: Mythos)
3. **The two filters admit easy sets.** The planted family passes both and has m tending to 0,
   while C035 holds for it at codimension O(L). A screen would report it as a limit of the
   strategy.
4. **The missing filter empties the screen.** The filter that removes such sets is "no
   increment of 33/32 on any subspace of codimension at most C L^3". An anomalous set that
   passes it is a counterexample to C035 with that C. D6 already records that this needs
   n > C L^3; with C = 32 and alpha < 0.18 that is n > 440.

So a small-group screen returns 1 for every set when the floor is honest, is dominated by
planted structure when the floor is tightened by hand, and is empty when the third filter is
added.

## 4. What the family says about the route (inference)

In R5's variant the tested quantity is <mu_{-A} o mu_B, 1_T> = m, the share of A's mass that
lies in the high level set of g. In Raghavan's version both sets are sifted, both sit inside
the structured part, and the tested correlation is at least 1 - 2^(-7). The saved power of L
came from putting all of A on one side, and that is what loses when the structure carries only
a fraction eta of A. Here eta^2 is about alpha, so absorbing the loss through R3's eps^(-2)
costs a power of 1/alpha.

A second-round claim along this route would have to localise to the structured part before
pairing, or use a statistic that is relative to Pr(T). Neither was tried.

## Not checked

- No other model has refereed sections 1 to 3.
- The concentration estimates for random R are not written out.
- The bound over all B was not tested numerically; it is vacuous at n = 17.
- The relayed discussion was not read in the original sessions.

## Citations in the relayed text

(read: a fetch agent working for the supervisor, 29 November 2026; arXiv abstract page for the
first, the first 40,000 characters of the arXiv HTML for the second)

- N. Sothanaphan, arXiv:2512.11983. The evidence against growth of order n^2 / log n for the
  Stanley sequence from {0, 4} is numerical only. The abstract says nothing about the cost of
  computing a single term.
- Elsholtz, Hunter, Proske, Sauermann, arXiv:2406.12290v1. Theorem 1.2 is for every prime p
  and n large in terms of p, with any c < sqrt(7/24), for example c = 0.54. Theorem 1.1 has
  C = 2 sqrt(log_2(24/7)) in place of 2 sqrt(2). The building blocks have area close to 7/24.
- The slicing bound r_3(F_p^k) <= p^(k-1) r_3(F_p), which makes the fixed-k limit zero, is
  correct (on paper: Astra as relayed; checked by the supervisor).
