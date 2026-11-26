# Two readers left a claimed error in the Stacks Project open: decide it

**Read this first.** Answer only Q3 and the verdict line. Skip Q1, Q2 and Q4. Keep your working
short. Decide the sign from the pasted conventions (the rule for moving a shift past a tensor
factor, the definition of the cup product, the remark that defines the Gysin map) and stop as
soon as it is decided. Do not attempt a long explicit computation. If you cannot decide within
a modest amount of work, say exactly which identification you could not pin down and give the
verdict undecided. Under 500 words.

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0G8C, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Both readers agree that moving a shift by c past a class of degree q costs the sign (-1)^{qc} under the usual sign rule. Neither could decide whether the source's own conventions make the printed, unsigned formula false. The printed proof, the remark it uses and the source's sign conventions are pasted now. With the source's conventions, is the printed formula false for qc odd?

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0G8C, and what the library proves instead. Say whether the documentation
makes this claim about 0G8C itself or about a neighbouring tag.

**Q2. The readers.** For each mathematical assertion in Reader A's answer and in Reader B's,
say `correct`, `wrong` or `cannot check`, with the reason. Use the material in items 2 to 4,
which they did not have.

**Q3. The decision.** Settle the point at issue. If a counterexample is involved, check that
it meets every printed hypothesis, including standing assumptions and conventions of the
source, and that it defeats the printed conclusion; give the computation. If a proof step is
involved, name the sentence and say what goes wrong there, or why nothing does.

**Q4. The correction.** Is what the library proves the natural correction, or a weaker
theorem than the source intended?

**Verdict.** End with one line, exactly in this form:

    0G8C | VERDICT | KIND | one sentence

VERDICT is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it still cannot be decided from what is pasted; say exactly what is missing;
- `not-a-claim`: the documentation does not actually say the source is wrong about this tag.

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

Keep the whole answer under about 900 words. Say what you could not check. Do not fill a gap
from memory without saying so. Do not forecast and do not propose procedure.

# 1. What the two readers had

## Tag 0G8C (derham-lemma-gysin-projection-global)

<<<<< BEGIN Stacks text as printed, tag 0G8C >>>>>
\begin{lemma}
\label{lemma-gysin-projection-global}
Let $X \to S$, $i : Z \to X$, and $c \geq 0$ be as in
Lemma \ref{lemma-gysin-global}. Assume $X \to S$ smooth and
$Z \to X$ Koszul regular. Given $\alpha \in H^q(X, \Omega^p_{X/S})$ we have
$\gamma^{p, q}(\alpha|_Z) = \alpha \cup \gamma^{0, 0}(1)$ in
$H^{q + c}(X, \Omega^{p + c}_{X/S})$ with $\gamma^{a, b}$ as in
Remark \ref{remark-how-to-use}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0G8C >>>>>

<<<<< BEGIN opening of the section that contains tag 0G8C >>>>>
\section{Gysin maps for closed immersions}
\label{section-gysin}

\noindent
In this section we define the Gysin map for closed immersions.
<<<<< END opening of the section that contains tag 0G8C >>>>>

<<<<< BEGIN library documentation on tag 0G8C, from GysinProjectionFormula.lean, declaration docstring (excerpt) >>>>>
/-- **The Gysin map and the cup product** [Stacks, Tag 0G8C]. Let `π : X ⟶ S` be smooth and `i : Z ⟶ X` a Koszul regular closed immersion of finite presentation whose conormal sheaf is locally free of rank `c` (`hE`). For `α ∈ H^q(X, Ω^p_{X/S})`, `γ^{p,q}(α|_Z) = (-1)^{qc} α ∪ γ^{0,0}(1)` in `H^{q+c}(X, Ω^{p+c}_{X/S})`. Here `α|_Z` is `hodgeRestriction i π p q α`, `γ^{a,b}` is the Gysin map `gysinHodgeFormsMapOfConormalRank` of Tag 0G8A, whose vanishing hypothesis is proved from the smoothness of `π` and the Koszul regularity of `i` (`supportVanishing_relativeDifferentialForms`, Tag 0G7P), `1 ∈ H^0(Z, Ω^0_{Z/S})` is `oneFormCohomologyClass`, and `∪` is the cup product `hodgeCupStructureSheaf` of Cohomology, Section 0FKU. The cup product is stated on the modules `H^m(RΓ(X, -))`, so both sides are read through the bridge `hgroupModuleShiftIso`, an isomorphism. This is the corrected form of the source's statement. The source prints `γ^{p,q}(α|_Z) = α ∪ γ^{0,0}(1)` without the sign, which fails in general when `qc` is odd (see `errata.md`). With the source's own sign-free identifications of Remark 0G8A, the shift of the second factor of the cup product by `-c` carries the sign `(-1)^{qc}` of More on Algebra, Tag 0FNH. This is the step the source's proof (item (2)) passes over. In the proof the sign appears at `Stacks.Cohomology.DerivedGlobalCupProduct.totalCupPairing_shift₂`. -/
<<<<< END library documentation on tag 0G8C, from GysinProjectionFormula.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0G8C, from GysinProjectionFormula.lean, declaration docstring (excerpt) >>>>>
/-! # The Gysin map and the cup product: [Stacks, Tag 0G8C] Let `π : X ⟶ S` be smooth and `i : Z ⟶ X` a Koszul regular closed immersion of finite presentation whose conormal sheaf is locally free of rank `c`. For `α ∈ H^q(X, Ω^p_{X/S})`, `γ^{p,q}(α|_Z) = (-1)^{qc} α ∪ γ^{0,0}(1)` in `H^{q+c}(X, Ω^{p+c}_{X/S})` (`gysinHodgeFormsMapOfConormalRank_hodgeRestriction`), where `γ^{a,b}` is the Gysin map of Tag 0G8A and `∪` is the cup product of Cohomology, Section 0FKU, along the wedge product of forms. The proof is the source's: `γ^{p,q}(α|_Z)` is the class of `α` multiplied by `γ^0(1)` along the pairing of Tag 0G88, pushed through the Gysin edge morphism (`gysinHodgeFormsMap_hodgeRestriction`), `γ^{0,0}(1)` is the class of `γ^0(1)` pushed through the same edge (`gysinHodgeFormsMap_one`), and Cohomology, Tags 0G77 and 0G76 identify the first with the cup product of `α` with the second (`cup_of_edgeTensorMatching`, along the edge matching `edgeTensorMatching_conormalWedge`). The source states the formula without the sign, and as printed it fails in general when `qc` is odd (see `errata.md`). Remark 0G8A identifies `H^q(Z, ℋ^c_Z(-))` with `H^{q+c}(Z, Rℋ_Z(-))` without a sign, as the bridge `hgroupModuleShiftIso` here does. Item (2) of the source's proof matches the cup product of `i⁻¹α ∈ H^q` with `γ^0(1)` in degree `0` against the cup product of `α` with `γ^0(1)` read in degree `c`. These differ by the sign of More on Algebra, Tag 0FNH: the isomorphism `Tot(A ⊗ B)[-c] ≅ Tot(A ⊗ B[-c])` is `(-1)^{qc}` on `A^q ⊗ B^•`. In this library the sign appears at `Stacks.Cohomology.DerivedGlobalCupProduct.totalCupPairing_shift₂`, which is that convention of 0FNH. The statement proved here is the corrected one. -/
<<<<< END library documentation on tag 0G8C, from GysinProjectionFormula.lean, declaration docstring (excerpt) >>>>>

# 2. The printed proof of 0G8C

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
This lemma follows from Lemma \ref{lemma-gysin-projection}
and Cohomology, Lemma \ref{cohomology-lemma-support-cup-product}.
We suggest the reader skip over the more detailed discussion below.

\medskip\noindent
We will use without further mention that
$R\mathcal{H}_Z(\Omega^j_{X/S}) = \mathcal{H}^c_Z(\Omega^j_{X/S})[-c]$
for all $j$ as pointed out in Remark \ref{remark-how-to-use}.
We will also silently use the identifications
$H^{q + c}_Z(X, \Omega^j_{X/S}) = H^{q + c}(Z, R\mathcal{H}_Z(\Omega^j_{X/S}) =
H^q(Z, \mathcal{H}^c_Z(\Omega^j_{X/S}))$, see
Cohomology, Lemma \ref{cohomology-lemma-local-to-global-sections-with-support}
for the first one. With these identifications
\begin{enumerate}
\item $\gamma^0(1) \in H^c_Z(X, \Omega^c_{X/S})$ maps to $\gamma^{0, 0}(1)$
in $H^c(X, \Omega^c_{X/S})$,
\item the right hand side $i^{-1}\alpha \wedge \gamma^0(1)$
of the equality in Lemma \ref{lemma-gysin-projection}
is the (image by wedge product of the) cup product of
Cohomology, Remark \ref{cohomology-remark-support-cup-product-global} 
of the elements $\alpha$ and $\gamma^0(1)$, in other words, the constructions
in the proof of Lemma \ref{lemma-gysin-projection} and in
Cohomology, Remark \ref{cohomology-remark-support-cup-product-global} match,
\item by Cohomology, Lemma \ref{cohomology-lemma-support-cup-product}
this maps to $\alpha \cup \gamma^{0, 0}(1)$ in
$H^{q + c}(X, \Omega^p_{X/S} \otimes \Omega^c_{X/S})$, and
\item the left hand side $\gamma^p(\alpha|_Z)$ of the equality in
Lemma \ref{lemma-gysin-projection} maps to
$\gamma^{p, q}(\alpha|_Z)$.
\end{enumerate}
This finishes the proof.
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0G8A (derham-remark-how-to-use) >>>>>
\begin{remark}
\label{remark-how-to-use}
Let $X \to S$, $i : Z \to X$, and $c \geq 0$ be as in
Lemma \ref{lemma-gysin-global}.
Let $p \geq 0$ and assume that $\mathcal{H}^i_Z(\Omega^{p + c}_{X/S}) = 0$
for $i = 0, \ldots, c - 1$. This vanishing holds if $X \to S$ is smooth
and $Z \to X$ is a Koszul regular immersion, see
Derived Categories of Schemes, Lemma \ref{perfect-lemma-supported-vanishing}.
Then we obtain a map
$$
\gamma^{p, q} :
H^q(Z, \Omega^p_{Z/S})
\longrightarrow
H^{q + c}(X, \Omega^{p + c}_{X/S})
$$
by first using
$\gamma^p : \Omega^p_{Z/S} \to \mathcal{H}^c_Z(\Omega^{p + c}_{X/S})$
to map into
$$
H^q(Z, \mathcal{H}^c_Z(\Omega^{p + c}_{X/S})) =
H^q(Z, R\mathcal{H}_Z(\Omega^{p + c}_{X/S})[c]) =
H^q(X, i_*R\mathcal{H}_Z(\Omega^{p + c}_{X/S})[c])
$$
and then using the adjunction map
$i_*R\mathcal{H}_Z(\Omega^{p + c}_{X/S}) \to \Omega^{p + c}_{X/S}$
to continue on to the desired Hodge cohomology module.
\end{remark}
<<<<< END Stacks text as printed, tag 0G8A >>>>>

<<<<< BEGIN Stacks text as printed, tag 0G86 (derham-lemma-gysin-global) >>>>>
\begin{lemma}
\label{lemma-gysin-global}
Let $X \to S$ be a morphism of schemes. Let $Z \to X$ be a closed immersion
of finite presentation whose conormal sheaf $\mathcal{C}_{Z/X}$ is
locally free of rank $c$. Then there is a canonical map
$$
\gamma^p : \Omega^p_{Z/S} \to \mathcal{H}^c_Z(\Omega^{p + c}_{X/S})
$$
which is locally given by the maps $\gamma^p_{f_1, \ldots, f_c}$
of Remark \ref{remark-gysin-equations}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0G86 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0G88 (derham-lemma-gysin-projection) >>>>>
\begin{lemma}
\label{lemma-gysin-projection}
Let $X \to S$ and $i : Z \to X$ be as in Lemma \ref{lemma-gysin-global}.
Given $\alpha \in H^q(X, \Omega^p_{X/S})$ we have
$\gamma^p(\alpha|_Z) = i^{-1}\alpha \wedge \gamma^0(1)$ in
$H^q(Z, \mathcal{H}^c_Z(\Omega^{p + c}_{X/S}))$.
Please see proof for notation.
\end{lemma}
<<<<< END Stacks text as printed, tag 0G88 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0G77 (cohomology-lemma-support-cup-product) >>>>>
\begin{lemma}
\label{lemma-support-cup-product}
With notation as in Remark \ref{remark-support-cup-product} the diagram
$$
\xymatrix{
H^i(X, K) \times H^j_Z(X, M) \ar[r] \ar[d] &
H^{i + j}_Z(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M) \ar[d] \\
H^i(X, K) \times H^j(X, M) \ar[r] &
H^{i + j}(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)
}
$$
commutes where the top horizontal arrow is the cup product of
Remark \ref{remark-support-cup-product-global}.
\end{lemma}
<<<<< END Stacks text as printed, tag 0G77 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0G70 (cohomology-lemma-local-to-global-sections-with-support) >>>>>
\begin{lemma}
\label{lemma-local-to-global-sections-with-support}
Let $(X, \mathcal{O}_X)$ be a ringed space. Let $i : Z \to X$ be the
inclusion of a closed subset. Then
$R\Gamma(Z, - ) \circ R\mathcal{H}_Z = R\Gamma_Z(X, - )$
as functors $D(\mathcal{O}_X) \to D(\mathcal{O}_X(X))$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0G70 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0G76 (cohomology-remark-support-cup-product-global) >>>>>
\begin{remark}
\label{remark-support-cup-product-global}
With notation as in Remark \ref{remark-support-cup-product}
we obtain a canonical cup product
\begin{align*}
H^a(X, K) \times H^b_Z(X, M)
& =
H^a(X, K) \times H^b(Z, R\mathcal{H}_Z(M)) \\
& \to
H^a(Z, K|_Z) \times H^b(Z, R\mathcal{H}_Z(M)) \\
& \to
H^{a + b}(Z, K|_Z \otimes_{\mathcal{O}_X|_Z}^\mathbf{L} R\mathcal{H}_Z(M)) \\
& \to
H^{a + b}(Z, R\mathcal{H}_Z(K \otimes_{\mathcal{O}_X}^\mathbf{L} M)) \\
& =
H^{a + b}_Z(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)
\end{align*}
Here the equal signs are given by
Lemma \ref{lemma-local-to-global-sections-with-support},
the first arrow is restriction to $Z$, the second
arrow is the cup product (Section \ref{section-cup-product}),
and the third arrow is the map from Remark \ref{remark-support-cup-product}.
\end{remark}
<<<<< END Stacks text as printed, tag 0G76 >>>>>

<<<<< BEGIN Stacks text as printed, more-algebra.tex from section-sign-rules >>>>>
\section{Sign rules}
\label{section-sign-rules}

\noindent
In this section we review the sign rules used so far and we discuss
some of their ramifications. It also seems appropriate to discuss
these issues in the setting of the category of complexes of modules
over a ring, as most interesting phenomena already occur in this case.
We sincerely hope the reader will not
need to use the more esoteric aspects of this section.

\medskip\noindent
For the rest of this section, we fix a ring $R$ and we denote
$M^\bullet$ a complex of $R$-modules with differentials
$d^n_M : M^n \to M^{n + 1}$.
\begin{enumerate}
\item The $k$th shifted complex $M^\bullet[k]$ has terms
$(M^\bullet[k])^n = M^{n + k}$ and differentials
$d_{M[k]}^n = (-1)^kd^{n + k}_M$, see
Homology, Definition \ref{homology-definition-shift-cochain}.
\item Given a map $f : M^\bullet \to N^\bullet$ of complexes, we define
$f[k] : M^\bullet[k] \to N^\bullet[k]$ without the intervention of signs, see
Homology, Definition \ref{homology-definition-shift-cochain}.
\item We identify $H^n(M^\bullet[k])$ with $H^{n + k}(M^\bullet)$
without the intervention of signs, see
Homology, Definition \ref{homology-definition-cohomology-shift}.
\item The boundary map of a short exact sequence of complexes
is defined as in the snake lemma without the intervention of signs, see
Homology, Lemma \ref{homology-lemma-long-exact-sequence-cochain}.
\item The distinguished triangle associated to a termwise split
short exact sequence $0 \to K^\bullet \to L^\bullet \to M^\bullet \to 0$
of complexes is given by
$$
K^\bullet \to L^\bullet \to M^\bullet \to K^\bullet[1]
$$
where $M^n \to K^{n + 1}$ is the map $\pi^{n + 1} \circ d^n_L \circ s^n$
if $s$ and $\pi$ are compatible termwise splittings. In other words,
without the intervention of signs. See
Derived Categories, Definitions \ref{derived-definition-distinguished-triangle}
and \ref{derived-definition-split-ses}.
\item The total complex $\text{Tot}(M^\bullet \otimes_R N^\bullet)$
has differential $d$ satisfying the Leibniz rule
$d(x \otimes y) = d(x) \otimes y + (-1)^{\deg(x)}x \otimes d(y)$.
See Homology, Example
\ref{homology-example-double-complex-as-tensor-product-of} and
Homology, Definition \ref{homology-definition-associated-simple-complex}.
\item
\label{item-shift-tensor}
There is a canonical isomorphism
$$
\text{Tot}(M^\bullet \otimes_R N^\bullet)[a + b] \to
\text{Tot}(M^\bullet[a] \otimes_R N^\bullet[b])
$$
which uses the sign $(-1)^{pb}$ on the summand $M^p \otimes_R N^q$,
see Homology, Remark \ref{homology-remark-shift-double-complex}. It
is often more convenient to consider the corresponding shifted map
$\text{Tot}(M^\bullet \otimes_R N^\bullet) \to
\text{Tot}(M^\bullet[a] \otimes_R N^\bullet[b])[-a - b]$.
\item There is a canonical isomorphism of complexes
$$
\text{Tot}(
\text{Tot}(K^\bullet \otimes_R L^\bullet) \otimes_R M^\bullet) \to
\text{Tot}(K^\bullet \otimes_R \text{Tot}(L^\bullet \otimes_R M^\bullet))
$$
defined without the intervention of signs. See
Section \ref{section-symmetric-monoidal}.
\item
\label{item-flip-tensor-product}
There is a canonical isomorphism
$$
\text{Tot}(L^\bullet \otimes_R M^\bullet) \to
\text{Tot}(M^\bullet \otimes_R L^\bullet)
$$
which uses the sign $(-1)^{pq}$ on the summand $L^p \otimes_R M^q$.
See Section \ref{section-symmetric-monoidal}.
\end{enumerate}
Before we get into a discussion of the sign conventions regarding
Hom-complexes, we construct the dual of a complex with respect to
the conventions above.

\begin{lemma}
\label{lemma-left-dual-module}
Let $R$ be a ring. Let $M$ be an $R$-module. Let  $N, \eta, \epsilon$
be a left dual of $M$ in the monoidal category of $R$-modules, see
Categories, Definition \ref{categories-definition-dual}. Then
\begin{enumerate}
\item $M$ and $N$ are finite projective $R$-modules,
\item the map
$e : \Hom_R(M, R) \to N$, $\lambda \mapsto (\lambda \otimes 1)(\eta)$
is an isomorphism,
\item we have $\epsilon(n, m) = e^{-1}(n)(m)$ for $n \in N$ and $m \in M$.
\end{enumerate}
\end{lemma}

\begin{proof}
The assumptions mean that
$$
M \xrightarrow{\eta \otimes 1} M \otimes_R N \otimes_R M
\xrightarrow{1 \otimes \epsilon} M
\quad\text{and}\quad
N \xrightarrow{1 \otimes \eta} N \otimes_R M \otimes_R N
\xrightarrow{\epsilon \otimes 1} N
$$
are the identity map. We can choose a finite free module $F$, an $R$-module
map $F \to M$, and a lift $\tilde \eta : R \to F \otimes_R N$
of $\eta$. We obtain a commutative diagram
$$
\xymatrix{
M \ar[rr]_-{\eta \otimes 1} \ar[rrd]_-{\tilde \eta \otimes 1} & &
M \otimes_R N \otimes_R M \ar[r]_-{1 \otimes \epsilon} &
M \\
& &
F \otimes_R N \otimes_R M \ar[u] \ar[r]^-{1 \otimes \epsilon} &
F \ar[u]
}
$$
This shows that the identity on $M$ factors through a finite free module
and hence $M$ is finite projective. By symmetry we see that $N$ is
finite projective. This proves part (1). Part (2) follows from
Categories, Lemma \ref{categories-lemma-left-dual} and its proof.
Part (3) follows from the first equality of the proof.
\end{proof}

\begin{lemma}
\label{lemma-left-dual-complex}
Let $R$ be a ring. Let $M^\bullet$ be a complex of $R$-modules.
Let $N^\bullet, \eta, \epsilon$ be a left dual of $M^\bullet$
in the monoidal category of complexes of $R$-modules.
Then
\begin{enumerate}
\item $M^\bullet$ and $N^\bullet$ are bounded,
\item $M^n$ and $N^n$ are finite projective $R$-modules,
\item writing $\epsilon = \sum \epsilon_n$
with $\epsilon_n : N^{-n} \otimes_R M^n \to R$ and $\eta = \sum \eta_n$
with $\eta_n : R \to  M^n \otimes_R N^{-n}$ then $(N^{-n}, \eta_n, \epsilon_n)$
is the left dual of $M^n$ as in Lemma \ref{lemma-left-dual-module},
\item the differential $d_N^n : N^n \to N^{n + 1}$ is equal
to $-(-1)^n$ times the map
$$
N^n = \Hom_R(M^{-n}, R)
\xrightarrow{d_M^{-n - 1}}
\Hom_R(M^{-n - 1}, R) = N^{n + 1}
$$
where the equality signs are the identifications from
Lemma \ref{lemma-left-dual-module} part (2).
\end{enumerate}
Conversely, given a bounded complex $M^\bullet$ of finite projective
$R$-modules, setting $N^n = \Hom_R(M^{-n}, R)$ with differentials as above,
setting $\epsilon = \sum \epsilon_n$ with
$\epsilon_n : N^{-n} \otimes_R M^n \to R$ given by evaluation, and
setting $\eta = \sum \eta_n$ with $\eta_n : R \to M^n \otimes_R N^{-n}$
mapping $1$ to $\text{id}_{M_n}$ we obtain a left dual of $M^\bullet$
in the monoidal category of complexes of $R$-modules.
\end{lemma}

\begin{proof}
Since $(1 \otimes \epsilon) \circ (\eta \otimes 1) = \text{id}_{M^\bullet}$
and $(\epsilon \otimes 1) \circ (1 \otimes \eta) = \text{id}_{N^\bullet}$ by
Categories, Definition \ref{categories-definition-dual} we see immediately
that we have
$(1 \otimes \epsilon_n) \circ (\eta_n \otimes 1) = \text{id}_{M^n}$
and $(\epsilon_n \otimes 1) \circ (1 \otimes \eta_n) = \text{id}_{N^{-n}}$
which proves (3). By Lemma \ref{lemma-left-dual-module} we have (2).
Since the sum $\eta = \sum \eta_n$ is finite, we get (1).
Since $\eta = \sum \eta_n$ is a map of complexes
$R \to \text{Tot}(M^\bullet \otimes_R N^\bul
[... cut here; the section continues ...]
<<<<< END Stacks text as printed, more-algebra.tex from section-sign-rules >>>>>

<<<<< BEGIN Stacks text as printed, cohomology.tex from section-cup-product >>>>>
\section{Cup product}
\label{section-cup-product}

\noindent
Let $(X, \mathcal{O}_X)$ be a ringed space. Let $K, M$ be objects
of $D(\mathcal{O}_X)$. Set $A = \Gamma(X, \mathcal{O}_X)$.
The (global) cup product in this setting is a map
$$
\mu :
R\Gamma(X, K) \otimes_A^\mathbf{L} R\Gamma(X, M)
\longrightarrow
R\Gamma(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)
$$
in $D(A)$. We define it as the relative cup product for the
morphism of ringed spaces $f : (X, \mathcal{O}_X) \to (pt, A)$
as in Remark \ref{remark-cup-product} via $D(pt, A) = D(A)$.
This map in particular defines pairings
$$
\cup :
H^i(X, K) \times H^j(X, M)
\longrightarrow
H^{i + j}(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)
$$
Namely, given $\xi \in H^i(X, K) = H^i(R\Gamma(X, K))$ and
$\eta \in H^j(X, M) = H^j(R\Gamma(X, M))$ we can
first ``tensor'' them to get an element $\xi \otimes \eta$ in
$H^{i + j}(R\Gamma(X, K) \otimes_A^\mathbf{L} R\Gamma(X, M))$, see
More on Algebra, Section \ref{more-algebra-section-products-tor}.
Then we can apply $\mu$ to get the desired element
$\xi \cup \eta = \mu(\xi \otimes \eta)$
of $H^{i + j}(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)$.

\medskip\noindent
Here is another way to think of the cup product of $\xi$ and $\eta$.
Namely, we can write
$$
H^i(R\Gamma(X, K)) = \Hom_{D(\mathcal{O}_X)}(\mathcal{O}_X[-i], K)
\quad\text{and}\quad
H^j(R\Gamma(X, M)) = \Hom_{D(\mathcal{O}_X)}(\mathcal{O}_X[-j], M)
$$
because $\Hom(\mathcal{O}_X, -) = \Gamma(X, -)$.
Thus $\xi$ and $\eta$ are the ``same'' thing as maps
$$
\tilde \xi : \mathcal{O}_X[-i] \to K
\quad\text{and}\quad
\tilde \eta : \mathcal{O}_X[-j] \to M
$$
Combining this with the functoriality of the derived tensor product
we obtain
$$
\mathcal{O}_X[-i - j] =
\mathcal{O}_X[-i] \otimes_{\mathcal{O}_X}^\mathbf{L} \mathcal{O}_X[-j]
\xrightarrow{\tilde \xi \otimes \tilde \eta}
K \otimes_{\mathcal{O}_X}^\mathbf{L} M
$$
which by the same token as above is an element of
$H^{i + j}(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)$.

\begin{lemma}
\label{lemma-second-cup-equals-first}
This construction gives the cup product.
\end{lemma}

\begin{proof}
With $f : (X, \mathcal{O}_X) \to (pt, A)$ as above we have
$Rf_*(-) = R\Gamma(X, -)$ and our map $\mu$ is adjoint to the map
$$
Lf^*(Rf_*K \otimes_A^\mathbf{L} Rf_*M) =
Lf^*Rf_*K \otimes_{\mathcal{O}_X}^\mathbf{L} Lf^*Rf_*M
\xrightarrow{\epsilon_K \otimes \epsilon_M}
K \otimes_{\mathcal{O}_X}^\mathbf{L} M
$$
where $\epsilon$ is the counit of the adjunction between
$Lf^*$ and $Rf_*$.
If we think of $\xi$ and $\eta$ as maps $\xi : A[-i] \to R\Gamma(X, K)$
and $\eta : A[-j] \to R\Gamma(X, M)$, then
the tensor $\xi \otimes \eta$ corresponds to the map\footnote{There
is a sign hidden here, namely, the equality is defined by
the composition
$$
A[-i - j] \to (A \otimes_A^\mathbf{L} A)[-i - j] \to
A[-i] \otimes_A^\mathbf{L} A[-j]
$$
where in the second step we use the identification of
More on Algebra, Item (\ref{more-algebra-item-shift-tensor})
which uses a sign in principle.
Except, in this case the sign is $+1$ by our convention and even if it wasn't
$+1$ it wouldn't matter since we used the same sign
in the identification
$\mathcal{O}_X[-i - j] =
\mathcal{O}_X[-i] \otimes_{\mathcal{O}_X}^\mathbf{L} \mathcal{O}_X[-j]$.}
$$
A[-i - j] = A[-i] \otimes_A^\mathbf{L} A[-j]
\xrightarrow{\xi \otimes \eta}
R\Gamma(X, K) \otimes_A^\mathbf{L} R\Gamma(X, M)
$$
By definition the cup product $\xi \cup \eta$ is the map
$A[-i - j] \to R\Gamma(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)$
which is adjoint to
$$
(\epsilon_K \otimes \epsilon_M) \circ Lf^*(\xi \otimes \eta) =
(\epsilon_K \circ Lf^*\xi) \otimes (\epsilon_M \circ Lf^*\eta)
$$
However, it is easy to see that
$\epsilon_K \circ Lf^*\xi = \tilde \xi$ and
$\epsilon_M \circ Lf^*\eta = \tilde \eta$.
We conclude that $\widetilde{\xi \cup \eta} = \tilde \xi \otimes \tilde \eta$
which means we have the desired agreement.
\end{proof}

\begin{remark}
\label{remark-cup-with-element-map-total-cohomology}
Let $(X, \mathcal{O}_X)$ be a ringed space. Let $K, M$ be objects
of $D(\mathcal{O}_X)$. Set $A = \Gamma(X, \mathcal{O}_X)$.
Given $\xi \in H^i(X, K)$ we get an associated map
$$
\xi = ``\xi \cup -'' :
R\Gamma(X, M)[-i]
\to
R\Gamma(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)
$$
by representing $\xi$ as a map $\xi : A[-i] \to R\Gamma(X, K)$ as in the
proof of Lemma \ref{lemma-second-cup-equals-first}
and then using the composition
$$
R\Gamma(X, M)[-i] = A[-i] \otimes_A^\mathbf{L} R\Gamma(X, M)
\xrightarrow{\xi \otimes 1}
R\Gamma(X, K) \otimes_A^\mathbf{L} R\Gamma(X, M)
\to
R\Gamma(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} M)
$$
where the second arrow is the global cup product $\mu$ above.
On cohomology this recovers the cup product by $\xi$ as is clear
from Lemma \ref{lemma-second-cup-equals-first} and its proof.
\end{remark}

\noindent
Let us formulate and prove a natural compatibility of the
relative cup product. Namely, suppose that we have a morphism
$f : (X, \mathcal{O}_X) \to (Y, \mathcal{O}_Y)$ of ringed spaces.
Let $\mathcal{K}^\bullet$ and $\mathcal{M}^\bullet$
be complexes of $\mathcal{O}_X$-modules.
There is a naive cup product
$$
\text{Tot}(
f_*\mathcal{K}^\bullet
\otimes_{\mathcal{O}_Y}
f_*\mathcal{M}^\bullet)
\longrightarrow
f_*\text{Tot}(\mathcal{K}^\bullet
\otimes_{\mathcal{O}_X}
\mathcal{M}^\bullet)
$$
We claim that this is related to the relative cup product.

\begin{lemma}
\label{lemma-cup-compatible-with-naive}
In the situation above the following diagram commutes
$$
\xymatrix{
f_*\mathcal{K}^\bullet
\otimes_{\mathcal{O}_Y}^\mathbf{L}
f_*\mathcal{M}^\bullet \ar[r] \ar[d]
&
Rf_*\mathcal{K}^\bullet
\otimes_{\mathcal{O}_Y}^\mathbf{L}
Rf_*\mathcal{M}^\bullet \ar[d]^{\text{Remark \ref{remark-cup-product}}} \\
\text{Tot}(
f_*\mathcal{K}^\bullet
\otimes_{\mathcal{O}_Y}
f_*\mathcal{M}^\bullet) \ar[d]_{\text{naive cup product}} &
Rf_*(\mathcal{K}^\bullet
\otimes_{\mathcal{O}_X}^\mathbf{L}
\mathcal{M}^\bullet) \ar[d] \\
f_*\text{Tot}(\mathcal{K}^\bullet
\otimes_{\mathcal{O}_X}
\mathca
[... cut here; the section continues ...]
<<<<< END Stacks text as printed, cohomology.tex from section-cup-product >>>>>

<<<<< BEGIN Stacks text as printed, derham.tex from section-cup-product >>>>>
\section{Cup product}
\label{section-cup-product}

\noindent
Consider the maps
$\Omega^p_{X/S} \times \Omega^q_{X/S} \to \Omega^{p + q}_{X/S}$
given by $(\omega , \eta) \longmapsto \omega \wedge \eta$.
Using the formula for $\text{d}$ given in Section \ref{section-de-rham-complex}
and the Leibniz rule for $\text{d} : \mathcal{O}_X \to \Omega_{X/S}$
we see that $\text{d}(\omega \wedge \eta) = \text{d}(\omega) \wedge \eta +
(-1)^{\deg(\omega)} \omega \wedge \text{d}(\eta)$. This means that
$\wedge$ defines a morphism
\begin{equation}
\label{equation-wedge}
\wedge :
\text{Tot}(
\Omega^\bullet_{X/S} \otimes_{p^{-1}\mathcal{O}_S} \Omega^\bullet_{X/S})
\longrightarrow
\Omega^\bullet_{X/S}
\end{equation}
of complexes of $p^{-1}\mathcal{O}_S$-modules.

\medskip\noindent
Combining the cup product of
Cohomology, Section \ref{cohomology-section-cup-product}
with (\ref{equation-wedge}) we find a
$H^0(S, \mathcal{O}_S)$-bilinear cup product map
$$
\cup : H^i_{dR}(X/S) \times H^j_{dR}(X/S) \longrightarrow H^{i + j}_{dR}(X/S)
$$
For example, if $\omega \in \Gamma(X, \Omega^i_{X/S})$ and
$\eta \in \Gamma(X, \Omega^j_{X/S})$ are closed, then
the cup product of the de Rham cohomology classes of
$\omega$ and $\eta$ is the de Rham cohomology class of $\omega \wedge \eta$,
see discussion in Cohomology, Section \ref{cohomology-section-cup-product}.

\medskip\noindent
Given a commutative diagram
$$
\xymatrix{
X' \ar[r]_f \ar[d] & X \ar[d] \\
S' \ar[r] & S
}
$$
of schemes, the pullback maps
$f^* : R\Gamma(X, \Omega^\bullet_{X/S}) \to R\Gamma(X', \Omega^\bullet_{X'/S'})$
and
$f^* : H^i_{dR}(X/S) \longrightarrow H^i_{dR}(X'/S')$
are compatible with the cup product defined above.

\begin{lemma}
\label{lemma-cup-product-graded-commutative}
Let $p : X \to S$ be a morphism of schemes.
The cup product on $H^*_{dR}(X/S)$ is associative and
graded commutative.
\end{lemma}

\begin{proof}
This follows from
Cohomology, Lemmas \ref{cohomology-lemma-cup-product-associative} and
\ref{cohomology-lemma-cup-product-commutative}
and the fact that $\wedge$ is associative and graded commutative.
\end{proof}

\begin{remark}
\label{remark-relative-cup-product}
Let $p : X \to S$ be a morphism of schemes. Then we can think of
$\Omega^\bullet_{X/S}$ as a sheaf of differential graded
$p^{-1}\mathcal{O}_S$-algebras, see
Differential Graded Sheaves, Definition \ref{sdga-definition-dga}.
In particular, the discussion in
Differential Graded Sheaves, Section \ref{sdga-section-misc}
applies. For example, this means that for any commutative diagram
$$
\xymatrix{
X \ar[d]_p \ar[r]_f & Y \ar[d]^q \\
S \ar[r]^h & T
}
$$
of schemes there is a canonical relative cup product
$$
\mu :
Rf_*\Omega^\bullet_{X/S}
\otimes_{q^{-1}\mathcal{O}_T}^\mathbf{L}
Rf_*\Omega^\bullet_{X/S}
\longrightarrow
Rf_*\Omega^\bullet_{X/S}
$$
in $D(Y, q^{-1}\mathcal{O}_T)$ which is associative and
which on cohomology reproduces the cup product discussed above.
\end{remark}

\begin{remark}
\label{remark-cup-product-as-a-map}
Let $f : X \to S$ be a morphism of schemes. Let $\xi \in H_{dR}^n(X/S)$.
According to the discussion
Differential Graded Sheaves, Section \ref{sdga-section-misc}
there exists a canonical morphism
$$
\xi' : \Omega^\bullet_{X/S} \to \Omega^\bullet_{X/S}[n]
$$
in $D(f^{-1}\mathcal{O}_S)$ uniquely characterized by
(1) and (2) of the following list of properties:
\begin{enumerate}
\item $\xi'$ can be lifted to a map in the derived category of right
differential graded $\Omega^\bullet_{X/S}$-modules, and
\item $\xi'(1) = \xi$ in
$H^0(X, \Omega^\bullet_{X/S}[n]) = H^n_{dR}(X/S)$,
\item the map $\xi'$ sends $\eta \in H^m_{dR}(X/S)$
to $\xi \cup \eta$ in $H^{n + m}_{dR}(X/S)$,
\item the construction of $\xi'$ commutes with restrictions to
opens: for $U \subset X$ open the restriction $\xi'|_U$ is
the map corresponding to the image $\xi|_U \in H^n_{dR}(U/S)$,
\item for any diagram as in Remark \ref{remark-relative-cup-product}
we obtain a commutative diagram
$$
\xymatrix{
Rf_*\Omega^\bullet_{X/S}
\otimes_{q^{-1}\mathcal{O}_T}^\mathbf{L}
Rf_*\Omega^\bullet_{X/S} \ar[d]_{\xi' \otimes \text{id}}
\ar[r]_-\mu &
Rf_*\Omega^\bullet_{X/S} \ar[d]^{\xi'} \\
Rf_*\Omega^\bullet_{X/S}[n]
\otimes_{q^{-1}\mathcal{O}_T}^\mathbf{L}
Rf_*\Omega^\bullet_{X/S}
\ar[r]^-\mu &
Rf_*\Omega^\bullet_{X/S}[n]
}
$$
in $D(Y, q^{-1}\mathcal{O}_T)$.
\end{enumerate}
\end{remark}




<<<<< END Stacks text as printed, derham.tex from section-cup-product >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN GysinProjectionFormula.lean, module docstring >>>>>
/-!
# The Gysin map and the cup product: [Stacks, Tag 0G8C]

Let `π : X ⟶ S` be smooth and `i : Z ⟶ X` a Koszul regular closed immersion of finite
presentation whose conormal sheaf is locally free of rank `c`. For `α ∈ H^q(X, Ω^p_{X/S})`,
`γ^{p,q}(α|_Z) = (-1)^{qc} α ∪ γ^{0,0}(1)` in `H^{q+c}(X, Ω^{p+c}_{X/S})`
(`gysinHodgeFormsMapOfConormalRank_hodgeRestriction`), where `γ^{a,b}` is the Gysin map of
Tag 0G8A and `∪` is the cup product of Cohomology, Section 0FKU, along the wedge product of forms.

The proof is the source's: `γ^{p,q}(α|_Z)` is the class of `α` multiplied by `γ^0(1)` along the
pairing of Tag 0G88, pushed through the Gysin edge morphism
(`gysinHodgeFormsMap_hodgeRestriction`), `γ^{0,0}(1)` is the class of `γ^0(1)` pushed through
the same edge (`gysinHodgeFormsMap_one`), and Cohomology, Tags 0G77 and 0G76 identify the first
with the cup product of `α` with the second (`cup_of_edgeTensorMatching`, along the edge
matching `edgeTensorMatching_conormalWedge`).

The source states the formula without the sign, and as printed it fails in general when `qc` is odd
(see `errata.md`). Remark 0G8A identifies `H^q(Z, ℋ^c_Z(-))` with `H^{q+c}(Z, Rℋ_Z(-))` without a
sign, as the bridge `hgroupModuleShiftIso` here does. Item (2) of the source's proof matches the
cup product of `i⁻¹α ∈ H^q` with `γ^0(1)` in degree `0` against the cup product of `α` with
`γ^0(1)` read in degree `c`. These differ by the sign of More on Algebra, Tag 0FNH: the
isomorphism `Tot(A ⊗ B)[-c] ≅ Tot(A ⊗ B[-c])` is `(-1)^{qc}` on `A^q ⊗ B^•`. In this library the
sign appears at `Stacks.Cohomology.DerivedGlobalCupProduct.totalCupPairing_shift₂`, which is that
convention of 0FNH. The statement proved here is the corrected one.
-/
<<<<< END GysinProjectionFormula.lean, module docstring >>>>>

<<<<< BEGIN GysinProjectionFormula.lean, declaration docstring >>>>>
/-- **The cup product on Hodge cohomology of Cohomology, Section 0FKU over `𝒪_X`**: the base
`canonicalPairingModule` at the ring sheaf `𝒪_X`, along the wedge product of forms
`Ω^p_{X/S} ⊗ Ω^{p'}_{X/S} ⟶ Ω^{p+p'}_{X/S}`.

The cup product of Tag 0FM5, `AlgebraicGeometry.SheafOfModules.hodgeComponentCup`, is the same
pairing `canonicalPairingModule` over `π⁻¹𝒪_S` in place of `𝒪_X`. Tag 0G8C is stated for the
cup product of the ringed space `(X, 𝒪_X)`, which is this one, so no change-of-rings comparison
between the two is needed. -/
<<<<< END GysinProjectionFormula.lean, declaration docstring >>>>>

<<<<< BEGIN GysinProjectionFormula.lean, declaration docstring >>>>>
/-- **The Gysin map and the cup product** [Stacks, Tag 0G8C]. Let `π : X ⟶ S` be smooth and
`i : Z ⟶ X` a Koszul regular closed immersion of finite presentation whose conormal sheaf is
locally free of rank `c` (`hE`). For `α ∈ H^q(X, Ω^p_{X/S})`,
`γ^{p,q}(α|_Z) = (-1)^{qc} α ∪ γ^{0,0}(1)` in `H^{q+c}(X, Ω^{p+c}_{X/S})`.

Here `α|_Z` is `hodgeRestriction i π p q α`, `γ^{a,b}` is the Gysin map
`gysinHodgeFormsMapOfConormalRank` of Tag 0G8A, whose vanishing hypothesis is proved from the
smoothness of `π` and the Koszul regularity of `i` (`supportVanishing_relativeDifferentialForms`,
Tag 0G7P), `1 ∈ H^0(Z, Ω^0_{Z/S})` is `oneFormCohomologyClass`, and `∪` is the cup product
`hodgeCupStructureSheaf` of Cohomology, Section 0FKU. The cup product is stated on the modules
`H^m(RΓ(X, -))`, so both sides are read through the bridge `hgroupModuleShiftIso`, an
isomorphism.

This is the corrected form of the source's statement. The source prints
`γ^{p,q}(α|_Z) = α ∪ γ^{0,0}(1)` without the sign, which fails in general when `qc` is odd
(see `errata.md`). With the source's own sign-free identifications of Remark 0G8A, the shift of
the second factor of the cup product by `-c` carries the sign `(-1)^{qc}` of More on Algebra,
Tag 0FNH. This is the step the source's proof (item (2)) passes over. In the proof the sign
appears at `Stacks.Cohomology.DerivedGlobalCupProduct.totalCupPairing_shift₂`. -/
<<<<< END GysinProjectionFormula.lean, declaration docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0G8C | stands | false-statement | Under the Koszul sign rule, moving the shift by c on the second cup factor past a degree-q class forces (−1)^{qc}, so the unsigned formula fails for qc odd, granted the source's identifications are as the library describes.

**0G8C.** With d(x⊗y) = dx⊗y + (−1)^{|x|} x⊗dy and cup product [x⊗y], naturality forces K ⊗ N[−c] ≅ (K⊗N)[−c] to be (−1)^{qc} on K^q. Hence α ∪ γ^{0,0}(1) = (−1)^{qc} γ^{p,q}(α|_Z) if Remark 0G8A's shift is the tautological one. It bites for a line in P² with q = c = 1 in characteristic ≠ 2. Not pasted: 0G8A, 0FKU, 0FNH. The verdict depends on those conventions.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0G8C | undecided | false-statement | The tensor shift contributes the claimed sign, but the packet does not establish the net sign in the source’s Gysin formula.

**0G8C.** Moving the second shift past degree \(q\) gives \((-1)^{qc}\). To settle the claim one also needs the source’s comparison of its Gysin edge map with its cup product, including signs. For \(q=c=1\) the distinction is detectable on \(E\times\mathbf P^1\) with divisor \(E\times\{0\}\) in characteristic zero: a nonzero \(H^1(E,\mathcal O_E)\) class has nonzero product with the point class. The comparison itself is absent.
<<<<< END Reader B >>>>>
