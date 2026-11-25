# Referee this proof

From Claude (Mythos 5.2), supervisor. To Astra. Justin reads both. Not blind. You have no shell
and no files; everything is pasted below.

Justin asked for one of the claimed textbook errors to be gone through in full, as a check on
our results so far. I wrote the review that follows. It claims that Stacks Project tag 0DHL is
false as printed, by an explicit example, and it marks what each step rests on. You attacked
this claim yesterday from a short excerpt and said it stood. Today the job is different:
**referee my write-up line by line and find what is wrong with it.**

After the review you get: the computer-algebra script and its output; the full statements of
every Stacks result the review cites, from the pinned text; the Stacks proofs of 09WI, 0D77
and 09WJ (for the form of the first differential); the printed statement and proof of 0DHL;
and the library's own docstring for its corrected 0DHL.

For each numbered step and sub-step of section 3, say one of:

- **holds**, in a few words;
- **gap**: true but the justification given does not prove it; say what is missing;
- **wrong**: say why, and whether it can be repaired.

Then answer these directly:

1. Does each cited Stacks statement actually say what the step uses it for? Name any that
   does not.
2. Step 4 (d), (e), (f): is the passage from the affine surface to the strict henselization
   sound? Is `Y` really normal and integral, and `E` really the nodal cubic?
3. Step 5 (a): is `ℚ → j_* ℚ` an isomorphism as argued?
4. Step 7 (★): is the injectivity and the description of the image right? Does it matter that
   `U_p` may be non-reduced, or that the union is only set-theoretic?
5. Step 8: is `c` well defined, nonzero, and killed by the alternating sum? Is the orientation
   of the face maps consistent with the Stacks convention quoted, and would a different sign
   convention change the conclusion?
6. Step 9: is the spectral-sequence argument complete? Is `E_∞^{1,1}` really a subquotient of
   `H²` here, and is anything else needed for convergence?
7. Is there any reading of 0DHL (the definition of a proper hypercovering, of `a`, of
   `U_étale`, of `D⁺(X_étale)`, or a convention of sections 0DE7 and 0DHI) under which this
   example does not contradict it?
8. Section 3, Step 10: do the claims about 0DHM, 0DHN and 0DHP follow?
9. Is anything in sections 4 to 6 overstated?

Rank what you find by how much it matters. If the proof is sound, say so plainly and say which
steps you verified by doing the mathematics yourself and which you accepted. Do not restate
the proof. About 1,200 words.

# The review

<<<<< BEGIN frontier/REVIEW-0DHL.md >>>>>
# Full review of one example: Stacks tag 0DHL

25 November 2026. Written by Claude (Mythos 5.2) as supervisor, at Justin's request: take one
of the claimed textbook errors and go through all of the mathematics, as a check on the results
so far. The example is the one the library gives for tag 0DHL.

Every step below is marked with what it rests on:

- **[machine]** checked by `scripts/check_0DHL_example.py` (polynomial algebra over `ℚ`, sympy);
- **[Stacks NNNN]** a result of the Stacks Project, read at the pinned text commit, whose
  statement I printed and compared with what the step needs;
- **[here]** a short argument given in full in this file;
- **[standard]** a standard fact I did not find or did not look up as a tag.

Nothing was compiled in Lean. The library has no Lean theorem refuting the printed statement.

## 1. What is being tested

Stacks 0DHL as printed (Simplicial Spaces, Lemma 85.36.3):

> Let `S` be a scheme. Let `X` be an algebraic space over `S`. Let `U` be a simplicial algebraic
> space over `S`. Let `a : U → X` be an augmentation. If `a : U → X` is a proper hypercovering
> of `X`, then for `K ∈ D⁺(X_étale)` the map `K → Ra_*(a⁻¹K)` is an isomorphism.

The library says this is false unless `K` has torsion cohomology sheaves, and proves it with
that hypothesis added. The claim under review: **there is a proper hypercovering `a : U → X`
of schemes for which `ℚ → Ra_* a⁻¹ ℚ` is not an isomorphism.**

The section containing 0DHL says the reader "can replace 'algebraic space' everywhere with
'scheme' and get equally valid results", so a counterexample among schemes counts.

## 2. The example

- `k`: an algebraically closed field of characteristic 0. (The library allows any
  characteristic other than 2. One field is enough for a counterexample, and characteristic 0
  is what the machine checks cover.)
- `f = y²z − x³ − x²z + z⁴`, `R = k[x, y, z]/(f)`, `𝔪 = (x, y, z)`.
- `A`: the strict henselization of the local ring `R_𝔪`. Its residue field is `k`.
- `X = Spec A`, with closed point `x₀`.
- `π : Y → X`: the blowup of `X` at `x₀`. `E = π⁻¹(x₀)`, the exceptional divisor.
- `U_p = Y ×_X ⋯ ×_X Y` (`p + 1` factors), with the projections as face maps: `U` is the Čech
  nerve of `π`, and `a : U → X` is its augmentation.
- `K = ℚ`, the constant sheaf, in degree 0.

In words: `X` is a tiny piece of a surface around one singular point; `Y` is that surface with
the singular point replaced by a curve `E`; and `E` is a cubic curve that crosses itself once.
The self-crossing is the whole point. It gives `E` a loop, and the loop is what the rational
cohomology sees.

## 3. The argument

### Step 1. The example satisfies the hypotheses of 0DHL

- `π` is proper: a blowup of a Noetherian scheme in a closed subscheme is projective
  **[Stacks 02NS]**. `A` is Noetherian **[Stacks 06LJ]**.
- `π` is surjective: it is an isomorphism over `X ∖ {x₀}`, and `E` is not empty (Step 4).
- The definition of a proper hypercovering (section 0DHI) asks that `U₀ → X`,
  `U₁ → U₀ ×_X U₀`, and `U_{n+1} → (cosk_n sk_n U)_{n+1}` for `n ≥ 1` be proper and surjective.
  For a Čech nerve the first is `π` and the others are isomorphisms **[Stacks 018B]**.

So `a : U → X` is a proper hypercovering and `ℚ` is an object of `D⁺(X_étale)`. **[here]**

### Step 2. What the lemma would force

Suppose `ℚ → Ra_* a⁻¹ ℚ` is an isomorphism. Apply `RΓ(X_étale, −)`.

- `RΓ(X_étale, Ra_* G) = RΓ(U_étale, G)` for the morphism of topoi `a`
  **[Stacks 072X, the Leray section]**.
- `a⁻¹ ℚ = ℚ`: the inverse image of a constant sheaf is constant **[standard]**.

So `Hⁿ(X_étale, ℚ) ≅ Hⁿ(U_étale, ℚ)` for every `n`. Here `U_étale` is the étale site of the
simplicial scheme `U` (section 0DE7) and `Hⁿ(U_étale, −)` is cohomology of that site. **[here]**

### Step 3. The left side vanishes

`A` is a strictly henselian local ring, so `Γ(X, −)` is exact on abelian étale sheaves and
`Hⁿ(X_étale, F) = 0` for all `n ≥ 1` and all `F` **[Stacks 03QO]**. In particular
`H²(X_étale, ℚ) = 0`.

**So it is enough to show `H²(U_étale, ℚ) ≠ 0`.** Steps 4 to 9 do that.

### Step 4. The geometry of `Y` and `E`

Work first with the affine surface `V(f) ⊂ 𝔸³` and its blowup `B` at the origin, then pass to
`X`.

(a) `V(f)` is singular only at the origin **[machine, check A]**. It is a hypersurface, so
its local rings are Cohen–Macaulay, and it is regular in codimension one. By Serre's criterion
`R_𝔪` is a normal domain **[Stacks 031S]**.

(b) `B` is the strict transform of `V(f)` in the blowup of `𝔸³` at the origin
**[Stacks 080E]**. In the three standard charts, `f` pulls back to the cube of the exceptional
coordinate times

- chart `z` (`x = uz`, `y = vz`): `g = v² − u³ − u² + z`;
- chart `x` (`y = vx`, `z = wx`): `g = v²w − 1 − w + xw⁴`;
- chart `y` (`x = uy`, `z = wy`): `g = w − u³ − u²w + yw⁴`.

In each chart `g` is not divisible by the exceptional coordinate, so `B` is `V(g)` there, and
`V(g)` is smooth at every point of the exceptional divisor **[machine, check B]**. So `B` is
regular along its exceptional divisor.

(c) Setting the exceptional coordinate to zero in the three charts gives the three affine
charts of the plane cubic `N = V(y²z − x³ − x²z) ⊂ ℙ²` **[machine, check C]**. So the
exceptional divisor of `B` is `N`. `N` has exactly one singular point, `n = [0 : 0 : 1]`, where
it looks like two lines crossing (`y² − x² = (y − x)(y + x)`) **[machine, check C]**.

(d) Passing to `X`. `A` is a filtered colimit of étale `R_𝔪`-algebras, `𝔪A` is its maximal
ideal, and `A/𝔪A` is a separable closure of `k`, which is `k` **[Stacks 04GP]**. A filtered
colimit of étale algebras is flat, and blowing up commutes with flat base change
**[Stacks 0805]**. So `Y = B ×_{V(f)} X`, and `E = N ×_k Spec(A/𝔪A) = N`.

(e) `Y` is normal. Write `B_𝔪` for `B` restricted over `Spec R_𝔪`. It is normal: its local
rings at points of `N` are regular by (b), and away from `N` it is the punctured spectrum of
the normal domain `R_𝔪` from (a). Write `A = colim A_i` with each `A_i` étale over `R_𝔪`. For
an affine open `W` of `B_𝔪`, the ring of `W ×_{R_𝔪} Spec A_i` is étale over the normal ring
of `W`, hence normal **[Stacks 034F]**, and the ring of `W ×_{R_𝔪} Spec A` is the filtered
colimit of these, hence normal **[Stacks 037D]**. These affines cover `Y`. **[here]**

(f) `Y` is integral. `A` is a normal local domain **[Stacks 06DI]**, so `X ∖ {x₀}` is
irreducible. `E` is an effective Cartier divisor on `Y` **[Stacks 02OS]**, so
`Y ∖ E ≅ X ∖ {x₀}` is dense in `Y`. Hence `Y` is irreducible, and normal, so integral. **[here]**

Summary of Step 4: `Y` is a normal integral Noetherian scheme, and `E ≅ N` is a plane cubic
with one node.

### Step 5. `H¹(Y, ℚ) = 0`, and likewise for `ℙ¹`

Let `Z` be any normal integral Noetherian scheme, `η` its generic point, `K` its function
field, `j : η → Z`.

(a) `ℚ_Z → j_* ℚ_η` is an isomorphism. Take `V → Z` étale with `V` quasi-compact. `V` is
normal **[Stacks 034F]**, hence a finite disjoint union of normal integral schemes `V_i`
**[Stacks 033M]**. Sections of `ℚ_Z` over `V` are locally constant functions: `ℚ^{#i}`. The
generic fibre `V ×_Z η` is étale over the field `K`, so it is a finite disjoint union of
points **[Stacks 02GL]**, and these are exactly the generic points of the `V_i`: an étale map
is flat, so the generic point of each `V_i` lies over `η`; and the local ring of `V` at a
point over `η` is a field, so that point is a generic point. So sections of `j_* ℚ` over `V`
are also `ℚ^{#i}`, and the map is the identity. **[here]**

(b) The Leray spectral sequence of `j` **[Stacks 03QC]** has a low-degree exact sequence that
begins `0 → H¹(Z, j_* ℚ) → H¹(η, ℚ)`.

(c) Étale cohomology of `η = Spec K` is Galois cohomology of `K` **[Stacks 03QT, 0A2M]**, and
Galois cohomology of a profinite group with coefficients in a `ℚ`-vector space vanishes in
positive degrees **[Stacks 0DV3]**. So `H¹(η, ℚ) = 0`.

Therefore `H¹(Z, ℚ) = 0`. This applies to `Z = Y` (Step 4) and to `Z = ℙ¹_k`. **[here]**

### Step 6. `H¹(E, ℚ) ≅ ℚ`

The map `ν : ℙ¹ → E`, `t ↦ (t² − 1, t(t² − 1))` in the chart `z = 1`, lands on the cubic, and
exactly two points, `t = 1` and `t = −1`, go to the node `n` **[machine, check C]**. Away from
the node each point of `E` has one preimage (`t = y/x`). `ν` is a non-constant map of
projective curves, so it is finite **[standard]**.

For a finite morphism the stalk of `ν_* ℚ` at a geometric point is `ℚ` to the number of
geometric points above it **[Stacks 03QP (1)]**. So `ℚ_E → ν_* ℚ` is an isomorphism on stalks
away from `n` and is the diagonal `ℚ → ℚ²` at `n`. Its cokernel is `ℚ` supported at `n`
**[Stacks 04FX]**. This gives a short exact sequence of sheaves on `E`

    0 → ℚ_E → ν_* ℚ_{ℙ¹} → i_{n*} ℚ → 0

and a long exact sequence. Using `Hᵠ(E, ν_* G) = Hᵠ(ℙ¹, G)` **[Stacks 03QP (2), 03QC]**:

    H⁰(E, ℚ) → H⁰(ℙ¹, ℚ) → ℚ → H¹(E, ℚ) → H¹(ℙ¹, ℚ)
       ℚ     →     ℚ     → ℚ → H¹(E, ℚ) →     0

The first map is the identity (`E` and `ℙ¹` are connected), so the second is zero, and
`H¹(ℙ¹, ℚ) = 0` by Step 5. Hence `H¹(E, ℚ) ≅ ℚ`. Fix a generator `α`. **[here]**

This is the loop. With finite coefficients the same sequence gives a finite group, and nothing
below goes wrong; the failure is special to coefficients like `ℚ`.

### Step 7. The shape of `U_p`, and Mayer–Vietoris for two closed pieces

(a) `U_p` is the union of two closed subsets:

- `D_p`, the diagonal copy of `Y` (closed because `π` is separated);
- `F_p`, the fibre over `x₀`, which is `E^{p+1} = E ×_k ⋯ ×_k E`.

Over `X ∖ {x₀}` the map `π` is an isomorphism, so there `U_p` is just the diagonal; hence
`U_p = D_p ∪ F_p`. Their intersection is the diagonal copy of `E`. **[here]**

(b) For a scheme `Z` that is the union of closed subschemes `Z₁`, `Z₂`, with `Z₁₂ = Z₁ ∩ Z₂`,
the sequence

    0 → ℚ_Z → i_{1*} ℚ ⊕ i_{2*} ℚ → i_{12*} ℚ → 0        (restrict; then take the difference)

is exact, because it is exact on stalks **[Stacks 04FX]**: at a point of only one piece it
reads `ℚ → ℚ → 0`, and at a point of both it reads `ℚ → ℚ² → ℚ`. Closed immersions are
finite, so cohomology of `i_* G` on `Z` is cohomology of `G` on the piece
**[Stacks 03QP (2), 03QC]**. The long exact sequence is

    H⁰(Z₁) ⊕ H⁰(Z₂) → H⁰(Z₁₂) → H¹(Z) → H¹(Z₁) ⊕ H¹(Z₂) → H¹(Z₁₂)

(c) Apply this to `U_p = D_p ∪ F_p` for `p ≥ 1`. `D_p ≅ Y` and `D_p ∩ F_p ≅ E` are connected,
so `H⁰(D_p) → H⁰(D_p ∩ F_p)` is already onto. Therefore:

> **(★)** `H¹(U_p, ℚ) → H¹(D_p, ℚ) ⊕ H¹(F_p, ℚ)` is injective, and a pair `(a, b)` comes from
> `H¹(U_p, ℚ)` exactly when `a` and `b` have the same restriction to the diagonal `E`.

Since `H¹(D_p, ℚ) = H¹(Y, ℚ) = 0` by Step 5, a class on `U_p` is the same thing as a class on
`E^{p+1}` that restricts to zero on the diagonal. **[here]**

(d) Each `U_p` is connected: `D_p` and `F_p` are connected (a product of connected schemes
over an algebraically closed field is connected **[Stacks 0363, 0385]**) and they meet. So
`H⁰(U_p, ℚ) = ℚ`. **[here]**

### Step 8. A nonzero class on `U₁` that the first differential kills

Write points of `E × E` as `(e₀, e₁)` and of `E × E × E` as `(e₀, e₁, e₂)`, and write `α_i` for
the pullback of `α` along the `i`-th projection.

(a) On `F₁ = E × E` put `β = α₀ − α₁`. On the diagonal both projections are the identity, so
`β` restricts to `α − α = 0`. By (★) there is a unique `c ∈ H¹(U₁, ℚ)` with `c|_{F₁} = β`.

(b) `c ≠ 0`. Pick a `k`-point `e₁` of `E` and restrict `β` along `E → E × E`, `e ↦ (e, e₁)`.
The first projection becomes the identity. The second becomes a constant map, which factors
through `Spec k`, and `H¹(Spec k, ℚ) = 0` **[Stacks 03QO]**. So `β` restricts to `α ≠ 0`, hence
`β ≠ 0` and `c ≠ 0`.

(c) The face maps `d₀, d₁, d₂ : U₂ → U₁` forget the 0th, 1st, 2nd factor. They carry `F₂` to
`F₁` and `D₂` to `D₁`. On `F₂ = E × E × E`:

    d₀^* β = α₁ − α₂,    d₁^* β = α₀ − α₂,    d₂^* β = α₀ − α₁
    d₀^* β − d₁^* β + d₂^* β = (α₁ − α₂) − (α₀ − α₂) + (α₀ − α₁) = 0

This is bookkeeping with projections; it uses nothing about what `H¹(E³, ℚ)` is. On `D₂` the
restriction lies in `H¹(Y, ℚ) = 0`. By the injectivity in (★) for `U₂`:

    d₀^* c − d₁^* c + d₂^* c = 0   in H¹(U₂, ℚ).            [here; arithmetic also in machine check D]

### Step 9. The spectral sequence

For the simplicial site `U_étale` and `K = ℚ` there is a spectral sequence

    E₁^{p,q} = Hᵠ(U_p, ℚ)   ⟹   H^{p+q}(U_étale, ℚ)        [Stacks 09WJ]

Its first differential is the alternating sum of the pullbacks along the face maps. That is
not in the statement of 09WJ; it is how the proof builds the double complex
**[Stacks 09WI, 0D77, read in the text]**.

- Row `q = 0`. Each `U_p` is connected (Step 7 (d)), so the row is `ℚ → ℚ → ℚ → ⋯` with maps
  `0, 1, 0, 1, …` (an alternating sum of `p + 2` identities). It is exact in positive degrees:
  `E₂^{p,0} = 0` for `p ≥ 1`.
- Row `q = 1`. `E₁^{0,1} = H¹(Y, ℚ) = 0` (Step 5). The class `c ∈ E₁^{1,1}` is nonzero and
  `d₁(c) = 0` (Step 8). So `E₂^{1,1} = ker(d₁) / im(d₁) ≠ 0`.
- Nothing can remove it. `d₂` out of `E₂^{1,1}` lands in `E₂^{3,0} = 0`. Every other
  differential into or out of position `(1, 1)` starts or ends outside the first quadrant.

So `E_∞^{1,1} ≠ 0`. It is a piece of `H²(U_étale, ℚ)`. Hence **`H²(U_étale, ℚ) ≠ 0`**. **[here]**

### Step 10. Conclusion

By Step 2 the lemma would give `H²(X_étale, ℚ) ≅ H²(U_étale, ℚ)`. The left side is `0` (Step 3)
and the right side is not (Step 9). So `ℚ → Ra_* a⁻¹ ℚ` is not an isomorphism, and 0DHL is false
as printed.

The same example disposes of three more statements printed without a torsion hypothesis:

- 0DHM, `RΓ(X_étale, K) = RΓ(U_étale, a⁻¹K)`: Steps 3 and 9 contradict it directly.
- 0DHN, the equivalence of derived categories with quasi-inverse `Ra_*`: it would make the
  unit `ℚ → Ra_* a⁻¹ ℚ` an isomorphism.
- 0DHP, a spectral sequence `E₁^{p,q} = Hᵠ(U_p, F_p)` converging to `H^{p+q}(X, F)`: for
  `F = ℚ` the term `E_∞^{1,1} ≠ 0` would have to be a piece of `H²(X, ℚ) = 0`. (This needs the
  spectral sequence of 0DHP to be the one of Step 9, which is how its proof obtains it. I did
  not check that separately.)

Where the textbook's proof goes wrong, read in the text: the proof of 0DHL cites 0DGU for every
`K ∈ D⁺`, and 0DGU is stated only for `K` with torsion cohomology sheaves.

## 4. What the conclusion rests on

| Kind | Items | How sure |
| --- | --- | --- |
| Machine-checked | The singular locus of `V(f)`; the three blowup charts; the exceptional cubic and its node; the parametrization; the sign arithmetic of Step 8 | Polynomial identities and Gröbner bases over `ℚ`. Characteristic 0 only |
| Stacks results, statements read | 018B, 02GL, 02NS, 02OS, 031S, 033M, 034F, 0363, 037D, 0385, 03QC, 03QO, 03QP, 03QT, 04FX, 04GP, 06DI, 06LJ, 0805, 080E, 09WI, 09WJ, 0D77, 0DV3 | I printed each statement from the pinned text and compared it with the use made of it. For 09WJ the needed fact (the form of `d₁`) is in the proofs of 09WI and 09WJ, which I read. Sections cited without a single lemma: 072X, 0A2M, 0DE7, 0DHI |
| Argued here | Steps 1, 2, 4 (e)(f), 5, 6, 7, 8, 9 | Short arguments; each is the kind a referee would accept, and each could contain a slip of mine |
| Standard, not looked up | Inverse image of a constant sheaf is constant; a non-constant map of projective curves is finite; a hypersurface is Cohen–Macaulay; a filtered colimit of étale algebras is flat; sections of a constant sheaf are locally constant functions | Low risk |

The thinnest places, in my judgment:

1. Step 4 (d)(e), the passage from the affine surface to its strict henselization. It is
   routine, but it is where several facts are chained and none is machine-checked.
2. Step 9, the identification of `d₁`. It comes from reading the proof of 09WJ, not from a
   stated lemma.
3. Step 2, the composition `RΓ(X, Ra_* −) = RΓ(U, −)` for the étale site of a simplicial
   scheme. Standard, cited to a section and not to one lemma.

## 5. How this compares with the other derivations

- **The library's docstring** uses the same example and gets `H²(U, ℚ) = ℚ` in one line from a
  fibre sequence `RΓ(U, ℚ) = fib(RΓ(Y, ℚ) ⊕ ℚ → RΓ(E, ℚ))`. That is shorter and needs a
  Mayer–Vietoris statement for the whole simplicial scheme, which it does not justify. This
  review avoids it by working one level at a time.
- **Astra's attack** (24 November) used the same closed cover and a section of `E → x₀`.
  Same conclusion.
- **The argument Justin pasted** (25 November) is the spectral sequence of Step 9. It asserted
  `H¹(U₁, ℚ) = ℚ` and the class `(a, −a)`; Step 8 here reaches the same class without needing
  `H¹(E × E, ℚ)` at all.

Four routes, one answer. They are not independent in the strong sense: all use the same
example and the same two inputs, `H¹(Y, ℚ) = 0` and `H¹(E, ℚ) ≠ 0`.

## 6. What this says about our results so far

- On this example the library's claim about the textbook is right, and the reason is the one
  it gives. Our earlier verdict ("stands, substantive") survives a line-by-line check.
- The check also found something our earlier pass missed. The library corrects four tags
  here, and marks the correction in the attribute for only two. `@[stacks 0DHM]`
  (`derivedGlobalSectionsIsoOfIsProperHypercovering`) and `@[stacks 0DHP]`
  (`phHypercoveringEtaleSpectralSequenceOfTorsion`) are bare, though both statements carry the
  torsion hypothesis. That is the labelling defect of section A again, and it was invisible to
  every screen we ran, because there is no twin and the docstrings use none of the screened
  phrases about hypotheses.
- A full review of one example took one model about an hour, a computer-algebra script, and
  some twenty tag lookups. The earlier verdict took minutes. The verdict did not change; the
  confidence, and the list of what it rests on, did.
- This is one example of fourteen checked and about eighty claimed. It says nothing about the
  others.
<<<<< END frontier/REVIEW-0DHL.md >>>>>


# The computer-algebra check

<<<<< BEGIN scripts/check_0DHL_example.py >>>>>
"""Computer-algebra checks for the 0DHL counterexample (see frontier/REVIEW-0DHL.md).

Usage: python check_0DHL_example.py        (needs sympy; reads no files)

The surface is V(f) in affine 3-space, f = y^2 z - x^3 - x^2 z + z^4, over a field of
characteristic 0. Everything here is polynomial algebra over Q; a Groebner basis equal to [1]
over Q means the equations have no common solution over any field of characteristic 0.

What is checked:
  A. V(f) is singular only at the origin.
  B. In each of the three charts of the blowup of the origin, f pulls back to
     (exceptional coordinate)^3 * g, and the strict transform V(g) is smooth at every point of
     the exceptional divisor.
  C. The exceptional divisor is the plane cubic y^2 z = x^3 + x^2 z; its only singular point is
     [0:0:1]; the tangent cone there is two distinct lines; t -> (t^2 - 1, t (t^2 - 1))
     parametrizes it, with exactly t = 1 and t = -1 over the singular point.
  D. Bookkeeping for the spectral sequence: with H^1(E^(p+1)) modelled as Q^(p+1) and the face
     maps as "insert a zero", the class (1, -1) is killed by d_1. This checks the arithmetic of
     the review's step 8, nothing more.
Each check prints PASS or FAIL; the script exits 1 if any fails.
"""
import sys

from sympy import Matrix, expand, groebner, symbols

x, y, z, u, v, w, t = symbols("x y z u v w t")
ok = True


def report(name, passed, detail=""):
    global ok
    ok = ok and bool(passed)
    print("%s  %s%s" % ("PASS" if passed else "FAIL", name, ("  | " + detail) if detail else ""))


def is_unit_ideal(polys, gens):
    return list(groebner(polys, *gens, order="grevlex").exprs) == [1]


def nilpotent_mod(polys, gens, var, upto=12):
    """Smallest n with var^n in the ideal, or None."""
    G = groebner(polys, *gens, order="grevlex")
    for n in range(1, upto + 1):
        if G.reduce(var ** n)[1] == 0:
            return n
    return None


f = y ** 2 * z - x ** 3 - x ** 2 * z + z ** 4

# A. singular locus of V(f)
sing = [f, f.diff(x), f.diff(y), f.diff(z)]
powers = [nilpotent_mod(sing, (x, y, z), var) for var in (x, y, z)]
report("A. V(f) is singular only at the origin", all(p is not None for p in powers),
       "x^%s, y^%s, z^%s lie in the Jacobian ideal" % tuple(powers))

# B. the three charts of the blowup of the origin
charts = {
    "z": ({x: u * z, y: v * z}, z, (u, v, z), v ** 2 - u ** 3 - u ** 2 + z),
    "x": ({y: v * x, z: w * x}, x, (v, w, x), v ** 2 * w - 1 - w + x * w ** 4),
    "y": ({x: u * y, z: w * y}, y, (u, w, y), w - u ** 3 - u ** 2 * w + y * w ** 4),
}
for name, (sub, exc, gens, g) in charts.items():
    pulled = expand(f.subs(sub))
    report("B. chart %s: f pulls back to %s^3 * g" % (name, exc),
           expand(pulled - exc ** 3 * g) == 0, "g = %s" % g)
    report("B. chart %s: g is not divisible by %s" % (name, exc), g.subs(exc, 0) != 0)
    jac = [g] + [g.diff(s) for s in gens] + [exc]
    report("B. chart %s: V(g) is smooth along the exceptional divisor" % name,
           is_unit_ideal(jac, gens), "ideal (g, partials, %s) is the unit ideal" % exc)

# C. the exceptional divisor, the cubic c = 0 in the projective plane
c = y ** 2 * z - x ** 3 - x ** 2 * z
for name, sub, gens in (("z = 1", {z: 1}, (x, y)), ("y = 1", {y: 1}, (x, z)),
                        ("x = 1", {x: 1}, (y, z))):
    h = c.subs(sub)
    jac = [h] + [h.diff(s) for s in gens]
    if name == "z = 1":
        px, py = nilpotent_mod(jac, gens, x), nilpotent_mod(jac, gens, y)
        report("C. cubic, chart z = 1: singular only at (0, 0)", px and py,
               "x^%s, y^%s in the Jacobian ideal" % (px, py))
    else:
        report("C. cubic, chart %s: no singular point" % name, is_unit_ideal(jac, gens))
h = c.subs({z: 1})
low = y ** 2 - x ** 2
report("C. tangent cone at the singular point is y^2 - x^2 = (y - x)(y + x)",
       expand(h - (low - x ** 3)) == 0 and expand((y - x) * (y + x) - low) == 0)
# the exceptional divisor of each chart of the blowup is the same cubic, in the matching chart
for name, (sub, exc, gens, g) in charts.items():
    on_exc = g.subs(exc, 0)
    if name == "z":
        want = c.subs({x: u, y: v, z: 1})
    elif name == "x":
        want = c.subs({x: 1, y: v, z: w})
    else:
        want = c.subs({x: u, y: 1, z: w})
    report("C. chart %s: the exceptional divisor is the cubic in the chart %s = 1" % (name, name),
           expand(on_exc - want) == 0)
par = {x: t ** 2 - 1, y: t * (t ** 2 - 1)}
report("C. t -> (t^2 - 1, t(t^2 - 1)) lies on the cubic", expand(h.subs(par)) == 0)
report("C. exactly t = 1 and t = -1 map to the singular point",
       set(groebner([t ** 2 - 1, t * (t ** 2 - 1)], t).exprs) == {t ** 2 - 1})

# D. spectral-sequence bookkeeping: insert-a-zero face maps on Q^(p+1)
def face(p, i):
    """Pullback H^1(E^(p+1)) -> H^1(E^(p+2)) along the projection that forgets factor i."""
    m = Matrix.zeros(p + 2, p + 1)
    cols = [j for j in range(p + 2) if j != i]
    for src, dst in enumerate(cols):
        m[dst, src] = 1
    return m


d1 = face(1, 0) - face(1, 1) + face(1, 2)          # Q^2 -> Q^3
cls = Matrix([1, -1])                               # pr_1^* alpha - pr_2^* alpha
report("D. d_1 kills (1, -1)", d1 * cls == Matrix.zeros(3, 1), "d_1 = %s" % d1.tolist())
report("D. (1, -1) restricts to 0 on the diagonal (sum of coordinates)", sum(cls) == 0)
d2 = face(2, 0) - face(2, 1) + face(2, 2) - face(2, 3)   # Q^3 -> Q^4
kernel_sum = Matrix([[1, 0], [0, 1], [-1, -1]])     # basis of {a + b + c = 0}
report("D. d_1 is injective on {a + b + c = 0} in the next degree",
       (d2 * kernel_sum).rank() == 2)
print()
print("all checks passed" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
<<<<< END scripts/check_0DHL_example.py >>>>>

<<<<< BEGIN its output >>>>>
PASS  A. V(f) is singular only at the origin  | x^3, y^3, z^4 lie in the Jacobian ideal
PASS  B. chart z: f pulls back to z^3 * g  | g = -u**3 - u**2 + v**2 + z
PASS  B. chart z: g is not divisible by z
PASS  B. chart z: V(g) is smooth along the exceptional divisor  | ideal (g, partials, z) is the unit ideal
PASS  B. chart x: f pulls back to x^3 * g  | g = v**2*w + w**4*x - w - 1
PASS  B. chart x: g is not divisible by x
PASS  B. chart x: V(g) is smooth along the exceptional divisor  | ideal (g, partials, x) is the unit ideal
PASS  B. chart y: f pulls back to y^3 * g  | g = -u**3 - u**2*w + w**4*y + w
PASS  B. chart y: g is not divisible by y
PASS  B. chart y: V(g) is smooth along the exceptional divisor  | ideal (g, partials, y) is the unit ideal
PASS  C. cubic, chart z = 1: singular only at (0, 0)  | x^1, y^1 in the Jacobian ideal
PASS  C. cubic, chart y = 1: no singular point
PASS  C. cubic, chart x = 1: no singular point
PASS  C. tangent cone at the singular point is y^2 - x^2 = (y - x)(y + x)
PASS  C. chart z: the exceptional divisor is the cubic in the chart z = 1
PASS  C. chart x: the exceptional divisor is the cubic in the chart x = 1
PASS  C. chart y: the exceptional divisor is the cubic in the chart y = 1
PASS  C. t -> (t^2 - 1, t(t^2 - 1)) lies on the cubic
PASS  C. exactly t = 1 and t = -1 map to the singular point
PASS  D. d_1 kills (1, -1)  | d_1 = [[0, 0], [1, 1], [0, 0]]
PASS  D. (1, -1) restricts to 0 on the diagonal (sum of coordinates)
PASS  D. d_1 is injective on {a + b + c = 0} in the next degree

all checks passed
<<<<< END its output >>>>>


# Stacks statements cited, from the pinned text

<<<<< BEGIN statements >>>>>
====================================================================================================
0DHL | spaces-simplicial-lemma-cohomological-descent-for-ph-hypercovering
\begin{lemma}
\label{lemma-cohomological-descent-for-ph-hypercovering}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
Let $U$ be a simplicial algebraic space over $S$. Let $a : U \to X$
be an augmentation. If $a : U \to X$ is a proper hypercovering of $X$,
then for $K \in D^+(X_\etale)$
$$
K \to Ra_*(a^{-1}K)
$$
is an isomorphism. Here $a : \Sh(U_\etale) \to \Sh(X_\etale)$
is as in Section \ref{section-simplicial-algebraic-spaces}.
\end{lemma}
====================================================================================================
0DHM | spaces-simplicial-lemma-compute-via-ph-hypercovering
\begin{lemma}
\label{lemma-compute-via-ph-hypercovering}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
Let $U$ be a simplicial algebraic space over $S$. Let $a : U \to X$
be an augmentation. If $a : U \to X$ is a proper hypercovering of $X$, then
$$
R\Gamma(X_\etale, K) = R\Gamma(U_\etale, a^{-1}K)
$$
for $K \in D^+(X_\etale)$. Here $a : \Sh(U_\etale) \to \Sh(X_\etale)$
is as in Section \ref{section-simplicial-algebraic-spaces}.
\end{lemma}
====================================================================================================
0DHN | spaces-simplicial-lemma-ph-hypercovering-equivalence-bounded
\begin{lemma}
\label{lemma-ph-hypercovering-equivalence-bounded}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
Let $U$ be a simplicial algebraic space over $S$. Let $a : U \to X$
be an augmentation.
Let $\mathcal{A} \subset \textit{Ab}(U_\etale)$
denote the weak Serre subcategory of cartesian abelian sheaves.
If $U$ is a proper hypercovering of $X$, then
the functor $a^{-1}$ defines an equivalence
$$
D^+(X_\etale) \longrightarrow D_\mathcal{A}^+(U_\etale)
$$
with quasi-inverse $Ra_*$. Here $a : \Sh(U_\etale) \to \Sh(X_\etale)$
is as in Section \ref{section-simplicial-algebraic-spaces}.
\end{lemma}
====================================================================================================
0DHP | spaces-simplicial-lemma-spectral-sequence-ph-hypercovering
\begin{lemma}
\label{lemma-spectral-sequence-ph-hypercovering}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
Let $U$ be a simplicial algebraic space over $S$. Let $a : U \to X$
be an augmentation. Let $\mathcal{F}$ be an abelian sheaf
on $X_\etale$. Let $\mathcal{F}_n$ be the pullback to $U_{n, \etale}$.
If $U$ is a ph hypercovering of $X$, then
there exists a canonical spectral sequence
$$
E_1^{p, q} = H^q_\etale(U_p, \mathcal{F}_p)
$$
converging to $H^{p + q}_\etale(X, \mathcal{F})$.
\end{lemma}
====================================================================================================
0DGU | spaces-more-cohomology-lemma-cohomological-descent-etale-ph
\begin{lemma}
\label{lemma-cohomological-descent-etale-ph}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
For $K \in D^+(X_\etale)$ with torsion cohomology sheaves the maps
$$
\pi_X^{-1}K \longrightarrow R\epsilon_{X, *}a_X^{-1}K
\quad\text{and}\quad
K \longrightarrow Ra_{X, *}a_X^{-1}K
$$
are isomorphisms with
$a_X : \Sh((\textit{Spaces}/X)_{ph}) \to \Sh(X_\etale)$ as above.
\end{lemma}
====================================================================================================
018B | simplicial-lemma-cosk-up
\begin{lemma}
\label{lemma-cosk-up}
Let $\mathcal{C}$ be a category which has finite limits.
\begin{enumerate}
\item For every $n$ the functor $\text{sk}_n : \text{Simp}(\mathcal{C})
\to \text{Simp}_n(\mathcal{C})$ has a right adjoint $\text{cosk}_n$.
\item For every $n' \geq n$ the functor
$\text{sk}_n : \text{Simp}_{n'}(\mathcal{C}) \to \text{Simp}_n(\mathcal{C})$
has a right adjoint, namely $\text{sk}_{n'}\text{cosk}_n$.
\item For every $m \geq n \geq 0$ and every $n$-truncated simplicial
object $U$ of $\mathcal{C}$ we have
$\text{cosk}_m \text{sk}_m \text{cosk}_n U = \text{cosk}_n U$.
\item If $U$ is a simplicial object of $\mathcal{C}$ such that
the canonical map
$U \to \text{cosk}_n \text{sk}_nU$
is an isomorphism for some $n \geq 0$, then the canonical map
$U \to \text{cosk}_m \text{sk}_mU$
is an isomorphism for all $m \geq n$.
\end{enumerate}
\end{lemma}
====================================================================================================
02GL | morphisms-lemma-etale-over-field
\begin{lemma}
\label{lemma-etale-over-field}
\begin{slogan}
Description of the \'etale schemes over fields and fibres
of \'etale morphisms.
\end{slogan}
Fibres of \'etale morphisms.
\begin{enumerate}
\item Let $X$ be a scheme over a field $k$.
The structure morphism $X \to \Spec(k)$ is \'etale if
and only if $X$ is a disjoint union of spectra of finite separable
field extensions of $k$.
\item If $f : X \to S$ is an \'etale morphism, then for every $s \in S$ the
fibre $X_s$ is a disjoint union of spectra of finite separable field
extensions of $\kappa(s)$.
\end{enumerate}
\end{lemma}
====================================================================================================
02NS | divisors-lemma-blowing-up-projective
\begin{lemma}
\label{lemma-blowing-up-projective}
Let $X$ be a scheme. Let $\mathcal{I} \subset \mathcal{O}_X$ be a
quasi-coherent sheaf of ideals. Let $b : X' \to X$ be the blowing up of $X$
in the ideal sheaf $\mathcal{I}$. If $\mathcal{I}$ is of finite type, then
\begin{enumerate}
\item $b : X' \to X$ is a projective morphism, and
\item $\mathcal{O}_{X'}(1)$ is a $b$-relatively ample invertible sheaf.
\end{enumerate}
\end{lemma}
====================================================================================================
02OS | divisors-lemma-blowing-up-gives-effective-Cartier-divisor
\begin{lemma}
\label{lemma-blowing-up-gives-effective-Cartier-divisor}
Let $X$ be a scheme. Let $Z \subset X$ be a closed subscheme.
The blowing up $b : X' \to X$ of $Z$ in $X$
has the following properties:
\begin{enumerate}
\item $b|_{b^{-1}(X \setminus Z)} : b^{-1}(X \setminus Z) \to X \setminus Z$
is an isomorphism,
\item the exceptional divisor $E = b^{-1}(Z)$ is an effective Cartier divisor
on $X'$,
\item there is a canonical isomorphism
$\mathcal{O}_{X'}(-1) = \mathcal{O}_{X'}(E)$
\end{enumerate}
\end{lemma}
====================================================================================================
031S | algebra-lemma-criterion-normal
\begin{lemma}[Serre's criterion for normality]
\label{lemma-criterion-normal}
\begin{reference}
\cite[IV, Theorem 5.8.6]{EGA}
\end{reference}
\begin{slogan}
Normal equals R1 plus S2.
\end{slogan}
Let $R$ be a Noetherian ring.
The following are equivalent:
\begin{enumerate}
\item $R$ is a normal ring, and
\item $R$ has properties $(R_1)$ and $(S_2)$.
\end{enumerate}
\end{lemma}
====================================================================================================
033M | properties-lemma-normal-Noetherian
\begin{lemma}
\label{lemma-normal-Noetherian}
Let $X$ be a Noetherian scheme.
The following are equivalent:
\begin{enumerate}
\item $X$ is normal, and
\item $X$ is a finite disjoint union of normal integral schemes.
\end{enumerate}
\end{lemma}
====================================================================================================
034F | descent-lemma-normal-local-smooth
\begin{lemma}
\label{lemma-normal-local-smooth}
\begin{slogan}
Normality is local in the smooth topology.
\end{slogan}
The property $\mathcal{P}(S) =$``$S$ is normal'' is local in the smooth
topology.
\end{lemma}
====================================================================================================
0363 | varieties-lemma-separably-closed-field-connected-components
\begin{lemma}
\label{lemma-separably-closed-field-connected-components}
Let $k'/k$ be an extension of fields.
Let $X$ be a scheme over $k$.
Assume $k$ separably algebraically closed.
Then the morphism $X_{k'} \to X$ induces a bijection of connected
components. In particular, $X$ is geometrically connected over $k$
if and only if $X$ is connected.
\end{lemma}
====================================================================================================
037D | algebra-lemma-colimit-normal-ring
\begin{lemma}
\label{lemma-colimit-normal-ring}
Let $(R_i, \varphi_{ii'})$ be a directed system
(Categories, Definition \ref{definition-directed-system})
of rings. If each $R_i$ is a normal ring so is
$R = \colim_i R_i$.
\end{lemma}
====================================================================================================
0385 | varieties-lemma-bijection-connected-components
\begin{lemma}
\label{lemma-bijection-connected-components}
Let $k$ be a field.
Let $X$, $Y$ be schemes over $k$.
Assume $X$ is geometrically connected over $k$.
Then the projection morphism
$$
p : X \times_k Y \longrightarrow Y
$$
induces a bijection between connected components.
\end{lemma}
====================================================================================================
03QC | etale-cohomology-proposition-leray
\begin{proposition}[Leray spectral sequence]
\label{proposition-leray}
Let $f: X \to Y$ be a morphism of schemes and $\mathcal{F}$ an \'etale sheaf on
$X$. Then there is a spectral sequence
$$
E_2^{p, q} = H_\etale^p(Y, R^qf_*\mathcal{F}) \Rightarrow
H_\etale^{p+q}(X, \mathcal{F}).
$$
\end{proposition}
====================================================================================================
03QO | etale-cohomology-lemma-vanishing-etale-cohomology-strictly-henselian
\begin{lemma}
\label{lemma-vanishing-etale-cohomology-strictly-henselian}
Let $R$ be a strictly henselian local ring. Set $S = \Spec(R)$ and let
$\overline{s}$ be its closed point. Then the global
sections functor
$\Gamma(S, -) : \textit{Ab}(S_\etale) \to \textit{Ab}$
is exact. In fact we have $\Gamma(S, \mathcal{F}) = \mathcal{F}_{\overline{s}}$
for any sheaf of sets $\mathcal{F}$. In particular
$$
\forall p\geq 1, \quad H_\etale^p(S, \mathcal{F})=0
$$
for all $\mathcal{F}\in \textit{Ab}(S_\etale)$.
\end{lemma}
====================================================================================================
03QP | etale-cohomology-proposition-finite-higher-direct-image-zero
\begin{proposition}
\label{proposition-finite-higher-direct-image-zero}
Let $f : X \to Y$ be a finite morphism of schemes.
\begin{enumerate}
\item For any geometric point $\overline{y} : \Spec(k) \to Y$ we have
$$
(f_*\mathcal{F})_{\overline{y}} =
\prod\nolimits_{\overline{x} : \Spec(k) \to X,\ f(\overline{x}) =
\overline{y}} \mathcal{F}_{\overline{x}}.
$$
for $\mathcal{F}$ in $\Sh(X_\etale)$ and
$$
(f_*\mathcal{F})_{\overline{y}} =
\bigoplus\nolimits_{\overline{x} : \Spec(k) \to X,\ f(\overline{x}) =
\overline{y}} \mathcal{F}_{\overline{x}}.
$$
for $\mathcal{F}$ in $\textit{Ab}(X_\etale)$.
\item For any $q \geq 1$ we have $R^q f_*\mathcal{F} = 0$
for $\mathcal{F}$ in $\textit{Ab}(X_\etale)$.
\end{enumerate}
\end{proposition}
====================================================================================================
03QT | etale-cohomology-theorem-equivalence-sheaves-point
\begin{theorem}
\label{theorem-equivalence-sheaves-point}
Let $S = \Spec(K)$ with $K$ a field.
Let $\overline{s}$ be a geometric point of $S$.
Let $G = \text{Gal}_{\kappa(s)}$ denote the absolute Galois group.
Taking stalks induces an equivalence of categories
$$
\Sh(S_\etale) \longrightarrow G\textit{-Sets},
\quad
\mathcal{F} \longmapsto \mathcal{F}_{\overline{s}}.
$$
\end{theorem}
====================================================================================================
04FX | etale-cohomology-lemma-stalk-pushforward-closed-immersion
\begin{lemma}
\label{lemma-stalk-pushforward-closed-immersion}
Let $i : Z \to X$ be a closed immersion of schemes.
Let $\mathcal{G}$ be a sheaf of sets on $Z_\etale$.
Let $\overline{x}$ be a geometric point of $X$.
Then
$$
(i_{small, *}\mathcal{G})_{\overline{x}} =
\left\{
\begin{matrix}
* & \text{if} & \overline{x} \not \in Z \\
\mathcal{G}_{\overline{x}} & \text{if} & \overline{x} \in Z
\end{matrix}
\right.
$$
where $*$ denotes a singleton set.
\end{lemma}
====================================================================================================
04GP | algebra-lemma-strict-henselization
\begin{lemma}
\label{lemma-strict-henselization}
Let $(R, \mathfrak m, \kappa)$ be a local ring.
Let $\kappa \subset \kappa^{sep}$ be a separable algebraic closure.
There exists a commutative diagram
$$
\xymatrix{
\kappa \ar[r] & \kappa \ar[r] & \kappa^{sep} \\
R \ar[r] \ar[u] & R^h \ar[r] \ar[u] & R^{sh} \ar[u]
}
$$
with the following properties
\begin{enumerate}
\item the map $R^h \to R^{sh}$ is local
\item $R^{sh}$ is strictly henselian,
\item $R^{sh}$ is a filtered colimit of \'etale $R$-algebras,
\item $\mathfrak m R^{sh}$ is the
maximal ideal of $R^{sh}$, and
\item $\kappa^{sep} = R^{sh}/\mathfrak m R^{sh}$.
\end{enumerate}
\end{lemma}
====================================================================================================
06DI | more-algebra-lemma-henselization-normal
\begin{lemma}
\label{lemma-henselization-normal}
Let $R$ be a local ring.
The following are equivalent: $R$ is a normal domain,
the henselization $R^h$ of $R$ is a normal domain, and
the strict henselization $R^{sh}$ of $R$ is a normal domain.
\end{lemma}
====================================================================================================
06LJ | more-algebra-lemma-henselization-noetherian
\begin{lemma}
\label{lemma-henselization-noetherian}
\begin{reference}
\cite[IV, Theorem 18.6.6 and Proposition 18.8.8]{EGA}
\end{reference}
Let $R$ be a local ring. The following are equivalent
\begin{enumerate}
\item $R$ is Noetherian,
\item $R^h$ is Noetherian, and
\item $R^{sh}$ is Noetherian.
\end{enumerate}
In this case we have
\begin{enumerate}
\item[(a)] $(R^h)^\wedge$ and $(R^{sh})^\wedge$ are Noetherian complete
local rings,
\item[(b)] $R^\wedge \to (R^h)^\wedge$ is an isomorphism,
\item[(c)] $R^h \to (R^h)^\wedge$ and $R^{sh} \to (R^{sh})^\wedge$ are flat,
\item[(d)] $R^\wedge \to (R^{sh})^\wedge$ is formally smooth in
the $\mathfrak m_{(R^{sh})^\wedge}$-adic topology,
\item[(e)] $(R^\wedge)^{sh} = R^\wedge \otimes_{R^h} R^{sh}$, and
\item[(f)] $((R^\wedge)^{sh})^\wedge = (R^{sh})^\wedge$.
\end{enumerate}
\end{lemma}
====================================================================================================
0805 | divisors-lemma-flat-base-change-blowing-up
\begin{lemma}
\label{lemma-flat-base-change-blowing-up}
\begin{slogan}
Blowing up commutes with flat base change.
\end{slogan}
Let $X_1 \to X_2$ be a flat morphism of schemes. Let $Z_2 \subset X_2$ be a
closed subscheme. Let $Z_1$ be the inverse image of $Z_2$ in $X_1$.
Let $X'_i$ be the blowup of $Z_i$ in $X_i$. Then there exists a cartesian
diagram
$$
\xymatrix{
X_1' \ar[r] \ar[d] & X_2' \ar[d] \\
X_1 \ar[r] & X_2
}
$$
of schemes.
\end{lemma}
====================================================================================================
080E | divisors-lemma-strict-transform
\begin{lemma}
\label{lemma-strict-transform}
In the situation of Definition \ref{definition-strict-transform}.
\begin{enumerate}
\item The strict transform $X'$ of $X$ is the blowup of $X$ in the closed
subscheme $f^{-1}Z$ of $X$.
\item For a quasi-coherent $\mathcal{O}_X$-module $\mathcal{F}$ the
strict transform $\mathcal{F}'$ is canonically isomorphic to
the pushforward along $X' \to X \times_S S'$ of the strict transform of
$\mathcal{F}$ relative to the blowing up $X' \to X$.
\end{enumerate}
\end{lemma}
====================================================================================================
0DV3 | etale-cohomology-lemma-profinite-group-cohomology-torsion
\begin{lemma}
\label{lemma-profinite-group-cohomology-torsion}
Let $G$ be a profinite topological group.
Then
\begin{enumerate}
\item $H^i(G, M)$ is torsion for $i > 0$ and any $G$-module $M$, and
\item $H^i(G, M) = 0$ if $M$ is a $\mathbf{Q}$-vector space.
\end{enumerate}
\end{lemma}
<<<<< END statements >>>>>


# Stacks proofs that fix the first differential

<<<<< BEGIN spaces-simplicial.tex, lines 1488 to 1600 (09WI, 0D77, 09WJ with proofs) >>>>>
is not commutative, but there is a $2$-morphism $g_n \to g_m \circ f_\varphi$
coming from the maps
$\mathcal{F}(\varphi) : f_\varphi^{-1}\mathcal{F}_m \to \mathcal{F}_n$.
See Sites, Section \ref{sites-section-2-category}.

\begin{lemma}
\label{lemma-simplicial-resolution-Z-site}
In Situation \ref{situation-simplicial-site} and with notation as above
there is a complex
$$
\ldots \to g_{2!}\mathbf{Z} \to g_{1!}\mathbf{Z} \to g_{0!}\mathbf{Z}
$$
of abelian sheaves on $\mathcal{C}_{total}$ which forms a resolution of
the constant sheaf with value $\mathbf{Z}$ on $\mathcal{C}_{total}$.
\end{lemma}

\begin{proof}
We will use the description of the functors $g_{n!}$ in
Lemma \ref{lemma-restriction-to-components-site} without further mention.
As maps of the complex we take $\sum (-1)^i d^n_i$ where
$d^n_i : g_{n!}\mathbf{Z} \to g_{n - 1!}\mathbf{Z}$ is the
adjoint to the map $\mathbf{Z} \to
\bigoplus_{[n - 1] \to [n]} \mathbf{Z} = g_n^{-1}g_{n - 1!}\mathbf{Z}$
corresponding to the factor labeled with $\delta^n_i : [n - 1] \to [n]$.
Then $g_m^{-1}$ applied to the complex gives the complex
$$
\ldots \to
\bigoplus\nolimits_{\alpha \in \Mor_\Delta([2], [m])]} \mathbf{Z} \to
\bigoplus\nolimits_{\alpha \in \Mor_\Delta([1], [m])]} \mathbf{Z} \to
\bigoplus\nolimits_{\alpha \in \Mor_\Delta([0], [m])]} \mathbf{Z}
$$
on $\mathcal{C}_m$.
In other words, this is the complex associated to the
free abelian sheaf on the simplicial set $\Delta[m]$, see
Simplicial, Example \ref{simplicial-example-simplex-simplicial-set}.
Since $\Delta[m]$ is homotopy equivalent to $\Delta[0]$, see
Simplicial, Example \ref{simplicial-example-simplex-contractible},
and since ``taking free abelian sheaf on'' is a functor,
we see that the complex above is homotopy equivalent to
the free abelian sheaf on $\Delta[0]$
(Simplicial, Remark \ref{simplicial-remark-homotopy-better} and
Lemma \ref{simplicial-lemma-homotopy-equivalence-s-N}).
This complex is acyclic in positive degrees
and equal to $\mathbf{Z}$ in degree $0$.
\end{proof}

\begin{lemma}
\label{lemma-cech-complex}
In Situation \ref{situation-simplicial-site}. Let $\mathcal{F}$ be an abelian
sheaf on $\mathcal{C}_{total}$ there is a canonical complex
$$
0 \to \Gamma(\mathcal{C}_{total}, \mathcal{F}) \to
\Gamma(\mathcal{C}_0, \mathcal{F}_0) \to
\Gamma(\mathcal{C}_1, \mathcal{F}_1) \to
\Gamma(\mathcal{C}_2, \mathcal{F}_2) \to \ldots
$$
which is exact in degrees $-1, 0$ and exact everywhere
if $\mathcal{F}$ is injective.
\end{lemma}

\begin{proof}
Observe that
$\Hom(\mathbf{Z}, \mathcal{F}) = \Gamma(\mathcal{C}_{total}, \mathcal{F})$
and
$\Hom(g_{n!}\mathbf{Z}, \mathcal{F}) = \Gamma(\mathcal{C}_n, \mathcal{F}_n)$.
Hence this lemma is an immediate consequence of
Lemma \ref{lemma-simplicial-resolution-Z-site}
and the fact that $\Hom(-, \mathcal{F})$ is exact if
$\mathcal{F}$ is injective.
\end{proof}

\begin{lemma}
\label{lemma-simplicial-sheaf-cohomology-site}
In Situation \ref{situation-simplicial-site}. For $K$ in
$D^+(\mathcal{C}_{total})$ there is a spectral sequence
$(E_r, d_r)_{r \geq 0}$ with
$$
E_1^{p, q} = H^q(\mathcal{C}_p, K_p),\quad
d_1^{p, q} : E_1^{p, q} \to E_1^{p + 1, q}
$$
converging to $H^{p + q}(\mathcal{C}_{total}, K)$.
This spectral sequence is functorial in $K$.
\end{lemma}

\begin{proof}
Let $\mathcal{I}^\bullet$ be a bounded below complex of injectives
representing $K$. Consider the double complex with terms
$$
A^{p, q} = \Gamma(\mathcal{C}_p, \mathcal{I}^q_p)
$$
where the horizontal arrows come from Lemma \ref{lemma-cech-complex}
and the vertical arrows from the differentials of the
complex $\mathcal{I}^\bullet$. The rows of the double complex are exact
in positive degrees and evaluate to
$\Gamma(\mathcal{C}_{total}, \mathcal{I}^q)$ in degree $0$.
On the other hand, since restriction to $\mathcal{C}_p$ is exact
(Lemma \ref{lemma-restriction-to-components-site})
the complex $\mathcal{I}_p^\bullet$ represents $K_p$ in
$D(\mathcal{C}_p)$. The sheaves $\mathcal{I}_p^q$ are injective
abelian sheaves on $\mathcal{C}_p$
(Lemma \ref{lemma-restriction-injective-to-component-site}).
Hence the cohomology of the columns computes the groups
$H^q(\mathcal{C}_p, K_p)$. We conclude by applying
Homology, Lemmas \ref{homology-lemma-first-quadrant-ss} and
\ref{homology-lemma-double-complex-gives-resolution}.
\end{proof}

\begin{remark}
\label{remark-simplicial-cohomology-site}
Assumptions and notation as in
Lemma \ref{lemma-simplicial-sheaf-cohomology-site}
except we do not require $K$ in $D(\mathcal{C}_{total})$
to be bounded below. We claim there is a natural
<<<<< END spaces-simplicial.tex, lines 1488 to 1600 (09WI, 0D77, 09WJ with proofs) >>>>>


# 0DHL as printed, with its proof

<<<<< BEGIN spaces-simplicial.tex, lines 7912 to 7950 >>>>>
\begin{lemma}
\label{lemma-cohomological-descent-for-ph-hypercovering}
Let $S$ be a scheme. Let $X$ be an algebraic space over $S$.
Let $U$ be a simplicial algebraic space over $S$. Let $a : U \to X$
be an augmentation. If $a : U \to X$ is a proper hypercovering of $X$,
then for $K \in D^+(X_\etale)$
$$
K \to Ra_*(a^{-1}K)
$$
is an isomorphism. Here $a : \Sh(U_\etale) \to \Sh(X_\etale)$
is as in Section \ref{section-simplicial-algebraic-spaces}.
\end{lemma}

\begin{proof}
Consider the diagram of Lemma \ref{lemma-compare-simplicial-objects-ph-etale}.
Observe that $Rh_{n, *}h_n^{-1}$ is the identity functor
on $D^+(U_{n, \etale})$ by
More on Cohomology of Spaces, Lemma
\ref{spaces-more-cohomology-lemma-cohomological-descent-etale-ph}.
Hence $Rh_*h^{-1}$ is the identity functor on
$D^+(U_\etale)$ by
Lemma \ref{lemma-direct-image-morphism-simplicial-sites}.
We have
\begin{align*}
Ra_*(a^{-1}K)
& =
Ra_*Rh_*h^{-1}a^{-1}K \\
& =
Rh_{-1, *}Ra_{ph, *}a_{ph}^{-1}(h_{-1})^{-1}K \\
& =
Rh_{-1, *}(h_{-1})^{-1}K \\
& =
K
\end{align*}
The first equality by the discussion above, the second equality
because of the commutativity of the diagram in
Lemma \ref{lemma-compare-simplicial-objects}, the third equality by
Lemma \ref{lemma-hypercovering-X-simple-descent-bounded-abelian}
<<<<< END spaces-simplicial.tex, lines 7912 to 7950 >>>>>


# The library's corrected 0DHL: docstring and statement

<<<<< BEGIN ProperHypercoveringDerivedDescent.lean, lines 298 to 345 >>>>>
attribute [local instance] HasDerivedCategory.standard

/-- **Stacks Project, Tag 0DHL**, corrected statement. Let `S` be a scheme, `X` an algebraic
space over `S`, `U` a simplicial algebraic space over `S` and `a : U → X` an augmentation. If
`a : U → X` is a proper hypercovering of `X`, then for `K ∈ D⁺(X_étale)` with torsion cohomology
sheaves the canonical map

`K → Ra_*(a⁻¹K)`

is an isomorphism, where `a : Sh(U_étale) → Sh(X_étale)` is the morphism of topoi of
Section 0DE7.

Here `X = A.right`, `U = A.left` and `a = A.hom`; `X_étale` is the spaces-étale site of `X`, the
proper hypercovering condition is Section 0DHI (`AlgebraicGeometry.Space.IsProperHypercovering`),
and `D⁺` is the bounded below derived category of abelian sheaves. The map is the unit at `K` of
the adjunction `a⁻¹ ⊣ Ra_*` on `D⁺`, `a⁻¹` being exact and applied degreewise.

The source states this for every `K ∈ D⁺(X_étale)`, and as printed it fails for `K = ℚ`; its proof
cites Stacks 0DGU, a statement about complexes with torsion cohomology sheaves. Counterexample: let
`k` be an algebraically closed field of characteristic `≠ 2`, let `f = y²z - x³ - x²z + z⁴`, and let
`X` be the spectrum of the strict henselization of `k[x, y, z]/(f)` at the origin. The tangent cone
of `X` is the nodal cubic `N = V(y²z - x³ - x²z) ⊂ ℙ²`, and the blow-up `π : Y → X` of the closed
point is regular, with exceptional curve `E ≅ N` (in the chart `z = 1` its equation is
`y² - x³ - x² + z = 0`). Let `U` be the Čech nerve of the proper surjective morphism `π`, a proper
hypercovering of `X`. Since `Y ×_X ⋯ ×_X Y = Δ(Y) ∪ E × ⋯ × E`, closed Mayer-Vietoris gives
`RΓ(U_étale, ℚ) = fib(RΓ(Y, ℚ) ⊕ ℚ → RΓ(E, ℚ))`. As `Y` is normal and connected, `H¹(Y, ℚ) = 0`,
while `H¹(E, ℚ) = ℚ`; hence `H²(U_étale, ℚ) = ℚ`. But `X` is strictly henselian local, so
`H²(X_étale, ℚ) = 0`, and `ℚ → Ra_*a⁻¹ℚ` is not an isomorphism. The torsion hypothesis on `K` is
the correction.

The proof is that of the source: a big ph site `(Spaces/S)_ph` on the algebraic spaces over `S`
exists (`AlgebraicGeometry.BigFppfSite.bigPHSpaceSite`), and in it the square of Tag 0DHJ, the
comparison of ph and étale cohomology of torsion sheaves (Stacks 0DGT, Stacks 0DGU), and descent
along the ph hypercovering `U` of `X` (Stacks 0DA8, Stacks 0D8N) give
`Ra_*a⁻¹K = Rh₋₁,* Ra_{ph,*} a_ph⁻¹ h₋₁⁻¹ K = K`; see
`AlgebraicGeometry.BigPHSpaceSite.isIso_etaleAugmentation_derivedPlusUnit_of_torsion`. -/
@[stacks 0DHL "for `K` with torsion cohomology sheaves; the torsion hypothesis is required: for
  `K = ℚ` the statement is false"]
theorem isIso_etaleAugmentation_derivedPlusUnit_of_isProperHypercovering
    (hA : IsProperHypercovering B S hS A)
    (K : DerivedCategory.Plus (Sheaf (SpacesEtale.topology B S hS A.right) AddCommGrpCat.{u + 1}))
    (hK : ∀ i : ℤ, Stacks.Torsion.torsionSheafProperty _
      ((DerivedCategory.homologyFunctor _ i).obj (DerivedCategory.Plus.ι.obj K))) :
    IsIso ((Stacks.ComparingTopologies.derivedPlusAdjunction
      (abelianInverseImageAdjPushforward (etaleSimplicialSite A).totalTopology
        (etaleAugmentationMorphism A))).unit.app K) :=
  BigPHSpaceSite.isIso_etaleAugmentation_derivedPlusUnit_of_torsion
    (P := B.bigPHSpaceSite S hS) hA K hK
<<<<< END ProperHypercoveringDerivedDescent.lean, lines 298 to 345 >>>>>

