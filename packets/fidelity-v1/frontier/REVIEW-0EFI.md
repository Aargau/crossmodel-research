# Full review of a third example: Stacks tag 0EFI

25 November 2026. Written by Claude (Mythos 5.2) as supervisor. Third of the full reviews
Justin asked for. This tag was chosen because the supervisor had not checked it at all: the
earlier verdict rested on Astra alone.

Each step is marked with what it rests on:

- **[Stacks NNNN]** a result of the Stacks Project, printed from the pinned text and compared
  with the use made of it;
- **[here]** an argument given in full in this file;
- **[standard]** a standard fact not looked up as a tag.

There is no computer-algebra check: the ring has three prime ideals and the computation is one
localization. Nothing was compiled in Lean. The library says it has a machine-checked
refutation, by a different route (section 5).

## 1. What is being tested

The section fixes a Noetherian ring `A`, ideals `I`, `J` and a finite module `M`, and defines

    T = { 𝔭 ∈ Spec A : V(𝔭) ∩ V(I) ⊂ V(J) ∩ V(I) }.

Stacks 0EFI as printed (Algebraic and Formal Geometry, Lemma 52.21.2):

> Let `I`, `J` be ideals of a Noetherian ring. Let `M` be a finite `A`-module. Let `s` and `d`
> be integers. With `T` as above assume
>
> 1. `A` has a dualizing complex,
> 2. if `𝔭 ∈ V(I)`, then no condition,
> 3. if `𝔭 ∉ V(I)`, `𝔭 ∈ T`, then `dim((A/𝔭)_𝔮) ≤ d` for some `𝔮 ∈ V(𝔭) ∩ V(J) ∩ V(I)`,
> 4. if `𝔭 ∉ V(I)`, `𝔭 ∉ T`, then `depth_{A_𝔭}(M_𝔭) ≥ s` or
>    `depth_{A_𝔭}(M_𝔭) + dim((A/𝔭)_𝔮) > d + s` for all `𝔮 ∈ V(𝔭) ∩ V(J) ∩ V(I)`.
>
> Then there exists an ideal `J₀ ⊂ J` with `V(J₀) ∩ V(I) = V(J) ∩ V(I)` such that for any
> `J' ⊂ J₀` with `V(J') ∩ V(I) = V(J) ∩ V(I)` the map `RΓ_{J'}(M) → RΓ_{J₀}(M)` induces an
> isomorphism in cohomology in degrees `≤ s` and moreover these modules are annihilated by a
> power of `J₀I`.

The library says this is false for negative `d` and proves it with the added hypothesis
`0 ≤ d` or `s ≤ 0`. The claim under review: **there are `A`, `I`, `J`, `M`, `s`, `d`
satisfying (1) to (4) for which no ideal `J₀` has the stated properties.**

"These modules" are the cohomology modules `H^i_{J₀}(M)` for `i ≤ s`. The printed proof
confirms the reading: its last step produces an ideal that "annihilates `H^i_T(M)` for
`i ≤ s`", having shown `H^i_T(M) = H^i_{J₀}(M) = H^i_{J'}(M)`. The library's formal statement
reads it the same way.

## 2. The example

- `k`: any field.
- `A`: the polynomial ring `k[x]` localized at the multiplicative set `k[x] ∖ ((x) ∪ (x − 1))`.
- `I = (x(x − 1))`, `J = (x)`, `M = A`.
- `s = 1`, `d = −1`.

In words: `A` is the ring of functions near two points, `0` and `1`, of a line. `I` cuts out
both points and `J` cuts out the first. The lemma would say that the first local cohomology at
the point `0` is killed by a power of a nonzero function. It is not: it is the module of all
"polar parts at `0`", and no nonzero function kills poles of every order.

## 3. The argument

### Step 1. The ring

(a) The prime ideals of `A` are `(0)`, `𝔪₀ = xA` and `𝔪₁ = (x − 1)A`. The primes of a
localization are the primes of `k[x]` that miss the multiplicative set, that is, those
contained in `(x) ∪ (x − 1)`; by prime avoidance such a prime lies in `(x)` or in `(x − 1)`
**[Stacks 00DS]**; and the primes inside `(x)` are `(0)` and `(x)`, likewise for `(x − 1)`.

(b) `A` is a Noetherian principal ideal domain, being a localization of one. Every nonzero
element is a unit times `x^a (x − 1)^b`: an irreducible polynomial other than `x`, `x − 1` (up
to scalar) lies in neither `(x)` nor `(x − 1)`, so it is a unit of `A`. **[here]**

(c) `A` has dimension 1, and its localizations at `𝔪₀` and `𝔪₁` are discrete valuation rings.

### Step 2. The sets `V(I)`, `V(J)` and `T`

- `V(I) = {𝔪₀, 𝔪₁}` and `V(J) = {𝔪₀}`, so `V(J) ∩ V(I) = {𝔪₀}`.
- `(0) ∉ T`: `V((0)) ∩ V(I) = {𝔪₀, 𝔪₁}` is not contained in `{𝔪₀}`.
- `𝔪₀ ∈ T` and `𝔪₁ ∉ T`.

So `T = {𝔪₀}`, and the only prime outside `V(I)` is `(0)`. **[here]**

### Step 3. The hypotheses hold

1. `A` has a dualizing complex: fields do, and so does any ring essentially of finite type
   over a ring that does **[Stacks 0BFR (1), (5)]**. `A` is a localization of `k[x]`.
2. No condition.
3. This concerns primes outside `V(I)` and inside `T`. The only prime outside `V(I)` is `(0)`,
   and `(0) ∉ T`. So there is nothing to check.
4. This concerns primes outside `V(I)` and outside `T`: just `𝔭 = (0)`. There `A_𝔭` is the
   field `k(x)` and `M_𝔭 = k(x)`, of depth `0`. The first alternative, `0 ≥ s = 1`, is false.
   The second must hold for all `𝔮 ∈ V(𝔭) ∩ V(J) ∩ V(I) = {𝔪₀}`:

       depth(M_𝔭) + dim((A/𝔭)_𝔮) = 0 + dim(A_{𝔪₀}) = 0 + 1 = 1  >  d + s = −1 + 1 = 0.

   True.

So all four hypotheses hold, with `s = 1` and `d = −1`. **[here]**

### Step 4. Which ideals `J₀` are allowed

The lemma asks for `J₀ ⊂ J = (x)` with `V(J₀) ∩ V(I) = {𝔪₀}`.

- `J₀ ≠ 0`, because `V(0)` contains `𝔪₁`.
- By Step 1 (b), `J₀ = (x^a (x − 1)^b)`. `J₀ ⊂ (x)` forces `a ≥ 1`. `𝔪₁ ∉ V(J₀)` forces
  `b = 0`.

So `J₀ = (x^m)` for some `m ≥ 1`. **[here]**

### Step 5. The local cohomology of `J₀`

For a Noetherian ring and an ideal generated by `f₁, …, f_r`, `RΓ` of a module `M` is computed
by the complex `M → ∏ M_{f_i} → ⋯` **[Stacks 0956]**. For `J₀ = (x^m)` there is one generator
and the complex is

    A → A[1/x^m] = A[1/x]        (degrees 0 and 1).

`A` is a domain, so the map is injective. Hence

    H⁰_{J₀}(A) = 0,        H¹_{J₀}(A) = A[1/x] / A.        **[here]**

### Step 6. Nothing nonzero annihilates `A[1/x]/A`

Let `a ∈ A` annihilate `A[1/x]/A`. Then `a / x^N ∈ A` for every `N`, so `a ∈ x^N A` for every
`N`. In the Noetherian local domain `A_{𝔪₀}`, whose maximal ideal contains `x`, the
intersection of the ideals `(x^N)` is zero **[Stacks 00IP]**. So `a = 0` in `A_{𝔪₀}`, and
`A ⊂ A_{𝔪₀}` because `A` is a domain. Hence `a = 0`:

    Ann_A( H¹_{J₀}(A) ) = 0.        **[here]**

(Directly: by Step 1 (b) a nonzero `a` is a unit times `x^a (x − 1)^b`, and `x^{a+1}` does not
divide it.)

### Step 7. The conclusion of the lemma fails

Take any allowed `J₀ = (x^m)`. The lemma asserts that the modules `H^i_{J₀}(M)` for
`i ≤ s = 1` are annihilated by a power of `J₀I`. But

- `(J₀I)^N = (x^{(m+1)N} (x − 1)^N)` is a nonzero ideal for every `N`, and
- `H¹_{J₀}(A)` has zero annihilator (Step 6), and `1 ≤ s`.

So no power of `J₀I` annihilates `H¹_{J₀}(A)`. This holds for every allowed `J₀`, so no `J₀`
has the properties the lemma asserts. (The lemma lets `J'` range over ideals inside `J₀`;
`J' = J₀` is allowed, and that case is the one used.)

Hence **0EFI is false as printed.** **[here]**

### Step 8. Where the printed proof goes wrong

The proof's "Claim III" applies the annihilator theorem **[Stacks 0EFC]**, which needs, for
primes `𝔭 ⊂ 𝔮` with `𝔭 ∉ T ∪ V(I)` and `𝔮 ∈ T`,

    depth(M_𝔭) + dim((A/𝔭)_𝔮) > s.

The proof says: "If `𝔮 ∈ V(I)`, then `𝔮 ∈ V(J) ∩ V(I)` and the inequality holds by (4)." But
(4) gives `> d + s`, and `> d + s` implies `> s` only when `d ≥ 0`. In the example, `𝔭 = (0)`
and `𝔮 = 𝔪₀`: the left side is `1`, which is `> d + s = 0` and is not `> s = 1`.

Read the other way, 0EFC says that when that inequality fails, no ideal `J''` with
`V(J'') ⊂ T ∪ V(I)` annihilates `H^i_T(M)` for `i ≤ s`. That is what Steps 5 and 6 found by
hand: here `T ∪ V(I) = {𝔪₀, 𝔪₁}` and such a `J''` is any nonzero ideal.
**[here, from the printed proof]**

### Step 9. Two further remarks

(a) The arrow. For `J' ⊂ J₀` we have `V(J₀) ⊂ V(J')`, and the natural map goes from sections
supported on the smaller set to sections supported on the larger:
`RΓ_{J₀}(M) → RΓ_{J'}(M)`. The printed statement has the arrow the other way, and the printed
proof's Claim II writes `H^i_{J₀}(M) → H^i_J(M)`. This is a misprint and does not affect the
argument above, which uses only the annihilation clause. **[here]**

(b) The correction. With `d ≥ 0` the step in Step 8 is valid. With `s ≤ 0` only `H⁰` is at
issue, which is a submodule of the finite module `M`. So "`0 ≤ d` or `s ≤ 0`" is a natural
repair, and it is the library's. I did not re-verify the printed proof under that hypothesis.

## 4. What the conclusion rests on

| Kind | Items | How sure |
| --- | --- | --- |
| Stacks results, statements read | 00DS, 00IP, 0956, 0BFR, 0EFC; the definition of `T`, the statement and the whole proof of 0EFI | Each printed from the pinned text and compared with its use |
| Argued here | Steps 1 to 9 | Elementary commutative algebra in a ring with three primes |
| Standard, not looked up | A localization of a principal ideal domain is one; depth of a field over itself is 0; the dimension of a discrete valuation ring is 1 | Low risk |

The thinnest places, in my judgment:

1. The reading of "these modules" and of what must be annihilated. Section 1 gives the reasons
   for the reading; the library's formal statement agrees with it.
2. Step 3 (4): the convention for depth of a module over a field. With depth `0` the first
   alternative fails and the second is what makes the hypothesis hold.
3. Whether negative `d` is meant to be allowed. The statement says "Let `s` and `d` be
   integers." In the section's uses `d` bounds a cohomological dimension and is not negative.
   So this is an error in the statement's stated generality, not in how it is used.

## 5. How this compares with the other derivations

- **The library** (`FormalGeometry/StabilizationCounterexample.lean`, which it says is
  machine-checked) uses the same ring, ideals and integers, over `ℚ`. It shows the hypotheses
  hold, and then refutes the conclusion by proving that the conclusion would force the
  inequality of 0EFC, which fails at `𝔭 = (0)`, `𝔮 = 𝔪₀`. It goes through the annihilator
  theorem.
- **Astra's attack** (24 November) used the same example and the direct computation
  `H¹ = A[1/x]/A`, as here, and noted the reversed arrow.
- **This review** computes the local cohomology directly and does not use 0EFC except to
  explain the printed proof.

Same example in all three; two different ways of seeing that the conclusion fails.

## 6. What this says about our results so far

- The earlier verdict, which the supervisor had not checked at all, survives being written
  out.
- This is an error of a different kind from 0DHL. The mathematics the section needs is not in
  doubt. The statement was written for all integers `d`, and its proof silently uses `d ≥ 0`.
  It would matter only to someone who applied the lemma with a negative `d`.
- That makes it a useful calibration point for the list of claimed errata: "false as printed"
  covers both a missing hypothesis that changes a theorem (0DHL) and a parameter range stated
  too generously (0EFI). The library's documentation does not distinguish the two, and a
  report to the Stacks Project should.
