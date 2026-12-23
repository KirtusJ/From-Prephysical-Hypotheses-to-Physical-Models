# QU2 commission and predicates (ACR gates G1 to G3), fixed before any run

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada, commissioned this review on 23 December 2026: "Continue with a new acr, and another attempt at quantum unification." Assistance and direction of the Review: Claude (Anthropic), a thread session of the Scarlett Research project. Profile: FULL. ACR Core 1.0, acr-protocol `532032d`. Calibration Record for the participants: NONE.

## G1 Grounding

**Reading of the request.** As in QU1 (commit `08a6c17`, PR 330, unmerged), "quantum unification" means the program's target, an explained emergence of quantum mechanics. This Review takes gate P4 (complex structure) together with gate P6 (composition). It does not concern gauge unification or gravity.

**Overlap.** The branch `codex/quantum-unification` (`36d6411`) concerns gauge couplings, string constructions and gravity benchmarks. The two branches `codex/rendezvous-20261223*` concern qubit relaxation. Director G's `Network_phase_and_probability_records.md` treats the relative orientation of real planes as a resource. It is cited here and not redone.

**Starting position.**

1. QU1: with sharp records a real signed carrier has real projective geometry and fails locality of marginals.
2. G9-01-05: a real orthogonal step has a canonical complex structure `J`.
3. G9-01-06: `J` does not commute with the vertex records, so "a real norm-preserving model with its records is therefore a real theory".

**Question.** Item 3 assumes that the step at which a record is made is known. What theory remains when it is not known?

**External sources opened on 23 December 2026.**

- Aleksandrova, Borish and Wootters, [arXiv:1210.4535](https://arxiv.org/abs/1210.4535) (PRA 2013). One auxiliary rebit, shared by all systems, rotates fast. The part of an operator that anticommutes with its `J` then has no effect. This is the closest known mechanism. Its rebit is postulated, and the general limit is partly numerical.
- Hoffreumon and Woods, [arXiv:2504.02808](https://arxiv.org/abs/2504.02808) v3. Real theories reproduce complex quantum theory once the composition rule, or the sets of states and effects, is changed. Their appendix uses `1⊗1 − J⊗J`. The rule is imposed.
- Gibbons and Pohle, [arXiv:gr-qc/9302002](https://arxiv.org/abs/gr-qc/9302002) (abstract only). Choosing positive frequencies is choosing a complex structure.
- Else, Bauer and Nayak, [arXiv:1607.05277](https://arxiv.org/abs/1607.05277), and Abanin, De Roeck, Ho and Huveneers, [arXiv:1509.05386](https://arxiv.org/abs/1509.05386) (abstracts only). Approximate symmetries protected by a large frequency.

## G2 Claims as commissioned

- **C1.** For a real orthogonal step without eigenvalues ±1, records whose step is unresolved have exactly the statistics of complex quantum theory for `J`, if and only if no difference of two eigenphases equals plus or minus a sum of two eigenphases modulo 2π.
- **C2.** On a band of width `Δ` about `c`, every complex effect is reproduced with an explicit error that tends to 0 with `Δ`.
- **C3.** Of the two signings of the ring in G9, one satisfies C1 for every odd ring with a gap that does not depend on the size. The other does not.
- **C4.** With independently unresolved clocks, two parts give complex quantum theory with the ordinary tensor product, together with one classical label `K = ±1` (relative orientation) that product records cannot read.
- **C5.** `K` is preserved by weak real couplings and is fixed to `+1` by slow creation from a common parent. Independent preparations give `K = ±1` with probability one half each.
- **C6 (the unification claim, strong form).** The program's real carrier with unresolved clocks therefore yields complex quantum theory for composites with no further premise.

C6 is stated so that it can fail. By C5 it is expected to fail for independent sources unless orientation is supplied.

## G3 Challenge map

| Objection | Discriminating check |
|---|---|
| The averaging also removes complex coherences | C1 requires an injective action on the `J`-linear part; test the rank |
| The exact clock is contrived | C2 for a plain uniform window |
| Hidden complex input | All data real; `J` computed from the step |
| A resonant step survives by accident | Control: a step with a planted resonance must fail for every clock |
| A sharp record in the middle of an experiment restores the real theory | Compute the change of `K` caused by one |
| The G8 product has a common step count | Test one common clock separately from independent clocks |
| It is the rebit model of Aleksandrova et al. | Compare; claim no priority |

## Predicates of `qu2_check.py`

Fixed seed 20261223. A tolerance of 1e-9 is about 1e6 times the rounding error of double precision for these sizes. "Rank" uses singular values and reports the gap on either side of the cut.

- **P1.** For the second-signing ring, N = 3, 5, 7, 9, 11: no eigenvalue ±1; condition (NR) of C1 holds; a clock found by linear programming on finitely many steps removes the antilinear part of random real symmetric matrices to 1e-9; the averaged effects have rank N² (sharp records: N(2N+1)).
- **P2 (control, must fail).** For N = 4, 6, 8 (NR) fails. For a planted resonance, every clock multiplies one linear and one antilinear component by the same number.
- **P3.** The first signing has an eigenvalue ±1 for each N = 3 to 11, and the smallest non-zero eigenphase falls as N grows. The second signing keeps all eigenphases in [π/4, 3π/4].
- **P4.** The bound of C2 holds for 200 random band, window, state and effect instances. Report the largest ratio of error to bound.
- **P5.** For two parts with independent clocks: the averaged joint effects have rank 2 n1² n2² and commute with `J1`, `J2`; product effects have rank n1² n2²; an explicit pair of states agrees on all product effects and differs on `K`.
- **P6.** `tr(Kρ1⊗ρ2) = 0` for real states. After a sharp rank-one record on one part of an aligned state, the probability of `K = −1` is 1/2.
- **P7.** With one common clock and an even ring, a joint antilinear component survives every clock.
- **P8.** For a weak real coupling of size ε on two narrow-band parts, the weight leaking from `K = +1` over 10⁵ steps stays below the bound of the note.
- **P9.** A slowly averaged real map from a parent at eigenphase Ω near 2c lands in `K = +1` and is `J`-linear, to 1e-9.

A failed predicate is kept, with its run.

## Addendum after the first review round, fixed before run 4 (24 December 2026 UTC)

The first round (two challengers, one formalizer) refuted wording in C1, C4 and C5 and in the summary of the note. The claims above are left as commissioned; the narrowed statements are different claims and are reported beside them. New predicates:

- **P10.** The bound of Proposition 2 with an extra factor 1/2 (suggested by challenger 1) holds on the 200 instances of P4.
- **P11.** For two narrow-band parts with uniform windows, the averaged joint effect differs from its part linear in both factors by at most the sum of the two bounds (50 random joint effects). At `Δ = 1e-6` the CHSH value of an aligned maximally entangled state is at least 2.82.
- **P12.** Three parts, `c = 1.0`, random static three-body coupling: the probability of leaving the aligned sector stays below `8ε²/(δ_3 − ε)²` for 20000 steps. Control: at `c = π/2`, where `δ_3 < 0`, the coupling found by challenger 2 leaves it with probability above 0.99.
- **P13 (control, must fail to protect).** A coupling modulated at twice the eigenphase, of size 0.01, reverses `K` with probability above 0.99.
- **P14.** For eigenphases `(d, 2d)` every clock of Theorem 1 has `|ŵ(d)| ≤ 1/√2`, so sharp complex effects are out of reach there.

## Second addendum, fixed before run 6 (24 December 2026 UTC)

The builder replaced the bare premise of a common orientation by a contact protocol, with a no-go for local means. The checker tests these with code written separately from the builder's program. In `qu2_check.py`:

- **P15.** From products of real states of three parts, random local operators chosen with shared randomness and communicated outcomes leave each of the four orientation sectors with weight 1/4, conditional on the outcomes (100 runs, 1e-9).
- **P16.** For a random fixed real coupling to a third carrier of eigenphase near `2c`, a pair with `K = −1` is found fused with probability at most `4η²` over 5000 steps (20 couplings, `c` including `π/2`).
- **P17.** The contact protocol at `c = 1`, from product states and with failures counted, ends misaligned with probability below 0.01 at `g = 0.002`, for two parts and for three. Control: at `c = π/2` with three parts it must fail (above 0.1).
