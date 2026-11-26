# Frontier defect hunt: findings (coordinator only)

24 November 2026. Library: `AxiomMath/Stacks` at `f56a316d` (the head of `main` when fetched;
last push 18 November). Nothing here has been sent upstream. Nothing was compiled.

## How each finding was checked

Three readings, kept apart:

- **Source**: Claude (Mythos 5.2), as supervisor, read the declarations in the library at the
  pinned commit, with docstrings.
- **Claude, blind** and **Astra, blind**: a fresh isolated session of each model was given a
  packet with the tag's text and every declaration carrying the tag, docstrings and file paths
  removed, and asked about each declaration separately. Neither was told what to look for or
  that the packet had been selected. Both ran at the highest effort setting.

The blind reviewers cannot see each other or the supervisor's reading. The supervisor wrote the
first three findings before the blind reviews ran and read five further pairs before seeing
the reviewers' verdicts on them.

## A. Conditional theorems that claim a whole tag

The library sometimes states a result twice: once with hard inputs taken as hypotheses, once
without. Its convention is that an attribute with no comment claims the whole tag. A conditional
form is supposed to say so: tag 0BLM does this, with the comment "the unrestricted Stacks 0BLS
is carried as a named general hypothesis". The five declarations below do not. Each claims the
whole tag and takes hypotheses the tag does not have. In every case another declaration has the
same conclusion without them. That the other declaration states the tag in full rests on the
supervisor's source reading: the blind reviewers mostly could not determine it, for lack of
definitions. So these are five candidate annotation fixes. They are not gaps in the
mathematics, and they do not show that the mathematics is complete either. The practical harm
is the unmarked claim: `#stacks_tags` and the website list the conditional theorem as the tag,
and a reviewer moving code to `StacksCore` by tag could pick the wrong one.

| Tag | Declaration, under `StacksFrontier/AlgebraicGeometry/` | What it assumes beyond the tag | Source | Claude, blind | Astra, blind |
| --- | --- | --- | --- | --- | --- |
| 0D01 | `Space.exists_hilbertPresheafModel_isAlgebraicSpace`, `Quot/HilbertFunctorAlgebraicSpace.lean` | The Quot result (`N`, `halg`, `hlfp`: Stacks 09TU) and Hilb ≅ Quot (`e`, `he`: Stacks 0D00). The tag's own hypotheses are bound as `_hfp`, `_hsep`; the docstring says the deduction does not consume them. | falls short | falls short | falls short |
| 0GA1 | `Stacks.LocalCohomology.UniformityII.exists_pow_le_annihilator_tor_quotient_pow`, `LocalCohomology/BitUniformityII/UniformTorAnnihilation.lean` | `q₀ d c` and `hfilt`: for `i ≥ t` and `q ≥ q₀`, a family `F` of submodules of `Tor_i(M, I^q)` with `F 0 = ⊤`, `F d = ⊥` and `I^c • F k ≤ F (k+1)`. Its docstring: "the geometric input of the source's proof, which is not formalized here". | falls short | falls short | falls short |
| 072E | `Stacks.RelativeCech.exists_modulePushforwardSpectralSequenceData`, `Stacks/Sheaves/Cech/RelativeSpectralSequence/Modules.lean` | `hRightAdjoint` and nine instance hypotheses on Kan extensions, sheafification and enough injectives | falls short | falls short | falls short |
| 060S | `Space.isLocallyProjective_restrictToChartScheme_modulePullback`, `Spaces/LocallyProjectiveEtaleChart.lean` | `hsquare`, the identification of `(f^*G)` on a chart with the pullback of `G` on a chart, and `hqcX`, quasi-coherence of `f^*G`. Its docstring lists three "carried hypotheses"; the third, `hqcY`, is the tag's own quasi-coherence of `G`, asked on charts. The other theorem asks `G.IsQuasicoherentOnSite` instead and drops `hqcX` and `hsquare`. | falls short | falls short | falls short |
| 06FP | `Stack.hasPropertyOnSomeSmoothDiagram_comp_of_precomp`, `Stacks/SmoothLocalMorphismCompGeneral.lean` | Stability of the property under arbitrary base change. The tag's hypothesis gives only smooth base change. This one is a variant with different hypotheses, not an earlier draft. | differs | falls short | falls short |

The twins without those hypotheses: `..._of_isSeparated` (0D01), `..._blowup` (0GA1),
`nonempty_modulePushforwardSpectralSequenceData` (072E), `..._of_isQuasicoherentOnSite` (060S),
`hasPropertyOnSomeSmoothDiagram_comp` (06FP). The blind reviewers mostly could not confirm the
twins either way, for lack of definitions; that is a limit of the packets, not a finding. For
072E both conclusions are `Nonempty (ModulePushforwardSpectralSequenceData …)`; whether that
data type says what the tag says was not checked by anyone.

The 0D01 docstring also says 0D00 and 09TU are "carried as hypotheses because neither is in the
library". Both tags have carriers now. Whether those carriers supply exactly `N`, `halg`,
`hlfp`, `e`, `he` was not checked.

## B. Whole-tag claims with a restriction from the size of the site

Corrected after Astra's review. The first version said these declarations "need the index
category to be smaller than a cardinal". That was the supervisor misreading `IsSiteSmall`. Both
blind reviewers had read it correctly, and the supervisor's summary of them was wrong.

`Space.IsSiteSmall B S hS D` is a disjunction: the index category and its hom-sets are below
`B.cutoff.ord.cof`, or every transition map `D.map f` is a monomorphism.

| Tag | Declarations | What the statements cover |
| --- | --- | --- |
| 0827 | `Space.exists_isOpenSubspace_isQuasiCompactSpace_preimage_eq` (explicit bounds `hSize`, `hHomSize`) and `..._of_isSiteSmall`, both in `Spaces/Limits/DescendOpens.lean` | Systems below the bound, and systems of any size whose transitions are all monomorphisms. Not covered on the fixed site: a system above the bound with a transition that is not a monomorphism. The tag's situation allows affine transitions, which need not be monomorphisms. The Lean statements also drop quasi-compactness and quasi-separatedness of the stages, which is more general. No attribute comment. |
| 086V | `Space.pointTopology_limit` (explicit bounds) and `..._of_isSiteSmall`, in `Spaces/Limits/PointTopology.lean`; `Space.isHomeomorph_pointsLimitComparison`, in `Spaces/Limits/PointsLimitHomeomorph.lean` | The first two identify the topology only. The third gives the homeomorphism of `\|lim D\|` with `lim \|D i\|`, bijection included, under the explicit bounds and decency of the stages. So the tag's full statement is carried only below the bound. None has a comment. |

Open, and checked by nobody here: whether a change of site or a cofinal re-indexing recovers
the cases not covered, and whether the Stacks Project's own convention (a big site chosen to
contain what is in play) makes the bound part of the tag's meaning. Claude's blind reviews
treat it as a modelling choice; Astra's count it as a shortfall. Astra's engineering review
calls these two the strongest mathematical leads in this file, because the restriction
survives across every carrier of the tag.

The bound comes from how the library models the big fppf site; 219 files mention it (text
search, earlier in the day, not rechecked). Elsewhere the library records the same limit in the
attribute (the comment on 09TU says the statement "is false on the size-bounded site" for
arbitrary modules). Here it does not. How many tags this touches was not counted.

## C. Parts with no part comment

Tag 009F has four clauses. Four theorems each state one clause and a fifth declaration is the
construction of the map; all five carry `@[stacks 009F]` with no comment. Both blind reviewers
said each falls short alone and that together they state the tag. The index counts 1,727 tags
with several carriers of which some have no part comment, so this is likely common. It is a
labelling gap, not a mathematical one.

## D. Minor, source only

- **059J, universe.** `Module.Finite.tfae_piRightHom_surjective` quantifies its index sets and
  test modules over the universe of `M`; the tag says "every". Both blind reviewers saw it in
  the earlier round.
- **Stale docstrings.** 046J opens "conditional only on the fppf locality of separatedness" but
  has no such hypothesis. 08H8 says its third assertion "is not available in the library"; two
  declarations carry it. 02ZP and 04WK say the stackification of 02ZN is "not assembled in the
  tree yet"; 02ZN has a carrier. 0GVQ takes a reduction as data "since Stacks 0AIN ... is not
  available in this library"; 0AIN has three carriers.

## E. A tag left on a stand-in, with the real statement untagged (source only)

Tag 08CK: if `K ⊕ L` has tor amplitude in `[a, b]`, so do `K` and `L`.

- The only declaration that claims the whole tag is `Stacks.TorAmplitude.hasTorAmplitude_of_biprod`
  in `StacksFrontier/Topology/Sheaves/Cohomology/TorAmplitude/Defs.lean`. Its `derivedTensor` is an
  arbitrary bifunctor on `D(𝒪_X)` and `HasTorAmplitude` there is defined relative to it. Nothing in
  the statement ties it to the derived tensor product. The proof uses only that a functor
  preserves split monomorphisms.
- Its docstring and the module notes say the theorem assumes a comparison map, a left-derived-
  functor property and `a ≤ b` (`hab`). None of these is in the statement. The module notes also
  say that quantifying over an arbitrary bifunctor "would make the theorem a statement about
  *some* operation", which is what the statement does.
- The statement at the library's actual derived tensor product exists:
  `hasTorAmplitude_of_biprod` in `.../TorAmplitude/DirectSummands.lean`, line 131, with the
  predicate `HasTorAmplitude X`. It has no `@[stacks]` attribute.
- The two declarations that carry 08CK with part comments (`BiproductSum.lean`) state the
  converse, from the summands to the sum, which the tag does not contain.

So the theorem is true and the right statement is in the library, but the tag points at the
stand-in. The twins screen cannot see this: the correct twin is untagged. It came from a
different filter (`scripts/fidelity_sole.py`): of 75 whole-tag Frontier declarations whose
docstring says something is carried or taken as input, 55 are the only whole-tag carrier of
their tag. The supervisor read the 55 context lines and opened two in the source (08CK, 0H9F).
08CK is confirmed. 0H9F was not resolved, 0FZM was noted and not opened, and most of the 55 are
noise from the phrase match ("nothing is carried", "carried into itself"). Not put to the blind
reviewers.

The full run, later the same day, with all four docstring signals and whole-tag status taken
per tag from the index: 198 Frontier theorems are the only whole-tag carrier of their tag and
have a signal; 26 were set aside because the matched sentence denies the thing; the supervisor
read the other 173 as context lines (`work/sole-view.txt` in the session folder) and opened
eight in the source or the Stacks text.

| Tag | Why it was opened | What it is |
| --- | --- | --- |
| 08CK | "introduced here as hypotheses" | Confirmed, as above |
| 0EC2 | four binders named `_h…`, including the Leibniz rule | Not a defect. The proof uses them; the underscore is only a name |
| 0AVH | four `_h…` names | Not a defect. They are witnesses bound by `∃`, not hypotheses |
| 02Y8 | "the converse is not proved here" | Not a defect. The tag has no converse |
| 0H9F | "provided the two terms … are carried isomorphically" | Not a defect on the hypothesis: it is the tag's own. The conclusion was not compared |
| 0FZM | "the existential … is taken as an explicit hypothesis" | Not a defect. The tag's hypothesis is that existential |
| 01GM | three unused finiteness hypotheses | More general than the tag |
| 0E8S | "the side condition … is the gap in the source's proof" | A deliberate departure from the printed text. See section F |

So the search found one tag whose only whole-tag statement is a stand-in (08CK) and no tag
whose only statement silently assumes what it should prove.

Astra was asked to defeat the 08CK finding, with the whole of `Defs.lean` and the excerpt of
`DirectSummands.lean` pasted (`frontier/review-astra/defeat.answer.md`). All four points stand:
no `variable` line adds a hypothesis, the three things the docstring promises are absent, the
untagged theorem uses the library's own `(derTensor X).tensor`, and the two part-carriers go
the converse way. Its one correction is to the framing, and it is right: a theorem for every
bifunctor covers the real derived tensor product by specialization, so nothing mathematical is
missing and the tagged theorem is stronger than the tag, not weaker. In the README's terms it
is a "more general" statement carrying a bare attribute, with a docstring that describes
hypotheses it does not have. It should not be described as leaning on an assumption.

Limits: the filter sees only theorems
with a docstring, only the four phrase families, and only tags with exactly one whole-tag
carrier.

## F. Where the library says the Stacks Project itself is wrong

Found while reading the sole-carrier leads. `scripts/fidelity_errata.py` scans the docstring of
every tagged declaration, and the module docstring of every file that carries a tag, for a
claim that the source is wrong.

- 762 phrase hits in 531 files. Counting only the explicit words, about 80 tags have "erratum",
  "gap in the source" or "counterexample to …" attached (a few of these say that no erratum is
  needed), and 17 more have a typo or misprint only. The 399 hits of the looser kinds ("false
  as stated", "cannot be dropped") were not read.
- The documentation cites an `errata.md` with dated batches, the latest seen being 6 November
  2026, and calls some entries "approved". No such file is in the repository at the pinned
  commit, and the README and contributing guide do not mention one.
- In every such case the library's statement of the tag departs from the printed text on
  purpose, and usually names a counterexample it says is machine-checked.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project, and
the discovery is the library authors', not ours. If it is wrong, the library changed a theorem
and blamed the source, and its statement of that tag is a misformalization.

Fourteen were checked, chosen because the counterexample can be judged from the text. The
supervisor read each against the Stacks text at the pinned text commit (16 April 2026). Astra
was then asked to defeat each claim, without being told the supervisor's reading. The first
table was written before Astra's answer came back; the second is Astra's.

| Tag | What the library says is wrong | Supervisor's reading |
| --- | --- | --- |
| 0DHN (with 0DHL, 0DHM) | Cohomological descent for a proper hypercovering is printed for all of `D⁺(X_étale)`; it holds only for complexes with torsion cohomology sheaves | Stands, and it is substantive. Observed in the text: the proof of 0DHL cites 0DGU for every `K`, and 0DGU is stated only for torsion cohomology sheaves. The counterexample (a normal surface with a cusp, resolved by a cycle of rational curves, `ℚ` coefficients) is standard mathematics; the supervisor did not work it line by line |
| 0EZK | `f` submersive is not enough; it must be universally submersive | Stands: a false statement. The characteristic-2 counterexample was checked by hand (the node, the line minus a point, the double cover `z² + z + t² + t`) |
| 09RK | The conclusion that `j` is a regular immersion is false | Stands: a false statement. Counterexample checked by hand (`Spec k ⊔ Spec k[ε]`) |
| 0935 (1) | Sections over a quasi-compact object do not commute with arbitrary coproducts of sheaves of sets | Stands: false for any quasi-compact object that splits in two |
| 05UY | `p_*` does not commute with coequalizers | Stands: checked by hand on a presheaf topos, where `p_*E` is `U ↦ E^{u(U)}` |
| 0E8S | On a scheme with exactly one closed point both conditions can hold while `V` generates nothing | Stands: an edge case. `X = Spec k`, `V = 0` |
| 0C5H, 0BIC | False without quasi-compactness: infinitely many planes need infinitely many blowups | Stands as printed; neither statement says Noetherian or quasi-compact |
| 0CXX | Fails for the zero abelian variety | Stands: an edge case |
| 0DS6 | "Exactly one of" fails when both dimensions are infinite | Stands: an edge case |
| 0AEU | The hypothesis that `Z → X` is of finite presentation is missing | Plausible: the section's own opening says the result fails without a finitely generated ideal. Counterexample not checked |
| 0B9A | False at `d = 1` without separatedness | Plausible. Not fully checked |
| 0EFI, 0GEJ | A sign condition on `s`, `d`; an index `a + r` printed as `a + 1` | Not checked by the supervisor |

Astra's attack (brief, exact prompt and answer in `frontier/review-astra/`, files `DEFEAT-BRIEF.md`
and `defeat.*`). It was told to defeat each claim and to say what it could not check. It had
only pasted text: the Stacks statement, the opening of the section, and excerpts of the
library's documentation.

| Tag | Astra's verdict | What it added, and what the supervisor checked of that |
| --- | --- | --- |
| 0DHN | Stands: false for unrestricted coefficients | Worked the cusp example through a Mayer–Vietoris sequence on the Čech nerve: `H¹(E, ℚ)` injects into what descent would identify with `H²(X, ℚ) = 0`. Notes that a torsion-only citation alone would show only a gap in the proof. Uses, from memory, the vanishing of higher étale cohomology of `ℚ` on a normal scheme |
| 0EZK | Stands: false for plain submersivity | Same computation as the supervisor's, done independently: the equation factors as `(z + t)(z + t + 1)` |
| 09RK | Stands: false for `j` | Agrees with the supervisor's check |
| 0935 (1) | Stands | Its own witness: the two-point discrete space, where the coproduct of two terminal sheaves has four sections and the coproduct of the section sets has two. Avoids any convention about the empty cover |
| 05UY | Stands | Its own computation on presheaves on the parallel pair: three classes against one |
| 0E8S | Stands | A stronger witness than the supervisor's: `X = Spec k[t]/(t²)`, `V = k·t`. So the failure does not depend on `V = 0`. Checked by the supervisor |
| 0C5H | Stands | Notes that the definition of "regular" is not in the paste |
| 0BIC | Stands, for two separate reasons | Besides the infinite union: on two planes, `Z` may be a whole component, which is a "proper closed subscheme" and can never become a Cartier divisor |
| 0CXX | Stands for the lemma as a standalone statement | The section's own construction assumes `A(k)` is not torsion, which excludes the zero variety; what fails is the lemma's wording and the parenthetical "this always holds". Checked against the section text: correct |
| 0DS6 | Cannot be decided from the paste | The arithmetic objection is valid, but the paste had no geometric example with both dimensions infinite. Astra named the example that would settle it: an affine line over an irreducible infinite-dimensional base with the listed properties. The library has exactly that (`𝔸¹` over a localization of the polynomial ring over Nagata's infinite-dimensional ring, in `DimensionSchemeTheoreticImageCounterexample0DS6.lean`), which the supervisor's paste left out. So this one stands on the library's example, which neither of us verified |
| 0AEU | Stands | Its own counterexample, not the library's: `A = k[x₁, x₂, …]/(xᵢ²)`, `I = (xᵢ)`, `N` the colimit of `A` under multiplication by `x₁, x₂, …`, `B = A ⊕ N`. Checked by the supervisor step by step: `N` is flat and nonzero, `IN = N`, `B/IB = A/I`, and the counit `B ⊗_A B → B` is not injective |
| 0B9A | Stands: false in degree one | An argument through sections over thickened points and `k[[t]]`. Not checked by the supervisor |
| 0EFI | Stands, and it finds a second error | A semilocal example with `s = 1`, `d = −1`; separately, the printed arrow `RΓ_{J'}(M) → RΓ_{J₀}(M)` points the wrong way for `J' ⊂ J₀`. Not checked by the supervisor |
| 0GEJ | Stands: the index is wrong | A Koszul computation on `x, y` at `a = 1`. Not checked by the supervisor |

Thirteen of fourteen survived a reader instructed to break them, several on a counterexample
Astra built itself. The fourteenth was undecided only for want of material the supervisor did
not paste. No claim failed.

### 0DHL to 0DHN, checked again on 25 November

Justin supplied a further argument for 0DHL, written by another model: for the Čech nerve of
the blowup, the map on degree-two cohomology with `ℚ` coefficients is `0 → ℚ`, computed through
the spectral sequence `E₁^{p,q} = H^q(U_p, ℚ) ⇒ H^{p+q}(U_•, ℚ)`, where the class
`pr₁^*α − pr₂^*α` in `H¹(U₁, ℚ)` survives to `E₂^{1,1}`. The supervisor went through it and
through the library's own version, which the first paste to Astra had not included.

- The library's example (docstring of the 0DHL declaration, in
  `Spaces/SimplicialSpaces/ProperHypercoveringDerivedDescent.lean`): `k` algebraically closed
  of characteristic not 2, `f = y²z − x³ − x²z + z⁴`, `X` the strict henselization of
  `k[x, y, z]/(f)` at the origin, `Y → X` the blowup of the closed point, `U` its Čech nerve.
- Checked by hand: in all three charts the blowup is regular (the strict transform in the
  chart `z = 1` is `y² − x³ − x² + z`), and the exceptional curve is the nodal cubic.
  `H¹` of the nodal cubic with `ℚ` coefficients is `ℚ`, from the normalization sequence.
  `H²(X, ℚ) = 0` needs nothing about normality here: `X` is strictly henselian local, so
  global sections are exact.
- The pasted argument holds. Two steps it leaves implicit were filled in: `H¹(E × E, ℚ) = ℚ²`
  (computed from the normalization `ℙ¹ × ℙ¹`, since no Künneth formula or proper base change
  is available for `ℚ`), and that nothing can kill `E₂^{1,1}`, because every `U_p` is
  connected and so the row `q = 0` is exact in positive degrees.
- The library and Astra get the same group without the product: the part of the nerve over
  the closed point is the Čech nerve of a map with a section, so it contributes only `ℚ` in
  degree zero, and `H¹(E, ℚ)` injects into `H²(U_•, ℚ)`.

So three derivations agree that 0DHL, 0DHM and 0DHN are false as printed for `ℚ`. All three
are arguments on paper. No Lean theorem in the library refutes the printed statement (searched
by name for `not_…` theorems about hypercoverings or descent; none found), unlike most of the
other claimed errata. Taken from general knowledge and not from a Stacks tag: `H¹(Y, ℚ) = 0`
for a normal connected scheme.

A labelling slip found on the way, of the section A kind: the declaration for 0DHM,
`AlgebraicGeometry.Space.derivedGlobalSectionsIsoOfIsProperHypercovering`, carries a bare
`@[stacks 0DHM]`, though its statement has the torsion hypothesis the printed tag lacks and its
docstring says "corrected statement". Its neighbours for 0DHL and 0DHN say so in the attribute
comment. The same holds for 0DHP
(`AlgebraicGeometry.BigPHSpaceSite.phHypercoveringEtaleSpectralSequenceOfTorsion`): torsion
hypothesis in the statement, "corrected form" in the docstring, bare attribute.

**The full review.** At Justin's request this example was then gone through line by line:
`frontier/REVIEW-0DHL.md`. Ten steps, each marked with what it rests on; the geometry checked
by computer algebra (`scripts/check_0DHL_example.py`, 26 checks, all pass); 25 Stacks
statements printed from the pinned text and compared with the use made of them. It reaches the
nonzero class in `H²(U, ℚ)` without computing `H¹(E × E, ℚ)`.

Astra then refereed the write-up line by line (`frontier/review-astra/review-0DHL.*`). Its
verdict: the counterexample is sound, and no reading of the definitions rescues the printed
statement. It found three places where the draft asserted more than it had shown (the
finiteness of the normalization map, the identification of a cokernel, and the claim about
0DHP) and one overstatement. Each was checked, each was a real gap, and each is now filled;
the table is in section 7 of the review. The 0DHP gap was closed by reading its printed proof,
which is "Immediate consequence of Lemmas [0DHM] and [09WJ]". So four printed statements fall
together: 0DHL, 0DHM, 0DHN, 0DHP.

What the exercise says about the earlier results: on the one example taken apart, the quick
verdict was right and the reasons given for it were right. The quick pass had also asserted
`H²(U, ℚ) = ℚ` on the strength of the docstring; the full review shows that the refutation
needs only `≠ 0`, and that the equality rests on a further fact (`H²(Y, ℚ) = 0`) that nobody
had written down.

### Two more full reviews: 0B9A and 0EFI

Done at Justin's go-ahead on 25 November, and chosen from the least certain of the fourteen
quick verdicts: for both, only Astra had done the mathematics. Each was written out step by
step by the supervisor and then refereed by Astra, which was told to treat the write-up as a
stranger's.

| Tag | Review | What the quick verdict was | After the full review and the referee report |
| --- | --- | --- | --- |
| 0DHL | `frontier/REVIEW-0DHL.md` | Stands, substantive; supervisor had not worked it line by line | Stands. Referee found three gaps in the write-up, all filled. Four printed statements fall together |
| 0B9A | `frontier/REVIEW-0B9A.md` | Supervisor: "plausible, not fully checked". Astra: stands | Stands. False exactly at `d = 1`. Referee marked every step "holds"; wording fixes only |
| 0EFI | `frontier/REVIEW-0EFI.md` | Supervisor: not checked. Astra: stands | Stands. False for negative `d`. Referee found one unargued claim (the repair), three overstatements, and a further slip in the printed proof |

What each review established beyond the verdict:

- **0B9A.** The degree-one Hilbert functor of the line with doubled origin has an element over
  every thickened point and none over the formal disc, so no scheme represents it. The
  printed proof fails in a footnote that asks for an affine open around up to `d + 1` points.
  For `d ≥ 2` the hypothesis itself forces `X → S` to be separated, so only `d = 1` is
  affected, and "separated if `d = 1`" is the right correction. The argument is different
  from the library's and uses only that a scheme has affine opens.
- **0EFI.** On the ring of functions near two points of a line, with `s = 1` and `d = −1`, the
  four hypotheses hold and the first local cohomology has zero annihilator. The printed proof
  turns "`> d + s`" into "`> s`", which needs `d ≥ 0`. The printed arrow is also reversed.
  The case `s ≤ 0` holds with no hypotheses, by an argument Astra supplied and the supervisor
  checked. Astra also found a second, repairable slip in the printed proof (its "Claim I"
  needs a dense subfamily, not merely an infinite one), which neither the library's excerpt
  nor the review had mentioned.

Across the three: no quick verdict was overturned. Every referee report found something
wrong with the write-up, and none found anything wrong with the conclusion. The kinds of
error differ: a missing hypothesis that changes a theorem (0DHL), an edge case in one
parameter value (0B9A at `d = 1`), and a parameter range stated too widely (0EFI). The
library's corrections of 0DHL, 0DHN, 0EFI and 0B9A are recorded in their attribute comments
(read in the source for the last two); 0DHM and 0DHP are not. For 0B9A the library also has
a generalisation asking for the affine-open condition at `max d 2` points, which matches what
the review found about `d ≥ 2`.

Still true of all three: nothing is compiled in Lean by us, no human mathematician has read
them, and both models read the same pasted text.

Is the Stacks Project aware? Two checks on 24 November:

- The public tag pages for 0DHL, 0DHN, 0EZK and 09RK were fetched. All four still show the
  statement as printed, and each has no comments.
- The Stacks Project's public repository was fetched. Its newest commit is `a04446e5` of 28
  July 2026. At that commit 0EZK, 09RK, 05UY, 0E8S and 0CXX read exactly as at our pinned
  commit, and `spaces-simplicial.tex` (0DHL to 0DHN) and `sites-modules.tex` (0935) have not
  changed at all since 16 April.

So as far as the public record shows, these have not reached the textbook. Not checked: the
Stacks Project's issue tracker and email reports, and what the library's word "approved"
refers to.

What this changes. This is the first place in the whole effort where a wrong statement turns
up, and it is in the textbook, found by the library's authors. For our own question it gives a
sharper target than labels: every claimed erratum is a point where the library's theorem is
not the printed one, so each is worth an independent check, and a claim that fails is a real
misformalization. None of the fourteen failed, under the supervisor's reading or under Astra's
attack. That is a sample chosen for being easy to judge, not a draw: about 66 further tags with
an explicit claim, and the 399 looser hits, are unread.

What it does not show: that the library's corrected statements are right, or that its
counterexamples compile. We checked the claims about the textbook, by reading and by hand.

## G. The overnight pass on the claimed errata (early on 25 November)

Run while Justin slept, with no outward action. Scripts: `fidelity_errata_upstream.py`,
`fidelity_errata_labels.py`, `fidelity_errata_batches.py`, `fidelity_errata_tabulate.py`.
Packets, reviews and the verdict table are in `frontier/errata-pass/`.

**Has anything moved.** Axiom's library head is still `f56a316d` (18 November); no errata file
has appeared. The Stacks text at its newest commit (`a04446e5`, 28 July 2026) is unchanged in
168 of 172 statements the library says are wrong. One was reworded (0C1R). Three were not
located by the extractor (05ZJ, 06UM, 0B5B). Only statements were compared, not proofs.

**How many claims there are.** The first scan missed the wording of 0DHM and 0DHP ("corrected
statement", "as printed"). With that wording added: 1,031 phrase hits in 586 files, and 159
tags with a substantive claim attached, up from 80. This count is still by phrase.

**Corrected statements with a bare tag.** Where a tagged declaration's own docstring says it
departs from the printed statement, the library records that in the attribute comment for 125
declarations and leaves the attribute bare for 19. Read as docstrings: 15 are real (01YL, 02S5,
05L4, 07US, 07UT, 0833, 08E5, 0C6S, 0DHM, 0DHP, 0E8S, 0EF6, 0F06, 0FGR, 0GV6); one is the
site-size convention (084Y); three are not corrections of the source (0AJI, 0CJY, 0GRF). The
printed statements of 01YL, 07UT, 0EF6 and 0F06 were read and do lack the added hypothesis;
0DHM, 0DHP and 0E8S were read in full earlier. The other eight were judged from the docstring
alone.

**Two-model pass on 66 claims.** These are the tags of the first list of 80 that had not been
checked. Five packets; an isolated Claude session and an isolated Astra session each got the
same packet and the same brief (attack the claim; verdict, kind, reasons). Ten reviews, none
failed.

| Outcome | Count | Tags |
| --- | --- | --- |
| Both: the claim stands | 38 | see `errata-pass/verdicts.md` |
| Both: the excerpts make no claim about this tag (the remark concerns a neighbour) | 20 | 04G8, 05HX, 05HZ, 06ZH, 07IM, 08RF, 08RG, 09CE, 09R5, 09TU, 0A3H, 0AFD, 0AFJ, 0BBJ, 0C6R, 0CD1, 0CZM, 0CZN, 0EZY, 0GIC |
| Both: the claim fails | 2 | 0DMY, 08K6 |
| One stands, one fails | 1 | 0DZ2 |
| One stands, one undecided for lack of material | 4 | 053V, 0G8C, 0GVN (Claude stands); 0E30 (Astra stands) |
| One stands, one says the claim is not made about this tag | 1 | 0DS4 |

So 46 of the 66 are claims, and 38 of those survived both attackers. With the fourteen done
earlier: 60 claims examined, 52 standing under two models, 2 failing, 6 open. (After the 0DZ2
resolution below: 53 standing, 2 failing, 5 open. After the resolution round at the end of this
section: 58 standing, 2 failing, none open.)

The supervisor read the answers for the eight that needed a reader:

- **0DMY fails, and the supervisor agrees.** Printed clause (7) is "if `X` is geometrically
  reduced and connected, then `A = k`". The library reads "geometrically" as governing only
  "reduced", gives `Spec ℚ(i)` as a counterexample, and records an erratum. With the adverb
  governing both adjectives, (7) follows at once from the lemma's own clauses (4) and (5). The
  library's theorem (with geometric connectedness) is the intended one. What is wrong is the
  erratum, not the formalization.
- **08K6 fails, and the supervisor agrees.** The library adds a bound on the size of `F` and
  calls its absence a "Stacks erratum". Both models: `Hom(F, G)` is always a relative affine
  scheme (Astra's example: `Spec k[x_i : i ∈ I]`); it can only be too large for a fixed site,
  and the Stacks Project's conventions let the site grow. For the neighbouring 09TU the
  library's own documentation says the source "avoids this". So the bound is an artifact of
  the library's fixed-size site, of the same kind as section B, and here it is attributed to
  the source.
- **0DZ2: Astra's "fails" does not hold; the claim rests on one model's counterexample.**
  Astra read "cartesian squares" of rings literally, as pullbacks, under which the lemma is
  true. The printed proof works with `IP` and resolves it as `P ⊗_A F_•`, which is the
  base-change meaning, the library's reading. Under that reading the isolated Claude session
  built a counterexample for `I³ = 0`; the printed proof's "by induction ... details omitted"
  is the step in question. The supervisor has not verified the counterexample. This is the
  best candidate for a full review or for a third model.

  **Resolved later the same day: the claim stands.** Full review in
  `frontier/REVIEW-0DZ2.md`. The supervisor worked the example through with an explicit
  parameter (`c = t(s+t+1)` over `F₂[s,t]/(st(s+t+1))`, `I³ = 0`, `M` cyclic) and machine
  checks. The resolution packet (printed proof, both earlier answers unnamed, the example in
  nine steps without the explicit parameter) went to Astra and to the new third model, Gemini
  4 Carbon. Both found all nine steps correct, both produced an explicit parameter of their
  own (Astra's differs from the supervisor's by `℘(t)`; Carbon's is the same element), and
  both named the same failing sentence of the printed proof. Astra withdrew its earlier
  verdict: its argument proves a true statement under a reading the source does not intend.
  Carbon also caught an error in the packet (the supervisor had written the pullback squares
  the wrong way round). In a separate blind run, given only what the first two readers had,
  Carbon reached "stands" on its own, proved the lemma under the literal reading and set that
  reading aside, and built a second counterexample unrelated to the first (a nodal cubic with
  an étale neighbourhood in place of a localization); the supervisor checked it. So 0DZ2 moves
  from open to standing, on two examples, and it is now the fourth claim with a full review.
  29 machine checks in all.
- **0DS4.** Both models agree the example defeats the printed statement (a missing
  quasi-compactness hypothesis). They differ only on whether the excerpts say so.
- **053V, 0G8C, 0GVN, 0E30.** One model could not decide because a statement it needed was not
  pasted (053U; the source's sign conventions; the size conventions; the printed proof and
  0E2N). Not adjudicated.

What this pass adds: the first two claimed errata that do not hold up, both found by both
models independently. Neither is a wrong theorem in the library. One is a misreading of an
English sentence; the other is the fixed-site limitation of section B wearing the label
"Stacks erratum".

Not done: the 76 tags found only by the wider wording; the eight bare-tag cases judged from
docstrings; any check of the 38 "stands" beyond the two models' answers.

**Resolution round on the five still open (later on 25 November).** Full record:
`frontier/resolve-pass/RESULTS.md`. Each of 053V, 0DS4, 0E30, 0G8C, 0GVN got a packet with the
text the first round lacked (printed proof, cited statements, uncut library documentation) and
both first-round answers unnamed, and went to Astra and to Gemini 4 Carbon.

| Tag | Astra | Carbon | Supervisor's own check | Outcome |
| --- | --- | --- | --- | --- |
| 053V | stands | stands | example checked by hand against 053U | stands (edge case: both points in one fibre) |
| 0DS4 | stands | stands | printed statement read; explicit example checked by hand | stands (quasi-compactness missing) |
| 0E30 | stands | stands | printed proof and 0E2N read; Tor count checked | stands (gap in the proof; statement true) |
| 0G8C | stands | first run cut off by quota; second run, narrowed to the sign, stands | source's sign rule read; chase not redone (a chase through sign conventions) | stands under two models; least certain |
| 0GVN | stands | stands (rerun after the quota reset) | 0AIM and 0AIS read; counting step checked | stands (size condition is the source's own) |

All five open verdicts had been caused by text missing from the first packets. Totals for the
60 claims: 58 standing, 2 failing, none open.

Two things found on the way:

- **053U, a claim neither scan had found.** The lemma under 053V is itself false when both
  points lie in one fibre: the set it calls dense is a single point. The library says so in an
  attribute comment ("a gap in the source's statement") and proves the exact range. The scan's
  patterns do not match that wording, so the count of 159 matched tags is not complete (nor
  is it a count of claims: 20 of the first 66 matched tags were not claims). The
  supervisor checked the example. A 61st claim, standing. A scan of all 28,970 attribute
  comments (`scripts/fidelity_errata_attrs.py`, output in `frontier/screens/errata-attrs.jsonl`)
  then found 31 tags, 053U among them, whose comment matches a claim pattern and which the
  docstring scan had not listed. They are leads; only 053U has been read.
- **0GVN is not the same kind of thing as 08K6.** Both are about size. For 08K6 the source
  has no size condition and the library's fixed site creates one. For 0GVN the source's own
  definition (0AIM, with remark 0AIS) carries a size condition, and the printed lemma does not
  check it.

## H. The second pass on the claimed errata, with controls (25 November 2026)

Full record: `frontier/errata-pass-2/RESULTS.md`. Written by the supervisor session that ran
it. This section is new; the sections above are as they were, so where they say that about
106 flagged tags are unread, read this section instead.

**What it covered.** The 105 flagged tags no pass had read: 75 from the wider wording of the
docstring scan and 30 found only in attribute comments (computed:
`scripts/fidelity_errata_unread.py`). Three of them (0DHL, 0DHM, 0DHP) already had a full
review and were used as controls. One claim was found on the way and added (053I, made in a
docstring filed under 0BBJ, about a tag no declaration carries). So 103 live items.

**The instrument.** Ten packets of the first pass's shape, each with three unmarked controls:
a genuine erratum from `frontier/ERRATA-LIST.md` at level A or B, a known non-claim confirmed
by reading the library's text, and a made-up claim against a tag the library formalizes as
printed. Two blind readers at extra-high effort: the isolated Claude arm on `claude-opus-5-5`
(the first pass used `claude-mythos-5-2`, so the passes differ in instrument) and Astra. Then
a resolution round for thirteen items, a helper session per batch that checked the
mathematics with scripts where it could, and adjudication by the supervisor.

**Controls.** Both readers passed all 30: ten genuine errata stood, ten non-claims were
called non-claims, and ten made-up claims were rejected with the planted flaw named. This
shows the readers do not agree with whatever the documentation says and do not attack
everything. It does not show where their limit is, since nothing was missed; the made-up
claims were all elementary, and none was of the kind that fails in practice (a misread
sentence, a convention). The first pass's 66 verdicts still have no controls behind them.

**Verdicts on the 103.**

| Verdict | Count | |
| --- | --- | --- |
| The claim stands | 72 | 62 false statements or missing hypotheses, 2 gaps in a printed proof with the statement true (07FH, 0CNZ), 8 misprints |
| The claim fails | 5 | 05ZT, 07SR, 081V, 0FIF, 0GKK |
| Not a claim against the tag | 26 | the remark concerns a neighbour, or records an omission the source itself declares |
| Open | 0 | |

Status of the 72: (on paper: Opus reader; agreed: Astra, separately, from the same packet;
refereed: helper) for 66, and (refereed) only for the six that needed a resolution round.
48 have at least one piece (computed: `scripts/errata2_checks/check_<TAG>.py`, by the helper;
rerun: supervisor). The supervisor worked the mathematics for five and otherwise read the
record. Thirteen are marked less certain. About a dozen are degenerate edge cases (the empty
scheme, the zero module, dimension zero, `d = 0`).

**The five that fail.** In each the library's theorem is true; what fails is the note saying
the Stacks text is wrong.

- 05ZT, 07SR, 081V: a size bound presented as a correction. The Conventions section of each
  chapter says "all rings $A$ considered have the property that $\Spec(A)$ is (isomorphic) to
  an object of this big site" (read: the three chapters at `a5811b23`, by the supervisor),
  which excludes each counterexample. The 08K6 pattern, now four times. For 07SR and 081V the
  library's own text half concedes it.
- 0FIF: the printed `γ(ch(α))` is called ill-typed; the printed proof spells it out as
  `γ` of `ch(α) ∩ [X]` with rational coefficients (read: by the supervisor).
- 0GKK: a sign is said to be wrong in a statement that only asserts a distinguished triangle
  exists and names no maps (read: by the supervisor).

With 0DMY and 08K6 that is seven failed claims out of 138 examined, of two kinds only: a size
convention (4) and a reading (3).

**The hardest item.** 0EJA, a lemma on algebraization: the library says the "if" direction is
false without a catenary hypothesis and gives a pinched non-catenary ring. Both readers were
undecided twice for want of text; with the construction pasted both said it stands, and the
helper checked the ideal arithmetic by script. The supervisor read that the printed proof
uses 0EIY(5), which is stated for catenary rings, and did not work the counterexample. It
stands on the record and is the first candidate for a full review.

**What this adds about the instrument.**

- All eight open items were again caused by text the packet lacked.
- A resolution round can agree on a wrong verdict. For 0GQ1 both resolution readers said
  "stands, proof gap" from a packet that lacked the remark the printed proof points to; with
  the remark pasted both said it is not a claim.
- A quarter of the flagged tags are not claims (26 of 102; 20 of 66 in the first pass).
- The helper step found things neither reader could: the deciding definitions and
  conventions, and that one "typo" (0EH0) is a missing hypothesis.

**Questions left for Justin** (framed in RESULTS.md): whether "ideal sheaf" in 0AIV and 0AIW
means any sheaf of ideals, on which those two verdicts turn; whether the three size items
are failed claims or not claims at all; whether to tell Axiom about the five; how to weigh
the edge cases; and a full review of 0EJA before any outward use.

**Totals.** 131 claims stand and 7 do not (`frontier/ERRATA-LIST.md`, regenerated). Nothing
was compiled, no mathematician has read it, and nothing was sent to anyone.

## The screen that found section A, and how it did

`scripts/fidelity_twins.py` pairs theorems that claim the same whole tag, have the same
conclusion text and differ in the number of explicit binder groups. It flagged 33 pairs on 32
tags; in 16 of the 33 each side has a group the other lacks, so "more" and "fewer" say nothing
about which is stronger (06FP is one of these). All 32 tags were put to both blind reviewers.
Results by tag:

| Outcome | Count | Tags |
| --- | --- | --- |
| Both reviewers: an unmarked shortfall in a whole-tag declaration | 8 | 0D01, 0GA1, 072E, 060S, 06FP (section A); 0827, 086V (B); 009F (C) |
| Both: a shortfall that the attribute comment already declares | 1 | 0BLM |
| The reviewers differ | 3 | 0D3A (Claude: a fibre hypothesis stronger in form; Astra: states it). 05VB (Astra: sheafification instances; Claude: states it). 03FX (Astra: the site bound, on all three declarations; Claude: the two whole-tag ones state it, and the third, which has a comment, names a part the tag does not have) |
| Both: every declaration states what its attribute advertises, the whole tag or the named part (for 0A3M two carriers claim only named cases, and Claude's verdict was conditional on an unseen `IsCoherent`) | 11 | 01XC, 01XD, 05B3, 08E2, 09MW, 0A3M, 0B7K, 0BDD, 0C1I, 0DN2, 0EKS |
| One says states it, the other cannot determine | 6 | 023M, 03RJ, 08B0, 096T, 0AQU, 0EKT |
| Both cannot determine the whole-tag declarations; no shortfall raised | 2 | 0803, 0EY1 |
| One flags a shortfall, the other cannot determine | 1 | 0GBD (Claude: one whole-tag declaration also asks that the property be invariant under isomorphisms of source and target, `hsrc` and `htgt`, which the tag's text presupposes without saying; Astra: cannot determine any of the three) |

Five of the 32 selected tags went to section A. That is a count, not a rate of anything: the
screen was written around 0D01, which is one of its five. On the 11 tags in the fourth row
neither reviewer raised a shortfall. The supervisor had judged nine of
those eleven beforehand, from the screen's output or the source, to be one statement written
twice (01XC, 01XD, 05B3, 08E2, 09MW, 0B7K, 0C1I, 0DN2, 0EKS).

Where the two models differ: Astra counts the site-size bound and sheafification instances as
falling short and more often answers "cannot determine"; Claude treats those as modelling
choices and more often commits to "states it" conditional on unseen definitions. On the eight
cases above they agree.

## The twelve randomly drawn Frontier tags: no defect claimed

Both models, top effort, blind, tag-level question, after two rounds of builder fixes:

| Outcome | Tags |
| --- | --- |
| acceptable / acceptable | 02IG, 0314, 01YD, 04MQ, 0EVP, 059J (with the universe note), 05DG, 05EN |
| Astra acceptable, Claude cannot determine | 09UF |
| Claude acceptable, Astra cannot determine | 09J5, 09KU |
| both cannot determine | 07F4 |

The twelve and the thirty-two cannot be compared, and an earlier version of this file compared
them. The twelve were asked whether the declarations together state the tag; the thirty-two
were asked about each declaration. A conditional helper beside a full theorem passes the first
question and fails the second. The twelve were also drawn by the old rule (one file, one
theorem, no part comment), and only eight of them got two "acceptable" verdicts.

## What the whole pass amounts to

- Five candidate annotation fixes (A), one tag left on a stand-in (E), one tag split into
  unmarked parts (C), and two tags whose statements are restricted by the size of the site (B).
- No statement in the library shown to be false or vacuous. No tag shown to be claimed and not
  proved. The full sole-carrier search (173 leads read) found none either.
- Wrong statements did turn up, in the textbook: the library documents about 80 claimed errors
  in the Stacks Project (F). Fourteen were checked and none of the claims failed. These are the
  library authors' discoveries. As far as the public record shows they have not reached the
  Stacks Project.
- Nothing in the record shows that two model families found a mathematical defect that one
  reader would have missed. The one place where a second reader changed the record is the
  other way round: Astra's open review caught the supervisor misreporting section B.
- The second reader did more on the textbook claims (F), where the question is mathematics and
  needs no Lean definitions: Astra built counterexamples of its own (0AEU, 0935, 05UY), a
  stronger one than the supervisor's (0E8S), a second failure in 0BIC, and a correction to how
  08CK should be described. Told to attack, it attacked.
- The instrument's clearest success is on itself: showing all carriers and Mathlib
  registrations removed two false accusations against the library (F4, D1).

Astra's review of the approach, and what was changed because of it, is in
`frontier/review-astra/` and in `ENGINEERING.md`.

## Not done

- No Lean build. Every reading here is reading. A proof that depends on `sorryAx` looks the
  same as any other in a statement-only packet.
- Section B was not counted across the library, and section C was looked at on one tag.
- The sole-carrier filter has now been run on all four docstring signals. 165 of its 173 leads
  were read only as a context line.
- About 66 tags with an explicit claimed erratum, and 399 looser hits, are unread. Nobody here
  checked the library's corrected statements or compiled its counterexamples.
- Whether the Stacks Project or the library's authors already have these in hand was checked
  only on the public tag pages and the public text repository.
- The packets in `frontier/` were built before the builder fixes that followed Astra's review
  (footer wording, the "machine-checked" sentence, carriers that could not be located). They
  were not rebuilt.
- Dropped: the nine-packet smoke test belongs to the old packet builder, which is no longer
  used.
- 009F, 059J, the stale docstrings in section D and the 219-file count were not checked by
  anyone but the supervisor.
- Nothing has been reported to the maintainers.
