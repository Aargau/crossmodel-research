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

1. `A` has a dualizing complex: fields are on the list of **[Stacks 0BFR (1)]**, and so is any
   algebra essentially of finite type over a ring on the list **[Stacks 0BFR (5)]**. `A` is a
   localization of `k[x]`, so it is essentially of finite type over the field `k`.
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

Other readings do not rescue the sentence. If `J'` had to be strictly smaller, take
`J' = (x^{m+1})`: its first local cohomology is the same module `A[1/x]/A`. If the exponent
were allowed to depend on the degree or on `J'`, it would still have to work for this one
module.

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

(b) The correction. The library's corrected statement,
`Stacks.Algebraization.exists_isStabilizingData_of_nonneg_or_nonpos`, assumes `0 ≤ d` or
`s ≤ 0`.

- With `d ≥ 0` the step in Step 8 is valid. I did not re-verify the rest of the printed proof
  under that hypothesis.
- With `s ≤ 0` the conclusion holds with none of (1) to (4). For `s < 0` every module in
  question is zero. For `s = 0` only `H⁰_K(M)`, the submodule of `M` of elements killed by a
  power of `K`, is at issue. Call an ideal `K` admissible if `K ⊂ J` and
  `V(K) ∩ V(I) = V(J) ∩ V(I)`. A product of two admissible ideals is admissible, and
  `H⁰_{K₁K₂}(M)` contains both `H⁰_{K₁}(M)` and `H⁰_{K₂}(M)`, so these submodules form a
  directed family; `M` is Noetherian, so the family has a largest member `H⁰_{J₀}(M)`. For
  admissible `J' ⊂ J₀`, `H⁰_{J'}(M)` contains `H⁰_{J₀}(M)` and is no larger, so they are
  equal; and the finitely generated module `H⁰_{J₀}(M)` is killed by a power of `J₀`.
  **[here; the argument is Astra's, from its referee report, and I checked it]**

So "`0 ≤ d` or `s ≤ 0`" is a sound repair of the parameters. The arrow of (a) should be
corrected with it.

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
   integers." In the lemma printed just before it, `d` bounds a cohomological dimension; that
   is a hypothesis of that lemma and not of 0EFI. I did not read the later uses of 0EFI, so I
   cannot say whether any of them takes `d` negative.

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
- In my judgment this is an error of a different kind from 0DHL. The statement was written for
  all integers `d`, and its proof silently uses `d ≥ 0`. It matters to someone who applies the
  lemma with a negative `d`; whether anyone does, I did not check.
- That makes it a useful calibration point for the list of claimed errata: "false as printed"
  covers both a missing hypothesis that changes a theorem (0DHL) and a parameter range stated
  too generously (0EFI). A report to the Stacks Project should say which kind each one is.

## 7. The referee report

The first draft of sections 1 to 6 was given to Astra with the full text of every cited Stacks
statement, the whole Stacks section up to the end of the printed proof of 0EFI, and the
library's formal statement of the hypotheses and conclusion with its own refutation. It was
told to treat the write-up as a stranger's and find what is wrong. Prompt, answer and run
record: `review-astra/REVIEW-0EFI-ATTACK-BRIEF.md` and `review-astra/review-0EFI.*`.

Its verdict: "The counterexample is sound." Steps 1 to 8 and Step 9 (a) were marked "holds".
It reports having checked the ring, the hypotheses, the local cohomology and the annihilator
itself. It confirmed that negative `d` is expressly allowed, that the Stacks convention gives
the field `k(x)` depth zero, and that no fair reading of "these modules" rescues the sentence.

What it found, and what was done:

| Finding | Checked | Change |
| --- | --- | --- |
| Step 9 (b): calling "`0 ≤ d` or `s ≤ 0`" a natural repair is not a justification. For `s < 0` the groups vanish; for `s = 0` stabilization has to be argued, and it gave the argument | Its argument is correct: admissible ideals are closed under products, the `H⁰` form a directed family in a Noetherian module | Step 9 (b) now contains it |
| Step 3 (1): 0BFR (5) is about algebras over the rings listed above it, not over any ring with a dualizing complex | Right | Reworded |
| Step 7: even a strict-containment reading, or an exponent depending on `i` or `J'`, fails | Right | Added |
| Sections 4 to 6 went beyond the evidence: "the section's uses" of `d`, the library's documentation as a whole, and the correction as a disjunction were not in what was supplied | Right about the first two. The disjunction is in the library's corrected declaration, seen on 24 November | Section 4 and section 6 reworded; the declaration is now named |
| The reversed arrow is a separate error that survives the parameter fix | Right | Said in Step 9 (b) |

It also found something that is not about this review: a second, repairable slip in the
printed proof of 0EFI, in "Claim I". The proof picks an infinite subfamily of primes on which
a dimension function is constant and then uses semicontinuity at the generic point of
`V(𝔭)`. That needs the subfamily to be dense in `V(𝔭)`, and an infinite subfamily need not
be. A dense one exists, because the family is dense, `V(𝔭)` is irreducible, and the function
takes finitely many values. I checked the logic of this remark and agree. It does not arise in
the example, where the set `B` of the proof is empty. I did not check the rest of Claim I.

So the referee found one real gap in my write-up (the unargued repair), three overstatements,
and one further slip in the textbook's proof that neither the library's excerpt nor my review
had mentioned.

