---
title: "QU4. Aligning independent real walks without a schedule, and what it costs"
status: working finding, not issued; under review (see REVIEW.md)
date: 2026-12-24
gates: P4 (phase and complex structure), P6 (composition)
open problems: OP-11, OP-18, OP-20, OP-22
---

# QU4. Aligning independent real walks without a schedule, and what it costs

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada.
Assistance: Claude (Anthropic), a thread session of the Scarlett Research project, 24 December 2026.

## Question

Real systems compose as in complex quantum theory when their steps rotate in one shared direction (QU2, Theorem 4). QU3 gave exact walks that bring independently prepared systems to a shared direction. Those walks contain a *stage*: a register that all systems share, that starts together with the experiment and that makes different steps act differently. QU3 left open what takes the place of the stage in a walk without a designed schedule.

The answer here has two parts. The motion of a messenger can replace the shared stage, exactly and for every launch time. And there is a price: a reversible process that aligns `n` systems for every preparation must, when their states are maximally mixed, raise the entropy of something else by at least `n − 1` bits. The messengers here do so with one known bit each.

## Setting

Notation is that of QU3. Part `j` has a real step `U_j` that defines a quarter turn `J_j`; `K_ij = −J_iJ_j` is the relative orientation. A *plane at rest* is `R²` with

`U = 2^{−1/2}[[1, −1], [1, 1]] = e^{Jπ/4}`, so `U² = J`, and `S = 2^{−1/2}[[1, 1], [1, −1]]` satisfies `S² = 1` and `SUS = U^{−1}`.

Parts prepared as a product of real states have `K_ij = ±1` with probability `½` each.

A *messenger* has a site `y ∈ Z` on its own track, a path register `p` and an idle register `q`, both two-valued. In every tick it moves from `y` to `y + 1`. All parts and messengers advance in the same tick, as in every walk of the program; what is given up is the common starting time.

## A carrier without a stage

Let `n` planes at rest be given, and one messenger for each `j = 2, …, n`. In every tick a part takes `U`, except at the following contacts, which depend only on where messenger `j` is.

| site of messenger `j` | what happens in that tick |
|---|---|
| 0 | `S` on `p` |
| 1 (next to part 1) | if `p = 1`, part 1 steps backwards: `U^{−1}` in place of `U` |
| 2 (next to part `j`) | if `p = 1`, part `j` steps backwards |
| 3 | `S` on `p` |
| 4 (next to part `j`) | if `p = 0`, part `j` takes `S` in place of `U` |
| any other | nothing |

At every site except 0 and 3 the messenger applies `S` to its idle register. If `k` messengers with `p = 1` are at site 1 together, part 1 takes `U^{1−2k}`.

**Theorem 1.** This is one fixed step on a digraph whose vertices are the configurations of parts and messengers. All gains are `±1`, every vertex has `d = 2^{2n−1}` arcs out and in, and `AᵀA = d`, which is the norm condition of paper G9. (G9 treats finite digraphs. This one is infinite, because the tracks are, and from any vertex a finite number of steps reaches finitely many vertices.) Let the parts be in any real state, and let each messenger start in `p = 0` at any site `y ≤ 0`, or in any superposition or mixture of such sites within a bounded range, with `q` arbitrary. When all messengers have passed site 4, `K_1j = +1` for every `j`, exactly, and this remains so at all later times.

*Proof.* `U^{−1}` is `2^{−1/2}[[1, 1], [−1, 1]]`, `U^{1−2k} = U(−J)^k`, and these and `S` have entries `±2^{−1/2}`. For given sites and path registers the step is a tensor product of such matrices, `n` for the parts and one for each messenger, followed by the shift of the sites. At sites 0 and 3 the register `p` is tossed and no contact depends on it. This gives the first claim. For the second, fix the launch sites; the general case follows by linearity, because messengers do not change each other's sites. A backward step differs from a free one by the factor `U^{−2} = −J`, which commutes with all free steps. So after sites 1 and 2 the branch `p = 1` differs from the branch `p = 0` by the factor `J_1J_j = −K_1j`, whatever happened in between. The toss at site 3 leaves the factor `(1 − K_1j)/2` in the branch `p = 0` and `(1 + K_1j)/2` in the branch `p = 1`. At site 4, `S` anticommutes with `J_j` and turns the first into `K_1j = +1`. The other messengers act on part 1 only by functions of `J_1` and on other parts, which commute with all of this, and part 1 is never reversed. The free step commutes with `K_1j`. ∎

There is no common starting time: each messenger may be launched before or after the others, and they may be next to part 1 at the same time. The order of its own contacts is laid out along its track, and each contact lasts one tick. In contrast to the carriers of QU3 the result does not go away after some steps, because used messengers leave. If a track were closed to a ring, the returning messenger would undo the alignment.

For `n = 2` the degree is 8 and one messenger does the work: a toss, a contact with each part, a toss, and a second contact with the second part.

## Where the phase comes from

By QU3, Proposition 1, reversing one of two parts with eigenphase `c` needs a source of phase `2c`. Let `V_0` be the free step: parts, sites and idle registers without contacts. For a state in which all messengers are launched at `y ≤ 0`, independently of the parts, put `Wψ = V_0^{−t}V^tψ` for `t` large enough that the messenger has passed; this does not depend on `t`.

**Proposition 2.** `WV_0 = V_0W` on states launched at `y ≤ −1`. In the branch `p = 1` the quasi-momentum distribution of the messenger is the initial one. In the branch `p = 0`, where part `j` was reversed from orientation `s`, the messenger's quasi-momentum has been displaced by `2c = π/2`, in a direction given by `s`.

*Proof.* Upstream `V_0ψ = Vψ`, so `WV_0ψ = V_0^{−t}V^{t+1}ψ = V_0Wψ`. A messenger launched at `y` is at site 4 after `4 − y` ticks. The reversal contributes `U_j^{−(5−y)}SU_j^{4−y} = SU_j^{9−2y}`, and all other contacts are functions of the `J_i` that do not depend on `y`. On orientation `s` this is a factor `e^{−2isc y}` in the amplitude at launch site `y`, up to a constant. ∎

So the source of phase is the motion of the messenger: what the part gains in rotation the messenger loses in quasi-momentum. For the alignment it does not matter how the launch is spread over sites. It does matter for what the messenger carries away: a wide packet also records in its momentum which way the part was turned. This is the mechanism of Åberg's ladder ("Catalytic coherence"), with the track as the ladder. A messenger that cannot take up the phase cannot do it:

**Proposition 3.** Let `n` flat parts have eigenphase `c`, with `jc/π` no integer for `1 ≤ j ≤ n−1`. Let an ancilla of any dimension have an orthogonal step `U_F` whose spectrum contains no two values with ratio `e^{2ijc}`, `1 ≤ j ≤ n−1`. Then an orthogonal map that commutes with `U ⊗ U_F` leaves the weight of every value of `|Q|` unchanged, `Q` being the sum of the orientations.

*Proof.* On the complexification let `A` be the block from `Q = q` to `Q = q'`, `q' ≠ ±q`. It satisfies `A(e^{iqc}U_F) = (e^{iq'c}U_F)A` (parts suppressed). The two unitary operators have disjoint closed spectra, because `q − q' = 2j'` with `1 ≤ |j'| ≤ n−1` and the spectrum of a real map is symmetric. An operator that intertwines two normal operators with disjoint spectra is zero. So the map commutes with the projection on each `|Q|`. ∎

This completes QU3, Proposition 1(d), for ancillas of infinite dimension. A shift has the whole circle as spectrum and escapes it. For the planes at rest, `c = π/4`, the hypothesis on `c` holds up to `n = 4` only; for five planes a conserving map can change the balance (challenger).

## What it costs

**Theorem 4 (one bit per part).** Let `m ≥ 2`. Let an orthogonal map act on `n` finite-dimensional parts and a remainder `F` that starts in a state `φ` of finite entropy, independent of the parts. Suppose that `m` designated outputs agree with certainty for every product of real states of the parts. Then for maximally mixed parts the entropy of `F` rises by at least `m − 1` bits. If for maximally mixed parts the outputs disagree with probability `ε`, it rises by at least

`(1 − ε)(m − 1) − h(ε) − ε log₂(1 − 2^{1−m})`,

`h` the binary entropy; for two outputs this is `1 − h(ε)`.

*Proof.* Let `D` be the dimension of all parts together. The maximally mixed state is a product of real states. The projection `P` on agreement of the `m` outputs has trace `D·2^{1−m}`, since every non-empty product of the `J_i` is traceless. An output state `ρ'` of the parts with `tr ρ'P = 1 − ε` has entropy at most `h(ε) + (1−ε) log₂(D·2^{1−m}) + ε log₂(D(1 − 2^{1−m}))`. The total entropy is `log₂ D + S(φ)` before and after. By subadditivity `S(F') ≥ log₂ D + S(φ) − S(ρ')`. ∎

If `F` has finite dimension, its entropy can rise by `m − 1` bits only if `S(φ) ≤ log₂ dim F − (m − 1)`: at least `m − 1` bits about `F` are known beforehand. The theorem concerns processes that work for every preparation. Parts in one known pure state can be brought to agreement by a fixed orthogonal map without any remainder.

The carrier of Theorem 1 meets the bound: with messengers launched from one vertex each and maximally mixed parts, the entropy of the messengers afterwards is `n − 1` bits exactly (P3). Each messenger carries off the bit that says whether its part had to be reversed.

**Corollary 5 (no alignment by maximal ignorance).** If `F` is finite-dimensional and maximally mixed, then for maximally mixed parts the probability that `m` outputs agree is `2^{1−m}` for every orthogonal map. In the carrier of Theorem 1 with `n = 2`, a messenger whose path register is maximally mixed leaves `K = ±1` at `½` each for every product of real states, and one that starts in `p = 1` makes the parts *opposite* with certainty.

*Proof.* The total state is proportional to the identity and stays so. For the carrier, starting in `p = 1` exchanges the two branches: the parts with `K = +1` are reversed and those with `K = −1` are not. A path register that is mixed with equal weights gives the mean of the two cases, which is `½`. ∎

A messenger that has aligned maximally mixed parts is in this condition, so it cannot be used again without being reset.

## The parts can be walkers of the program

The planes above are not a separate invention. Let `U` now be the step of the second-signing ring or line of paper G9, Section 6, and let `S` act on the coin at every site.

**Proposition 6 (one toss reverses the walk).** `SUS = U^{−1}`. So a single coin toss at every site, at any time, reverses the orientation of the walker, `SJS = −J`. For the first signing this fails.

*Proof.* In momentum space `U(k) = D S σ`, with `D = diag(e^{−ik}, e^{ik})` and `σ = diag(1, −1)`. With `X = SσS`, the exchange of the two coin values, `SUS = SDX = SXD^{−1} = σSD^{−1} = U(k)^{−1}`, where `DX = XD^{−1}` and `SX = σS`. ∎

**Proposition 7 (slow walkers).** (a) On the states of zero momentum, spread evenly over the ring, `U` is the step of a plane at rest. (b) Let two walkers on such rings, or on the line, be in any joint real state with momenta `|k| ≤ κ ≤ π/2`. Let one messenger pass them as in Theorem 1, with `U`, `U^{−1}` and `S` those of the walk. Then the weight of `K = −1` afterwards is at most `κ⁴`, for every launch time. (This says something for `κ < 1`.)

*Proof.* (a) `U(0) = Sσ`, which is the matrix of the plane. (b) The eigenphase is `θ(k) = arccos(cos k/√2)`, with derivative `sin k/√(1 + sin² k)`, so `0 ≤ θ(k) − π/4 ≤ k²/2`. The two backward contacts multiply the branch `p = 1` by `U_1^{−2}U_2^{−2}`. For `K = +1` its phase is `±2(θ + θ') = ±(π + δ)` with `0 ≤ δ ≤ 2κ²`, and the pair is wrongly reversed with probability `sin²(δ/2) ≤ κ⁴`. For `K = −1` the phase is `±2(θ − θ')`, at most `κ²`, and the pair is wrongly kept with probability at most `κ⁴/4`. All contact operators act within fixed momenta and commute with `K` until site 4, where the reversal is exact by Proposition 6. ∎

The single passage does not serve walkers with momenta over the whole band. For random states the computed weight is between `0.498` and `0.503` (P2), and a pair with momenta `0` and `π`, whose eigenphases are `π/4` and `3π/4`, is left exactly opposite (challenger). Reading the orientation of such walkers needs contacts in which a part loses one step rather than two (QU3, Theorem 4), and a carrier of one degree with gains `±1` for that has not been built.

## What the result says, and what it does not

**What is obtained.** Premise 5′ of QU3 asked for messengers, a waiting contact, routing or reflection, and a schedule shared by all parts. The common start can go. What remains is this.

- *5″.* Every further part has been passed once by its own messenger. The messenger was independent of the parts, moved one site per tick, brought its path register in the known state `p = 0`, kept it uncopied and did not come back. Along its track it met part 1, then the part, with a toss of `p` before and after, and then the part again. In each of the first two meetings the part that is met steps backwards for one tick if `p = 1`; in the last, the part is reversed if `p = 0`. Parts and contacts are matched: one backward step on each of two parts changes the phase by a half turn if they are aligned and not at all if they are opposite. This holds when both eigenphases are `π/4`, or both `3π/4`.

When the messengers were launched does not matter. For planes at rest the result is exact, and all steps are those of a signed gain digraph with one fixed step. For two walkers of the second-signing ring the same is true at zero momentum, and for slow ones the error is at most `κ⁴`. With more than two walkers it is at most `κ⁴` for each pair that contains part 1 and `2κ⁴` for the others, and the messengers must in addition not meet at part 1, because `U^{−3}` is then not a step of the same kind.

**What fails.** The strong claim D5, that moving messengers align the parts with no further input, is false: with an unknown path register the carrier leaves `K` at `½` (Corollary 5). More generally a process that works for all preparations raises the entropy of the remainder by `n − 1` bits when the parts are maximally mixed, and if the remainder is finite-dimensional, at least that many bits about it must be known beforehand. In that respect it is like any other order made out of disorder. Which of the two directions is shared is not selected and has no meaning; that it is shared has a price.

**Still open or assumed.**

1. Premises 1 to 4 of QU2: the carrier, records that do not resolve the step, fixed couplings during the experiment, linear intermediate records.
2. The known bit, and the coherence of the messenger between its contacts. If the path register is copied on the way from part 1 to part 2, `K` stays at `½` (E3).
3. The track: coins and contacts sit at given sites. They depend on where the messenger is and not on time, but they are designed, and nothing in the program selects them.
4. For a walker on a ring the contact acts on the whole ring at once. It is a local contact only if the ring is small enough to count as one place.
5. Eigenphases other than `π/4` and `3π/4`, pairs of planes with different eigenphases, and walkers over the whole band.
6. The other inputs of the program: the second-order rule, end vertices as records, the signed gains.

**Relation to earlier work.** The use of a ladder as a source of phase is Åberg's; whether it is truly used up or not is disputed in the literature and does not matter here, as each messenger is used once. That walks of several particles compute without time-dependent control is due to Childs, Gosset and Webb. Yuasa et al. bring two fixed qubits to a singlet by flying ancillas. Theorem 4 is the usual argument for the cost of erasure, applied to the relative orientation. No source was found that states it for a shared complex structure; the search was short and no priority is claimed.

Gates P4 and P6 stay OPEN. A quantum unification is not obtained.

## References

- Paper G9 of the program, Sections 3 to 6; [QU3](../QU3_shared_orientation/NOTE.md); QU2 at commit `936b8af` (PR 331).
- Director G, [contact note](../../../Director_G/Phase_contact_and_shared_walks.md).
- J. Åberg, "Catalytic coherence", Phys. Rev. Lett. 113, 150402 (2014), [arXiv:1304.1060](https://arxiv.org/abs/1304.1060); comment, [arXiv:1603.00003](https://arxiv.org/abs/1603.00003); "Is coherence catalytic?", [arXiv:1804.05154](https://arxiv.org/abs/1804.05154).
- A. M. Childs, D. Gosset and Z. Webb, Science 339, 791 (2013), [arXiv:1205.3782](https://arxiv.org/abs/1205.3782).
- K. Yuasa, D. Burgarth, V. Giovannetti and H. Nakazato, [arXiv:0909.3401](https://arxiv.org/abs/0909.3401).
