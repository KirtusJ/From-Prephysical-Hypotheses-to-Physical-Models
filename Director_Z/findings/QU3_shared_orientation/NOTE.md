---
title: "QU3. How independently prepared real walks come to share one rotation direction"
status: working finding, not issued; under review (see REVIEW.md)
date: 2026-12-24
gates: P4 (phase and complex structure), P6 (composition)
open problems: OP-11, OP-18, OP-20, OP-22
---

# QU3. How independently prepared real walks come to share one rotation direction

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada.
Assistance: Claude (Anthropic), a thread session of the Scarlett Research project, 24 December 2026.

## Question

A real reversible step without eigenvalues `±1` rotates, and its rotation defines an imaginary unit `J` (paper G9, Proposition 5.1). Real systems combine as in complex quantum theory when their imaginary units agree, that is, when the relative orientations `K_ij = −J_iJ_j` are all `+1` (QU2, Theorem 4). Systems prepared independently as products of real states do not agree: each `K_ij` is `±1` with probability `1/2`. QU2 therefore assumed a shared orientation as its fifth premise. It gave one way to produce it, which needs a third carrier of matched phase, a contact of tuned strength, a recorded outcome and a reflection, and it did not find a walk of the program that does this.

This note separates two cases. For parts that all rotate at one generic rate, processes that exchange no rotation phase with anything else can sort orientations but not change their balance; a sharp bound follows, and it is attained. Processes without that restriction can align everything. For both cases there is an exact walk on a signed gain digraph.

## Setting

Part `j`, `1 ≤ j ≤ n`, is a real space `E_j` with an orthogonal step `U_j = e^{J_jΘ_j}` without eigenvalues `±1`; `Θ_j` is symmetric, commutes with `J_j` and has spectrum in `(0, π)`. The parts are *flat* if all `Θ_j` equal one number `c`. The joint free step is `U = U_1 ⊗ … ⊗ U_n`. On the complexification, `J_j` has eigenvalues `s_j i`, `s_j = ±1`. Put `Q = s_1 + … + s_n`. The value of `|Q|` is unchanged when all `s_j` are reversed, and the projection `P_q` on `|Q| = q` is a real operator, a polynomial in the `K_ij`. If `p` of the signs are `+1`, the largest set of parts that agree has `max(p, n−p) = (n + |Q|)/2` members.

An *ancilla at rest* is a real space `F` with step `1`. A *conserving process* is a real orthogonal map `V` of `E_1 ⊗ … ⊗ E_n ⊗ F` with `V(U ⊗ 1) = (U ⊗ 1)V`: it exchanges no phase of the joint free step with anything. All ancillas are finite-dimensional.

A conserving process has the same effect, up to free steps, whether it is applied now or later. The converse is false. A map `L` of states can satisfy `L(UρUᵀ) = U L(ρ) Uᵀ` without being conserving, and the results below do not hold for that larger class (see the remark on reflections).

## What conserving processes cannot do

**Proposition 1 (conservation).** Let the parts be flat, and let `jc/π` be no integer for `1 ≤ j ≤ n−1`.

(a) A conserving process commutes with every `P_q`. The weight of each value of `|Q|` is the same before and after, for any state of parts and ancilla.

(b) If the parts are prepared as a product of real states, or a mixture of such products, then for `m` designated outputs, `2 ≤ m ≤ n`,

`Pr(outputs 1, …, m agree) ≤ B(n, m) = Pr(max(p, n−p) ≥ m)`, with `p` binomial `(n, ½)`.

Agreement with certainty requires `n ≥ 2m − 1`. For `n = 2` the weight of `K = +1` stays `½` exactly.

(c) The same holds on average for a process with recorded outcomes whose real operators `V_a` each commute with `U ⊗ 1` and satisfy `Σ V_aᵀV_a = 1`.

(d) If the ancilla is finite-dimensional with a step `U_F`, and `V` commutes with `U ⊗ U_F`, (a) and (b) still hold when no difference of two eigenphases of `U_F` equals `2jc` modulo `2π` for any `1 ≤ j ≤ n−1`.

(e) If the eigenphases of all parts lie within `Δ/2` of `c` and every `2jc`, `1 ≤ j ≤ n−1`, has distance more than `nΔ` from `2πZ`, then (a) to (c) hold.

*Proof.* (a) On `Q = q` the step `U` is multiplication by `e^{iqc}`. If `q' ≠ ±q` are two values of `Q`, then `q − q' = 2j` with `1 ≤ |j| ≤ n−1`, since `|q − q'| = 2n` only for `{q, q'} = {n, −n}`. So `e^{iqc} ≠ e^{iq'c}`. The range of `P_q` is therefore a sum of full eigenspaces of `U`, and `V` commutes with `P_q`. The weight is unchanged because `V` is orthogonal. (b) The projection on a sign class expands into `2^{−(n−1)}` times signed products of the `J_j` over even sets of parts. In a product of real states every non-empty product has expectation zero, since `tr J_jρ_j = 0`. So `|Q| = q` has the binomial weight. If the outputs `1, …, m` agree, then `max(p, n−p) ≥ m`, that is `|Q| ≥ 2m − n`, and by (a) the weight of this is the initial one. If `n ≤ 2m−2`, the value `p = ⌊n/2⌋` has positive weight and `max(p, n−p) = ⌈n/2⌉ ≤ m − 1`. (c) `Σ_a tr P_qV_aρV_aᵀ = tr P_q(Σ V_aᵀV_a)ρ`. (d) A block of `V` from `(q, φ)` to `(q', φ')` vanishes unless `qc + φ ≡ q'c + φ'`. The set of eigenphases of the real map `U_F` is symmetric, so both signs of `j` are covered. (e) On `Q = q` the phases of `U` lie within `nΔ/2` of `qc`, and the intervals for `q' ≠ ±q` are disjoint. ∎

**The hypothesis on `c` is needed.** At `c = π/2` and `n = 3`, `e^{3ic} = e^{−ic}`, and a conserving process aligns all three parts with certainty, where `B(3, 3) = ¼` (P3 of the checker).

**Remark (reflections and phase sources).** The reflection `R` of one part, `RU_jR = U_j^{−1}`, reverses `s_j`. The operator `R` does not commute with `U`, so a reflection is not a conserving process. By (d), for flat parts with `c` as in Proposition 1, a process that changes the weight of some `|Q|` and commutes with `U ⊗ U_F` needs an ancilla with two eigenphases that differ by some `2jc`; for two parts, by `2c`. (Reflections may occur inside a conserving process if they cancel, as in Theorem 6.)

This is not an effect of not knowing the step. Take two planes with `c = π/4`, read `K`, and if it is `−1` let part 1 step for a random number of ticks, uniform on 0 to 7, and then reflect it. This map of states commutes with the free step on states and gives `K = +1` with certainty (P8; found by challenger 1). So Proposition 1 rests on the absence of a phase exchange, and not on ignorance of the step.

**Remark (a meeting of two walkers).** Let two parts have the property that sums `θ + θ'` and differences `±(θ − θ')` of their eigenphases do not meet modulo `2π`, up to a null set of a continuous spectrum. Then `K` is a function of the joint step. If a fixed contact of any strength has complete wave operators, the scattering operator commutes with the joint free step and hence with `K`: walkers that were prepared apart and meet once separate with `K = ±1` still at `½` each. For the second signing of G9 on the line, sums lie in `[π/2, 3π/2]` and differences in `[−π/2, π/2]`, so the condition holds although the band is as wide as the gap. In a computed meeting with a full-strength sign contact on a ring of 121 sites (R2), an aligned pair had weight up to `0.066` on `K = −1` during the contact and `0.0030` after 75 steps. A product pair, each walker spread over two sites, went from `0.5` up to `0.524` and back to `0.5014`. This remark replaces the weak coupling of QU2, Proposition 5(b), by a statement about the state long after the contact. Completeness is assumed here and was not proved.

## What conserving processes can do

**Proposition 2 (the bound is attained).** Let the `E_j` be copies of one flat carrier, identified so that the steps coincide. One conserving process, with an ancilla that starts in a known vector, takes every product of real states to one in which outputs `1, …, m` agree with probability exactly `B(n, m)`, for all `2 ≤ m ≤ n` at once. No reflection is used and no record is read. In particular `2m − 1` independent parts yield `m` aligned parts with certainty, and three yield two.

*Proof.* Let the ancilla have one basis vector `f_σ` for each class `σ = {s, −s}` of sign strings, and let `P_σ` be the projection on the class. Let `X^σ` be commuting permutations of the basis with `X^σf_0 = f_σ`. The map `Σ_σ P_σ ⊗ X^σ` is orthogonal and conserving and writes the class into the ancilla. For each `σ` let `π_σ` be a permutation of the parts that puts a largest agreeing set first. `Σ_σ π_σ ⊗ |f_σ⟩⟨f_σ|` is orthogonal and commutes with `U ⊗ 1`, because the parts have the same step. After both maps, outputs `1, …, m` agree whenever `max(p, n−p) ≥ m`. ∎

Of three parts two always agree. That is the whole mechanism, and the record of which two is carried off by the ancilla. The parts of the other orientation are still there, at the other outputs, as Proposition 1 requires.

## A messenger that makes a part wait

The process above needs an operation that reads `K`. The next one uses only the step itself. A *messenger* is a two-state real system at rest, with states `e_0, e_1` and the coin `H = 2^{−1/2}[[1, 1], [1, −1]]`. When it is with part `j` in state `e_1`, that part waits for one tick; in state `e_0` the part takes its step. All other parts always step.

One *pass* for the pair `(1, 2)`: prepare `He_0`, spend one tick with part 1, one tick with part 2, apply `H`, and keep the state of the messenger as the outcome. A pass for part 1 alone omits the second visit.

**Proposition 3 (one pass).** The two branch operators of a pass for `(1, 2)` are `½(1 ± U_1ᵀU_2ᵀ)U_1²U_2²`. They commute with `J_1`, `J_2` and `K`. Outcome 1 has probability `tr ρ(1 − cos Φ)/2`, where `cos Φ` is the symmetric part of `U_1U_2`. On a common eigenspace this is `(1 − cos(θ + θ'))/2` for `K = +1` and `(1 − cos(θ − θ'))/2` for `K = −1`. For a pass with part 1 alone it is `(1 − cos θ)/2`.

*Proof.* After two ticks the branch `e_0` carries `U_1²U_2²` and the branch `e_1` carries `U_1U_2`. Apply `H`. The square of the second branch operator is `¼(2 − U_1U_2 − U_1ᵀU_2ᵀ)`. ∎

Since `cos(θ ± θ') = cos θ cos θ' ∓ sin θ sin θ'` and `sin θ sin θ' > 0`, the product of the two solo cosines lies strictly between the two possible joint cosines. This gives a rule that uses no knowledge of `θ`, `θ'` or `J`.

**Theorem 4 (the step alone decides the orientation).** Make `r` passes for part 1, `r` for part 2 and `r` for the pair, each with a fresh messenger. Let `ĉ = 1 − 2k/r` when outcome 1 occurred `k` times. Decide `K = +1` if `ĉ_12 < ĉ_1ĉ_2` and `K = −1` otherwise. For any state whose eigenphases satisfy `sin θ sin θ' ≥ s > 0`, the probability that the decision differs from `K` is at most `6 exp(−rs²/18)`.

*Proof.* All branch operators are functions of `U_1` and `U_2`. They commute with each other and with the joint spectral projections of `cos Θ_1`, `cos Θ_2` and `K`. So the joint probability of outcomes and of a final reading of these three quantities is a mixture over their values, and for fixed values the outcomes are independent. If each of the three estimates is within `s/3` of its cosine, then `|ĉ_1ĉ_2 − cos θ cos θ'| < 2s/3`, and `ĉ_12` is within `s/3` of `cos θ cos θ' ∓ s_0`, `s_0 = sin θ sin θ' ≥ s`, so the decision is right. By Hoeffding's inequality an estimate fails with probability at most `2 exp(−2r(s/6)²)`. ∎

**Corollary 5 (aligned parts from independent walks).** Let `n` parts be copies of one carrier with `sin² θ ≥ s` for all its eigenphases. Make the passes for every part and for the pairs `(1, j)`, and route as in Proposition 2 by a permutation controlled by the messengers. The process is conserving, no messenger is read, and outputs `1, …, m` agree with probability at least `B(n, m) − 2(2n−1) exp(−rs²/18)`, from any product of real states. The routing acts jointly on the `n` parts and the `(2n−1)r` messengers, and choosing `r` requires a lower bound `s`. For the second-signing ring of paper G9, `s = ½` for every number of sites, so the number of passes does not grow with the ring.

*Proof.* There are `2n − 1` estimates. If all are within `s/3`, every `K_1j` is decided correctly, and these determine the class. Since `J_j` and `Θ_j` are carried along by the permutation, Proposition 2 applies. For the ring, `θ ∈ [π/4, 3π/4]` (QU2, Proposition 3). ∎

The exact errors are far below the bound. On the second-signing ring with `N = 3` to `40` sites, 75 passes of each kind bring the worst error for one pair to `1.7 × 10⁻⁴` (P6). For three walkers on the ring of three sites, 100 passes of each kind leave a misaligned weight of at most `8.6 × 10⁻⁶` over all products of real states (P7). At these numbers of passes the bound of Theorem 4 exceeds 1 and says nothing; the errors are exact binomial sums.

Nothing here needs a gap above zero that is wide compared with a band, a matched phase, or a condition on `c`. For a carrier with an eigenphase near `0` or `π` the bound asks for a number of passes of order `1/s²`; computed cases with equal phases need about `1/s`.

## Exact carriers

Both carriers below are digraphs with gains `±1` that satisfy the requirement of G9, with one fixed step. A register called the stage advances by one in every step, so different steps act differently. The stage is a clock that starts together with the experiment.

**Theorem 6 (three parts, conserving).** There is a signed digraph with 1280 vertices, 32 arcs out of and into every vertex and all gains `±1`, norm-preserving of degree 32 in the sense of G9 (`AᵀA = 32`), with the following property. Its vertices carry a stage in `Z_10` and seven two-valued registers: three parts with free step `U = 2^{−1/2}[[1, −1], [1, 1]]` (eigenphase `π/4`), and two messengers of two registers each. Start at stage 0 with both messengers in their vertex `(0, 0)` and the three parts in any real state whatever. After ten steps of the one fixed step `V = A/√32` the component with `K_12 = −1` is exactly zero.

*Construction.* Write `S = 2^{−1/2}[[1, 1], [1, −1]]`. `S² = 1`, so two ticks of `S` are a way of waiting for two ticks in which every tick has two arcs, like the free step. `U² = J`, so two free ticks of parts 1 and 2 are `J_1J_2 = −K_12`. Each messenger has a path register `p` and an idle register. In every tick each part takes `U` or `S`, and each messenger applies `S` to one of its two registers, so every tick has `2⁵` arcs per vertex.

| tick | messenger a | messenger b | parts |
|---|---|---|---|
| 1 | coin on path | coin on path | `U` |
| 2, 3 | with part 1 | with part 3 | a part whose messenger has `p = 1` takes `S`, otherwise `U` |
| 4, 5 | with part 2 | with part 1 | as before |
| 6 | coin on path | coin on path | `U` |
| 7 | routing | routing | exchange, then `U` |
| 8, 9, 10 | idle | idle | `U` |

After tick 6, `p_a = 1` on `K_12 = +1` and `p_a = 0` on `K_12 = −1`, and `p_b` does the same for `K_13`. Routing: if `p_a = 1`, nothing; if `(p_a, p_b) = (0, 1)`, exchange parts 2 and 3; if `(0, 0)`, exchange parts 1 and 3. ∎

The proof is the table, and the checker confirms the statement in integer arithmetic (E1, E2). The whole ten-tick map, started at stage 0, commutes with the free step of the three parts (E4), so it is a conserving process, and by Proposition 1 three parts are the least number from which a conserving process can do this. A single waiting tick does not commute with it: `S` is itself a reflection, and only pairs of waiting ticks are harmless. From products of real states, the weight of `K_12 = −1` without the routing is `½`. If the path register of messenger a is copied to a spectator between its two visits, it is `3/8`; for messenger b it is `¼`, and for both `½` (E3). The effect rests on the coherence of the messenger, in agreement with the no-go for classical communication (QU2, Proposition 6).

**Theorem 7 (all parts, with a reflection).** For every `n ≥ 2` there is a signed digraph with `8(n−1)·2^{3n−2}` vertices, norm-preserving of degree `2^{2n−1}`, with the following property. Start at stage 0 with all messengers in their vertex `(0, 0)` and `n` planes of eigenphase `π/4` in any real state. After `8(n−1)` steps of the one fixed step all orientations agree, exactly. For `n = 2` it has 128 vertices and degree 8.

*Construction.* Use one messenger for each part `j ≥ 2`, and the gates of Theorem 6. Ticks 1 to 6 read `K_1j` as before. In tick 7, part `j` takes `S` if `p = 0` and `U` if `p = 1`; tick 8 is free. All other parts take `U` in every tick, and the other messengers are idle. Since `SJ = −JS`, tick 7 reverses `J_j` exactly when `K_1j = −1` and changes no other orientation. The waiting ticks come in pairs and leave all orientations as they were. Then the next part is treated. ∎

The case `n = 2` was found by challenger 2 while testing whether three parts are necessary. The checker confirms `n = 2` and `n = 3` in integers (E5). The map does not commute with the free step, so it is not a conserving process. That is possible because the stage, a clock in step with the parts, makes different steps act differently. If a part carries data when it is reflected, the data are conjugated, as Director G's contact note explains; the planes should therefore be aligned before they are loaded.

**The alignment is made once.** In both theorems the stage returns to its start and meets used messengers. After 20 steps of the carrier of Theorem 6 the outputs can be misaligned again. A longer path of free stages keeps the result for as many steps as the path has; alignment of new parts needs fresh messengers.

## What the result says, and what it does not

**What is obtained.** Premise 5 of QU2 was that the parts have been given one orientation. It can be exchanged for a more concrete one.

- *5′.* Before the experiment the parts have been visited by real two-state messengers, fresh and in a known state, that make a part wait and are carried coherently from part to part. Then either the parts are routed according to the messengers, with spare copies to draw on, or the disagreeing parts are reflected. The visits and the routing or reflection follow a schedule that starts with the experiment.

Routing needs copies with the same step, and `2m − 1` of them for `m` aligned parts with certainty. Reflecting needs, for each part, a real map `R` with `RU_jR = U_j^{−1}`; it is built here only for planes of eigenphase `π/4`. The carriers of Theorems 6 and 7 are matched to that eigenphase: two waiting ticks are a quarter turn.

No recorded outcome is needed, and no weak coupling of tuned strength. Reading `K` by Theorem 4 needs no knowledge of `J` and no condition on the eigenphases beyond a lower bound on `sin θ sin θ'`; it works on the full second-signing ring at every size, where it is approximate with an error that falls exponentially. For planes of eigenphase `π/4` it is exact, as one fixed step of a signed gain digraph of the kind G9 studies. This meets the first remaining obligation of QU2 for planes of eigenphase `π/4`, by a different process from the one QU2 proposed.

**What fails.** The strong claim C5, that premise 5 goes away with nothing in its place, is false. Under premises 1 to 4 alone, parts prepared independently keep `K = ±1` at `½` each (QU2, Proposition 5(a)). The messengers, their known initial state, the waiting contact, the routing or reflection, and the stage that schedules them are inputs. They are designed and not derived from the program.

**What Proposition 1 adds.** Take flat parts at generic `c`, or parts in a band as in Proposition 1(e), prepared independently. Under every conserving process a shared direction can be sorted out, but the balance of orientations stays as it was: the probability that all `n` parts agree remains `2^{1−n}`, and the two camps differ in size by about `√n`. If such parts are to be given one direction by a process that commutes with the joint step of parts and a finite ancilla, the ancilla must have eigenphases that differ by some `2jc`. The matched carrier of QU2 is of this kind. A schedule, as in Theorem 7, is another way out, because the process then does not commute with the free step. So the question that remains is what plays this part in a program without a designed schedule. For carriers with a wide band, such as the second-signing ring of four sites (challenger 3), or at special values such as `c = π/2` with three parts, the proposition does not apply, and conserving processes can do more.

**Still open or assumed.**

1. Premises 1 to 4 of QU2, unchanged: the carrier, records that do not resolve the step independently for each part, fixed couplings in the experiment, and linear intermediate records.
2. For a walker spread over a ring, the waiting contact must act wherever the walker is. It is local only for parts at rest, such as the planes of Theorems 6 and 7, which can serve as the references of McKague, Mosca and Gisin.
3. The routing tick acts on three parts and two messengers at once.
4. The carriers of Theorems 6 and 7 were found by design. Nothing selects them.
5. The other inputs of the program: the second-order rule, end vertices as records, the signed gains.

**Relation to earlier work.** A shared `J` is known to be what real quantum theory needs in order to compose like the complex theory; a recent analysis calls it "an additional composition postulate" (Bang, Cho and Baek). That handedness cannot be communicated by classical information but can by physical carriers is due to Collins et al. ("quantum gloves"). Director G's contact already reads `−J_AJ_B` with a control for planes at rest, taking the controlled quarter turn as given, and corrects by a reflection. Proposition 3 is ordinary phase estimation. New here, as far as the limited search shows, are the conservation law with its sharp bound, the decision by the step alone through the midpoint rule, the sorting without reflection, and the two explicit carriers. No priority is claimed.

Gates P4 and P6 stay OPEN. A quantum unification is not obtained.

## References

- Paper G9 of the program, Theorem 4.3, Proposition 5.1, Section 6; QU2 at commit `936b8af` (PR 331); QU1 at commit `08a6c17` (PR 330).
- Director G, [contact note](../../../Director_G/Phase_contact_and_shared_walks.md) and [network note](../../../Director_G/Network_phase_and_probability_records.md).
- D. Collins, L. Diósi, N. Gisin, S. Massar and S. Popescu, "Quantum gloves", Phys. Rev. A 72, 022304 (2005), [arXiv:quant-ph/0409221](https://arxiv.org/abs/quant-ph/0409221).
- M. McKague, M. Mosca and N. Gisin, Phys. Rev. Lett. 102, 020505 (2009), [doi](https://doi.org/10.1103/PhysRevLett.102.020505).
- J. Bang, K. Cho and K. Baek, [arXiv:2607.05865](https://arxiv.org/abs/2607.05865).
- H. Buhrman, N. Linden, L. Mančinska, A. Montanaro and M. Ozols, "Quantum majority vote", [arXiv:2211.11729](https://arxiv.org/abs/2211.11729).
