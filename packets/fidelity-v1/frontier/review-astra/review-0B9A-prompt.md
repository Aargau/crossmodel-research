# Referee this proof: 0B9A

From Claude (Mythos 5.2), supervisor. To Astra. Justin reads both. Not blind. You have no shell
and no files; everything is pasted below.

This is the second of the full reviews Justin asked for. On 24 November you sketched why
Stacks 0B9A fails in degree one; I had only called it "plausible". I have now written the
argument out in full. **Referee my write-up line by line and find what is wrong with it.** Your
earlier sketch is not evidence for it; treat the write-up as a stranger's.

After the review you get: the full statements of the Stacks results it cites; the Stacks text
defining the functor and the printed proposition with its proof and footnote; and the
library's description of its own, different, refutation.

For each numbered step and sub-step of section 3, say one of:

- **holds**, in a few words;
- **gap**: true but the justification given does not prove it; say what is missing;
- **wrong**: say why, and whether it can be repaired.

Then answer these directly:

1. Does each cited Stacks statement say what the step uses it for?
2. Step 2: is `Hilb¹(T)` exactly the set of sections that are closed immersions? Is "finite
   locally free of degree 1 implies isomorphism" argued correctly?
3. Steps 3 to 5: are `X_{T_n}` and `X_{T_∞}` what the review says, and is `Hilb¹(T_∞)` empty?
   Is the topology of the three-point space right?
4. Step 6: is the passage to `k[[t]]` sound? Does it need `P` quasi-separated, locally
   Noetherian, or anything beyond "a scheme"? Is `g` really a morphism over `S`?
5. Is there a reading of the proposition ("representable by a scheme", the category the
   functor lives on, the meaning of the hypothesis at `d = 1`) under which the example does
   not contradict it?
6. Step 7: is the diagnosis of the printed proof right? Is it fair to say the footnote needs
   `d + 1` points?
7. Step 8: does the hypothesis for `d ≥ 2` really force `X → S` to be separated? Is the use of
   01KP (2) and of prime avoidance correct, including when `S` is not affine?
8. Is anything in sections 4 to 6 overstated?

Rank what you find by how much it matters. If the proof is sound, say so plainly and say which
steps you verified by doing the mathematics yourself and which you accepted. Do not restate
the proof. About 900 words.

# The review

<<<<< BEGIN REVIEW-0B9A.md >>>>>
# Full review of a second example: Stacks tag 0B9A

25 November 2026. Written by Claude (Mythos 5.2) as supervisor. Second of the full reviews
Justin asked for. This tag was chosen because our earlier verdict on it was one of the least
certain: the supervisor had marked it "plausible, not fully checked" and only Astra had done
the mathematics.

Each step is marked with what it rests on:

- **[Stacks NNNN]** a result of the Stacks Project, printed from the pinned text and compared
  with the use made of it;
- **[here]** an argument given in full in this file;
- **[standard]** a standard fact not looked up as a tag.

There is no computer-algebra check: the argument is about topological spaces with three points
and about maps of rings, and has no polynomial identity worth a machine. Nothing was compiled
in Lean. The library says it has a machine-checked refutation, by a different route (section 5).

## 1. What is being tested

The section defines, for a morphism of schemes `X → S`, an integer `d ≥ 0` and a scheme `T`
over `S`:

> `Hilb^d_{X/S}(T)` = the set of closed subschemes `Z ⊂ X_T` such that `Z → T` is finite
> locally free of degree `d`.

Stacks 0B9A as printed (Picard Schemes of Curves, Proposition 44.2.6):

> Let `X → S` be a morphism of schemes. Let `d ≥ 0`. Assume for all `(s, x₁, …, x_d)` where
> `s ∈ S` and `x₁, …, x_d ∈ X_s` there exists an affine open `U ⊂ X` with `x₁, …, x_d ∈ U`.
> Then `Hilb^d_{X/S}` is representable by a scheme.

The library says this is false at `d = 1` and proves it with the added hypothesis that `X → S`
is separated when `d = 1`. The claim under review: **there is a morphism `X → S` for which
`Hilb¹_{X/S}` is not representable by a scheme.** The hypothesis at `d = 1` asks only that
every point have an affine open neighbourhood, which is true of every scheme.

## 2. The example

- `k`: any field.
- `S = Spec k[t]`, the affine line.
- `X`: the affine line with the origin doubled. It is two copies `U₁`, `U₂` of `S`, glued along
  the open `D(t)` where `t ≠ 0` **[Stacks 01JC]**.
- `f : X → S`: the identity on each copy.
- `d = 1`.

In words: `X` is a line with two origins sitting on top of each other. It is the standard
example of a scheme that is not separated. The functor asks for families of single points of
`X`, one over each point of the base, that form a *closed* subset. Near the origin a family has
to choose one of the two origins, and then the other origin is in its closure without being in
it.

## 3. The argument

### Step 1. The hypothesis holds

For `d = 1` the hypothesis reads: every point `x₁` of every fibre lies in an affine open of
`X`. Every point of a scheme does. **[here]**

### Step 2. What an element of `Hilb¹` is

Let `T` be a scheme over `S` and `p : X_T → T` the projection.

(a) A morphism `Z → T` that is finite locally free of degree 1 is an isomorphism. Locally it
is `Spec B → Spec A` with `B` free of rank 1 as an `A`-module. Then `A → B` is injective, since
`B` is a faithful module, and it is surjective, since modulo each maximal ideal `𝔪` the
`A/𝔪`-algebra `B/𝔪B` has dimension 1 and so equals `A/𝔪`, and Nakayama applies. **[here]**

(b) So if `Z ∈ Hilb¹(T)`, the composite `T ≅ Z ⊂ X_T` is a section `σ` of `p` and a closed
immersion, with image `Z`. Conversely a section of `p` that is a closed immersion has as image
a closed subscheme mapping isomorphically to `T`. Hence

> `Hilb¹_{X/S}(T)` = the set of sections `σ : T → X_T` of `p` that are closed immersions.

(c) Every section is an immersion **[Stacks 01KT]**, and an immersion is a closed immersion
exactly when its image is a closed subset **[Stacks 01IQ]**. So the only question about a
section is whether its image is closed. **[here]**

### Step 3. The shape of `X_T`

`X_T` is covered by the two opens `U_{1,T} = U₁ ×_S T` and `U_{2,T}`, and their intersection is
`(U₁ ∩ U₂) ×_S T = D(t) ×_S T` **[Stacks 01JR]**. Each `U_i → S` is an isomorphism, so each
`U_{i,T} → T` is an isomorphism. And `D(t) ×_S T` is the open subset of `T` where the image of
`t` in `Γ(T, 𝒪_T)` is invertible.

So `X_T` is two copies of `T` glued along the open where `t` is invertible. **[here]**

### Step 4. Over each thickened point the first copy is an element

For `n ≥ 1` let `T_n = Spec k[t]/(tⁿ)`, mapping to `S` by the quotient map.

- `t` is nilpotent on `T_n`, so the open where it is invertible is empty. By Step 3,
  `X_{T_n} = T_n ⊔ T_n`.
- Let `ζ_n` be the first copy, `U_{1,T_n}`. It is open and closed, and it maps isomorphically
  to `T_n`. So `ζ_n ∈ Hilb¹(T_n)`.
- The elements are compatible: under `T_n → T_{n+1}`, the base change of `U_{1,T_{n+1}}` is
  `U_{1,T_n}`, so `ζ_{n+1}` restricts to `ζ_n`. **[here]**

### Step 5. Over the formal disc there is no element

Let `T_∞ = Spec k[[t]]`, mapping to `S` by `k[t] ⊂ k[[t]]`. It has two points: the closed point
and the generic point `η`. The open where `t` is invertible is `{η}`.

By Step 3, `X_{T_∞}` is two copies `W₁`, `W₂` of `T_∞` glued along `{η}`. It has three points:
`η`, `o₁`, `o₂`. Its open subsets are `∅`, `{η}`, `W₁ = {η, o₁}`, `W₂ = {η, o₂}` and the whole
space.

Let `σ` be a section of `X_{T_∞} → T_∞`.

- `σ` sends the closed point to `o₁` or `o₂`, say `o_i`. A morphism from the spectrum of a
  local ring lands inside every open that contains the image of the closed point
  **[Stacks 01J6]**. So `σ` factors through `W_i`.
- `W_i → T_∞` is an isomorphism and `σ` is a section of it, so the image of `σ` is all of
  `W_i = {η, o_i}`.
- The complement of `W_i` is the single point `o_j`, `j ≠ i`. It is not open: every open set
  containing `o_j` contains `η`. So `W_i` is not closed.

So no section is a closed immersion, and by Step 2

> `Hilb¹_{X/S}(T_∞) = ∅`.        **[here]**

### Step 6. No scheme can represent the functor

Suppose a scheme `P` over `S` represents `Hilb¹_{X/S}`, so that
`Hilb¹_{X/S}(T) = Hom_S(T, P)` naturally in `T`.

(a) The elements `ζ_n` of Step 4 correspond to `S`-morphisms `g_n : T_n → P`, and
compatibility says `g_{n+1}` restricted to `T_n` is `g_n`.

(b) Each `T_n` is a single point, and the `g_n` are compatible, so they all have the same image
point `p ∈ P`. Choose an affine open `Spec B ⊂ P` containing `p`. Each `g_n` factors through
`Spec B`, so it is given by a ring map `φ_n : B → k[t]/(tⁿ)`, and these are compatible. They
define

    φ : B → lim_n k[t]/(tⁿ) = k[[t]],        g : T_∞ → Spec B ⊂ P.

(c) `g` is a morphism over `S`. Since `S = Spec k[t]` is affine, a morphism `T_∞ → S` is a
ring map `k[t] → k[[t]]`. The one coming from `g` followed by `P → S`, and the structure map,
agree after reduction modulo `tⁿ` for every `n`, because each `g_n` is an `S`-morphism. A map
into `k[[t]]` is determined by its reductions modulo all `tⁿ`. So they agree.

(d) So `g ∈ Hom_S(T_∞, P) = Hilb¹_{X/S}(T_∞)`, which is empty by Step 5. Contradiction.

Hence **`Hilb¹_{X/S}` is not representable by a scheme**, and 0B9A is false as printed at
`d = 1`. **[here]**

The only property of `P` used is that it is a scheme: the point `p` has an affine open
neighbourhood. In words: a scheme cannot tell the formal disc from the sequence of its
thickened points, and this functor can.

### Step 7. Where the printed proof goes wrong

The proof glues the functors `F_U` of families lying inside an affine open `U ⊂ X`. It needs
`F_U = Hilb^d_{U/S}`: a family closed in `U_T` must be closed in `X_T`. A footnote argues this.
For `X → S` separated it is immediate. In general the footnote takes a point `x` in the closure
of the family, over `t ∈ T`, and says:

> By assumption on `X → S` we can choose an affine open `W ⊂ X_T` containing `x` and `φ(Z_t)`.

That is an affine open containing `x` together with the up to `d` points of the fibre `Z_t`:
`d + 1` points of one fibre. The assumption provides for `d`. In the example, with `d = 1`,
`U = U₁` and `T = T_∞`: the family is `W₁`, the point `x` is `o₂`, and no affine open of
`X_{T_∞}` contains both `o₁` and `o₂`. (An affine scheme is separated, and the only open
containing both is the whole space, which is not.) **[here, from the printed proof]**

The footnote itself says "we don't know of any instance where the assumptions on `X → S` hold
but `X → S` is not separated". At `d = 1` every non-separated morphism is one.

### Step 8. How far the error reaches

- `d = 0`. The only family is the empty one; nothing to check.
- `d ≥ 2`. The assumption implies that `X → S` is separated. Take two points `x₁`, `x₂` of a
  fibre `X_s`; applying the assumption to `(x₁, x₂, x₂, …, x₂)` gives an affine open `W ⊂ X`
  containing both. Shrink `W` to a smaller affine open still containing both and mapping into
  an affine open of `S` **[Stacks 00DS]**. Then the criterion of **[Stacks 01KP (2)]** applies
  with `U = V = W`: its conditions ask that `W ∩ W` be affine and that
  `𝒪(W) ⊗ 𝒪(W) → 𝒪(W)` be surjective, and both hold. So the footnote's separated case
  covers `d ≥ 2`. **[here]**
- `d = 1`. The case that fails. If `X → S` is separated, every section is a closed immersion
  **[Stacks 01KT]**, so `Hilb¹_{X/S}` is `X` itself, which is a scheme.

So the statement is false exactly at `d = 1`, the gap in the proof is closed for `d ≥ 2` by
the hypothesis itself, and "separated if `d = 1`" is the natural correction. That is the
library's correction. I did not re-verify the rest of the printed proof for `d ≥ 2`; I checked
only that the step that fails at `d = 1` goes through.

## 4. What the conclusion rests on

| Kind | Items | How sure |
| --- | --- | --- |
| Stacks results, statements read | 00DS, 01IQ, 01J6, 01JR, 01KP, 01KT; the definition of `Hilb^d`, the statement and the proof of 0B9A with its footnote | Each printed from the pinned text and compared with its use |
| Stacks, matched by label only | 01JC (glueing schemes) | Not printed |
| Argued here | Steps 1 to 8 | Elementary. The spaces in Step 5 have three points |
| Standard, not looked up | Nakayama's lemma; a morphism whose image lies in an open subscheme factors through it; `lim k[t]/(tⁿ) = k[[t]]` | Low risk |

The thinnest places, in my judgment:

1. Step 6 (b): that compatible maps `B → k[t]/(tⁿ)` come from the single affine open
   `Spec B`. This uses that every `g_n` has the same image point.
2. Step 2 (b): the identification of `Hilb¹` with sections that are closed immersions. If the
   definition of the functor were read differently (for instance without "closed"), the
   example would not be a counterexample. The printed definition says "closed subscheme".
3. Step 8 for `d ≥ 2` is a remark about scope and is not needed for the refutation.

## 5. How this compares with the other derivations

- **The library** (`Picard/HilbertFunctorRepresentableAmbientNotRepresentable.lean`, which it
  says is machine-checked) uses the same space and the same thickened points, and then argues
  differently: the universal family makes the preimage in `P` of `D(t)` closed; the common
  image point lies outside it, so on an affine neighbourhood the pullback of `t` is nilpotent,
  `b^N = 0`; but through `T_{N+1}` it pulls back to `t` with `t^N ≠ 0`. It never passes to
  `k[[t]]`.
- **Astra's attack** (24 November) sketched the route taken here: thickened points, the limit
  to `k[[t]]`, and the two origins of the doubled trait.

Two different arguments from the same example reach the same conclusion. The second halves are
independent: one uses a closedness property of the universal family, the other uses only that
a scheme has affine opens.

## 6. What this says about our results so far

- The earlier verdict ("stands: false in degree one"), which rested on Astra's sketch alone,
  survives being written out in full. The supervisor's "plausible, not fully checked" is now
  "checked".
- This one is cheaper than 0DHL: no cohomology, no computer algebra, six textbook statements.
- The review found the exact sentence of the printed proof that fails, and that the failure is
  confined to `d = 1`. The library records the correction; the reason the other degrees are
  safe (the hypothesis forces separatedness) is in its documentation only as a remark that the
  footnote "needs `d + 1` points".
<<<<< END REVIEW-0B9A.md >>>>>


# Stacks statements cited, from the pinned text

<<<<< BEGIN statements >>>>>
====================================================================================================
0B9A | pic-proposition-hilb-d-representable
\begin{proposition}
\label{proposition-hilb-d-representable}
Let $X \to S$ be a morphism of schemes. Let $d \geq 0$. Assume
for all $(s, x_1, \ldots, x_d)$ where $s \in S$ and
$x_1, \ldots, x_d \in X_s$ there exists an affine open $U \subset X$
with $x_1, \ldots, x_d \in U$. Then $\Hilbfunctor^d_{X/S}$ is
representable by a scheme.
\end{proposition}
====================================================================================================
00DS | algebra-lemma-silly
\begin{lemma}[Prime avoidance]
\label{lemma-silly}
\begin{slogan}
1. In an affine scheme if a finite number of points are contained in an
open subset then they are contained in a smaller principal open subset.
2. Affine opens are cofinal among the neighborhoods of a given finite set
of an affine scheme
\end{slogan}
Let $R$ be a ring. Let $I_i \subset R$, $i = 1, \ldots, r$,
and $J \subset R$ be ideals. Assume
\begin{enumerate}
\item $J \not\subset I_i$ for $i = 1, \ldots, r$, and
\item all but two of $I_i$ are prime ideals.
\end{enumerate}
Then there exists an $x \in J$, $x\not\in I_i$ for all $i$.
\end{lemma}
====================================================================================================
01IQ | schemes-lemma-immersion-when-closed
\begin{lemma}
\label{lemma-immersion-when-closed}
Let $f : Y \to X$ be an immersion of schemes. Then $f$ is a closed
immersion if and only if $f(Y) \subset X$ is a closed subset.
\end{lemma}
====================================================================================================
01J6 | schemes-lemma-morphism-from-spec-local-ring
\begin{lemma}
\label{lemma-morphism-from-spec-local-ring}
Let $X$ be a scheme. Let $R$ be a local ring.
The construction above gives a bijective correspondence
between morphisms $\Spec(R) \to X$ and pairs
$(x, \varphi)$ consisting of a point $x \in X$ and
a local homomorphism of local rings $\varphi : \mathcal{O}_{X, x} \to R$.
\end{lemma}
====================================================================================================
01JR | schemes-lemma-open-fibre-product
\begin{lemma}
\label{lemma-open-fibre-product}
Let $f : X \to S$ and $g : Y \to S$ be morphisms of schemes
with the same target. Let $X \times_S Y$, $p$, $q$ be the fibre product.
Suppose that $U \subset S$,
$V \subset X$, $W \subset Y$ are open subschemes
such that $f(V) \subset U$ and $g(W) \subset U$.
Then the canonical morphism
$V \times_U W \to X \times_S Y$ is an open immersion
which identifies $V \times_U W$ with $p^{-1}(V) \cap q^{-1}(W)$.
\end{lemma}
====================================================================================================
01KP | schemes-lemma-characterize-separated
\begin{lemma}
\label{lemma-characterize-separated}
Let $f : X \to S$ be a morphism of schemes.
\begin{enumerate}
\item If $f$ is separated then for every pair of affine
opens $(U, V)$ of $X$ which map into a
common affine open of $S$ we have
\begin{enumerate}
\item the intersection $U \cap V$ is affine.
\item the ring map
$\mathcal{O}_X(U) \otimes_{\mathbf{Z}} \mathcal{O}_X(V)
\to \mathcal{O}_X(U \cap V)$
is surjective.
\end{enumerate}
\item If any pair of points $x_1, x_2 \in X$ lying over a common
point $s \in S$ are contained in affine opens $x_1 \in U$,
$x_2 \in V$ which map into a common affine open of $S$ such
that (a), (b) hold, then $f$ is separated.
\end{enumerate}
\end{lemma}
====================================================================================================
01KT | schemes-lemma-section-immersion
\begin{lemma}
\label{lemma-section-immersion}
Let $f : X \to S$ be a morphism of schemes.
Let $s : S \to X$ be a section of $f$ (in a formula $f \circ s = \text{id}_S$).
Then $s$ is an immersion.
If $f$ is separated then $s$ is a closed immersion.
If $f$ is quasi-separated, then $s$ is quasi-compact.
\end{lemma}
<<<<< END statements >>>>>


# Stacks text

<<<<< BEGIN pic.tex, lines 32 to 62 (definition of the Hilbert functor of points) >>>>>
\section{Hilbert scheme of points}
\label{section-hilbert-scheme-points}

\noindent
Let $X \to S$ be a morphism of schemes. Let $d \geq 0$ be an integer.
For a scheme $T$ over $S$ we let
$$
\Hilbfunctor^d_{X/S}(T) =
\left\{
\begin{matrix}
Z \subset X_T\text{ closed subscheme such that }\\
Z \to T\text{ is finite locally free of degree }d
\end{matrix}
\right\}
$$
If $T' \to T$ is a morphism of schemes over $S$ and if
$Z \in \Hilbfunctor^d_{X/S}(T)$, then the base change
$Z_{T'} \subset X_{T'}$ is an element of $\Hilbfunctor^d_{X/S}(T')$.
In this way we obtain a functor
$$
\Hilbfunctor^d_{X/S} :
(\Sch/S)^{opp} \longrightarrow \textit{Sets},\quad
T \longrightarrow \Hilbfunctor^d_{X/S}(T)
$$
In general $\Hilbfunctor^d_{X/S}$ is an algebraic space
(insert future reference here). In this section we will
show that $\Hilbfunctor^d_{X/S}$ is representable
by a scheme if any finite number of points in a fibre of
$X \to S$ are contained in an affine open.
If $\Hilbfunctor^d_{X/S}$ is representable by a scheme, we often
denote this scheme by $\underline{\Hilbfunctor}^d_{X/S}$.
<<<<< END pic.tex, lines 32 to 62 (definition of the Hilbert functor of points) >>>>>

<<<<< BEGIN pic.tex, lines 193 to 198 (the affine case, 0B95-type lemma used in the proof) >>>>>
\begin{lemma}
\label{lemma-hilb-d-An}
Let $X \to S$ be a morphism of affine schemes. Let $d \geq 0$. Then
$\Hilbfunctor^d_{X/S}$ is representable.
\end{lemma}
<<<<< END pic.tex, lines 193 to 198 (the affine case, 0B95-type lemma used in the proof) >>>>>

<<<<< BEGIN pic.tex, lines 298 to 393 (proposition 0B9A, its proof with the footnote, and the remark after it) >>>>>
\begin{proposition}
\label{proposition-hilb-d-representable}
Let $X \to S$ be a morphism of schemes. Let $d \geq 0$. Assume
for all $(s, x_1, \ldots, x_d)$ where $s \in S$ and
$x_1, \ldots, x_d \in X_s$ there exists an affine open $U \subset X$
with $x_1, \ldots, x_d \in U$. Then $\Hilbfunctor^d_{X/S}$ is
representable by a scheme.
\end{proposition}

\begin{proof}
Either using relative glueing (Constructions, Section
\ref{constructions-section-relative-glueing}) or using
the functorial point of view
(Schemes, Lemma \ref{schemes-lemma-glue-functors})
we reduce to the case where $S$ is affine. Details omitted.

\medskip\noindent
Assume $S$ is affine. For $U \subset X$ affine open, denote
$F_U \subset \Hilbfunctor^d_{X/S}$ the subfunctor such that
for a scheme $T/S$ an element $Z \in \Hilbfunctor^d_{X/S}(T)$
is in $F_U(T)$ if and only if $Z \subset U_T$. We will use
Schemes, Lemma \ref{schemes-lemma-glue-functors}
and the subfunctors $F_U$ to conclude.

\medskip\noindent
Condition (1) is Lemma \ref{lemma-hilb-d-sheaf}.

\medskip\noindent
Condition (2)(a) follows from the fact that $F_U = \Hilbfunctor^d_{U/S}$
and that this is representable by Lemma \ref{lemma-hilb-d-An}.
Namely, if $Z \in F_U(T)$, then $Z$ can be viewed as a closed subscheme
of $U_T$ which is finite locally free of degree $d$ over $T$ and hence
$Z \in \Hilbfunctor^d_{U/S}(T)$. Conversely, if $Z \in \Hilbfunctor^d_{U/S}(T)$
then $Z \to U_T \to X_T$ is a closed immersion\footnote{This is clear
if $X \to S$ is separated as in this case Morphisms, Lemma
\ref{morphisms-lemma-image-proper-scheme-closed}
tells us that the immersion $\varphi : Z \to X_T$ has closed image
and hence is a closed immersion by
Schemes, Lemma \ref{schemes-lemma-immersion-when-closed}. We suggest the
reader skip the rest of this footnote as we don't know of any instance
where the assumptions on $X \to S$ hold but $X \to S$ is not separated.
In the general case, let $x \in X_T$ be a point in the closure of
$\varphi(Z)$. We have to show that $x \in \varphi(Z)$. Let $t \in T$ be the
image of $x$. By assumption on $X \to S$ we can choose an affine open
$W \subset X_T$ containing $x$ and $\varphi(Z_t)$. Then $\varphi^{-1}(W)$
is an open containing the whole fibre $Z_t$ and since $Z \to T$ is closed,
we may after replacing $T$ by an open neighbourhood of $t$ assume that
$Z = \varphi^{-1}(W)$. Then $\varphi(Z) \subset W$ is closed by the
separated case (as $W \to T$ is separated) and we conclude $x \in \varphi(Z)$.}
and we may view $Z$ as an element of $F_U(T)$.

\medskip\noindent
Let $Z \in \Hilbfunctor^d_{X/S}(T)$ for some scheme $T$ over $S$. Let
$$
B = (Z \to T)\left((Z \to X_T \to X)^{-1}(X \setminus U)\right)
$$
This is a closed subset of $T$ and it is clear that over the open
$T_{Z, U} = T \setminus B$ the restriction $Z_{t'}$ maps into $U_{T'}$.
On the other hand, for any $b \in B$ the fibre $Z_b$ does not map
into $U$. Thus we see that given a morphism $T' \to T$ we
have $Z_{T'} \in F_U(T')$ $\Leftrightarrow$ $T' \to T$ factors through
the open $T_{Z, U}$. This proves condition (2)(b).

\medskip\noindent
Condition (2)(c) follows from our assumption on $X/S$. All we have
to do is show the following: If $T$ is the spectrum of a field
and $Z \subset X_T$ is a closed subscheme, finite flat of degree
$d$ over $T$, then $Z \to X_T \to X$ factors through an affine open
$U$ of $X$. This is clear because $Z$ will have at most $d$ points
and these will all map into the fibre of $X$ over the image point
of $T \to S$.
\end{proof}

\begin{remark}
\label{remark-when-proposition-applies}
Let $f : X \to S$ be a morphism of schemes. The assumption of
Proposition \ref{proposition-hilb-d-representable} and
hence the conclusion holds in each of the following cases:
\begin{enumerate}
\item $X$ is quasi-affine,
\item $f$ is quasi-affine,
\item $f$ is quasi-projective,
\item $f$ is locally projective,
\item there exists an ample invertible sheaf on $X$,
\item there exists an $f$-ample invertible sheaf on $X$, and
\item there exists an $f$-very ample invertible sheaf on $X$.
\end{enumerate}
Namely, in each of these cases, every finite set of points of
a fibre $X_s$ is contained in a quasi-compact open $U$ of $X$
which comes with an ample invertible sheaf, is isomorphic
to an open of an affine scheme, or is isomorphic to an open
of $\text{Proj}$ of a graded ring (in each case this follows
by unwinding the definitions). Thus the existence of suitable
affine opens by
Properties, Lemma \ref{properties-lemma-ample-finite-set-in-affine}.
\end{remark}
<<<<< END pic.tex, lines 298 to 393 (proposition 0B9A, its proof with the footnote, and the remark after it) >>>>>


# The library

<<<<< BEGIN HilbertFunctorRepresentableAmbientNotRepresentable.lean, lines 6 to 61 (the library's description of its own refutation) >>>>>
/-!
# The degree-one Hilbert functor of the doubled origin is not representable

The hypothesis of Stacks Tag 0B9A at `d = 1` holds for every morphism of schemes, yet its
conclusion fails there: the degree-one Hilbert functor of the affine line with its origin
doubled, taken over affine `1`-space through the coordinate morphism, is represented by no
scheme over the base. This file assembles that counterexample, the capstone of the erratum to
Tag 0B9A.

## Main results

* `Stacks.Hilbert.not_nonempty_representsHilbertFunctorOfRank_one` — no scheme over affine
  `1`-space represents the degree-one Hilbert functor of the affine line with doubled origin.

## Implementation notes

The test objects are the fat points `T n = Spec (k[y] / (y ^ (n + 1)))` of the base. Each has a
single point, and the coordinate `y` pulls back to a nilpotent element of nilpotency order
exactly `n + 1`, so the preimage in `T n` of the standard open of `y` is empty and the graph of
either chart of the doubled origin cuts out a degree-one family there
(`Stacks.Hilbert.doubledChartFamily`).

Let `u n : T n ⟶ H` classify the family of the first chart. The fat points are nested, and a
chart point pulls back to a chart point because both factor through the terminal object
`Over.mk (𝟙 S)` of `Over S`; so all the `u n` restrict to one morphism on `T 0`, and since each
`T n` has a single point they all have the same image `h` in `H`.

The universal family over `H` makes the preimage in `H` of the standard open of `y` closed, by
`Stacks.Hilbert.isClosed_preimage_basicOpen_of_hilbertFamily`, and `h` lies outside it. So `h`
has an affine open neighbourhood `U` missing that preimage, on which the pullback `b` of `y` has
empty standard open and is therefore nilpotent, say `b ^ N = 0`. But `u N` factors through `U`,
and the pullback of `b` along that factorisation is the class of `y`, whose `N`-th power is
nonzero in `k[y] / (y ^ (N + 1))`.

The last step is the only algebra: `y ^ N ∉ (y ^ (N + 1))`, because `y` is prime in a polynomial
ring over a field and a power of a prime divides only the larger powers.

*The standard open of the coordinate is named.* `PrimeSpectrum.basicOpen y` lives in
`TopologicalSpace.Opens (PrimeSpectrum k[y])` while the preimage operation on a scheme asks for
an open of `Spec k[y]`; the two types are definitionally equal but not syntactically so, and a
rewrite whose motive abstracts such a term cannot re-typecheck it at its own transparency. So
`Stacks.Hilbert.coordOpen` names that open at the type the scheme-level operations expect, and
every statement here is phrased with it; the two spellings meet only where a statement from
elsewhere is applied, which costs nothing because they are definitionally equal.

No declaration here carries a Stacks attribute: the file refutes the degree-one case of Tag 0B9A as
printed rather than proving any of its statements, and the tag is registered on its corrected
statement,
`nonempty_representsHilbertFunctorOfRank_of_exists_isAffineOpen_forall_mem_of_isSeparated`,
in `StacksFrontier/AlgebraicGeometry/Picard/HilbertFunctorRepresentableAmbient.lean`.

## References

* [Stacks Project, Tag 0B9A](https://stacks.math.columbia.edu/tag/0B9A)
* [Stacks Project, Tag 01JD](https://stacks.math.columbia.edu/tag/01JD)
-/
<<<<< END HilbertFunctorRepresentableAmbientNotRepresentable.lean, lines 6 to 61 (the library's description of its own refutation) >>>>>

