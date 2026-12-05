# Seven-step position lower bound, four-site certificate

No assignment of eight labels to the 64 six-step prefixes can give binomial position probabilities at all static potentials, even if only sites −3, −1, +1 and +3 are required to agree. An admissible three-bit write schedule would give just such an assignment. The previously constructed four-bit schedule therefore has minimum width for the seven-step position law as well as the vertex law.

The encoder enumerates full seven-step histories. At fixed end vertex it includes the cross term of each unordered history pair exactly when their prefix labels agree. Final writes add a constant within each end vertex, preserving this equality. The diagonal path masses give the binomial comparator. It sums both rails into the final **site** before requiring each signed visit-difference coefficient to vanish. Distinct Fourier frequencies on the static site phases are independent, and merging opposite frequencies is valid because the coefficients are real and symmetric. This leaves 262 equations for four sites, including zero frequencies where present. Prefix labels can be renamed independently at each six-step site. The encoder bounds the first seven names there by their zero-based index, which preserves first-occurrence naming for every partition. The encoding deliberately allows arbitrary prefix labels, a superset of physical write schedules.

## Replay

Extract certificate.zip into a fresh directory. Run the following with Lean 4.19.0; the checker has no project dependencies.

    lean --run W7Check.lean w7.cnf w7.lrat

The result is “LRAT verified for 32925 clauses”. The checker first round-trips the parsed DIMACS formula byte for byte (apart from line-ending normalization), then calls the standard library LRAT checker. The formula has 2,651 Boolean variables. SHA-256 of the uncompressed CNF is c69021b8fe7fc8720a3b9acde84c859badfb7297eff4de27e6f9ab6d0b1b0503; the binary LRAT hash is fc2a4cf36fe4018d80e821fb2192f70b075a1238a5bd3ef309e9d72249b64f2e.

To regenerate in a separate directory, run Python with z3-solver 5.4.2 and the bundled CaDiCaL from Lean 4.19.0:

    python w7_cnf.py w7.cnf
    cadical --quiet --lrat w7.cnf w7.lrat

CaDiCaL returns status 20 for UNSAT. Z3 translates the coefficient equations into CNF in this route; it does not decide the resulting formula. CaDiCaL generated the refutation and Lean checked it independently. This establishes unsatisfiability of the deposited formula. The reduction from the walk and the translation into CNF remain source-level obligations for review; they are not formalized in Lean.

## Coefficient-by-coefficient translation audit

Run `python check_translation.py` using the encoder dependencies above. A separate exact recurrence accumulates amplitudes as integer polynomials, squares them within each final site/rail/label, sums the rails, and subtracts classical counts. Exponents encode site visits in base 15, which is injective for the signed difference digits at this horizon. The script checks full separation and every single same-sixth-site pair merge. Those checks isolate all 430 possible pair-indicator columns. Both descriptions are linear functions of these indicators, so matching the baseline and all columns tests the coefficient map for every partition. The auxiliary isolating assignments use more than eight labels to expose the individual columns; the map itself does not depend on alphabet size. The four-bit positive control also gives zero discrepancy. Finally the encoder reproduces the exact archived CNF digest. This checks the optical sign, phase, final readout and grouping operations of the reduction. The pseudo-Boolean compilation and the justification for canonical label naming remain separate from the LRAT proof.

## Independent Boolean translation

The standard-library script w7_onehot.py generates a second formula directly. Each prefix has one Boolean variable per possible label, with exactly one true. For each pair from the same sixth-step site, a variable e represents equal labels. For each color the clauses enforce that matching the color implies e, and that e plus the first prefix having the color forces the second prefix to have it. Since each prefix has exactly one color, the implications are sufficient in both directions.

The generator groups signed pair indicators by final site and absolute base-15 visit difference. Replacing each negative signed indicator with its complement raises the signed sum by the number of negative terms. The required count of true literals is therefore exactly that number. Each insertion-sort comparator outputs OR and AND, preserving the true count and sorting the two bits. Repeated insertion gives a descending bit sequence; fixing the last required true bit and first required false bit imposes the exact count. Homogeneous-sign groups use unit clauses directly.

    python w7_onehot.py onehot.cnf
    cadical --quiet --lrat onehot.cnf onehot.lrat
    lean --run W7Check.lean onehot.cnf onehot.lrat
    python w7_onehot.py control.cnf --four-bit-control
    cadical --quiet --no-witness control.cnf

On replay the eight-label formula had 7,408 variables and 28,693 clauses, SHA-256 e62172f60fafe20e928466ae4c00411857f567cbe6ce10cfc2456e39e901d0ea. Lean accepted its LRAT refutation. The control fixes sixteen-label variables to the four-bit construction after first-occurrence renaming within each prefix site; CaDiCaL returned SAT (exit 10). The second route removes reliance on the original pseudo-Boolean compiler for the computational conclusion. The walk-to-constraint derivation and both generator implementations remain outside the Lean soundness theorem for LRAT.

## Zero potential has a different minimum

Three bits suffice at seven steps if the target is only the position law at V = 0. The executable witness w7_zero_control.py gives fifteen fixed three-bit masks for left arrivals in ticks 2 through 6. Other transitions use zero masks. Its integer state recurrence returns the position numerators (1,7,21,35,35,21,7,1) over 128. Changing only V(−5) to π yields (1,3,25,35,35,21,7,1) over 128. No phase fitting or finite-precision probability equality enters either test.

The near-edge argument in Proposition 8 requires at least six labels already at V=0, so two bits cannot suffice. Thus the minimum for the **position** observable at seven steps is three bits at zero field and four when the same schedule must succeed for every static field. The witness was found by seeded sampling of allowed XOR masks and is verified directly from its listed masks. The single-site perturbation refutes this particular three-bit witness; the universal lower bound relies on the separate certificate above.

## Does the zero-field three-bit example require site-dependent writes?

Yes. The script w7_one_exception.py exhausts a larger class than tick-and-direction-only writes. It also allows one additional nonzero XOR mask at one specified (tick, site, direction) event. None of these registers gives seven-step binomial positions at zero field.

For direction-only writes, subtract the right-arrival mask from both direction choices at each tick by XOR. This produces a common offset in every tag, preserving all collisions, and leaves a single mask for each left step. At tick seven a tag translation within the already measured final vertex cannot change the position marginal. Tick one has only one reachable site per direction, so any one-event exception there is already direction-only. The six remaining base masks are linear maps from six binary choices to three bits. Up to an invertible renaming of the three bits they have 2,110 canonical sequences: when the span has dimension r, every next mask is either one of the 2^r in the span or, if r<3, can be named the next basis vector. Under that renaming the extra mask still ranges over all seven nonzero values.

For each base sequence the check evaluates no exception and every reachable single-event choice at ticks two through six: 281 choices in all, including the unmodified schedule. It computes signed integer amplitudes, squares within each final rail and tag, and compares the eight site probabilities to exact binomial counts. The negative finding concerns this specified one-event model. It places no bound on the number of logical circuit gates: one allowed spatial predicate can select multiple events.

Two exceptions suffice, and both are at the origin. At ticks 1 through 7 use base left-step masks (0,1,2,3,4,5,0) and zero base masks for right steps. XOR mask 6 additionally on a right arrival at site 0 after tick 2; XOR mask 3 additionally on a left arrival at site 0 after tick 4. Masks are integers representing three-bit vectors. Direct integer propagation gives the eight binomial numerators at zero field. Removing either exception breaks equality. A π phase at site −4 gives (1,7,13,43,35,21,7,1) over 128 with both exceptions still active. Run `python w7_two_events.py` for these tests.

Together with the exhaustive one-exception audit, this proves that exactly two exceptional (tick, site, direction) events are necessary and sufficient when modifying an arbitrary tick-and-direction-only base schedule at zero field with three bits. Both exceptional events use one spatial site. This measure of localization counts events, not the number of conditional gates used to implement them.

## Binary phase settings distinguish histories from admissible records

At seven steps assign each of the 13 visited sites a phase of either zero or π. A path phase then depends only on its visit-count parities. Grouping signed equal-tag pairs by XOR of their visit-parity masks yields the Walsh coefficients of the position discrepancy. All 8,192 settings match exactly iff those coefficients vanish. There are 148 equations across the eight final sites.

Arbitrary labels for six-step prefixes can meet these equations with three bits (SAT). Requiring the stipulated additive event writes makes them inconsistent (UNSAT). To see why the additive encoding covers every permitted write, view each arrival event as a directed edge of the time/site graph. Translating an edge mask by the XOR of its endpoint offsets telescopes along a path to a constant at its endpoint. This preserves every tag equality within a sixth-step site. All right edges and the leftmost edge of each layer form a spanning tree, so offsets can set precisely these tree masks to zero. The remaining 15 edges carry arbitrary three-bit masks. The tag of a prefix is their XOR. Writes at the last tick translate a final vertex uniformly. A four-bit schedule already known to succeed for all real phases also succeeds on this binary subset.

Generate the two instances with w7_binary.py, supplying the output filename and the comma-separated sites −6 through 6 (use ASCII minus). The default instance uses free prefix labels; append `--additive` for writable tags. CaDiCaL returns 10 for the former and 20 for the latter. The latter refutation was checked with a native build of W7Check.lean (Lean 4.19.0) on the 56,400-clause file. To avoid interpreter stack limits, compile with `lean -c W7Check.c W7Check.lean`, then `leanc -O2 -o W7Check W7Check.c`, then run the executable with the CNF and binary LRAT paths. As elsewhere, Lean certifies the Boolean refutation; the finite-character and spanning-tree reductions are mathematical review obligations.

### Four controlled sites suffice at seven steps

Fix the field to zero outside sites −2, −1, 0, 1. Independently switching those four sites between zero and π gives 16 settings. Every fixed admissible three-bit XOR schedule misses the binomial position distribution on at least one of them. To replay, run:

```sh
python w7_binary.py left4.cnf -2,-1,0,1 --additive
cadical --quiet --no-witness --lrat left4.cnf left4.lrat
./W7Check left4.cnf left4.lrat
```

The 81 coefficient equations generate 64,550 clauses (CNF SHA-256 057c758f09bb299b1cce390419f30e0fef6a33465d644707de9f9a2d6b38f0ed). The native checker accepted the refutation. With binary phases the amplitudes have integer numerators over √128. Each squared sum differs from its incoherent count by an even integer in the numerator. Normalization then gives total variation distance at least 1/64 at some failing setting for every such schedule. The setting may depend on the schedule.

For the nested eight settings on −1, 0, 1 a single three-bit schedule succeeds. On left arrivals use the following mask rows, in increasing arrival position from −t+2 to t−2 at tick t. Rows for ticks 2 through 6 are (5), (4,1), (6,2,7), (5,6,2,2), (1,3,6,4,4). Every other write is zero. Independent integer propagation gives the binomial vector on all eight settings. With π only at −2 it instead gives (1,7,21,27,43,21,7,1) over 128. These nested tests give a sufficient 16-setting family and a specific insufficient eight-setting family. Optimal number or placement of settings remains open.

The independent replay in `audit_four_sites.py` propagates signed integer amplitudes with one formal bit per free edge. It compares every coefficient of the resulting position discrepancy, indexed by site and XOR difference, with those obtained from the encoder's pair clauses and its Walsh equations. It checks all 16 fields. Substituting any three-bit mask for each formal bit simply groups the corresponding coefficients. A second check uses 42 independent physical edge masks and verifies the spanning-tree translation for each of the 64 prefixes. Run with ordinary Python 3.10 or later, with assertions enabled. This audit covers the walk-to-equations calculation and the tree reduction. The clause generation for cardinalities and the SAT check are separate stages.

### One fixed field for exact discrimination

Set the pre-step phases at sites (−2,−1,0,1) to (2π/512) times (1,190,254,179), respectively, and set every other phase to zero. Every admissible three-bit schedule fails the seven-step binomial position law at this same field. This addresses exact equality when nonbinary phases can be set. The minimum number of binary settings and the best experimentally resolvable margin remain open.

**Proof.** In 128 times the discrepancy at a site, diagonal terms cancel the binomial count. Each unordered pair of paths reaching the same site and final rail contributes its signed coin factor times its tag-equality indicator times twice a cosine. For visit-count difference d on the four controlled sites, the angle is 2π(w·d)/512, where w is the displayed integer vector. Fold this cosine to a sign times cos(2πk/512), 0 ≤ k ≤ 128. Run `python w7_single_field.py` to check every one of the 860 eligible pairs. No pair has k=128. At each site and folded index the fold sign and the four visit parities d mod 2 are constant. This computation includes cross-rail cancellation at a site by using the same grouping key for both rails.

The 128 cosines with 0 ≤ k < 128 are linearly independent over the rationals. A rational relation, multiplied by twice the 127th power of a primitive 512th root ζ, gives a polynomial in ζ of degree at most 254. Its minimal polynomial is X^256+1, so every coefficient vanishes. The symmetrized monomials for distinct k have disjoint supports. See [Conrad, Cyclotomic Extensions](https://kconrad.math.uconn.edu/blurbs/galoistheory/cyclotomic.pdf).

If the discrepancy vanishes, each folded coefficient must therefore vanish. The common fold sign can be removed within each class. On any binary field each class acquires a common sign determined by its visit parities, so the position discrepancy there must also vanish. Applying this argument at every site would reproduce all 16 binary settings, contradicting the four-site certificate above. The converse implication is unnecessary.

**Precision.** An exact lower bound on total variation distance at this field is 128^−128. Indeed, choose a failing site and let A be 128 times its probability discrepancy. A is a nonzero algebraic integer in the degree-128 real cyclotomic field, since twice each cosine is a sum of roots of unity. Each conjugate replaces ζ by an odd power and gives the same walk at another unit-modulus field. Its absolute value is at most 128 by normalization. The nonzero integer norm gives |A| ≥ 128^−127. Total variation dominates the discrepancy at a single site. This bound gives no practical precision target. The binary sweep retains its much larger guaranteed margin of 1/64 at some setting.

### Continuous response of the three-bit positive control

The [two-panel figure](w7_phase_response.pdf) uses the three-bit mask rows from the four-site test. The left panel compares the binomial law with the resulting position law when site −2 alone has phase π. In the right panel, the flanks are sites −1 and +1 and the center is site 0. Their phases are independently set to zero or π. The phase θ at site −2 varies continuously, and every unlisted phase is zero.

Across all eight backgrounds, only the two central position probabilities can change. With equal flank phases the shift at +1 is (1−cos θ)/32 for zero center phase, and its negative for center phase π. With unequal flank phases the shift vanishes. The shift at −1 is the negative of the shift at +1. Consequently this particular schedule passes 12 of the 16 binary settings. At each of the remaining four, its total variation distance is exactly 1/16. The certified universal lower bound concerns all admissible schedules and is 1/64 at some binary setting.

The accompanying [script](w7_phase_response.py) sums signed path pairs by visit-count difference at site −2. Its integer coefficients establish the continuous formula. A second implementation propagates complex amplitudes on the joint position, rail and register state and verifies every position on a 65-angle grid for each background before rendering.

### Tolerance to phase calibration error

The 16-setting separation survives bounded coherent errors in the applied phases. Keep the balanced real coin, the same localized input and the same deterministic XOR schedule for all settings. Let δ(t,x) be the phase error in radians before tick t. Errors may vary by site, tick and nominal binary setting. For ticks 2 through 6, let r(t) be half the range of δ(t,x) on reachable sites at that tick. Set L = Σ r(t). For each setting, the measured position law in the perturbed unitary model lies within L² in total variation of its ideal binary-field law.

**Derivation.** Interpolate from zero error to full error by multiplying every δ by s ∈ [0,1]. The first pre-step phase acts on a single site. At the last tick, all paths in a measured final site and rail came from the same penultimate site, so its phase factors out before squaring. Both endpoint errors may be dropped for the position law. At each intermediate tick subtract the midpoint of the error range, which changes the state by a global phase. The resulting generator has norm at most r(t) on the reachable subspace. Differentiating the product of the five phase factors and the fixed unitaries bounds the normalized state's first and second derivative norms by L and L² respectively. The latter sum includes both orders of differentiation at distinct ticks.

For any set of measured sites let P be its projector. Compute its probability minus one half using M = P − I/2, whose norm is 1/2. Twice differentiating the expectation gives an absolute bound of 2L² on the second derivative. At a binary setting all nominal operations and the input are real, so changing s to −s conjugates the state and leaves the probability invariant. The first derivative is zero at s = 0. Taylor's integral remainder now bounds the probability change by L² for every set of sites. Taking the maximum over sets gives the total variation bound.

If each site error has magnitude at most ε, then L ≤ 5ε. For each fixed three-bit schedule at least one of the 16 perturbed settings consequently stays at distance ≥ 1/64 − 25ε² from the binomial target. For ε = 0.01 radians the guarantee is 0.013125. The sufficient threshold for a strictly positive guarantee is ε < 0.025 radians. The estimate applies to the modeled position probabilities. Shot noise, erroneous record writes, coin imbalance, and detector error require separate treatment. The [numerical cross-check](w7_calibration.py) uses 192 perturbed configurations of the explicit three-bit control, including spatially uniform offsets and tick-dependent errors. The uniform guarantee follows from the derivative argument.

### Fixed-sample detection with position measurements

A prospective test uses 30,000 independent walks at each of the 16 binary settings (480,000 position measurements in total). Prespecify the settings, counts and stopping point. Hold the record schedule fixed across settings and trials. Within each setting the trials have the same position law, with every applied phase within 0.01 radians of its prescribed value. Assume complete, correctly classified position readout. The null hypothesis is the exact binomial position law at every setting. Reject it if any one site's count in any one setting reaches its cutoff:

| Final site (count each sign separately) | Null site probability | Reject at or above |
| --- | ---: | ---: |
| −5 or +5 | 7/128 | 1,772 |
| −3 or +3 | 21/128 | 5,134 |
| −1 or +1 | 35/128 | 8,458 |

Under the null, each site count is marginally binomial. The cutoffs use the upper binomial tail at level 0.05/96. Summing the 96 actual tail probabilities gives a familywise false-positive probability below 0.049. The union bound permits dependence among the six counts collected at one setting.

For any stipulated three-bit schedule, some binary setting has a *positive single-site* discrepancy of at least 2/128. Indeed its ideal law differs from the target, all numerator differences are even, and they sum to zero. The two extreme sites each have one path and cannot carry this discrepancy. The calibration bound preserves at least 0.013125 of the excess at that same site. A one-sided test therefore suffices. Monotonicity of the binomial upper tail puts the power at or above its value at the smallest guaranteed excess. The lowest boundary power among the six sites is 0.9625966787. The complete test thus has power above 96.25% for every fixed schedule in the specified three-bit model. An observed rejection establishes a departure from the counting law under the readout assumptions. Other mechanisms can produce such a departure.

These figures are design guarantees, with no experimental observations or claim of minimum sample size. Reproduce the cutoffs and power using [w7_shot_design.py](w7_shot_design.py) and the [SciPy binomial survival function](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html).

### Mixing rank-three projections of the four-bit construction

At zero field an unrestricted three-bit schedule can reproduce the binomial law. Consider a more specific implementation: start with the all-field four-bit schedule used in the upper bound and linearly compress its register to three bits. Before each walk one may randomly choose a rank-three map. Even the best such mixture has total variation distance exactly **1/224** from the binomial position law at zero field.

Every rank-three map on four binary coordinates identifies tags in pairs h and h XOR k for one nonzero kernel vector k. There are 15 distinct partitions, with equivalent output relabelings giving identical position laws. On sites −7,−5,…,+7 use the position score (0,0,7,4,5,10,35,0)/35. Exact propagation by path counting gives a mean score excess of at least 20/(35·128) = 1/224 for each of the 15 kernels. The excess persists under convex combinations. Since the score takes values in [0,1], its excess lower-bounds total variation. For the matching upper bound, choose kernels 7,13,14,15 with probabilities 4/14,2/14,5/14,3/14. This mixture attains 1/224. Kernel integers follow the bit order in the four-bit control in w7_binary.py. The [exact certificate](w7_quotient_mixture.py) verifies both inequalities using integer amplitudes and rational probabilities.

This zero-field obstruction concerns compressions of one specified working four-bit construction. The 16-setting result for arbitrary fixed schedules and its shot-count guarantees do not directly extend to arbitrary mixtures of three-bit schedules. Whether such a mixture can reproduce the entire 16-setting family remains open.

### Randomized three-bit writes: a counterexample and an obstruction

**Sixteen binary settings.** Select a schedule before each walk, independently of the phase setting, and hold it fixed during that walk. The [26 schedules and positive integer weights](w7_binary_mixture.txt) reproduce the binomial position distribution simultaneously on all 16 four-site binary fields. Normalize the weights by their sum, 8,492,115,575,695. Entries in each row after the weight are left-arrival masks ordered by increasing tick, then increasing site, as in the three-bit positive control. All other writes vanish. Run [the exact integer recurrence](w7_binary_mixture.py) to check all 128 field/site probabilities. The search used linear programming for discovery. Verification uses integer arithmetic. Repeated independent draws from this mixture give the same position statistics as the null throughout that experiment. The earlier power guarantee requires the same deterministic schedule on every trial.

**All static real fields.** No field-independent distribution over deterministic three-bit schedules gives binomial seven-step positions for every static real field. To see the obstruction, give the 15 independent write edges formal binary basis vectors as in the tree reduction above. A schedule is a linear map H from those edge vectors to the three-bit tag space. For each difference k between two same-rail paths define p(k) as the probability that Hk = 0 under the schedule distribution. This distribution may correlate all its write masks arbitrarily.

For a fixed site, the position discrepancy is a sum over path pairs of their signed coin products times p(k) times the cosine of the visit-count difference dotted with the static field (with common normalization 2/128). Group differences up to overall sign. Distinct cosine characters, including the constant, are independent by Fourier orthogonality on the phase torus. Thus each grouped coefficient must vanish. In a coefficient where all surviving terms have the same sign, nonnegativity forces each corresponding p(k) to vanish. Repeating this deduction eliminates 137, 14, 3, and 1 additional differences on successive passes. Any schedule with positive mass must avoid all 155 collisions simultaneously. The resulting three-bit XOR constraints are inconsistent.

Generate the 2,159-clause CNF using `python w7_mixture_obstruction.py mixture.cnf`. Its SHA-256 is 40ba874ed84578ea9d9bffd0dae219dfc6a552b3c2632cfdcfdde280eeaab648. Run the native checker described above with `W7Check mixture.cnf w7_mixture.lrat`. The included proof was accepted by the Lean LRAT checker. The grouping, sign deduction and tree reduction are the mathematical parts for independent audit. This result supplies no power or phase-precision bound for distinguishing randomized schedules outside the four-site binary test. It applies to field-independent classical schedule selection before a trial.

### A finite phase sweep that distinguishes randomized records

Use the same four controlled sites (−2,−1,0,1). For each integer j from 0 through 23, set their phases to 2πj(13,3,14,42)/46 modulo 2π, with zero elsewhere. For *every field-independent distribution* over the stipulated deterministic three-bit schedules, at least one of these 24 fields differs from binomial positions by total variation distance at least **1/8352**. This includes the explicit mixture that passes all 16 binary fields. The result presumes ideal phases, the balanced coin, and the specified input and writes.

**Reduction.** Let k be the formal tag difference and p(k) its collision probability. Group each signed pair by final site x and folded frequency f = min(r,46−r), where r is the dot product of its visit-count difference with the displayed weights modulo 46. Write the resulting integer matrix as A with rows indexed by (x,f) and columns by k. At site x the discrepancy from the binomial probability equals (1/64) times the sum over f of (Ap)[x,f] cos(2πjf/46). Reversing j conjugates amplitudes, so the 24 programmed fields give the entire 46-point cosine series. Its coefficients are unique by discrete orthogonality.

The sign deduction for zero coefficients now forces 79 collision probabilities to vanish. The checked 1,267-clause Boolean refutation shows every deterministic schedule collides on at least one of those differences. Hence their collision probabilities sum to at least one under every mixture, regardless of whether its coefficients vanish.

**Quantitative margin.** The [38 rational weights](w7_mixture_sweep_score.txt) define a row vector y. The replay checks entrywise that yA dominates the indicator of the 79 differences. Thus yAp ≥ 1. If the largest total variation distance across settings is D, each single-site discrepancy has magnitude at most D. The inverse cosine transform gives |(Ap)[x,f]| ≤ 64D at f=0,23 and ≤ 128D otherwise. Weighting these bounds by |y| gives 1 ≤ 64D·(261/2), as claimed. This margin is a certified lower bound. Its sharpness and the sampling cost under imperfect phase control remain open.

Run `python w7_mixture_obstruction.py sweep.cnf --sweep`, then `W7Check sweep.cnf w7_mixture_sweep.lrat`. The CNF SHA-256 is 35c3034bc4f4b3efcfc8ca51c72ac3f70376a30269310134b0b1991d9f7314ca. The weight inequalities are checked with rational arithmetic, and the supplied LRAT proof was checked using Lean.

### Counting statistic, calibration symmetry and shot budget for mixtures

For field j and observed site x, assign the score s(j,x) = Σ_f b_f y(x,f) cos(2πjf/46), using the rational weights above, b_f = 1 at f=0,23 and b_f = 2 elsewhere. Average the observed score excess over its binomial mean equally across j=0,…,45. At ideal phases, Fourier inversion gives an expected excess of yAp/64 ≥ 1/64 for every field-independent mixture. The null mean excess is zero. Direct complex propagation of the 26-schedule binary counterexample gives an excess of approximately 0.145036 on this sweep.

Let R_j be the range of s(j,x) over the eight sites. Subtract the mean over sites from each frequency column of y. For any real vector the squared range is at most twice the sum of squared centered entries. Cosine orthogonality and the supplied rational weights give mean_j R_j² ≤ 2Σ_f b_f Σ_x (y(x,f)−mean_x y(x,f))² = 10283/16. Write R = √10283/4. The mean range is at most R. The score excess is bounded above by R times the largest single-setting total variation distance. This improves the certified ideal margin to **1/(64R) ≈ 0.00061634**. Equal laws at j and 46−j still allow 24 distinct ideal settings.

**Paired calibration model.** Physically run both j and −j, with the *same additive phase error* at corresponding sites and ticks in the two commands, bounded in magnitude by ε. The law at −j with that error equals the law at +j with its sign reversed, by complex conjugation. The pair average cancels the linear term in the error, including at the self-conjugate settings 0 and 23. The state derivative bounds from the calibration section apply at arbitrary nominal phases; averaging the two Taylor expansions gives an event-probability change of at most 25ε². This argument also holds after averaging over a common schedule distribution. The paired expected score excess is consequently at least g = 1/64 − 25ε²R. Unpaired or sign-reversing calibration offsets need a different error analysis.

**Prospective test.** Take n independent shots at each of the 46 commands. Subtract the binomial mean from the score and reject exact binomial positions if the overall average exceeds g/2. With complete, correctly classified readout, fixed phase errors as specified, and independent field-blind selection from the same schedule distribution each trial, each one-sided error probability is at most exp(−46n g²/(2R²)). This follows by applying the bounded-variable inequality to individual scores with their own field-specific ranges. [Hoeffding (1963)](https://doi.org/10.1080/01621459.1963.10500830)

| Phase-error bound | Shots per command | Total shots sufficient for ≤5% false positives and ≥95% power |
| --- | ---: | ---: |
| Ideal | 342,875 | 15,772,250 |
| 0.002 radians with matched offsets | 488,545 | 22,473,070 |

These are conservative planning bounds. The matched-offset assumption concerns the physical implementation of phase reversal. The [count evaluator](w7_mixture_counts.py) computes the statistic from a 46-by-8 table and reproduces the thresholds and budgets.

### A four-dimensional subspace gives a shorter proof and a stronger score

Use the same 24 ideal phase settings and tree-edge indexing. The formal differences 1, 4, 272 and 8208 span a four-dimensional binary subspace S. Every three-bit XOR schedule restricts to a linear map from S to a three-dimensional space. Rank–nullity forces a nonzero element of S into its kernel. Consequently for every field-independent mixture, the sum of collision probabilities p(k) over the 15 nonzero elements of S is at least one.

The [16 rational score weights](w7_subspace_score.txt) turn that elementary fact into a position measurement. Enumerate the 128 paths, pair paths at equal site and rail, and add the signed weight for their site and folded frequency to the entry for their formal difference k. The resulting coefficient is nonnegative for all 199 differences and at least one on every nonzero element of S. The [standalone exact check](w7_subspace.py) verifies these finite inequalities directly. It requires only Python and the weights file. Hence the expected score excess is at least 1/64 for every mixture. This argument replaces the Boolean refutation and the iterative sign elimination in the proof of the 24-setting result.

For this score the centered column energy is 1097/16, so the range bound in the preceding section improves to R = √(1097/8). The largest ideal single-setting total variation distance is at least 1/(64R), approximately 0.001334. Using the same fixed-sample test and 5% one-sided error limits gives 73,157 shots per command (3,365,222 total) at ideal phases. Under the paired additive error assumption with ε = 0.002 radians it gives 85,491 per command (3,932,586 total). The improvement comes from reducing the variation of the score assigned to measurement outcomes while preserving its guaranteed mean excess. Replay both budgets with `python w7_mixture_counts.py --subspace`. These bounds retain the independent-shot and accurate-readout assumptions above.

### Six randomized schedules pass the deterministic single-field test

At the fixed potential 2π(1,190,254,179)/512 on sites (−2,−1,0,1), each deterministic three-bit schedule fails, yet a mixture of six such schedules gives the binomial position law exactly. The schedules, in the tree-edge basis above, and exact definitions of their weights are in [w7_single_mixture.py](w7_single_mixture.py). Independent draws with these fixed probabilities on repeated trials reproduce the null position statistics at this particular field.

For each candidate schedule use one matrix column. Its first five entries are 128 times the position discrepancies at −5,−3,−1,1,3. Its sixth entry is one. Solve for weights with right-hand side (0,0,0,0,0,1). The extreme sites have one history each, and normalization fixes the omitted site +5. Cramer's rule thus gives exact agreement at all eight sites provided the determinant is nonzero and its six replacement determinants have the same sign. The checker verifies these strict inequalities by outward integer enclosures of the cosines (successive half angles) and interval expansion of the seven determinants. The six resulting positive probabilities lie respectively between 143652–143653, 268006–268007, 73537–73538, 30108–30109, 331722–331723 and 152971–152972 millionths. The exact probabilities are the determinant ratios; the displayed rounded values are for identification.

Strict determinant signs persist in a neighborhood of the field by continuity. For each sufficiently nearby field the same six schedules therefore admit positive weights furnishing an exact match there. The weights may vary with the chosen field. The 24-setting result instead requires a single common weight distribution throughout the sweep. Whether some different single field distinguishes every mixture remains open.
