**Q1. The claim**

The library's note is about 0ENK itself, not a neighbouring tag. It says the printed proof omits a verification: that the map $R(X)\to Q(\mathcal O^h_{X,\xi})$ does not depend on the affine elementary étale neighbourhood used to compute it. The library proves exactly that missing piece. For a decent, locally Noetherian, integral $X$, the map is the same on *any* affine elementary étale neighbourhood of $\xi$, not only on the 0BBP chart the library uses to define it. The library does not alter or weaken the statement of 0ENK, and it does not call it false.

**Q2. The readers**

Reader A:
- "The excerpt only says the source omits a check": **correct**.
- "No statement is changed": **correct**. The library adds chart-independence and leaves the conclusion of 0ENK as it is.
- "'Canonical' already asserts independence": **correct**. The printed proof confirms this is what the source means, since its last sentence names independence as the omitted check.
- "Dominate two neighbourhoods by a third; routine": **correct**. The check is carried out in Q3, and it is the library's own route via 0BGV.
- "Whether this is a real gap depends on the unpasted proof": **superseded**. The proof is now pasted and announces the omission.
- "'Decent' is redundant because Stacks integral spaces are decent": **cannot check** from the packet; I also recall this, from memory only. It fits the fact that the printed proof relies on Decent Spaces results (elementary étale neighbourhoods, $\mathcal O^h_{X,\xi}$).

Reader B:
- "Two pointed charts admit a common pointed refinement in their fibre product": **correct in substance**.
  - $U\times_X U'$ is étale over both charts.
  - Since $\kappa(u)=\kappa(\xi)=\kappa(u')$, a point $w$ over $(u,u')$ with $\kappa(w)=\kappa(\xi)$ exists. This is the content the library attributes to 0BGV, whose text is not pasted.
  - That $U\times_XU'$ is a scheme and that $\operatorname{Spec}\kappa(\xi)\to X$ is a monomorphism are things I recall, not things the packet shows.
- "Restrictions of a rational function agree there": **correct**. Both equal the pullback along $W\to X$, because composition of rational maps is associative.
- "Refinement maps identify the henselizations": **correct**. $\mathcal O_{U,u}\to\mathcal O_{W,w}$ is a local étale map with trivial residue extension. The compatibility with $\mathcal O^h_{X,\xi}$ is what the library calls 0EMY naturality; the 0EMY text is not pasted.
- What B leaves out: checking that $R(U)\to R(W)$ matches $Q(\mathcal O_{U,u})\to Q(\mathcal O_{W,w})$. This is routine; see Q3.
- "Cannot tell whether it uses this functoriality or invokes 0BBP": **now answered**. The printed proof uses an arbitrary elementary étale neighbourhood, never invokes 0BBP, and explicitly does not do the functoriality check.

Both readers chose `undecided`. With the proof pasted, the question can be decided.

**Q3. The decision**

The relevant sentence is the last one of the printed proof: "We omit the verification that the map is independent of the choice of $(U,u)\to(X,x)$…".

So the proof does leave independence unchecked, but it says so openly and sketches a better route (the colimit remark, which I did not check). The only defect in that sentence is the typo "$(X,x)$" for "$(X,\xi)$", which the library does not mention.

The omitted check is routine. I verify it in two steps.

**Step 1: a morphism of neighbourhoods.** Let $f:(V,v)\to(U,u)$ be such a morphism, with both schemes affine and Noetherian, and every irreducible component passing through the marked point.
1. $f$ is étale, hence flat and open, so generic points of $V$ map to generic points of $U$. Therefore $R(X)\to R(U)\to R(V)$ equals $R(X)\to R(V)$.
2. By 01RV and 02LX, $R(U)=\prod\kappa(\eta_i)=Q(\mathcal O_{U,u})$, and likewise for $V$.
3. The flat local map $\mathcal O_{U,u}\to\mathcal O_{V,v}$ sends nonzerodivisors to nonzerodivisors. By going-down, minimal primes lie over minimal primes. So the induced map $Q(\mathcal O_{U,u})\to Q(\mathcal O_{V,v})$ is the restriction $R(U)\to R(V)$.
4. Since $\kappa(u)=\kappa(v)$, the induced map of henselizations $\mathcal O^h_{U,u}\to\mathcal O^h_{V,v}$ is an isomorphism, compatible with both identifications with $\mathcal O^h_{X,\xi}$.
5. Every square therefore commutes, and the two maps $R(X)\to Q(\mathcal O^h_{X,\xi})$ agree.

**Step 2: two arbitrary neighbourhoods.** Take a common affine refinement $(W,w)$ as in Q2, shrunk so that all its components pass through $w$. By Step 1, both given neighbourhoods compute the same map as $W$.

No hypothesis beyond the printed ones is needed, granted that "integral" includes "decent" (from memory). There is no counterexample, and the printed statement is true.

The library's sentence ("a verification the source omits") is accurate. However, it only repeats the source's own announced omission of a routine step. It does not identify anything wrong in the printed text. The library needs the result because it defines the map through a fixed 0BBP chart.

**Q4. The correction**

The library's result is the **natural** one: it is exactly the canonicity that 0ENK asserts.
- Restricting to affine neighbourhoods costs nothing, because the printed proof shrinks $U$ to an affine open anyway.
- The "decent" hypothesis is, from memory, part of the Stacks definition of an integral algebraic space.

Nothing is weakened.

**Could not check:**
- the texts of 0BGV and 0EMY;
- the Stacks definition of an integral algebraic space;
- the colimit identity $\operatorname{colim}Q(\mathcal O_{U,u})=Q(\mathcal O^h_{X,\xi})$ suggested in the proof.

**Verdict**

    0ENK | not-a-claim | proof-gap | natural | The library only records the verification that the printed proof itself announces it omits ("We omit the verification that the map is independent of the choice"), and that verification is routine (common affine refinement plus functoriality of rational maps, total quotient rings and henselization), so the source is not wrong.