# QU4 commission and predicates (ACR gates G1 to G3), fixed before any run

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada, commissioned this review on 24 December 2026 in the thread that produced QU3: "Proceed as you would", after the report that named a walk without the built-in schedule as the next step. Assistance and direction of the Review: Claude (Anthropic), a thread session of the Scarlett Research project. Profile: FULL. ACR Core 1.0, acr-protocol `532032d`. Calibration Record for the participants: NONE.

## G1 Grounding

**Target.** The first remaining obligation of QU3 (same branch, PR 332): the carriers that align independent parts contain a *stage*, a clock that starts with the experiment and is shared by all parts. What supplies the phase, and what must be put in, if there is no such schedule?

**What exists already, and is not redone.** QU3 Proposition 1 (a finite ancilla at rest cannot change the balance of orientations of flat parts at generic `c`), Theorem 7 (carrier with a stage), and the counterexample of its challenger 1 (an ancilla with a shift as its step can). Director G, `Phase_contact_and_shared_walks.md` (contact by a control, travel times of tokens, correction by reflection).

**External sources opened on 24 December 2026.**

- Åberg, "Catalytic coherence", [arXiv:1304.1060](https://arxiv.org/abs/1304.1060) (read in part, through a summarizing tool): on a doubly infinite ladder, operations that shift the ladder implement non-conserving operations on a system, and the ladder can be used again whatever its state. A freely moving messenger is such a ladder. The catalytic reading is disputed ([arXiv:1603.00003](https://arxiv.org/abs/1603.00003), [arXiv:1804.05154](https://arxiv.org/abs/1804.05154)).
- Childs, Gosset and Webb, [arXiv:1205.3782](https://arxiv.org/abs/1205.3782) (abstract): multi-particle walks compute without time-dependent control.
- Yuasa, Burgarth, Giovannetti and Nakazato, [arXiv:0909.3401](https://arxiv.org/abs/0909.3401) (abstract): flying ancillas scattered off two fixed qubits drive them to a singlet.
- No source was found on the entropy cost of a shared orientation. The search was short.

## G2 Claims as commissioned

Notation of QU3. A *plane at rest* has step `U = e^{Jπ/4} = 2^{−1/2}[[1, −1], [1, 1]]`; `S = 2^{−1/2}[[1, 1], [1, −1]]`.

- **D1 (carrier without a stage).** For every `n ≥ 2` there is one fixed step, norm-preserving of degree `2^{2n−1}` with gains `±1`, on the configurations of `n` planes at rest and `n − 1` messengers. Each messenger moves one site per tick along its own track and acts only on a part it is next to. From any real state of the parts, and messengers launched at any upstream sites in a known register state, all orientations agree exactly once every messenger has passed, and they agree at every later time. No launch time enters, and messengers may meet at part 1.
- **D2 (where the phase comes from).** The passage commutes with the free step of parts and messengers together. Where the orientation of a part was reversed, the quasi-momentum of its messenger has changed by `±2c`; otherwise it is unchanged. Conversely, an ancilla whose step has no two spectral values that differ by a phase `2jc`, `1 ≤ j ≤ n−1`, cannot change the balance of flat parts, whether its dimension is finite or not.
- **D3 (cost).** Any orthogonal process on `n` parts and a remainder in a state independent of them, that makes `m` designated outputs agree with certainty for all products of real states, raises the entropy of the remainder by at least `m − 1` bits when the parts are maximally mixed. The carrier of D1 meets this with equality.
- **D4 (the parts are walkers of the program).** On the second-signing ring or line, one toss of the coin `S` at every site reverses the step: `S U S = U^{−1}`. The walker of zero momentum is exactly a plane at rest. For two walkers with momenta `|k| ≤ κ` the carrier of D1 leaves a misaligned weight of at most `κ⁴`.
- **D5 (strong form).** Nothing beyond the parts and moving messengers is needed: messengers in no particular state align the parts too.

D5 is stated so that it can fail, and D3 suggests that it does.

## G3 Challenge map

| Objection | Discriminating check |
|---|---|
| The schedule is hidden in the launch times | All launch delays, equal and unequal, over a full period of the planes |
| Two messengers at part 1 disturb each other | Simultaneous launches, exact |
| The step is not one of degree `d` with gains `±1` when contacts coincide | Integer check of every contact configuration |
| D2 is an accident of localized launches | Extended packets; compare the whole momentum distribution |
| The bound of D3 is not tight, or fails when alignment is imperfect | Equality for the carrier; the form with error `ε` on random processes |
| "Plane at rest" is an invention | Zero-momentum walkers of the ring; error for slow ones |
| D4's coin identity holds for any signing | The first signing as control |

## Predicates of `qu4_check.py`

Seed 20261225. E-predicates and P1 use integers. Tolerance `1e-9` elsewhere, as in QU3.

- **E1.** For `n = 2, 3` and every combination of messenger sites (coin 0, contacts 1, 2, coin 3, contact 4, free), the gate has entries `0, ±1`, `d = 2^{2n−1}` nonzero entries per row and column, and `AᵀA = d`.
- **E2.** `n = 2`: for launch delays 0 to 7 and for 10 further ticks after passage the misaligned component is the zero matrix. `n = 3`: the same for all 64 pairs of delays.
- **E3 (controls).** For products of real states and `n = 2`: path register started in 1 gives misaligned weight 1; started in 0 or 1 with equal weight, `1/2`; copied to a spectator between the two contacts, `1/2`; without the last contact, `1/2`.
- **P1.** On the second-signing ring, `N = 3` to `12`, `S A S = 2Aᵀ` for the integer matrix `A = √2 U` and the coin `S` at every site, unnormalized. Control: it fails for the first signing.
- **P2.** Two walkers of zero momentum on rings with `N = 3` to `8`: misaligned weight below `1e-9`. On `N = 64`, random real states with `|k| ≤ κ = 2πm/64`, `m = 1, …, 6`: at most `κ⁴`. Report the weight for random states of all momenta.
- **P3.** Maximally mixed parts, messengers in a vertex: the entropy of the messengers after passage is `n − 1` bits, `n = 2, 3`. For 200 random orthogonal maps of two planes and a remainder of dimension 4 in a pure state, `ΔS ≥ (1 − ε) − h(ε)`, where `ε` is the misaligned weight.
- **P4.** A messenger packet over 64 launch sites (periodic momentum grid): given path register 1 its momentum distribution after passage equals the initial one; given 0 it is the mean of the initial one shifted by `+π/2` and `−π/2`.
- **P5.** Two planes with `c = 1`: 40 random orthogonal maps that commute with `U ⊗ U_F`, `U_F` of dimension 6 with eigenphases in `(−0.95, 0.95)`: the weight of `K` is unchanged. Control: `U_F` with eigenphases `0` (twice) and `±2`: some commuting map aligns every product state.

A failed predicate is kept, with its run.

## Addendum after the adversarial round, fixed before run 3 (24 December 2026)

Run 1 failed P3 through an error in the program (the map meant to align was not orthogonal); the predicate was not changed. Run 2 passed. Two departures from the text above were found by the micro-review and are recorded here.

- **P3 as commissioned is vacuous** in its second half: for random orthogonal maps the right-hand side is negative in all 200 cases. Runs 1 and 2 already contained 200 further maps close to an aligning one, which this file did not say. Both families are kept and counted separately. New: for two outputs the sharper form `ΔS ≥ 1 − h(ε)` (micro-review) must hold for all 400 maps.
- **E3** uses floating point with tolerance `1e-9`, not integers.
- **P4, extended.** For part 2 prepared in orientation `s = ±1` (a complex vector, used only as a probe), the momentum distribution of the messenger given path register 0 is the initial one displaced by `−sπ/2`.
