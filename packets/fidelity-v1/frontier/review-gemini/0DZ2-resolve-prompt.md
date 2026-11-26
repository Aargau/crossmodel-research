# Two readers disagree about a claimed error in the Stacks Project: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0DZ2 and an excerpt of the library's
documentation, and were told to attack the library's claim. Neither saw the printed proof.
They reached opposite verdicts. Below, in order:

1. the Stacks statement as printed, the opening of its section, and the library's
   documentation (this is all the two readers had);
2. the lemma printed immediately before 0DZ2, with its proof;
3. the printed proof of 0DZ2;
4. Reader A's answer and Reader B's answer, word for word;
5. an expansion of Reader A's example into numbered steps E1 to E9. It was written by a third
   party who believes the example. It has not been checked by anyone else and may be wrong.

Decide who is right, doing the mathematics yourself. Neither reader is assumed right, and
both may be wrong. Answer these questions in order.

**Q1. The reading.** In the printed lemma, does "with cartesian squares" mean (a) each square
is a pullback square of rings, `P' = A' x_A P` and `Q' = P' x_P Q`, or (b) each square is a
pushout of rings, `P = P' (x)_{A'} A` and `Q = Q' (x)_{P'} P`, which is a cartesian square of
spectra? Use items 2 and 3 as evidence. Say also what reading (a) would force on a flat map
`A' -> P'` such as `A' -> A'[x]`.

**Q2. Reader B.** Under reading (a), is Reader B's argument a proof? Whatever the answer, does
it bear on the library's claim?

**Q3. Reader A.** Under reading (b), go through E1 to E9 one step at a time. For each step
say `correct`, `wrong` or `gap`, with the reason. Do not accept a step because the next one
needs it. Step E8 only shows that a suitable `c` exists: try to write down an explicit `c` in
`R` and verify the three properties directly. If you find an error in a step, say whether it
can be repaired.

**Q4. The printed proof.** If the example stands, name the sentence of the printed proof that
fails for it and say what goes wrong there. If the example does not stand, say where it
breaks.

**Q5. The library's correction.** The library adds `I^2 = 0` and `M` finite. On the evidence
here, is each addition needed, and is the result the natural correction?

**Verdict.** End with one line, exactly in this form:

    0DZ2 | VERDICT | KIND | one sentence

VERDICT is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it cannot be decided from what is pasted; say what is missing;
- `not-a-claim`: the excerpt does not actually say the source is wrong about this tag.

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

Keep the whole answer under about 1,500 words. Say what you could not check. Do not fill a
gap from memory without saying so. Do not forecast and do not propose procedure.

# 1. What the two readers had

## Tag 0DZ2 (examples-defos-lemma-lift-equivalence-module)

<<<<< BEGIN Stacks text as printed, tag 0DZ2 >>>>>
\begin{lemma}
\label{lemma-lift-equivalence-module}
Consider a commutative diagram of Noetherian rings
$$
\xymatrix{
A' \ar[d] \ar[r] &
P' \ar[d] \ar[r] &
Q' \ar[d] \\
A \ar[r] &
P \ar[r] &
Q
}
$$
with cartesian squares, with flat horizontal arrows, and with
surjective vertical arrows whose kernels are nilpotent.
Let $J' \subset P'$ be an ideal such that $P'/J' = Q'/J'Q'$.
Let $M$ be an $A$-flat $P$-module.
Assume for all $g \in J'$ there exists an $A'$-flat $(P')_g$-module
lifting $M_g$. Then the following are equivalent
\begin{enumerate}
\item $M$ has an $A'$-flat lift to a $P'$-module, and
\item $M \otimes_P Q$ has an $A'$-flat lift to a $Q'$-module.
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0DZ2 >>>>>

<<<<< BEGIN opening of the section that contains tag 0DZ2 >>>>>
\section{Deformations of completions}
\label{section-compare}

\noindent
In this section we compare the deformation problem posed
by an algebra and its completion.
We first discuss ``liftability''.
<<<<< END opening of the section that contains tag 0DZ2 >>>>>

<<<<< BEGIN library documentation on tag 0DZ2, from FlatModuleLiftBaseChangeAbstract.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0DZ2, corrected (Stacks erratum).** Let `A' → P' → Q'` lie over `A → P → Q`, with `A' → A`, `P' → P`, `Q' → Q` surjective, `ker(P' → P) = I·P'` and `ker(Q' → Q) = I·Q'` for `I = ker(A' → A)` (the two squares are cocartesian), `A' → P'`, `P' → Q'`, `P → Q` flat and `P` Noetherian. Let `J' ⊂ P'` be an ideal with `P'/J' = Q'/J'Q'`, let `M` be a `P`-module, finite over `P` and flat over `A`, and let `N ≅ Q ⊗_P M`. If `M_g` has an `A'`-flat lift to `(P')_g` for every `g ∈ J'` and `I² = 0`, then `M` has an `A'`-flat lift to a `P'`-module if and only if `N` has an `A'`-flat lift to a `Q'`-module. Stacks 0DZ2 as printed asks `I` to be nilpotent and does not ask `M` to be finite, and in that form the implication (2) ⇒ (1) is false: `Deformation.Examples.ArtinSchreier.not_flatModuleLiftBaseChangeStatementFaithful` is a counterexample with `I³ = 0`, `I² ≠ 0` and `M` cyclic, satisfying every hypothesis of the source. The two hypotheses added here are the correction recorded in `errata.md`: `I² = 0` is sharp by that counterexample, and finiteness of `M` is what the source's own proof uses ("here we use that `P` is Noetherian and `M` finite", at Stacks 0A6A). The implication (1) ⇒ (2) holds at the source's hypotheses with no addition, as `Deformation.HasFlatModuleLift.baseChange`. The proof is the source's proof with its induction step removed: it transports to this shape the form proved in `StacksFrontier.Deformation.FlatModuleLiftLocalization`, which allows `I` to be nilpotent provided the thickening `P' → P` is square-zero. -/
<<<<< END library documentation on tag 0DZ2, from FlatModuleLiftBaseChangeAbstract.lean, declaration docstring (excerpt) >>>>>

# 2. The lemma printed immediately before 0DZ2, with its proof

<<<<< BEGIN Stacks text as printed >>>>>
\begin{lemma}
\label{lemma-lift-equivalence-module-derived}
Let $A' \to A$ be a surjection of rings with nilpotent kernel.
Let $A' \to P'$ be a flat ring map.
Set $P = P' \otimes_{A'} A$.
Let $M$ be an $A$-flat $P$-module.
Then the following are equivalent
\begin{enumerate}
\item there is an $A'$-flat $P'$-module $M'$ with
$M' \otimes_{P'} P = M$, and
\item there is an object $K' \in D^-(P')$ with
$K' \otimes_{P'}^\mathbf{L} P = M$.
\end{enumerate}
\end{lemma}

\begin{proof}
Suppose that $M'$ is as in (1). Then
$$
M = M' \otimes_P P' = M' \otimes_{A'} A =
M' \otimes_A^\mathbf{L} A' = M' \otimes_{P'}^\mathbf{L} P
$$
The first two equalities are clear, the third holds because
$M'$ is flat over $A'$, and the fourth holds by
More on Algebra, Lemma \ref{more-algebra-lemma-base-change-comparison}.
Thus (2) holds. Conversely, suppose $K'$ is as in (2).
We may and do assume $M$ is nonzero.
Let $t$ be the largest integer such that $H^t(K')$ is nonzero
(exists because $M$ is nonzero).
Then $H^t(K') \otimes_{P'} P = H^t(K' \otimes_{P'}^\mathbf{L} P)$
is zero if $t > 0$. Since the kernel of $P' \to P$ is nilpotent
this implies $H^t(K') = 0$ by Nakayama's lemma a contradiction.
Hence $t = 0$ (the case $t < 0$ is absurd as well).
Then $M' = H^0(K')$ is a $P'$-module such that $M = M' \otimes_{P'} P$
and the spectral sequence for Tor gives an injective map
$$
\text{Tor}_1^{P'}(M', P) \to H^{-1}(M' \otimes_{P'}^\mathbf{L} P) = 0
$$
By the reference on derived base change above
$0 = \text{Tor}_1^{P'}(M', P) = \text{Tor}_1^{A'}(M', A)$.
We conclude that $M'$ is $A'$-flat by
Algebra, Lemma \ref{algebra-lemma-what-does-it-mean}.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. The printed proof of 0DZ2

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
Let $I = \Ker(A' \to A)$. By induction on the integer $n > 1$
such that $I^n = 0$ we reduce to the case where $I$ is an ideal
of square zero; details omitted.
We translate the condition of liftability of
$M$ into the problem of finding an object of $D^-(P')$ as in
Lemma \ref{lemma-lift-equivalence-module-derived}.
The obstruction to doing this is the element
$$
\omega(M) \in \text{Ext}^2_P(M, M \otimes_P^\mathbf{L} IP) =
\text{Ext}^2_P(M, M \otimes_P IP)
$$
constructed in
Deformation Theory, Lemma \ref{defos-lemma-canonical-class-algebra}.
The equality in the displayed formula holds as
$M \otimes_P^\mathbf{L} IP = M \otimes_P IP$
since $M$ and $P$ are $A$-flat\footnote{Choose a resolution
$F_\bullet \to I$ by free $A$-modules. Since $A \to P$ is flat,
$P \otimes_A F_\bullet$ is a free resolution of $IP$.
Hence $M \otimes_P^\mathbf{L} IP$ is represented by
$M \otimes_P P \otimes_A F_\bullet = M \otimes_A F_\bullet$.
This only has cohomology in degree $0$ as $M$ is $A$-flat.}.
The obstruction for lifting $M \otimes_P Q$ is similarly
the element
$$
\omega(M \otimes_P Q) \in
\text{Ext}^2_Q(M \otimes_P Q, (M \otimes_P Q) \otimes_Q IQ)
$$
which is the image of $\omega(M)$ by the functoriality
of the construction $\omega(-)$ of
Deformation Theory, Lemma \ref{defos-lemma-canonical-class-algebra}.
By More on Algebra, Lemma \ref{more-algebra-lemma-base-change-RHom}
we have
$$
\text{Ext}^2_Q(M \otimes_P Q, (M \otimes_P Q) \otimes_Q IQ) =
\text{Ext}^2_P(M, M \otimes_P IP) \otimes_P Q
$$
here we use that $P$ is Noetherian and $M$ finite.
Our assumption on $P' \to Q'$ guarantees that for an $P$-module $E$
the map $E \to E \otimes_P Q$ is bijective on $J'$-power torsion, see
More on Algebra, Lemma
\ref{more-algebra-lemma-neighbourhood-equivalence}.
Thus we conclude that it suffices to show $\omega(M)$
is $J'$-power torsion. In other words, it suffices to show that
$\omega(M)$ dies in
$$
\text{Ext}^2_P(M, M \otimes_P IP)_g =
\text{Ext}^2_{P_g}(M_g, M_g \otimes_{P_g} IP_g)
$$
for all $g \in J'$. Howeover, by the compatibility of formation of $\omega(M)$
with base change again, we conclude that this is true as $M_g$
is assumed to have a lift (of course you have to use the whole
string of equivalences again).
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 4. The two answers

<<<<< BEGIN Reader A >>>>>
0DZ2 | stands | missing-hypothesis | For I³ = 0 the second-step obstruction is not affine-linear in the first-step lift, and an explicit Artin–Schreier example defeats (2) ⇒ (1).

**0DZ2.** My own instance: A' = F₂[ε]/(ε³), R = F₂[s,t]/(st(s+t+1)), P' = R[ε,y]/(ε³, y² + εy + ε²c), M = P/(y), Q' = P'_f, J' = (g), f = s+t, g = (s+1)(t+1). Over each localization M lifts iff c = e² + e. Take c from the nontrivial Z/2-torsor of the triangle that is trivial on D(f) and D(g). Unverified: the library's example; necessity of "M finite" (only the proof's use is cited).
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0DZ2 | fails | reading | For cartesian squares of rings as printed, a flat lift descends by patching across the pullback.

**0DZ2.** Put \(I=\ker(A'\to A)\), \(D_j=I^j/I^{j+1}\). Cartesianness identifies the vertical kernels, so flatness gives \(D_j\otimes_A P\cong D_j\otimes_A Q\) for \(j>0\). Given a flat lift \(N'\) of \(N=M\otimes_P Q\), filter \(M'=M\times_N N'\) by \(I^jN'\) in positive degrees. Multiplication identifies successive quotients with \(D_j\otimes_A M\). Nilpotence gives \(I^jM'=I^jN'\), and the successive square-zero flatness criteria give \(A'\)-flatness.
<<<<< END Reader B >>>>>

# 5. Reader A's example in numbered steps (unchecked)

Notation: `k = F_2`, and `wp(a) = a^2 + a`.

**E1 (setup).** `A' = k[e]/(e^3)`, `A = k`, `I = (e)`, so `I^2 != 0` and `I^3 = 0`.
`R = k[s,t]/(s t (s+t+1))`, and `R' = R[e]/(e^3)`. Fix `c` in `R`, to be chosen in E8.
`P' = R'[y]/(y^2 + e y + e^2 c)`, `P = P'/eP' = R[y]/(y^2)`. `f = s+t`, `g = (s+1)(t+1)`.
`Q' = P'_f`, `Q = P_f`. `J' = gP'`. `M = P/(y)`, which is `R` with `y` acting as zero.

**E2 (the diagram).** All six rings are Noetherian. `A' -> P'` is flat: `P'` is free over `R'`
on `1, y`, and `R'` is free over `A'`. `P' -> Q'` is a localization. `A -> P` and `P -> Q` are
flat likewise. The vertical maps are surjective with kernel generated by `e`, which is
nilpotent. `P = P' (x)_{A'} A` and `Q = Q' (x)_{P'} P`.

**E3 (the ideal).** In `Spec R`, the zero set of `g` is the two points `(1,0)` and `(0,1)`,
and `f = 1` at both. So `f` is a unit in `R/(g)`, hence in the `R/(g)`-algebra `P'/gP'`, and
`P'/J' = Q'/J'Q'`.

**E4 (the module).** `M` is flat over the field `A`, and is a cyclic `P`-module.

**E5 (lifts exist when `c` is in the image of `wp`).** Let `h` be in `R` (possibly `h = 1`).
If `c = a^2 + a` with `a` in `R_h`, let `y` act on `R'_h` as multiplication by `e a`. Then
`(e a)^2 + e (e a) + e^2 c = e^2 (a^2 + a + c) = 0`, so `R'_h` is a `P'_h`-module. It is free
over `A'`, and modulo `e` it is `R_h` with `y` acting as zero, that is `M_h`.

**E6 (and only then).** Let `M'` be an `A'`-flat `P'_h`-module with `M'/eM'` isomorphic to
`M_h`. As an `R'_h`-module, `M'` is `A'`-flat and `M'/eM' = R_h` is flat over
`R'_h/eR'_h = R_h`; since `R'_h` is `A'`-flat and `e` is nilpotent, `M'` is flat over `R'_h`
(the fibrewise criterion of flatness for a nilpotent ideal). Lift `1` in `R_h` to `m` in `M'`.
The map `R'_h -> M'`, `r -> r m`, is surjective by Nakayama for the nilpotent ideal `(e)`, and
its kernel `K` has `K/eK = 0` because `Tor_1^{R'_h}(M', R_h) = 0`, so `K = 0`. Hence
`M' = R'_h`, and `y` acts as multiplication by some `n` in `R'_h`. Since `y` acts as zero
modulo `e`, `n = e a + e^2 b` with `a, b` in `R_h`. Then
`0 = n^2 + e n + e^2 c = e^2 (a^2 + a + c)`, and since `R'_h` is free over `R_h` on
`1, e, e^2`, `c = a^2 + a` in `R_h`.

**E7 (what the three conditions become).** By E5 and E6: (1) holds if and only if `c` is in
`wp(R)`; (2) holds if and only if `c` is in `wp(R_f)`, because `M (x)_P Q = M_f` and
`Q' = P'_f`; and `M_g` has an `A'`-flat lift over `P'_g` if and only if `c` is in `wp(R_g)`.
If `M_g` has such a lift, then so does `M_{g'}` over `P'_{g'}` for every `g'` in `J' = gP'`,
because `P'_{g'}` is a localization of `P'_g`.

**E8 (choice of `c`).** `Spec R` is the union of the lines `L1: s = 0`, `L2: t = 0`,
`L3: s + t = 1`, which meet in the three points `(0,0)`, `(0,1)`, `(1,0)`. In `Spec R`,
`V(f)` is the point `(0,0)` and `V(g)` is the two points `(0,1)`, `(1,0)`, so `D(f)` and
`D(g)` cover `Spec R`. `D(f)` is connected, `D(g)` has two connected components, and `D(fg)`
has three. For an affine `F_2`-scheme `Spec B`, the Artin-Schreier sequence gives
`H^1_et(Spec B, Z/2) = B/wp(B)`. The Mayer-Vietoris sequence of the cover gives that the
kernel of `R/wp(R) -> R_f/wp(R_f) + R_g/wp(R_g)` is the cokernel of
`H^0(D(f), Z/2) + H^0(D(g), Z/2) -> H^0(D(fg), Z/2)`, that is of a map
`(Z/2)^1 + (Z/2)^2 -> (Z/2)^3` whose image has order 4. So there is `c` in `R` that is in
`wp(R_f)` and in `wp(R_g)` but not in `wp(R)`.

**E9 (conclusion).** With this `c`, every hypothesis of the printed lemma holds under reading
(b), `M` is even a finite `P`-module, (2) holds and (1) fails.
