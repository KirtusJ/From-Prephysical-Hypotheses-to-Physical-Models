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

For such a clock, `tr ρ M_w(X) = tr_C ρ̂ X̂_w` with `X_w = M_w(X_L)`. The states `ρ̂` that occur are all density operators on `H`, the effects span all Hermitian operators, and two states have the same statistics if and only if `ρ̂` agrees. The number of parameters falls from `n(2n+1)` to `n²`.

*Proof.* Let `u_j` be a complex orthonormal basis of `H` with `Θu_j = θ_j u_j`. A linear `X` has a matrix `ℓ_jk`, with `Xu_k = Σ_j ℓ_jk u_j`. An antilinear `X` has a matrix `a_jk`, with `X(zu_k) = Σ_j a_jk z̄ u_j`, and it is symmetric exactly when `a_jk = a_kj`. From `U^t u_k = e^{iθ_k t}u_k`, `M_w` multiplies `ℓ_jk` by `ŵ(θ_k − θ_j)` and `a_jk` by `ŵ(−θ_j − θ_k)`. (i)⇒(ii) is Lemma 0 with `D` the differences and `S` the set of `±(θ_l + θ_m)`; `0 ∉ S` because `0 < θ_l + θ_m < 2π`. (ii)⇒(i): if `θ_j − θ_k ≡ ±(θ_l + θ_m)`, then `|ŵ|` is the same at both (`ŵ(−φ)` is the conjugate of `ŵ(φ)`), so a clock that removes `a_lm` also removes `ℓ_jk`. For the rest, `tr ρX_w` involves only `ρ_L`, since the product of a linear and an antilinear operator has trace zero, and `tr ρ_L X_w = 2 tr_C (ρ̂/2) X̂_w`. Every density operator on `H` is a mixture of `|v⟩⟨v|`. By (ii) the image of the effects spans the Hermitian operators. ∎

The clock never needs to be tuned if sharp effects are wanted only on a narrow band.

**Proposition 2 (uniform window).** Let all eigenphases lie within `Δ/2` of some `c ∈ (0, π)`, and let `w` be uniform on `{0, …, T−1}`. For every effect `X`,

`‖M_w(X) − X_L‖ ≤ (1/T + Δ)/sin c + ΔT/2`.

With `T` of order `(2/(Δ sin c))^{1/2}` the right side is of order `(2Δ/sin c)^{1/2}`. So as `Δ → 0` every complex effect is reproduced on every state.

*Proof.* `‖X_L‖, ‖X_A‖ ≤ 1`. Write `Θ = c + Θ_0`, `‖Θ_0‖ ≤ Δ/2`. On `X_L` the constant `c` cancels and one step changes `U^{-t}X_LU^t` by at most `Δ` in norm, so the average differs from `X_L` by at most `Δ(T−1)/2`. For `X_A`, `U^{-t}X_AU^t = e^{−2Jct}B_t` with `B_t = e^{−JΘ_0t}X_Ae^{JΘ_0t}` and `‖B_{t+1} − B_t‖ ≤ Δ`. The partial sums of `e^{−2Jct}` have norm at most `1/sin c`. Summation by parts gives `‖Σ_{t<T}‖ ≤ (1 + (T−1)Δ)/sin c`. ∎

**Proposition 3 (the two signings of the ring).** Let `U` be the step of the signed arc digraph of a ring with `N ≥ 3` sites (G9, Section 6).

(a) *Second signing* (gain `−1` on `(x,L) → (x+1,R)`). The eigenphases are `θ(k) = arccos(cos k/√2)`, `k ∈ (2π/N)Z`, and lie in `[π/4, 3π/4]`. (NR) holds if and only if `N` is odd. The least sum of two eigenphases is `π/2` for every `N`.

(b) *First signing* (gain `−1` on `(x,L) → (x−1,L)`). `U` has the eigenvalues `1` and `−1` for every `N`, so Theorem 1 does not apply on `R^V`. On the complement of these eigenvectors the least eigenphase tends to 0 as `N → ∞`.

*Proof.* (a) `U(k)` has trace `√2 cos k` and determinant `1`, so its eigenvalues are `e^{±iθ(k)}`. The values `θ(k)` for the `N` momenta are the `n = N` eigenphases, since `U` is real and `U(−k)` is the conjugate of `U(k)`. Sums lie in `[π/2, 3π/2]` and differences in `[−π/2, π/2]`. Modulo `2π` they can meet only at `±π/2`. A difference `±π/2` needs `k = 0` and `k = π`, and `k = π` is on the ring exactly when `N` is even; the sum `θ(0) + θ(0) = π/2` always occurs. (b) By G9, Lemma 6.1, the eigenvalues at `k = 0` are `1` and `−1`, and the eigenphase `|ω(2π/N)|` tends to 0. ∎

Both signings satisfy the consistency requirement of G9, so the requirement does not select between them. The gap does. The second signing is the one whose closed walk of length two has gain `−1`.

## Several systems

Let `E = E_1 ⊗_R E_2` with step `U_1 ⊗ U_2`, and write `J_1`, `J_2` for `J_1 ⊗ 1` and `1 ⊗ J_2`. Put `K = −J_1J_2`. It is symmetric with `K² = 1`, and `K = 1` on the subspace where `J_1 = J_2`. This is Director G's relative orientation `K_ij`. The parts have *independent clocks* if a joint effect `X` is replaced by `(M_{w_1} ⊗ M_{w_2})(X)`.

**Theorem 4 (two systems, independent clocks).** Let both parts satisfy (NR), with clocks as in Theorem 1.

(a) The averaged joint effects span the symmetric operators that commute with `J_1` and `J_2`, of dimension `2n_1²n_2²`. These preserve `K`. On `K = 1` they are the Hermitian operators of `H_1 ⊗_C H_2`, and on `K = −1` those of `H_1 ⊗_C H̄_2`. The theory of two parts is therefore complex quantum theory with the ordinary tensor product, together with one classical label `K = ±1`.

(b) Averaged product effects span a space of dimension `n_1²n_2²` only. They cannot read `K`: the states proportional to `1 + K` and `1 − K` give equal probability to every product effect, and the joint effect `(1+K)/2` separates them.

(c) On `K = 1` product effects determine the state. In particular, locality of marginals (QU1, Proposition 5(i)) holds for several parts when all relative orientations are `+1`, and fails on the whole space.

*Proof.* (a) Decompose `X` into components that are linear or antilinear in each factor. By Theorem 1, `M_{w_1} ⊗ M_{w_2}` removes every component that is antilinear in some factor and is injective on the rest, which it maps to itself. An operator commuting with `J_1` and `J_2` commutes with `K`. On `K = ±1`, `J_2 = ±J_1`, which gives `H_1 ⊗_C H_2` and `H_1 ⊗_C H̄_2` with complex structure `J_1`, each of complex dimension `n_1n_2`. (b) The first claim is Theorem 1 for each factor. `tr K(X ⊗ Y) = −tr(J_1X) tr(J_2Y) = 0`, as the trace of a skew operator times a symmetric one is zero. (c) On `K = 1` averaged product effects are `X̂ ⊗ Ŷ`, whose span is all Hermitian operators of `H_1 ⊗_C H_2`. For several parts with all orientations `+1` the space is the complex tensor product, where the partial trace is determined by product effects. ∎

For `m` parts there are `2^{m−1}` sectors.

**Remark (one common clock is not enough).** The product of gain graphs in G8 advances both factors together. If only the common step is unresolved, the averaged joint effects need not be linear. An antilinear joint component on `K = 1` is multiplied by `ŵ` at a sum of four eigenphases, and that sum can be `2π`. On an even ring with the second signing, `θ(π − k) = π − θ(k)`, so such components survive every clock. Independent unresolved clocks are a premise.

**Proposition 5 (what fixes and what spoils the orientation).**

(a) *Independent preparations.* `tr K(ρ_1 ⊗ ρ_2) = 0`: each value of `K` has probability `1/2`.

(b) *Protection.* Let the eigenphases of both parts lie within `Δ/2` of `c`. Put `δ = 2 min(sin(c − Δ/2), sin(c + Δ/2)) − 2 sin(Δ/2)`, and suppose `δ > 0`. Let `V` be any orthogonal map of `E` with `ε = ‖V − U_1 ⊗ U_2‖ < δ/2`. A state with `K = 1` has, after any number of steps of `V`, probability at most `4ε²/(δ − ε)²` of `K = −1`.

(c) *Common parent.* Let a parent `(E_0, U_0)` have eigenphases `Ω_i`, and let `W : E_0 → E_1 ⊗ E_2` be any real linear map. Suppose the set of `±(θ_j + θ'_k − Ω_i)` is disjoint modulo `2π` from the set of `±(θ_j + θ'_k + Ω_i)` and `±(θ_j − θ'_k ± Ω_i)`, and the latter does not contain 0. Then for a clock given by Lemma 0, the averaged map `Σ_t w(t)(U_1 ⊗ U_2)^{-t}WU_0^t` has its image in `K = 1` and is linear: it intertwines `J_0` with `J_1` and with `J_2`.

(d) *Sharp records.* Let `ρ` be a state on `K = 1` commuting with `J_1`. Let `P` be a projection of `E_1`, and let the outcome `P` be recorded at a known step. The probability of the outcome together with `K = −1` afterwards is `tr ρ(L − L²)` with `L = P_L`. If `P` has rank one, the conditional probability of `K = −1` is exactly `1/2`.

*Proof.* (a) As in Theorem 4(b). (b) On the complexification, `U_1 ⊗ U_2` has eigenvalues `e^{±i(θ+θ')}` on `K = 1` and `e^{±i(θ−θ')}` on `K = −1`. Write `P_±` for the projections `(1 ± K)/2`. The second set lies in the disc of radius `r = 2 sin(Δ/2)` about 1, and the first outside radius `R = r + δ`. `V` is joined to `U_1 ⊗ U_2` by orthogonal maps at distance at most `ε`, and an orthogonal map at distance `ε` has its spectrum within `ε` of that of `U_1 ⊗ U_2`. So `V` has spectral projections `Q_−` (disc of radius `r + ε`) and `Q_+` (outside radius `R − ε`) with `Q_+ + Q_− = 1`. For `Z = Q_−P_+`, `(V − 1)Z − Z(U_1 ⊗ U_2 − 1) = Q_−(V − U_1 ⊗ U_2)P_+`. Since `‖(V−1)Q_−‖ ≤ r + ε` and `U_1 ⊗ U_2 − 1` is bounded below by `R` on `P_+`, `‖Z‖ ≤ ε/(δ − ε) = η`. In the same way `‖Q_+P_−‖ ≤ η`. Then `P_−V^tP_+ = P_−Q_−V^tQ_−P_+ + P_−Q_+V^tQ_+P_+` has norm at most `2η`. (c) `K = 1` components of `W` that are linear are multiplied by `ŵ(Ω_i − θ_j − θ'_k)`, antilinear ones by `ŵ` at `±(Ω_i + θ_j + θ'_k)`, and `K = −1` components by `ŵ` at `±Ω_i ± (θ_j − θ'_k)`. (d) Write `P = L + A`. `A` anticommutes with `J_1`, so it exchanges `K = ±1`, and `L` preserves them. The part of `PρP` on `K = −1` is `AρA`, with trace `tr ρA²`. The linear part of `P² = P` is `L² + A² = L`. For `P = vvᵀ`, `L = (vvᵀ + Jv(Jv)ᵀ)/2` and `L² = L/2`. ∎

The average in (c) is the first-order amplitude for a weak conversion that can happen at any step of the window. The argument of (b), with discs about `e^{ic}`, also shows that a weak real perturbation of one system changes `J` only by a small rotation.

## What the result says, and what it does not

**What is obtained.** No complex number, no quaternion and no auxiliary bit is put in. A real signed walk whose records do not resolve the step has, for each system, exactly the states and the statistics of complex quantum theory. The imaginary unit is the walk's own quarter turn. This supplies, for one system, the missing structure in gate P4, and it removes the obstacle G9-01-06 for unresolved records. For several systems with a common orientation, the ordinary complex tensor product follows, and with it the locality premise that QU1 had to assume.

**What replaces the old premise.** The premise "locality of marginals" is replaced by these four.

1. The carrier is real, reversible and has a gap: no eigenphase near `0` or `π`, and (NR).
2. Records do not resolve the step, independently for each part.
3. Between preparation and final record, couplings are weak compared with the gap. A sharp record in the middle of an experiment destroys the orientation (Proposition 5(d)).
4. The parts share one orientation, for example by descent from a common parent.

**What fails.** The strong claim C6, that the carrier with unresolved clocks yields complex quantum theory for composites with no further premise, is false. Two parts prepared independently, as a product of real states, have `K = ±1` with equal weight. For the entanglement-swapping network of Renou et al., Director G's note gives the score `4√2 ≈ 5.66` for this mixture, against `6√2 ≈ 8.49` for a common orientation. The measured value is `7.83(3)`. So in this theory laboratory sources cannot be prepared as real product states; they have to inherit an orientation. Whether operational independence implies a product state is contested ([arXiv:2610.03644](https://arxiv.org/abs/2610.03644)).

**What is still assumed.** Second order of the rule, end vertices as records, the signed carrier, and all real states and effects. Premises 1 to 4 are not derived. A system without a gap (a massless one, or the first signing) is not covered.

**What would count against it.** If records could resolve the step, a term rotating at twice the eigenphase would appear. If the eigenphase were the rest energy of an electron times the step, that rotation would have frequency `2mc²/h ≈ 2.5 × 10²⁰` Hz. This identification is an illustration, not a result.

**Relation to earlier work.** The removal of the antilinear part by fast rotation is the mechanism of Aleksandrova, Borish and Wootters. There one shared auxiliary rebit is postulated and rotates; here each carrier has its own rotation, which exists without being added, and the relative orientation of carriers becomes a question. The projection on `K = 1` is the operator in the composition rule of Hoffreumon and Woods; here the same rule arises as one of two sectors, with a mechanism that protects it. Approximate symmetries protected by a large frequency are standard in driven systems. The rotating-wave approximation is the textbook form of Proposition 2. No priority is claimed for the parts, and the literature search was limited.

Gates P4 and P6 stay OPEN. The result is CONDITIONAL on premises 1 to 4.

## References

- Paper G9 of the program, Proposition 5.1, Proposition 5.3, Section 6; paper G8; QU1 at commit `08a6c17` (PR 330).
- [Director G, network note](../../../Director_G/Network_phase_and_probability_records.md).
- A. Aleksandrova, V. Borish and W. K. Wootters, "Real-vector-space quantum theory with a universal quantum bit", Phys. Rev. A 87, 052106 (2013), [arXiv:1210.4535](https://arxiv.org/abs/1210.4535).
- T. Hoffreumon and M. P. Woods, [arXiv:2504.02808](https://arxiv.org/abs/2504.02808), [arXiv:2610.03644](https://arxiv.org/abs/2610.03644).
- M.-O. Renou et al., Nature 600, 625 (2021), [arXiv:2101.10873](https://arxiv.org/abs/2101.10873). D. Wu et al., Phys. Rev. Lett. 129, 140401 (2022).
- G. W. Gibbons and H.-J. Pohle, [arXiv:gr-qc/9302002](https://arxiv.org/abs/gr-qc/9302002).
- D. V. Else, B. Bauer and C. Nayak, [arXiv:1607.05277](https://arxiv.org/abs/1607.05277). D. A. Abanin, W. De Roeck, W. W. Ho and F. Huveneers, [arXiv:1509.05386](https://arxiv.org/abs/1509.05386).
