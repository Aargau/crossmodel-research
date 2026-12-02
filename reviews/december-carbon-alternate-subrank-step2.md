# Specialist Manuscript Plan & Rigorous Mathematical Audit: Linear Subrank Paper (Appendix C & §4 Context)

**Reviewer:** Reader 2 (Linear Subrank Paper Specialist Reviewer)

---

## Executive Verdict

The core mathematical argument of Appendix C is **algebraically and analytically sound**: every algebraic identity, recurrence, continuant degree bound, ODE/power-series estimate, functional-analytic compactness step, entropy inequality, and multilinear lifting step verifies without error.

However, the audit identifies **four precise scope/technical defects** (two with explicit small-prime counterexamples, one unbridged cutoff gap between the ineffective asymptotic proof and the finite computer checks, and one minor script truncation), along with a **complete hand proof for $p = 3$** (covering all pairwise linearly independent quadruples over $\mathbb{F}_3$):

1. **Counterexample at $p \in \{2, 3\}$ in §4 (Context):** The column-tagging inequality $F(n) \le D_{\mathrm{rank}}(n+1)$ is **false** for $p \in \{2, 3\}$, where $D_{\mathrm{rank}}(n+1) = 0$ (witnessed by the zero tensor, since no 4-AP in $\mathbb{F}_p^{n+1}$ has four pairwise distinct entries when $p \in \{2, 3\}$) whereas $F(n) \ge 1$. One must assume $p \ge 5$ in §4 (Context).
2. **Unbridged cutoff gap ($p_0 \le 103$ is unproved) & scope mismatch:** Section 3 proves the uniform inverse bound $\|f\|_\infty \le M \|Gf\|_\infty$ on $K_p^\perp$ via an **ineffective** Arzelà–Ascoli contradiction argument, explicitly leaving $p_0$ without a numerical bound. Meanwhile, `check_four_ap_shared_potential.py` certifies *only* the 4-AP specialization for the 24 primes $5 \le p \le 101$. Thus:
   - General pairwise linearly independent forms $L_1,\dots,L_4$ (general cross-ratios $\lambda \in \mathbb{F}_p \setminus \{0,1\}$) are proved only for $p \ge p_0$ (plus $p = 3$, proved by hand below, where only one projective cross-ratio orbit exists).
   - Even for 4-AP forms ($L_j = a + (j-1)d$, which additionally fail pairwise linear independence at $p \in \{2, 3\}$), primes in $[103, p_0)$ remain **unproved** unless §3 is made effective.
3. **Failure of the coarse rank-1 bound $p R_0^2 c^3 \le 1$ at $p = 5$ (and CVZ/AVZ relation phrasing in §4):** By exact hand calculation at $p = 5$ for the 4-AP tensor, $|\Phi| = 79$ (6 holes out of $|S| = 85$) and $R_0 = (5^4 + 5^2)/2 = 325$, so Cauchy–Schwarz ($c \ge 1/79$) forces
   $$p R_0^2 c^3 \ge \frac{5 \cdot 325^2}{79^3} = \frac{528125}{493039} \approx 1.0712 > 1.$$
   `check_four_ap_shared_potential.py` avoids this failure by replacing $R_0$ (ordered pairs in $S^2$) with $R_\Phi = \max_{i<j} \sum_{a,b} |\Phi_{i,j}(a,b)|^2$ (ordered pairs in $\Phi^2$); §4's prose should state $R_\Phi \le R_0$ explicitly, tie $R = \operatorname{supp}(Q)$ in the CVZ/AVZ theorem statement, and include explicit bibliographic citations.
4. **Missing `__main__` driver in `check_four_ap_recurrence.py`:** Line 1 imports `ArgumentParser` (unused) and omits the `if __name__ == "__main__":` entrypoint, making standalone execution a no-op (though `check_four_ap_shared_potential.py` imports `coefficient_row` from it and does execute `primerange(5, 102)`).

---

## 1. Specialist Manuscript Plan

To turn Appendix C into a standalone, referee-proof short paper (~8–10 pages), organize as follows:

1. **§1. Introduction & Main Results:**
   - Fix notation cleanly so $n = p - 1$ (max Vandermonde degree) and $m$ (tensor power in $T_L^{\otimes m}$) never collide with §4's ambient dimension $n$ in $\mathbb{F}_p^n$.
   - State **Theorem 1** (uniform asymptotic theorem for all pairwise linearly independent $L_1,\dots,L_4$ over $\mathbb{F}_p$ and any field $K$ with $\operatorname{char}(K) = p$, for all primes $p \ge p_0$) separately from **Theorem 2** (unconditional rational-certificate result for 4-APs at the 24 primes $5 \le p \le 101$, plus the exact $p = 3$ calculation for the unique projective quadruple over $\mathbb{F}_3$).
   - Explicitly contrast $\widetilde{Q}_K(T_L) = p$ (linear subrank under $\operatorname{GL}_p(K)^{\times 4}$ in characteristic $p$) against combinatorial induced matchings $M_p(m)$ in the standard basis ($\lim_m M_p(m)^{1/m} < p$) and support-prescribed minimum partition rank $F(m)$.
2. **§2. Vandermonde Filtration and the $O(p^{5/3})$ Missing-Coefficients Bound** (current Appendix C §1, adding a 3-line proof of why $0$-th power sums vanish mod $p$ under $0^0 = 1$, leaving $(n,n)$ as the unique surviving bi-degree at total degree $\le 2n$).
3. **§3. Continuum Variational Density on the Central 4-Cube Slice** (current §2, unchanged; all constants and ODE bounds are exact).
4. **§4. Discrete Marginal Repair on the Punctured Slice $\Phi$** (current §3; optionally make $p_0$ effective by exploiting $S_4$-symmetry $G = (D_p - B_p) I_4 + B_p J_4$ on $\mathbb{R}^4 \otimes \mathbb{R}^p$ — see Remark in §2.1 below — which would close the $[103, p_0)$ gap completely!).
5. **§5. Tight-Hypergraph Induced Matchings, Degree-Shell Lifting, and Small-Prime Certificates** (current §4 + full citation to CVZ/AVZ + explicit $R_\Phi \le R_0$ refinement + self-contained code appendix).

---

## 2. Component-by-Component Mathematical Audit

### 2.1 Uniform Large-Prime Argument (§1–§3)

1. **Vandermonde basis change & $0^0 = 1$ (§1):**
   - Since $\operatorname{char}(K) = p$, $K$ canonically contains $\mathbb{F}_p$ as its prime subfield. Setting $V_{i, x} = x^i \in \mathbb{F}_p \subseteq K$ for $x \in \mathbb{F}_p$ and $0 \le i \le n = p - 1$ with $0^0 = 1_K$, row $x = 0$ is $(1, 0, \dots, 0)$, matching specialization of the polynomial Vandermonde matrix at $X_0 = 0$. Hence $\det(V) = \prod_{0 \le r < s < p} (x_s - x_r) \in \mathbb{F}_p^\times \subseteq K^\times$, so $V \in \operatorname{GL}_p(K)$.
   - Under $0^0 = 1$, $(\mathbb{F}_p, \cdot)$ satisfies $x^{u_1} x^{u_2} = x^{u_1+u_2}$ for all $x \in \mathbb{F}_p$ and all $u_1, u_2 \in \mathbb{Z}_{\ge 0}$, and $(X + AY)^c = \sum_{q=0}^c \binom{c}{q} A^q X^{c-q} Y^q$ holds **pointwise at every $(X, Y) \in \mathbb{F}_p^2$** (including $(0,0)$, $X=0$, $Y=0$, and $X+AY=0$; for $c=0$ both sides equal $1$, and for $c>0$ at $(0,0)$ every term has $(c-q) + q = c > 0$ so at least one exponent is positive and vanishes).

2. **Moment survival condition $M(i)$ (critical check of exponent $0$ vs positive multiples of $n = p - 1$):**
   - For a single variable $X \in \mathbb{F}_p$ and any integer $u \ge 0$, with $0^0 = 1$:
     $$\sum_{X \in \mathbb{F}_p} X^u = \begin{cases} \sum_{X \in \mathbb{F}_p} 1 = p \cdot 1_K = 0_K & \text{if } u = 0, \\ \sum_{X \in \mathbb{F}_p^\times} X^u = 0_K & \text{if } u > 0 \text{ and } n \nmid u, \\ \sum_{X \in \mathbb{F}_p^\times} 1 = (p - 1) \cdot 1_K = -1_K \ne 0 & \text{if } u > 0 \text{ and } n \mid u. \end{cases}$$
   - Crucial distinction between $0 = 0 \cdot n$ and $k n$ ($k \ge 1$): at $u = 0$, $0^0 = 1$ includes the $X = 0$ term so the sum has $p$ ones ($= 0$ in $\operatorname{char} p$), whereas at $u = kn$ ($k \ge 1$), $0^{kn} = 0$ excludes $X = 0$ so the sum has $p - 1$ ones ($= -1$ in $\operatorname{char} p$).
   - Passing to any two forms as coordinates $(X, Y) \in \mathbb{F}_p^2$, $\sum_{X,Y \in \mathbb{F}_p} X^u Y^v \ne 0$ **if and only if both $u \ge n$ and $v \ge n$ are positive multiples of $n$**, in which case $\sum_{X,Y} X^u Y^v = (-1)(-1) = +1_K$.
   - Consequences (both verified):
     1. **Below the slice ($\sum_{j=1}^4 i_j < 2n$):** Every monomial $X^u Y^v$ in $\prod_j L_j^{i_j}$ has $u + v = \sum i_j < 2n$, so $\min(u, v) < n$; hence $M(i) = 0_K$ identically (in particular $M(0,0,0,0) = p^2 = 0_K$ and for $\sum i_j = n$, any $(n, 0)$ or $(0, n)$ term has a $0$-th power sum $p = 0_K$).
     2. **On the bottom slice $S = \{i \in \{0,\dots,n\}^4 : \sum i_j = 2n\}$:** Among multiples of $n$ summing to $2n$, both $(2n, 0)$ and $(0, 2n)$ vanish because one exponent is $0$ ($\sum_{Y} Y^0 = p = 0_K$), leaving **uniquely** $(u, v) = (n, n)$ with moment $+1_K$.

3. **The $O(p^{5/3})$ missing-coefficients Lemma (§1):**
   - **Coordinate scaling:** Permuting legs so leg 1 has fixed digit $c$, leg 2 has digit $e$, and $X = L_3, Y = L_4$, pairwise linear independence of $L_1, \dots, L_4$ guarantees $L_1 = \alpha_1(X + AY)$ and $L_2 = \alpha_2(X + BY)$ with $\alpha_1, \alpha_2, A, B \in \mathbb{F}_p^\times$ and $A \ne B$. Scaling out $\alpha_1^c \alpha_2^e \in \mathbb{F}_p^\times$ preserves vanishing of $M(c, e, i_3, i_4)$.
   - **$f_k$ identity & range $[l, h]$:** Setting $s = c + e$, $i_4 = n - k$, $i_3 = n - s + k$, the constraints $0 \le i_3, i_4 \le n$ are equivalent to $l := \max(0, s - n) \le k \le \min(n, s) =: h$ (always nonempty since $0 \le s \le 2n$). Extracting $[X^n Y^n]$ from $(X + AY)^c (X + BY)^e X^{n - s + k} Y^{n - k}$ gives $+f_k \bmod p$, where $f_k = [z^k](1 + Az)^c (1 + Bz)^e$.
   - **Lower endpoint $f_l \not\equiv 0 \pmod p$:** If $l = 0$, $f_0 = 1$. If $l = s - n > 0$, then $1 \le l \le \min(c, e) \le p - 1$, and $(1 + Az)^c(1 + Bz)^e = \sum_{i=0}^c \binom{c}{i}(A - B)^i z^i (1 + Bz)^{n + l - i}$. For $0 \le i < l$, put $r = l - i \in \{1, \dots, p - 1\}$; then $\binom{p - 1 + r}{r} = \frac{(p + r - 1)\cdots p}{r!} \equiv 0 \pmod p$. Only $i = l$ survives in $[z^l]$, yielding $f_l \equiv \binom{c}{l}(A - B)^l \not\equiv 0 \pmod p$ (since $0 \le l \le c \le p - 1$ and $A \ne B$).
   - **3-term recurrence & exclusion of adjacent zeros (including at the right endpoint $h$):**
     From $(1 + Az)(1 + Bz) F'(z) = ((Ac + Be) + AB s z) F(z)$ for $F(z) = (1 + Az)^c (1 + Bz)^e$, extracting $[z^k]$ yields
     $$(k + 1) f_{k+1} = [Ac + Be - (A + B)k] f_k + AB(s - k + 1) f_{k-1}.$$
     For **every** $k$ strictly between $l$ and $h$ ($l < k < h$):
     - $k \le h - 1 \le s - 1 \implies s - k + 1 \ge 2$, and
     - $k \ge l + 1 \ge s - n + 1 \implies s - k + 1 \le n = p - 1$,
     so $AB(s - k + 1) \not\equiv 0 \pmod p$. Now suppose $f_r = f_{r+1} = 0$ for some $l \le r < r + 1 \le h$ (including $r + 1 = h$, the right endpoint!), and take $r$ minimal. Since $f_l \ne 0$, we have $r > l$, hence **$l < r < h$**. Evaluating the recurrence at $k = r$ (not $k = h$, so $h + 1 = p$ never interferes, and $(r+1)f_{r+1} = 0$ anyway) gives $0 = 0 + AB(s - r + 1) f_{r-1}$, forcing $f_{r-1} = 0$ with $r - 1 \ge l$, contradicting minimality of $r$.
   - **Continuant polynomial $P_{t-1}(E)$:** If $f_k = f_{k+t} = 0$ with $l \le k < k + t \le h$, exclusion of adjacent zeros gives $t \ge 2$ and $f_{k+1} \not\equiv 0 \pmod p$. Define $L_j(E) = Ac + BE - (A + B)j$, $P_0(E) = 1$, $P_1(E) = L_{k+1}(E)$, and for $v \ge 2$:
     $$P_v(E) = L_{k+v}(E) P_{v-1}(E) + (k + v) AB (c + E - k - v + 1) P_{v-2}(E).$$
     By induction on $v \ge 0$, $\big[\prod_{j=2}^{v+1}(k + j)\big] f_{k+v+1} \equiv P_v(e) f_{k+1} \pmod p$ whenever $f_k \equiv 0 \pmod p$. At $v = t - 1$, since $2 \le k + j \le k + t \le h \le p - 1$, none of the cleared factors $(k + j)$ vanish mod $p$, so $f_{k+t} \equiv 0 \implies P_{t-1}(e) \equiv 0 \pmod p$. By induction on $v$, $\deg_E(L_{k+v}(E) P_{v-1}(E)) = 1 + (v - 1) = v$ with $[E^v]$-coefficient $B \cdot B^{v-1} = B^v \ne 0$, whereas $\deg_E((k+v)AB(c + E - k - v + 1) P_{v-2}(E)) \le 1 + (v - 2) = v - 1 < v$ **cannot cancel the leading term**! Also $t - 1 \le h - l - 1 \le p - 2 < p$. Hence at fixed $(c, k, t)$, $P_{t-1}(E) \in \mathbb{F}_p[E]$ has at most $t - 1$ roots $e \in \{0, \dots, p - 1\}$.
   - **Gap counting:** Across all $e \in \{0, \dots, n\}$, consecutive zero pairs $(k_r, k_{r+1})$ with gap $t = k_{r+1} - k_r \in \{2, \dots, b\}$ contribute at most $p \sum_{t=2}^b (t - 1) = \frac{1}{2} p b(b - 1) \le \frac{1}{2} p b^2$. Within each row $e$, gaps with $t \ge b + 1$ are disjoint subintervals of $[l, h] \subseteq [0, p - 1]$, so there are at most $\frac{p - 1}{b + 1} < \frac{p}{b}$ such gaps per row ($< p^2 / b$ across all $e$; note for $p \ge 2$, $b = \lfloor p^{1/3} \rfloor \ge 1$, and $b + 1 > p^{1/3}$ gives $< p^{5/3}$ directly without even losing a factor of $2$). Adding $\le p$ for the final zero per row gives $< \frac{3}{2} p^{5/3} + p \le \frac{5}{2} p^{5/3} = O(p^{5/3})$ with an absolute constant independent of $L_1, \dots, L_4$.

4. **Continuum density $w(u) = \sum_{i=1}^4 g(u_i)$ and bound $C < 4^{1/3}$ (§2):**
   - On $\Omega = \{u \in I^4 : \sum_{i=1}^4 u_i = 0\}$ ($I = [-1/2, 1/2]$), fixing $(u_1, u_2) = (u, v)$ constrains $u_3 \in [-1/2, 1/2] \cap [-1/2 - (u+v), 1/2 - (u+v)]$, an interval of length $1 - |u + v| \ge 0$. Integrating over $v \in I$ gives $D(u) = \int_{-1/2}^{1/2} (1 - |u + v|) \, dv = \frac{3}{4} - u^2 \in [\frac{1}{2}, \frac{3}{4}]$.
   - For smooth even $g$, $\int_I (1 - |u + v|) g(v) \, dv = \int_I (1 - |u - v|) g(v) \, dv$, so the 1-coordinate marginal of $w(u) = \sum_{i=1}^4 g(u_i)$ is $M_1(u) = D(u) g(u) + 3 \int_I (1 - |u - v|) g(v) \, dv$.
   - With $(3 - t^2) F''(t) = 6 F(t)$, $F(0) = 1$, $F'(0) = 0$, $d = F(1) + F'(1)$, and $D(u) g(u) = F(2u) / d$:
     $$(D g)''(u) = \frac{4 F''(2u)}{d} = \frac{24 F(2u)}{d(3 - 4u^2)} = \frac{6 F(2u)}{d \, D(u)} = 6 g(u), \qquad \frac{d^2}{du^2} \int_I (1 - |u - v|) g(v) \, dv = -2 g(u)$$
     for $u \in (-1/2, 1/2)$. Hence $M_1''(u) = 6 g(u) - 6 g(u) = 0$; by continuity and evenness, $M_1$ is constant.
   - Integrating $6 g = (D g)''$ over $I$ gives $6 \int_I g = \frac{2 F'(1) - 2 F'(-1)}{d} = \frac{4 F'(1)}{d} \implies \int_I g = \frac{2 F'(1)}{3 d}$. Evaluating at $u = 1/2$ (where $1 - |1/2 - v| = 1/2 + v$ and $\int_I v g(v) \, dv = 0$ by evenness) gives $M_1(1/2) = \frac{F(1)}{d} + \frac{3}{2} \cdot \frac{2 F'(1)}{3 d} = \frac{F(1) + F'(1)}{d} = 1$. Thus $\int_\Omega w = 1$ and $C = \int_\Omega w^2 = \sum_{i=1}^4 \int_I g(u_i) M_1(u_i) \, du_i = 4 \int_I g = \frac{8 F'(1)}{3(F(1) + F'(1))}$.
   - Power series $F(t) = \sum_{j \ge 0} c_j t^{2j}$: substituting into $(3 - t^2) F'' = 6 F$ gives $c_0 = 1$, $c_1 = 1$, and $\frac{c_{j+1}}{c_j} = \frac{2j(2j - 1) + 6}{3(2j + 1)(2j + 2)}$ for $j \ge 1$, yielding $c_2 = \frac{2}{9}$, $c_3 = \frac{2}{45}$, $c_4 = \frac{1}{105}$. Since $(2j+1)(2j+2) - (2j(2j-1)+6) = 8j - 4 > 0$ for all $j \ge 1$, $0 < \frac{c_{j+1}}{c_j} < \frac{1}{3}$ for $j \ge 1$, so $F$ converges and is strictly positive on $(-\sqrt{3}, \sqrt{3}) \supset [-1, 1]$, giving $\min_{u \in I} g(u) = g(0) = \frac{4}{3 d} > 0$.
   - Exact rational bounds:
     - $F(1) > c_0 + c_1 + c_2 + c_3 = 1 + 1 + \frac{2}{9} + \frac{2}{45} = \frac{34}{15} = \frac{1428}{630}$.
     - $F'(1) \le 2 c_1 + 4 c_2 + 6 c_3 + \frac{1}{105} \sum_{k=0}^\infty (8 + 2k) 3^{-k} = \frac{142}{45} + \frac{1}{105} \cdot \frac{27}{2} = \frac{142}{45} + \frac{9}{70} = \frac{2069}{630}$.
     - Since $\frac{8 y}{3(x + y)}$ is strictly decreasing in $x > 0$ and strictly increasing in $y > 0$:
       $$C \le \frac{8 \cdot (2069 / 630)}{3 \cdot ((1428 + 2069) / 630)} = \frac{16552}{10491} < \frac{79}{50} < 4^{1/3},$$
       verified via $16552 \cdot 50 = 827600 < 828789 = 10491 \cdot 79$ and $79^3 = 493039 < 500000 = 4 \cdot 50^3$.
     - Exact bit-margin verification (§4): $\frac{2}{3} - \log_2\left(\frac{16552}{10491}\right) = \frac{1}{3} \log_2\left(\frac{4 \cdot 10491^3}{16552^3}\right) = \frac{1}{3} \log_2\left(\frac{1154650800771}{1133682497152}\right) = \frac{1}{3} \log_2(1.018495746\dots) = 0.0088133\dots > 0.0088$ bits.

5. **Discrete marginal repair (§3):**
   - With $u_t = t/n - 1/2$ ($0 \le t \le n$), $x \in S \iff \sum_{j=1}^4 u_{x_j} = 0$. The two-coordinate fiber count in $S$ for $(x_j, x_k) = (t, z)$ ($j \ne k$) is $p - |t + z - n| = n(1 - |u_t + u_z|) + 1$, giving $G_{(j,t),(k,z)} = \frac{p - |t+z-n|}{p^2}$ and diagonal $D_p(t) = p^{-2} \sum_{z=0}^n (p - |t + z - n|) = D(u_t) + O(1/p)$ uniformly.
   - **Null spaces $K_p$ and $K$:** $Gf = 0 \iff A^\mathsf{T} f = 0 \iff \sum_{j=1}^4 f_j(x_j) = 0$ on $S$. Comparing $(t+1, z, x_3, x_4)$ and $(t, z+1, x_3, x_4)$ for $0 \le t, z < n$ (valid since $1 \le 2n - 1 - t - z \le 2n - 1$ always admits $x_3, x_4 \in \{0, \dots, n\}$) equates all forward differences across all $t$ and $j$, yielding $K_p = \{f_j(t) = b_j + \lambda u_t : \sum b_j = 0\}$. Similarly, $\mathcal{G} f = 0 \implies \int_\Omega (\sum f_j(u_j))^2 \, d\mu = 0$; since $\Omega$ is a convex polytope with nonempty interior ($0 \in \Omega^\circ$), $\overline{\Omega^\circ} = \Omega$, so $\sum f_j(u_j) = 0$ everywhere on $\Omega$ by continuity, and comparing $(x+h, y)$ with $(x, y+h)$ on $[0, 1]$ ($2 - h - x - y \in [h, 2-h] \subseteq [0, 2]$) gives Cauchy's functional equation and $\ker(\mathcal{G}) = K$.
   - **Compactness bound on $K_p^\perp$:** For each fixed $p$, $G$ is symmetric and $\ker(G) = K_p$, so $G|_{K_p^\perp}$ is invertible; failure of a uniform bound for $p \ge p_1$ produces $p_k \to \infty$ and $\|f_p\|_\infty = 1$, $f_p \perp K_p$ (under $\langle f, h \rangle_p = \frac{1}{p} f^\mathsf{T} h$) with $\|Gf_p\|_\infty \to 0$. The off-diagonal part $(B_p f_p)_j(t)$ is bounded by $3$ and changes by at most $3 p \cdot p^{-2} = 3/p$ per grid step $\Delta u = 1/(p-1)$, so its piecewise linear interpolant has Lipschitz constant $\le \frac{3/p}{1/(p-1)} < 3$. By Arzelà–Ascoli and $D_p(t) \to D(u_t) \ge 1/2$, a subsequence of piecewise linear interpolants $\tilde{f}_p$ converges uniformly on $I$ to $f \in C(I)^4$ with $\|f\|_\infty = 1$, $\mathcal{G} f = 0$, and $f \perp K$ (testing against grid restrictions $w_p \in K_p$ of $w \in K$), a contradiction.
   - **Perturbation, invariance of $K_p^\perp$, positivity, and Gram identity:** Each missing point $x \in S \setminus \Phi$ with $x_j = c$ deletes $a_x a_x^\mathsf{T}$ (row sum $4$) from row $(j, c)$ of $A A^\mathsf{T}$, so §1 gives $\|G' - G\|_{\infty \to \infty} \le 4 C_1 p^{-1/3} = O(p^{-1/3})$ uniformly in $L_1,\dots,L_4$. Crucially, since $\Phi \subseteq S$, $A'^\mathsf{T}$ is a row-submatrix of $A^\mathsf{T}$, so $A'^\mathsf{T}(K_p) = 0 \implies G'(K_p) = 0$; since $G'$ is symmetric (hence self-adjoint for $\langle \cdot, \cdot \rangle_p$), $G'(K_p^\perp) \subseteq K_p^\perp$! Thus for large $p$, $G'|_{K_p^\perp}$ is invertible with inverse norm $\le 2M$. Because $\sum_{t=0}^n u_t = 0$, $\mathbf{1} \in K_p^\perp$, hence $\mathbf{1} - G' g_p \in K_p^\perp$ with $\|\mathbf{1} - G' g_p\|_\infty = O(p^{-1}) + O(p^{-1/3}) = O(p^{-1/3})$ uniformly in the forms. Solving $G' \delta = \mathbf{1} - G' g_p$ in $K_p^\perp$ gives $\|\delta\|_\infty = O(p^{-1/3}) = o(1)$, $P_p = p^{-3} A'^\mathsf{T}(g_p + \delta) > 0$ on $\Phi$ (since $\min_I g > 0$), exact marginals $A' P_p = p^{-1} G'(g_p + \delta) = p^{-1} \mathbf{1}$, and
     $$p^3 c = p^3 P_p^\mathsf{T} P_p = (g_p + \delta)^\mathsf{T} (A' P_p) = p^{-1} \mathbf{1}^\mathsf{T} (g_p + \delta) = \frac{4}{p} \sum_{t=0}^n g(u_t) + O(\|\delta\|_\infty) \longrightarrow 4 \int_I g = C$$
     uniformly across all pairwise independent forms $L_1, \dots, L_4$.
   - *Constructive Remark (Making $p_0$ effective):* Because $S$ is $S_4$-invariant across the 4 legs, $G = I_4 \otimes D_p + (J_4 - I_4) \otimes B_p$ block-diagonalizes into two $p \times p$ operators: $D_p + 3 B_p$ on $\mathbf{1}_4 \otimes \mathbb{R}^p$ (modulo $u_t$) and $D_p - B_p$ on $\mathbf{1}_4^\perp \otimes \mathbb{R}^p$ (modulo constants). Bounding these two 1D operators explicitly (e.g., via Sturm–Liouville / Legendre spectral bounds + explicit finite-difference error) together with $C_1 \le 5/2$ from §1 would yield an explicit numerical $p_0$.

---

### 2.2 Matching Characteristic Hypothesis ($\operatorname{char}(K) = p$)

1. **Exact places where $\operatorname{char}(K) = p$ is used:**
   - **Canonical prime subfield $\mathbb{F}_p \hookrightarrow K$:** Needed so $V_{i, x} = x^i \in \mathbb{F}_p \subseteq K$ ($0 \le i \le p - 1$) respects $\mathbb{F}_p$-linear combinations $L_j(a, d)$ via the binomial theorem, and $\det(V) \in \mathbb{F}_p^\times \subseteq K^\times$.
   - **Vanishing of $0$-th power sums $\sum_{x \in \mathbb{F}_p} x^0 = p \cdot 1_K = 0_K$:** Essential both to kill all moments $M(i)$ below total degree $2n$ (such as $M(0,0,0,0) = p^2 \cdot 1_K$ and $\sum i_j = n$) in the §4 lifting step, *and* on the slice $\sum i_j = 2n$ itself to kill $(2n, 0)$ and $(0, 2n)$ so only $X^n Y^n$ survives.
   - **Mod-$p$ binomial & polynomial arithmetic in §1:** Vanishing of $\binom{p-1+r}{r} \equiv 0 \pmod p$ for $1 \le r \le l \le p-1$, invertibility of $1, \dots, p-1$ in $\mathbb{F}_p$, and root counting for $P_{t-1}(E) \in \mathbb{F}_p[E]$.
   - **Diagonal rescaling in §4:** Nonzero moments $M(i) \in \mathbb{F}_p^\times$ embed as invertible scalars in $K^\times$.

2. **Validity over $\mathbb{F}_p$ and arbitrary extensions $K / \mathbb{F}_p$:**
   - Works over $\mathbb{F}_p$ and **every** field extension $K / \mathbb{F}_p$ (finite, algebraic, transcendental, or algebraically closed): every restriction matrix used ($V^{\otimes m}$, coordinate deletions, and $\operatorname{diag}(c_q^{-1})$) already has entries in $\mathbb{F}_p \subseteq K$ (equivalently, $Q_{\mathbb{F}_p}(T_L^{\otimes m}) \le Q_K(T_L^{\otimes m}) \le p^m$ by scalar extension $-\otimes_{\mathbb{F}_p} K$).

3. **What fails when $\operatorname{char}(K) \ne p$:**
   - No ring homomorphism $\mathbb{F}_p \to K$ exists. Lifting $\mathbb{F}_p$ to $\{0, \dots, p-1\} \subset K$ breaks binomial expansion of $(L_j(a,d) \bmod p)^{i_j}$ due to wrap-around modulo $p$, and $\sum_{x=0}^{p-1} x^0 = p \cdot 1_K \ne 0$ makes $M(0,0,0,0) = p^2 \ne 0$, destroying both the single-monomial slice formula and the §4 degree-shell lifting step (a mixed word of total degree $2mn$ could pair degree $0$ in copy 1 with degree $4n$ in copy 2).
   - Replacing Vandermonde over $\overline{K}$ ($\operatorname{char}(K) \ne p$) by the group-character DFT $F_{\xi, x} = \zeta_p^{\xi x}$ gives $(F^{\otimes 4})(T_L) = p^2 \sum_{\xi \in W} \hat{e}_{\xi_1} \otimes \dots \otimes \hat{e}_{\xi_4}$ on the $[4, 2, 3]_p$ MDS subspace $W = \{\xi \in \mathbb{F}_p^4 : \sum_j \xi_j L_j = 0\}$ of size $p^2$ (as opposed to $k = 3$, where $\dim W = 1$ diagonalizes the 3-AP tensor over $\mathbb{C}$!). Because $W \cong H_L$ only satisfies linear relations *modulo $p$*, any $\mathbb{Z}$-tight labeling $\sum_{j=1}^4 \ell_j(\xi_j) = 0$ on $W$ is forced by mod-$p$ wrap-around to be constant, so CVZ/AVZ tight-hypergraph degeneration cannot be applied in the Fourier basis either.

---

### 2.3 Hypergraph Theorem (§4)

1. **Tightness & exact match with CVZ (Theorem 1.2.4) / AVZ (Theorem 1.3):**
   - Labeling legs $1, 2, 3$ by $\ell_j(t) = t$ and leg $4$ by $\ell_4(t) = t - 2n$ consists of injective integer labelings summing to $0$ on $\Phi \subseteq S$, so $\Phi$ is tight.
   - **Why both the factor $2/r$ and "all eight coordinate marginals uniform" are exact at $k = 4$:** In a $k$-partite tight hypergraph, hashing the type class $\mathcal{T}_{P^\star}^m$ ($P^\star$ maximizing $H(P)$ on $\Phi$ subject to uniform leg marginals, $h = H(P^\star) \ge H(P_p) \ge -\log_2 c$) by a random linear map $\alpha \in (\mathbb{Z}/M\mathbb{Z})^m$ and a Behrend set $B \subseteq \mathbb{Z}/M\mathbb{Z}$ ($|B| = M^{1-o(1)}$ with no nontrivial solutions to $b_1 + \dots + b_{k-1} \equiv (k-1) b_k \pmod M$, guaranteed by strict convexity of Euclidean spheres) retains $|\mathcal{T}_{P^\star}^m| M^{-(k-2)-o(1)}$ edges while suppressing colliding pairs of difference-rank $r$ by $M^{-r}$, yielding rate $h - (k-2) \max \frac{H(Q) - h}{r}$ with $k - 2 = \mathbf{2}$ at $k = 4$. Crucially, a mixed edge $w = (x_1^{(1)}, x_2^{(2)}, x_3^{(3)}, x_4^{(4)}) \in \Phi^m$ formed from $x^{(1)}, \dots, x^{(4)} \in \mathcal{T}_{P^\star}^m$ need *not* have empirical edge law $P^\star$, **but** each leg $w_j = x_j^{(j)}$ has uniform empirical marginal! Choosing $P^\star$ to maximize entropy over *all* uniform-marginal laws on $\Phi$ ensures $H(W) \le h$ for any such $w$, which is precisely why $Q = \operatorname{emp}(x^{(1)}, w)$ ranges over joint laws with all eight coordinate marginals uniform.
2. **Rank $r \in \{1, 2\}$ and the three entropy cases:**
   - Differences $y - x$ for $(x, y) \in R \subseteq \Phi^2$ have $(y - x)_{j_0} = 0$ (shared leg $j_0$) and $\sum_{j=1}^4 (y_j - x_j) = 0$, lying in a 2D subspace of $\mathbb{Q}^4$, and $R \not\subseteq \Delta_\Phi \implies r \ge 1$, so $r \in \{1, 2\}$.
   - **$r = 2$:** For $(X, Y) \sim Q$ sharing $Z = X_{j_0} = Y_{j_0}$ (uniform on $\{0, \dots, n\}$), both $X$ and $Y$ are supported on $\Phi$ with uniform leg marginals, so $H(X) \le h$ and $H(Y) \le h$. Conditional subadditivity gives
     $$H(Q) = H(Z) + H(X, Y \mid Z) \le H(Z) + H(X \mid Z) + H(Y \mid Z) = H(X) + H(Y) - H(Z) \le 2h - \log_2 p,$$
     hence $h - \frac{2(H(Q) - h)}{2} = 2h - H(Q) \ge \log_2 p$ unconditionally. (Note also that $Q_{\text{cond.ind.}}$ achieves $H(Q) = 2h - \log_2 p > h$, so $\max_{R,Q} \frac{H(Q)-h}{r} \ge \frac{h - \log_2 p}{2} > 0$ automatically.)
   - **$r = 1$, primitive generator $\nu \in \mathbb{Z}^4$ with $\|\nu\|_\infty \ge 2$:** Since $\gcd(\nu) = 1$, $\mathbb{Q}\nu \cap \mathbb{Z}^4 = \mathbb{Z}\nu$. If $|\nu_{j_1}| \ge 2$, then $0 \le x_{j_1} + t \nu_{j_1} \le p - 1$ admits at most $\lfloor (p-1)/2 \rfloor + 1 = (p+1)/2 = L$ integers $t \in \mathbb{Z}$ (for odd $p$). Thus $H(Q) = H(X) + H(Y \mid X) \le h + \log_2 L$, and $2 H(Q) \le 3h - \log_2 p$ holds whenever $\log_2(p L^2) \le -\log_2 c \le h \iff p L^2 c \le 1$. As $p \to \infty$, $p L^2 c \to C/4 < 4^{-2/3} < 1$.
   - **$r = 1$, $\|\nu\|_\infty = 1$:** Since $\nu_{j_0} = 0$, $\nu \in \{-1, 0, 1\}^4 \setminus \{0\}$, and $\sum_j \nu_j = 0$, necessarily $\nu = \pm(e_\alpha - e_\beta)$, fixing the other two coordinates $\{k_1, k_2\} = \{1,2,3,4\} \setminus \{\alpha, \beta\}$. In $S^2$, for fixed $s = x_{k_1} + x_{k_2} \in \{0, \dots, 2n\}$, the pair $(x_{k_1}, x_{k_2})$, the free pair $(x_\alpha, x_\beta)$, and $(y_\alpha, y_\beta)$ each have $f(s) = p - |s - n|$ choices, giving
     $$R_0 = \sum_{s=0}^{2n} f(s)^3 = 2 \sum_{t=1}^{p-1} t^3 + p^3 = 2 \cdot \frac{p^2(p-1)^2}{4} + p^3 = \frac{p^4 + p^2}{2}.$$
     On $\Phi^2$, $|R| \le R_\Phi := \max_{k_1 < k_2} \sum_{a,b} |\Phi_{k_1,k_2}(a,b)|^2 \le R_0$. Hence $H(Q) \le \log_2 R_\Phi \le \log_2 R_0$, and $2 H(Q) \le 3h - \log_2 p$ holds whenever $p R_\Phi^2 c^3 \le 1$ (in particular whenever $p R_0^2 c^3 \le 1$). As $p \to \infty$, $p R_0^2 c^3 \to C^3 / 4 \le \frac{1}{4}(16552/10491)^3 \approx 0.98184 < 1$.

---

### 2.4 Lifting Step (§4)

Let $\mathcal{M}_m \subseteq \Phi^{\times m}$ be a maximum induced matching ($|\mathcal{M}_m|^{1/m} \to p$).
- Partition $\mathcal{M}_m$ by the 4 total leg degrees $D_j(\mathbf{i}_j) = \sum_{r=1}^m i_j^{(r)} \in \{0, \dots, mn\}$ ($j = 1, 2, 3, 4$). By pigeonhole, the largest class $\mathcal{M}_m' \subseteq \mathcal{M}_m$ has size $s_m \ge |\mathcal{M}_m| / (mn + 1)^4$. Since every edge in $\Phi^{\times m}$ has copy-sum $2n$, the common degree shell of $\mathcal{M}_m'$ satisfies $D_1 + D_2 + D_3 + D_4 = 2mn$.
- Take any mixed word $(\mathbf{u}_1(q_1), \mathbf{u}_2(q_2), \mathbf{u}_3(q_3), \mathbf{u}_4(q_4))$ from the vertex sets of $\mathcal{M}_m'$ ($q_1, \dots, q_4 \in \{1, \dots, s_m\}$). Its total degree across all $m$ copies is $\sum_{j=1}^4 D_j(\mathbf{u}_j(q_j)) = D_1 + D_2 + D_3 + D_4 = 2mn$.
- Its entry in $(V^{\otimes 4m})(T_L^{\otimes m}) = ((V^{\otimes 4})(T_L))^{\otimes m}$ is $\prod_{r=1}^m M(u_1^{(r)}(q_1), \dots, u_4^{(r)}(q_4))$. If this product is nonzero in $K$, then every copy $r \in \{1, \dots, m\}$ has $M(u^{(r)}) \ne 0$, which by §1 (proved using $\operatorname{char}(K) = p$ and $0^0 = 1$, including vanishing at degree $0$ and degree $n$) forces $\sum_{j=1}^4 u_j^{(r)}(q_j) \ge 2n$ for **every** $r$. Since the sum over $r = 1, \dots, m$ is $2mn$, every copy must have degree **exactly** $2n$, so $u^{(r)} \in \Phi$ for all $r$, i.e., the mixed word lies in $\Phi^{\times m}$.
- Because $\mathcal{M}_m' \subseteq \mathcal{M}_m$ is an induced matching of $\Phi^{\times m}$, $q_1 = q_2 = q_3 = q_4 = q$, and the diagonal entry $c_q = \prod_{r=1}^m M(u^{(r)}(q)) \in \mathbb{F}_p^\times \subseteq K^\times$ is nonzero. Projecting onto the $s_m$ vertices in each leg and scaling leg 1 by $c_q^{-1} \in K^\times$ produces $\sum_{q=1}^{s_m} e_q^{\otimes 4}$, proving $Q_K(T_L^{\otimes m}) \ge s_m$ and $\liminf_{m \to \infty} Q_K(T_L^{\otimes m})^{1/m} \ge p$. A 1-vs-3 leg flattening of $T_L^{\otimes m}$ has rank $\le \dim(K^{\mathbb{F}_p^m}) = p^m$, giving the matching upper bound $\widetilde{Q}_K(T_L) = p$.

---

### 2.5 Line-by-Line Audit of Finite AP Checks (`check_four_ap_shared_potential.py` & `check_four_ap_recurrence.py`) & Exact $p = 3$ Hand Proof

1. **`check_four_ap_recurrence.py`:**
   - `direct_moments(p)`: Evaluates $M(i_1, i_2, i_3, i_4) \bmod p$ directly from $\sum_{a, d \in \mathbb{F}_p}$ for 4-AP forms $(a, a+d, a+2d, a+3d)$ using `pow(0, 0, p) == 1` ($0^0 = 1$) on $S$ ($\Theta(p^5)$ ops), and for **`p <= 7`** ($p \in \{5, 7\}$) exhaustively verifies $M(i) \equiv 0 \pmod p$ for all $\sum i_j < 2(p-1)$.
   - `coefficient_row(p, a, b, c, e, inverses)`: Computes $f_k \bmod p$ for $l \le k \le h$, asserting $f_l = \binom{c}{l}(a - b)^l \not\equiv 0 \pmod p$. **Subtle correctness check at `k = low > 0`:** Although `previous` is initialized to `0` (whereas $f_{l-1}$ need not vanish mod $p$ when $l = c + e - p + 1 > 0$), at $k = l$ the multiplier `back = a * b * (c + e - l + 1) = a * b * p` vanishes modulo $p$! Thus `back * previous` is exact mod $p$ for $k = l$, and all subsequent $f_k \bmod p$ ($l \le k \le h$) are exact.
   - `continuant(p, a, b, c, e, k, gap)`: Computes $P_{\text{gap}-1}(e) \bmod p$ via the cleared recurrence of §1.
   - `check_prime(p)`: Verifies across all $4! = 24$ leg permutations that $M(i) \equiv \beta_u^c \beta_v^e f_k \pmod p$ on $S$, that no adjacent zeros occur (`gap > 1`), that `continuant(...) == 0` at every zero pair, and that at fixed $(c, k, t)$ at most $t - 1$ values of $e$ occur. **Note:** `ArgumentParser` is imported on line 1, but no `if __name__ == "__main__":` block is included.

2. **`check_four_ap_shared_potential.py`:**
   - `support(p)`: Sets $X = x, Y = x + d$, so $x + 2d = 2(Y - \frac{1}{2} X)$ and $x + 3d = 3(Y - \frac{2}{3} X)$, i.e. $a \equiv -2^{-1}, b \equiv -2 \cdot 3^{-1} \pmod p$ (distinct and nonzero for $p \ge 5$). Yields `(n - k, n - c - e + k, c, e)` whenever $f_k \not\equiv 0 \pmod p$; since $2^c 3^e \in \mathbb{F}_p^\times$, this enumerates $\Phi$ bijectively in $O(p^3)$ time.
   - `certify(p)`: Builds the four $p \times p$ matrices `blocks[i]` representing $(A' A'^\mathsf{T})_{i, \bullet}$ acting on a **shared leg potential** $U = (u, u, u, u) \in \mathbb{Q}^{4p}$. *(Algebraic reason a shared $u$ exists: the Klein four-group $V_4 \subset S_4$ preserves the cross-ratio of any four distinct points in $\mathbb{P}^1(\mathbb{F}_p)$, so $\operatorname{PGL}_2(\mathbb{F}_p)$ + leg rescalings make $\Phi$ transitive across all 4 legs!)* Fixes the 1D affine gauge $\tilde{u}_t = t - n/2$ by setting $u_{p-1} = 0$, solves the $(p-1) \times (p-1)$ rational system in exact `sympy` `DomainMatrix` RREF (`solve_den`), and **independently verifies in exact integer arithmetic**:
     1. `denominator > 0` and `block * Matrix(u) == Matrix([denominator] * p)` for all 4 legs $i \in \{0,1,2,3\}$;
     2. `weight = sum(u[t] for t in row) >= 0` for all $x \in \Phi$ (certifying $P(x) = \frac{\text{weight}(x)}{p \cdot \text{denominator}}$ is a valid probability law on $\Phi$ with exact $1/p$ leg marginals);
     3. `norm == 4 * denominator * sum(u)` (exact Gram identity for $c = \text{norm} / (p \cdot \text{denominator})^2$);
     4. Exact `Fraction` inequalities `short = p * pair_count**2 * collision**3 <= 1` and `long = p * ((p+1)//2)**2 * collision <= 1`.
   - **Primes & forms covered:** Default `__main__` loop covers the **24 primes $5 \le p \le 101$** (`primerange(5, 102)`), **exclusively for the 4-AP forms** (cross-ratio orbit $\{-1, 2, 1/2\}$), not general cross-ratios $\lambda \in \mathbb{F}_p \setminus \{0, 1\}$, and does **not** establish $p_0 \le 103$.

3. **Bonus Exact Hand Proof for $p = 3$ (All Pairwise Independent Forms over $\mathbb{F}_3$):**
   - Since $|\mathbb{P}^1(\mathbb{F}_3)| = 4$, *every* quadruple of pairwise linearly independent forms over $\mathbb{F}_3$ is $\operatorname{GL}_2(\mathbb{F}_3)$-equivalent up to nonzero leg scalings to $(X, Y, X+Y, X+2Y)$ ($A = 1, B = 2, n = 2$). (Note 4-AP $a + (j-1)d$ fails pairwise independence at $p = 3$ since $a + 3d = a$.)
   - $|S| = |\{i \in \{0,1,2\}^4 : \sum i_j = 4\}| = \binom{4}{2} + \frac{4!}{2!} + 1 = 19$. Checking $f_k = [z^k](1 + z)^c (1 + 2z)^e \bmod 3$ over $0 \le c, e \le 2$, the **unique** zero in $[l, h]$ occurs at $(c, e) = (1, 1), k = 1$ since $(1 + z)(1 + 2z) \equiv 1 + 0z + 2z^2 \pmod 3$, deleting the single central point $(1, 1, 1, 1)$!
   - Thus $|\Phi| = 18$, and **each digit $0, 1, 2$ appears in exactly $6$ edges per leg** ($t = 0, 2$ have $3 + 3 = 6$ from permutations of $(2,2,0,0)$ and $(2,1,1,0)$; $t = 1$ has $6$ from $(2,1,1,0)$ after removing $(1,1,1,1)$)!
   - Hence the **uniform distribution $P(x) = 1/18$ on $\Phi$** already has exact uniform marginals ($6/18 = 1/3$) on all 4 legs, with $c = 1/18$, $L = (3+1)/2 = 2$, and $R_\Phi = R_0 - 3^2 + 2^2 = 45 - 9 + 4 = 40$:
     $$p L^2 c = 3 \cdot 4 \cdot \frac{1}{18} = \frac{2}{3} \le 1, \qquad p R_\Phi^2 c^3 = \frac{3 \cdot 40^2}{18^3} = \frac{200}{243} < 1.$$
     Therefore $\widetilde{Q}_K(T_L) = 3$ holds unconditionally at $p = 3$ for every field $K$ of characteristic $3$!

---

## 3. Summary of Defects, Counterexamples & Compact Replacements

| Location | Earliest Invalid Step / Gap | Counterexample / Diagnosis | Compact Replacement Wording / Fix |
| :--- | :--- | :--- | :--- |
| **§4 (Context)** | *"Tag the four columns by $0,1,2,3$ in one additional dimension. This gives $D_{\mathrm{rank}}(n) \le F(n) \le D_{\mathrm{rank}}(n+1)$."* | **Counterexample ($p \in \{2, 3\}$):** At $p = 3$, $a + 3d = a$; at $p = 2$, $a + 2d = a$. No 4-AP in $\mathbb{F}_p^{n+1}$ has pairwise distinct entries, so $\widetilde{T} \equiv 0$ witnesses $D_{\mathrm{rank}}(n+1) = 0 < 1 \le F(n)$ (tags $0,1,2,3 \bmod p$ collide). | Prepend: *"Fix a prime $p \ge 5$ (so $0,1,2,3 \in \mathbb{F}_p$ are distinct) and a coefficient field."* |
| **Appendix C, Claim & §4** | Connecting $p \ge p_0$ (Claim) with $5 \le p \le 101$ (finite AP check) and 4-AP specialization at $p \in \{2,3\}$. | §3 uses ineffective Arzelà–Ascoli compactness, so **$p_0 \le 103$ is unproved** (leaving $[103, p_0)$ open even for 4-APs, and $[5, p_0)$ open for general cross-ratios). At $p=2$ no 4 pairwise independent forms exist; at $p=3$, 4-AP has $L_1 = L_4$. | State Theorem 1 ($p \ge p_0 \ge 5$, general $L_1,\dots,L_4$) and Theorem 2 ($5 \le p \le 101$ for 4-AP, plus $p = 3$ for $(X,Y,X+Y,X+2Y)$) as distinct theorems (or make $M$ effective via $G = I_4 \otimes D_p + (J_4 - I_4) \otimes B_p$). |
| **Appendix C, §4** | Prose gives coarse condition $p R_0^2 c^3 \le 1$, whereas script checks `short` $= p R_\Phi^2 c^3 \le 1$; CVZ/AVZ stated with arbitrary $R \supseteq \operatorname{supp}(Q)$. | **Counterexample ($p = 5$):** For 4-AP at $p = 5$, $|\Phi| = 79$ and $R_0 = 325$, so every law on $\Phi$ has $c \ge 1/79$ and $p R_0^2 c^3 \ge \frac{5 \cdot 325^2}{79^3} = \frac{528125}{493039} > 1$. Only $R_\Phi \le R_0$ passes at $p = 5$. | Write: *"Since $R = \operatorname{supp}(Q) \subseteq \Phi^2$, $|R| \le R_\Phi := \max_{i<j} \sum_{a,b} |\Phi_{i,j}(a,b)|^2 \le R_0 = (p^4+p^2)/2$, so $p L^2 c \le 1$ and $p R_\Phi^2 c^3 \le 1$ suffice (and $R_\Phi \le R_0$ suffices asymptotically),"* use $\max\big(0, \max_Q \frac{H(Q)-h}{r(\operatorname{supp} Q)}\big)$, and cite CVZ/AVZ explicitly. |
| **`check_four_ap_recurrence.py`** | Unused `from argparse import ArgumentParser` and missing `__main__` entrypoint. | Running `python check_four_ap_recurrence.py` directly executes zero checks. | Add `if __name__ == "__main__": for p in (map(int, sys.argv[1:]) if len(sys.argv) > 1 else [5, 7, 11, 13, 17, 19]): check_prime(p)` (and drop unused `ArgumentParser`). |

---

## 4. Required Deliverables

### 4.1 Proposed Abstract

> Let $L_1, L_2, L_3, L_4$ be pairwise linearly independent linear forms in two variables over $\mathbb{F}_p$, and let $T_L = \sum_{a,d \in \mathbb{F}_p} \bigotimes_{j=1}^4 e_{L_j(a,d)}$ be the associated $p \times p \times p \times p$ subspace tensor over a field $K$ of characteristic $p$. While combinatorial induced matchings in the $m$-fold product support of $T_L$ (such as four-term arithmetic progressions when $L_j(a,d) = a + (j-1)d$) grow strictly slower than $p^m$, we prove that there exists an absolute constant $p_0$ such that for every prime $p \ge p_0$, independent $K$-linear restrictions on the four legs achieve the maximal asymptotic subrank $\widetilde{Q}_K(T_L) = \lim_{m \to \infty} Q_K(T_L^{\otimes m})^{1/m} = p$, uniformly across the four forms. In characteristic $p$, a Vandermonde basis change annihilates all moments of total degree below $2(p-1)$ and isolates a tight central cube slice punctured by at most $O(p^{5/3})$ zeros per leg-digit, established via a three-term Jacobi-polynomial recurrence and continuant degree bound. Repairing an explicit continuum uniform-marginal potential on the punctured slice and applying the tight-hypergraph induced matching theorem of Christandl–Vrana–Zuiddam and Arunachalam–Vrana–Zuiddam yields matching rate $p$, which lifts to $T_L^{\otimes m}$ by degree-shell pigeonholing. Exact rational certificates additionally verify $\widetilde{Q}_K(T_L) = p$ at $p = 3$ for all pairwise independent forms and at all 24 primes $5 \le p \le 101$ for the four-term arithmetic progression tensor.

---

### 4.2 Exact Theorem Statements

**Model of Restriction (Linear Subrank):** For a 4-tensor $T \in V_1 \otimes V_2 \otimes V_3 \otimes V_4$ over a field $K$, the *linear subrank* $Q_K(T)$ is the largest integer $s \ge 0$ for which there exist four $K$-linear maps $A_j : V_j \to K^s$ ($j = 1, 2, 3, 4$) satisfying $(A_1 \otimes A_2 \otimes A_3 \otimes A_4)(T) = \sum_{q=1}^s e_q^{\otimes 4}$ (purely algebraic multilinear restriction; no topological/border degeneration is used). Its *asymptotic linear subrank* is $\widetilde{Q}_K(T) = \lim_{m \to \infty} Q_K(T^{\otimes m})^{1/m} = \sup_{m \ge 1} Q_K(T^{\otimes m})^{1/m}$.

> **Theorem 1 (Uniform Asymptotic Linear Subrank in Matching Characteristic).** *There exists an absolute constant $p_0 \ge 5$ such that the following holds for every prime $p \ge p_0$. Let $L_1, L_2, L_3, L_4 : \mathbb{F}_p^2 \to \mathbb{F}_p$ be four $\mathbb{F}_p$-linear forms, any two of which are linearly independent over $\mathbb{F}_p$, and let $K$ be any field with $\operatorname{char}(K) = p$. Set*
> $$T_L = \sum_{a, d \in \mathbb{F}_p} e_{L_1(a,d)} \otimes e_{L_2(a,d)} \otimes e_{L_3(a,d)} \otimes e_{L_4(a,d)} \in (K^{\mathbb{F}_p})^{\otimes 4}.$$
> *Then $\widetilde{Q}_K(T_L) = p$. In particular, for every prime $p \ge p_0$ and every field $K$ of characteristic $p$, the four-term arithmetic progression tensor $T_{4\text{-AP}}$ ($L_j(a,d) = a + (j-1)d$) satisfies $\widetilde{Q}_K(T_{4\text{-AP}}) = p$.*

> **Theorem 2 (Small-Prime Exact Rational Certificates).**
> *(a) For $p = 3$, every quadruple of pairwise linearly independent linear forms $L_1, \dots, L_4$ in two variables over $\mathbb{F}_3$ and every field $K$ of characteristic $3$ satisfies $\widetilde{Q}_K(T_L) = 3$.*
> *(b) (Computer-assisted via exact rational arithmetic in `check_four_ap_shared_potential.py`.) For each of the 24 primes $5 \le p \le 101$ and every field $K$ of characteristic $p$, the four-term arithmetic progression tensor $T_{4\text{-AP}}$ ($L_j(a,d) = a + (j-1)d$) satisfies $\widetilde{Q}_K(T_{4\text{-AP}}) = p$.*

---

### 4.3 Strongest Potential Prior-Art Collision (with Primary Reference)

- **Primary Reference:** **S. Arunachalam, P. Vrana, and J. Zuiddam**, *"Asymptotic induced matching number of hypergraphs: tight hypergraphs"*, arXiv:2207.03999 (2022; *Electron. J. Combin.* 31(1), 2024, Theorem 1.3), together with **J. Zuiddam**, *"Algebraic complexity, asymptotic spectra and entanglement polytopes"* (PhD thesis, University of Amsterdam, 2018, Theorem 1.2.4, joint with M. Christandl and P. Vrana) and **V. Strassen**, *"Degeneration and complexity of bilinear maps: some asymptotic results"*, *J. Reine Angew. Math.* 413 (1991), 127–180 (Theorem 5.4).
- **Nature of Potential Collision:**
  1. **Unpunctured central 4-cube slice (§2):** AVZ (2022/2024) develop Theorem 1.3 specifically to evaluate asymptotic induced matching rates of structured tight $k$-partite hypergraphs, including discrete cube/simplex hyperplane slices $\{i \in \{0,\dots,n\}^k : \sum_{j=1}^k i_j = s\}$ via maximum-entropy uniform-marginal potentials and collision-rank bounds. One must verify directly against AVZ (2022/2024) whether the continuum central 4-cube slice analysis (or an equivalent maximum-entropy bound proving induced matching rate $p$ on the *full* slice $S = \{\sum_{j=1}^4 i_j = 2n\}$) already appears there.
  2. **Subspace / MDS / polynomial-filtration tensors in characteristic $p$ (§1, §3–§4):** Transforming additive group/linear-form tensors in characteristic $p$ into degree-filtered polynomial tensors via Vandermonde/Fermat goes back for 3-tensors to Strassen (1991). While the $O(p^{5/3})$ Jacobi/continuant zero-gap bound (§1) and discrete marginal repair on the *punctured* slice $\Phi \subsetneq S$ (§3) appear tailored specifically to 2-variable 4-form moments mod $p$, one must check Zuiddam (2018), Christandl–Vrana–Zuiddam (*J. Amer. Math. Soc.* 36 (2023), 31–79), and follow-up works on subspace/Latin-square tensors to ensure $\widetilde{Q}_{\mathbb{F}_p}(T_L) = p$ for $[4, 2, 3]_p$ MDS subspace tensors has not been derived by another reduction (e.g., degeneration from polynomial multiplication).

---

### 4.4 The Single Most Valuable Question a Specialist Could Answer

> **Question (Characteristic Dependence vs. $\operatorname{AME}(4, p)$ Distillation):** *For $p \ge 3$ and pairwise linearly independent forms $L_1, \dots, L_4$ over $\mathbb{F}_p$, what is $\widetilde{Q}_{\mathbb{C}}(T_L)$ in characteristic $0$ — where $\frac{1}{p} T_L \in (\mathbb{C}^p)^{\otimes 4}$ is the canonical 4-party Absolutely Maximally Entangled / Graeco–Latin square state $\operatorname{AME}(4, p)$ (all 1-body reduced density matrices equal to $\frac{1}{p} I_p$, so all Strassen quantum functionals equal $p$, yet invariant in support size $p^2$ under the DFT and lacking any obvious $\mathbb{Z}$-tight basis)?*

- **Why this single question has maximum scientific leverage:**
  - If $\widetilde{Q}_{\mathbb{C}}(T_L) < p$, then $T_L$ (an explicit $\{0, 1\}$-tensor!) provides a **strict field-characteristic separation for asymptotic subrank** ($\widetilde{Q}_{\mathbb{F}_p}(T_L) = p > \widetilde{Q}_{\mathbb{C}}(T_L)$), elevating Appendix C from a technical appendix to a major standalone result in algebraic complexity and quantum entanglement theory.
  - Conversely, if a specialist knows a characteristic-free proof that $\widetilde{Q}_K(T_L) = p$ (or knows $\operatorname{AME}(4, p) \to \operatorname{GHZ}_4$ asymptotic SLOCC distillation rate over $\mathbb{C}$), that immediately settles whether the $\operatorname{char}(K) = p$ hypothesis is essential or removable.

---

### 4.5 Explicit Separation of Evidentiary Dependencies

1. **Pure Mathematical Deductions (Verified Completely by Hand in This Audit):**
   - Invertibility of $V$ under $0^0 = 1$, monoid/binomial identities on $\mathbb{F}_p^2$, vanishing of $M(i)$ for $\sum i_j < 2n$, and survival of uniquely $(n, n)$ on $S$ when $\operatorname{char}(K) = p$.
   - Every step of §1's $O(p^{5/3})$ Lemma: rescaling to $X+AY, X+BY$, $f_l = \binom{c}{l}(A-B)^l \not\equiv 0 \pmod p$, 3-term recurrence, $2 \le s - k + 1 \le p - 1$ for $l < k < h$, exclusion of adjacent zeros including at $h$, cleared continuant recurrence $P_v(E)$ of exact degree $v$ and leading coefficient $B^v$, and gap counting ($< \frac{5}{2} p^{5/3}$ for all $p \ge 2$).
   - Every step of §2: fiber lengths $1 - |u+v|$ and $D(u) = 3/4 - u^2$, ODE $(3 - t^2) F'' = 6 F \implies (Dg)'' = 6g$, constancy $= 1$ of the marginal, $c_0,\dots,c_4$, ratio $< 1/3$, positivity of $g$, $F(1) > 34/15$, $F'(1) \le 2069/630$, $C \le 16552/10491 < 79/50 < 4^{1/3}$, and bit margin $\frac{2}{3} - \log_2(16552/10491) = 0.0088133\dots > 0.0088$.
   - Every step of §3: $K_p = \ker(G)$, $K = \ker(\mathcal{G})$, Arzelà–Ascoli uniform inverse bound on $K_p^\perp$, $\|G' - G\|_{\infty \to \infty} = O(p^{-1/3})$, $G'(K_p) = 0$ and $G'(K_p^\perp) \subseteq K_p^\perp$, $\mathbf{1} \in K_p^\perp$, positivity and marginals of $P_p$, and uniform Gram limit $p^3 c \to C$ (while confirming $p_0$ is ineffective).
   - First-principles verification of the $k = 4$ tight-hypergraph exponent $2/r = (k-2)/r$ and 8-uniform-marginal quantifier, all three cases ($r = 2$; $r = 1, \|\nu\|_\infty \ge 2$; $r = 1, \nu = \pm(e_i - e_j)$), exact identity $R_0 = (p^4 + p^2)/2$, degree-shell lifting from $\Phi^{\times m}$ to $T_L^{\otimes m}$, and validity over arbitrary extensions $K/\mathbb{F}_p$.
   - Small-prime exact deductions: §4 Context counterexample at $p \in \{2, 3\}$ ($D_{\mathrm{rank}}(n+1) = 0 < F(n)$); complete hand proof of $\widetilde{Q}_K(T_L) = 3$ at $p = 3$ ($|\Phi| = 18$, $R_\Phi = 40$); exact hand proof at $p = 5$ that $|\Phi| = 79$ and the coarse bound $p R_0^2 c^3 \ge \frac{528125}{493039} > 1$ fails while $R_\Phi$ repairs it; algebraic soundness of every verification check in `check_four_ap_shared_potential.py` and `check_four_ap_recurrence.py` (including why `previous = 0` at `k = low > 0` is exact mod $p$).

2. **Computational Dependencies (Not Executed in Read-Only Sandbox):**
   - Actual execution of `python check_four_ap_shared_potential.py` across `primerange(5, 102)` (relying on `sympy` exact rational RREF + Python exact integer/`Fraction` checks) to confirm that all 24 primes $5 \le p \le 101$ print `PASS` without raising `ArithmeticError` (Theorem 2(b)).
   - Actual execution of `check_prime(p)` in `check_four_ap_recurrence.py` (which is supplementary/redundant with the rigorous algebraic proofs in §1, and lacks a `__main__` entrypoint as printed).

3. **External Source Dependencies (Not Present Verbatim in Sandbox):**
   - Exact hypotheses and proof details of **Christandl–Vrana–Zuiddam (Theorem 1.2.4)** and **Arunachalam–Vrana–Zuiddam (Theorem 1.3)** for asymptotic induced matchings in tight hypergraphs (whose $k = 4$ random-hashing rate formula we independently verified from first principles above, modulo standard Behrend sphere constructions and type-class counting).
   - Direct literature check of full texts of **Arunachalam–Vrana–Zuiddam (arXiv:2207.03999 / *Electron. J. Combin.* 2024)**, **Zuiddam (2018 thesis)**, and **Christandl–Vrana–Zuiddam (*JAMS* 2023)** to confirm the exact extent of any overlap on the unpunctured central 4-cube slice $S$ or $[4, 2, 3]_p$ subspace tensors.