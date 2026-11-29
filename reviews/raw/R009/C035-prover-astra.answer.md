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