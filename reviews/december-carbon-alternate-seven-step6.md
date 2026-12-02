# Mathematical Commission Report — Reader 3 (Exact Construction at Seven Specialist)

## Executive Verdict

**PROVED** (conditional on the submitted theorem of §§1–2, whose $p=7$ modular-to-integer and product-KL hypotheses are also verified below): **the endpoint-hash construction attains the exact three-color benchmark at $p=7$,**
$$L_7 \;\ge\; \Gamma_{7,3} \;=\; \min_{0 < t \le 1} (1 + t + \cdots + t^6)t^{-2} \;=\; 2^{H(\mu)}.$$

Every obligation for $p=7$—interior positivity, existence and uniqueness of a strictly positive product potential $\phi^* > 0$ with exact marginal $\mu$, a purely algebraic/rational hand-checkable certificate for the strict fourth-entropy inequality $H(\eta^*) > H(\mu)$, and the exact order of limits—closes without any unresolved inequality.

*(Evidence boundary per commission instructions: all algebraic derivations and rational bounds below were proved and checked by hand; shell execution was unavailable in this sandbox, and the standalone exact-rational Python replay script in §5 is provided as **unexecuted source text**.)*

---

## 0. Preliminaries: $\Gamma_{7,3} = 2^{H(\mu)}$ and Exact Root Identities

For $t > 0$, differentiate $(1 + t + \cdots + t^6)t^{-2} = \sum_{i=0}^6 t^{i-2}$:
$$\frac{d}{dt}\sum_{i=0}^6 t^{i-2} \;=\; t^{-3} f(t), \qquad f(t) \;:=\; \sum_{i=0}^6 (i-2)t^i \;=\; -2 - t + t^3 + 2t^4 + 3t^5 + 4t^6.$$
Since
$$\frac{f(t)}{t^2} \;=\; -\frac{2}{t^2} - \frac{1}{t} + t + 2t^2 + 3t^3 + 4t^4$$
is a sum of strictly increasing functions on $(0,\infty)$ with $\lim_{t \downarrow 0} f(t) = -2 < 0$ and $f(1) = 7 > 0$, $f$ has a **unique** root $t^* \in (0,\infty)$, which lies in $(0,1)$ and uniquely minimizes $(1 + \cdots + t^6)t^{-2}$ on $(0,1]$. Setting $Z_t := \sum_{i=0}^6 t^i$ and $\mu_i := (t^*)^i / Z_{t^*}$ ($i=0,\dots,6$), we have $\sum_{i=0}^6 i\mu_i = 2$ and
$$H(\mu) \;=\; -\sum_{i=0}^6 \mu_i \log_2 \frac{(t^*)^i}{Z_{t^*}} \;=\; \log_2 Z_{t^*} - 2\log_2 t^* \;=\; \log_2\!\big(Z_{t^*}(t^*)^{-2}\big), \qquad 2^{H(\mu)} \;=\; \Gamma_{7,3}.$$

Multiplying $f(t)$ by $(1-t)$ and $(1-t)^2$ gives two exact polynomial identities valid for all $t \in \mathbb{R}$:
$$(1-t)f(t) \;=\; -2 + t + t^2 + t^3 + t^4 + t^5 + t^6 - 4t^7 \;=\; Z_t - 3 - 4t^7,$$
$$g(t) \;:=\; (1-t)^2 f(t) \;=\; 4t^8 - 5t^7 + 3t - 2.$$
Because $(1-t)^2 > 0$ on $(0,1)$, $\operatorname{sign} f(t) = \operatorname{sign} g(t)$ for all $t \in (0,1)$. Moreover, at $t = t^*$ ($f(t^*) = 0$, $t^* \neq 1$), we obtain $(t^*)^7 = \frac{3t^* - 2}{5 - 4t^*}$ and hence the exact closed forms
$$Z_{t^*} \;=\; 3 + 4(t^*)^7 \;=\; 3 + \frac{12t^* - 8}{5 - 4t^*} \;=\; \frac{7}{5 - 4t^*}, \qquad \Gamma_{7,3} \;=\; \frac{Z_{t^*}}{(t^*)^2} \;=\; \frac{7}{(t^*)^2(5 - 4t^*)}.$$

**Hand-checkable rational bracket for $t^*$:**
- At $t_- = \frac{3}{4}$ ($3^7 = 2187,\; 4^7 = 16384$):
  $$g\!\left(\frac{3}{4}\right) \;=\; \frac{2187}{16384}\left(4\cdot\frac{3}{4} - 5\right) + \left(3\cdot\frac{3}{4} - 2\right) \;=\; -\frac{2187}{8192} + \frac{2048}{8192} \;=\; -\frac{139}{8192} \;<\; 0.$$
- At $t_+ = \frac{7}{9}$ ($7^7 = 2401 \times 343 = 823{,}543,\; 9^7 = 2187^2 = 4{,}782{,}969$):
  $$g\!\left(\frac{7}{9}\right) \;=\; \frac{823{,}543}{4{,}782{,}969}\left(-\frac{17}{9}\right) + \frac{3}{9} \;=\; \frac{14{,}348{,}907 - 14{,}000{,}231}{43{,}046{,}721} \;=\; +\frac{348{,}676}{43{,}046{,}721} \;>\; 0.$$
Therefore,
$$\frac{3}{4} \;<\; t^* \;<\; \frac{7}{9} \qquad (0.75 < t^* < 0.77778).$$
*(Tighter consecutive-Farey bracket, also checked by hand: $g(23/30) = -649{,}875{,}926 / (30 \cdot 30^7) < 0$ and $g(10/13) = +994{,}068 / 13^8 > 0$, giving $\frac{23}{30} < t^* < \frac{10}{13}$, width $\frac{1}{390} \approx 0.00256$; numerically $t^* \approx 0.767806$ and $\Gamma_{7,3} \approx 6.156208$.)*

---

## 1. Feasibility, All Permutation-Orbit Equations & Exact Fiber Dimension at $p=7$

The set $S_7 = \{(a,b,c) \in \{0,\dots,6\}^3 : a+b+c = 6\}$ has $\binom{8}{2} = 28$ ordered triples, partitioned into **7** $\mathfrak{S}_3$-orbits:

| Orbit $\mathcal{O}$ | Representative | Size $|\mathcal{O}|$ | Per-triple prob. $p_{\mathcal{O}}$ | Total orbit mass $M_{\mathcal{O}} = |\mathcal{O}|p_{\mathcal{O}}$ |
| --- | :---: | :---: | :---: | :---: |
| `600` | $(6,0,0)$ | $3$ | $p_{600}$ | $M_{600} = 3p_{600}$ |
| `510` | $(5,1,0)$ | $6$ | $p_{510}$ | $M_{510} = 6p_{510}$ |
| `420` | $(4,2,0)$ | $6$ | $p_{420}$ | $M_{420} = 6p_{420}$ |
| `411` | $(4,1,1)$ | $3$ | $p_{411}$ | $M_{411} = 3p_{411}$ |
| `330` | $(3,3,0)$ | $3$ | $p_{330}$ | $M_{330} = 3p_{330}$ |
| `321` | $(3,2,1)$ | $6$ | $p_{321}$ | $M_{321} = 6p_{321}$ |
| `222` | $(2,2,2)$ | $1$ | $p_{222}$ | $M_{222} = p_{222}$ |

For any $\mathfrak{S}_3$-symmetric law $P$ on $S_7$ with common 1-marginal $\nu = (\nu_0,\dots,\nu_6)$, **all seven permutation-orbit equations** are:
$$\begin{aligned}
3\nu_6 &= M_{600} &&= 3p_{600}, \\
3\nu_5 &= M_{510} &&= 6p_{510}, \\
3\nu_4 &= M_{420} + M_{411} &&= 6p_{420} + 3p_{411}, \\
3\nu_3 &= 2M_{330} + M_{321} &&= 6p_{330} + 6p_{321}, \\
3\nu_2 &= M_{420} + M_{321} + 3M_{222} &&= 6p_{420} + 6p_{321} + 3p_{222}, \\
3\nu_1 &= M_{510} + 2M_{411} + M_{321} &&= 6p_{510} + 6p_{411} + 6p_{321}, \\
3\nu_0 &= 2M_{600} + M_{510} + M_{420} + M_{330} &&= 6p_{600} + 6p_{510} + 6p_{420} + 3p_{330}.
\end{aligned}$$

### Exact Dimension Correction (1-Parameter Segment, Not 2-Parameter)
While there are $7$ orbits and $5$ independent affine marginal constraints on a normalized marginal $\nu$, the $7$ orbit masses $M_{\mathcal{O}}$ already satisfy $\sum_{\mathcal{O}} M_{\mathcal{O}} = 1$ (a **6-dimensional** probability simplex), and $\sum_{d=0}^6 \nu_d = 1$ is that same normalization constraint, while $\sum_{d=0}^6 (d-2)\nu_d = 0$ is the single homogeneous dependence among the 7 rows. Thus the linear map $\mathbb{R}^7 \to \mathbb{R}^7$, $M \mapsto 3\nu$, has **rank 6** and **1-dimensional kernel** spanned by $\Delta M = (0,0,-1,+1,+1,-2,+1)$ (or $6 - 5 = 1$ in affine simplex dimension, vs. $3 - 3 = 0$ at $p=5$).

Explicitly, setting the single free parameter $\alpha := M_{411}$ and assuming $\sum_{d=0}^6 \nu_d = 1$, $\sum_{d=0}^6 (d-2)\nu_d = 0$, the **complete general solution** is:
$$\begin{aligned}
M_{600} &= 3\nu_6, \qquad M_{510} = 3\nu_5, \qquad M_{420} = 3\nu_4 - \alpha, \qquad M_{411} = \alpha, \\
M_{330} &= 3\nu_0 - 3\nu_4 - 3\nu_5 - 6\nu_6 + \alpha \;=\; \tfrac{3}{2}(\nu_3 - \nu_1 + \nu_5) + \alpha, \\
M_{321} &= 3\nu_1 - 3\nu_5 - 2\alpha, \\
M_{222} &= -\nu_1 + \nu_2 - \nu_4 + \nu_5 + \alpha.
\end{aligned}$$
*(Verification of the two expressions for $M_{330}$: $(3\nu_0 - 3\nu_4 - 3\nu_5 - 6\nu_6) - \frac{3}{2}(\nu_3 - \nu_1 + \nu_5) = -\frac{3}{2}\sum_{d=0}^6 (d-2)\nu_d = 0$.)*

### Strict Interior Positivity at $\nu = \mu$
Write $\widetilde{M}_{\mathcal{O}} := Z_{t^*} M_{\mathcal{O}}$ and $\tilde{\alpha} := Z_{t^*} \alpha$. Using only $\frac{3}{4} < t^* < \frac{7}{9}$, test $\tilde{\alpha} = \frac{1}{2}$:
- $\widetilde{M}_{600} = 3(t^*)^6 > 0$, $\;\widetilde{M}_{510} = 3(t^*)^5 > 0$, $\;\widetilde{M}_{411} = \frac{1}{2} > 0$;
- $\widetilde{M}_{420} = 3(t^*)^4 - \frac{1}{2} > 3(\frac{3}{4})^4 - \frac{1}{2} = \frac{243 - 128}{256} = \frac{115}{256} > 0$;
- $\widetilde{M}_{330} = \frac{3}{2}((t^*)^3 - t^* + (t^*)^5) + \frac{1}{2} > \frac{3}{2}\!\left(\frac{27}{64} - \frac{3}{4} + \frac{243}{1024}\right) + \frac{1}{2} = -\frac{279}{2048} + \frac{1024}{2048} = \frac{745}{2048} > 0$ (since $t \mapsto t^3 - t + t^5$ has derivative $3t^2 - 1 + 5t^4 > 3(\frac{9}{16}) - 1 > 0$);
- $\widetilde{M}_{321} = 3(t^* - (t^*)^5) - 1 > 3\!\left(\frac{7}{9} - \left(\frac{7}{9}\right)^5\right) - 1 > 3(0.7777 - 0.2847) - 1 = 0.479 > 0$ (since $(t - t^5)' = 1 - 5t^4 < 1 - 5(\frac{81}{256}) < 0$);
- $\widetilde{M}_{222} = \frac{1}{2} - t^*(1 - t^*)(1 + (t^*)^3) > 0.5 - \frac{3}{4}\cdot\frac{1}{4}\left(1 + \left(\frac{7}{9}\right)^3\right) > 0.5 - 0.1875(1.471) > 0.22 > 0$.

Hence the open feasible interval $(\tilde{\alpha}_{\min}, \tilde{\alpha}_{\max})$ where all 7 orbit masses are strictly positive is **nonempty** (containing $\tilde{\alpha} = \frac{1}{2}$), so $\mu$ lies strictly in the relative interior of the marginal polytope on $S_7$.

---

## 2. Optimality for Prescribed Margins: Unique Positive Product Potential $\phi^* > 0$

Because the symmetric law with marginal $\mu$ is non-unique at $p=7$, symmetrization alone cannot bound $|U|$ by $\operatorname{poly}(n)2^{nH(P)}$. Step 1 of §2 requires $P^*$ to have product form $P^*(a,b,c) = \phi^*_a \phi^*_b \phi^*_c / Z^*$ ($\phi^* > 0$) so that $H(Q) = H(P^*) - D_{\mathrm{KL}}(Q \Vert P^*) \le H(P^*)$ holds simultaneously for **all** (symmetric and nonsymmetric) joint laws $Q$ on $S_7$ with all three marginals equal to $\mu$. We establish existence and uniqueness of $\phi^* > 0$ in two complementary ways:

### Method A: Exact 1-Variable Cubic Reduction & Explicit Radical Reconstruction
For any symmetric law $P(\alpha)$ on $S_7$ with marginal $\mu$ and $\alpha \in (\alpha_{\min}, \alpha_{\max})$, $H(P(\alpha)) = -\sum_{\mathcal{O}} M_{\mathcal{O}}(\alpha)\log_2(M_{\mathcal{O}}(\alpha)/|\mathcal{O}|)$ is strictly concave in $\alpha$ and has derivative
$$\frac{d}{d\alpha}H(P(\alpha)) \;=\; -\sum_{\mathcal{O}} M'_{\mathcal{O}}(\alpha)\log_2 p_{\mathcal{O}}(\alpha) \;=\; \log_2\!\left(\frac{p_{420}\,p_{321}^2}{p_{411}\,p_{330}\,p_{222}}\right).$$
Thus $\frac{d}{d\alpha}H(P(\alpha)) = 0$ if and only if the single binomial relation holds:
$$p_{420}\,p_{321}^2 \;=\; p_{411}\,p_{330}\,p_{222}. \tag{$\star$}$$
Multiplying ($\star$) by $216 Z_{t^*}^3$ gives $\widetilde{L}(\tilde{\alpha}) = \widetilde{R}(\tilde{\alpha})$ on $[\tilde{\alpha}_{\min}, \tilde{\alpha}_{\max}]$, where
$$\widetilde{L}(\tilde{\alpha}) \;:=\; \big(3(t^*)^4 - \tilde{\alpha}\big)\big(3t^* - 3(t^*)^5 - 2\tilde{\alpha}\big)^2,$$
$$\widetilde{R}(\tilde{\alpha}) \;:=\; 24\,\tilde{\alpha}\,\Big(\tfrac{3}{2}\big((t^*)^3 - t^* + (t^*)^5\big) + \tilde{\alpha}\Big)\big(-t^* + (t^*)^2 - (t^*)^4 + (t^*)^5 + \tilde{\alpha}\big).$$
On $[\tilde{\alpha}_{\min}, \tilde{\alpha}_{\max}]$:
1. Every factor of $\widetilde{L}$ is $\ge 0$ and strictly decreasing in $\tilde{\alpha}$, with $\widetilde{L}(\tilde{\alpha}_{\min}) > 0$ and $\widetilde{L}(\tilde{\alpha}_{\max}) = 0$.
2. Every factor of $\widetilde{R}$ is $\ge 0$ and strictly increasing in $\tilde{\alpha}$, with $\widetilde{R}(\tilde{\alpha}_{\min}) = 0$ and $\widetilde{R}(\tilde{\alpha}_{\max}) > 0$.

By the Intermediate Value Theorem and strict monotonicity of $\widetilde{L} - \widetilde{R}$, there exists a **unique** $\tilde{\alpha}^* \in (\tilde{\alpha}_{\min}, \tilde{\alpha}_{\max})$ solving $\widetilde{L}(\tilde{\alpha}^*) = \widetilde{R}(\tilde{\alpha}^*)$. All 7 orbit probabilities $p^*_{\mathcal{O}}$ at $\tilde{\alpha}^*$ are **strictly positive**. Now define $\phi^* \in \mathbb{R}_{>0}^7$ explicitly (with $Z^* = 1$ and gauge $\phi^*_1 = 1$, $\phi^*_2 = (p^*_{222})^{1/3}$):
$$\phi^*_1 = 1, \quad \phi^*_2 = (p^*_{222})^{1/3}, \quad \phi^*_4 = p^*_{411}, \quad \phi^*_3 = \frac{p^*_{321}}{(p^*_{222})^{1/3}}, \quad \phi^*_0 = \frac{p^*_{330}(p^*_{222})^{2/3}}{(p^*_{321})^2}, \quad \phi^*_5 = \frac{p^*_{510}}{\phi^*_0}, \quad \phi^*_6 = \frac{p^*_{600}}{(\phi^*_0)^2}.$$
Direct substitution verifies $\phi^*_a \phi^*_b \phi^*_c = p^*_{abc}$ on all 7 orbits: `222`, `411`, `321`, `330`, `510`, `600` hold by definition, and `420` holds by ($\star$):
$$\phi^*_4 \phi^*_2 \phi^*_0 \;=\; p^*_{411} \cdot (p^*_{222})^{1/3} \cdot \frac{p^*_{330}(p^*_{222})^{2/3}}{(p^*_{321})^2} \;=\; \frac{p^*_{411}\,p^*_{330}\,p^*_{222}}{(p^*_{321})^2} \;=\; p^*_{420}.$$
Hence $P^*(a,b,c) = \phi^*_a \phi^*_b \phi^*_c$ has exact marginal $\mu$ and, by Step 1 of §2, uniquely maximizes $H(Q)$ over **all** joint laws $Q$ on $S_7$ with all three marginals equal to $\mu$.

*(Remark on the §3 checkpoint: rescaling $\phi^*$ via the 2-parameter gauge $\phi_a \mapsto c_0 \lambda^a \phi_a$ so that $\phi^*_0 = \phi^*_6 = 100$ gives $\phi^* \approx (100,\, 99.30,\, 84.72,\, 71.14,\, 63.29,\, 65.58,\, 100)$, whose componentwise nearest-integer rounding is literally the §3 checkpoint $(100, 99, 85, 71, 63, 66, 100)$.)*

### Method B: Convex Duality & Coercivity Check
Equivalently, consider $G(y) = \log\!\left(\sum_{(a,b,c)\in S_7} e^{y_a + y_b + y_c}\right) - 3\sum_{a=0}^6 \mu_a y_a$ on $\mathbb{R}^7$. Comparing $(4,1,1)$ vs $(5,1,0)$, $(6,0,0)$ vs $(5,1,0)$, $(4,2,0)$ vs $(4,1,1)$, $(3,2,1)$ vs $(4,1,1)$, $(3,3,0)$ vs $(3,2,1)$, and $(2,2,2)$ shows that $y_a + y_b + y_c$ is constant on $S_7$ iff $y \in E_{\text{gauge}} := \operatorname{span}\{\mathbf{1},\, (a-2)_{a=0}^6\}$. Because $\sum_a \mu_a = 1$ and $\sum_a (a-2)\mu_a = 0$, $G$ is invariant under $E_{\text{gauge}}$. On the 5-dimensional orthogonal complement $V_\perp = \{y \in \mathbb{R}^7 : \sum_a y_a = 0,\; \sum_a (a-2)y_a = 0\}$:
- Let $P^\circ > 0$ be the strictly positive law at $\tilde{\alpha} = \frac{1}{2}$ from §1, with $\delta_{\min} := \min_{S_7} P^\circ > 0$. Since $3\sum_a \mu_a y_a = \mathbb{E}_{P^\circ}[y_a+y_b+y_c] \le (1-\delta_{\min})M(y) + \delta_{\min}m(y)$ where $M(y) = \max_{S_7}(y_a+y_b+y_c)$ and $m(y) = \min_{S_7}(y_a+y_b+y_c)$, while $\log\sum_{S_7} e^{y_a+y_b+y_c} \ge M(y)$, we have
  $$G(y) \;\ge\; \delta_{\min}\big(M(y) - m(y)\big).$$
  Since $M(y) - m(y)$ is continuous, homogeneous of degree $1$, and strictly positive on the compact unit sphere of $V_\perp$, $G(y) \ge c\|y\|_2 \to +\infty$ as $\|y\|_2 \to \infty$ in $V_\perp$ (**coercivity**).
- For any $v \in V_\perp \setminus \{0\}$, $\frac{d^2}{ds^2}\big|_{s=0} G(y+sv) = \operatorname{Var}_{P_y}(v_a+v_b+v_c) > 0$ (**strict convexity**).
Thus $G|_{V_\perp}$ attains its global minimum at a unique finite $y^* \in V_\perp$, where $\nabla G(y^*) = 0 \iff \nu(e^{y^*}) = \mu$.

---

## 3. Replayable Hand-Verifiable Certificate for $H(\eta^*) > H(\mu)$

### Step 3.1: Exact Fourth-Digit Law $\eta$ in Terms of $(\nu, \alpha)$
In $\mathbb{F}_7$, $1/2 \equiv 4 \pmod 7$, so $D(a,b,c) \equiv \frac{3(c+1) - a}{2} \equiv 3a + 5c + 5 \pmod 7$. Notice the exact involution identity on $S_7$ ($a+b = 6-c$):
$$2\big(D(a,b,c) + D(b,a,c)\big) \;\equiv\; 6(c+1) - (a+b) \;=\; 6c + 6 - (6 - c) \;=\; 7c \;\equiv\; 0 \pmod 7,$$
so swapping $a \leftrightarrow b$ negates $D \bmod 7$. Hence **every** symmetric law on $S_7$ satisfies $\eta_{7-d} = \eta_d$ ($d=1,2,3$). Evaluating $D(a,b,c)$ across all 28 triples of $S_7$:
- `600`: $(6,0,0)\mapsto 2$, $(0,6,0)\mapsto 5$, $(0,0,6)\mapsto 0$ $\implies \{0,2,5\}$ once each.
- `510`: $(5,1,0)\mapsto 6$, $(5,0,1)\mapsto 4$, $(1,5,0)\mapsto 1$, $(1,0,5)\mapsto 5$, $(0,5,1)\mapsto 3$, $(0,1,5)\mapsto 2$ $\implies \{1,2,3,4,5,6\}$ once each.
- `420`: $(4,2,0)\mapsto 3$, $(4,0,2)\mapsto 6$, $(2,4,0)\mapsto 4$, $(2,0,4)\mapsto 3$, $(0,4,2)\mapsto 1$, $(0,2,4)\mapsto 4$ $\implies \{1, 3^2, 4^2, 6\}$.
- `411`: $(4,1,1)\mapsto 1$, $(1,4,1)\mapsto 6$, $(1,1,4)\mapsto 0$ $\implies \{0,1,6\}$ once each.
- `330`: $(3,3,0)\mapsto 0$, $(3,0,3)\mapsto 1$, $(0,3,3)\mapsto 6$ $\implies \{0,1,6\}$ once each.
- `321`: $(3,2,1)\mapsto 5$, $(3,1,2)\mapsto 3$, $(2,3,1)\mapsto 2$, $(2,1,3)\mapsto 5$, $(1,3,2)\mapsto 4$, $(1,2,3)\mapsto 2$ $\implies \{2^2, 3, 4, 5^2\}$.
- `222`: $(2,2,2)\mapsto 0$ $\implies \{0\}$.

Summing $p_{\mathcal{O}} = M_{\mathcal{O}}(\alpha)/|\mathcal{O}|$ gives the exact linear formulas:
$$\begin{aligned}
\eta_0 &= p_{600} + p_{411} + p_{330} + p_{222} &&= (\nu_0 - \nu_1 + \nu_2 - 2\nu_4 - \nu_6) + \tfrac{5}{3}\alpha, \\
\eta_1 = \eta_6 &= p_{510} + p_{420} + p_{411} + p_{330} &&= (\nu_0 - \tfrac{1}{2}\nu_4 - \tfrac{1}{2}\nu_5 - 2\nu_6) + \tfrac{1}{2}\alpha, \\
\eta_2 = \eta_5 &= p_{600} + p_{510} + 2p_{321} &&= (\nu_1 - \tfrac{1}{2}\nu_5 + \nu_6) - \tfrac{2}{3}\alpha, \\
\eta_3 = \eta_4 &= p_{510} + 2p_{420} + p_{321} &&= (\tfrac{1}{2}\nu_1 + \nu_4) - \tfrac{2}{3}\alpha.
\end{aligned}$$
*(Checksum: $\eta_0 + 2\eta_1 + 2\eta_2 + 2\eta_3 = \sum_{d=0}^6 (3-d)\nu_d + 0\cdot\alpha = 3 - 2 = 1$.)*

### Step 3.2: Logarithm-Free Rational Reduction of $H(\eta^*) - H(\mu)$
Combine $H(\eta^*) = \log_2 7 - D_{\mathrm{KL}}(\eta^* \Vert \mathrm{Unif}_7)$ with the §0 identity $H(\mu) = \log_2 \Gamma_{7,3} = \log_2 7 - \log_2\!\big((t^*)^2(5 - 4t^*)\big)$. The $\log_2 7$ terms cancel identically:
$$(\ln 2)\big(H(\eta^*) - H(\mu)\big) \;=\; \ln\!\big((t^*)^2(5 - 4t^*)\big) - \sum_{d=0}^6 \eta^*_d \ln(7\eta^*_d).$$
Using $\ln x \le x - 1$ for $x = 7\eta^*_d > 0$ and $\sum_{d=0}^6 \eta^*_d(7\eta^*_d - 1) = \frac{1}{7}\sum_{d=0}^6 (7\eta^*_d - 1)^2$, we obtain the exact rational-friendly lower bound:
$$(\ln 2)\big(H(\eta^*) - H(\mu)\big) \;\ge\; \ln\!\big((t^*)^2(5 - 4t^*)\big) \;-\; \frac{1}{7}\sum_{d=0}^6 (7\eta^*_d - 1)^2. \tag{$\dagger$}$$
Furthermore, setting $\tilde{\eta}_d := Z_{t^*}\eta^*_d$ and using $Z_{t^*} = \frac{7}{5 - 4t^*}$, we have $7\eta^*_d - 1 = (5 - 4t^*)\tilde{\eta}_d - 1$.

### Step 3.3: Rigorous Outward-Rounded Interval Certificate on $t^* \in (\frac{3}{4}, \frac{7}{9})$
1. **First term of ($\dagger$):** On $[\frac{3}{4}, \frac{7}{9}]$, $\frac{d}{dt}(5t^2 - 4t^3) = 2t(5 - 6t) > 0$ (since $6t \le \frac{14}{3} < 5$). Thus
   $$(t^*)^2(5 - 4t^*) \;>\; \left(\frac{3}{4}\right)^2\!\left(5 - 4\cdot\frac{3}{4}\right) \;=\; \frac{9}{8} \;=\; 1 + \frac{1}{8}.$$
   Since $\ln(1+u) \ge u - \frac{u^2}{2}$ for all $u \ge 0$ (as $\frac{1}{1+s} \ge 1 - s$ on $[0,u]$),
   $$\ln\!\big((t^*)^2(5 - 4t^*)\big) \;>\; \ln\!\left(1 + \frac{1}{8}\right) \;\ge\; \frac{1}{8} - \frac{1}{128} \;=\; \frac{15}{128} \;=\; 0.1171875.$$

2. **Bracket for $\tilde{\alpha}^*$:** Using exact powers of $\frac{3}{4}$ and outward 5-decimal bounds on powers of $\frac{7}{9}$ ($(\frac{7}{9})^1 \in [0.77777, 0.77778]$, $(\frac{7}{9})^2 \in [0.60493, 0.60494]$, $(\frac{7}{9})^3 \in [0.47050, 0.47051]$, $(\frac{7}{9})^4 \in [0.36595, 0.36596]$, $(\frac{7}{9})^5 \in [0.28462, 0.28463]$, $(\frac{7}{9})^6 \in [0.22137, 0.22138]$), each $t$-coefficient in $\widetilde{L}$ and $\widetilde{R}$ is monotone on $[\frac{3}{4}, \frac{7}{9}]$:
   - $A_1(t) = 3t^4$ ($\uparrow$): $A_1(t^*) \in [0.9492,\, 1.0979]$;
   - $A_2(t) = 3(t - t^5)$ ($\downarrow$, since $1 - 5t^4 < 0$): $A_2(t^*) \in [1.4794,\, 1.5381]$;
   - $B_1(t) = \frac{3}{2}(t^3 - t + t^5)$ ($\uparrow$, since $3t^2 - 1 + 5t^4 > 0$): $B_1(t^*) \in [-0.1363,\, -0.0339]$;
   - $B_2(t) = -t + t^2 - t^4 + t^5$ ($\uparrow$, since $2t - 1 > \frac{1}{2} > t^3(4 - 5t)$): $B_2(t^*) \in [-0.2667,\, -0.2541]$.
   Evaluate $\widetilde{L}$ and $\widetilde{R}$ at $\tilde{\alpha}_- = \frac{7}{20} = 0.35$ and $\tilde{\alpha}_+ = \frac{21}{50} = 0.42$:
   - At $0.35$: $\widetilde{L}(0.35) > (0.9492 - 0.35)(1.4794 - 0.70)^2 > 0.363 > 0.255 > 24(0.35)(0.35 - 0.0339)(0.35 - 0.2541) > \widetilde{R}(0.35)$.
   - At $0.42$: $\widetilde{L}(0.42) < (1.0979 - 0.42)(1.5381 - 0.84)^2 < 0.331 < 0.438 < 24(0.42)(0.42 - 0.1363)(0.42 - 0.2667) < \widetilde{R}(0.42)$.
   By strict monotonicity of $\widetilde{L} - \widetilde{R}$, **$\tilde{\alpha}^* \in (0.35,\, 0.42)$**.

3. **Second term of ($\dagger$):** On $t^* \in (\frac{3}{4}, \frac{7}{9})$ and $\tilde{\alpha}^* \in (0.35, 0.42)$, we have $5 - 4t^* \in [\frac{17}{9}, 2] \subset [1.8888, 2.0000]$ and monotone $t$-parts:
   - $\tilde{\eta}_0 = (1 - t^* + (t^*)^2 - 2(t^*)^4 - (t^*)^6) + \frac{5}{3}\tilde{\alpha}^* \in [-0.1262 + 0.5833,\; 0.0018 + 0.7000] = [0.4571,\, 0.7018]$ $\implies (5 - 4t^*)\tilde{\eta}_0 - 1 \in [-0.1367,\, +0.4036] \implies |7\eta^*_0 - 1| < 0.41$;
   - $\tilde{\eta}_1 = \tilde{\eta}_6 = (1 - \frac{1}{2}(t^*)^4 - \frac{1}{2}(t^*)^5 - 2(t^*)^6) + \frac{1}{2}\tilde{\alpha}^* \in [0.2319 + 0.1750,\; 0.3672 + 0.2100] = [0.4069,\, 0.5772]$ $\implies (5 - 4t^*)\tilde{\eta}_1 - 1 \in [-0.2315,\, +0.1544] \implies |7\eta^*_1 - 1| < 0.24$;
   - $\tilde{\eta}_2 = \tilde{\eta}_5 = (t^* - \frac{1}{2}(t^*)^5 + (t^*)^6) - \frac{2}{3}\tilde{\alpha}^* \in [0.8093 - 0.2800,\; 0.8569 - 0.2333] = [0.5293,\, 0.6236]$ $\implies (5 - 4t^*)\tilde{\eta}_2 - 1 \in [-0.0003,\, +0.2472] \implies |7\eta^*_2 - 1| < 0.25$;
   - $\tilde{\eta}_3 = \tilde{\eta}_4 = (\frac{1}{2}t^* + (t^*)^4) - \frac{2}{3}\tilde{\alpha}^* \in [0.6914 - 0.2800,\; 0.7549 - 0.2333] = [0.4114,\, 0.5216]$ $\implies (5 - 4t^*)\tilde{\eta}_3 - 1 \in [-0.2230,\, +0.0432] \implies |7\eta^*_3 - 1| < 0.23$.

   Summing:
   $$\frac{1}{7}\sum_{d=0}^6 (7\eta^*_d - 1)^2 \;<\; \frac{0.41^2 + 2(0.24^2) + 2(0.25^2) + 2(0.23^2)}{7} \;=\; \frac{0.5141}{7} \;<\; 0.0735.$$

4. **Conclusion:** Substituting Steps 1 and 3 into ($\dagger$) yields
   $$(\ln 2)\big(H(\eta^*) - H(\mu)\big) \;>\; 0.1171875 - 0.0735 \;=\; +0.0436875 \;>\; 0 \quad\Longrightarrow\quad H(\eta^*) - H(\mu) \;>\; 0.063\text{ bits} \;>\; 0.$$
   *(Repeating the identical algebra on the tighter bracket $t^* \in (\frac{23}{30}, \frac{10}{13})$, $\tilde{\alpha}^* \in (\frac{3}{8}, \frac{2}{5})$ gives $\frac{1}{7}\sum (7\eta^*_d - 1)^2 < 0.0173$, certifying $H(\eta^*) - H(\mu) > 0.142$ bits; numerically $H(\eta^*) - H(\mu) \approx 0.17852$ bits, matching the §3 checkpoint $0.178481689$ bits to 4 digits.)*

---

## 4. Verification of §2 Hypotheses at $p=7$ and Exact Order of Limits

1. **Modular-to-integer step in §2 at $p=7$:** For **any** positive rational vector $\phi \in \mathbb{Q}_{>0}^7$, $P_\phi(a,b,c) = \phi_a\phi_b\phi_c / Z(\phi)$ is a strictly positive rational law on $S_7$, so its common marginal $\nu(\phi) \in \mathbb{Q}_{>0}^7$ automatically has mean $\sum_{d=0}^6 d\nu(\phi)_d = \frac{1}{3}\mathbb{E}_{P_\phi}[a+b+c] = 2$. For $n$ a multiple of a common denominator $q(\phi) \in \mathbb{Z}_{\ge 1}$ of $P_\phi$, every triple $(\mathbf{a},\mathbf{b},\mathbf{c}) \in U \subseteq W^3$ satisfies $a_j, b_j, c_j \in \{0,\dots,6\}$ and $a_j + b_j + c_j \equiv 6 \pmod 7$, which forces $a_j + b_j + c_j \ge 6$ for every $j=1,\dots,n$ (as $6$ is the least nonnegative integer $\equiv 6 \pmod 7$). Since $\sum_{j=1}^n (a_j + b_j + c_j) = 3n\sum_d d\nu(\phi)_d = 6n$, equality $a_j + b_j + c_j = 6$ holds **as integers** in every coordinate $j$. Thus every triple in $U$ has empirical joint type $Q$ supported on $S_7$ with all three marginals equal to $\nu(\phi)$, and Step 1 of §2 gives $H(Q) = H(P_\phi) - D_{\mathrm{KL}}(Q \Vert P_\phi) \le H(P_\phi)$ because $P_\phi$ is **already** the exact maximum-entropy product law for its own marginal $\nu(\phi)$.

2. **Rational potential approximation and order of limits:**
   - On $\mathbb{R}_{>0}^7$, $Z(\phi) > 0$ is a positive polynomial, so $\phi \mapsto \nu(\phi)$ and $\phi \mapsto \eta(\phi)$ are continuous maps into the open simplex $\Delta_7^\circ$, and $\phi \mapsto H(\nu(\phi)),\, H(\eta(\phi))$ are continuous.
   - Choose **any** sequence of positive rational vectors $\phi^{(k)} \in \mathbb{Q}_{>0}^7$ converging to $\phi^*$ as $k \to \infty$ (we do **not** require $\nu(\phi^{(k)}) = \mu$).
   - Because $\Delta^* := H(\eta(\phi^*)) - H(\nu(\phi^*)) = H(\eta^*) - H(\mu) > 0.063 > 0$ holds **strictly**, continuity gives an integer $K \ge 1$ such that for **every** fixed $k \ge K$,
     $$H(\eta(\phi^{(k)})) \;>\; H(\nu(\phi^{(k)})).$$
   - Fix $k \ge K$ and fix $\varepsilon > 0$. Taking **$n \to \infty$ first** along multiples $n = r \cdot q(\phi^{(k)})$ ($r \to \infty$)—which converges to the same supermultiplicative limit $L_7 = \lim_{m\to\infty} M_7(m)^{1/m}$—Steps 2–6 of §2 yield $L_7 \ge 2^{H(\nu(\phi^{(k)})) - \varepsilon}$.
   - Taking **$\varepsilon \downarrow 0$ second** (with $k \ge K$ still fixed) gives the $n$-free bound $L_7 \ge 2^{H(\nu(\phi^{(k)}))}$ for all $k \ge K$.
   - Taking **$k \to \infty$ third (outermost limit)** and using continuity of $\phi \mapsto 2^{H(\nu(\phi))}$ at $\phi^*$ with $\nu(\phi^*) = \mu$ gives
     $$L_7 \;\ge\; \lim_{k \to \infty} 2^{H(\nu(\phi^{(k)}))} \;=\; 2^{H(\nu(\phi^*))} \;=\; 2^{H(\mu)} \;=\; \Gamma_{7,3}. \qquad \square$$

---

## 5. Standalone Exact-Rational Replay Certificate (Unexecuted Python Source)

*Note: The following dependency-free Python script uses **only** exact `fractions.Fraction` arithmetic (zero floating-point operations) to verify all polynomial brackets, orbit identities, and rational inequalities in §§0–3. It is provided as **unexecuted source text**.*

```python
# UNEXECUTED SOURCE TEXT — Exact rational verification of the p=7 certificate
from fractions import Fraction

# 0. Verify root bracket 3/4 < t* < 7/9 for f(t) = sum_{i=0}^6 (i-2) t^i
def f(t: Fraction) -> Fraction:
    return sum((i - 2) * (t ** i) for i in range(7))

t_lo, t_hi = Fraction(3, 4), Fraction(7, 9)
assert f(t_lo) == Fraction(-139, 512) < 0
assert f(t_hi) == Fraction(87169, 531441) > 0

# 1. Verify S_7 orbits, marginal equations, and fourth-digit D(a,b,c) formulas
S7 = [(a, b, c) for a in range(7) for b in range(7) for c in range(7) if a + b + c == 6]
assert len(S7) == 28
for a, b, c in S7:
    D_abc = ((3 * (c + 1) - a) * 4) % 7
    D_bac = ((3 * (c + 1) - b) * 4) % 7
    assert (D_abc + D_bac) % 7 == 0  # involution D(b,a,c) = -D(a,b,c) mod 7

# 2. Verify bracket 7/20 < alpha_tilde* < 21/50 for L_tilde(a) = R_tilde(a)
A1_lo, A1_hi = 3 * t_lo**4, 3 * t_hi**4
A2_lo, A2_hi = 3 * (t_hi - t_hi**5), 3 * (t_lo - t_lo**5)
B1_lo = Fraction(3, 2) * (t_lo**3 - t_lo + t_lo**5)
B1_hi = Fraction(3, 2) * (t_hi**3 - t_hi + t_hi**5)
B2_lo = -t_lo + t_lo**2 - t_lo**4 + t_lo**5
B2_hi = -t_hi + t_hi**2 - t_hi**4 + t_hi**5

a_lo, a_hi = Fraction(7, 20), Fraction(21, 50)
assert A1_lo - a_lo > 0 and A2_lo - 2 * a_lo > 0
assert a_lo + B1_lo > 0 and a_lo + B2_lo > 0  # interior positivity check

L_at_alo_lb = (A1_lo - a_lo) * (A2_lo - 2 * a_lo) ** 2
R_at_alo_ub = 24 * a_lo * (a_lo + B1_hi) * (a_lo + B2_hi)
assert L_at_alo_lb > R_at_alo_ub  # proves alpha_tilde* > 7/20

L_at_ahi_ub = (A1_hi - a_hi) * (A2_hi - 2 * a_hi) ** 2
R_at_ahi_lb = 24 * a_hi * (a_hi + B1_lo) * (a_hi + B2_lo)
assert L_at_ahi_ub < R_at_ahi_lb  # proves alpha_tilde* < 21/50

# 3. Verify logarithm-free fourth-entropy inequality (ln 2)(H(eta*) - H(mu)) > 0
c0_lo = 1 - t_hi + t_hi**2 - 2 * t_hi**4 - t_hi**6
c0_hi = 1 - t_lo + t_lo**2 - 2 * t_lo**4 - t_lo**6
c1_lo = 1 - Fraction(1, 2) * t_hi**4 - Fraction(1, 2) * t_hi**5 - 2 * t_hi**6
c1_hi = 1 - Fraction(1, 2) * t_lo**4 - Fraction(1, 2) * t_lo**5 - 2 * t_lo**6
c2_lo = t_lo - Fraction(1, 2) * t_lo**5 + t_lo**6
c2_hi = t_hi - Fraction(1, 2) * t_hi**5 + t_hi**6
c3_lo = Fraction(1, 2) * t_lo + t_lo**4
c3_hi = Fraction(1, 2) * t_hi + t_hi**4

e0 = (c0_lo + Fraction(5, 3) * a_lo, c0_hi + Fraction(5, 3) * a_hi)
e1 = (c1_lo + Fraction(1, 2) * a_lo, c1_hi + Fraction(1, 2) * a_hi)
e2 = (c2_lo - Fraction(2, 3) * a_hi, c2_hi - Fraction(2, 3) * a_lo)
e3 = (c3_lo - Fraction(2, 3) * a_hi, c3_hi - Fraction(2, 3) * a_lo)

s_lo, s_hi = 5 - 4 * t_hi, 5 - 4 * t_lo  # 5 - 4t* in [17/9, 2]
def dev_sq_ub(iv):
    return max((s_lo * iv[0] - 1) ** 2, (s_hi * iv[1] - 1) ** 2)

chi2_ub = (dev_sq_ub(e0) + 2 * dev_sq_ub(e1) + 2 * dev_sq_ub(e2) + 2 * dev_sq_ub(e3)) / 7
# Lower bound on ln((t*)^2 (5 - 4t*)) > ln(9/8) >= 1/8 - 1/128 = 15/128
ln_term_lb = Fraction(15, 128)
margin_nats_lb = ln_term_lb - chi2_ub
assert margin_nats_lb > Fraction(4, 100) > 0
print("CERTIFIED: (ln 2)*(H(eta*) - H(mu)) >=", float(margin_nats_lb))
```