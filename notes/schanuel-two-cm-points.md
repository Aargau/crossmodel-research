# Schanuel at two CM points: framework and directions

Nov 19, 2026 · @Justin Bronder

## Summary

The target is one explicit case of Schanuel's conjecture: that π, e^π and e^(π√3) are algebraically independent over ℚ. It is still open. The first route this note proposed, a reduction to two conjectures C1 and C2, was refuted on 19 November 2026: the two conjectures cannot both hold.

A second route, proposed on 20 November 2026, tried to separate the two CM points 11-adically. It is closed as well: the local calculation is correct, but it carries no information about the nomes.

- **Question:** is Y = e^(π√3) transcendental over ℚ(π, e^π)? Nesterenko gives rank 2, and the third degree is missing.
- **Effort:** a two-variable auxiliary function on a Γ-free ring at the CM points i and ρ, whose size count clears the rank-3 threshold. Then a reduction of the target to C1 (small-height non-vanishing) plus C2 (a pair-strength measure for π and e^π).
- **Findings:** C1 implies the negation of C2 by an elementary slicing argument, so the reduction is vacuous. The argument was re-derived independently and checked numerically. C1 is false if C2 holds, and C2 is unproved.
- **Open questions and directions:** the target itself, a pair-strength measure for (π, e^π), and any mechanism that proves non-vanishing at two CM points at once. New attempts must first pass the slicing test.

The ideas come from a three-way exchange between the user, Claude and Astra. Astra contributed the eight-function clean ring, the first mimic, the Schanuel argument on (p, √3p, ip), the A(u)·G example, the derivative values at ρ, and the slicing argument that refutes the reduction. An external audit formalized that argument, and a later Claude session re-derived it alongside an independent referee agent.

## The question

Are π, e^π and e^(π√3) algebraically independent over ℚ? Known theorems give transcendence degree 2, so the question is whether Y = e^(π√3) is transcendental over ℚ(π, e^π).

### Target and notation

The tuple is (iπ, π, √3·π). It is ℚ-linearly independent because 1, i and √3 are. Its exponentials are −1, e^π and e^(π√3).

| Symbol | Meaning |
| --- | --- |
| X | e^π |
| Y | e^(π√3) |
| Z | e^(iπ√3), used only on the exponent side |
| q₁ | e^(−2π) = X^(−2), the nome at τ = i (j = 1728) |
| q₂ | −e^(−π√3) = −Y^(−1), the nome at τ = ρ = e^(2πi/3) (j = 0) |
| E₂, E₄, E₆ | Eisenstein series in q (Ramanujan's P, Q, R) |
| D | q·d/dq |
| ω | the point (π, X, Y) |

Schanuel's conjecture for this tuple says exactly:

```latex
\operatorname{trdeg}_{\mathbb Q}\,\mathbb Q\bigl(\pi,\ e^{\pi},\ e^{\pi\sqrt3}\bigr)=3
```

Given Nesterenko's theorem, this is equivalent to: Y is transcendental over ℚ(π, X). That is the proof target.

The tuple was chosen because i and ρ are two non-isogenous CM points, each carrying its own Nesterenko theorem. The choice is analytic. The motivic prediction for the tuple is just Schanuel's 3, since e^π is a nome and not a period of the CM curve.

### What is proved

Two families of theorems apply, and their reach does not overlap.

| Result | Statement | What it sees |
| --- | --- | --- |
| Nesterenko (1996), τ = i | π, e^π, Γ(1/4) are algebraically independent | π with one nome |
| Nesterenko (1996), τ = ρ | π, e^(π√3), Γ(1/3) are algebraically independent | π with the other nome |
| Gel'fond (1949) | For algebraic α ≠ 0 with a nonzero log α, and algebraic β of degree d ≥ 3, at least two of α^β, …, α^(β^(d−1)) are independent | X, Y, Z but never π |

Applying Gel'fond with α = −1, log α = iπ and β = e^(iπ/6) (degree 4) gives the three numbers below. Hence trdeg ℚ(X, Y, Z) ≥ 2.

```latex
(-1)^{\beta}=e^{-\pi/2}e^{i\pi\sqrt3/2},\qquad (-1)^{\beta^2}=i\,e^{-\pi\sqrt3/2},\qquad (-1)^{\beta^3}=e^{-\pi}
```

#### The two failure cases

Suppose the target fails, so trdeg ℚ(π, X, Y) = 2. Put K = ℚ(X, Y). The split is exhaustive.

| Case | Hypothesis | What follows | Tool that reaches it |
| --- | --- | --- | --- |
| A | trdeg K = 1: a relation R(X, Y) = 0 over ℚ | Z is transcendental over K (Gel'fond). π is transcendental over K (Nesterenko). Whether π and Z are independent over K is open. | Exponent side only |
| B | trdeg K = 2, and π is algebraic over K | The minimal relation P(π, X, Y) = 0 involves all three variables, since every pair is independent. Gel'fond gives nothing. | None so far |

Three statements that look alike are different:

- Y transcendental over ℚ(π, X): equivalent to success.
- X and Y independent over ℚ: equivalent to excluding Case A only.
- π transcendental over ℚ(X, Y): equivalent to excluding Case B only.

A two-point argument that proves only the second leaves Case B intact.

### The free entry iπ, and two mimics

Any proof must use e^(iπ) = −1. For a bare tuple (ℓ, √3ℓ), Schanuel promises only rank 2 for (ℓ, e^ℓ, e^(√3ℓ)). The third degree at ℓ = π comes from adding iπ at no cost: it is linearly independent, algebraic over π, and its exponential is algebraic.

Equivalently, X = (−1)^(−i) is an algebraic power of an algebraic number. Both known tools use this. Gel'fond needs α algebraic, and Nesterenko needs τ to be a CM point.

Two mimics share every other feature of (π, X, Y) and satisfy a relation. An argument that would apply equally to a mimic is wrong.

| Mimic | Definition | Relation | Status |
| --- | --- | --- | --- |
| A (Astra) | real x in (1, 4) with x^√3 = x + 1 | x^√3 − x − 1 = 0, linear over ℚ | Unconditional: x and x^√3 are transcendental (Gel'fond–Schneider) and multiplicatively independent |
| B | real x in (1, 4), x ≠ 1, with x^√3 = x + log x; put p = log x, y = x^√3 | y = x + p, involving all three | Existence unconditional. Pairwise independence of p, x, y follows from Schanuel for (p, √3p), not unconditionally |

Existence for mimic B: h(x) = x^√3 − x − log x has h(1) = 0, h′(1) = √3 − 2 < 0 and h(4) > 0.

Why the mimics do not contradict Schanuel (Astra): apply it to (p, √3p, ip). The relation caps trdeg ℚ(p, x, y) at 2, so x^i must be transcendental over ℚ(p, x, y). For p = π that escape is closed, because e^(ip) = −1.

## The effort

The work so far has three steps: a two-nome construction whose size count clears the rank-3 threshold, a reduction of the target to two conjectures, and a refutation of that reduction followed by independent checks.

### The two-nome construction

A two-variable auxiliary function built from a ring that is free of Γ-values at both CM points reaches size exp(−cN⁴), against a rank-3 threshold near exp(−N³ log N). That is a count, not a proof.

#### CM evaluations

|  | τ = i (q₁) | τ = ρ (q₂) |
| --- | --- | --- |
| E₂ | 3/π | 2√3/π |
| E₄ | algebraic multiple of Γ(1/4)⁸/π⁶ | 0 |
| E₆ | 0 | algebraic multiple of Γ(1/3)¹⁸/π¹² |
| D E₂ | involves E₄(i), so Γ(1/4) | 1/π² |

Ramanujan's system, and the second derivative of E₂:

```latex
DE_2=\frac{E_2^2-E_4}{12},\quad DE_4=\frac{E_2E_4-E_6}{3},\quad DE_6=\frac{E_2E_6-E_4^2}{2},\quad D^2E_2=\frac{E_2^3-3E_2E_4+2E_6}{72}
```

#### The clean ring (Astra)

Set A = E₄E₆ and B = E₄²E₆. Both vanish at i and at ρ. Since E₄ = B/A and E₆ = A²/B, the four functions q, E₂, A, B are algebraically independent.

So ℤ\[q, E₂, A, B\] evaluates into ℚ(π, X) at q₁ and into ℚ̄(π, Y) at q₂, at order zero, with no division.

#### The auxiliary function and its specialization

- **F(u, v):** a polynomial with integer coefficients, of degree at most N in each of the eight functions u, E₂(u), A(u), B(u), v, E₂(v), A(v), B(v). It is an integer power series in two independent variables.
- **J\_M:** the map taking F to its Taylor coefficients of total order below M at the origin.
- **S:** the CM specialization, sending (u, E₂(u), A(u), B(u); v, E₂(v), A(v), B(v)) to (U, 3T, 0, 0; V, 2√3·T, 0, 0). S(F) is the part of F of degree zero in the A's and B's, a polynomial in U, V, T.
- **Value:** F(q₁, q₂) = S(F)(q₁, q₂, 1/π), a polynomial in 1/X, 1/Y, 1/π of degree about N.

#### The count

1. About N⁸ coefficients. Vanishing to order M costs M(M+1)/2 conditions, so M ≈ cN⁴ with a fixed fraction of freedom left.
2. Siegel's lemma gives coefficients of log-height O(N log N), because the generators have polynomially bounded Fourier coefficients.
3. A Cauchy estimate on a fixed bidisc gives |F(q₁, q₂)| ≤ exp(−c′N⁴).
4. Rank 3 needs smallness well beyond exp(−C·N³ log N). The count clears it.

| Ring used | Functions | Exponent reached | Target | Exponent needed |
| --- | --- | --- | --- | --- |
| Clean at both points, ℤ\[q, E₂, A, B\] | 8 | 4 | rank 3 for π, X, Y | above 3: clears |
| Full ring at q₁, clean at q₂ | 8 | 4 | rank 4 for π, X, Γ(1/4), Y | above 4: borderline miss |
| Full ring at both | 8 | 4 | rank 5 with both Γ-values | above 5: miss |
| Earlier attempt, ℤ\[q, E₂, E₄E₆\] at both | 6 | 3 | rank 3 | above 3: superseded |

Discarding the Γ-values at both points gets closest. A rank-4 bound for ℚ(π, X, Γ(1/4), Y) would also settle the target, but the count does not reach it.

### The proposed reduction: C1 and C2

Together, C1 and C2 imply the target, but they cannot both hold, so the implication is vacuous (see Findings). Neither is proved or disproved on its own, and C2 does not mention Y at all.

#### C1: small-height non-vanishing

There are constants c, C > 0 such that, for arbitrarily large N, some F exists with all of:

- F lies in ℤ\[u, E₂(u), A(u), B(u), v, E₂(v), A(v), B(v)\], of degree at most N in each generator;
- its coefficients have log-height at most C·N log N;
- it vanishes to order at least cN⁴ at the origin;
- S(F)(q₁, q₂, 1/π) ≠ 0.

**C1′, a sufficient and checkable form.** Two such auxiliaries F₁, F₂ exist whose specializations S(F₁), S(F₂) are coprime in ℚ\[U, V, T\]. Under the failure hypothesis the relations among π, X, Y form a height-one prime, hence a principal ideal (R). R cannot divide two coprime polynomials, so one of them is nonzero at ω. C1′ falls with C1, because slicing needs only S(F) ≠ 0 as a polynomial.

#### C2: a pair-strength measure for π and e^π

For each fixed C there is a function φ(N) = o(N⁴) such that every nonzero Q in ℤ\[x, y\] of degree at most CN and log-height at most C·N log N satisfies:

```latex
\bigl|Q(\pi,e^{\pi})\bigr|\ \ge\ \exp\bigl(-\varphi(N)\bigr)
```

The generic expectation for a pair is φ ≈ N³ log N. No measure specific to the pair was found. The sourced bound is inherited from the triple with Γ(1/4) and has exponent (N + log H)^(4+ε), which is too weak.

#### How they combine

1. Assume failure: Y is algebraic over ℚ(π, X), of some degree d.
2. C1 gives F with S(F)(ω) ≠ 0. The count gives |S(F)(ω)| ≤ exp(−c′N⁴).
3. Take the norm from ℚ(π, X, Y) down to ℚ(π, X) and clear denominators. The result is a nonzero Q(π, X) of degree O(N) and log-height O(N log N), with |Q| ≤ exp(−c′N⁴ + O(N log N)).
4. C2 gives |Q| ≥ exp(−o(N⁴)). For large N this is a contradiction.

So Y is transcendental over ℚ(π, X). The norm step is standard but its constants depend on d, which is why C1 is needed for arbitrarily large N.

If C2 is out of reach, the alternative is a criterion of Philippon type. That replaces C2 by a lower bound on |S(F)(ω)|, or by a family of auxiliaries with no common zero near ω.

### Refutation, audit and verification

The reduction was refuted the day it was written, 19 November 2026, and the refutation has since been checked independently.

| Step | By | Outcome |
| --- | --- | --- |
| 1. Framework and reduction | The user, Claude, Astra | The first version of this note |
| 2. Slicing argument | Astra | C1 implies not C2. Accepted by Claude after a step-by-step check |
| 3. Formal audit of "C1 ⟺ C-one ⟹ not C2", with a scope assessment | External audit supplied by the user | Chain valid. It extends to the ρ point and to weighted order. An escape window exists in an oversampled regime |
| 4. Two independent re-derivations | A later Claude session, and a referee agent that did not see its reasoning | No gap found. Five corrections to the audit |
| 5. Computations | The same two | Special values, the coefficient bound, exact rank tests, a toy lattice, a direct probe of the pair |
| 6. Literature check | The later Claude session | Nesterenko's theorem confirmed. A pair-strength measure exists for (π, Γ(1/4)); none was found for (π, e^π) |

### A second route: separating the CM points at 11

On 20 November 2026 Astra proposed an arithmetic replacement for the missing non-vanishing step, and wrote a referee request for it. Claude refereed it the same day, and Astra then proved two refinements.

The proposal works on the modular curve X₀(2), with coordinate t(τ) = (η(τ)/η(2τ))²⁴ and the input points τ₁ = i/2 and τ₂ = ρ. Their nomes are 1/X and −1/Y. The two points have t-coordinates 8 and −256, which agree modulo 11. Blowing up at (11, t − 8) and using z = (t − 8)/11 separates them, with residues 0 and 9.

The hope was that this separation would prevent cancellation in an auxiliary function whose complex value controls an integer polynomial in π, X and Y. No such auxiliary was exhibited. The route is closed: see Findings.

## Findings

The reduction is vacuous: C1 implies the negation of C2, by an argument that uses no transcendence theory. Whether C1 itself is false depends on a measure for the pair (π, e^π) that nobody has proved.

### The reduction is vacuous

**Theorem.** C1 and C2 cannot both hold. The same is true with e^(π√3) in place of e^π in C2. The proof is elementary and passes through a one-variable statement.

**C-one.** There are constants c′, C′ > 0 such that, for arbitrarily large N, some h in ℤ\[s, t, a, b\] has all of:

- degree at most N in each variable, and log-height at most C′·N log N;
- h(q, E₂(q), A(q), B(q)) vanishes to order at least c′N⁴ at q = 0;
- h̄ = h(s, t, 0, 0) is not the zero polynomial.

The proof has five steps.

1. **Slice.** Write F as a power series in v. Its coefficient g\_k is a polynomial in the first block of generators. Order cN⁴ at the origin forces g\_k to vanish to order at least cN⁴ − k in u, hence at least cN⁴/2 for k ≤ cN⁴/2.
2. **Height.** A Cauchy estimate, organized by modular weight, gives log H(g\_k) ≤ (C + 78)·N log N + O(N) for those k.
3. **Two branches.** If some such g\_k has nonzero specialization, it is a C-one witness. If none has, the coefficients H\_αβ of s^α·t^β in F(s, t, 0, 0; ·) vanish to order above cN⁴/2 in v, at no cost in height, and S(F) ≠ 0 makes one of them a witness.
4. **Small value.** For a witness h put Q(P, W) = P^N·W^(2N)·h̄(W^(−2), 3/P), a nonzero integer polynomial of degree at most 3N. Since A and B vanish at q₁, Q(π, e^π) equals π^N·e^(2πN) times the value of h at q₁. The Schwarz lemma on |q| ≤ 1/2 gives |Q(π, e^π)| ≤ exp(−c′(2π − log 2)·N⁴ + C′·N log N + O(N)).
5. **Contradiction.** C2 at the fixed constant max(3, C′ + 2) gives |Q(π, e^π)| ≥ exp(−o(N⁴)). The two bounds clash for large N.

So C1 implies C-one with c′ = c/2 and C′ = C + 79, and C-one contradicts C2. Conversely C-one implies C1: take F = h in the first block, and use Nesterenko to turn h̄ ≠ 0 into a nonzero value.

Two extensions hold. At ρ the same proof runs with q₂ = −1/Y, E₂(q₂) = 2√3/π and a norm from ℚ(√3), and the constant becomes π√3 − log 2 ≈ 4.75. Weighted vanishing along v = −u^(√3/2) is covered too, because √3/2 < 1 makes the weighted order at most the ordinary one.

### Logic at a glance

&#91;embedded content: logic map · 5 statements, 1 contradiction\]

Solid arrows are proved. C1 leads by slicing and the Schwarz lemma to a nonzero value that C2 forbids, so the dashed reduction never applies.

### Status of each statement

| Statement | Status | What it needs |
| --- | --- | --- |
| C1 ⟹ C-one, with c′ = c/2 and C′ = C + 79 | Proved | Algebra and a Cauchy estimate |
| C1 and C2 cannot both hold, at i or at ρ | Proved | The same, plus the Schwarz lemma |
| C-one ⟹ C1 | Proved | Nesterenko's theorem at i or at ρ |
| C1 is false | Follows from C2 | One bound exp(−aN⁴) with a < (c/2)(2π − log 2), at one fixed degree constant, already suffices |
| C2 | Open | No measure specific to the pair (π, e^π) was found |
| π, e^π, e^(π√3) independent | Open | Untouched by everything above |

### The dichotomy, and a sibling case that is a theorem

C1 comes down to how small an integer polynomial can be at the single point (e^(−2π), 3/π). For an integer h of degree at most N in each variable that vanishes to order M, with h̄ = h(s, t, 0, 0):

```latex
H(h)\ \ge\ \bigl|\bar h\bigl(e^{-2\pi},\,3/\pi\bigr)\bigr|\cdot\exp\bigl((2\pi-\log 2)\,M-O(N)\bigr)
```

So either π and e^π admit anomalously small polynomial values, or every small-height, high-order element of ℤ\[q, E₂, A, B\] lies in the ideal (A, B).

The second branch is a theorem in a sibling case. [Bruiltet (2002)](https://www.impan.pl/shop/en/publication/transaction/download/product/82616) proved a pair-strength measure for (π, Γ(1/4)). For nonconstant P in ℤ\[X, Y\] of degree d and height H:

```latex
\log\bigl|P\bigl(\pi,\Gamma(1/4)\bigr)\bigr|\ >\ -10^{326}\,\bigl(\log H+d\log(1+d)\bigr)\,d^{2}\,\bigl(\log(1+d)\bigr)^{2}
```

Take the ring ℤ\[E₂, E₄, E₆, q·E₆\] at τ = i. The last two generators vanish there, and the first two take values in ℚ(π, Γ(1/4)). Steps 4 and 5 then show that, for N large, every element of degree at most N, log-height at most C′·N log N and order at least c′N⁴ lies in the ideal (E₆, q·E₆).

This corollary comes from one reviewer and needs a second check. Its threshold on N is astronomically large because of the constant 10^326, which is quoted from [Waldschmidt's survey](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf). A companion measure holds for (π, Γ(1/3)).

For (π, e^π) the only sourced bound is of triple strength, with exponent (N + log H)^(4+ε), from [Pellarin's survey](https://arxiv.org/pdf/1005.1216). That misses C2.

### What the computations show

Every numerical check agrees with the proof, and none can test the asymptotic prediction.

| Check | Result |
| --- | --- |
| CM values to 60 digits | E₂(i) = 3/π, E₆(i) = 0, E₂(ρ) = 2√3/π, E₄(ρ) = 0 and q₂ = −q₁^(√3/2) all hold |
| Coefficient bound of step 2 | No violation: exhaustive for N ≤ 6, and for powers up to 30 with k ≤ 2,500. The constant (2π)^14 is admissible numerically |
| Exact rank in ℤ\[q, E₂, A, B\], N ≤ 5 | The first M Taylor conditions are independent for every M ≤ (N+1)⁴. Inside the ideal (A, B) the same holds for M ≤ (N+1)⁴ − (N+1)² |
| Toy lattice, N = 2 | Every LLL-reduced solution has nonzero specialization. At M = 40: coefficients near 10^20, value near 10^−57 at q₁, pigeonhole scale near 10^−163 |
| Direct probe of the pair, N ≤ 8, heights to 10^30 | The smallest values found sit at the pigeonhole exponent, within 7% |
| Coefficients of A^L, L ≤ 320 | For k ≥ 5L they match the Eisenstein value (2π)^w·k^(w−1)/(w−1)! with w = 10L, and have sign (−1)^L. For k far below L they are small: −264L at k = 1 |

The rank result means every specialization h̄ lifts to a rational solution of order (N+1)⁴ − (N+1)². Nothing but height can force solutions into the ideal.

Small-N lattice experiments cannot see the predicted effect. Under the generic expectation a survivor of order M needs log-height near (2π − log 2)·M/(N+1)². Short solutions fall below that only for N in the tens, which means 10⁴ to 10⁶ unknowns. This estimate is rough.

### Corrections to the audit

The audit's conclusions stand. Five of its statements need repair.

- **Nesterenko is over-credited.** The clash of C1 with C2 uses no transcendence theory, because C2 itself supplies the non-vanishing. Nesterenko enters only in C-one ⟹ C1.
- **Wrong count.** The fraction of monomials that survive S is (L+1)⁻⁴, not (N/L)⁴.
- **Growth claim.** The log-size of \[v^k\]A^L is of order L·log(2 + k/L) only for k ≥ 5L or so. It fails for k far below L, and negativity of the coefficients of A does not prove it. The range the audit uses is safe.
- **"Requires C2" should read "follows from C2".** Much less than C2 refutes C1: see the status table.
- **Cosmetic.** The norm at ρ has height at most (N+1)²·12^N·H(h̄)², without the audit's factor 4. The tail in the weighted-order argument is O(u^M) outright.

### Where the refutation applies

Slicing kills the reduction wherever the vanishing order beats N² times the log-height of a slice. Write N for the degree in q and E₂, L for the degree in A and B, σ for the log-height and M for the order.

| Regime | Parameters | Outcome |
| --- | --- | --- |
| The note's C1 | L = N, M ≈ cN⁴, σ ≈ N log N | Refuted against C2 |
| Siegel-maximal, large L | M ≈ N²L², σ ≈ (N + L)·log(NL), L ≫ √(N log N) | Refuted against the generic pair scale exp(−O(N²σ)) |
| Siegel-maximal, small L | L ≲ √(N log N) | Never a candidate: M does not exceed N²σ, so the norm step of the reduction fails |
| Oversampled window | L ≫ N, σ ≪ L·log(M/L), N²σ ≪ M ≪ N²·L·log(M/L) | Not refuted by slicing. Example: σ = N log³N, M = N³ log⁴N, L = N² log²N |

The window is not a route. It still needs a pair-strength measure, now at log-height σ with exponent below M. In the audit's example the margin over the pair scale is a single factor of log N. Only a fraction (L+1)⁻⁴ of the monomials survive S there, so non-vanishing is harder still.

### The 11-adic route is closed

The local calculation is correct and it cannot reach the nomes. Three results close the route: a failed transfer, the behaviour under a change of marking, and a divergence theorem.

#### The local data

|  | τ₁ = i/2 | τ₂ = ρ |
| --- | --- | --- |
| Nome | e^(−π) = 1/X | −e^(−π√3) = −1/Y |
| t | 8 | −256 |
| j(τ) = (t + 256)³/t² | 287496 = 66³ | 0 |
| j(2τ) = (t + 16)³/t | 1728 | 54000 |
| z = (t − 8)/11 mod 11 | 0 | 9 |

The differences of the two columns have 11-adic valuation 1 in t, 2 in j(2τ) and 3 in j(τ). The 2 is ramification, since (t + 16)³ − 1728t = (t − 8)²(t + 64). All three valuations are intersection data of two CM sections, so they belong to algebraic numbers.

#### First failed inference

The step from "separated at 11" to "no cancellation after complex specialization" fails. A p-adic statement becomes an archimedean lower bound only through the product formula, and that needs an algebraic number. The target quantity is a polynomial in π, X and Y, and nothing makes it algebraic.

#### The marking

The coordinate t is a function on X₀(2), so it is unchanged by γₙ = (1 0; 2n 1). The nomes are not.

| Point | Nome at n = 0 | Nome at n = 1 | t | z mod 11 |
| --- | --- | --- | --- | --- |
| i/2 | e^(−π) | i·e^(−π/2) | 8 | 0 |
| ρ | −e^(−π√3) | −e^(−π/√3) | −256 | 9 |

- **Not algebraic in t.** Over a single value of t the nome takes infinitely many values, one per marking. So it is not an algebraic function of t on any finite cover.
- **A fixed polynomial does not propagate (Astra).** The orbit of nome pairs under the γₙ is Zariski dense in the plane. A fixed nonzero P vanishes at only finitely many orbit points. The proof uses the essential singularity of the first nome at w = −1/τ₁, where the second is holomorphic.
- **Dependence does propagate (Astra).** Write q₁ₙ, q₂ₙ for the nomes after γₙ. Then the identities below hold, so each orbit nome is algebraic over the original and conversely.

```latex
q_{1,n}^{\,1+n^2}=(-1)^n q_{1,0},\qquad q_{2,n}^{\,4n^2-2n+1}=q_{2,0}
```

A relation P(π, q₁₀, q₂₀) = 0 therefore transports to Pₙ = P(π, (−1)ⁿU^(1+n²), V^(4n²−2n+1)) at the n-th orbit point. Its height is unchanged and its degree grows like n²·deg P. The transport gives back the starting relation by substitution and supplies no new small-value estimate.

The first inverse derivative does not help either. With θ = 2E₂(2τ) − E₂(τ), a form of weight 2, one has d log q/dt = −1/(t·θ). Under γ it scales by (cτ + d)⁻², an element of the CM field.

#### The inverse series diverges (Astra)

**Theorem.** Put s = 1/t and let Q(s) = s + … in ℤ\[\[s\]\] be the compositional inverse of s(q) = q·∏(1 + q^m)²⁴. Infinitely many coefficients of Q are 11-adic units. So the series Q diverges at every 11-adic unit, including both inputs s = 1/8 and s = −1/256.

1. From j = (t + 256)³/t² and Ramanujan's system: E₄ = θ²(t + 256)/(t + 64) and E₆ = θ³(t − 512)/(t + 64). This rests on (t + 256)³ − 1728t² = (t − 512)²(t + 64).
2. E₄E₆ = E₁₀ ≡ 1 mod 11, because its nonconstant coefficients are −264·σ₉(n).
3. After substituting q = Q(s), the logarithmic derivative s·Q′/Q equals 1/θ.
4. Multiplying step 1's two formulas and reducing mod 11 gives the identity below.
5. The right side has a simple zero at s = 7, the common residue of 1/8 and −1/256. A fifth power in 𝔽₁₁(s) cannot have a simple zero. So the reduction of Q is not a rational function, and in particular not a polynomial.

```latex
\left(\frac{s\,\overline Q'(s)}{\overline Q(s)}\right)^{5}=\frac{(1+3s)(1+5s)}{(1+9s)^{2}}\quad\text{in }\mathbb F_{11}[[s]]
```

The zeros s ≡ 7 and s ≡ 2 are t ≡ 8 and t ≡ 6, where j ≡ 0 and j ≡ 1728 mod 11. Those are the supersingular j-values at 11, and step 2 is the Hasse invariant. So the divergence is forced by supersingularity: 11 is inert in ℚ(i) and in ℚ(√−3). For the same reason neither curve has a Serre–Tate parameter at 11. Neither has a Tate parameter at any prime, because CM j-invariants are integral.

The theorem settles the Taylor series at the cusp only. Another notion of analytic continuation would need its own argument.

#### Checks

| Check | Result |
| --- | --- |
| Eta product at both points, and after γ₁ | Equals 8 and −256 to over 100 digits |
| E₄ and E₆ in terms of θ and t | Hold to about 46 digits at a generic point and at both CM points |
| D t = −t·θ, and the weight-2 law for θ | Hold to 60 digits |
| The mod 11 identity | Exact through s²⁰⁰, with integer coefficients from Lagrange inversion |
| Coefficients of Q nonzero mod 11 | 55 of the first 60, and 211 of the first 240 |
| Orbit power identities | Hold to 50 digits for n ≤ 4 |

### Obstructions

The count succeeds and everything after it is missing. Each item below is something a proof must overcome or a test it must pass.

1. **Specialization can kill the value (Astra).** If G vanishes to high order, so does F = A(u)·G, because A(0) = 1. Yet S(F) = 0. The whole ideal generated by A(u), B(u), A(v), B(v) lies in the kernel of S.
2. **The rank test over ℚ is uninformative.** A(u) is a unit in the power-series ring. So any chosen S(F) can be completed to order M by an ideal element, whenever truncation is onto. The kernel of J\_M is then never inside the kernel of S. Exact computation confirms this in the one-nome ring for N ≤ 5.
3. **The real question is height.** Auxiliaries that survive S span about N⁴ directions out of N⁸. Minkowski's second theorem alone allows their log-height to reach about N⁵ log N. The Cauchy estimate tolerates far less than N⁴.
4. **No derivative trick.** Nesterenko gets non-vanishing and a lower bound by differentiating. Here D leaves the clean ring: D(A) = (5/6)E₂E₄E₆ − E₄³/2 − E₆²/3, which is nonzero at both points and brings in Γ(1/4) and Γ(1/3).
5. **A lower bound is required.** Zero satisfies every upper bound. Small-value criteria need two-sided control, or a family with no common zero near ω.
6. **Non-isogeny costs M².** The curve v = −u^(√3/2) is transcendental because √3/2 is irrational. Vanishing along it costs about M² conditions. A rational exponent would cost M, but then the points are isogenous and Y is not a new number.
7. **Tuning has a ceiling.** With degree L in the A's and B's only, the value is exp(−cN²L²) at log-height about L log L. Past L ≈ N log N this falls below the generic scale for an independent triple. S(F)(ω) would then be forced to vanish even if Schanuel holds.
8. **Γ entanglement.** A symmetric argument using the full modular rings works in ℚ(π, X, Y, Γ(1/4), Γ(1/3)), of conjectural rank 5. A rank-4 bound there does not decide the target. Rank 5 would also prove that π, Γ(1/4), Γ(1/3) are independent.

The one-nome control turned out to be the whole story. In ℤ\[q, E₂, A, B\] at τ = i, a small-height auxiliary of order cN⁴ that survives specialization gives a polynomial in π and e^π alone with value exp(−cN⁴). That is far below the generic pair scale exp(−N³ log N). Every two-nome auxiliary slices into such one-nome pieces, so the same verdict applies to it.

### What survives and what is dead

| Item | State |
| --- | --- |
| The target, failure cases A and B, the free entry iπ, both mimics | Stand |
| CM evaluations and the clean ring | Stand, checked numerically |
| The obstruction list | Stands, with slicing added as a standing test |
| The reduction C1 + C2 | Dead: its hypotheses contradict each other |
| C1′, the coprime pair | Dead for the same reason: slicing needs only S(F) ≠ 0 as a polynomial |
| Experiments 2 to 5 | Retired, as a route and as small-N diagnostics |

The 11-adic separation stands as a local calculation and is dead as a bridge to the target. The cusp inverse series is dead at both inputs.

### Standing tests

A new construction should pass all four before any effort is spent on it. Each test was learned from a route that failed it.

| Test | Question to ask | Route it closed |
| --- | --- | --- |
| Mimic | Would the argument apply equally to mimic A or mimic B? If so it is wrong: it never uses e^(iπ) = −1 | None yet |
| Slicing | Can every two-point survivor be extracted as a one-point survivor of comparable order, degree and height? | C1 + C2 |
| Generic scale | Does it yield a nonzero polynomial in k of the target numbers that is smaller than exp(−c·d^k·h)? If so, expect zero | C1 + C2, through its slices |
| Marking | How does the whole comparison transform under γₙ, polynomial and degree included? Does the transformation give a new small-value estimate? | The 11-adic route |

## Open questions and directions

The target is as open as before. What changed is the list of things a new attempt must supply, and the list of experiments worth running.

### Open questions

1. **The target.** Is Y transcendental over ℚ(π, X)? Neither failure case is excluded.
2. **The pair measure.** Does (π, e^π) satisfy C2? The analogue holds for (π, Γ(1/4)) and (π, Γ(1/3)) by elliptic methods. A proof would make C1 false outright.
3. **Non-vanishing at two points.** Can any auxiliary be shown nonzero at (q₁, q₂)? The clean ring is not closed under D, so no multiplicity estimate applies without Γ(1/4) and Γ(1/3).
4. **The window.** Is there a small-height auxiliary in the oversampled regime with nonzero specialization? Slicing does not exclude it, and nothing supports it.
5. **Coupling without Γ-values.** Can the two nomes be coupled by two-variable functions that do not split, by a non-product set of interpolation points, or by a small-value family of Roy or Philippon type? Each escapes the slicing proof. None yet supplies non-vanishing.
6. **The full rings.** Can the count in the full modular rings be raised above the rank-4 or rank-5 threshold?
7. **Loose ends.** A second check of the sibling corollary, and the exact form of Nesterenko's measure with degree and height separated.

Three questions were added on 20 November.

- **A p-adic nome.** Is there an analytic object at a supersingular CM point, other than the cusp series, that retains the complex nome and carries a controlled 11-adic leading term? Changing the prime changes the picture: 5 and 13 are ordinary for τ = i/2, but no prime has been found that helps the pair.
- **Marked comparison.** In everything checked, the algebraic data that changes with the marking does so through τ and cτ + d alone. If that is all there is, a marked comparison only restates Schanuel for (2πi, 2πiτ₁, 2πiτ₂). Is there a counterexample?
- **Multiplicity without derivatives.** Alpöge's note on the Generalized Riemann Hypothesis describes a chain of theta lifts that imitates Stepanov's multiplicity. Does such a chain exist at CM points of two different imaginary quadratic fields? The clean ring failed for lack of exactly this. The claim is one day old and its strategy has not been extracted.

### Directions

- **Screening test, standing.** Before building on a construction, ask whether it yields a nonzero polynomial in k of the target numbers, of degree d and log-height h, that is smaller than the generic scale exp(−c·d^k·h). If so, expect the value to be zero. The clean ring fails at k = 2 through its one-variable slices.
- **Non-vanishing first.** Start a new attempt from a mechanism that proves a value nonzero at ω, and count afterwards. Every obstruction above is a form of this gap.
- **The measure as its own problem.** A pair-strength measure for (π, e^π) has independent interest and would settle question 2. The elliptic method behind the (π, Γ(1/4)) measure works with periods and quasi-periods, not with the nome.
- **Experiments.** Keep the relation searches. Extend the direct probe of the pair to larger degree and height. Drop the lattice experiments.
- **Write-up.** The vacuity theorem and the sibling corollary are short enough to prove in full as a no-go lemma.

### Computations

| # | Experiment | Status | Result or reason |
| --- | --- | --- | --- |
| 1 | Verify the evaluations | Done | E₂(i) = 3/π, E₂(ρ) = 2√3/π, E₄(ρ) = 0 and E₆(i) = 0 hold to 60 digits. D E₂(q₂) = 1/π² and the formula for D(A) follow from Ramanujan's system by hand |
| 2 | Lattice experiment for C1′ | Retired | C1′ is dead with C1, and small N shows survivors regardless |
| 3 | One-nome control | Run at N = 2, then retired | Short survivors appear, as expected at small N. The original prediction applies only for N in the tens |
| 4 | Numerical values | Run at N = 2 | Values near 10^−57 at q₁ for M = 40. The Schwarz bound holds |
| 5 | Height scaling | Retired | Out of reach: the crossover needs 10⁴ to 10⁶ unknowns |
| 6 | Relation searches | Open | Not run. Still the direct test of Cases A and B at low degree |
| 7 | Direct probe of the pair (new) | Run for N ≤ 8 | Integer polynomials at (e^(−2π), 3/π) are as small as pigeonhole predicts and no smaller. Extend N and height |

Experiments 1, 3, 4 and 7 were run in the review session of 19 November. The scripts are short and are not stored with this note.

### Literature checks

| Check | Result |
| --- | --- |
| Exact form of Nesterenko's and Philippon's measures for (π, e^π, Γ(1/4)), with degree and height separated | Partly done. Sourced: a Philippon-type bound with exponent (N + log H)^(4+ε). Nesterenko's 1997 statement was not located. Astra cites t⁴(log t)²⁴ |
| Any measure specific to the pair (π, e^π) | None found in a short search |
| Pair measures for (π, Γ(1/4)) and (π, Γ(1/3)) (new) | Found: Bruiltet (2002), exponent (log H + d log(1+d))·d²·(log(1+d))² |
| Philippon's criterion in its family form, with the no-common-zero condition | Not done |
| Multiplicity estimates for Ramanujan's functions in two independent variables, or Nesterenko's method at several points | Not done |
| Whether independence of π, Γ(1/4), Γ(1/3) is still open | Listed as open in Waldschmidt's 2006 survey. Nothing later was searched |
| Bertolin's dimension formula for the 1-motive of this tuple | Not done |

### Parallel target

The pair (log 2, log 3) is the simpler case of Schanuel, approached through Roy's small-value criterion. Baker excludes linear relations, so the first search is for quadratic ones. As far as I know, even the irrationality of log 2 · log 3 is open.

### Formal verification resources

Much of the toolbox a formal treatment needs already exists in Lean, and the core pieces depend on Mathlib alone. This comes from reading source on 20 November; nothing was built.

| Piece | Where | What it gives |
| --- | --- | --- |
| Siegel's lemma over a number field | Mordell: `Faltings.exists_ne_zero_dotProduct_eq_zero_logHeight_le` | Height form with rank: h(x) ≤ r/(N−r)·(H + log N) + cN/(N−r) |
| Siegel with a kernel-dimension bound | Mordell: `Height/Siegel/Dimension.lean` | h(x) ≤ (N/S)(H + log N + c) |
| Roth's lemma in several variables | Mordell: `Faltings.exists_eval_dividedDeriv_ne_zero_of_roth` | A zero estimate at algebraic points |
| Index of a polynomial at a point | Mordell: `Faltings.MvPolynomial.index` | Weighted multiplicity |
| Gel'fond's inequality, Mahler measure | Mordell: `Height/Polynomial/Gelfond.lean` | Height of a product against its factors |
| Eisenstein bounds | Mordell: `Polynomial/Eisenstein/` | Taylor coefficients of algebraic power series, at finite and infinite places |
| Ramanujan's system | Mathlib: `ModularForms/RamanujanFormula.lean` | D E₂, D E₄, D E₆ |
| E₂: q-expansion and the law under S | Mathlib: `EisensteinSeries/E2/` | What the CM evaluations follow from |
| E₄ and E₆ algebraically independent | Mathlib: `LevelOne/GradedRing.lean` | The clean-ring independence claim |
| Riemann hypothesis for curves, by Bombieri–Stepanov | Stacks: `Stacks.BombieriStepanov.norm_curveEigenvalue_eq_sqrt` | A checked auxiliary-function argument with a multiplicity step |

- **Dependencies.** The Siegel, Roth, Gel'fond and Eisenstein modules import Mathlib only. Their import chains contain no Stacks module.
- **Not found.** The values E₂(i) = 3/π, E₄(ρ) = 0 and E₆(i) = 0. Also Gel'fond–Schneider, Baker and Nesterenko. A formal statement of the target must take Nesterenko as a hypothesis.
- **Limit.** Roth's lemma is stated at algebraic points. The points here are transcendental, so it supplies vocabulary and not the missing estimate.
- **Review status.** The Stacks library has 445 reviewed files and 63,768 unreviewed ones, and Mordell imports only the unreviewed tier. Statement fidelity still rests on reading the statements.

First formalization targets, in order:

1. The CM evaluations, from Mathlib's transformation law for E₂.
2. The clean-ring facts and the formula for D(A), from Ramanujan's system.
3. The slicing lemma, with Mathlib power series and the Mordell height files.
4. The mod 11 identity and the divergence theorem, which are exact statements about integer power series.

## Caveats

The refutation was re-derived by an external audit and by two independent passes in a later Claude session. All checkers were AI systems, and no human specialist has reviewed anything below the cited theorems.

| Claim | Status |
| --- | --- |
| The counts (N⁸ coefficients, M ≈ cN⁴, log-height N log N, value exp(−cN⁴)) | The one-variable version is now worked out, with log-height at most (C + 78)·N log N + O(N). The two-variable Siegel step is still back-of-envelope |
| "Rank k needs smallness beyond δ^(k−1)·σ", with δ the degree and σ the log-height | Recalled rule of thumb from Gel'fond's and Philippon's criteria. Check the exact statements |
| Truncation J\_M is onto in the range used | Verified exactly in the one-nome ring for N ≤ 5. Assumed for larger N and for two nomes |
| Nesterenko's measure has the form exp(−γ·t⁴·log⁹ t) with t = degree + log-height | Still not located. See the literature table for what was sourced |
| "Generic scale" arguments (the tuning ceiling, the one-nome control) | Heuristic. They assume the numbers behave like typical independent tuples |
| Openness of: X versus Y independence; π, Γ(1/4), Γ(1/3); log 2 · log 3; π versus Z | As far as I know. The Γ triple is listed as open in Waldschmidt's 2006 survey. Not searched exhaustively |
| Gel'fond's theorem applies with α = −1 | Hypothesis confirmed against Waldschmidt's survey. The three powers were computed by hand |
| Mimic B's pairwise independence | Conditional on Schanuel for (p, √3p) |
| The norm step in the reduction | Sketched. The dependence on the degree of Y over ℚ(π, X) is not tracked |
| C-one, as stated in Findings | Reconstructed from the audit's formulas. The Step 1–10 text that the audit cites was not seen |
| The sibling corollary for (π, Γ(1/4)) | One reviewer. It relies on Bruiltet's Théorème B as read from the paper |
| The crossover estimate, N in the tens | Rough, with worst-case constants |
| No pair measure exists for (π, e^π) | A short search found none. That is not proof of absence |

Claims added on 20 November:

| Claim | Status |
| --- | --- |
| The 11-adic local data, the mod 11 identity and the orbit identities | Checked by hand, by exact integer arithmetic, and numerically. Four short scripts were delivered in the chat and are not stored with this note |
| The divergence theorem | Astra's proof, checked step by step by Claude. No human specialist has seen it |
| The Zariski-density proof | Astra's argument, read and accepted by Claude. Not written out in full here |
| A change of marking is seen only through τ and cτ + d | Claude's assessment. Not a proof |
| No prime helps the pair | Not examined beyond 11 |
| Repository findings | From reading source and tracing imports. Nothing was compiled |
| The claimed proof of the Generalized Riemann Hypothesis | One day old. Lean code only, and not verified by this note's authors |

The conversation also touched two recent AI-produced results: the Deligne–Drinfeld proof and the quasi-Riemann hypothesis. Both are 2026 preprints. Neither is used in this framework.

## References

The first group was opened and read in the review of 19 November. The second was seen in the original session, only as search results or abstracts. The rest must be verified before being relied on.

### Opened in the review of 19 November

- S. Bruiltet, [D'une mesure d'approximation simultanée à une mesure d'irrationalité : le cas de Γ(1/4) et Γ(1/3)](https://www.impan.pl/shop/en/publication/transaction/download/product/82616), Acta Arithmetica 104 (2002). Théorème B is the pair measure for (π/ω, η/ω).
- M. Waldschmidt, [Elliptic functions and transcendence](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf) (2006). Nesterenko's theorem and its corollaries, the measure for (π, Γ(1/4)), and the open problems. Read to character 100,000 of about 114,000.
- F. Pellarin, [An introduction to Mahler's method for transcendence and algebraic independence](https://arxiv.org/pdf/1005.1216). The bound with exponent (N + log H)^(4+ε) for (e^π, π, Γ(1/4)). Read to character 100,000 of about 141,000.
- Yu. V. Nesterenko, [Modular functions and transcendence questions](https://m.mathnet.ru/eng/sm158), Sbornik Mathematics 187 (1996). Abstract page only.
- The external audit of 19 November 2026, a text file supplied by the user.

### Added on 20 November

- [AxiomMath/Mordell](https://github.com/AxiomMath/Mordell). Lean formalization of Faltings' theorem after Bombieri. Searched in full by Claude.
- [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks), at the commit of 18 November 2026. File listing and selected files read.
- [leanprover-community/mathlib4](https://github.com/leanprover-community/mathlib4), at the commit of 20 November 2026. File listing and selected files read.
- L. Alpöge, [remark on a proof of the Riemann Hypothesis](https://alpo.ge/remark.pdf). Read through an automated summary only.
- T. Tao, [Unforced Euler singularity, unforced Navier-Stokes singularity, and the Generalized Riemann Hypothesis](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/), 20 November 2026.
- R. Maier, [On rationally parametrized modular equations](https://arxiv.org/abs/math/0611041). Cited by Astra for the level-two parametrization. Not opened by Claude.
- Astra's referee request "two CM points at 11" and two follow-up notes, supplied by the user.

One citation should not be relied on. The referee request pointed to a Preprints.org paper claiming sphere packing in dimension 7. It is unreviewed. Its conventions for the level-two coordinate agree with those used here, and Maier's paper is the reference to use instead.

### Seen in the original session

- M. Waldschmidt, [Report on some recent advances in Diophantine approximation](https://arxiv.org/pdf/0908.3973). Source for the statement of Gel'fond's theorem with any nonzero log α.
- M. Waldschmidt, [Open Diophantine Problems](https://arxiv.org/pdf/math/0312440). Lists Gel'fond's conjecture that log α and α^β are independent.
- D. Roy, [Application to Gel'fond's Problem, lecture 5](https://mysite.science.uottawa.ca/droy/summer-school-2008/droy_lecture5.pdf). Records the Chudnovsky, Philippon and Diaz bounds.
- M. Waldschmidt, [Schanuel's Conjecture: algebraic independence of transcendental numbers](https://webusers.imj-prg.fr/%7Emichel.waldschmidt/articles/pdf/ColloquiumDeGiorgiSchanuelConjecture2014.pdf). States that the case n = 2 is open.
- J. Kirby, [Variants of Schanuel's conjecture](https://arxiv.org/abs/1801.08765v1).
- C. Bertolin, P. Philippon, B. Saha, E. Saha, [Semi-abelian analogues of Schanuel conjecture and applications](https://arxiv.org/pdf/2010.15170).
- [Dimension of the motivic Galois group of a 1-motive](https://arxiv.org/pdf/2604.24128), arXiv, April 2026.
- T. Willwacher, [The Deligne–Drinfeld conjecture after OpenAI](https://arxiv.org/abs/2610.15592). Background only.

### Cited by Astra, not opened by Claude

- M. Waldschmidt, [Transcendence of periods](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/TranscendencePeriods.pdf). Cited for the CM evaluations.
- M. Waldschmidt, [survey on elliptic functions and transcendence](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf). Cited for Nesterenko's multiplicity estimate. Since opened: see the first group.

### From memory, to be located

- Yu. V. Nesterenko, Modular functions and transcendence questions, Sbornik Mathematics 187 (1996).
- A. O. Gel'fond, On the algebraic independence of transcendental numbers of certain classes (1949).
- G. Diaz, Grands degrés de transcendance pour des familles d'exponentielles, Journal of Number Theory 31 (1989).
- P. Philippon, Critères pour l'indépendance algébrique, Publications IHÉS 64 (1986).
- D. Roy, An arithmetic criterion for the values of the exponential function, Acta Arithmetica 97 (2001).
- G. V. Chudnovsky, results on the independence of π with Γ(1/4) and with Γ(1/3) (1976).
