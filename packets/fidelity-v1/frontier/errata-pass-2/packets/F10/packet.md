# Claimed errors in the Stacks Project: try to defeat each claim

A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.

Below are several tags. For each you get the Stacks statement as printed, the opening of its
section (standing assumptions usually live there), and excerpts of what the library's
documentation says: docstrings, and in places the short comment the library attaches to its
tag attribute. The excerpts are cut from longer text and may begin or end mid-sentence.

Your job is to attack the library's claim, not to agree with it. Things to try on every one:
does a definition or a standing convention of the Stacks Project already exclude the claimed
counterexample? Is the counterexample really an instance of the hypotheses? Does the printed
sentence, read as a mathematician would read it, assert what the library says it asserts? Is
the library's correction the natural one, or a weaker theorem than the source intended? Do the
mathematics yourself where you can; do not fill a gap from memory without saying so.

## Answer format

Start with one line per tag, in the order given, exactly in this form:

    TAG | VERDICT | KIND | CORRECTION | one sentence

VERDICT is about the alleged error. It is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it cannot be decided from what is pasted; say what is missing;
- `not-a-claim`: the excerpts do not actually say the source is wrong about this tag (for
  example they say no correction is needed, or the remark concerns a different tag, or the
  library's own earlier statement).

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.

CORRECTION is a separate verdict on what the library proves instead, whatever the first
verdict was. It is one of:

- `natural`: the library's statement, as far as the excerpts describe it, is the right repair
  (or is simply what the source means);
- `weaker`: it is true but gives up more than the fault requires, or more than the source
  intended;
- `wrong`: the library's statement is itself false, or does not repair the fault;
- `unclear`: the excerpts do not say enough to judge it;
- `none`: no corrected statement is involved (use this with `not-a-claim`).

After those lines, give for each tag at most 70 words of reasons: the decisive point, and what
you could not check. Where the verdict is `fails`, name the specific error in the library's
claim. Keep the whole answer under about 1,500 words. Do not forecast and do not propose
procedure.

Tags in this packet, in order: 0H1Y, 0GQ1, 0GN7, 0GRN, 0GHB, 0GKJ, 09RK, 0H1C, 0GHD, 09UV, 09CE, 0GQL, 0GKK

## Tag 0H1Y (spaces-limits-lemma-check-universally-closed-Noetherian)

<<<<< BEGIN Stacks text as printed, tag 0H1Y >>>>>
\begin{lemma}
\label{lemma-check-universally-closed-Noetherian}
Let $S$ be a scheme. Let $f : X \to Y$ be a morphism of algebraic
spaces over $S$. Assume $Y$ is locally Noetherian and $f$ is
of finite type. Then the following are equivalent
\begin{enumerate}
\item $f$ is universally closed,
\item $f$ satisfies the existence part of the valuative criterion,
\item there exists a scheme $V$ and a surjective \'etale morphism
$V \to Y$ such that
$|\mathbf{A}^n \times X \times_Y V| \to |\mathbf{A}^n \times V|$ is closed
for all $n \geq 0$,
\item for all diagrams (\ref{equation-valuative}) with $A$ a discrete
valuation ring there there exists a finite separable extension $K'/K$
of fields, a discrete valuation ring $A' \subset K'$ dominating $A$, and
a morphism $\Spec(A') \to X$ such that the following diagram commutes
$$
\xymatrix{
\Spec(K') \ar[r] \ar[d] & \Spec(K) \ar[r] & X \ar[d] \\
\Spec(A') \ar[r] \ar[rru] & \Spec(A) \ar[r] & Y
}
$$
\item for all diagrams (\ref{equation-valuative}) with $A$ a discrete
valuation ring there there exists a field extension $K'/K$,
a valuation ring $A' \subset K'$ dominating $A$, and
a morphism $\Spec(A') \to X$ such that the following diagram commutes
$$
\xymatrix{
\Spec(K') \ar[r] \ar[d] & \Spec(K) \ar[r] & X \ar[d] \\
\Spec(A') \ar[r] \ar[rru] & \Spec(A) \ar[r] & Y
}
$$
\end{enumerate}
\end{lemma}
<<<<< END Stacks text as printed, tag 0H1Y >>>>>

<<<<< BEGIN opening of the section that contains tag 0H1Y >>>>>
\section{Noetherian valuative criterion}
\label{section-Noetherian-valuative-criterion}

\noindent
We have already proved some results in Cohomology of Spaces, Section
\ref{spaces-cohomology-section-Noetherian-valuative-criterion}.
The corresponding section for schemes is
Limits, Section \ref{limits-section-Noetherian-valuative-criterion}.

\medskip\noindent
Many of the results in this section can (and perhaps should)
be proved by appealing to the following lemma, although we have not
always done so.
<<<<< END opening of the section that contains tag 0H1Y >>>>>

<<<<< BEGIN library documentation on tag 0H1Y, from NoetherianUniversallyClosedImplications.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0H1Y, corrected Let `f : X ⟶ Y` be a morphism of finite type of algebraic spaces over a scheme `S`, with `Y` locally Noetherian. Stacks 0H1Y (Lemma 70.21.4) claims that the following five conditions are equivalent: 1. `f` is universally closed; 2. `f` satisfies the existence part of the valuative criterion; 3. there are a scheme `V` and a surjective étale morphism `V ⟶ Y` such that `|𝐀ⁿ × X ×_Y V| ⟶ |𝐀ⁿ × V|` is closed for all `n ≥ 0`; 4. every valuative square for `f` over a discrete valuation ring `A` with fraction field `K` acquires a dotted arrow after a finite separable extension `K'/K` and passage to a discrete valuation ring `A' ⊆ K'` dominating `A`; 5. every valuative square for `f` over a discrete valuation ring `A` with fraction field `K` acquires a dotted arrow after a field extension `K'/K` and passage to a valuation ring `A' ⊆ K'` dominating `A`. ## The correction As stated, with no condition on `f` beyond finite type, the lemma is false: the implication (1) ⇒ (2) fails. The witness is the structure morphism `𝔸¹_ℚ/ℤ ⟶ Spec ℚ` of the quotient of the affine line by the integer translations. It is of finite type over the Noetherian scheme `Spec ℚ` and universally closed (Stacks 03IV), but the `ℚ((t))`-point `1/t` extends to no valuation ring dominating `ℚ[[t]]`, which is the failure recorded in the introduction of Stacks section 03K9; this morphism is not decent. The negation of the source statement is `AlgebraicGeometry.Space.not_forall_universallyClosed_tfae_of_isLocallyNoetherian`. The wrong step is the first sentence of the source's proof, which cites Stacks 0CM9 (Lemma 70.20.2) and Stacks 03KA (Lemma 67.42.1) for the equivalence of (1), (2) and (3). Stacks 0CM9 gives (1) ⇔ (3) for `f` quasi-compact, but Stacks 03KA only gives (2) ⇒ (1) for `f` quasi-compact; the converse (1) ⇒ (2) is Stacks 0A3X (Lemma 67.42.2) for `f` quasi-separated and Stacks 03M6 (Lemma 68.17.11) for `f` quasi-compact and decent. The rest of the source's proof is correct and uses no separation hypothesis. The corrected statement therefore has two halves: * without any further hypothesis, (2) ⇒ (4) ⇒ (5) ⇒ (1) ⇔ (3), so in particular (2) ⇒ (1); * if moreover `f` is decent (for instance quasi-separated, Stacks 03M5), all five conditions are equivalent. ## Main results * `AlgebraicGeometry.Space.universallyClosed_implications_of_isLocallyNoetherian`: the implications (2) ⇒ (4) ⇒ (5) ⇒ (1) ⇔ (3) of Stacks 0H1Y, with no decency hypothesis. * `AlgebraicGeometry.Space.universallyClosed_implications_and_tfae_of_isLocallyNoetherian`: **Stacks 0H1Y**, the full corrected statement: those implications, and the equivalence of 
<<<<< END library documentation on tag 0H1Y, from NoetherianUniversallyClosedImplications.lean, module docstring (excerpt) >>>>>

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

## Tag 0GN7 (descent-lemma-fully-faithful-associated)

<<<<< BEGIN Stacks text as printed, tag 0GN7 >>>>>
\begin{lemma}
\label{lemma-fully-faithful-associated}
Let $S$ be a scheme.
Let $\tau \in \{Zariski, \linebreak[0] \etale, \linebreak[0]
smooth, \linebreak[0] syntomic, \linebreak[0] fppf\}$.
Each of the functors $\mathcal{F} \mapsto \mathcal{F}^a$
of Definition \ref{definition-structure-sheaf}
$$
\QCoh(\mathcal{O}_S) \to \QCoh((\Sch/S)_\tau, \mathcal{O})
\quad\text{or}\quad
\QCoh(\mathcal{O}_S) \to \QCoh(S_\tau, \mathcal{O})
$$
is fully faithful.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GN7 >>>>>

<<<<< BEGIN opening of the section that contains tag 0GN7 >>>>>
\section{Quasi-coherent sheaves and topologies, I}
\label{section-quasi-coherent-sheaves}

\noindent
The results in this section say there is a natural equivalence between
the category quasi-coherent modules on a scheme $S$ and the category
of quasi-coherent modules on many of the sites associated to $S$
in the chapter on topologies.

\medskip\noindent
Let $S$ be a scheme.
Let $\mathcal{F}$ be a quasi-coherent $\mathcal{O}_S$-module.
Consider the functor
<<<<< END opening of the section that contains tag 0GN7 >>>>>

<<<<< BEGIN library documentation on tag 0GN7, from AssociatedModuleArbitraryBaseFpqc.lean, comment on the tag attribute (excerpt) >>>>>
the lemma over a base that is NOT assumed affine, on a site of schemes over S presented by a precoverage K and a functor toOver : C -> Over S. The two registrations that stood before this one are at particular sites and neither covers this presentation: Stacks.Descent.fullyFaithfulAssociatedModuleQcoh' is the small site at a topology tau (StacksFrontier/AlgebraicGeometry/Descent/AssociatedModule/SmallEtaleLocalBijectivity.lean:717) and Stacks.Descent.fullyFaithfulBaseAssociatedModuleQcoh is the big site (Sch/S)_tau (StacksFrontier/AlgebraicGeometry/Descent/AssociatedModule/BaseFullyFaithful.lean:211); the abstract presentation has neither the objScheme/objRestrict apparatus of the second nor a functor out of S.Opens as the first uses, so neither transfers. WHAT IS REMOVED relative to the affine-base case Stacks.Sites.bijective_associatedModuleMap is exactly IsAffine S, and nothing else: both sheaf conditions of bijective_associatedModuleMap_of_isPrestack are discharged here, the presheaf of morphisms by isPrestackOver_of_mem_fpqcPrecoverage and the associated presheaf by isSheaf_associatedPresheaf_of_mem_fpqcPrecoverage, the latter being the SECOND assertion of Stacks 03OJ. CARRIED: hcover, that the arrows factoring through an object with affine underlying scheme cover every object. That is a real hypothesis and not a restatement of the conclusion, but it is NOT supplied by condition (2) of Stacks 03OJ -- condition (2) yields covering only at the class Stacks.Sites.OverAffineOpen, of objects whose structure morphism has image inside an affine open, and at that class the local half of this lemma is BLOCKED: the required agreement of two Gamma(T,O)-linear maps on all of Gamma(g^+M, top) needs AlgebraicGeometry.Scheme.Modules.span_range_pullbackSection_eq_top at W = top, which needs T affine, and that file's own documentation records that both of its affineness hypotheses are needed and that the statement is false for U affine and V arbitrary. So hcover at the AFFINE class is what this form asks for, and supplying it from Stacks 03OJ's conditions is the open problem that the third assertion of that tag now rests on. The full and faithful forms of this clause are full_ and faithful_associatedModuleFunctor_of_mem_fpqcPrecoverage below
<<<<< END library documentation on tag 0GN7, from AssociatedModuleArbitraryBaseFpqc.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GN7, from AssociatedModuleArbitraryBaseFpqc.lean, declaration docstring (excerpt) >>>>>
/-- On a site of schemes over `S` whose coverings are fpqc coverings of schemes, the map `φ ↦ φᵃ` is bijective on morphisms of quasi-coherent modules on `S`, with **no affineness assumption on `S`**, as soon as the arrows factoring through an object with affine underlying scheme cover every object and the site contains an object `X₀` with invertible structure morphism receiving a morphism from every object. -/
<<<<< END library documentation on tag 0GN7, from AssociatedModuleArbitraryBaseFpqc.lean, declaration docstring (excerpt) >>>>>

## Tag 0GRN (stacks-more-morphisms-lemma-easy-kunneth)

<<<<< BEGIN Stacks text as printed, tag 0GRN >>>>>
\begin{lemma}
\label{lemma-easy-kunneth}
Let $a : \mathcal{Y} \to \mathcal{X}$ and $b : \mathcal{Z} \to \mathcal{X}$
be representable by schemes, quasi-compact, quasi-separated, and flat.
Then $a_{\QCoh, *}\mathcal{O}_\mathcal{Y}
\otimes_{\mathcal{O}_\mathcal{X}}
b_{\QCoh, *}\mathcal{O}_\mathcal{Z} =
f_{\QCoh, *}\mathcal{O}_{\mathcal{Y} \times_\mathcal{X} \mathcal{Z}}$
where $f : \mathcal{Y} \times_\mathcal{X} \mathcal{Z} \to \mathcal{X}$
is the obvious morphism.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GRN >>>>>

<<<<< BEGIN opening of the section that contains tag 0GRN >>>>>
\section{Tensor functors}
\label{section-tensor-functors}

\noindent
Let $f : \mathcal{Y} \to \mathcal{X}$ be a morphism of Noetherian
algebraic stacks. The pullback functor
$$
f^* :
\textit{Coh}(\mathcal{O}_\mathcal{X})
\longrightarrow
\textit{Coh}(\mathcal{O}_\mathcal{Y})
$$
is a right exact tensor functor: it is additive, right exact,
and commutes with tensor products of coherent modules. We can
ask to what extent any right exact tensor functor
$F : \textit{Coh}(\mathcal{O}_\mathcal{X}) \to
\textit{Coh}(\mathcal{O}_\mathcal{Y})$ comes from a
morphism $f : \mathcal{Y} \to \mathcal{X}$.
The reader may consult
\cite{Hall-Rydh-coherent} for a very general result
of this nature.
The aim of this section is to give a short proof of
Theorem \ref{theorem-main} as an introduction to these ideas.

\medskip\noindent
We begin with some lemmas.
<<<<< END opening of the section that contains tag 0GRN >>>>>

<<<<< BEGIN library documentation on tag 0GRN, from TensorPushforwardAffineLeg.lean, comment on the tag attribute (excerpt) >>>>>
corrected (one leg affine): for a : 𝒴 ⟶ 𝒳 affine, quasi-compact, quasi-separated and flat and b : 𝒵 ⟶ 𝒳 representable, quasi-compact and quasi-separated, the canonical map a_{QCoh,*}O_𝒴 ⊗ b_{QCoh,*}O_𝒵 ⟶ f_{QCoh,*}O_{𝒴 ×_𝒳 𝒵} is an isomorphism. Added relative to the source: a affine (as printed the tag is false, not_forall_nonempty_tensorPushforwardUnits_iso: two disjoint punctured planes, where H¹(V,O) ≠ 0 and Γ(V,O) is not flat over the base, so H⁰ of the derived tensor product is not the tensor product). Affineness makes a_*O be Γ(V,O) with V affine and flat over the base, so the last step is flat base change of H⁰. Dropped: flatness of b (not needed)
<<<<< END library documentation on tag 0GRN, from TensorPushforwardAffineLeg.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GRN, from TensorPushforwardStackCounterexample.lean, comment on the tag attribute (excerpt) >>>>>
as printed it is false: a counterexample at X = Spec A, A = k[x,y,z,w]/(xz,xw,yz,yw), with a, b the open immersions of the two punctured planes D(z) ∪ D(w) and D(x) ∪ D(y); the 2-fibre product is empty so f_{QCoh,*}O = 0, while a_{QCoh,*}O ⊗ b_{QCoh,*}O ≠ 0 since Γ(V,O) ⊗_A Γ(W,O) = k (H¹(V,O) ≠ 0 and Γ(V,O) is not A-flat)
<<<<< END library documentation on tag 0GRN, from TensorPushforwardStackCounterexample.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GRN, from TensorPushforwardAffineLeg.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0GRN, corrected: one leg affine.** Let `a : 𝒴 ⟶ 𝒳` be an affine (Stacks 0CHQ), quasi-compact, quasi-separated and flat 1-morphism of algebraic stacks and `b : 𝒵 ⟶ 𝒳` one which is representable (by schemes), quasi-compact and quasi-separated. For the projection `f = pr₁ ≫ a : 𝒴 ×_𝒳 𝒵 ⟶ 𝒳` of the canonical 2-fibre product, the canonical map `μ : a_{QCoh,*}𝒪_𝒴 ⊗_{𝒪_𝒳} b_{QCoh,*}𝒪_𝒵 ⟶ f_{QCoh,*}𝒪_{𝒴 ×_𝒳 𝒵}` (`AlgebraicGeometry.Stack.AlgebraicStacks.tensorPushforwardMap`, `s ⊗ t ↦ pr₁^*s · pr₂^*t`) is an isomorphism in `QCoh(𝒪_𝒳)`; here `g_{QCoh,*} = quasicoherentDirectImage g`, `⊗` is the tensor product sheaf of Stacks 0GQM and `𝒪 = 𝟙_`. Relative to the source: `a` is in addition affine. Without it the statement is false (`AlgebraicGeometry.Stack.AlgebraicStacks.not_forall_nonempty_tensorPushforwardUnits_iso`: for the two disjoint punctured planes `V`, `W` of `Spec k[x,y,z,w]/(xz,xw,yz,yw)` the right hand side is `0` and the left hand side has global sections `Γ(V, 𝒪) ⊗ Γ(W, 𝒪) = k`); the source's proof breaks at reading off `H⁰` of the derived tensor product, which needs `H¹(V, 𝒪) = 0` and flatness of `Γ(V, 𝒪)` over the base. With `a` affine, `a_*𝒪` is computed by `Γ(V, 𝒪)` with `V` affine and flat over the base, and the last step is flat base change of `H⁰`. Flatness of `b`, and representability of `a` beyond what affineness gives, are not needed and are dropped. -/
<<<<< END library documentation on tag 0GRN, from TensorPushforwardAffineLeg.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GRN, from TensorPushforwardStackCounterexample.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0GRN fails as printed: the counterexample on algebraic stacks **Stacks 0GRN** asserts that for 1-morphisms `a : 𝒴 ⟶ 𝒳`, `b : 𝒵 ⟶ 𝒳` of algebraic stacks which are representable by schemes, quasi-compact, quasi-separated and flat, `a_{QCoh,*}𝒪_𝒴 ⊗_{𝒪_𝒳} b_{QCoh,*}𝒪_𝒵 = f_{QCoh,*}𝒪_{𝒴 ×_𝒳 𝒵}` for the projection `f` of the 2-fibre product. This file proves that this is false, with `QCoh(𝒪_𝒳)` the quasi-coherent modules `AlgebraicGeometry.Stack.AlgebraicStacks.quasicoherentModules` with the monoidal structure of **Stacks 0GQM** (`AlgebraicGeometry.Stack.AlgebraicStacks.fppfModulesMonoidal` restricted to the full subcategory) and `f_{QCoh,*}` the quasi-coherent direct image `AlgebraicGeometry.Stack.AlgebraicStacks.quasicoherentDirectImage` of **Stacks 077A**. The counterexample is the scheme-level one of `AlgebraicGeometry.TensorPushforwardPlanes`, read on the algebraic stacks of schemes: `X = Spec A`, `A = k[x, y, z, w] / (xz, xw, yz, yw)` (two planes meeting at the origin), over itself, and `a`, `b` the open immersions of the punctured planes `V = D(z) ∪ D(w)` and `W = D(x) ∪ D(y)`. * **The right hand side is zero.** For any 2-commutative square over `(a, b)`, an object of the apex lies over a scheme `T` with maps to `V` and to `W` agreeing in `X` up to an automorphism of `T`; as `V ∩ W = ∅`, `T` is empty, so every module on the apex is zero and so is its direct image (`AlgebraicGeometry.Stack.AlgebraicStacks.TensorPushforwardPlanes.isEmpty_of_twoCommSq`, `AlgebraicGeometry.Stack.AlgebraicStacks.isZero_pushforwardUnit_of_isEmpty`). * **The left hand side is not.** The sections over `id_X` of `a_{QCoh,*}𝒪_V = Q(a_*𝒪_V)` are those of `a_*𝒪_V` (`id_X` is a flat object; **Stacks 0GQQ**), wh
<<<<< END library documentation on tag 0GRN, from TensorPushforwardStackCounterexample.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GRN, from TensorPushforwardStackCounterexample.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0GRN, as printed, is false.** It is not true that for all 1-morphisms `a : 𝒴 ⟶ 𝒳`, `b : 𝒵 ⟶ 𝒳` of algebraic stacks which are representable (by schemes), quasi-compact, quasi-separated and flat, `a_{QCoh,*}𝒪_𝒴 ⊗_{𝒪_𝒳} b_{QCoh,*}𝒪_𝒵 ≅ f_{QCoh,*}𝒪_{𝒴 ×_𝒳 𝒵}` for the projection `f : 𝒴 ×_𝒳 𝒵 ⟶ 𝒳` of the 2-fibre product; not even an abstract isomorphism exists in general. The counterexample: `X = Spec A`, `A = k[x, y, z, w] / (xz, xw, yz, yw)` the union of two planes meeting at the origin, viewed as an algebraic stack over itself, and `a`, `b` the open immersions of the punctured planes `V = D(z) ∪ D(w)` and `W = D(x) ∪ D(y)`. They are disjoint, so the right hand side is `0`, while on global sections the left hand side is `Γ(V, 𝒪) ⊗_A Γ(W, 𝒪) = k[z, w] ⊗_A k[x, y] = k`. Here `quasicoherentDirectImage` is `f_{QCoh,*}` of Stacks 077A, `⊗` the tensor product of `QCoh(𝒪_𝒳)` of Stacks 0GQM (the local instance `fppfModulesMonoidal`, the tensor product sheaf) and `𝟙_` the structure sheaf. The source's proof breaks at its last step: the Künneth formula (**Lemma 0FLQ**) computes `Rf_*𝒪 = Ra_*𝒪 ⊗^𝐋 Rb_*𝒪`, and reading off `H⁰` of the right hand side as `a_*𝒪 ⊗ b_*𝒪` needs `H¹(V, 𝒪) = 0` or flatness; here `H¹(V, 𝒪) ≠ 0` (a punctured plane) and `Γ(V, 𝒪) = A / (x, y)` is not flat over `A`. The same failure occurs with `a = b` the open immersion `D(x) ∪ D(z) → Spec k[x, y, z, w] / (xy - zw)` (`AlgebraicGeometry.TensorPushforwardCounterexample.not_injective_lmul'_coneSections`). The statement holds when one leg is affine (`AlgebraicGeometry.Stack.AlgebraicStacks.isIso_tensorPushforwardMap`). -/
<<<<< END library documentation on tag 0GRN, from TensorPushforwardStackCounterexample.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GRN, from TensorPushforwardAffineLeg.lean, module docstring (excerpt) >>>>>
/-! # Stacks 0GRN, corrected: one leg affine Let `a : 𝒴 ⟶ 𝒳` and `b : 𝒵 ⟶ 𝒳` be 1-morphisms of algebraic stacks over `S`, let `𝒫 = 𝒴 ×_𝒳 𝒵` be the canonical 2-fibre product (`AlgebraicGeometry.Stack.twoFibreProductSquareAlgebraicStacks`) and `f = pr₁ ≫ a : 𝒫 ⟶ 𝒳`. **Stacks 0GRN** asserts `a_{QCoh,*}𝒪_𝒴 ⊗_{𝒪_𝒳} b_{QCoh,*}𝒪_𝒵 = f_{QCoh,*}𝒪_𝒫` when `a` and `b` are representable, quasi-compact, quasi-separated and flat. As printed this is false (`AlgebraicGeometry.Stack.AlgebraicStacks.not_forall_nonempty_tensorPushforwardUnits_iso`: two disjoint punctured planes). This file proves the corrected statement in which **`a` is affine**: for `a` affine (Stacks 0CHQ), quasi-compact, quasi-separated and flat and `b` representable, quasi-compact and quasi-separated, the canonical map `μ : a_{QCoh,*}𝒪_𝒴 ⊗ b_{QCoh,*}𝒪_𝒵 ⟶ f_{QCoh,*}𝒪_𝒫`, `s ⊗ t ↦ pr₁^*s · pr₂^*t`, is an isomorphism. Here `QCoh(𝒪_𝒳)` is `AlgebraicGeometry.Stack.AlgebraicStacks.quasicoherentModules` with the monoidal structure `fppfModulesMonoidal` of Stacks 0GQM (the tensor product sheaf), `𝟙_` is the structure sheaf, and `g_{QCoh,*}` is `AlgebraicGeometry.Stack.AlgebraicStacks.quasicoherentDirectImage` (Stacks 077A, `Q ∘ g_* ∘ i`). Flatness of `b` is not needed. ## Main results * `AlgebraicGeometry.Stack.AlgebraicStacks.tensorPushforwardMap`: the canonical map `μ`. * `AlgebraicGeometry.Stack.AlgebraicStacks.isIso_tensorPushforwardMap`: **Stacks 0GRN, corrected (one leg affine)**. * `AlgebraicGeometry.Stack.AlgebraicStacks.nonempty_iso_tensorPushforward`: the asserted isomorphism. ## The proof A map of quasi-coherent modules is an isomorphism as soon as it is bijective on sections over flat objects lying over affine schemes (`isIso_of_flatObject_of_isAffine`). Over such an `x`, over `U`, the coherator does not change the sections of the three direct images (Stacks 0GQQ), and the sections of the tensor product are the tensor product of the sections. Let `(y₀, α)` be the terminal arrow of `a` at `x`, lying over an affine `V` flat over `U` (`exists_isTerminal_of_isAffineHom_of_isFlat`), and `(z₁, β)` the terminal arrow of `b` at `a y₀
<<<<< END library documentation on tag 0GRN, from TensorPushforwardAffineLeg.lean, module docstring (excerpt) >>>>>

## Tag 0GHB (artin-lemma-solution)

<<<<< BEGIN Stacks text as printed, tag 0GHB >>>>>
\begin{lemma}
\label{lemma-solution}
In Situation \ref{situation-contractions} if there exists a solution
$(f : X' \to X, T, a)$ then there is a functorial bijection
$F(V) = \Mor_S(V, X)$ on the category of
locally Noetherian schemes $V$ over $S$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GHB >>>>>

<<<<< BEGIN opening of the section that contains tag 0GHB >>>>>
\section{Artin's theorem on contractions}
\label{section-contractions}

\noindent
In this section we will freely use the language of formal algebraic spaces,
see Formal Spaces, Section \ref{formal-spaces-section-introduction}.
Artin's theorem on contractions is one of the two main theorems of
Artin's paper \cite{ArtinII}; the first one is his theorem on dilatations
which we stated and proved in Algebraization of Formal Spaces,
Section \ref{restricted-section-dilatations}.
<<<<< END opening of the section that contains tag 0GHB >>>>>

<<<<< BEGIN library documentation on tag 0GHB, from ContractionRepresents.lean, comment on the tag attribute (excerpt) >>>>>
corrected: the solution is assumed to satisfy |U| = |X| ∖ T (the open subspace U of condition (2) is the complement of T), as the source's proof uses (u' : V ∖ Z → U' = U is the restriction of x to V ∖ Z = x⁻¹(X ∖ T)); for the literal notion of solution of Situation 0GH8 the printed statement is false, see AlgebraicGeometry.Artin.ContractionSituation.not_forall_nonempty_iso_of_solution
<<<<< END library documentation on tag 0GHB, from ContractionRepresents.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GHB, from ContractionRepresentsErratum.lean, comment on the tag attribute (excerpt) >>>>>
erratum: as printed the lemma is false for the literal notion of solution of Situation 0GH8 (part 2, over any nonempty S); it holds for the solutions whose open subspace U is the complement X ∖ T, the reading of condition (2) the source's proof uses (part 1)
<<<<< END library documentation on tag 0GHB, from ContractionRepresentsErratum.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GHB, from ContractionRepresentsErratum.lean, declaration docstring (excerpt) >>>>>
/-! # Stacks 0GHB: the statement decided In the situation of Stacks 0GH8 (`AlgebraicGeometry.Artin.ContractionSituation`), **Stacks 0GHB** reads > if there exists a solution `(f : X' → X, T, a)` then there is a functorial bijection > `F(V) = Mor_S(V, X)` on the category of locally Noetherian schemes `V` over `S`, where `F` is Artin's functor of Stacks 0GHA (`AlgebraicGeometry.Artin.contractionFunctor`) and a solution is defined in the prose after Situation 0GH8: a proper `f`, a closed `T ⊆ |X|` and an isomorphism `a : X_{/T} → W` with (1) `T' = |f|⁻¹T`, (2) `f` maps `U'` isomorphically to an open subspace `U` of `X`, (3) `g = a ∘ f_{/T}` (`AlgebraicGeometry.Artin.ContractionSituation.Solution`, which follows that definition literally). As printed the lemma is false, the current online version of the tag (with no comments or corrections) included. Condition (2) only asks for *some* open subspace `U ⊆ X`, and nothing then ties the part of `X` outside `U ∪ T` to the data `(X', T', W, g)` that `F` sees. Over any nonempty locally Noetherian `S` take `X' = ∅`, `T' = ∅`, `W = X'_{/T'} = ∅`, `g = id`. Then `F(V)` is empty for every nonempty `V` (`u' : V ∖ Z → U' = ∅` forces `Z = V`, and then `x̂ : V_{/V} → W = ∅` is impossible), while `X = S`, `f : ∅ → S`, `T = ∅`, `U = ∅`, `a = f_{/T}⁻¹` is a solution with `Mor_S(S, S) ≠ ∅`. The formal proof is `AlgebraicGeometry.Artin.ContractionSituation.not_forall_nonempty_iso_of_solution`. What the source intends is visible in its proof, which takes `u' : V ∖ Z → U' = U` to be the restriction of `x : V → X` to `V ∖ Z = x⁻¹(|X| ∖ T)`: the open subspace `U` of condition (2) is the open subspace of `X` with `|U| = |X| ∖ T`, just as `U'` is the open subspace of `X'` with `|U'| = |X'| ∖ T'` in Situation 0GH8 (and the solution built in Stacks 0GHC has this property). For those solutions the lemma holds, by the source's proof (`AlgebraicGeometry.Artin.ContractionSituation.Solution.contractionFunctorIso`). This file records both halves in one statement, in the namespace `AlgebraicGeometry.Artin.ContractionSituation`: ## Main results * `nonempty_iso_morOnLocallyNoetherian_of_solution_and_not_forall`: **Stacks 0GHB**, corrected; the functorial bijection for the solutions with `|U| = |X| ∖ T`, and the failure of the printed statement for the literal notion of solution. ## References * [Stacks Project, Tag 0GH8](https://stacks.math.columbia.edu/tag/0GH8) * [Stacks Project, Tag 0GHA](h
<<<<< END library documentation on tag 0GHB, from ContractionRepresentsErratum.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GHB, from ContractionRepresents.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0GHB, corrected.** In the situation of Stacks 0GH8, a solution `(f : X' ⟶ X, T, a)` whose open subspace `U` is the complement of `T`, `|U| = |X| ∖ T`, gives a functorial bijection `F(V) = Mor_S(V, X)` on the category of locally Noetherian schemes `V` over `S`, where `F` is Artin's functor of Stacks 0GHA: `x : V ⟶ X` corresponds to `(x⁻¹T, x|_{V ∖ Z}, a ∘ x_{/Z})`. The source states this for every solution, but its notion of solution (the prose after Situation 0GH8, `AlgebraicGeometry.Artin.ContractionSituation.Solution`) does not ask `|U| = |X| ∖ T`, and without that the statement is false: `AlgebraicGeometry.Artin.ContractionSituation.not_forall_nonempty_iso_of_solution`. The source's proof uses `u' : V ∖ Z ⟶ U' = U` as the restriction of `x` to `V ∖ Z = x⁻¹(|X| ∖ T)`, which is the condition added here. -/
<<<<< END library documentation on tag 0GHB, from ContractionRepresents.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GHB, from ContractionRepresentsErratum.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0GHB, corrected.** In the situation of Stacks 0GH8, over a locally Noetherian scheme `S`: 1. for every solution `(f : X' → X, T, a)` whose open subspace `U` of condition (2) is the open subspace of `X` with `|U| = |X| ∖ T` — the solutions the source's proof works with, since it takes `u' : V ∖ Z → U' = U` to be the restriction of `x` to `V ∖ Z = x⁻¹(|X| ∖ T)` — there is a functorial bijection `F(V) = Mor_S(V, X)` on the category of locally Noetherian schemes `V` over `S`, where `F` is Artin's functor of Stacks 0GHA; and 2. for the literal notion of solution of the prose after Situation 0GH8, which lets `U` be any open subspace of `X` onto which `f` maps `U'` isomorphically, the statement as printed fails as soon as `S` is nonempty: the situation `(X' = ∅, T' = ∅, W = ∅, g = id)` has the solution `X = S` (with `U = ∅ ≠ S = X ∖ T`), and `F(S) = ∅ ≠ Mor_S(S, S)`. The bijection of (1) is `x ↦ (x⁻¹T, x|_{V ∖ Z}, a ∘ x_{/Z})` (`AlgebraicGeometry.Artin.ContractionSituation.Solution.contractionFunctorIso`); its inverse comes from the existence half of Stacks 0GI3 and its injectivity from the uniqueness of Stacks 0GI1. -/
<<<<< END library documentation on tag 0GHB, from ContractionRepresentsErratum.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GHB, from ContractionRepresents.lean, module docstring (excerpt) >>>>>
/-! # A solution of Artin's contraction problem represents Artin's functor In the situation of Stacks 0GH8, recorded by `AlgebraicGeometry.Artin.ContractionSituation`, **Stacks 0GHB** says that a solution `(f : X' ⟶ X, T, a)` gives a functorial bijection `F(V) = Mor_S(V, X)` on locally Noetherian schemes `V` over `S`, where `F` is Artin's functor of Stacks 0GHA (`AlgebraicGeometry.Artin.contractionFunctor`). As printed this is false for the notion of solution of the prose after Situation 0GH8, whose condition (2) only asks for *some* open subspace `U ⊆ X` onto which `f` maps `U'` isomorphically: see `StacksFrontier.AlgebraicGeometry.Artin.ContractionRepresentsCounterexample`. The source's proof uses `u' : V ∖ Z → U' = U` as the restriction of `x` to `V ∖ Z = x⁻¹(|X| ∖ T)`, that is, it reads `U` as the open subspace with `|U| = |X| ∖ T`. This file proves the lemma with that condition added, following the source's proof. * A morphism `x : V ⟶ X` gives the triple `(Z, u', x̂)` with `Z = x⁻¹T`, `u'` the restriction of `x` to `V ∖ Z ⟶ X ∖ T = U ≅ U'`, and `x̂ = a ∘ x_{/Z}` (`AlgebraicGeometry.Artin.ContractionSituation.Solution.tripleOfHom`). The compatibility is witnessed by `V' = V ×_{x, X} X'` with `x' = pr₂` (`AlgebraicGeometry.Artin.ContractionSituation.Solution.witness`). * The construction is natural in `V` (`AlgebraicGeometry.Artin.ContractionSituation.Solution.tripleOfHom_comp`) and injective for locally Noetherian `V`, by the uniqueness statement of Stacks 0GI1 (`AlgebraicGeometry.Artin.ContractionSituation.Solution.tripleOfHom_injective`). * Conversely a triple `(Z, u', x̂)` with witness `V' ⟶ V`, `x̂'`, `x'` gives the pair `(f ∘ x', a⁻¹ ∘ x̂)` of a morphism `V' ⟶ X` and a morphism `V_{/Z} ⟶ X` compatible over `V'_{/Z}` (`AlgebraicGeometry.Artin.ContractionSituation.Solution.completionMap_comp_formalOfTriple`), and a morphism `x : V ⟶ X` inducing that pair has `(Z, u', x̂)` as its triple (`Artin.ContractionSituation.Solution.tripleOfHom_eq_of_morToModificationCompletion_eq`). The existence of `x` is the existence half of Stacks 0GI3 (`AlgebraicGeometry.Space.exists_morT
<<<<< END library documentation on tag 0GHB, from ContractionRepresents.lean, module docstring (excerpt) >>>>>

## Tag 0GKJ (more-etale-example-trace-for-quasi-finite-over-normal)

<<<<< BEGIN Stacks text as printed, tag 0GKJ >>>>>
\begin{example}[Trace for quasi-finite over normal]
\label{example-trace-for-quasi-finite-over-normal}
Let $Y$ be a geometrically unibranch and locally Noetherian scheme,
for example $Y$ could be a normal variety. Let $f : X \to Y$ be a locally
quasi-finite morphism of schemes. Then there exists a
positive weighting $w : X \to \mathbf{Z}$ for $f$
which is roughly defined by sending $x$ to the
``generic separable degree''
of $\mathcal{O}_{X, x}^{sh}$ over $\mathcal{O}_{Y, f(x)}^{sh}$.
See More on Morphisms, Lemma
\ref{more-morphisms-lemma-weighting-quasi-finite-Noetherian}.
Thus by Lemmas \ref{lemma-trace-map-exists} and
\ref{lemma-properties-trace-map} for $f$ and $w$ we obtain trace maps
$$
\text{Tr}_{f, w, K} : f_!f^{-1}K \longrightarrow K
$$
functorial for $K$ in $D(Y_\etale, \Lambda)$ and compatible
with arbitrary base change. However, in this case, given a base change
$f' : X' \to Y'$ of $f$ the restriction of $w$ to $X'$ in general
does not have a ``natural'' interpretation in terms of the
morphism $f'$.
\end{example}
<<<<< END Stacks text as printed, tag 0GKJ >>>>>

<<<<< BEGIN opening of the section that contains tag 0GKJ >>>>>
\section{Weightings and trace maps for locally quasi-finite morphisms}
\label{section-weightings}

\noindent
A reference for this section is
\cite[Exposee XVII, Proposition 6.2.5]{SGA4}.

\medskip\noindent
Let $f : X \to Y$ be a locally quasi-finite morphism of schemes.
Let $w : X \to \mathbf{Z}$ be a weighting of $f$, see
More on Morphisms, Definition \ref{more-morphisms-definition-weighting}.
Let $\mathcal{F}$ be an abelian sheaf on $Y_\etale$.
In this section we will show that there exists map
$$
\text{Tr}_{f, w, \mathcal{F}} :
f_!f^{-1}\mathcal{F}
\longrightarrow
\mathcal{F}
$$
of abelian sheaves on $Y_\etale$ characterized by the following property:
on stalks at a geometric point $\overline{y}$ of $Y$ we obtain the map
$$
\bigoplus\nolimits_{f(\overline{x}) = \overline{y}} w(\overline{x}) :
(f_!f^{-1}\mathcal{F})_{\overline{y}} =
\bigoplus\nolimits_{f(\overline{x}) = \overline{y}}
\mathcal{F}_{\overline{y}}
\longrightarrow
\mathcal{F}_{\overline{y}}
$$
Here as indicated the arrow is given by multiplication by the integer
$w(\overline{x})$ on the summand corresponding to $\overline{x}$.
The equality on the left of the arrow follows from
Lemma \ref{lemma-lqf-f-shriek-stalk} combined with
\'Etale Cohomology, Lemma \ref{etale-cohomology-lemma-stalk-pullback}.

\medskip\noindent
If the morphism $f : X \to Y$ is flat, locally quasi-finite, and locally of
finite presentation, then there exists a canonical weighting
and we obtain a canonical trace map whose formation is
compatible with base change, see
Example \ref{example-trace-for-flat-quasi-finite}.
If $Y$ is a locally Noetherian unibranch scheme and $f : X \to Y$
is locally quasi-finite, then we can also define a (natural)
weighting for $f$ and we have trace maps in this case as well, see
Example \ref{example-trace-for-quasi-finite-over-normal}.
<<<<< END opening of the section that contains tag 0GKJ >>>>>

<<<<< BEGIN library documentation on tag 0GKJ, from WeightedTraceQuasiFiniteUnibranchDerived.lean, comment on the tag attribute (excerpt) >>>>>
the full example: a locally quasi-finite f (LocallyOfFiniteType together with Mathlib's LocallyQuasiFinite) onto a geometrically unibranch locally Noetherian Y carries a weighting w, the generic separable degree of the strict henselizations (0F3E), and for this w the trace maps of 0GKG exist and are unique on abelian sheaves, are functorial and compatible with arbitrary base change (0GKH (1), (2)), and for every ring Λ the constructed trace `AlgebraicGeometry.SmallEtale.derivedWeightedTraceMod` : f_!f^{-1}K ⟶ K on D(Y_étale, Λ) (any model of the derived categories) is functorial in K, restricts to the sheaf-level trace `AlgebraicGeometry.SmallEtale.weightedTraceMod`, and is compatible with arbitrary base change through the constructed comparisons `fShriekBaseChangeMod` and `inverseImageSquareMod`, w ∘ p being a weighting of every base change f'. Nothing is quantified over beyond Λ, K, the square and the derived-category model. The source's word *positive* is false as written: 0F3E gives Z_{≥0}, and `AlgebraicGeometry.exists_locallyQuasiFinite_isNormal_not_exists_positive_weighting` is a counterexample (the closed point (2) of Spec ℤ), so w is stated nonnegative; 0GKG and 0GKH need no sign. Coefficients: ModuleSheaf.{u, u+1, u} with Λ : Type u, where 0F5J is available.
<<<<< END library documentation on tag 0GKJ, from WeightedTraceQuasiFiniteUnibranchDerived.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GKJ, from WeightedTraceQuasiFiniteUnibranchDerived.lean, declaration docstring (excerpt) >>>>>
/-- **The trace for a locally quasi-finite morphism over a geometrically unibranch base.** Let `f : X ⟶ Y` be a locally quasi-finite morphism (locally of finite type with quasi-finite fibres) of a big étale site, with `Y` geometrically unibranch and locally Noetherian. Then there is a weighting `w : X → ℤ` of `f` such that: * `w` is nonnegative and its value at `x` is the generic separable degree of the strict henselization of the local ring at `x` over that of the local ring at `f x` (Stacks 0F3E); * **Stacks 0GKG for `(f, w)`:** every abelian sheaf `F` on `Y_étale` has exactly one trace map `Tr_{f, w, F} : f_! f^{-1}F ⟶ F` with the prescribed behaviour on geometric stalks; * **Stacks 0GKH (1), (2):** these trace maps are functorial in `F` and compatible with arbitrary base change, the restriction `w ∘ p` along a base change being a weighting of `f'`; * **the trace on `D(Y_étale, Λ)`:** for every ring `Λ` and every cartesian square `X' --p--> X`, `f' : X' ⟶ Y'`, `g : Y' ⟶ Y`, the trace map `Tr_{f, w, M} = weightedTraceMod` on sheaves of `Λ`-modules has the stalk behaviour of 0GKG and is the only morphism with it, and the derived trace `Tr_{f, w} = derivedWeightedTraceMod : f_! f^{-1} ⟶ id` of `D(Y_étale, Λ)` is functorial in `K`, restricts to the sheaf-level trace, and is compatible with the base change: the comparisons `g^{-1}f_! ≅ f'_!p^{-1}` (Stacks 0F5J) and `p^{-1}f^{-1} ≅ f'^{-1}g^{-1}` at `Λ`-coefficients carry the derived trace of `(f, w)`, whiskered by the derived `g^{-1}`, to the derived trace of `(f', w ∘ p)`. All the `Λ`-linear functors, comparison isomorphisms and trace maps are the constructed ones of `StacksFrontier.AlgebraicGeometry.EtaleCohomology.WeightedTrace.WeightedTraceDerivedConstruction`; the derived categories are arbitrary models. -/
<<<<< END library documentation on tag 0GKJ, from WeightedTraceQuasiFiniteUnibranchDerived.lean, declaration docstring (excerpt) >>>>>

## Tag 09RK (more-morphisms-lemma-factor-regular-immersion)

<<<<< BEGIN Stacks text as printed, tag 09RK >>>>>
\begin{lemma}
\label{lemma-factor-regular-immersion}
Let $i : Z \to Y$ and $j : Y \to X$ be immersions of schemes.
Assume
\begin{enumerate}
\item $X$ is locally Noetherian,
\item $j \circ i$ is a regular immersion, and
\item $i$ is perfect.
\end{enumerate}
Then $i$ and $j$ are regular immersions.
\end{lemma}
<<<<< END Stacks text as printed, tag 09RK >>>>>

<<<<< BEGIN opening of the section that contains tag 09RK >>>>>
\section{Perfect morphisms}
\label{section-perfect}

\noindent
In order to understand the material in this
section you have to understand the material of the section
on pseudo-coherent morphisms just a little bit.
For now the only thing you need to know is that a ring map
$A \to B$ is perfect if and only if it is pseudo-coherent
and $B$ has finite tor dimension as an $A$-module.
<<<<< END opening of the section that contains tag 09RK >>>>>

<<<<< BEGIN library documentation on tag 09RK, from PerfectFactor.lean, comment on the tag attribute (excerpt) >>>>>
corrected statement (erratum): j is a regular immersion on an open neighbourhood of i(Z); the source's claim that j itself is a regular immersion is false
<<<<< END library documentation on tag 09RK, from PerfectFactor.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RK, from OuterFactorNotRegularImmersion.lean, comment on the tag attribute (excerpt) >>>>>
erratum: the claim that j is a regular immersion is false as written; counterexample with Z = Spec k, Y = Spec k ⊔ Spec k, X = Spec k ⊔ Spec k[ε]/(ε²); the corrected statement is exists_opens_isRegularImmersion_comp_of_perfect
<<<<< END library documentation on tag 09RK, from OuterFactorNotRegularImmersion.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RK, from PerfectFactor.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks tag 09RK for the outer factor, corrected statement (a Stacks erratum).** Under the same hypotheses there is an open `V ⊆ Y` containing the image of `i` such that the immersion `V.ι ≫ j` of that open subscheme into `X` is regular. The source concludes instead that `j` itself is a regular immersion, and that is false. Over a field `k`, take `Z = Spec k`, `Y = Spec k ⊔ Spec k`, `X = Spec k ⊔ Spec k[ε]/(ε²)`, let `i` be the inclusion of the first component of `Y`, and let `j` be the identity on the first component and the reduced point `Spec k ↪ Spec k[ε]/(ε²)` on the second. All three hypotheses hold: `X` is the spectrum of the Noetherian ring `k × k[ε]/(ε²)`, and `i` and `i ≫ j` are inclusions of a component, hence open immersions, hence regular immersions, so `i` is perfect. Yet `j` is not a regular immersion: on the second component its ideal is `(ε) ⊆ k[ε]/(ε²)`, and no weakly regular sequence generates it, since every element of `(ε)` kills `ε ≠ 0`. This is `Stacks.Examples.not_forall_isRegularImmersion_of_perfect_of_isRegularImmersion_comp`. The hypotheses control `j` at the points of `i(Z)` and nowhere else — in the example `i(Z)` is the first component, where `j` is an isomorphism — and the neighbourhood statement below is exactly what the source's own local-ring argument supplies. See also the implementation notes of this file. -/
<<<<< END library documentation on tag 09RK, from PerfectFactor.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RK, from PerfectFactor.lean, declaration docstring (excerpt) >>>>>
th `J` generated by a regular sequence because `i ≫ j` is regular. Perfectness of `i` says that `A ⧸ J = O_{Z, z}` has finite projective dimension over `A ⧸ I = O_{Y, i z}`, which is the hypothesis of Stacks tag 09PV; that tag makes the map of cotangent spaces `I/𝔪I ⟶ J/𝔪J` injective, and Stacks tag 09PW then generates both `I` and `J/I` by regular sequences. Since `X` is locally Noetherian the resulting conditions on local rings are equivalent to regularity of the ideal sheaves, by Stacks tag 063I, so `i` is regular everywhere and `j` is regular at each point of `i(Z)`. ## Main results * `Stacks.AlgebraicGeometry.RegularIdealSheaf.exists_isRegular_ker_stalkMap_of_isRegularImmersion`: a regular immersion generates the kernel of each of its maps of local rings by a regular sequence. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.isRegularImmersion_of_exists_isRegular_ker_stalkMap`: the converse over a locally Noetherian target, which is the regular case of Stacks tag 063I read along an immersion. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.isOpen_regularStalkLocus`: the set of points of the source at which an immersion into a locally Noetherian scheme generates the kernel of its map of local rings by a regular sequence is open. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.isRegularImmersion_of_perfect`: **Stacks tag 09RK** for `i`. * `Stacks.AlgebraicGeometry.RegularIdealSheaf.exists_opens_isRegularImmersion_comp_of_perfect`: **Stacks tag 09RK** for `j`, corrected (a Stacks erratum): `j` is a regular immersion on an open neighbourhood of the image of `i`. ## Implementation notes **The conclusion for `j` is stated on a neighbourhood of the image of `i`, and it has to be: a Stacks erratum.** The source's literal conclusion is that `i` *and* `j` are regular immersions, and that does not follow from its hypotheses. Over a field `k`, take `Z = Spec k`, `Y = Spec k ⊔ Spec k`, `X = Spec k ⊔ Spec k[ε]/(ε²)`, let `i` be the inclusion of the first component of `Y`, and let `j` be the identity on the first component and the reduced point `Spec k ↪ Spec k[ε]/(ε²)` on the second. Then `X` is locally Noetherian, being the spectrum of the Noetherian ring `k × k[ε]/(ε²)`, and `i` and `i ≫ j` are both the inclusion of a component, hence open immersions, hence regular immersions, so `i` is perfect; but `j` is not a regular immersion, because on the second component its ideal `(ε) ⊆ k[ε]/(ε²)` is generated by no weakly regular sequence — every element of `(ε)` kills `ε ≠ 0`. The refutation is `Stacks.Examples.not_forall_isRegularImmersion_of_perfect_of_isRegularImmersion_comp`. (The degenerate `Z = ∅` already shows the conclusion is unobtainable, but says nothing about where the failure lives; the example above does, and it satisfies the hypotheses with `Z` nonempty.) The source's own proof is local at the points of `i(Z)` — it produces, for each `z : Z`, a regular sequence generating the kernel of `O_{X, j (i z)} ⟶ O_{Y, i z}` — and says nothing at points of `Y` outside the image of `i`; in the example `i(Z)` is the first component, and the second is exactly where `j` fails. What those local conclusions do give is an open `V ⊆ Y` containing `i(Z)` with `V.ι ≫
<<<<< END library documentation on tag 09RK, from PerfectFactor.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RK, from OuterFactorNotRegularImmersion.lean, module docstring (excerpt) >>>>>
/-! # The outer factor of a perfect factorization need not be a regular immersion Stacks tag 09RK (Lemma 37.61.15) reads: *let `i : Z → Y` and `j : Y → X` be immersions of schemes; assume (1) `X` is locally Noetherian, (2) `j ∘ i` is a regular immersion, and (3) `i` is perfect; then `i` and `j` are regular immersions.* The conclusion about `j` is false as written, and this file refutes it. This is a **Stacks erratum**. The counterexample is a disjoint union, realized here as a coproduct of two affine schemes. Let `k` be a field, write `Z = Spec k` and put * `X = Spec k ⊔ Spec k[ε]/(ε²)`, * `Y = Spec k ⊔ Spec k`, * `j : Y ⟶ X` the identity on the first component and the reduced point `Spec k ↪ Spec k[ε]/(ε²)` on the second, * `i : Z ⟶ Y` the inclusion of the first component. Then `X` is locally Noetherian, being the spectrum of the Noetherian ring `k × k[ε]/(ε²)`. Both `i` and `j ∘ i` are the inclusion of a connected component, hence open immersions, hence regular immersions; so `i` is perfect and hypothesis (2) holds. But `j` is not a regular immersion: its restriction to the second component is the reduced point of the double point, whose ideal `(ε) ⊆ k[ε]/(ε²)` is generated by no weakly regular sequence, every element of it being a zerodivisor. The false step in the source is the inference from regularity of `i` and of `j ∘ i` to regularity of `j`. The source's argument is local at the points of `i(Z)` — it produces, for each `z : Z`, a regular sequence generating the kernel of `O_{X, j (i z)} ⟶ O_{Y, i z}` — and says nothing at points of `Y` outside `i(Z)`. Here `i(Z)` is the first component, and it is precisely on the second component that `j` fails to be regular. The corrected statement, which is what the source's own argument gives, is `Stacks.AlgebraicGeometry.RegularIdealSheaf.exists_opens_isRegularImmersion_comp_of_perfect`: there is an open `V ⊆ Y` containing `i(Z)` with `V.ι ≫ j` a regular immersion. Both that declaration and the refutation below carry the Stacks tag 09RK, the latter as the erratum's co
<<<<< END library documentation on tag 09RK, from OuterFactorNotRegularImmersion.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 09RK, from OuterFactorNotRegularImmersion.lean, module docstring (excerpt) >>>>>
/-- **Stacks tag 09RK is false as stated: a Stacks erratum.** The tag asserts that for immersions `i : Z ⟶ Y` and `j : Y ⟶ X` of schemes with `X` locally Noetherian, `i` perfect and `j ∘ i` a regular immersion, both `i` and `j` are regular immersions. This is the negation of that assertion. The witness is `Z = Spec k`, `Y = Spec k ⊔ Spec k`, `X = Spec k ⊔ Spec k[ε]/(ε²)`, with `i = Stacks.Examples.erratumInner k` the inclusion of the first component of `Y` and `j = Stacks.Examples.erratumOuter k` the identity on the first component and the reduced point `Spec k ↪ Spec k[ε]/(ε²)` on the second. All three hypotheses hold: `X` is the spectrum of the Noetherian ring `k × k[ε]/(ε²)`, and `i` and `j ∘ i` are both the inclusion of a component, hence open immersions, hence regular immersions, so `i` is perfect. The conclusion fails for `j` on the second component, where its ideal `(ε) ⊆ k[ε]/(ε²)` is generated by no weakly regular sequence: every element of `(ε)` kills `ε ≠ 0`. The source's proof establishes regularity of `j` only at the points of `i(Z)` — here the first component, where `j` is an isomorphism — and the statement it does support is `Stacks.AlgebraicGeometry.RegularIdealSheaf.exists_opens_isRegularImmersion_comp_of_perfect`. -/
<<<<< END library documentation on tag 09RK, from OuterFactorNotRegularImmersion.lean, module docstring (excerpt) >>>>>

## Tag 0H1C (algebra-lemma-present-wedge)

<<<<< BEGIN Stacks text as printed, tag 0H1C >>>>>
\begin{lemma}
\label{lemma-present-wedge}
Let $A \to B$ be a ring map. Let $M$ be a $B$-module.
Let $n > 1$. The kernel of the $A$-linear map
$M \otimes_A \ldots \otimes_A M \to \wedge^n_B(M)$
is generated as an $A$-module by the elements
$m_1 \otimes \ldots \otimes m_n$ with $m_i = m_j$
for $i \not = j$, $m_1, \ldots, m_n \in M$ and the elements
$m_1 \otimes \ldots \otimes bm_i \otimes \ldots \otimes m_n -
m_1 \otimes \ldots \otimes bm_j \otimes \ldots \otimes m_n$
for $i \not = j$, $m_1, \ldots, m_n \in M$, and $b \in B$.
\end{lemma}
<<<<< END Stacks text as printed, tag 0H1C >>>>>

<<<<< BEGIN opening of the section that contains tag 0H1C >>>>>
\section{Tensor algebra}
\label{section-tensor-algebra}

\noindent
Let $R$ be a ring. Let $M$ be an $R$-module.
We define the {\it tensor algebra of $M$ over $R$} to
be the noncommutative $R$-algebra
$$
\text{T}(M) = \text{T}_R(M) =
\bigoplus\nolimits_{n \geq 0} \text{T}^n(M)
$$
with
$\text{T}^0(M) = R$,
$\text{T}^1(M) = M$,
$\text{T}^2(M) = M \otimes_R M$,
$\text{T}^3(M) = M \otimes_R M \otimes_R M$, and so on.
Multiplication is defined by the rule that on pure tensors we have
$$
(x_1 \otimes x_2 \otimes \ldots \otimes x_n)
\cdot
(y_1 \otimes y_2 \otimes \ldots \otimes y_m)
=
x_1 \otimes x_2 \otimes \ldots \otimes x_n \otimes
y_1 \otimes y_2 \otimes \ldots \otimes y_m
$$
and we extend this by linearity.

\medskip\noindent
We define the {\it exterior algebra $\wedge(M)$ of $M$ over $R$}
to be the quotient of $\text{T}(M)$ by the two sided
ideal generated by the elements $x \otimes x \in \text{T}^2(M)$.
The image of a pure tensor $x_1 \otimes \ldots \otimes x_n$
in $\wedge^n(M)$ is denoted $x_1 \wedge \ldots \wedge x_n$.
These elements generate $\wedge^n(M)$, they are $R$-linear
in each $x_i$ and they are zero when two of the $x_i$ are equal
(i.e., they are alternating as functions of
$x_1, x_2, \ldots, x_n$). The multiplication on $\wedge(M)$ is
graded commutative, i.e., every $x \in M$ and $y \in M$
satisfy $x \wedge y = - y \wedge x$.

\medskip\noindent
An example of this is when $M = Rx_1 \oplus \ldots \oplus Rx_n$
is a finite free module. In this case $\wedge(M)$ is free over
$R$ with basis the elements
$$
x_{i_1} \wedge \ldots \wedge x_{i_r}
$$
with $0 \leq r \leq n$ and $1 \leq i_1 < i_2 < \ldots < i_r \leq n$.

\medskip\noindent
We define the {\it symmetric algebra $\text{Sym}(M)$ of $M$ over $R$}
to be the quotient of $\text{T}(M)$ by the two sided
ideal generated by the elements $x \otimes y - y \otimes x \in \text{T}^2(M)$.
The image of a pure tensor $x_1 \otimes \ldots \otimes x_n$
in $\text{Sym}^n(M)$ is denoted just $x_1 \ldots x_n$.
These elements gene
<<<<< END opening of the section that contains tag 0H1C >>>>>

<<<<< BEGIN library documentation on tag 0H1C, from Presentation.lean, comment on the tag attribute (excerpt) >>>>>
corrected form, first family `mᵢ = b • mⱼ`, for all `n ≥ 1`
<<<<< END library documentation on tag 0H1C, from Presentation.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0H1C, from PresentationCounterexample.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0H1C, as printed, is false for `n = 2`.** The literal statement — for every ring map `A → B`, every `B`-module `M` and every `n > 1`, the kernel of the canonical `A`-linear map `M ⊗_A ⋯ ⊗_A M → ⋀[B]^n M` is generated as an `A`-module by the pure tensors with two equal entries `mᵢ = mⱼ`, `i ≠ j`, together with the differences `m₁ ⊗ ⋯ ⊗ b mᵢ ⊗ ⋯ ⊗ mₙ - m₁ ⊗ ⋯ ⊗ b mⱼ ⊗ ⋯ ⊗ mₙ` — fails for `A = ℤ`, `B = M = ℤ[X]`, `n = 2`, by `exteriorPower.ker_ne_span_of_tprod_eq_ιMulti_two`. -/
<<<<< END library documentation on tag 0H1C, from PresentationCounterexample.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0H1C, from PresentationCounterexample.lean, module docstring (excerpt) >>>>>
/-! # The printed form of Stacks 0H1C fails for `n = 2` Stacks 0H1C asserts that, for a ring map `A → B`, a `B`-module `M` and `n > 1`, the kernel of the canonical `A`-linear map `M ⊗_A ⋯ ⊗_A M → ⋀[B]^n M` is generated as an `A`-module by the pure tensors with two equal entries together with the differences `m₁ ⊗ ⋯ ⊗ b mᵢ ⊗ ⋯ ⊗ mₙ - m₁ ⊗ ⋯ ⊗ b mⱼ ⊗ ⋯ ⊗ mₙ`. This holds for `n ≥ 3` (`exteriorPower.ker_eq_span_of_tprod_eq_ιMulti_of_two_lt`) and, with first family `mᵢ = b • mⱼ`, for all `n ≥ 1` (`exteriorPower.ker_eq_span_of_tprod_eq_ιMulti`); this file shows that it fails for `n = 2`, with `A = ℤ` and `B = M = ℤ[X]`. ## Main results * `exteriorPower.ker_ne_span_of_tprod_eq_ιMulti_two`: the counterexample. * `exteriorPower.not_forall_ker_eq_span_of_tprod_eq_ιMulti`: the printed statement is false. ## References * [Stacks 0H1C](https://stacks.math.columbia.edu/tag/0H1C) -/
<<<<< END library documentation on tag 0H1C, from PresentationCounterexample.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0H1C, from Presentation.lean, module docstring (excerpt) >>>>>
₁ ⊗ ⋯ ⊗ mₙ` with `mᵢ = b • mⱼ` for some `i ≠ j` and `b ∈ B`, together with the differences `m₁ ⊗ ⋯ ⊗ b mᵢ ⊗ ⋯ ⊗ mₙ - m₁ ⊗ ⋯ ⊗ b mⱼ ⊗ ⋯ ⊗ mₙ`. The two families lie in the kernel because an alternating `B`-multilinear map vanishes on a family two of whose entries are `B`-proportional, and takes the same value on a family whose `i`-th entry has been scaled by `b` as on one whose `j`-th entry has. For the converse one notes that the `n`-fold tensor power over `A` carries, for each slot `i₀`, a `B`-module structure in which `b` scales the `i₀`-th entry of a pure tensor; the second family says that these `n` structures agree modulo the span `P` of the two families, and this is what makes `P` a `B`-submodule. The quotient `(⨂[A]^n M) ⧸ P` is then a `B`-module in which `m₁ ⊗ ⋯ ⊗ mₙ` depends alternatingly and `B`-multilinearly on `m₁, …, mₙ`, so the universal property of the exterior power produces a `B`-linear map `⋀[B]^n M → (⨂[A]^n M) ⧸ P` which composed with `φ` is the quotient map; hence the kernel of `φ` is contained in `P`. ## Main results Stacks Tag 0H1C is formalized completely, including its failure in one case: the source's form holds for `n ≥ 3` (`exteriorPower.ker_eq_span_of_tprod_eq_ιMulti_of_two_lt`); for `n = 2` it is false (`exteriorPower.not_forall_ker_eq_span_of_tprod_eq_ιMulti`, with the counterexample `A = ℤ`, `B = M = ℤ[X]` in `exteriorPower.ker_ne_span_of_tprod_eq_ιMulti_two`, both in `StacksFrontier.LinearAlgebra.ExteriorPower.PresentationCounterexample`); the corrected form, with first family `mᵢ = b • mⱼ`, holds for all `n ≥ 1` (`exteriorPower.ker_eq_span_of_tprod_eq_ιMulti`). * `exteriorPower.ker_eq_span_of_tprod_eq_ιMulti`: the corrected form, with two `B`-proportional entries in the first family, not merely two equal ones, for every `n ≥ 1`. * `exteriorPower.ker_eq_span_of_tprod_eq_ιMulti_of_two_lt`: the stated form for `n ≥ 3`, with two equal entries in the first family. * `exteriorPower.not_forall_ker_eq_span_of_tprod_eq_ιMulti` (in `StacksFrontier.LinearAlgebra.ExteriorPower.PresentationCounterexample`): the stated form is false for `n = 2`. ## Implementation notes Both families are phrased through `smulEntry m i b = Function.update m i (b • m i)`, scaling one entry of a family, whose two composition rules `smulEntry_smulEntry_self` and `smulEntry_comm` carry all the index bookkeeping of the proof. The `B`-module structure on `⨂[A]^n M` attached to a slot is `moduleSlot`, obtained by `Module.compHom` from the algebra map `smulSlot`. This algebra map is induced on tensor powers by the family of `A`-linear maps which is multiplication by `b` in the slot `i₀` and the identity elsewhere. The module structure is deliberately not an instance: it depends on the choice of `i₀`, and its underlying `A`-module structure must stay the standard one. What the last section needs of it is only the equation `b • x = smulSlot i₀ b x`, so that is what it assumes, of an arbitrary `B`-module structure on the tensor power. That the `A`-span of the two families is stable under `smulSlot i₀ b` — the content of `smulSlot_mem_span`, and the reason the corrected first family is the right one — is checked one generator at a time, always with the s
<<<<< END library documentation on tag 0H1C, from Presentation.lean, module docstring (excerpt) >>>>>

## Tag 0GHD (artin-remark-diagonal)

<<<<< BEGIN Stacks text as printed, tag 0GHD >>>>>
\begin{remark}
\label{remark-diagonal}
In Situation \ref{situation-contractions}.
Let $V$ be a locally Noetherian scheme over $S$.
Let $(Z_i, u'_i, \hat x_i) \in F(V)$ for $i = 1, 2$. Let $V'_i \to V$,
$\hat x'_i$ and $x'_i$ witness the compatibility between $u'_i$ and
$\hat x_i$ for $i = 1, 2$.

\medskip\noindent
Set $V' = V'_1 \times_V V'_2$. Let $E' \to V'$ denote the equalizer
of the morphisms
$$
V' \to V'_1 \xrightarrow{x'_1} X'
\quad\text{and}\quad
V' \to V'_2 \xrightarrow{x'_2} X'
$$
Set $Z = Z_1 \cap Z_2$. Let $E_W \to V_{/Z}$
be the equalizer of the morphisms
$$
V_{/Z} \to V_{/Z_1} \xrightarrow{\hat x_1} W
\quad\text{and}\quad
V_{/Z} \to V_{/Z_2} \xrightarrow{\hat x_2} W
$$
Observe that $E' \to V$ is separated and locally of finite type
and that $E_W$ is a locally Noetherian formal algebraic space
separated over $V$.
The compatibilities between the various morphisms involved show that
\begin{enumerate}
\item $\Im(E' \to V) \cap (Z_1 \cup Z_2)$
is contained in $Z = Z_1 \cap Z_2$, 
\item the morphism $E' \times_V (V \setminus Z) \to V \setminus Z$
is a monomorphism and is equal to the equalizer of the restrictions
of $u'_1$ and $u'_2$ to $V \setminus (Z_1 \cup Z_2)$,
\item the morphism $E'_{/Z} \to V_{/Z}$ factors through $E_W$
and the diagram
$$
\xymatrix{
E'_{/Z} \ar[r] \ar[d] & X'_{/T'} \ar[d]^g \\
E_W \ar[r] & W
}
$$
is cartesian. In particular, the morphism $E'_{/Z} \to E_W$
is a formal modification as the base change of $g$,
\item $E'$, $(E' \to V)^{-1}Z$, and $E'_{/Z} \to E_W$
is a triple as in Situation \ref{situation-contractions}
with base scheme the locally Noetherian scheme $V$,
\item given a morphism $\varphi : A \to V$
of locally Noetherian schemes, the following are equivalent
\begin{enumerate}
\item $(Z_1, u'_1, \hat x_1)$ and $(Z_2, u'_2, \hat x_2)$
restrict to the same element of $F(A)$,
\item $A \setminus \varphi^{-1}(Z) \to V \setminus Z$
factors through $E' \times_V (V \setminus Z)$
and $A_{/\varphi^{-1}(Z)} \to V_{/Z}$
factors through $E_W$.
\end{enumerate}
\end{enumerate}
We conclude, using
Lemmas \ref{lemma-solution} and \ref{lemma-functor-is-solution},
that if there is a solution $E \to V$
for the triple in (4), then $E$ represents
$F \times_{\Delta, F \times F} V$ on the category of
locally Noetherian schemes over $V$.
\end{remark}
<<<<< END Stacks text as printed, tag 0GHD >>>>>

<<<<< BEGIN opening of the section that contains tag 0GHD >>>>>
\section{Artin's theorem on contractions}
\label{section-contractions}

\noindent
In this section we will freely use the language of formal algebraic spaces,
see Formal Spaces, Section \ref{formal-spaces-section-introduction}.
Artin's theorem on contractions is one of the two main theorems of
Artin's paper \cite{ArtinII}; the first one is his theorem on dilatations
which we stated and proved in Algebraization of Formal Spaces,
Section \ref{restricted-section-dilatations}.
<<<<< END opening of the section that contains tag 0GHD >>>>>

<<<<< BEGIN library documentation on tag 0GHD, from ContractionEqualizerRepresentsErratum.lean, comment on the tag attribute (excerpt) >>>>>
erratum: the final conclusion, that a solution E → V of the triple of (4) represents F ×_{Δ, F × F} V on locally Noetherian schemes over V, is false as printed for the literal notion of solution of Situation 0GH8 (part 2, over any nonempty S); it holds for the solutions whose open subspace U is the complement E ∖ T, the reading of condition (2) the source's proof of 0GHB uses (part 1)
<<<<< END library documentation on tag 0GHD, from ContractionEqualizerRepresentsErratum.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GHD, from ContractionEqualizerRepresentsErratum.lean, declaration docstring (excerpt) >>>>>
/-! # Stacks 0GHD, final conclusion: the statement decided In the situation of Stacks 0GH8 (`AlgebraicGeometry.Artin.ContractionSituation`), let `V` be a locally Noetherian scheme over `S` and let `(Zᵢ, u'ᵢ, x̂ᵢ) ∈ F(V)`, `i = 1, 2`, with chosen compatibility witnesses (`AlgebraicGeometry.Artin.ContractionEqualizer`). The last sentence of **Stacks 0GHD** reads > We conclude, using Lemmas 0GHB and 0GHC, that if there is a solution `E → V` for the triple in > (4), then `E` represents `F ×_{Δ, F × F} V` on the category of locally Noetherian schemes over > `V`, where the triple of (4) is `E'`, `(E' → V)⁻¹Z`, `E'_{/Z} → E_W` (`AlgebraicGeometry.Artin.ContractionEqualizer.situation`), and a solution is defined in the prose after Situation 0GH8: a proper `f : E' → E`, a closed `T ⊆ |E|` and an isomorphism `a : E_{/T} → E_W` with (1) `(E' → V)⁻¹Z = |f|⁻¹T`, (2) `f` maps `U'` isomorphically to an open subspace `U` of `E`, (3) `g = a ∘ f_{/T}` (`AlgebraicGeometry.Artin.ContractionSituation.Solution`, which follows that definition literally). As printed the conclusion is false, for the reason Stacks 0GHB is: condition (2) only asks for *some* open subspace `U ⊆ E`, and nothing then ties the part of `E` outside `U ∪ T` to the triple of (4). Over any nonempty locally Noetherian `S` take `V = S`, the situation `(X' = S ⨿ S, T' = ∅, W = X'_{/∅}, g = id)` and the triples of the two inclusions `S ⟶ S ⨿ S`. These agree nowhere, so `E' = ∅`, `Z = ∅` and the triple of (4) is `(∅, ∅, ∅ → ∅)`; then `E = V`, `f : ∅ → V`, `T = ∅`, `U = ∅`, `a : V_{/∅} ≅ E_W` is a solution, while `Mor_V(V, V) ∋ id` and `F ×_{Δ, F × F} V` has no element over `V`. The formal proof is `AlgebraicGeometry.Artin.ContractionEqualizer.not_forall_nonempty_iso_diagonalFibre_of_solution`. What the source intends is visible in its proof: the conclusion is drawn from Stacks 0GHB, whose proof takes `u' : V ∖ Z → U' = U` to be the restriction of `x : V → X` to `V ∖ Z = x⁻¹(|X| ∖ T)`, that is, it reads the open subspace `U` of condition (2) as the one with `|U| = |X| ∖ T`. For those solutions the conclusion holds, by the source's proof (`AlgebraicGeometry.Artin.ContractionEqualizer.morIsoDiagonalFibre`: corrected 0GHB for the situation of (4), and the identification of its functor with `F ×_{Δ, F × F} V` through (5)). This file records both halves in one statement, in the namespace `AlgebraicGeometry.Artin.ContractionEqualizer`: ## Main results * `nonempty_iso_diagonalFibre_of_solution_and_not_forall`: **Stacks 0GHD**, final conclusion, corrected; the representability of `F ×_{Δ, F × F} V` by the solutions with `|U| = |E| ∖ T`, and the failure of the printed statement for the literal notion of solution. ## References * [Stacks Project, Tag 0GH8](https://st
<<<<< END library documentation on tag 0GHD, from ContractionEqualizerRepresentsErratum.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GHD, from ContractionEqualizerRepresentsErratum.lean, module docstring (excerpt) >>>>>
/-- **Stacks 0GHD, final conclusion, corrected.** In the situation of Stacks 0GH8, over a locally Noetherian scheme `S`, let `V` be a locally Noetherian scheme over `S` and `d` the data of Stacks 0GHD over `V` (two elements of `F(V)` with chosen compatibility witnesses): 1. for every solution `(f : E' → E, T, a)` of the triple of (4) whose open subspace `U` of condition (2) is the open subspace of `E` with `|U| = |E| ∖ T` — the solutions the source's proof of 0GHB works with, since it takes `u' : V ∖ Z → U' = U` to be the restriction of `x` to `V ∖ Z = x⁻¹(|X| ∖ T)` — `E` represents `F ×_{Δ, F × F} V` on the category of locally Noetherian schemes over `V`; and 2. for the literal notion of solution of the prose after Situation 0GH8, which lets `U` be any open subspace of `E` onto which `f` maps `U'` isomorphically, the statement as printed fails as soon as `S` is nonempty: for the situation `(S ⨿ S, ∅, (S ⨿ S)_{/∅}, id)` and the triples of the two inclusions `S ⟶ S ⨿ S` over `V = S`, the triple of (4) is `(∅, ∅, ∅ → ∅)`, which has the solution `E = V` (with `U = ∅ ≠ V = E ∖ T`), and `Mor_V(V, V) ∋ id` while `F ×_{Δ, F × F} V` has no element over `V`. The isomorphism of (1) is `AlgebraicGeometry.Artin.ContractionEqualizer.morIsoDiagonalFibre`: corrected Stacks 0GHB for the situation of (4), followed by the identification of its functor with `F ×_{Δ, F × F} V` through assertion (5). -/
<<<<< END library documentation on tag 0GHD, from ContractionEqualizerRepresentsErratum.lean, module docstring (excerpt) >>>>>

## Tag 09UV (topology-lemma-relatively-compact-refinement)

<<<<< BEGIN Stacks text as printed, tag 09UV >>>>>
\begin{lemma}
\label{lemma-relatively-compact-refinement}
Let $X$ be a Hausdorff and quasi-compact space.
Let $X = \bigcup_{i \in I} U_i$ be an open covering.
Then there exists an open covering $X = \bigcup_{i \in I} V_i$
such that $\overline{V_i} \subset U_i$ for all $i$.
\end{lemma}
<<<<< END Stacks text as printed, tag 09UV >>>>>

<<<<< BEGIN opening of the section that contains tag 09UV >>>>>
\section{Locally quasi-compact spaces}
\label{section-locally-quasi-compact}

\noindent
Recall that a neighbourhood of a point need not be open.
<<<<< END opening of the section that contains tag 09UV >>>>>

<<<<< BEGIN library documentation on tag 09UV, from ShrinkCoverPointFinite.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks Project, Tag 09UV**, in the corrected form recorded as a Stacks erratum. Let `X` be a quasi-compact Hausdorff space and let `X = ⋃ i, U i` be a *point-finite* open covering (each point lies in finitely many `U i`; every finite covering qualifies). Then there is an open covering `X = ⋃ i, V i`, with the same index set, such that `closure (V i) ⊆ U i` for all `i`. As printed, the tag allows an arbitrary open covering indexed by an arbitrary set `I`. The source's proof uses that `X` is normal and shrinks the members of the covering one at a time; over an infinite index set this is the transfinite recursion of the shrinking lemma, and at a limit stage the sets chosen so far still cover `X` only when the covering is point-finite. That hypothesis cannot be dropped from the shrinking lemma: a Dowker space is normal and carries a countable increasing open covering `U 0 ⊆ U 1 ⊆ …` admitting no open covering `V n` with `closure (V n) ⊆ U n` (this is Dowker's characterization of countable paracompactness). The registered statement is therefore the point-finite one, `Stacks.Topology.exists_shrinking_of_pointFinite`; the unrestricted form is recorded in `errata.md`, entry 09UV. -/
<<<<< END library documentation on tag 09UV, from ShrinkCoverPointFinite.lean, declaration docstring (excerpt) >>>>>

## Tag 09CE (cotangent-definition-biderivation)

<<<<< BEGIN Stacks text as printed, tag 09CE >>>>>
\begin{definition}
\label{definition-biderivation}
Let $A \to B$ be a ring map. Let $M$ be a $(B, B)$-bimodule
over $A$. An {\it $A$-biderivation} is an $A$-linear map $\lambda : B \to M$
such that $\lambda(xy) = x\lambda(y) + \lambda(x)y$.
\end{definition}
<<<<< END Stacks text as printed, tag 09CE >>>>>

<<<<< BEGIN opening of the section that contains tag 09CE >>>>>
\section{Comparison with Lichtenbaum-Schlessinger}
\label{section-compare-higher}

\noindent
Let $A \to B$ be a ring map. In \cite{Lichtenbaum-Schlessinger}
there is a fairly explicit determination of $\tau_{\geq -2}L_{B/A}$
which is often used in calculations of versal deformation spaces of
singularities. The construction follows.
Choose a polynomial algebra $P$ over $A$
and a surjection $P \to B$ with kernel $I$. Choose generators
$f_t$, $t \in T$ for $I$ which induces a surjection
$F = \bigoplus_{t \in T} P \to I$ with $F$ a free $P$-module.
Let $Rel \subset F$ be the kernel of $F \to I$, in other words
$Rel$ is the set of relations among the $f_t$. Let $TrivRel \subset Rel$
be the submodule of trivial relations, i.e., the submodule of $Rel$
generated by the elements $(\ldots, f_{t'}, 0, \ldots, 0, -f_t, 0, \ldots)$.
Consider the complex of $B$-modules
<<<<< END opening of the section that contains tag 09CE >>>>>

<<<<< BEGIN library documentation on tag 09CE, from Biderivation.lean, module docstring (excerpt) >>>>>
ty of the polynomial variables forces on a family of prescribed values. ## Main results * `Biderivation.leibniz`: the defining Leibniz rule. * `Biderivation.ext_mvPolynomial`: a biderivation of a polynomial algebra is determined by its values on the variables. * `Biderivation.existsUnique_mvPolynomial`: the existence and uniqueness of a biderivation of `A[S]` with prescribed compatible values on the variables. * `Biderivation.existsUnique_mvPolynomial_iff`: compatibility is also necessary. ## Implementation notes The right `B`-action is represented in Mathlib as a left action of `Bᵐᵒᵖ`. The two `IsScalarTower` assumptions say that both `B`-actions extend the given `A`-module structure, while `SMulCommClass` says that they commute. The definition is stated for semirings and additive commutative monoids, since additive inverses play no role; the rings of the source are a specialization. The source states the existence and uniqueness of a biderivation of `A[S]` with arbitrary prescribed values on the variables. For a bimodule whose two actions differ that is **false**: commutativity of the variables forces the equations of `Biderivation.IsCompatibleOnVars` on the values, and `Biderivation.existsUnique_mvPolynomial_iff` shows they are exactly the obstruction. `Biderivation.existsUnique_mvPolynomial_of_op_smul_eq` recovers the source's unrestricted assertion when the two actions agree, which is the case in which the source applies it. The falsity of the existence half is a Stacks erratum, and the refutation is machine-checked in `StacksFrontier.Cotangent.BiderivationErratum`: the counterexample takes `P = k[x, y]` acting on `M = k` by evaluation at `(1, 0)` on the left and at `(0, 0)` on the right, with prescribed values `m x = 0` and `m y = 1`, for which the Leibniz rule forces `D (x * y) = 1` and `D (y * x) = 0` although `x * y = y * x`. The theorem is `Biderivation.not_exists_biderivation_erratum`; the negation of the source's assertion read as a statement about all prescribed values is `Biderivation.not_forall_existsUnique_mvPolynomial_erratumModule`. Everything in the present file is the corrected statement, which that counterexample does not touch. The biderivation is built by prescribing its value on a word `s₁ ⋯ sₙ` in the variables by iterating the Leibniz rule, checking that the value is invariant under permuting the word — this is where compatibility enters, through the transposition case — and then reading a monomial as the word given by its exponents. ## References * [Stacks Project, Tag 09CE](https://stacks.math.columbia.edu/tag/09CE) * [Stacks Project, Tag 09CF](https://stacks.math.columbia.edu/tag/09CF) -/
<<<<< END library documentation on tag 09CE, from Biderivation.lean, module docstring (excerpt) >>>>>

## Tag 0GQL (stacks-cohomology-remark-QCoh-abelian)

<<<<< BEGIN Stacks text as printed, tag 0GQL >>>>>
\begin{remark}
\label{remark-QCoh-abelian}
Let $\mathcal{X}$ be an algebraic stack. The category
$\QCoh(\mathcal{O}_\mathcal{X})$ is abelian, the inclusion functor
$\QCoh(\mathcal{O}_\mathcal{X}) \to \textit{Mod}(\mathcal{O}_\mathcal{X})$
is right exact, but not exact in general, see Sheaves on Stacks, Lemma
\ref{stacks-sheaves-lemma-quasi-coherent-algebraic-stack}.
We can use the functor $Q$ from
Lemmas \ref{lemma-adjoint} and \ref{lemma-adjoint-kernel-parasitic}
to understand this. Namely, let $\varphi : \mathcal{F} \to \mathcal{G}$
be a map of quasi-coherent $\mathcal{O}_\mathcal{X}$-modules. Then
\begin{enumerate}
\item the cokernel $\Coker(\varphi)$ computed in
$\textit{Mod}(\mathcal{O}_\mathcal{X})$ is quasi-coherent and
is the cokernel of $\varphi$ in $\QCoh(\mathcal{O}_\mathcal{X})$,
\item the image $\Im(\varphi)$ computed in
$\textit{Mod}(\mathcal{O}_\mathcal{X})$ is quasi-coherent and
is the image of $\varphi$ in $\QCoh(\mathcal{O}_\mathcal{X})$, and
\item the kernel $\Ker(\varphi)$ computed in
$\textit{Mod}(\mathcal{O}_\mathcal{X})$
is in $\textit{LQCoh}^{fbc}(\mathcal{O}_\mathcal{X})$
by Proposition \ref{proposition-loc-qcoh-flat-base-change} and
$Q(\Ker(\varphi))$ is the kernel in $\QCoh(\mathcal{O}_\mathcal{X})$.
\end{enumerate}
This follows from the references given.
\end{remark}
<<<<< END Stacks text as printed, tag 0GQL >>>>>

<<<<< BEGIN opening of the section that contains tag 0GQL >>>>>
\section{Quasi-coherent modules}
\label{section-quasi-coherent}

\noindent
We have seen that the category of quasi-coherent modules on an algebraic
stack is equivalent to the category of quasi-coherent modules on a
presentation, see
Sheaves on Stacks, Section
\ref{stacks-sheaves-section-quasi-coherent-algebraic-stacks}.
This fact is the basis for the following.
<<<<< END opening of the section that contains tag 0GQL >>>>>

<<<<< BEGIN library documentation on tag 0GQL, from QuasicoherentImageCounterexample.lean, comment on the tag attribute (excerpt) >>>>>
part (2) as printed is false, and the inclusion QCoh(𝒪_𝒳) → Mod(𝒪_𝒳) is not exact in general: for multiplication by 2 on 𝒪 over Spec ℤ the image computed in Mod(𝒪_𝒳) is not quasi-coherent (it vanishes on Spec 𝔽₂ while its would-be module 2ℤ ⊗ 𝔽₂ does not); the corrected part (2) is lqcohSheafFbc_image_quasicoherentInclusion and coheratorImageIsImage
<<<<< END library documentation on tag 0GQL, from QuasicoherentImageCounterexample.lean, comment on the tag attribute (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GQL, from CoheratorCanonical.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0GQL, part (2), corrected, the image in `Mod(𝒪_𝒳)`.** For a map `φ : 𝓕 ⟶ 𝓖` of quasi-coherent modules on an algebraic stack, the image of `φ` computed in `Mod(𝒪_𝒳)` lies in `LQCoh^fbc(𝒪_𝒳)`: it is the kernel of `𝓖 ⟶ Coker(φ)`. It need not be quasi-coherent: part (2) as printed is refuted by `AlgebraicGeometry.Stack.ImageCounterexample.not_forall_isQuasicoherentOnSite_image`. -/
<<<<< END library documentation on tag 0GQL, from CoheratorCanonical.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GQL, from CoheratorCanonical.lean, declaration docstring (excerpt) >>>>>
/-- **Stacks 0GQL, part (2), corrected, the image in `QCoh(𝒪_𝒳)`.** For a map `φ : 𝓕 ⟶ 𝓖` of quasi-coherent modules on an algebraic stack, `Q(Im φ)`, the coherator of the image computed in `Mod(𝒪_𝒳)`, is the image of `φ` in `QCoh(𝒪_𝒳)`: the epimorphism `𝓕 ⟶ Im φ` lies in `LQCoh^fbc(𝒪_𝒳)`, where `Q` is right exact (**Stacks 0779** (3)), and `Q` keeps `Im φ ⟶ 𝓖` a monomorphism. Part (2) as printed, with `Im φ` itself quasi-coherent, is refuted by `AlgebraicGeometry.Stack.ImageCounterexample.not_forall_isQuasicoherentOnSite_image`. -/
<<<<< END library documentation on tag 0GQL, from CoheratorCanonical.lean, declaration docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GQL, from QuasicoherentImageCounterexample.lean, module docstring (excerpt) >>>>>
/-! # The image of a map of quasi-coherent modules need not be quasi-coherent **Stacks 0GQL** part (2) asserts that for a map `φ : 𝓕 → 𝓖` of quasi-coherent modules on an algebraic stack `𝒳`, the image `Im(φ)` computed in `Mod(𝒪_𝒳)` is quasi-coherent and is the image of `φ` in `QCoh(𝒪_𝒳)`. The first half is false, and this file proves that it is: for `𝒳 = Spec ℤ` and `φ = 2 : 𝒪 → 𝒪`, the image computed in `Mod(𝒪_𝒳)` is not quasi-coherent (`AlgebraicGeometry.Stack.ImageCounterexample.not_forall_isQuasicoherentOnSite_image`). This is the reason the part is registered in a corrected form, in `StacksFrontier.AlgebraicGeometry.Stacks.Quasicoherent.CoheratorCanonical`: the image lies in `LQCoh^fbc(𝒪_𝒳)`, and the coherator of it is the image in `QCoh(𝒪_𝒳)`. ## The argument Write `I ⊆ 𝒪` for the image of `2` computed in `Mod(𝒪_𝒳)`, on the big fppf site of `Spec ℤ`. * `I` has no nonzero sections over `Spec 𝔽₂`: a section is, fppf locally, the image of a function `t`, so its image in `𝒪` is locally `t + t`, which vanishes on every `𝔽₂`-scheme; the inclusion `I ⟶ 𝒪` is injective on sections (`AlgebraicGeometry.Stack.ImageCounterexample.imageModule_fiber_eq_zero`). * If `I` were quasi-coherent it would be cartesian along `Spec 𝔽₂ ⟶ Spec ℤ` (`AlgebraicGeometry.FibredSite.isIso_restrictionBaseChange_of_isQuasicoherentOnSite`), so `𝔽₂ ⊗_ℤ I(Spec ℤ) = I(Spec 𝔽₂) = 0`, and every `ℤ`-linear map from `I(Spec ℤ)` to `𝔽₂` would vanish. * But the inclusion `I(Spec ℤ) ⟶ ℤ` takes values in the even integers, since its reduction mod `2` is such a linear map; halving and then reducing mod `2` is then a linear map `I(Spec ℤ) → 𝔽₂`, and it sends the image of `1`, whose image in `ℤ` is `2`, to `1 ≠ 0`. ## References * [Stacks Project, Tag 0GQL](https://stacks.math.columbia.edu/tag/0GQL) * [Stacks Project, Tag 03DX](https://stacks.math.columbia.edu/tag/03DX) -/
<<<<< END library documentation on tag 0GQL, from QuasicoherentImageCounterexample.lean, module docstring (excerpt) >>>>>

## Tag 0GKK (more-etale-lemma-mayer-vietoris-shriek)

<<<<< BEGIN Stacks text as printed, tag 0GKK >>>>>
\begin{lemma}
\label{lemma-mayer-vietoris-shriek}
Let $X$ be a scheme. Let $X = U \cup V$ with $U$ and $V$ open.
Let $\Lambda$ be a ring. Let $K \in D(X_\etale, \Lambda)$. There
is a distinguished triangle
$$
j_{U \cap V!}K|_{U \cap V} \to
j_{U!}K|_U \oplus j_{V!}K|_V \to K \to 
j_{U \cap V!}K|_{U \cap V}[1]
$$
in $D(X_\etale, \Lambda)$ with obvious notation.
\end{lemma}
<<<<< END Stacks text as printed, tag 0GKK >>>>>

<<<<< BEGIN opening of the section that contains tag 0GKK >>>>>
\section{Derived upper shriek for locally quasi-finite morphisms}
\label{section-derived-duality-locally-quasi-finite}

\noindent
We can take the derived versions of the functors in
Section \ref{section-duality-locally-quasi-finite}
and obtain the following.
<<<<< END opening of the section that contains tag 0GKK >>>>>

<<<<< BEGIN library documentation on tag 0GKK, from CoverTriangle.lean, module docstring (excerpt) >>>>>
s on the small étale site of `X` there is a distinguished triangle `j_{U ∩ V!} K|_{U ∩ V} ⟶ j_{U!} K|_U ⊕ j_{V!} K|_V ⟶ K ⟶ (j_{U ∩ V!} K|_{U ∩ V})[1]`. ## Main definitions * `Stacks.EtaleCohomology.coverComparison`: for an étale morphism factoring through an open immersion `j`, the canonical map `j_{W!} j_W^{-1} ⟶ j_! j^{-1}` over the identity functor. * `Stacks.EtaleCohomology.coverBiprod`: the functor `F ↦ j_{U!}F|_U ⊕ j_{V!}F|_V`. * `Stacks.EtaleCohomology.coverToBiprod` and `Stacks.EtaleCohomology.coverFromBiprod`: the two maps `j_{U ∩ V!}F|_{U ∩ V} ⟶ j_{U!}F|_U ⊕ j_{V!}F|_V ⟶ F` of the Mayer--Vietoris sequence. ## Main results * `Stacks.EtaleCohomology.shortExact_coverShortComplex`: the resulting short complex of abelian sheaves is short exact. * `Stacks.EtaleCohomology.exists_distTriang_cover`: **Stacks Project, Tag 0GKK** for abelian coefficients, the distinguished triangle above. * `Stacks.EtaleCohomology.isIso_of_isIso_etaleAbelianInverseImage_family`: a family of morphisms to `X` whose images cover `X` jointly reflects isomorphisms of abelian sheaves on `X_étale`. ## The sign The source displays the sequence `0 → j_{U ∩ V!}F|_{U ∩ V} → j_{U!}F|_U ⊕ j_{V!}F|_V → F → 0` without signs. It is exact only with a sign: on `U ∩ V` both summands restrict to `F` and the two canonical maps to `F` agree, so an unsigned first map composes with the second to twice the inclusion rather than to zero. The first map below is therefore `(ι, -ι)`, the second `(ε_U, ε_V)`; that is the corrected form, and it is what the source's own proof supports. ## Coefficients Stacks Tag 0GKK is stated for an arbitrary coefficient ring `Λ` and the derived category `D(X_étale, Λ)`. The theorem below is the case of abelian sheaves, that is `Λ = ℤ`. Nothing in the argument uses the coefficients, and the same proof over an arbitrary `Λ` is `Stacks.EtaleCohomology.exists_distTriang_etaleModuleCover` in `StacksFrontier.AlgebraicGeometry.EtaleCohomology.ExtensionByZero.CoverTriangleModules`, which carries the unrestricted tag. ## Implementation notes The proof is the source's: the four functors involved are exact, so it suffices to produce the short exact sequence of abelian sheaves, and that is checked at geometric points. The family of geometric points used is the one indexed by the points of `X`, through `Stacks.EtaleCohomology.isIso_of_isIso_etaleAbelianInverseImage_family`, a family version of the two-member statement already in `StacksFrontier.AlgebraicGeometry.EtaleCohomology.ExtensionByZero.OpenClosedSequence`. At a geometric point `x` the sequence falls into three cases and each is formal, by `CategoryTheory.ShortComplex.shortExact_biprodMayerVietoris_of_isIso_fst` and its companion: the counit `j_! j^{-1}F ⟶ F` becomes invertible after inverse image along any morphism factoring through `j`, and the two extensions by zero vanish after inverse image along a morphism whose image misses the open. No stalk of an extension by zero is computed. The comparison `j_{W!}j_W^{-1} ⟶ j_! j^{-1}` for `W` inside `U` is obtained from the adjunction `j_{W!} ⊣ j_W^{-1}`, the transpose being the inverse of the restriction to `W` of the counit of `j_! ⊣ j^{-1}`; that inverse is natur
<<<<< END library documentation on tag 0GKK, from CoverTriangle.lean, module docstring (excerpt) >>>>>

<<<<< BEGIN library documentation on tag 0GKK, from CoverTriangleModules.lean, module docstring (excerpt) >>>>>
taleModuleCoverComparison`: for an étale morphism factoring through an open immersion `j`, the canonical map `j_{W!} j_W^{-1} ⟶ j_! j^{-1}`. * `Stacks.EtaleCohomology.etaleModuleCoverBiprod`: the functor `F ↦ j_{U!}F|_U ⊕ j_{V!}F|_V`. * `Stacks.EtaleCohomology.etaleModuleCoverToBiprod` and `Stacks.EtaleCohomology.etaleModuleCoverFromBiprod`: the two maps of the Mayer--Vietoris sequence. ## Main results * `Stacks.EtaleCohomology.shortExact_etaleModuleCoverShortComplex`: the resulting short complex of sheaves of `Λ`-modules is short exact. * `Stacks.EtaleCohomology.exists_distTriang_etaleModuleCover`: **Stacks Project, Tag 0GKK**, the distinguished triangle above, for an arbitrary ring of coefficients. * `Stacks.EtaleCohomology.isIso_of_isIso_etaleModuleInverseImage_family`: a family of morphisms to `X` whose images cover `X` jointly reflects isomorphisms of sheaves of modules on `X_étale`. * `Stacks.EtaleCohomology.jointlyReflectIsomorphisms_etaleModuleInverseImage_residueGeometricPoint` — the inverse images at the residue geometric points of `X` jointly reflect isomorphisms. ## The sign The source displays the sequence `0 → j_{U ∩ V!}F|_{U ∩ V} → j_{U!}F|_U ⊕ j_{V!}F|_V → F → 0` without signs. It is exact only with a sign: on `U ∩ V` both summands restrict to `F` and the two canonical maps to `F` agree, so an unsigned first map composes with the second to twice the inclusion rather than to zero. The first map below is therefore `(ι, -ι)`, the second `(ε_U, ε_V)`; that is the corrected form, and it is what the source's own proof supports. ## Implementation notes The proof is the one of `StacksFrontier.AlgebraicGeometry.EtaleCohomology.ExtensionByZero.CoverTriangle`, which is the case `Λ = ℤ`, carried out over an arbitrary ring: the four functors involved are exact, so it suffices to produce the short exact sequence of sheaves of modules, and that is checked at the geometric points of `X`. Nothing in the argument is special to abelian groups — what the coefficients have to supply is that `j_!` is exact, which is `Stacks.EtaleCohomology.etaleModuleExtensionByZero_preservesFiniteLimits` (Tag 03S5 for module coefficients), and that the fibre functors at a conservative family of points jointly reflect isomorphisms, which Mathlib's `CategoryTheory.ObjectProperty.IsConservativeFamilyOfPoints.jointlyReflectIsomorphisms` gives for any concrete coefficient category whose forgetful functor preserves filtered colimits. ## References * [Stacks Project, Tag 0GKK](https://stacks.math.columbia.edu/tag/0GKK) * [Stacks Project, Tag 03S5](https://stacks.math.columbia.edu/tag/03S5) * [Stacks Project, Tag 0F70](https://stacks.math.columbia.edu/tag/0F70) -/
<<<<< END library documentation on tag 0GKK, from CoverTriangleModules.lean, module docstring (excerpt) >>>>>

