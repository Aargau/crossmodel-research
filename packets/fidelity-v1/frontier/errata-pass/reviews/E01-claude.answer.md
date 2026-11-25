00YD | stands | false-statement | The printed two-object example violates its own condition (2), because for U → X ← U the map u(U) → u(U) × u(U) is a diagonal and not surjective; the headline claim survives.  
01SX | stands | false-statement | Part (2) as printed is not local, since k → k × k fails it while both localizations k → (k × k)_{e_i} = k satisfy it.  
03VM | stands | typo | The degreewise formula H_c^{2-i} = H_i(-1) in the same proposition forces RΓ_c = (M(-1) ⊗^L Λ)[-2], so the printed derived identity lacks a shift.  
04CY | stands | missing-hypothesis | The lemma allows arbitrary set-valued G, and a doubled-section functor gives a formally étale composite with two dotted arrows, so (5) and (6) need étale separatedness or sheaf conditions.  
04G8 | not-a-claim | other | The excerpt says the three conditions of 04G8 are equivalent as printed; the erratum it describes belongs to 04CY(5).  
053V | stands | edge-case | For x ≠ x' in the same fibre, a closed point x_d of X_s specializing to x' must equal x', so the closed set {x'} cannot be avoided.  
05HX | not-a-claim | other | The excerpt alleges nothing against 05HX; the only deviation it describes concerns the empty case of 05HZ.  
05HZ | not-a-claim | edge-case | The excerpt correctly observes that the definition excludes N_q = 0 and adds a library convention, but it places the missing hypothesis in 05I1 and 05HR, not here.  
06ZA | stands | false-statement | The functor coinduced from k[ε] is injective, and its tangent functor (functions V* → J vanishing at 0) is not exact in the middle on 0 → k → k² → k → 0.  
06ZG | stands | proof-gap | The statement is kept and only the printed proof is faulted for using the false 06ZA; that proof is not pasted, so its dependence on 06ZA is from my memory.  
06ZH | not-a-claim | proof-gap | The excerpts fault 06ZA and the proof of 06ZG; the statement of 06ZH is kept and its own reduction to 06ZG is sound.  
07IM | not-a-claim | other | The pasted text confirms the remark at its own hypotheses; the one erratum mentioned concerns the diagram of 07MH.  
07LJ | stands | parameter-range | At p = 2 the printed δ_p fails hypothesis (3) of 07GS, since δ(u + v) = 0 while δ(u) + uv + δ(v) = uv ≠ 0; odd p is fine.  
07MH | stands | typo | 07IM as printed gives the structure morphism of the small crystalline topos the target Sh(S_Zar), so the big Zariski corners cannot be the targets of "the structure morphisms".  

**00YD.** In the example U ×_X U = U, so the comparison map is {*₁,*₂} → {*₁,*₂}², the diagonal. "Satisfies (1), (2), (3)" is false. I checked the replacement by hand: for nonempty A, B with f(A) = g(B), the fibred pairs project onto both. For U = {0,1}, 15 subsets map to 9 pairs, so the comparison is not injective and the stalk functor is not left exact.

**01SX.** Over R = k every admissible f is a unit, so the criterion for k → k × k would need k ≅ k × k. Yet e₁, e₂ generate the unit ideal and each localization is k → k. That breaks the third condition of "local". Definition 01SR is not pasted; I used it from memory, and it matches the library's (1)(a)–(c). The R_f → A_a form is the natural repair.

**03VM.** H^j(RΓ_c) = H_{2−j}(π₁, M)(−1) = H^{j−2}(M(−1) ⊗^L Λ). The left side sits in degrees 0..2 and the right in −2..0. The library itself calls the shift "implicit", so this is a minor erratum. The printed D(Λ[[Ẑ]]) presumes k finite; the excerpt generalises without alleging an error there. I did not check the proposition itself.

**04CY.** I reconstructed the example: G(W) is the set of maps g: W → T', taken twice when g factors through neither X nor T; H = h_T', F = h_X. Undoubled maps form a sieve, so G is a functor. F ×_G W = X ×_T' W for either label, so a is representable, surjective and étale. b∘a = π is étale, and id_T' has two lifts agreeing on T. No convention makes G a sheaf.

**04G8.** (3) ⇒ (1) uses 04CY(5) with the middle functor an algebraic space, where the added separatedness is automatic. Nothing is corrected.

**053V.** {x_d} is closed in X_s and x' ∈ X_s, so x_d ⤳ x' gives x_d = x'. The generic point of A¹_k is an instance. Without the avoidance clause the same-fibre case holds. The hypotheses of 053U are not pasted; from memory they are "x' closed in its fibre, f locally of finite type", with no s ≠ s'. I did not verify the positive direction.

**05HX.** For N = 0 a one-stage dévissage over 𝔯 exists (B₁ = R, A₁ = 0, r₁ = 0). "𝔯B_i is prime" follows from flatness and the integral fibre; it is recorded as proof data, not as a correction.

**05HZ.** I checked the premise. Condition (4) needs 𝔮₁ in the support, since a smooth map with nonempty fibres has relative dimension ≥ 0. Nakayama and uniqueness of 𝔮'₁ then give (M₁)_𝔮₁ = N_𝔮 ≠ 0. A narrow definition is not a false one, and the empty case is the library's own convention. Whether 05I1 and 05HR omit N_𝔮 ≠ 0 cannot be checked; neither is pasted.

**06ZA.** Checked by hand. Hom(F, I) = Hom_k(F(C), k) is exact in F. Algebra maps k[V] → k[ε] are V*. The tangent maps are h ↦ h∘i* and h ↦ h∘p*. The function supported at (1,0) lies in the kernel but not the image. This uses TF(B, N) = Ker(F(B[N]) → F(B)), recalled from memory. Surjectivity alone is weaker than intended but is all that is true.

**06ZG.** For the counterexample, TI(k, V) is not even additive in V, so any argument applying right-exactness consequences to an injective resolution breaks. That the printed proof does this is my recollection plus the library's word. One excerpt says degrees ≥ 3 are unproved and the other proves all degrees. I did not verify the replacement argument; I only spot-checked Ext¹ for P = A/(f).

**06ZH.** From memory, the source's proof is two dimension shifts along 0 → L → A^m → A^n → P → 0, valid once 06ZG holds. Any gap is inherited.

**07IM.** The lower route exists since X → S factors through S₀. The excerpt breaks off under a heading "obstruction (★)" whose content is not visible.

**07LJ.** K² = F_p·uv and K³ = 0. The printed δ is additive, so (3) holds exactly when the cross sum vanishes: true for p ≥ 3, false at p = 2. (1) and (2) hold for all p. The repair δ + de·uv satisfies (1)–(3) at p = 2 and still sends τ to uv, so the example's conclusions survive.

**07MH.** I tried to save the literal corners. Composing τ with Sh(S_Zar) → Sh((Sch/S)_Zar) needs f_big∘i_S = i_S'∘f_small, which fails in general. Passing through i_X needs the big crystalline topos at top right. So small Zariski corners are the only reading matching 07IM. The text of 07MG is not pasted.