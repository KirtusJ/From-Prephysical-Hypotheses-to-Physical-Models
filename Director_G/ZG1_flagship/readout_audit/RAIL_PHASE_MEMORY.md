# A one-tick coherence calibration does not specify the eight-tick return

**Question from Z5.** Can the coherent regime of the signed-arc walk be identified independently of the terminal histogram? The flagship’s localized launch supplies a concrete counterexample to using a single-step interference visibility for this purpose. [Form and replay discussion](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/293#issuecomment-7427778529)

**Assumptions.** Keep the published eight-tick walk, field π/4, initial first rail at the origin, and final position read with both rails counted. After each coin, the second outgoing rail acquires a scalar sign η. Compare two hypothetical noise schedules with identical one-step statistics and Eη=g. In the first, redraw η independently every tick. In the second, draw it once per launch and hold it throughout. Both implement exactly the same averaged isolated one-tick channel, including on inputs entangled with a reference. This test introduces a noise model for diagnosis. The origin of the noise remains outside ZG1.

**Result.** With a held sign, every route to a fixed site x after t ticks has (t−x)/2 left steps. Its sign factor η^((t−x)/2) is common to all histories ending there. Every terminal site probability is therefore identical to the coherent prediction at every tick for this localized launch. With refreshed signs, the cross term for two histories is multiplied by g to the power of their Hamming distance. Summing same-final-rail pairs returning to zero gives

    P(return at tick 8 | refreshed) = (70 + 48g² + 108g⁴)/256.
    P(return at tick 8 | held)      = 226/256.

At g=0 the isolated one-tick channel is fully rail-dephasing for both schedules. The refreshed case gives the count prediction 70/256; the held case gives the coherent value 226/256. The held-sign conclusion is not established for the spatially extended packet. The [exact coefficient enumeration and separate 256-string propagation](rail_phase_memory.py) check the return polynomial and both noise schedules.

**Independent calibration contract.** Within these two schedules an auxiliary balanced rail probe, exposed to two representative sign applications without intermediate mixing and then recombined, measures E(η₁η₂): it is 1 for the held schedule and g² for refreshed signs. That observable distinguishes the stipulated schedules when |g|<1. The probe must experience the same noise process as the walk. Pair correlations alone cannot validate an arbitrary eight-tick noise process, whose predictions can depend on higher joint moments. No terminal fit, new physical data or new candidate stipulation is used. This concerns the empirical applicability of the already released simulation.
