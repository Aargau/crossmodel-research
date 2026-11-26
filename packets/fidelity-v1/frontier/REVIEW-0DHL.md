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

The library says this is false as printed, and proves it with the added hypothesis that `K`
has torsion cohomology sheaves. The claim under review: **there is a proper hypercovering
`a : U → X` of schemes for which `ℚ → Ra_* a⁻¹ ℚ` is not an isomorphism.** That refutes the
unrestricted statement. It does not decide, for each individual `K`, whether the map is an
isomorphism; torsion is a sufficient correction, and this review does not ask whether it is
the weakest one.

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
  The first is `π`. The second is the identity. For the third: the Čech nerve is the
  0-coskeleton of `Y` over `X`, since its `p`-th term is the `(p + 1)`-fold fibre product, and
  a 0-coskeleton is `n`-coskeletal for every `n ≥ 0` **[Stacks 018B (3)]**, so these maps are
  isomorphisms.

So `a : U → X` is a proper hypercovering and `ℚ` is an object of `D⁺(X_étale)`. **[here]**

### Step 2. What the lemma would force

Suppose `ℚ → Ra_* a⁻¹ ℚ` is an isomorphism. Apply `RΓ(X_étale, −)`.

- `RΓ(X_étale, Ra_* G) = RΓ(U_étale, G)` for the morphism of topoi `a`
  **[Stacks 08J6]**: `a_*` preserves injectives because its left adjoint `a⁻¹` is exact, and
  `Γ(X, a_* −) = Γ(U, −)`. The Stacks Project's own proof of 0DHM uses exactly this, citing
  the same remark.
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
generic fibre `V ×_Z η` is étale over the field `K`, so it is a disjoint union of points
**[Stacks 02GL]**, and these are exactly the generic points of the `V_i`, hence finite in
number: an étale map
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

Define `ν : ℙ¹ → E` by `[u : v] ↦ [v(u² − v²) : u(u² − v²) : v³]`. In the chart `z = 1`, with
`t = u/v`, this is `t ↦ (t² − 1, t(t² − 1))`. It lands on the cubic and has no base point.
Exactly two points, `u = v` and `u = −v`, go to the node `n`; only `[1 : 0]` goes to the point
at infinity `[0 : 1 : 0]`; every other point of `E` has one preimage, `t = y/x`
**[machine, check C]**. So `ν` is proper with finite fibres, hence finite **[standard]**.

For a finite morphism the stalk of `ν_* ℚ` at a geometric point is `ℚ` to the number of
geometric points above it **[Stacks 03QP (1)]**. So `ℚ_E → ν_* ℚ` is an isomorphism on stalks
away from `n` and is the diagonal `ℚ → ℚ²` at `n`. Let `C` be its cokernel. The stalk of `C`
is `0` away from `n` and `ℚ² / ℚ ≅ ℚ` at `n`, the isomorphism being the difference of the two
branches. The adjunction map `C → i_{n*} i_n⁻¹ C` is then an isomorphism on every stalk
**[Stacks 04FX]**, and `i_n⁻¹ C` is the constant sheaf `ℚ` on the point `n`. So `C ≅ i_{n*} ℚ`,
and there is a short exact sequence of sheaves on `E`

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
  `F = ℚ` the term `E_∞^{1,1} ≠ 0` would have to be a piece of `H²(X, ℚ) = 0`. This needs the
  spectral sequence of 0DHP to be the one of Step 9. It is: the printed proof of 0DHP reads, in
  full, "Immediate consequence of Lemmas [0DHM] and [09WJ]", so it is the spectral sequence of
  09WJ with its abutment rewritten by 0DHM. (Read in the text after Astra's referee report
  pointed out the gap.) 0DHP speaks of a "ph hypercovering"; the section says a proper
  surjective map is a ph covering, and its proof goes through the proper case, 0DHM.

Where the textbook's proof goes wrong, read in the text: the proof of 0DHL cites 0DGU for every
`K ∈ D⁺`, and 0DGU is stated only for `K` with torsion cohomology sheaves.

## 4. What the conclusion rests on

| Kind | Items | How sure |
| --- | --- | --- |
| Machine-checked | The singular locus of `V(f)`; the three blowup charts; the exceptional cubic and its node; the parametrization, affine and projective; the sign arithmetic of Step 8. 26 checks | Polynomial identities and Gröbner bases over `ℚ`. Characteristic 0 only |
| Stacks results, statements read | 018B, 02GL, 02NS, 02OS, 031S, 033M, 034F, 0363, 037D, 0385, 03QC, 03QO, 03QP, 03QT, 04FX, 04GP, 06DI, 06LJ, 0805, 080E, 08J6, 09WI, 09WJ, 0D77, 0DV3 | I printed each statement from the pinned text and compared it with the use made of it. For 09WJ the needed fact (the form of `d₁`) is in the proofs of 09WI and 09WJ, which I read. Sections cited without a single lemma: 0A2M, 0DE7, 0DHI |
| Argued here | Steps 1, 2, 4 (e)(f), 5, 6, 7, 8, 9 | Short arguments; each is the kind a referee would accept, and each could contain a slip of mine |
| Standard, not looked up | Inverse image of a constant sheaf is constant; a non-constant map of projective curves is finite; a hypersurface is Cohen–Macaulay; a filtered colimit of étale algebras is flat; sections of a constant sheaf are locally constant functions | Low risk |

The thinnest places, in my judgment:

1. Step 4 (d)(e), the passage from the affine surface to its strict henselization. It is
   routine, but it is where several facts are chained and none is machine-checked.
2. Step 9, the identification of `d₁`. It comes from reading the proof of 09WJ, not from a
   stated lemma.
3. Step 6, the finiteness of `ν` and the identification of the cokernel. Both were gaps in the
   first draft and were filled after the referee report (section 7).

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

One difference in strength. This review proves `H²(U, ℚ) ≠ 0`, which is all the refutation
needs. The library's docstring and the argument Justin pasted say more: `H²(U, ℚ) = ℚ`, so the
map in degree two is `0 → ℚ`. The equality also needs `H²(Y, ℚ) = 0`. That is true, and follows
by pushing Step 5 one degree further (`R^q j_* ℚ = 0` for `q > 0`, because the generic fibres
of étale maps to `Y` are finite unions of spectra of fields, whose higher rational cohomology
vanishes), but neither the docstring nor the pasted argument says so, and it is not written
out here.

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
- A full review of one example took a computer-algebra script and the reading of some
  twenty-five textbook statements. The earlier verdict took one reading of a docstring. The
  verdict did not change; the confidence, and the list of what it rests on, did.
- This is one example of fourteen checked and about eighty claimed. It says nothing about the
  others.

## 7. The referee report

The first draft of sections 1 to 6 was given to Astra with the script, its output, the full
text of every cited Stacks statement, the Stacks proofs of 09WI, 0D77 and 09WJ, the printed
0DHL with its proof, and the library's docstring. It was asked to referee line by line and
find what is wrong. Prompt, answer and run record: `review-astra/REVIEW-0DHL-ATTACK-BRIEF.md`
and `review-astra/review-0DHL.*`.

Its verdict: "The counterexample is sound." Every step of section 3 was marked "holds" except
Step 6 and the remark on 0DHP. It reports having checked the chart and fibre arguments, the
sheaf maps, the signs and the spectral-sequence deductions by doing the mathematics, and
having accepted the Gröbner output without rerunning it.

What it found, and what was done:

| Finding | Checked | Change |
| --- | --- | --- |
| 0DHP: the verdict needs the first differential of 0DHP's spectral sequence to be the one of Step 9, and the draft did not check this | The printed proof of 0DHP is "Immediate consequence of Lemmas [0DHM] and [09WJ]" | Step 10 now quotes it |
| Step 6: the parametrization was checked only in one affine chart; nothing was said about the point at infinity, so finiteness was not justified | Its formula `[u : v] ↦ [v(u² − v²) : u(u² − v²) : v³]` is right; four machine checks added (on the cubic, no base point, one point over infinity, two over the node) | Step 6 rewritten with the projective map |
| Step 6: 04FX describes stalks of a pushforward; it does not by itself identify the cokernel with `i_{n*} ℚ` | Right. The adjunction map `C → i_{n*} i_n⁻¹ C` supplies it | Step 6 now gives that argument |
| Step 1: 018B propagates coskeletality once it is established; the draft did not say why the Čech nerve is a 0-coskeleton | Right | One sentence added |
| Step 5 (a): 02GL allows an infinite disjoint union; finiteness comes from the finitely many components of `V` | Right | Wording fixed |
| The library's docstring claims `H²(U, ℚ) = ℚ`, which needs `H²(Y, ℚ) = 0`, and does not argue it | Right; the review needs only nonvanishing | Noted in section 5 |
| "False unless `K` has torsion cohomology sheaves" overstates: the example refutes the unrestricted statement and does not show torsion is necessary for each `K` | Right | Section 1 reworded |
| Step 2: the composition can be proved directly | The Stacks Project states it as Remark 08J6, and its own proof of 0DHM cites that remark | Step 2 now cites 08J6 |

It found no reading of the definitions under which the example fails to contradict 0DHL. It
could not check, from what it was given: the section-level references, the two Lean
attributes for 0DHM and 0DHP, and the remarks about our earlier screens.

What a referee from the other model family added here: no change to the verdict, three
places where the write-up asserted more than it had shown (Step 6 twice, 0DHP once), and one
overstatement. All three gaps were real and all were fillable.

