**Q1. The claim.**
In the uncut module docstring (`DimensionSchemeTheoreticImage.lean`), the library makes this claim explicitly about **0DS4 itself** (adding that 0DS6 *inherits* the error, and noting under 0DS6 that $\dim \mathcal{T} - \dim \mathcal{Z}$ is undefined at $\infty - \infty$): 0DS4 omits quasi-compactness of $f$, without which shrinking $\mathcal{T}$ in the proof changes $\mathcal{Z}$ and the generic equality fails. Instead, writing subtraction additively in `EInt` as $\dim(\mathcal{T}) \le \dim(\mathcal{Z}) + \dim_t(\mathcal{T}_{f(t)})$ (and generic equality), the library proves the full geometric statement for quasi-compact $f$ (`..._of_isQuasiCompactMorphism`), alongside two earlier wrappers headed `**Stacks 0DS4**` that omit quasi-compactness only by assuming the pointwise inequality/equality and constancy of $\dim_t(\mathcal{T})$ as hypotheses.

**Q2. The readers.**
*(Unpasted Stacks definitions are supplied from memory; see Q3.)*

**Reader A:**
- *The thickened-origins line $f : T \to \mathbb{A}^2_k$ meets every printed hypothesis*: `correct` (modulo unpasted Stacks definitions; checked in Q3).
- *$\ker(k[u,v] \to \prod \mathcal{O}(U_n)) = \bigcap (u,v)^{n+1} = 0$*: `correct`; modulo $(x)$, $R_n$ is $k[\varepsilon,\delta]/(\varepsilon,\delta)^{n+1}$, so $\ker(k[u,v] \to R_n) = (u,v)^{n+1}$, intersecting over $n \ge 1$ to $(0)$.
- *$\mathcal{Z} = \mathbb{A}^2$ and $\dim T - \dim \mathcal{Z} = -1$*: `correct` (modulo unpasted affine scheme-theoretic image); $\dim T = 1$, $\dim \mathbb{A}^2_k = 2$.
- *Every fibre has dimension $1$; generic equality needs $-1$; inequality holds, equality nowhere*: `correct` for the relevant fibres $T_{f(t)}$ ($t \in |T|$): $f(|T|) = \{(0,0)\}$ and $\dim_t(T_{(0,0)}) = 1 \ge -1$ everywhere while $1 \ne -1$ (fibres over $\mathbb{A}^2_k \setminus \{(0,0)\}$ are empty).
- *(Documentation note: Item 4 refutes "only implicitly," and besides restricting to quasi-compact $f$, the library rewrites subtraction additively and includes the hypothesis-carrying wrappers.)*

**Reader B:**
- *The $\mathbb{A}^2_k$ example defeats 0DS4's generic equality*: `correct` (checked in Q3).
- *Chart kernels $(\varepsilon,\delta)^{n+1}$ intersect to $0$, so $\dim \mathcal{Z} = 2$*: `correct`, identifying $\mathcal{O}(\mathbb{A}^2_k) = k[\varepsilon,\delta]$.
- *$\dim T = 1$*: `correct`; $|T|$ glues copies of $|\mathbb{A}^1_k|$ along $|\mathbb{A}^1_k \setminus \{0\}|$, so maximal chains have length $1$.
- *The fibre over the origin has dimension $1$ everywhere*: `correct`; $T_{(0,0)} \cong T_{\text{red}}$ has local dimension $1$ everywhere and $f(|T|) = \{(0,0)\}$.
- *Equality with $1 - 2 = -1$ holds nowhere*: `correct`; $1 \ne -1$ on $|T|$.
- *(Documentation note: `not-a-claim` is refuted by Item 4.)*

**Q3. The decision.**
**0DS4 is false as printed**, and **the library explicitly says so about 0DS4 itself** in Item 4.

**Unchecked / from memory.** Supplied from memory (not pasted): Stacks's definitions of algebraic stack (including schemes as stacks), Jacobson, pseudo-catenary, locally Noetherian, and quasi-separated stacks, scheme-theoretic image (Tag 0CMI/01R5), stack/relative dimension (Tags 0AFN, 0AFP, 0DRL), and Tag 0DRT's finiteness hypothesis. Lean code/attributes outside the pasted docstrings could not be checked.

**Counterexample ($d=1$ in Item 4; $d=2$ in Item 1).** Fix a field $k$ (e.g., $\mathbb{F}_p$ over $\operatorname{Spec}\mathbf{Z}$). Let $U_n = \operatorname{Spec} R_n$ ($n \ge 1$) with $R_n = k[x,\varepsilon]/(x\varepsilon,\varepsilon^{n+1})$ ($d=1$) or $k[x,\varepsilon,\delta]/(x\varepsilon,x\delta,(\varepsilon,\delta)^{n+1})$ ($d=2$). Since $(R_n)_x \cong k[x,x^{-1}]$, the $U_n$ glue along $D(x) = \operatorname{Spec} k[x,x^{-1}]$ to a scheme $T$. Mapping $A = k[u]$ via $u \mapsto \varepsilon$ ($d=1$) or $A = k[u,v]$ via $(u,v) \mapsto (\varepsilon,\delta)$ ($d=2$) vanishes on $D(x)$, gluing to $f : T \to \mathbb{A}^d_k$.
- *Hypotheses*: $\mathbb{A}^d_k$ is affine, hence quasi-separated and Noetherian. Each $R_n$ is finitely generated over $A$ and Noetherian, so $f$ is locally of finite type and $T$ is locally Noetherian. Every $U_{n,\text{red}} \cong \mathbb{A}^1_k$ shares the generic point $\eta \in D(x)$, so $|T|$ is irreducible with $\dim T = 1$. Each origin $0_n \in U_n$ lies outside $U_m$ ($m \ne n$), so $\{0_n\}$ is closed in $|T|$; any nonempty closed subset either contains $\eta$ (equaling $|T|$, where closed points of $D(x)$ are dense) or consists of closed points, so $T$ and $\mathbb{A}^d_k$ are Jacobson. Every $U_n$ and $\mathbb{A}^d_k$ are finite-type over $k$ (and chains in $|T|$ have length $\le 1$), hence universally catenary and pseudo-catenary.
- *Computation*: On affine $\mathbb{A}^d_k = \operatorname{Spec} A$, $\mathcal{Z} = \operatorname{Spec}(A/I)$ with $I = \bigcap_{n\ge 1}\ker(A \to R_n) = \bigcap_{n\ge 1}\mathfrak{m}_0^{n+1} = (0)$ (setting $x=0$ gives $A/\mathfrak{m}_0^{n+1}$), so $\mathcal{Z} = \mathbb{A}^d_k$ and $\dim \mathcal{Z} = d$. Nilpotence of $\varepsilon$ (and $\delta$) forces every prime of $R_n$ to contract to $\mathfrak{m}_0 \subset A$, so $f(|T|) = \{0\}$ with $\kappa(0) = k$. For all $t \in |T|$, $T_{f(t)} = T \times_{\mathbb{A}^d_k} \operatorname{Spec} k \cong T_{\text{red}}$ satisfies $\dim_t(T_{f(t)}) = 1 \ne 1 - d = \dim T - \dim \mathcal{Z}$ everywhere.

**Failing proof step.** Paragraph 1 asserts `"Replacing \mathcal{X} by \mathcal{Z}, we may and do assume that f is scheme theoretically dominant, and also that \mathcal{X} is irreducible"` and `"we are always free to replace \mathcal{T} by a non-empty open substack"`; Paragraph 2 shrinks $\mathcal{T}$ to a quasi-compact open $\mathcal{T}_0$; Paragraph 3 then assumes `"the base-change \mathcal{T} \times_{\mathcal{X}} V \to V of the scheme-theoretically dominant morphism f is again scheme-theoretically dominant"`. Shrinking $\mathcal{T}$ destroys scheme-theoretic dominance: any quasi-compact open $T_0 \subset T$ meets $0_n$ only for $n \le N$, so $f|_{T_0}$ factors through $\operatorname{Spec}(A/\mathfrak{m}_0^{N+1})$ of dimension $0 < d$ (moreover, without quasi-compactness, $\mathcal{Z}$ need not be irreducible in Paragraph 1). Separately, when $\dim \mathcal{T} = \dim \mathcal{Z} = \infty$ (e.g., $\mathbb{A}^1_{N\langle X \rangle} \to \operatorname{Spec} N\langle X \rangle$), $\dim \mathcal{T} - \dim \mathcal{Z}$ is undefined.

**Q4. The correction.**
The `_of_isQuasiCompactMorphism` theorems are the **natural correction**: adding quasi-compactness of $f$ avoids Paragraph 2's invalid shrinking and justifies flat base change of scheme-theoretic dominance in Paragraph 3 (matching Stacks's standard scheme-theoretic image hypothesis, though reducedness of $\mathcal{T}$ would also preserve $\mathcal{Z}$ upon shrinking), while additive `EInt` phrasing ($\dim(\mathcal{T}) \le \dim(\mathcal{Z}) + \dim_t(\mathcal{T}_{f(t)})$) avoids $\infty - \infty$ without assuming $\dim \mathcal{T} < \infty$. By contrast, the two earlier declarations titled `**Stacks 0DS4**` are **much weaker** helpers assuming the pointwise inequality/equality and constancy of $\dim_t(\mathcal{T})$ as hypotheses; without the Lean code, which declaration carries the tag attribute cannot be checked.

**Verdict.**

0DS4 | stands | missing-hypothesis | Without quasi-compactness of f, shrinking the source in the proof of 0DS4 changes the scheme-theoretic image, and the infinitely-many-thickened-origins line defeats generic equality, as the uncut library docstring explicitly states for 0DS4.
