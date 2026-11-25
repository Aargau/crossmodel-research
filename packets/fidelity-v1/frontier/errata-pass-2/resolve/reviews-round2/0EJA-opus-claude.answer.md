**Q1. The claim**

The library says the "if" direction of 0EJA is false at the printed hypotheses (Situation 0EHC, $A$ local, $\mathfrak a=\mathfrak m$, $\mathrm{cd}(A,I)=1$). The printed proof identifies $\delta^Y_Z(y)$ with $\dim\overline{\{y\}}$ through 0EIY(5), and that needs $A/I$ catenary.

What the library proves instead:
- necessity at (1) and (2);
- the equivalence once two hypotheses are added: (3) $A/I$ catenary, and (4) the completed local rings at dimension-one points of $U\cap Y$ are universally catenary with Cohen–Macaulay formal fibres.

The claim is about 0EJA itself, not a neighbouring tag.

**Q2. The readers**

*Reader A*
- **"The packet lacks 0EJ3, 0EIY(5) and the counterexample."** Correct of what they had. Items 3–4 now supply all three.
- **"$\delta$ agrees with $\dim\overline{\{y\}}$ when $A/I$ is catenary."** Correct. 0EJ3 uses $\delta^Y_Z$, and 0EIY(5) gives equality for a catenary Noetherian local $Y$ with $Z=\{\mathfrak m\}$.
- **"If the completion is $\mathfrak m$-adic, (4) is automatic."** The conditional is true, since complete local rings are excellent. Its premise is false: section-uniqueness defines $\mathcal O^\wedge_{X,y}=\lim\mathcal O_{X,y}/I^n$, the $I$-adic completion, which need not be $\mathfrak m$-adically complete. Wrong as applied.
- **"The library leaves open whether (4) is needed."** Correct.

*Reader B*
- **"The section opening supplies no dualizing complex."** Correct. Neither the opening nor 0EJA has one; 0EHW, which the proof cites, does.
- **"Non-catenarity explains why a cited lemma cannot be applied."** Correct. 0EIY(5) fails here: $\delta(P)=2$ while $\dim\overline{\{P\}}=3$.
- **"A counterexample needs every dimension-one test to pass while a $(2,3)$-inequality fails."** Correct as a requirement.
- **"Neither calculation is pasted."** True of their packet. Both are now pasted and checked in Q3.
- **"The added assumptions match the reported proof inputs."** Correct: (3) is what 0EIY(5) needs, and (4) stands in for 0EHW's dualizing complex. I cannot check that (4) actually suffices in place of a dualizing complex.
- **"Whether (4) is needed alongside (3) is left open."** Correct.

Both "undecided" verdicts are superseded by the material now pasted.

**Q3. The decision**

*The pinch.* Let $A$ be the preimage of the diagonal $K$ under $B\to\kappa(\mathfrak m_1)\times\kappa(\mathfrak n)\cong K\times K$.
- $J=\mathfrak m_1B\cap\mathfrak nB$ lies in $A$, and $B=A+Ae$ with $e$ lifting $(1,0)$. So $B$ is finite over $A$, and $A$ is Noetherian by Eakin–Nagata (used from memory).
- $A$ is local with maximal ideal $J$, because $B$ is integral over $A$.
- For a non-maximal prime $Q$ of $B$, pick $s\in J\setminus Q$. Then $sB\subseteq A$, so $A_s=B_s$.

Hence $A''=A/\mathfrak b$ is Noetherian local, with $\mathfrak a=\mathfrak m$ and $I=(x_1)\subseteq\mathfrak m$.

*cd.* $I$ is principal, so $\mathrm{cd}\le1$. $x_1\notin Q_0\supseteq\mathfrak b$, so $V(I)\ne\operatorname{Spec}A''$. A proper closed subset of a local spectrum is not open, so $\mathrm{cd}=1$ (using "cd $=0$ iff $V(I)$ is open", from memory).

*Y is not catenary.* A prime containing $x_1$ and $Q_0\cap W$ contains $W$, so $Y=V(W)$ topologically. $W\subset V\subset\mathfrak m_A$ is a saturated chain of length 2, through $\mathfrak n$. There is also a saturated chain of length 5 through $\mathfrak m_1$. So $A''/I$ is not catenary, and the corrected form is not contradicted.

*δ(P).* $P\supseteq Q_0,W$ and $P\neq\mathfrak m_A$, so $P\in U\cap Y$. Take the system
$V_0=\{\mathfrak m\}$, $W_0=V_1=V(V)$, $W_1=V(W)$, $V_2=W_2=V(P)$.
- $c_0=1$, $b_0=0$, $c_1=1$, $b_1=\mathrm{ht}(P/W)=2$, $c_2=0$.
- Weight $=2+\max(0,-1,0)=2$.

Weight 1 is impossible. It would need some $W_0=V(w)$ with $w\subseteq P\subset\mathfrak m_1$, and then $\mathrm{codim}(\{\mathfrak m\},V(w))\ge 6-\mathrm{ht}\,w>\mathrm{ht}(P/w)$. So $\delta(P)=2$, while $\dim\overline{\{P\}}=3$.

*Failure at P.* $\mathcal O_{X,P}=S/(x_1x_4,x_1x_5)$, where $S=R_P$ is regular of dimension 3. In the $x_1$-adic completion $\hat A$:
- $\mathfrak p=Q_0\hat A$ is prime, since $\hat A/\mathfrak p$ is the completion of the DVR $S/Q_0$, whose uniformizer is $x_1$.
- $x_1\notin\mathfrak p$, and $\mathfrak p$ is minimal, so $\mathrm{depth}\,\hat A_{\mathfrak p}=0$.
- $\hat A/(\mathfrak p+x_1)=\kappa(P)$, so $V(\mathfrak p)\cap V(I\hat A)=\{\mathfrak m^\wedge\}$.

Clause (2) of 0EJ3 then asks $0+2>2$, which is false. 0EKW agrees: $0+1+2\not>3$.

*Right-hand side.* Let $y'\supseteq W$ have coheight 1. It lies under exactly one of $\mathfrak m_1$ (height 5) or $\mathfrak n$ (height 2); lying under both would force height $\le3$ and $6-\mathrm{ht}=1$ at once.
- If $y'\not\supseteq Q_0$, which covers every $y'$ under $\mathfrak n$ since $x_4\notin\mathfrak n$, then $\mathcal O_{X,y'}=B_{y'}/(x_1)$. So $I=0$ there and the condition is vacuous.
- Otherwise $y'\supseteq P$ has height 5. Any $\mathfrak p\not\ni x_1$ contains $x_4,x_5$, so $\hat{\mathcal O}_{\mathfrak p}=D_{\mathfrak p}$ with $D$ the $x_1$-adic completion of the regular 3-dimensional ring $R_{y'}/Q_0$. $D$ is regular of dimension 3, because the completion map is flat local with a field as closed fibre. Hence $\mathrm{depth}+\dim=\mathrm{ht}\,\mathfrak p+\dim D/\mathfrak p=3>2$.

*Conclusion.* Every printed hypothesis holds, the right-hand side holds, and the $(2,3)$-inequalities fail. The printed statement is false, not merely its proof.

*Where the printed proof breaks.* The sentence "Note that $\delta^Y_Z(y)=\dim(\overline{\{y\}})$ by Lemma 0EIY" uses 0EIY(5), which needs catenarity. The later step also fails at $P$: each immediate specialization $q$ of $P$ has $\delta(q)=2$, not 1.

I did not check the Lean proofs.

**Q4. The correction**

Necessity is kept unconditionally, and rightly. For $\dim\overline{\{y\}}=1$, 0EIY(1) and (3) give $\delta(y)=1$ without catenarity.

Sufficiency adds exactly the printed proof's two inputs:
- catenarity, for 0EIY(5);
- (4), in place of 0EHW's dualizing complex.

Both hold when $A$ has a dualizing complex, the standing hypothesis of 0EJ9 and 0EJB. The counterexample only forces (3); whether (4) can be dropped is open. The correction is no stronger in its hypotheses than what the source's own proof uses, so it is the natural repair. I could not verify the corrected theorem's proof.

**Verdict**

    0EJA | stands | missing-hypothesis | natural | The pinched ring A'' with I = (x1) meets every printed hypothesis and passes every dimension-one test, yet fails clause (2) of the (2,3)-inequalities at P because non-catenary A''/I gives δ(P) = 2 < dim({P}‾) = 3.