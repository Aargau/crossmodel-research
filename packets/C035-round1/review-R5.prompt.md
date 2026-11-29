You are reviewing a frozen attempt in a mathematical research exercise. You have no tools and
no network access: work from this text and your own reasoning.

Below are a claim, the reference statements that both participants were given, and an attempt
written by a participant whose role was to prove the claim. The attempt does not say it is a
complete proof.

Your task. Go through the attempt step by step. Identify the first unsupported inference, or,
if the steps it marks as proved do hold, explain why the decisive step holds. For each numbered
step give one of: `holds`; `fails`, naming the sentence and giving a case where its
justification fails; `cannot decide`, saying what you would need. Check the constants. Then
assess the gap the attempt reports: is it a real gap, and is the example offered for it valid?
Give a witness someone else can check for any failure you report. State the narrowest
conclusion your evidence supports and what would change your verdict. Label numerical checks
as such. Aim for at most 2,000 words. End with a single line beginning `VERDICT:` followed by
one of `conditional result holds as stated`, `conditional result fails at step <k>`,
`cannot decide`.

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

# The submitted attempt

I obtain the cubic codimension bound when a mixed convolution from the sifting step has a controlled upper tail. This includes the case \(\alpha\sigma\ge 1/4\), where \(\sigma\) is the level supplied by R2. The general case remains open in this argument. All numerical comparisons below are exact inequalities.

**1. The moment bound for the stated sign — proved.**

Write \(L=L(\alpha)\), \(f=\mu_A\circ\mu_A\), and \(K=1+2^{-5}\). Assume alternative 1 fails. Choose an even integer \(r\) with \(8L\le r<8L+2\). Since \(2.A\) has density \(\alpha\), Hölder's inequality gives
\[
 \|\mu_A*\mu_A-1\|_r
 \ge \tfrac12\alpha^{1/r}
 \ge \tfrac12 e^{-1/8}\ge \tfrac7{16}.
\]
The Fourier coefficients of \(f-1\) are nonnegative and equal the absolute values of those of \(\mu_A*\mu_A-1\). Expanding the even moment as a sum over frequency tuples with sum zero therefore gives \(\|f-1\|_r\ge 7/16\). The same expansion shows \(\mathbb E(f-1)^j\ge0\) for every positive integer \(j\), including odd \(j\). Consequently,
\[
 \mathbb E f^{4r}
 \ge {4r\choose r}\mathbb E(f-1)^r
 \ge 4^r(7/16)^r.
\]
Thus \(\|f\|_{4r}\ge(7/4)^{1/4}>9/8\). This proves the needed version of R1 directly. The only property of \(2.A\) used in the Hölder estimate was its density.

**2. The mixed convolution produced by sifting — R2 cited, consequences proved.**

Apply Raghavan's sifting lemma R2 with \(p=4r\), and take \(\sigma,A_1,A_2,S\) as in its statement. Put \(h=\mu_{A_1}\circ\mu_{A_2}\) and \(g_i=\mu_A*\mu_{A_i}\). Expanding the convolutions gives
\[
 \langle g_1,g_2\rangle=\langle f,h\rangle
 \ge (127/128)^2\sigma,\qquad
 \|g_i\|_2^2=\langle f,\mu_{A_i}\circ\mu_{A_i}\rangle\le 2\sigma.
\]
The lower bound uses both \(f\ge(127/128)\sigma\) on \(S\) and the \(h\)-mass of \(S\) from R2. By Cauchy–Schwarz, at least one \(B\in\{A_1,A_2\}\) therefore satisfies, with \(g=\mu_A*\mu_B\) and \(b=(127/128)^2\),
\[
 \mathbb E g=1,\qquad b\sigma\le\mathbb E g^2\le2\sigma.
 \tag{1}
\]
Both sifted sets have \(L(\alpha_i)=O(L^2)\). Using the pair \(A,B\) in R3 would cost \(L(\alpha)L(\alpha_B)=O(L^3)\).

**3. A smoothing estimate for a test set — R3 and R4 cited, estimate proved.**

Let \(u=\mu_U\circ\mu_W\), and let \(D\) be a test set of density \(t\). Apply the almost-periodicity theorem R3 to \(U,W,-D\) with parameters \(\varepsilon,k\). Evaluating its conclusion at zero, and writing \(w=u*\mu_X^{(k)}\), gives
\[
 |\langle u-w,1_D\rangle|\le\varepsilon .
\]
Take \(V\) from Chang's lemma R4 for this \(X\). Its codimension is
\[
 O\!\left(1+\varepsilon^{-2}k^2 L(\alpha_U)L(\alpha_W)\right).
\]
Outside \(V^\perp\) we have \(|\widehat{\mu_X}|<1/2\), while convolution by \(\mu_V\) retains exactly the frequencies in \(V^\perp\). Parseval and Cauchy–Schwarz now give
\[
 |\langle w-w*\mu_V,1_D\rangle|
 \le 2^{-k}\|u\|_2\sqrt t.
 \tag{2}
\]

**4. The unconditional quartic bound — proved from steps 1–3.**

Use step 3 with \(u=h\), \(D=S\), \(\varepsilon=1/128\), and \(k=7\). Then \(w\) gives \(S\) mass at least \(126/128\), so
\[
 \langle f,w\rangle\ge (127/128)(126/128)\sigma.
\]
For this test against \(f\), the Fourier error on passing to \(w*\mu_V\) is at most
\[
 2^{-7}\sum_\gamma |\widehat{\mu_A}(\gamma)|^2
     |\widehat{\mu_{A_1}}(\gamma)|\,|\widehat{\mu_{A_2}}(\gamma)|
 \le 2^{-7}\|g_1\|_2\|g_2\|_2
 \le \sigma/64 .
\]
Also \(f*\mu_V=\mu_A\circ(\mu_A*\mu_V)\le\|\mu_A*\mu_V\|_\infty\) pointwise. Since \(w\) is a probability density,
\[
 \|\mu_A*\mu_V\|_\infty
 \ge \langle f*\mu_V,w\rangle
 \ge (15/16)\sigma \ge K.
\]
The codimension here is \(O(L^4)\) because step 3 uses both sifted sets.

**5. A cubic bound under an upper-tail estimate — proved.**

For the \(g\) in (1), suppose
\[
 \mathbb E\!\left[g^2 1_{\{g>4\sigma\}}\right]\le \sigma/64.
 \tag{3}
\]
Set \(T=\{g\ge 15\sigma/16\}\), \(t=|T|/N\), and \(m=\langle g,1_T\rangle\). Splitting the second moment below \(T\), on \(T\cap\{g\le4\sigma\}\), and above \(4\sigma\) gives
\[
 b\sigma\le (15\sigma/16)\mathbb E g+4\sigma m+\sigma/64.
\]
Hence \(m\ge(b-15/16-1/64)/4>1/128\). Since \(\sigma\ge9/8\), the threshold on \(T\) is at least \(135/128\), whereas \(K=132/128\). It follows that
\[
 m-Kt\ge m/45>1/5760.
 \tag{4}
\]
This absolute surplus allows fixed parameters in R3.

Indeed, use step 3 with \(u=g=\mu_{-A}\circ\mu_B\), \(D=T\), \(\varepsilon=2^{-15}\), and \(k=16\). The resulting codimension is \(O(L^3)\). We have \(t\le16/(15\sigma)\) because \(\mathbb E g=1\). By (1) and (2), the total error in replacing \(g\) by \(w*\mu_V\) against \(1_T\) is at most
\[
 2^{-15}+2^{-16}\sqrt{32/15}<1/5760.
\]
Equation (4) thus gives \(\langle w*\mu_V,1_T\rangle>Kt\). But \(w*\mu_V\) is \(\mu_A*\mu_V\) averaged against the probability density \(\mu_B*\mu_X^{(16)}\). This proves \(\|\mu_A*\mu_V\|_\infty>K\).

In particular, (3) holds whenever \(\alpha\sigma\ge1/4\), since \(g\le\|\mu_A\|_\infty=1/\alpha\).

**6. The remaining upper-tail case — not justified.**

I cannot establish the cubic increment when the contribution of \(g>4\sigma\) to (1) exceeds \(\sigma/64\). The two moment bounds in (1) alone allow this contribution to come from a set carrying arbitrarily little \(g\)-mass. For an exact scalar example, take \(\sigma=9/8\) and let \(Z\) equal \(1+M\) with probability \(1/(8M^2+1)\) and \(1-1/(8M)\) otherwise, for integers \(M\ge4\). Then \(\mathbb E Z=1\) and \(\mathbb E Z^2=9/8\). Above \(4\sigma\), its second-moment contribution tends to \(1/8\), while its first-moment contribution tends to zero. This example concerns the moment estimates only.

What would close the gap is a proof that R2 permits a choice of \(B\) satisfying both (1) and (3), or an argument extracting a cubic-codimension increment from the large-tail case itself. The conclusions established here are the unconditional quartic bound and the cubic bound under (3).

STATUS: incomplete: first gap at step 6