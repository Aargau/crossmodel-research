**Q1. The reading.**

*(Note on arrow directions: for the diagram as drawn, with $A \to P \leftarrow P'$ and $P \to Q \leftarrow Q'$, literal pullbacks in $\mathbf{Ring}$ are $A' = A \times_P P'$ and $P' = P \times_Q Q'$, as Reader B uses; $A' \times_A P$ and $P' \times_P Q$ would require maps $P \to A$ and $Q \to P$ not in the diagram.)*

"With cartesian squares" means **(b)**: pushouts of rings $P = P' \otimes_{A'} A$ and $Q = Q' \otimes_{P'} P$, i.e., cartesian squares of affine schemes ($\operatorname{Spec}$).

Evidence from items 2 and 3:
- **Item 2** immediately precedes 0DZ2 with $A' \to A$ surjective of nilpotent kernel and $A' \to P'$ flat, and sets $P = P' \otimes_{A'} A$.
- **Item 3** invokes Item 2 to translate liftability of $M$ to $P'$, of $M \otimes_P Q$ to $Q'$, and of $M_g$ to $(P')_g$ (*"use the whole string of equivalences again"*). This requires $P = P' \otimes_{A'} A$, $Q = Q' \otimes_{A'} A$, and $P_g = (P')_g \otimes_{A'} A$; localization at $g \in J'$ preserves ring pushouts, not ring pullbacks.
- **Item 3** writes the square-zero vertical kernels as $IP$ and $IQ$, and its footnote resolves $IP$ by $P \otimes_A F_\bullet$ from a free $A$-resolution $F_\bullet \to I$ via flatness of $A \to P$ (matching $\ker(P' \to P) = IP' \cong I \otimes_{A'} P' \cong I \otimes_A P$).

What reading **(a)** ($A' = A \times_P P'$) forces on flat $A' \to P'$: since $A' \to A$ and $P' \to P$ are surjective, $A' = A \times_P P'$ implies $f : A' \to P'$ maps $I = \ker(A' \to A)$ bijectively onto $\ker(P' \to P)$. Since $\ker(P' \to P)$ is an ideal of $P'$, $f(I) \subset IP' \subset \ker(P' \to P) = f(I)$, so $\ker(P' \to P) = IP'$. By flatness of $A' \to P'$, $I \otimes_{A'} P' \xrightarrow{\sim} IP'$, so $i \mapsto i \otimes 1 : I \to I \otimes_{A'} P'$ must be an isomorphism. For $P' = A'[x]$, $I \to I[x]$ (constant polynomials) is surjective iff **$I = 0$** ($A' = A$).

---

**Q2. Reader B.**

Under reading (a) ($A' = A \times_P P'$, $P' = P \times_Q Q'$), **yes**, Reader B's argument is a valid proof of (2) $\Rightarrow$ (1) (and (1) $\Rightarrow$ (2) is immediate by flat base change $M' \otimes_{P'} Q'$, since $Q = Q'/IQ' = Q' \otimes_{P'} P$):

1. Surjective verticals and pullback squares give $I \xrightarrow{\sim} \ker(P' \to P) \xrightarrow{\sim} \ker(Q' \to Q)$. Since $K_P = f(I)$ is an ideal of $P'$, any $p' f(x_1) f(x_2) = (p' f(x_1)) f(x_2) = f(\tilde{x}_1) f(x_2) = f(\tilde{x}_1 x_2) \in f(I^2)$; inductively $I^j \xrightarrow{\sim} I^j P' \xrightarrow{\sim} I^j Q'$ for all $j \ge 1$, and $P = P'/IP'$, $Q = Q'/IQ'$. Flatness of $A' \to P' \to Q'$ yields $D_j \cong D_j \otimes_A P \xrightarrow{\sim} D_j \otimes_A Q$ ($P$-linearly) for $j > 0$.
2. For an $A'$-flat lift $N'$ of $N = M \otimes_P Q$, $M' = M \times_N N'$ is a module over $P' = P \times_Q Q'$. Surjectivity of $N' \to N'/IN' \cong N$ makes $M' \to M$ surjective with kernel $\{0\} \times IN'$.
3. Filtering $M'$ by $F^0 M' = M'$ and $F^j M' = \{0\} \times I^j N'$ ($j > 0$), $I$ kills $M$, so multiplication induces $D_j \otimes_A M \to F^j M'/F^{j+1}M' \cong I^j N'/I^{j+1}N'$. Via the $A'$-flatness isomorphism $D_j \otimes_A N \xrightarrow{\sim} I^j N'/I^{j+1}N'$, this map is $(D_j \otimes_A P \xrightarrow{\sim} D_j \otimes_A Q) \otimes_P M$, an isomorphism.
4. Surjectivity gives $F^j M' = I^j M' + F^{j+1} M'$; since $I^n = 0 \implies F^n M' = 0$, downward induction gives $I^j M' = F^j M'$ for $j \ge 1$. For $j = 1$, $M'/IM' \cong M$.
5. Inducting over the square-zero extensions $0 \to D_j \to A'/I^{j+1} \to A'/I^j \to 0$ (using from memory the standard square-zero flatness criterion: $L'$ is $B'$-flat iff $L'/JL'$ is $(B'/J)$-flat and $J \otimes_{B'/J} (L'/JL') \xrightarrow{\sim} JL'$) shows $M'/I^{j+1}M'$ is $(A'/I^{j+1})$-flat, hence $M'$ is $A'$-flat.

**Does it bear on the library's claim? No.** The intended statement of 0DZ2 is reading (b), which the library explicitly states. Under reading (a) the hypotheses $J'$ and local lifts over $(P')_g$ are unused and $A'[x]$ forces $I = 0$. At most, Reader B highlights loose geometric wording ("cartesian" for rings instead of spectra), which does not save 0DZ2 under reading (b).

---

**Q3. Reader A.**

- **E1: `correct`.** In $k[e]/(e^3)$, $I = (e)$ has $I^2 = (e^2) \neq 0$ and $I^3 = 0$; $P'/eP' = R[y]/(y^2) = P$; $M = P/(y) \cong R$ with $y = 0$.
- **E2: `correct`.** All six rings are finitely generated $k$-algebras or localizations thereof, hence Noetherian (using Hilbert's basis theorem from memory). Because $y^2 + ey + e^2 c$ is monic, $P'$ is free over $R'$ on $1, y$; since $k$ is a field, $R$ is $k$-free, so $R' \cong R \otimes_k A'$ is $A'$-free, making $A' \to P'$ flat. Localizations $P' \to P'_f$ and $P \to P_f$ are flat, $k \to P$ is flat, vertical kernels are $(e)$ with $e^3 = 0$, and $P' \otimes_{A'} A = P'/eP' = P$, $Q' \otimes_{P'} P = P'_f \otimes_{P'} P = P_f = Q$.
- **E3: `correct`.** Any prime of $\mathbb{F}_2[s,t]$ containing $st(s+t+1)$ and $g = (s+1)(t+1)$ contains either $s+1$ (forcing $t^2 = 0$, so $t = 0$) or $t+1$ (forcing $s^2 = 0$, so $s = 0$), giving only $(1,0)$ and $(0,1)$, where $f = s+t = 1$. Thus $f$ is a unit in $R/(g)$ (explicitly $f^2 + 1 = (s+t+1)g + st(s+t+1) = 0$ in $R/(g)$), hence in $P'/gP' = P'/J'$, so $P'/J' = (P'/J')_f = Q'/J'Q'$.
- **E4: `correct`.** $A = \mathbb{F}_2$ is a field, so $M$ is $A$-flat; $M = P/(y)$ is cyclic over $P$.
- **E5: `correct`.** In $R'_h \cong R_h[e]/(e^3)$ (characteristic $2$, $e^3 = 0$), if $c = a^2 + a$ in $R_h$, multiplication by $ea$ satisfies $(ea)^2 + e(ea) + e^2 c = e^2(a^2 + a + c) = 0$. $R'_h \cong R_h \otimes_k A'$ is $A'$-free, and modulo $e$ it is $R_h$ with $y = 0$, i.e., $M_h$.
- **E6: `correct`.** Since $R'_h$ is $A'$-flat, $I = (e)$ is nilpotent, $M'$ is $A'$-flat, and $M'/eM' \cong R_h$ is $R_h$-flat, we get $\operatorname{Tor}_1^{R'_h}(M', R_h) \cong \operatorname{Tor}_1^{A'}(M', k) = 0$, so $M'$ is $R'_h$-flat (standard nilpotent flatness criterion, proved without finiteness by filtering modules by powers of $e$). Lifting $1 \in R_h$ to $m \in M'$, $\phi: R'_h \to M'$ ($r \mapsto rm$) has cokernel $C$ satisfying $C = eC = e^3 C = 0$, and kernel $K$ satisfying $K/eK = 0$ (since $\operatorname{Tor}_1^{R'_h}(M', R_h) = 0$ and $\overline{\phi}: R_h \xrightarrow{\sim} M'/eM'$), so $K = e^3 K = 0$. On $M' \cong R'_h$, $y$ acts as $n \in R'_h$ reducing to $0 \bmod e$, so $n = ea + e^2 b$ ($a, b \in R_h$). Then $0 = n^2 + en + e^2 c = e^2(a^2 + a + c)$; since $1, e, e^2$ is an $R_h$-basis of $R'_h$, $c = a^2 + a$ in $R_h$.
- **E7: `correct`.** Applying E5–E6 to $h = 1, f, g$ gives the three equivalences. For any $g' = gu \in gP' = J'$, $P'_{g'} \cong (P'_g)_u$ is a localization of $P'_g$, so base-changing an $A'$-flat lift of $M_g$ along $P'_g \to P'_{g'}$ gives an $A'$-flat lift of $M_{g'}$ (including when $P'_{g'} = 0$).
- **E8: `correct`** *(uses from memory Artin–Schreier cohomology, $H^1_{\text{\'et}}(\operatorname{Spec} B, \mathbb{G}_a) = 0$, and étale Mayer–Vietoris)*. In $\operatorname{Spec} R = L_1 \cup L_2 \cup L_3$, $f = s+t = 0$ forces $s = t$ and $s^2 = 0$, so $V(f) = \{(0,0)\}$, disjoint from $V(g) = \{(1,0),(0,1)\}$; thus $D(f) \cup D(g) = \operatorname{Spec} R$. Removing $\{(0,0)\}$ leaves $D(f)$ connected; removing $\{(1,0),(0,1)\}$ disconnects $L_3$ from $L_1 \cup L_2$ (idempotents $st/g$ and $(s+t+1)/g$ in $R_g$), giving $2$ components for $D(g)$; removing all three vertices gives $R_{fg} \cong \mathbb{F}_2[t]_{t(t+1)} \times \mathbb{F}_2[s]_{s(s+1)} \times \mathbb{F}_2[s]_{s(s+1)}$, with $3$ components. Since $\operatorname{Spec} R$ is connected, $\ker\big((\mathbb{Z}/2)^1 \oplus (\mathbb{Z}/2)^2 \to (\mathbb{Z}/2)^3\big) = H^0(\operatorname{Spec} R, \mathbb{Z}/2) \cong \mathbb{Z}/2$, so the image has order $8/2 = 4$ and cokernel order $2$, giving $c \in (\wp(R_f) \cap \wp(R_g)) \setminus \wp(R)$.
- **E9: `correct`.** Every printed hypothesis holds under reading (b), $M$ is finite over $P$, (2) holds, and (1) fails.

**Explicit $c$ and elementary verification (no étale cohomology needed).** Take
$$c = t(s + t + 1) \in R.$$
1. **$c \in \wp(R_f)$:** Set $a_f = c/f \in R_f$. In $\mathbb{F}_2[s,t]$, $c + f + f^2 = (st + t^2 + t) + (s + t) + (s^2 + t^2) = s(s + t + 1)$, so $f^2(a_f^2 + a_f + c) = c(c + f + f^2) = st(s+t+1)^2 = 0$ in $R$. Dividing by $f^2$ gives $c = \wp(a_f)$.
2. **$c \in \wp(R_g)$:** Set $a_g = c/g \in R_g$. In $\mathbb{F}_2[s,t]$, $c + g + g^2 = (st + t^2 + t) + (st + s + t + 1) + (s^2 t^2 + s^2 + t^2 + 1) = s(1 + s + st^2)$, so $g^2(a_g^2 + a_g + c) = c(c + g + g^2) = st(s+t+1)(1 + s + st^2) = 0$ in $R$. Dividing by $g^2$ gives $c = \wp(a_g)$.
3. **$c \notin \wp(R)$:** Suppose $h(s,t)^2 + h(s,t) \equiv t(s+t+1) \pmod{st(s+t+1)}$ in $\mathbb{F}_2[s,t]$. Setting $s = 0$, $t = 0$, and $t = s+1$ in the domains $\mathbb{F}_2[t]$ and $\mathbb{F}_2[s]$ gives $(h(0,t)+t)^2 + (h(0,t)+t) = 0$, $h(s,0)^2 + h(s,0) = 0$, and $h(s,s+1)^2 + h(s,s+1) = 0$, forcing $h(0,t) = t + \alpha$, $h(s,0) = \beta$, $h(s,s+1) = \gamma$ with $\alpha, \beta, \gamma \in \mathbb{F}_2$. Evaluating at $(0,0)$, $(1,0)$, $(0,1)$ yields $\alpha = \beta$, $\beta = \gamma$, and $1 + \alpha = \gamma$, hence $1 = 0$ in $\mathbb{F}_2$, contradiction.

---

**Q4. The printed proof.**

The failing sentence is:
> *"By induction on the integer $n > 1$ such that $I^n = 0$ we reduce to the case where $I$ is an ideal of square zero; details omitted."*

Factor $A' = k[e]/(e^3) \to A'_2 = k[e]/(e^2) \to k$. Modulo $e^2$, $P'_2 = (R[e]/(e^2))[y]/(y^2 + ey)$ is independent of $c$, and $A'_2$-flat lifts $M'_2(a_0)$ of $M$ to $P'_2$ are parametrized by $a_0 \in R$ ($y$ acting as $ea_0$). To apply the square-zero step to $A' \to A'_2$ on a chosen global lift $M'_2(a_0)$, *that same* $M'_2(a_0)$ must lift to $Q' = P'_f$ and to $P'_g$. Since unit automorphisms over commutative $R'_h$ preserve the scalar action of $y$, $M'_2(a_0)$ lifts to $Q'$ iff $\wp(a_0) = c$ in $R_f$, and to $P'_g$ iff $\wp(a_0) = c$ in $R_g$. Because $D(f) \cup D(g) = \operatorname{Spec} R$, $R \hookrightarrow R_f \oplus R_g$ is injective, so both holding would force $\wp(a_0) = c$ in $R$. The mod-$e^2$ reductions of the given lifts over $Q'$ ($a_f \in R_f$) and $P'_g$ ($a_g \in R_g$) disagree on $D(fg)$ and do not come from any single lift $M'_2$ over $P'_2$.

---

**Q5. The library's correction.**

- **`I^2 = 0`:** **Needed** (as a replacement for nilpotent $I$). Q3 shows (2) $\Rightarrow$ (1) fails at $I^3 = 0$ even with $M$ cyclic. (As the docstring notes, (1) $\Rightarrow$ (2) needs no addition, and $(IP')^2 = 0$ with $I$ nilpotent also suffices.)
- **`M` finite:** **Needed for the printed proof**, which explicitly writes *"here we use that $P$ is Noetherian and $M$ finite"* to commute $\operatorname{Ext}^2_P(M, -)$ with $-\otimes_P Q$ (and uses it again implicitly to commute $\operatorname{Ext}^2_P(M, -)$ with localization at $g \in J'$). **Not proved needed for the $I^2 = 0$ statement on the evidence here**: no counterexample with $I^2 = 0$ and non-finite $M$ is given.
- **Natural correction?** **Yes.** Removing the invalid induction sentence and adding the finiteness hypothesis already used in the source's proof yields the exact theorem that the rest of the printed proof establishes.

**Unchecked from the pasted text:** the five external Stacks lemmas cited in items 2 and 3 (`more-algebra-lemma-base-change-comparison`, `algebra-lemma-what-does-it-mean`, `defos-lemma-canonical-class-algebra`, `more-algebra-lemma-base-change-RHom`, `more-algebra-lemma-neighbourhood-equivalence`); whether (2) $\Rightarrow$ (1) with $I^2 = 0$ can fail for non-finite $M$; and the unpasted Lean code itself.

0DZ2 | stands | missing-hypothesis | Under the intended cocartesian-ring reading, (2) => (1) fails for I^3 = 0 even with cyclic M (defeating the printed proof's omitted induction to I^2 = 0), and the printed proof also uses finiteness of M without assuming it.
