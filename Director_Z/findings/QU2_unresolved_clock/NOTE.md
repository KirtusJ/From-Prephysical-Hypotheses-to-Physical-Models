---
title: "QU2. Complex quantum theory from a real signed walk whose records do not resolve the step"
status: working finding, not issued; under review (see REVIEW.md)
date: 2026-12-23
gates: P4 (phase and complex structure), P6 (composition)
open problems: OP-11, OP-18, OP-20, OP-22
---

# QU2. Complex quantum theory from a real signed walk whose records do not resolve the step

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada.
Assistance: Claude (Anthropic), a thread session of the Scarlett Research project, 23 December 2026.

## Question

Paper G9 shows that a real reversible step has a complex structure `J` of its own (G9-01-05). It also shows that `J` does not commute with the vertex records, and concludes that "a real norm-preserving model with its records is therefore a real theory" (G9-01-06). QU1 adds that such a carrier fails locality of marginals, the premise that would select complex amplitudes. Both statements take the step at which a record is made to be known. This note asks what remains when it is not known, first for one system and then for several.

## Setting

`E` is a real inner-product space of dimension `2n` and `U` an orthogonal map of `E` without eigenvalues `±1`. By G9, Proposition 5.1, `U = cos Θ + J sin Θ = e^{JΘ}`, where `J² = −1`, `J` and `Θ` are determined by `U`, and `Θ` commutes with `J` and has spectrum in `(0, π)`. With `J` as multiplication by `i`, `E` is a complex space `H` of dimension `n`. Let `θ_1, …, θ_n` be the eigenvalues of `Θ` on `H`, the *eigenphases*.

A *state* is a positive symmetric `ρ` with `tr ρ = 1`. An *effect* is a symmetric `X` with `0 ≤ X ≤ 1`. All real states and effects are allowed, and the probability is `tr ρX`. This is real quantum theory.

A *clock* is a probability `w` on the integers. A record made with an unresolved clock has the effect

`M_w(X) = Σ_t w(t) U^{-t} X U^t`.

Write `ŵ(φ) = Σ_t w(t) e^{iφt}`. Every `X` splits as `X = X_L + X_A`, with `X_L = (X − JXJ)/2` commuting with `J` (linear) and `X_A = (X + JXJ)/2` anticommuting with `J` (antilinear). A symmetric linear `Y` is a Hermitian operator `Ŷ` on `H`, and `tr Y = 2 tr_C Ŷ`. For a state `ρ` let `ρ̂` be the complex density operator `2ρ_L`. For a unit vector `v`, the state `vvᵀ` gives `ρ̂ = |v⟩⟨v|`.

## One system

**Lemma 0 (clocks).** Let `D` and `S` be finite disjoint subsets of the circle `R/2πZ`, each closed under `φ → −φ`, with `0 ∉ S`. Then some finitely supported clock has `ŵ = 0` on `S` and `ŵ ≠ 0` at every point of `D`.

*Proof.* Fix `s ∈ S`. Since `s ≠ 0`, the points `e^{ist}`, `t = 0, …, M`, have `0` in the relative interior of their convex hull for large `M`. So a clock `w_0`, strictly positive on `{0, …, M}`, has `ŵ_0(±s) = 0`. Take `M ≥ 3`. The clocks with this property and positive on `{0, …, M}` form an open subset of an affine space `𝒜`. If `ŵ(d) = 0` on an open subset of `𝒜`, the character `t → e^{idt}` lies in the span of those of `0, s, −s`, and distinct characters are independent on `{0, …, M}`, so `d ∈ {0, s, −s}`. But `d ≠ ±s` because `D` and `S` are disjoint, and `ŵ(0) = 1`. So for each `d ∈ D` the condition `ŵ(d) ≠ 0` holds on a dense open subset, and one clock `w_s` serves all of `D`. The convolution of the `w_s` over `s ∈ S` has `ŵ = Π_s ŵ_s`. ∎

**Theorem 1 (one system).** The following are equivalent.

(i) **(NR)** `θ_j − θ_k ≢ ±(θ_l + θ_m) (mod 2π)` for all `j, k, l, m`.

(ii) Some clock has `M_w(X_A) = 0` for every symmetric `X`, while `M_w` is injective on linear symmetric operators.

For such a clock, `tr ρ M_w(X) = tr_C ρ̂ X̂_w` with `X_w = M_w(X_L)`. The states `ρ̂` that occur are all density operators on `H`, the effects `X̂_w` span all Hermitian operators, and two states have the same statistics if and only if `ρ̂` agrees. The number of parameters of unnormalized states falls from `n(2n+1)` to `n²`.

*Proof.* Let `u_j` be a complex orthonormal basis of `H` with `Θu_j = θ_j u_j`. A linear `X` has a matrix `ℓ_jk`, with `Xu_k = Σ_j ℓ_jk u_j`. An antilinear `X` has a matrix `a_jk`, with `X(zu_k) = Σ_j a_jk z̄ u_j`, and it is symmetric exactly when `a_jk = a_kj`. From `U^t u_k = e^{iθ_k t}u_k`, `M_w` multiplies `ℓ_jk` by `ŵ(θ_k − θ_j)` and `a_jk` by `ŵ(−θ_j − θ_k)`. (i)⇒(ii) is Lemma 0 with `D` the differences and `S` the set of `±(θ_l + θ_m)`; `0 ∉ S` because `0 < θ_l + θ_m < 2π`. (ii)⇒(i): if `θ_j − θ_k ≡ ±(θ_l + θ_m)`, then `|ŵ|` is the same at both (`ŵ(−φ)` is the conjugate of `ŵ(φ)`), so a clock that removes `a_lm` also removes `ℓ_jk`. For the rest, `tr ρX_w` involves only `ρ_L`, since the product of a linear and an antilinear operator has trace zero, and `tr ρ_L X_w = 2 tr_C (ρ̂/2) X̂_w`. Every density operator on `H` is a mixture of `|v⟩⟨v|`. By (ii) the image of the effects spans the Hermitian operators. ∎

**Remark (the effects can be a proper subset).** Theorem 1 gives the complex state space exactly, but only the span of the complex effects. For eigenphases `d, 2d` with small generic `d`, (NR) holds and `2d` is a sum of eigenphases. If `ŵ(2d) = 0` and `ŵ(d) = |ŵ(d)|e^{iα}`, the average of `cos²(dt − α)` is `1/2`, so `|ŵ(d)| ≤ 1/√2` for every clock. A sharp complex record in the basis `(u_1 ± u_2)/√2` is then out of reach (challenger 1). A band narrow compared with the gap is sufficient for sharp effects, by the next proposition, and removes any tuning of the clock. It is not necessary: for eigenphases `π/6, 5π/6` the clock with weight `1/2` at steps 0 and 3 gives `M_w(X) = X_L` exactly, because `U³ = J` (challenger 3).

**Proposition 2 (uniform window).** Let all eigenphases lie within `Δ/2` of some `c ∈ (0, π)`, and let `w` be uniform on `{0, …, T−1}`. For every effect `X`,

`‖M_w(X) − X_L‖ ≤ β`, with `β = ½[(1/T + Δ)/sin c + ΔT/2]`.

For fixed `c` and `Δ → 0`, a window `T ≈ (2/(Δ sin c))^{1/2}` makes `β` of order `(Δ/(2 sin c))^{1/2}`. Every complex effect is `X_L` for some real effect `X` (take `X` linear), so every complex effect is reproduced on every state in this limit. The bound also holds when `X` is an effect on `E ⊗_R F` and only `E` is averaged. So for two parts with separate windows, a joint effect differs from its part linear in both factors by at most `β_1 + β_2`.

*Proof.* Replace `X` by `X − ½`, which changes neither side since `M_w(1) = 1` and 1 is linear. Then `‖X_L‖, ‖X_A‖ ≤ ½`. Write `Θ = c + Θ_0`, `‖Θ_0‖ ≤ Δ/2`. On `X_L` the constant `c` cancels and one step changes `U^{-t}X_LU^t` by at most `Δ/2` in norm, so the average differs from `X_L` by at most `Δ(T−1)/4`. For `X_A`, `U^{-t}X_AU^t = e^{−2Jct}B_t` with `B_t = e^{−JΘ_0t}X_Ae^{JΘ_0t}` and `‖B_{t+1} − B_t‖ ≤ Δ/2`. The partial sums of `e^{−2Jct}` have norm at most `1/sin c`. Summation by parts gives `‖Σ_{t<T}‖ ≤ ½(1 + (T−1)Δ)/sin c`. Nothing changes if `J` and `Θ` act as `J ⊗ 1` and `Θ ⊗ 1`. For two parts, `M ⊗ M − L ⊗ L = (M − L) ⊗ M + L ⊗ (M − L)`, where `M` and `X → X_L` do not increase norms. ∎

**Proposition 3 (the two signings of the ring).** Let `U` be the step of the signed arc digraph of a ring with `N ≥ 3` sites (G9, Section 6).

(a) *Second signing* (gain `−1` on `(x,L) → (x+1,R)`). The eigenphases are `θ(k) = arccos(cos k/√2)`, `k ∈ (2π/N)Z`, and lie in `[π/4, 3π/4]`. (NR) holds if and only if `N` is odd. The least sum of two eigenphases is `π/2` for every `N`.

(b) *First signing* (gain `−1` on `(x,L) → (x−1,L)`). `U` has the eigenvalues `1` and `−1` for every `N`, so Theorem 1 does not apply on `R^V`. On the complement of these eigenvectors the least eigenphase tends to 0 as `N → ∞`.

*Proof.* (a) `U(k)` has trace `√2 cos k` and determinant `1`, so its eigenvalues are `e^{±iθ(k)}`. The values `θ(k)` for the `N` momenta are the `n = N` eigenphases, since `U` is real and `U(−k)` is the conjugate of `U(k)`. Sums lie in `[π/2, 3π/2]` and differences in `[−π/2, π/2]`. Modulo `2π` they can meet only at `±π/2`. A difference `±π/2` needs `k = 0` and `k = π`, and `k = π` is on the ring exactly when `N` is even; the sum `θ(0) + θ(0) = π/2` always occurs. (b) By G9, Lemma 6.1, the eigenvalues at `k = 0` are `1` and `−1`, and `|ω(2π/N)|` tends to 0. ∎

Both signings satisfy the consistency requirement of G9, so the requirement does not select between them. They differ in the eigenvalues `±1` and in the gap for large `N`, not in (NR) at finite `N`: on the complement of its `±1` eigenvectors the first signing satisfies (NR) in many computed cases, for example `N = 6`, where the second fails it (challenger 1). The second signing is the one whose closed walk of length two has gain `−1`. For the whole ring the band is as wide as the gap, so Proposition 2 is useful there only for packets narrow in momentum.

## Several systems

Let `E = E_1 ⊗_R E_2` with step `U_1 ⊗ U_2`, and write `J_1`, `J_2` for `J_1 ⊗ 1` and `1 ⊗ J_2`. Put `K = −J_1J_2`. It is symmetric with `K² = 1`, and `K = 1` on the subspace where `J_1 = J_2`. This is Director G's relative orientation `K_ij`. The parts have *independent clocks* if a joint effect `X` is replaced by `(M_{w_1} ⊗ M_{w_2})(X)`.

**Theorem 4 (two systems, independent clocks).** Let both parts satisfy (NR), with clocks as in Theorem 1.

(a) The averaged joint effects span the symmetric operators that commute with `J_1` and `J_2`, of dimension `2n_1²n_2²`. These preserve `K`. On `K = 1` they are the Hermitian operators of `H_1 ⊗_C H_2`, and on `K = −1` those of `H_1 ⊗_C H̄_2`. The states of two parts are therefore those of complex quantum theory with the ordinary tensor product, together with one classical label `K = ±1`. For narrow bands the effects are too, within `β_1 + β_2`.

(b) Averaged product effects span a space of dimension `n_1²n_2²` only, which does not contain `K`. They do not determine the state: the states proportional to `1 + K` and `1 − K` give equal probability to every product effect, and the joint effect `(1+K)/2` separates them. (Product statistics can still bound `K` for some states: for qubits, `XX − YY + ZZ` reaches 3 on `K = 1` and at most 1 on `K = −1`.)

(c) On `K = 1` averaged product effects determine `ρ̂`. In particular, locality of marginals (QU1, Proposition 5(i)) holds for several parts when all relative orientations are `+1`, and fails on the whole space.

*Proof.* (a) Decompose `X` into components that are linear or antilinear in each factor. A symmetric `X` is a sum of products of two symmetric or of two skew operators. A skew linear operator is `J` times a symmetric one, `M_w` commutes with multiplication by `J`, and the multipliers of a skew antilinear operator are the same `ŵ(−θ_j − θ_k)`. So by Theorem 1, `M_{w_1} ⊗ M_{w_2}` removes every component that is antilinear in some factor and is injective on the rest, which it maps to itself. An operator commuting with `J_1` and `J_2` commutes with `K`. On `K = ±1`, `J_2 = ±J_1`, which gives `H_1 ⊗_C H_2` and `H_1 ⊗_C H̄_2` with complex structure `J_1`, each of complex dimension `n_1n_2`. (b) The first claim is Theorem 1 for each factor. `tr K(X ⊗ Y) = −tr(J_1X) tr(J_2Y) = 0`, as the trace of a skew operator times a symmetric one is zero. (c) On `K = 1` averaged product effects are `X̂ ⊗ Ŷ`, whose span is all Hermitian operators of `H_1 ⊗_C H_2`. For several parts with all orientations `+1` the space is the complex tensor product, where the partial trace is determined by product effects. ∎

For `m` parts there are `2^{m−1}` sectors.

**Remark (one common clock is not enough).** The product of gain graphs in G8 advances both factors together. If only the common step is unresolved, the averaged joint effects need not be linear. Take two parts with `n = 1` and eigenphases `θ` and `π − θ`, `θ ≠ π/2`. Each satisfies (NR). An antilinear joint component on `K = 1` is multiplied by `ŵ(±2π) = 1`, so it survives every clock. Independent unresolved clocks are a premise.

**Proposition 5 (what fixes and what spoils the orientation).**

(a) *Independent preparations.* `tr K(ρ_1 ⊗ ρ_2) = 0`: each value of `K` has probability `1/2`.

(b) *Protection.* Let the eigenphases of both parts lie within `Δ/2` of `c`. Put `δ = 2 min(sin(c − Δ/2), sin(c + Δ/2)) − 2 sin(Δ/2)`, and suppose `δ > 0`. Let `V` be any fixed orthogonal map of `E` with `ε = ‖V − U_1 ⊗ U_2‖ < δ/2`. A state with `K = 1` has, after any number of steps of `V`, probability at most `4ε²/(δ − ε)²` of `K = −1`.

(b′) *Protection of `m` parts.* Let all eigenphases of `m` parts lie within `Δ/2` of `c`, and put `δ_m = 2 min_{1≤j≤m−1} |sin jc| − 4 sin(mΔ/4)`. If `mΔ ≤ 2π`, `V` is a fixed orthogonal map with `ε = ‖V − U_1 ⊗ … ⊗ U_m‖ < δ_m/2`, and the state starts in the sector where all orientations agree, the probability of leaving that sector is at most `8ε²/(δ_m − ε)²` after any number of steps. The hypothesis fails if `c/π` is a fraction with denominator below `m`. This protects the orientations. If also `|sin mc|` is included in the minimum, the same argument keeps the two discs about `e^{±imc}` apart, and the complex structure of the aligned sector is protected as well.

(c) *Common parent.* Let a parent `(E_0, U_0)` have eigenphases `Ω_i`, and let `W : E_0 → E_1 ⊗ E_2` be any real linear map. Suppose the set of `±(θ_j + θ'_k − Ω_i)` is disjoint modulo `2π` from the set of `±(θ_j + θ'_k + Ω_i)` and `±(θ_j − θ'_k ± Ω_i)`, and the latter does not contain 0. Then for a clock given by Lemma 0, the averaged map `Σ_t w(t)(U_1 ⊗ U_2)^{-t}WU_0^t` has its image in `K = 1` and is linear: it intertwines `J_0` with `J_1` and with `J_2`. The assignment of the averaged map to `W` is injective on the maps `W` that are linear with image in `K = 1`, so the averaged map is zero only if `W` has no such component.

(d) *Sharp records.* Let `ρ` be a state on `K = 1`. Let `P` be a projection of `E_1`, and let the outcome `P` be recorded. The probability of the outcome together with `K = −1` afterwards is `tr ρ(L − L²)` with `L = P_L`. If `P` has rank one and the outcome can occur, the conditional probability of `K = −1` is exactly `1/2`. This holds whether or not the step is known, as long as the record is sharp at some step. If `P` commutes with `J_1`, `K` is unchanged.

*Proof.* (a) As in Theorem 4(b). (b) On the complexification, `U_1 ⊗ U_2` has eigenvalues `e^{±i(θ+θ')}` on `K = 1` and `e^{±i(θ−θ')}` on `K = −1`. Write `P_±` for the projections `(1 ± K)/2`. The second set lies in the disc of radius `r = 2 sin(Δ/2)` about 1, and the first outside radius `R = r + δ`. `V` is joined to `U_1 ⊗ U_2` by orthogonal maps at distance at most `ε`, and an orthogonal map at distance `ε` has its spectrum within `ε` of that of `U_1 ⊗ U_2`. So `V` has spectral projections `Q_−` (disc of radius `r + ε`) and `Q_+` (outside radius `R − ε`) with `Q_+ + Q_− = 1`. For `Z = Q_−P_+`, `(V − 1)Z − Z(U_1 ⊗ U_2 − 1) = Q_−(V − U_1 ⊗ U_2)P_+`. Since `‖(V−1)Q_−‖ ≤ r + ε` and `U_1 ⊗ U_2 − 1` is bounded below by `R` on `P_+`, `‖Z‖ ≤ ε/(δ − ε) = η`. In the same way `‖Q_+P_−‖ ≤ η`. Then `P_−V^tP_+ = P_−Q_−V^tQ_−P_+ + P_−Q_+V^tQ_+P_+` has norm at most `2η`. (b′) The aligned sector has eigenvalues in the discs of radius `r = 2 sin(mΔ/4)` about `e^{±imc}`. A sector with `p` parts reversed has phases within `mΔ/2` of `±(m − 2p)c`, `1 ≤ p ≤ m−1`, and the chord from `±mc` to `±(m−2p)c` is `2|sin pc|` or `2|sin (m−p)c|`. So all other eigenvalues lie at distance at least `r + δ_m` from both centres. Let `Q_o` be the spectral projection of `V` outside both discs of radius `r + ε`. The argument of (b), about each centre, gives `ε/(δ_m − ε)` for each of the two discs, hence `‖Q_oP‖, ‖P_oQ‖ ≤ √2 ε/(δ_m − ε)`, and the leak has norm at most `2√2 ε/(δ_m − ε)`. (c) `K = 1` components of `W` that are linear are multiplied by `ŵ(Ω_i − θ_j − θ'_k)`, antilinear ones by `ŵ` at `±(Ω_i + θ_j + θ'_k)`, and `K = −1` components by `ŵ` at `±Ω_i ± (θ_j − θ'_k)`. (d) Write `P = L + A`. `A` anticommutes with `J_1`, so it exchanges `K = ±1`, and `L` preserves them. The part of `PρP` on `K = −1` is `AρA`, with trace `tr ρA²`. At another step `P` becomes `U^{-t}PU^t`, again a projection of rank one, so the value `1/2` survives an average over steps. The linear part of `P² = P` is `L² + A² = L`. For `P = vvᵀ`, `L = (vvᵀ + Jv(Jv)ᵀ)/2` and `L² = L/2`. ∎

The average in (c) is a sum of amplitudes, not of probabilities: the first-order amplitude for a weak conversion that can happen at any step of a window and leaves no record of when. The argument of (b), with discs about `e^{ic}`, also shows that a weak real perturbation of one system changes `J` only by a small rotation.

**Remark (limits of (b) and (b′)).** Both need a fixed `V`. A coupling modulated at twice the eigenphase reverses `K` completely however weak it is: with `ε = 0.01`, after 157 steps (challenger 2). Modulation at the eigenphase itself does it at second order (challenger 3). For three parts at `c = π/2`, where `δ_3 ≤ 0`, a fixed three-body coupling does the same.

## How independently prepared parts come to share an orientation

The statements of this section come from the builder of the review stack. I checked the proofs by hand and tested the statements with a separate program (P15 to P17). Full proofs are in `reviews/builder_orientation/NOTES.txt`.

**Proposition 6 (local means do not suffice).** Start from any mixture of products of real states of `m` parts, each with any real local ancilla. Apply any sequence of real operators, each local to one part, chosen with shared randomness and with communication of all outcomes. Then, conditional on every sequence of outcomes that can occur, each of the `2^{m−1}` sectors has weight exactly `2^{−(m−1)}`.

*Proof.* A local operator maps products of symmetric positive matrices to such products. The projection on a sector is `2^{−(m−1)}` times a sum of `1` and of signed products of the `J_i` over non-empty even sets of parts. The trace of such a product with a product state contains a factor `tr(J_ia_i) = 0`. ∎

**Proposition 7 (one contact heralds the orientation).** Let the eigenphases of both parts lie within `Δ/2` of `c`. Add a third carrier `E_0` with step `U_0`, so that the space is `(E_1 ⊗ E_2) ⊕ E_0`: two carriers, or one. Put `V_0 = (U_1 ⊗ U_2) ⊕ U_0` and `r = 2 sin(Δ/2)`. Let `δ > 0` be such that `|e^{iφ} − 1| ≥ r + δ` for all phases `φ` of `U_0` and of the sector `K = 1`. Let `V` be any fixed orthogonal map with `ε = ‖V − V_0‖ < δ/2`, and `η = ε/(δ − ε)`.

(a) A pair with `K = −1` is found as one carrier with probability at most `4η²`, after any number of steps.

(b) If "one" is recorded and, after any further steps, "two", then the weight of `K = −1` is at most `4η²/q`, for any initial state, where `q` is the conditional probability of "two" given "one". (This says something only if `q` is large compared with `η²`.)

*Proof.* The sector `K = −1` has phases `±(θ − θ')`, in the disc of radius `r` about 1, and the rest of the spectrum of `V_0` lies outside radius `r + δ`. The argument of Proposition 5(b) gives (a) and the same bound for the reverse passage. After "one" the state lies in `E_0`, so "two with `K = −1`" has probability at most `4η²`; divide by `q`. ∎

This covers parts of any dimension `n`, at the price of keeping only the pairs that fused and separated.

The coupling is real and need not refer to `J` or `K`. The sector is selected by the match of the phase `2c` of the fused carrier: `K = 1` rotates at `θ + θ'`, and `K = −1` hardly rotates.

**Proposition 8 (orientation from contacts with one reference).** Let `V = e^{gG}V_0`, where `G` is skew and couples `E_0` to `E_1 ⊗ E_j` by a real map `W`. Let `W̄` be the part of `W` that commutes with the steps, that is, the average of `(U_1 ⊗ U_j)^{-t}WU_0^t` over `t`. Suppose the phases of `U_0` differ modulo `2π` from all `±(θ − θ')`, and

(I) `W̄` is `κ > 0` times an isometry of `E_0` onto the whole sector `K = 1`.

The protocol starts with `E_0` empty. Run `T ≈ π/(2gκ)` steps and record "one" or "two". After "two", reflect part `j` by the real map that conjugates in an eigenbasis of `Θ_j`. After "one", run `T` more steps and record; if it is "one" again, count a failure.

(a) For two parts and any initial state of the pair, products of real states included, the total weight that is misaligned or failed is `O(g²)` as `g → 0`, for fixed steps and fixed `W`, uniformly in the state. Nothing is post-selected.

(b) For `m` parts, contacts of parts `2, …, m` with part 1, one after another, make all orientations equal up to a total weight `O(g²)`.

(c) For parts with `n = 1` and one eigenphase `c ≠ π/2`, with `U_0` of phase `2c`, condition (I) holds for all real `W` outside a proper subspace. At `c = π/2` it fails for generic `W`. For `n > 1` it is a real restriction: all pairs of phases must be transferred at one rate, and a generic coupling with matched phases does not do so.

*Proof (outline; constants in the builder's notes).* On time scales `1/g`, `V^tV_0^{−t}` differs from `e^{tgḠ}` by `O(g)`, where `Ḡ` is the average of `G` over the steps. `Ḡ` vanishes on `K = −1` and, after time `T`, is a quarter turn `S` that exchanges `K = 1` with `E_0` and commutes with `V_0`. So "one" occurs only from `K = 1`. The second quarter turn restores the pair, and since `S² = −1` on `K = 1`, the net effect on that branch is the free step up to a sign. "Two" leaves `K = −1`, and the reflection reverses `J_j`. In both branches `J_1` and the other parts are changed only by the free step, so earlier orientations survive. Distances add, and the misaligned weight is at most the square of a distance. ∎

(The builder assumed in (b) that `W̄` is linear, and put the failure at `c = π/2` down to that. Challenger 4 showed that the assumption is not needed; the failure there is that of (I). The last argument above is the reason.)

Computed from random products of real states, with failures counted, at `c = 1` and `g = 0.002` for ten random pairs of couplings: the misaligned weight is at most `4.7 × 10⁻⁵` for two parts and `9.1 × 10⁻⁵` for three. For three parts at `c = π/2`, where (I) fails, it lies between `0.24` and `0.55`.

## What the result says, and what it does not

**What is obtained.** No complex number, no quaternion and no auxiliary bit is put in. Take a real signed walk without eigenvalues `±1`, satisfying (NR), whose records do not resolve the step, with the clocks of Theorem 1 or, on a narrow band, a plain window.

- One system has exactly the state space of complex quantum theory (Theorem 1). It has every complex effect in the limit of a narrow band (Proposition 2). The imaginary unit is the walk's own quarter turn.
- Several systems that share one orientation have the states of the ordinary complex tensor product and, in the same limit, its effects. The locality premise that QU1 had to assume then holds (Theorem 4). Computed instance: at `c = 1`, `Δ = 10⁻⁶` and a window of 1541 steps, an aligned pair reaches the CHSH value `2.82842`, against `2√2 = 2.82843`.
- Parts that were prepared independently acquire a shared orientation, up to an error that vanishes with the coupling, by one weak real contact each with a common reference, for couplings that satisfy condition (I) of Proposition 8. For `n = 1` and `c ≠ π/2` generic couplings do. For larger parts the condition has to be imposed, or the pairs that fused have to be selected (Proposition 7). Local means cannot do it (Proposition 6).

This is a route around the obstacle G9-01-06, which holds for records at a known step.

**What replaces the old premise.** The premise "locality of marginals" is replaced by these five.

1. *Carrier.* It is real and reversible, and the states used lie in a band around `c` that is narrow compared with `min |sin jc|`, `1 ≤ j ≤ m`, for `m` parts.
2. *Clock.* Records do not resolve the step, independently for each part.
3. *Couplings.* Between preparation and final record the total step is a fixed map, close to the free one compared with the gap. Modulated couplings are not covered and can reverse the orientation.
4. *Records on the way.* A record that is followed by further records acts linearly for `J`. A general sharp record in the middle of an experiment destroys the orientation (Proposition 5(d)).
5. *Orientation.* Before the experiment the parts have been given one orientation: by the protocol of Proposition 8 with all it needs (a third carrier, empty at the start, matched in phase and satisfying (I); a contact of definite length; the record "one" or "two"; and a reflection after "two"), or by selection of fused pairs (Proposition 7), or by descent from a common parent (Proposition 5(c)). Premises 3 and 4 apply after this preparation.

**What fails.** The strong claim C6, that the carrier with unresolved clocks yields complex quantum theory for composites with no further premise, is false. Two parts prepared independently, as a product of real states, have `K = ±1` with equal weight. Averaged records are a special case of real quantum theory with the real tensor product, so the published bound applies: independent sources, with shared randomness, score at most `7.6605` in the network of Renou et al., complex quantum theory gives `6√2 ≈ 8.49`, and the measured value is `7.83(3)` (values as cited in Director G's note). So in this theory the sources of that experiment cannot be real product states; they must have had a contact or a common origin. Whether operational independence implies a product state is contested ([arXiv:2610.03644](https://arxiv.org/abs/2610.03644)).

**What is still assumed.** Second order of the rule, end vertices as records, the signed carrier, and all real states and effects. Premises 1 to 5 are not derived. That the matched carrier of premise 5 exists on a walk of the program is not shown: `(E_1 ⊗ E_2) ⊕ E_0` is a direct sum, not a product of gain graphs. A system without a gap (a massless one, or the first signing) is not covered.

**What would count against it.** If records could resolve the step, a term rotating at twice the eigenphase would appear. If the eigenphase were the rest energy of an electron times the step, that rotation would have frequency `2mc²/h ≈ 2.5 × 10²⁰` Hz. This identification is an illustration, not a result.

**Relation to earlier work.** The removal of the antilinear part by fast rotation is the mechanism of Aleksandrova, Borish and Wootters. There one shared auxiliary rebit is postulated and rotates. Here each carrier has its own rotation, which exists without being added, and the relative orientation of carriers becomes a question. The projection on `K = 1` is the operator `½(1⊗1 − J⊗J)` in Appendix B of Hoffreumon and Woods, who use it to define a composition rule. Here it arises as one of two sectors, with a mechanism that protects it and one that prepares it. Director G's network note already prepares a common orientation by a joint contact in a signed circuit; Propositions 7 and 8 do it by a weak coupling whose selectivity comes from a matched phase. Approximate symmetries protected by a large frequency are standard in driven systems, and the rotating-wave approximation is the textbook form of Proposition 2. No priority is claimed, and the literature search was limited.

Gates P4 and P6 stay OPEN. The result is CONDITIONAL on premises 1 to 5.

## References

- Paper G9 of the program, Proposition 5.1, Proposition 5.3, Section 6; paper G8; QU1 at commit `08a6c17` (PR 330).
- [Director G, network note](../../../Director_G/Network_phase_and_probability_records.md).
- A. Aleksandrova, V. Borish and W. K. Wootters, "Real-vector-space quantum theory with a universal quantum bit", Phys. Rev. A 87, 052106 (2013), [arXiv:1210.4535](https://arxiv.org/abs/1210.4535).
- T. Hoffreumon and M. P. Woods, [arXiv:2504.02808](https://arxiv.org/abs/2504.02808), [arXiv:2610.03644](https://arxiv.org/abs/2610.03644).
- M.-O. Renou et al., Nature 600, 625 (2021), [arXiv:2101.10873](https://arxiv.org/abs/2101.10873). D. Wu et al., Phys. Rev. Lett. 129, 140401 (2022).
- G. W. Gibbons and H.-J. Pohle, [arXiv:gr-qc/9302002](https://arxiv.org/abs/gr-qc/9302002).
- D. V. Else, B. Bauer and C. Nayak, [arXiv:1607.05277](https://arxiv.org/abs/1607.05277). D. A. Abanin, W. De Roeck, W. W. Ho and F. Huveneers, [arXiv:1509.05386](https://arxiv.org/abs/1509.05386).
