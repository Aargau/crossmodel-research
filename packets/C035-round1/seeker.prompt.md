You are taking part in a mathematical research exercise. You have no tools and no network
access: work from this text and your own reasoning. Another participant receives the same claim
with a different role. Do not assume the claim is true, and do not assume it is false.

# The claim

**Setting.** q is a prime with q >= 3, n >= 1 is an integer, G = F_q^n and N = |G| = q^n.
Averages are normalised: E_x f(x) = (1/N) sum_{x in G} f(x). For real functions f, g on G:

    (f * g)(x) = E_y f(y) g(x - y)
    (f o g)(x) = E_y f(y) g(x + y)
    <f, g>     = E_x f(x) g(x)
    ||f||_p    = (E_x |f(x)|^p)^(1/p) for 1 <= p < infinity,   ||f||_infty = max_x |f(x)|

For a nonempty set A in G of density alpha = |A|/N, write mu_A = alpha^(-1) 1_A, so that
E_x mu_A(x) = 1. The same notation is used for a linear subspace V of G. For an integer c,
c.A = {c a : a in A}. L(alpha) = log(2/alpha). f = O(g) means f <= C g for an absolute
constant C.

The normalised count of three-term progressions in A is

    Lambda(A) = <mu_A * mu_A, mu_{2.A}> = alpha^(-3) Pr_{x,d}[ x, x+d and x+2d all lie in A ],

where x and d are independent and uniform on G, and d = 0 is included. Lambda = 1 is the value
expected of a random set of the same density.

**CLAIM.** There is an absolute constant C such that for every prime q >= 3, every integer
n >= 1 and every nonempty set A in G = F_q^n of density alpha, at least one of the following
holds.

1. |Lambda(A) - 1| <= 1/2.
2. There is a linear subspace V of G of codimension at most C L(alpha)^3 such that
   ||mu_A * mu_V||_infty >= 1 + 2^(-5).

Condition 2 says that on some coset x + V the relative density of A is at least
(1 + 2^(-5)) alpha.

# What is known

The same statement with L(alpha)^4 in place of L(alpha)^3 is Proposition 3.1 of R. Raghavan,
"Improved Bounds for 3-Progressions", arXiv:2603.27045 (version 3, May 2026). The claim asks
for one power of L(alpha) less. As far as the coordinator knows, the claim is open.

You may use any result in the published literature up to and including that paper, cited by
author and statement. The four statements below are the results the paper's proof of
Proposition 3.1 uses. They are restated in the notation above by the coordinator from a reading
of the paper. They are not verbatim. If one looks wrong to you, say so instead of relying on it.

**R1 (the paper's Lemma 3.2).** If |Lambda(A) - 1| >= 1/2, then there is an integer
p = O(L(alpha)) with ||mu_A o mu_A||_p >= 1 + 2^(-3).

The paper prints this lemma, and Proposition 3.1, with the dilate -2.A where this brief writes
2.A. The coordinator's understanding, which nobody else has checked, is that the proof uses
only the density of the dilated set, so that both forms hold.

**R2 (Lemma 3.3, sifting).** Let p >= 1 be an integer and suppose
||mu_A o mu_A||_p >= 1 + 2^(-3). Then there are a real number sigma in [1 + 2^(-3), 1/alpha]
and sets A_1, A_2 in G, each of density at least alpha^(O(p + L(alpha))), such that, with
S = {x : (mu_A o mu_A)(x) >= (1 - 2^(-7)) sigma},

    <1_S, mu_{A_1} o mu_{A_2}> >= 1 - 2^(-7),   and
    <mu_A o mu_A, mu_{A_i} o mu_{A_i}> <= 2 sigma   for i = 1, 2.

**R3 (Theorem 3.4, almost-periodicity; a special case of an earlier theorem cited there).**
Let eps > 0 and let k >= 1 be an integer. Let S, A_1, A_2 be subsets of G, where A_1 and A_2
have densities alpha_1 and alpha_2. Then there is a set X in G with

    |X| >= exp(-O(eps^(-2) k^2 L(alpha_1) L(alpha_2))) |G|

such that

    || mu_X^(k) * (mu_{A_1} o mu_{A_2}) * 1_S  -  (mu_{A_1} o mu_{A_2}) * 1_S ||_infty <= eps,

where mu_X^(k) is the k-fold convolution of mu_X with itself.

**R4 (Lemma 3.5, a form of Chang's lemma).** Let X in G have density xi. For a character gamma
of G let hat f(gamma) = E_x f(x) conj(gamma(x)), and let
Delta = {gamma : |hat mu_X(gamma)| >= 1/2}. Then the subspace of G annihilated by every
character in Delta has codimension O(L(xi)).

**How the paper combines them.** R1 gives p = O(L(alpha)). R2 then gives A_1 and A_2 of density
at least alpha^(O(L(alpha))), so L(alpha_1) L(alpha_2) = O(L(alpha)^4). R3, with eps and k
absolute constants, gives X of density at least exp(-O(L(alpha)^4)). R4 gives V of codimension
O(L(alpha)^4). A Fourier argument that uses the second inequality of R2 then gives
||mu_A * mu_V||_infty >= (1 - 2^(-4)) sigma >= 1 + 2^(-5).

# What to hand in

Write one self-contained document. Number your steps. For each step say whether it is proved
in your text, cited (name the result), or not justified. Mark any numerical or heuristic
statement as such. State the narrowest conclusion your work supports and what would change it.
Aim for at most 3,000 words. End with a single line beginning `STATUS:` followed by one of
`complete`, `incomplete: first gap at step <k>`, `counterexample established`, `inconclusive`.

# Your role

**Counterexample seeker.** Write out the logical negation of the claim and try to establish it.
Supply the witnesses or general argument its quantifiers require: here, for every constant C, a
prime q, a dimension n and a set A for which conditions 1 and 2 both fail, with each failure
verified. If the search is inconclusive, report the strongest candidate or obstruction you
found and what you checked.
