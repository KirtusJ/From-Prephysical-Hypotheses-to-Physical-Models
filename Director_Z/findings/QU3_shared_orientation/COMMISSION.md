# QU3 commission and predicates (ACR gates G1 to G3), fixed before any run

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada, commissioned this review on 24 December 2026: "Proceed as you would with a fresh acr, any target and motion of your choosing. Absolutely no need to rush - precision focused calculations." Assistance and direction of the Review: Claude (Anthropic), a thread session of the Scarlett Research project. Profile: FULL. ACR Core 1.0, acr-protocol `532032d`. Calibration Record for the participants: NONE.

## G1 Grounding

**Target.** Premise 5 of QU2 (PR 331, commit `936b8af`, unmerged): parts of a composite system share one orientation, `K_ij = −J_iJ_j = +1`. QU2 obtains it by a protocol that needs a phase-matched third carrier, a contact of definite strength, a recorded outcome and a reflection. Its first remaining obligation is a carrier of the program that does this.

**Questions.** What can a process do to the orientations if it does not know the step? Can parts that were prepared independently come to share an orientation without a recorded outcome and a reflection? Is there a signed gain digraph, norm-preserving in the sense of paper G9, that does it?

**What exists already, and is not redone.**

- Director G, `Phase_contact_and_shared_walks.md`: on planes at rest, a control reads `−J_AJ_B` coherently, and a reflection corrects the negative outcome. There the conditional quarter turn is an assumed capability, and correcting a loaded system conjugates its data. A deterministic circuit attaches a *blank* child in a known state.
- QU2, Propositions 5 to 8: local means with classical communication cannot orient; a weak matched contact with reflection can.

**External sources opened on 24 December 2026.**

- Bang, Cho and Baek, [arXiv:2607.05865](https://arxiv.org/abs/2607.05865) (read in part, through a summarizing tool): the shared `J` of quotient-space real quantum mechanics is "an additional composition postulate".
- Collins, Diósi, Gisin, Massar and Popescu, "Quantum gloves", [arXiv:quant-ph/0409221](https://arxiv.org/abs/quant-ph/0409221) (abstract): classical information cannot communicate handedness; physical carriers can. This is the closest earlier idea to comparing `J_1` with `J_2`.
- Buhrman, Linden, Mančinska, Montanaro and Ozols, "Quantum majority vote", [arXiv:2211.11729](https://arxiv.org/abs/2211.11729) (abstract): majority in an unknown basis. Here the two alternatives are the sectors of a known commuting family, which is easier.
- Gour and Spekkens, [arXiv:0711.0043](https://arxiv.org/abs/0711.0043) (located, not readable here).

## G2 Claims as commissioned

Notation of QU2. All data are real. `n` parts; part `j` has a step `U_j = e^{J_jΘ_j}` without eigenvalues `±1`. *Flat* means `Θ_j = c` for all parts. `Q = Σ s_j`, where `s_j i` is the eigenvalue of `J_j` on the complexification.

- **C1 (conservation and bound).** Let the parts be flat with `jc/π` not an integer for `1 ≤ j ≤ n−1`. Any real orthogonal map of the parts and an ancilla at rest that commutes with the joint free step preserves the weight of each value of `|Q|`. So from independent real preparations, `m` designated outputs are aligned with probability at most `P(max(p, n−p) ≥ m)`, `p` binomial `(n, 1/2)`. Certainty requires `n ≥ 2m−1`. For two parts alone the weight of `K = +1` stays `1/2`.
- **C2 (the bound is attained).** A process of the same class attains it, without a reflection and without reading a record. In particular two aligned parts are obtained with certainty from three independent ones.
- **C3 (the walk's own step is enough).** A real two-state messenger in whose presence a part waits for one tick, sent once past part 1 and once past part 2, and repeated, determines `K` with an error that falls exponentially in the number of passes, for any steps without eigenvalues `±1`, with no knowledge of `J` and no matched phase. For the second-signing ring the rate does not depend on the size.
- **C4 (program carrier).** There is a finite signed gain digraph, norm-preserving of one degree, with one fixed step, that takes any real state of three planes of eigenphase `π/4` to one in which parts 1 and 2 are aligned, exactly.
- **C5 (strong form).** Premise 5 of QU2 is therefore removed with nothing in its place, and complex quantum theory for composites follows from premises 1 to 4.

C5 is stated so that it can fail, and is expected to: the messenger and its contact are inputs.

## G3 Challenge map

| Objection | Discriminating check |
|---|---|
| Contradicts QU2 Proposition 6 (local means fail) | The messenger must be carried coherently between parts; with its record copied between visits the effect must vanish (control) |
| Contradicts conservation in C1 | Check each gate against `|Q|` |
| The bound is an artefact of a generic `c` | At `c = π/2`, `n = 3` the hypothesis fails; exhibit a process that beats the bound |
| Routing is not injective | Exact orthogonality of the whole step |
| Hidden knowledge of `J` in the meter | Meter built from the step and waiting only |
| Superpositions of eigenphases spoil the meter | Random states over the full spectrum |
| Known already | Compare with Director G's contact and quantum gloves; claim no priority |

## Predicates of `qu3_check.py`

Seed 20261224. Tolerance `1e-9` for double precision at these sizes, about `1e6` rounding errors; E-predicates use integers and have no tolerance.

- **P1.** `c = 1`, `n = 2, 3, 4, 5`, ancilla dimension 2: for 40 random orthogonal maps commuting with the free step (each checked to commute, and to move the state by more than 0.1) and random products of real states, the weight of every `|Q|` is unchanged to `1e-9` and equals the binomial value.
- **P2.** In the runs of P1 the probability that parts `1..m` agree never exceeds the bound, for all `m ≤ n`; the sorting map attains it to `1e-9` for all `2 ≤ m ≤ n ≤ 5` and commutes with the free step.
- **P3 (control, must beat the bound).** At `c = π/2`, `n = 3`, a real orthogonal map that commutes with the free step aligns all three parts with probability 1 from every product state; the bound of C1 would be `1/4`.
- **P4.** One pass of the messenger, simulated with real matrices for random steps of dimension 2, 4 and 6, reads "1" with probability `tr ρ (1 − cos Φ)/2`, `Φ` the phase of the joint step, and its two branch operators commute with `K`, to `1e-9`.
- **P5.** For 200 random pairs of eigenphases and `r ∈ {50, 200, 800}`, the exact error of the rule "`K = +1` if `ĉ_12 < ĉ_1ĉ_2`" (binomial sums) is at most `6 exp(−r s²/18)`, `s = sin θ sin θ'`. Report how many bounds are below 1.
- **P6.** On the second-signing ring, `N = 3` to `40`, `s ≥ 1/2` for all pairs of eigenphases, and the worst exact error over pairs falls below `1e-3` at an `r` that does not grow with `N` for `N ≥ 8`.
- **E1.** Every gate of the carrier of C4 is an integer matrix with entries `0, ±1`, the same number `d` of nonzero entries in each row and column, and `AᵀA = d`.
- **E2.** With the messengers in their start vertex, the output component with `K_12 = −1` is the zero matrix, exactly.
- **E3 (controls).** Without the routing gate, and with one messenger's record copied to a spectator between its two visits, E2 must fail; in the second case the weight of `K_12 = −1` from products must be `1/2`.
- **R1 (report only).** Two walkers on the second-signing ring with a sign contact of full strength: the weight of `K = −1` before, during and after one meeting.

A failed predicate is kept, with its run.

## Correction to E3, fixed before run 1 (24 December 2026)

The second control of E3 was worked out by hand while writing the program, and the number `1/2` is wrong for one messenger: the other messenger still routes correctly in some branches, and the weight of `K_12 = −1` from products is `3/8`. It is `1/2` when the records of both messengers are copied. E3 tests both numbers.

## Addendum after run 1, fixed before run 2 (24 December 2026)

Run 1 passed P1 to P6 and E1 to E3. While the proofs were written, two statements of the note turned out to have no check of their own.

- **E4.** The whole ten-tick map of the carrier commutes exactly with the free step of the three parts (messengers untouched), and each single waiting tick does not.
- **P7.** Three walkers on the second-signing ring with three sites, random products of real states, decisions from `r` passes for each of parts 1, 2, 3 and pairs 12, 13, then routing: the exact probability that outputs 1 and 2 are misaligned is at most `10 exp(−r/72)` for `r = 400` and `800`, and below `1e-3` at `r = 100`.

## Second addendum, after the first adversarial round, fixed before run 3 (24 December 2026)

The two challengers and the micro-review refuted wording of the note and found a shorter construction. The commissioned claims are left as they stand. New statement, from challenger 2:

- **C6.** A signed gain digraph with 128 vertices, norm-preserving of degree 8, with one fixed step, takes any real state of *two* planes of eigenphase `π/4` to one with `K_12 = +1`, exactly. It contains a controlled reflection and is outside the class of C1.

New or repaired predicates:

- **E3, extended.** Copying the path register of messenger b alone gives `1/4`.
- **E4, extended.** All four waiting ticks are tested.
- **E5.** The carrier of C6: entries `0, ±1`, eight nonzero entries in each row and column, `AᵀA = 8`, misaligned component exactly zero, and the whole map does *not* commute with the free step. A star of `n − 1` messengers built from the same gates aligns `n = 3` parts, exactly.
- **P4, extended.** The solo pass reads "1" with probability `tr ρ(1 − cos Θ_1)/2`.
- **P7, repaired.** The misaligned weight is maximized over all products of real states (eigenphase by eigenphase, signs independent and uniform) and computed without cancellation. Same thresholds.
- **P8.** For two planes at `c = π/4`: read `K`; if `−1`, let part 1 wait a uniformly random number of 0 to 7 ticks and reflect it. This map of states commutes with `ρ → UρUᵀ` to `1e-9` and gives `K = +1` with probability 1. (It shows that insensitivity to the time of application is weaker than the hypothesis of C1.)
- **R2 (report only).** The meeting of R1 on a ring of 121 sites, for an aligned start and for a product start in which each walker is spread over two sites, up to 75 steps.
