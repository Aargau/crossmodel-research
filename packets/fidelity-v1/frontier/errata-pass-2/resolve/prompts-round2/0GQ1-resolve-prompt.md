# Two readers left a claimed error in the Stacks Project open: decide it

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Two readers were each given the printed statement of tag 0GQ1, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** Whether the library's documentation says the printed text of 0GQ1 is wrong at all, given that the printed proof itself states that the statement and proof of the compatibility are omitted and points to the remark that follows it (0GQ2) for a direct argument; and whether that remark supplies the argument.

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of 0GQ1, and what the library proves instead. Say whether the documentation
makes this claim about 0GQ1 itself or about a neighbouring tag.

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

    0GQ1 | VERDICT | KIND | CORRECTION | one sentence

VERDICT is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it still cannot be decided from what is pasted; say exactly what is missing;
- `not-a-claim`: the documentation does not actually say the source is wrong about this tag.

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

CORRECTION is a separate verdict on what the library proves instead, whatever the first
verdict was: `natural` (the right repair, or simply what the source means), `weaker` (true but
gives up more than the fault requires), `wrong` (itself false, or does not repair the fault),
`unclear` (the documentation does not say enough), `none` (no corrected statement is involved).

Keep the whole answer under about 900 words. Say what you could not check. Do not fill a gap
from memory without saying so. Do not forecast and do not propose procedure.

# 1. What the two readers had

## Tag 0GQ1 (defos-lemma-extensions-of-relative-ringed-spaces-functorial)

<<<<< BEGIN Stacks text as printed, tag 0GQ1 >>>>>
\begin{lemma}
\label{lemma-extensions-of-relative-ringed-spaces-functorial}
Let $f : (X, \mathcal{O}_X) \to (S, \mathcal{O}_S)$ and
$g : (Y, \mathcal{O}_Y) \to (X, \mathcal{O}_X)$ be morphisms
of ringed spaces. Let $\mathcal{F}$ be a $\mathcal{O}_X$-module.
Let $\mathcal{G}$ be a $\mathcal{O}_Y$-module. Let
$c : \mathcal{F} \to \mathcal{G}$ be a $g$-map. Finally, consider
\begin{enumerate}
\item[(a)] $0 \to \mathcal{F} \to \mathcal{O}_{X'} \to \mathcal{O}_X \to 0$
an extension of $f^{-1}\mathcal{O}_S$-algebras
corresponding to $\xi \in \Ext^1_{\mathcal{O}_X}(\NL_{X/S}, \mathcal{F})$, and
\item[(b)] $0 \to \mathcal{G} \to \mathcal{O}_{Y'} \to \mathcal{O}_Y \to 0$
an extension of $g^{-1}f^{-1}\mathcal{O}_S$-algebras
corresponding to $\zeta \in \Ext^1_{\mathcal{O}_Y}(\NL_{Y/S}, \mathcal{G})$.
\end{enumerate}
See Lemma \ref{lemma-extensions-of-relative-ringed-spaces}.
Then there is an $S$-morphism $g' : Y' \to X'$
compatible with $g$ and $c$ if and only if $\xi$ and $\zeta$
map to the same element of
$\Ext^1_{\mathcal{O}_Y}(Lg^*\NL_{X/S}, \mathcal{G})$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GQ1 >>>>>

<<<<< BEGIN opening of the section that contains tag 0GQ1 >>>>>
\section{Deformations of ringed spaces and the naive cotangent complex}
\label{section-deformations-ringed-spaces}

\noindent
In this section we use the naive cotangent complex to do a little bit
of deformation theory. We start with a first order thickening
$t : (S, \mathcal{O}_S) \to (S', \mathcal{O}_{S'})$ of ringed spaces.
We denote $\mathcal{J} = \Ker(t^\sharp)$ and we
identify the underlying topological spaces of $S$ and $S'$.
Moreover we assume given a morphism of ringed spaces
$f : (X, \mathcal{O}_X) \to (S, \mathcal{O}_S)$, an $\mathcal{O}_X$-module
$\mathcal{G}$, and an $f$-map $c : \mathcal{J} \to \mathcal{G}$
of sheaves of modules (Sheaves, Definition \ref{sheaves-definition-f-map}
and Section \ref{sheaves-section-ringed-spaces-functoriality-modules}).
In this section we ask ourselves whether we can find
the question mark fitting into the following diagram
<<<<< END opening of the section that contains tag 0GQ1 >>>>>

<<<<< BEGIN library documentation on tag 0GQ1, from DerivedExtensionClassCriterion.lean, comment on the tag attribute (excerpt) >>>>>
the criterion for the DERIVED pullback Lf^*𝖭𝖫_{S/S'} of the source's statement, with the image of ξ the constructed map pullbackExtClass. Carried, exactly as in the degreewise form: the two-term structure P with hP, the bijection e of Steps 1 to 3 of 08U8, and hcompat, the 0GPZ/08U8 compatibility whose statement and proof the source omits
<<<<< END library documentation on tag 0GQ1, from DerivedExtensionClassCriterion.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GQ1, from ExtensionClassComparison.lean, comment on the tag attribute (excerpt) >>>>>
the equivalence, deduced from clause (1) of 08U8: the two Ext¹ classes agree exactly when a compatible S-morphism exists. The two-term structure of g^*𝖭𝖫_{X/S} is now constructed rather than assumed, by pulledNaiveCotangentTwoTerm. Two conditions remain inputs: (i) the bijection e between the compatible S-morphisms and the factorizations of the difference homomorphism — Steps 1 to 3 of 08U8, an input there too — and (ii) hcompat, the compatibility between the constructions in the proofs of 0GPZ and 08U8 whose statement and proof the source omits. The class read off from ξ is taken as its image in Ext¹(g^*𝖭𝖫_{X/S}, 𝒢); the first of the source's two maps is not constructed here
<<<<< END library documentation on tag 0GQ1, from ExtensionClassComparison.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GQ1, from DerivedExtensionClassCriterion.lean, declaration docstring (excerpt) >>>>>
/-- For the derived pullback `Lf^*𝖭𝖫_{S/S'}`: a lift compatible with `f` and the prescribed map `c` exists if and only if the class of the extension `𝒪_{X'}`, restricted along a comparison `q : Lf^*𝖭𝖫_{S/S'} ⟶ 𝖭𝖫_{X/S'}`, agrees with the image `pullbackExtClass f t c xi` of `ξ ∈ Ext¹_{𝒪_S}(𝖭𝖫_{S/S'}, 𝒥)` in `Ext¹_{𝒪_X}(Lf^*𝖭𝖫_{S/S'}, 𝒢)`. The compatible lifts are the type `Lift`, identified by `e` with the factorizations of the difference homomorphism `δ` through the degree `0` term, and `hcompat` says that the difference of the two classes is the obstruction class. -/
<<<<< END library documentation on tag 0GQ1, from DerivedExtensionClassCriterion.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GQ1, from ExtensionClassComparison.lean, declaration docstring (excerpt) >>>>>
/-- An `S`-morphism `Y' ⟶ X'` compatible with `g` and the `g`-map `c` exists if and only if `ξ = restrictExtClass g f G ζ` in `Ext¹_{𝒪_Y}(g^*𝖭𝖫_{X/S}, 𝒢)`. Here `δ : g^*(𝒥/𝒥²) ⟶ 𝒢` is a homomorphism out of the conormal term of the two-term structure `AlgebraicGeometry.RingedSpaceThickening.pulledNaiveCotangentTwoTerm g f`. The theorem takes as hypotheses a bijection `e` between the type `Lift` of compatible morphisms and the factorizations of `δ` through the degree `0` term `g^*Ω`, and the identity `hcompat`: the difference `ξ - restrictExtClass g f G ζ` is the obstruction class of `δ`. -/
<<<<< END library documentation on tag 0GQ1, from ExtensionClassComparison.lean, declaration docstring (excerpt) >>>>>

# 2. The printed proof of 0GQ1

<<<<< BEGIN Stacks text as printed >>>>>
\begin{proof}
The stament makes sense as we have the maps
$$
\Ext^1_{\mathcal{O}_X}(\NL_{X/S}, \mathcal{F}) \to
\Ext^1_{\mathcal{O}_Y}(Lg^*\NL_{X/S}, Lg^*\mathcal{F}) \to
\Ext^1_{\mathcal{O}_Y}(Lg^*\NL_{X/S}, \mathcal{G})
$$
using the map $Lg^*\mathcal{F} \to g^*\mathcal{F} \xrightarrow{c} \mathcal{G}$
and
$$
\Ext^1_{\mathcal{O}_Y}(\NL_{Y/S}, \mathcal{G}) \to
\Ext^1_{\mathcal{O}_Y}(Lg^*\NL_{X/S}, \mathcal{G})
$$
using the map $Lg^*\NL_{X/S} \to \NL_{Y/S}$.
The statement of the lemma can be deduced from
Lemma \ref{lemma-huge-diagram-ringed-spaces} applied to the diagram
$$
\xymatrix{
& 0 \ar[r] &
\mathcal{G} \ar[r] &
\mathcal{O}_{Y'} \ar[r] &
\mathcal{O}_Y \ar[r] & 0 \\
& 0 \ar[r]|\hole & 0 \ar[u] \ar[r] &
\mathcal{O}_S \ar[u] \ar[r]|\hole &
\mathcal{O}_S \ar[u] \ar[r] & 0 \\
0 \ar[r] &
\mathcal{F} \ar[ruu] \ar[r] &
\mathcal{O}_{X'} \ar[r] &
\mathcal{O}_X \ar[ruu] \ar[r] & 0 \\
0 \ar[r] & 0 \ar[ruu]|\hole \ar[u] \ar[r] &
\mathcal{O}_S \ar[ruu]|\hole \ar[u] \ar[r] &
\mathcal{O}_S \ar[ruu]|\hole \ar[u] \ar[r] & 0
}
$$
and a compatibility between the constructions in the proofs
of Lemmas \ref{lemma-extensions-of-relative-ringed-spaces} and
\ref{lemma-huge-diagram-ringed-spaces}
whose statement and proof we omit. (See remark below for a direct argument.)
\end{proof}
<<<<< END Stacks text as printed >>>>>

# 3. Statements the printed text refers to, or that a reader asked for

<<<<< BEGIN Stacks text as printed, tag 0GQ2 (defos-remark-extensions-of-relative-ringed-spaces-functorial) >>>>>
\begin{remark}
\label{remark-extensions-of-relative-ringed-spaces-functorial}
Let $f : (X, \mathcal{O}_X) \to (S, \mathcal{O}_S)$,
$g : (Y, \mathcal{O}_Y) \to (X, \mathcal{O}_X)$,
$\mathcal{F}$,
$\mathcal{G}$,
$c : \mathcal{F} \to \mathcal{G}$,
$0 \to \mathcal{F} \to \mathcal{O}_{X'} \to \mathcal{O}_X \to 0$,
$\xi \in \Ext^1_{\mathcal{O}_X}(\NL_{X/S}, \mathcal{F})$,
$0 \to \mathcal{G} \to \mathcal{O}_{Y'} \to \mathcal{O}_Y \to 0$,
and $\zeta \in \Ext^1_{\mathcal{O}_Y}(\NL_{Y/S}, \mathcal{G})$
be as in Lemma \ref{lemma-extensions-of-relative-ringed-spaces-functorial}.
Using pushout along $c : g^{-1}\mathcal{F} \to \mathcal{G}$
we can construct an extension
$$
\xymatrix{
0 \ar[r] &
\mathcal{G} \ar[r] &
\mathcal{O}'_1 \ar[r] &
g^{-1}\mathcal{O}_X \ar[r] & 0 \\
0 \ar[r] &
g^{-1}\mathcal{F} \ar[u]^c \ar[r] &
g^{-1}\mathcal{O}_{X'} \ar[u] \ar[r] &
g^{-1}\mathcal{O}_X \ar@{=}[u] \ar[r] & 0
}
$$
Using pullback along
$g^\sharp : g^{-1}\mathcal{O}_X \to \mathcal{O}_Y$
we can construct an extension
$$
\xymatrix{
0 \ar[r] &
\mathcal{G} \ar[r] &
\mathcal{O}_{Y'} \ar[r] &
\mathcal{O}_Y \ar[r] & 0 \\
0 \ar[r] &
\mathcal{G} \ar@{=}[u] \ar[r] &
\mathcal{O}'_2 \ar[u] \ar[r] &
g^{-1}\mathcal{O}_X \ar[u] \ar[r] & 0
}
$$
A diagram chase tells us that there exists an $S$-morphism $Y' \to X'$
compatible with $g$ and $c$ if and only if $\mathcal{O}'_1$ is isomorphic
to $\mathcal{O}'_2$ as $g^{-1}f^{-1}\mathcal{O}_S$-algebra extensions
of $g^{-1}\mathcal{O}_X$ by $\mathcal{G}$. By
Lemma \ref{lemma-extensions-of-relative-ringed-spaces}
these extensions are classified by the LHS of
$$
\Ext^1_{g^{-1}\mathcal{O}_X}(
\NL_{g^{-1}\mathcal{O}_X/g^{-1}f^{-1}\mathcal{O}_S}, \mathcal{G}) =
\Ext^1_{\mathcal{O}_Y}(Lg^*\NL_{X/S}, \mathcal{G})
$$
Here the equality comes from tensor-hom adjunction and
the equalities
$$
\NL_{g^{-1}\mathcal{O}_X/g^{-1}f^{-1}\mathcal{O}_S} = g^{-1}\NL_{X/S}
\quad\text{and}\quad
Lg^*\NL_{X/S} =
g^{-1}\NL_{X/S} \otimes_{g^{-1}\mathcal{O}_X}^\mathbf{L} \mathcal{O}_Y
$$
For the first of these see
Modules, Lemma \ref{modules-lemma-pullback-NL}; the second
follows from the definition of derived pullback.
Thus, in order to see that
Lemma \ref{lemma-extensions-of-relative-ringed-spaces-functorial}
is true, it suffices to show that $\mathcal{O}'_1$ corresponds
to the image of $\xi$ and that $\mathcal{O}'_2$ correspond to
the image of $\zeta$.
The correspondence between $\xi$ and $\mathcal{O}'_1$
is immediate from the construction of the class $\xi$ in
Remark \ref{remark-extensions-of-relative-ringed-spaces}.
For the correspondence between $\zeta$ and $\mathcal{O}'_2$,
we first choose a commutative diagram
$$
\xymatrix{
\mathcal{E} \ar[d]_{\beta'} \ar[rd]^\beta \\
\mathcal{O}_{Y'} \ar[r] & \mathcal{O}_Y
}
$$
such that $g^{-1}f^{-1}\mathcal{O}_S[\mathcal{E}] \to \mathcal{O}_Y$
is surjective with kernel $\mathcal{K}$. Next choose a
commutative diagram
$$
\xymatrix{
\mathcal{E} \ar[d]_{\beta'} &
\mathcal{E}' \ar[l]^\varphi \ar[d]_{\alpha'} \ar[rd]^\alpha \\
\mathcal{O}_{Y'} &
\mathcal{O}'_2 \ar[l] \ar[r] &
g^{-1}\mathcal{O}_X
}
$$
such that $g^{-1}f^{-1}\mathcal{O}_S[\mathcal{E}'] \to g^{-1}\mathcal{O}_X$
is surjective with kernel $\mathcal{J}$. (For example just take
$\mathcal{E}' = \mathcal{E} \amalg \mathcal{O}'_2$ as a sheaf of sets.)
The map $\varphi$ induces a map of complexes $\NL(\alpha) \to \NL(\beta)$
(notation as in Modules, Section \ref{modules-section-netherlander})
and in particular
$\bar\varphi : \mathcal{J}/\mathcal{J}^2 \to \mathcal{K}/\mathcal{K}^2$.
Then $\NL(\alpha) \cong \NL_{Y/S}$ and
$\NL(\beta) \cong \NL_{g^{-1}\mathcal{O}_X/g^{-1}f^{-1}\mathcal{O}_S}$
and the map of complexes $\NL(\alpha) \to \NL(\beta)$
represents the map $Lg^*\NL_{X/S} \to \NL_{Y/S}$ used in the
statement of Lemma \ref{lemma-extensions-of-relative-ringed-spaces-functorial}
(see first part of its proof). Now $\zeta$ corresponds to the
class of the map $\mathcal{K}/\mathcal{K}^2 \to \mathcal{G}$
induced by $\beta'$, see
Remark \ref{remark-extensions-of-relative-ringed-spaces}.
Similarly, the extension $\mathcal{O}'_2$ corresponds to the map
$\mathcal{J}/\mathcal{J}^2 \to \mathcal{G}$ induced by $\alpha'$.
The commutative diagram above shows that this map is
the composition of the map $\mathcal{K}/\mathcal{K}^2 \to \mathcal{G}$
induced by $\beta'$ with the map
$\bar\varphi : \mathcal{J}/\mathcal{J}^2 \to \mathcal{K}/\mathcal{K}^2$.
This proves the compatibility we were looking for.
\end{remark}
<<<<< END Stacks text as printed, tag 0GQ2 >>>>>

<<<<< BEGIN Stacks text as printed, tag 0GPZ (defos-lemma-extensions-of-relative-ringed-spaces) >>>>>
\begin{lemma}
\label{lemma-extensions-of-relative-ringed-spaces}
Let $f : (X, \mathcal{O}_X) \to (S, \mathcal{O}_S)$ be a morphism of
ringed spaces. Let $\mathcal{G}$ be a $\mathcal{O}_X$-module.
The set of isomorphism classes of extensions of
$f^{-1}\mathcal{O}_S$-algebras
$$
0 \to \mathcal{G} \to \mathcal{O}_{X'} \to \mathcal{O}_X \to 0
$$
where $\mathcal{G}$ is an ideal of square zero\footnote{In other words,
the set of isomorphism classes of first order thickenings
$i : X \to X'$ over $S$ endowed with an isomorphism
$\mathcal{G} \to \Ker(i^\sharp)$ of $\mathcal{O}_X$-modules.} 
is canonically bijective to
$\Ext^1_{\mathcal{O}_X}(\NL_{X/S}, \mathcal{G})$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GPZ >>>>>

<<<<< BEGIN Stacks text as printed, tag 08U8 (defos-lemma-huge-diagram-ringed-spaces) >>>>>
\begin{lemma}
\label{lemma-huge-diagram-ringed-spaces}
Assume given a commutative diagram of morphisms of ringed spaces
\begin{equation}
\label{equation-huge-1}
\vcenter{
\xymatrix{
& (X_2, \mathcal{O}_{X_2}) \ar[r]_{i_2} \ar[d]_{f_2} \ar[ddl]_g &
(X'_2, \mathcal{O}_{X'_2}) \ar[d]^{f'_2} \\
& (S_2, \mathcal{O}_{S_2}) \ar[r]^{t_2} \ar[ddl]|\hole &
(S'_2, \mathcal{O}_{S'_2}) \ar[ddl] \\
(X_1, \mathcal{O}_{X_1}) \ar[r]_{i_1} \ar[d]_{f_1} &
(X'_1, \mathcal{O}_{X'_1}) \ar[d]^{f'_1} \\
(S_1, \mathcal{O}_{S_1}) \ar[r]^{t_1} &
(S'_1, \mathcal{O}_{S'_1})
}
}
\end{equation}
whose horizontal arrows are first order thickenings. Set
$\mathcal{G}_j = \Ker(i_j^\sharp)$ and assume given
a $g$-map $\nu : \mathcal{G}_1 \to \mathcal{G}_2$ of modules
giving rise to the commutative diagram
\begin{equation}
\label{equation-huge-2}
\vcenter{
\xymatrix{
& 0 \ar[r] & \mathcal{G}_2 \ar[r] &
\mathcal{O}_{X'_2} \ar[r] &
\mathcal{O}_{X_2} \ar[r] & 0 \\
& 0 \ar[r]|\hole &
\mathcal{J}_2 \ar[u]_{c_2} \ar[r] &
\mathcal{O}_{S'_2} \ar[u] \ar[r]|\hole &
\mathcal{O}_{S_2} \ar[u] \ar[r] & 0 \\
0 \ar[r] & \mathcal{G}_1 \ar[ruu] \ar[r] &
\mathcal{O}_{X'_1} \ar[r] &
\mathcal{O}_{X_1} \ar[ruu] \ar[r] & 0 \\
0 \ar[r] & \mathcal{J}_1 \ar[ruu]|\hole \ar[u]^{c_1} \ar[r] &
\mathcal{O}_{S'_1} \ar[ruu]|\hole \ar[u] \ar[r] &
\mathcal{O}_{S_1} \ar[ruu]|\hole \ar[u] \ar[r] & 0
}
}
\end{equation}
with front and back solutions to (\ref{equation-to-solve-ringed-spaces}).
\begin{enumerate}
\item There exist a canonical element in
$\Ext^1_{\mathcal{O}_{X_2}}(Lg^*\NL_{X_1/S_1}, \mathcal{G}_2)$
whose vanishing is a necessary and sufficient condition for the existence
of a morphism of ringed spaces $X'_2 \to X'_1$ fitting into
(\ref{equation-huge-1}) compatibly with $\nu$.
\item If there exists a morphism $X'_2 \to X'_1$ fitting into
(\ref{equation-huge-1}) compatibly with $\nu$ the set of all such morphisms
is a principal homogeneous space under
$$
\Hom_{\mathcal{O}_{X_1}}(\Omega_{X_1/S_1}, g_*\mathcal{G}_2) =
\Hom_{\mathcal{O}_{X_2}}(g^*\Omega_{X_1/S_1}, \mathcal{G}_2) =
\Ext^0_{\mathcal{O}_{X_2}}(Lg^*\NL_{X_1/S_1}, \mathcal{G}_2).
$$
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 08U8 >>>>>

# 4. Fuller documentation from the library

<<<<< BEGIN DerivedExtensionClassCriterion.lean, module docstring >>>>>
/-!
# The criterion on extension classes for the derived pullback, and the fibre of Stacks 0GQ3

Fix the deformation problem of **Stacks 08U7**: a first order thickening `t : (S, 𝒪_S) ⟶
(S', 𝒪_{S'})` with ideal `𝒥`, a morphism `f : (X, 𝒪_X) ⟶ (S, 𝒪_S)`, an `𝒪_X`-module `𝒢` and a
map `c : f^*𝒥 ⟶ 𝒢`.  **Stacks 0GQ1** says a square-zero extension `𝒪_{X'}` of
`f^{-1}𝒪_{S'}`-algebras admits the morphism compatible with `f` and `c` exactly when its class
agrees with the image of the class `ξ` of `𝒪_{S'}`; **Stacks 0GQ3** turns that criterion into a
bijection between the isomorphism classes of solutions and a fibre.

Both statements are about the **derived** pullback `Lf^*𝖭𝖫_{S/S'}` of **Stacks 06YJ**.  This
file states and proves the criterion in the derived group, with the image of `ξ` the map
`pullbackExtClass`, and deduces 0GQ3 from `solutionsEquivExtFibre`.

## Main definitions

* `AlgebraicGeometry.RingedSpaceThickening.SolutionInClass`: the solutions of **Stacks 08U7**
  lying in a prescribed isomorphism class of square-zero extensions of `f^{-1}𝒪_{S'}`-algebras.

## Main results

* `AlgebraicGeometry.RingedSpaceThickening.exists_compatibleLift_iff_eq_pullbackExtClass`:
  **Stacks 0GQ1** for the derived pullback — a compatible lift exists exactly when the
  constructed image of `ξ` in `Ext¹_{𝒪_X}(Lf^*𝖭𝖫_{S/S'}, 𝒢)` equals the restriction of the
  class of the extension.
* `AlgebraicGeometry.RingedSpaceThickening.isSolutionClass_iff_eq_pullbackExtClass`: the same
  criterion read on isomorphism classes of extensions.
* `AlgebraicGeometry.RingedSpaceThickening.solutionsEquivDerivedExtFibre`: **Stacks 0GQ3**, the
  canonical bijection from the isomorphism classes of solutions of **Stacks 08U7** to the fibre
  of `Ext¹_{𝒪_X}(𝖭𝖫_{X/S'}, 𝒢) ⟶ Ext¹_{𝒪_X}(Lf^*𝖭𝖫_{S/S'}, 𝒢)` over the image of `ξ`, with
  `solutionsEquivDerivedExtFibre_apply` identifying it with the map `[X'] ↦ E [𝒪_{X'}]` and
  `nonempty_derivedExtFibre_of_nonempty` saying the fibre is nonempty as soon as a solution is.

## Implementation notes

The criterion takes as hypotheses a two-term structure `P` of `Lf^*𝖭𝖫_{S/S'}` with its
identification `hP`, a bijection `e` between the compatible lifts and the factorizations of the
difference homomorphism `δ` (Steps 1 to 3 of the proof of **Stacks 08U8**), and `hcompat`, the
compatibility between the constructions in the proofs of **Stacks 0GPZ** and **Stacks 08U8**: the
difference of the two classes is the obstruction class.  The comparison
`q : Lf^*𝖭𝖫_{S/S'} ⟶ 𝖭𝖫_{X/S'}` and, for 0GQ3, the bijection `E` of **Stacks 0GPZ** are
arguments.

`SolutionInClass` is the subtype of solutions whose underlying extension lies in the given class,
so that `Nonempty (SolutionInClass …)` is `ExtensionOverBase.IsSolutionClass` by
`nonempty_solutionInClass_iff_isSolutionClass`.

## References

* [Stacks Project, Tag 0GQ1](https://stacks.math.columbia.edu/tag/0GQ1)
* [Stacks Project, Tag 0GQ3](https://stacks.math.columbia.edu/tag/0GQ3)
* [Stacks Project, Tag 08U7](https://stacks.math.columbia.edu/tag/08U7)
* [Stacks Project, Tag 08U8](https://stacks.math.columbia.edu/tag/08U8)
* [Stacks Project, Tag 0GPZ](https://stacks.math.columbia.edu/tag/0GPZ)
* [Stacks Project, Tag 06YJ](https://stacks.math.columbia.edu/tag/06YJ)
-/
<<<<< END DerivedExtensionClassCriterion.lean, module docstring >>>>>

<<<<< BEGIN ExtensionClassComparison.lean, module docstring >>>>>
/-!
# Comparing the classes of two square-zero extensions along a morphism

Let `f : (X, 𝒪_X) ⟶ (S, 𝒪_S)` and `g : (Y, 𝒪_Y) ⟶ (X, 𝒪_X)` be morphisms of ringed spaces,
`ℱ` an `𝒪_X`-module, `𝒢` an `𝒪_Y`-module and `c : ℱ → 𝒢` a `g`-map. A class
`ξ ∈ Ext¹_{𝒪_X}(𝖭𝖫_{X/S}, ℱ)` and a class `ζ ∈ Ext¹_{𝒪_Y}(𝖭𝖫_{Y/S}, 𝒢)` are compared in
`Ext¹_{𝒪_Y}(g^*𝖭𝖫_{X/S}, 𝒢)`, and an `S`-morphism `Y' ⟶ X'` compatible with `g` and `c` exists
exactly when the two images agree. The map in which `ζ` is read is precomposition with the
canonical comparison `g^*𝖭𝖫_{X/S} ⟶ 𝖭𝖫_{Y/S}`, which for the sequence of sheaves of rings
`g⁻¹f⁻¹𝒪_S ⟶ g⁻¹𝒪_X ⟶ 𝒪_Y` on `Y` is the base-change map. Here `g^*` is the degreewise pullback,
`𝖭𝖫_{Y/S}` is taken over the iterated inverse image `g⁻¹f⁻¹𝒪_S`, and the image of `ξ` is taken
directly as a class in `Ext¹_{𝒪_Y}(g^*𝖭𝖫_{X/S}, 𝒢)`.

## Main definitions

* `AlgebraicGeometry.RingedSpaceThickening.pulledNaiveCotangentComparison`: the canonical
  comparison `g^*𝖭𝖫_{X/S} ⟶ 𝖭𝖫_{Y/S}`.
* `AlgebraicGeometry.RingedSpaceThickening.pulledExtGroup` and
  `AlgebraicGeometry.RingedSpaceThickening.relativeExtGroup`: the groups
  `Ext¹_{𝒪_Y}(g^*𝖭𝖫_{X/S}, 𝒢)` and `Ext¹_{𝒪_Y}(𝖭𝖫_{Y/S}, 𝒢)`.
* `AlgebraicGeometry.RingedSpaceThickening.restrictExtClass`: the map
  `Ext¹_{𝒪_Y}(𝖭𝖫_{Y/S}, 𝒢) ⟶ Ext¹_{𝒪_Y}(g^*𝖭𝖫_{X/S}, 𝒢)`, precomposition with that
  comparison.

## Main results

* `AlgebraicGeometry.RingedSpaceThickening.exists_compatibleLift_iff_eq_restrictExtClass`: a
  compatible `S`-morphism `Y' ⟶ X'` exists if and only if `ξ = restrictExtClass g f G ζ`. It takes
  as hypotheses a bijection `e` between the compatible morphisms and the factorizations of the
  difference homomorphism `δ` through the degree `0` term, and the identity `hcompat` identifying
  `ξ - restrictExtClass g f G ζ` with the obstruction class of `δ`.

## References

* [Stacks Project, Tag 0GQ1](https://stacks.math.columbia.edu/tag/0GQ1)
* [Stacks Project, Tag 08U8](https://stacks.math.columbia.edu/tag/08U8)
* [Stacks Project, Tag 0GPZ](https://stacks.math.columbia.edu/tag/0GPZ)
* [Stacks Project, Tag 0E1Y](https://stacks.math.columbia.edu/tag/0E1Y), the base-change map.
-/
<<<<< END ExtensionClassComparison.lean, module docstring >>>>>

# 5. The two answers

<<<<< BEGIN Reader A >>>>>
0GQ1 | undecided | proof-gap | weaker | The only fault alleged is an omitted compatibility in the proof, which is not pasted, and the library's theorem assumes the substantive content as hypotheses.

**0GQ1.** Whether the omitted compatibility is a real gap or a routine "omitted" step cannot be judged without the proof. The library assumes the bijection e and hcompat, which together make the equivalence formal. It does not construct the source's first map. The DerivedExtensionClassCriterion registration concerns lifts over S′ via Lf*NL_{S/S′}, which is a different statement.
<<<<< END Reader A >>>>>

<<<<< BEGIN Reader B >>>>>
0GQ1 | undecided | proof-gap | weaker | The library assumes a compatibility whose justification cannot be assessed from the pasted statement alone.

**0GQ1.** The derived version constructs the image of \(\xi\). It still assumes `e`, identifying lifts with factorizations, and `hcompat`, identifying the difference of the specified Ext classes with the obstruction. These are substantive inputs to the formal theorem. The packet omits the printed proof and the relevant comparisons in 0GPZ and 08U8, so it cannot establish whether their use leaves a gap.
<<<<< END Reader B >>>>>
