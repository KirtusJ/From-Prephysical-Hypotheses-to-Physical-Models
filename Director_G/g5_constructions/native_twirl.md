# A terminal rail sign distinguishes the two early records

On the fourteen-tick word at sheet orders 29 and 30, one fair choice between the identity and a terminal rail sign guarantees a strictly positive detected contrast at well −2. To certify both −2 and +2 against the same arbitrary detector, uniform cyclic sheet translations suffice. A sequence built from the staircase walk's straight and turn operations also certifies both wells. None of these guarantees requires the detector itself to be diagonal.

## Calibration and exact bounds

Use the [two-scale source](../Two_scales_on_one_flight.md) and the [terminal coherent-loss model](coherent_loss.md). In units of 1/16384 per incident launch, let a and b be the real integer amplitude vectors from the two early passing sites. At a terminal well the coherent-minus-copied kernel is D=abᵀ+baᵀ. Its trace T is 10 at −2 and 48 at +2. The same effect E acts in both experiments at that well, with 0≤E≤I and every sharp rail-and-sheet efficiency at least 211/216. Different wells may use different effects. The detector preserves the well label and cannot adapt to the privately drawn control. Its rail response may be coherent and asymmetric.

Put L=I−E and δ=5/216. Every loss matrix entry satisfies |Lᵢⱼ|≤δ by positivity and the sharp-coordinate bounds. For a shift-invariant L, group ordered matrix entries into simultaneous-translation orbits O of its two indices. L is constant on each orbit. Thus with C=Σ_O |Σ_(i,j)∈O Dᵢⱼ|, the retained contrast tr(ED) is at least T−δC. This bound holds for arbitrary complex effects. Uniform independent randomization gives precisely such invariance to the effective detector. For a random rail sign the off-rail blocks instead vanish, and C is the sum of absolute entries in the two surviving blocks.

| Order | Well | Ordinary sheet shift C | Lower bound | Routed shift C | Lower bound | Fair rail sign C | Lower bound |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 29 | −2 | 216 | 5 | 224 | 130/27 | 300 | 55/18 |
| 29 | +2 | 1828 | 307/54 | 1788 | 119/18 | 2664 | −41/3 |
| 30 | −2 | 212 | 275/54 | 220 | 265/54 | 300 | 55/18 |
| 30 | +2 | 1884 | 79/18 | 1824 | 52/9 | 2664 | −41/3 |

Divide each lower bound by 16384 for probabilities. A negative lower bound leaves the sign unresolved. For the binary intervention, draw one fair bit and apply either I or Z=diag(1,−1) on the rail after the fourteen ticks. The sum C=300 at −2 proves separation at that named outcome. A uniform rail sign operation is used in the [two-pulse rail construction](../Steering_a_filtered_rail_with_two_sign_pulses.md). The gate and its timing on the present apparatus remain physical assumptions.

## How to implement a translation with the staircase

An ordinary translation increments every sheet index by the same random k at fixed well and rail. This is a stronger control assumption than a walk tick, whose sheet gain depends on the departing well. The routed alternative only needs rail permutations before successive shifts and the existing staircase gain floor(x/2) per departure.

Starting at x on rail r=±1, use one of the two four-step direction words

    narrow: −r, +r, −r, +r
    wide:   −r, −r, +r, +r.

Each word returns to x on rail r. Global straight or turn pulses implement the indicated directions for both input rails at once, using permutations with unit positive amplitudes. Only the third departure changes between the words, from x to x−2r. The wide word therefore adds exactly −r sheet units relative to the narrow word. Taking k uniformly in {0,…,M−1}, run k wide and M−1−k narrow blocks. Both controls take 4(M−1) extra ticks. At each well, up to the same baseline shift on each rail for every choice of k, this operation is the cyclic action (r,j) ↦ (r,j−kr). The fixed baseline is a permutation of sharp addresses commuting with the action, and conjugation by it preserves the calibration floor. This construction does not require a separate sheet-address phase gate. It assumes a stable coherent return for both input rails during the extra 112 or 116 ticks and a common read at their end.

In the ordinary translation the pair-orbit coordinate is h=k−j for cells (r,j),(v,k). In the routed action it is h=k−rvj. Summing D over j with h fixed gives the integers in the table. Translation invariance concerns the internal sheet coordinate. Translating the base site, or giving all amplitudes a common phase, does not enforce these orbit sums.

## Controls and uncertainty

With identity intervention alone, the admissible effect in [the coherent-loss example](coherent_loss.md) erases both contrasts at the same sharp calibration floor. A perfect read preserves the ideal contrasts under all three interventions. Equality after the identity intervention and a strictly positive lower bound after randomization are population-level statements on the original launch denominator. A random assignment shared with the device, a site-changing read, or a rail operation interleaved with the fourteen physical ticks requires a different test.

The bounds are outward bounds from integer path sums, without floating-point tolerances. For an independently certified lower sharp efficiency e, replace δ by 1−e. If the realized common effect differs from the ideal randomized effect by at most ε in operator norm, subtract εQ from the count lower bound, where Q=||a||²+||b||² is 94 or 420. This follows from ||D||₁≤2||a||||b||≤Q. A total-variation error ε in the setting distribution gives this operator bound for a stable bank of effects. It does not cover uncharacterized trapping loss during the loops, drift between preparations, or finite-sample count uncertainty. There are no measured counts for this intervention.

Run `python -B Director_G/g5_constructions/check_native_twirl.py` from the repository root. It enumerates both source words using the shared integer path generator, verifies the two loop gains, checks each correlation total and replays the masking countercontrol. A second reader independently recovered the ordinary translation bounds, the binary rail-sign witness, and all four routed bounds, and checked the loop gain across the base-ring seam; that reader and the author use the same model family.
