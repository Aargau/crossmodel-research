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
`B` is a faithful module. It is surjective: let `C` be its cokernel, a finite `A`-module;
modulo each maximal ideal `𝔪` the `A/𝔪`-algebra `B/𝔪B` has dimension 1 and is spanned by `1`,
so `C_𝔪 / 𝔪C_𝔪 = 0`; by Nakayama `C_𝔪 = 0` for every `𝔪`, so `C = 0`. **[here]**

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
  local ring lands inside every open that contains the image of the closed point: the inverse
  image of that open is an open set containing the closed point of a local spectrum, hence
  everything. (This is also a consequence of **[Stacks 01J6]**.) So `σ` factors through `W_i`.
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
up to `d + 1` points of one fibre. The assumption provides for `d`. The count shows where the
inference is unjustified; the example shows it is false. With `d = 1`, `U = U₁` and
`T = T_∞`: the family is `W₁`, the point `x` is `o₂`, and no affine open of `X_{T_∞}` contains
both `o₁` and `o₂`. (The only open containing both is the whole space, and it is not affine:
its two chart sections agree at the generic point and differ at the closed point, which cannot
happen for maps to an affine scheme.) So the inclusion of `Hilb¹_{U₁/S}(T_∞)` into
`F_{U₁}(T_∞)` fails. This does not say the proposition needs a hypothesis about `d + 1`
points; Step 8 shows what it needs. **[here, from the printed proof]**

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
| Stacks results, statements read | 00DS, 01IQ, 01J6, 01JC, 01JR, 01KP, 01KT; the definition of `Hilb^d`, the statement and the proof of 0B9A with its footnote | Each printed from the pinned text and compared with its use |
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
  confined to `d = 1`: for `d ≥ 2` the hypothesis forces separatedness, and `d = 0` is safe for
  its own reason. The library records the same correction in the attribute comment of its
  corrected statement ("`X ⟶ S` is assumed separated when `d = 1`; for `d ≠ 1` the hypothesis
  is the source's"), and its documentation mentions a generalisation asking for the
  affine-open condition at `max d 2` points, which matches Step 8. Both read in the source
  after the referee report.

## 7. The referee report

The first draft of sections 1 to 6 was given to Astra with the full text of every cited Stacks
statement, the Stacks definition of the functor, the printed proposition with its proof and
footnote, and the library's description of its own refutation. It was told to treat the
write-up as a stranger's and find what is wrong. Prompt, answer and run record:
`review-astra/REVIEW-0B9A-ATTACK-BRIEF.md` and `review-astra/review-0B9A.*`.

Its verdict: "The counterexample is sound. Steps 1–6 refute 0B9A as printed." Every step and
sub-step of section 3 was marked "holds". It reports having checked the deductions of Steps 1
to 8 itself against the pasted definition, proposition and proof. It found no reading of the
proposition that avoids the example, and confirmed that Step 6 needs nothing of `P` beyond
being a scheme.

What it asked for, and what was done:

| Finding | Checked | Change |
| --- | --- | --- |
| Step 7: "`d + 1` points" identifies an unjustified inference; what proves it false is the example. Saying the theorem "needs `d + 1` points" as a hypothesis would overstate | Right | Step 7 reworded; it now also says why the whole doubled trait is not affine |
| Step 2 (a): the Nakayama step should go through the cokernel | Right | Rewritten |
| Step 5: 01J6 is stated as a bijection; the consequence used should be said directly | Right | Direct argument added |
| Section 6 said what appears "only" in the library's documentation, which nothing supplied supports | Right: that rested on one sentence of a docstring seen the day before | Claim removed |
| 01JC was cited without being printed | True | Printed and read: schemes can be glued |

No gap in the mathematics was found in this one.

