# Z5-08: The carrier of G9 with a linear gain is, in form, a laboratory walk

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026. **Status: working note, not issued, not challenged.** No gate is passed. It bears on OP-09 (no physical correspondence) and on row 2 of [the map](../Z5-04_where_the_ontology_stands/README.md).

## Statement

**Proposition (exact, checked).** Let W = U M_Φ be the step of G9 (6.1) on the signed arc digraph of the line followed after the gain M_Φ = multiplication by e^{−iΦx}, and let W_E = F S C be the "electric quantum walk" operator as written in Genske et al. (2013): C = exp(−iπσ_y/4), S the spin-dependent shift, F = multiplication by e^{iΦx}. Then U = S C σ_z, and with G the multiplication by e^{iπx/2},

    (G σ_z) U (G σ_z)^{-1} = i · S C.

G σ_z commutes with the position and with every multiplication operator, so for every start vector the position distributions of W^t ψ and of (W_0 M_Φ)^t (Gσ_z ψ) agree for all t, where W_0 = S C. For a start on one site in component 0 the distributions of W^t with −Φ and of W_E^t with Φ are equal; for that start the sign of Φ does not matter.

*Proof.* C σ_z = 2^{−1/2}[[1,1],[1,−1]], which is the matrix of (6.1) without its shift factors. σ_z commutes with S, and S(k+π/2) = −i S(k) σ_z, so σ_z U σ_z = σ_z S C = i S(k+π/2) C; G shifts k by π/2. The final F and the initial M are phases on position eigenvectors. ∎

## What was read

Fetched 4 December 2026 into scratch, not stored here, read as text extractions:
- M. Karski et al., Science 325, 174 (2009), arXiv:0907.1565: read for the operators, the start states and the statement of results. It reports a width proportional to the number of steps for the coherent walk "until, because of decoherence, they gradually turn into a random walk", and a binomial distribution when decoherence is introduced after each step.
- M. Genske et al., Phys. Rev. Lett. 110, 190601 (2013), arXiv:1302.2094: read for the operators, Φ = 2π/8 from one site with spin up, and the statement "evidence of revivals at 8 and 16 steps", with theory "corrected for spin dephasing (10% per step)"; and for the irrational field 2π/φ, a walk that stays confined.

**Not available from the text:** the measured numbers. They are in figures. No comparison with recorded data is made here.

## Check

`z5_08_electric_walk.py OUTFILE` (predicates before the first run; result SHA-256 `fb8ee362809c7390393c4027e9b3b22aedd90e1b666e23a23c0bb3f3e6631a72`; two runs identical apart from the recorded path).

| Predicate | Outcome |
|---|---|
| E0 control: zero field, both models give the same variance at 20 steps, above the classical value 20 | holds: 86.32 for both |
| E1: distributions of W_E^t and of W^t with the opposite sign of Φ agree to 1e-12, six fields, t ≤ 20 | holds; largest difference 2.2e-16 |
| **E2 control: with the same sign they must differ** | **FAILED as fixed, and kept.** They agree to 1.7e-16. The predicate's own note covers this: from a one-site start the sign of the field is immaterial, so E1's "opposite sign" carries no content for that start |

Computed for the experiment's setting (Φ = 2π/8, one site, component 0), probability of being at the start site:

| steps | 4 | 8 | 12 | 16 |
|---|---|---|---|---|
| square rule (ideal, no dephasing) | 0.375 | 0.883 | 0.287 | 0.593 |
| count (binomial; the gain plays no part) | 0.375 | 0.273 | 0.226 | 0.196 |

Root-mean-square width for the golden field: 2.02, 2.01, 1.60, 1.98, 2.49 at 4, 6, 8, 10, 12 steps (zero field: 2.24 to 6.53; a classical walk: 2, 2.45, 2.83, 3.16, 3.46).

## Boundary case: rings (director's check, same day)

The proposition is for the line. On a ring of N sites the gauge e^{iπx/2} is single-valued only when 4 divides N. `z5_08_ring_check.py` (predicate fixed first, holds): at zero field from one site the two position distributions agree exactly for N = 8 and 12 and differ by 0.92, 0.47 and 0.63 for N = 6, 7 and 10 within 40 steps. So on rings whose size is not a multiple of 4 the step of G9 and the experiment's operator are different walks once the ring is wrapped; the correspondence is with the line, or with such rings before wrapping. Two-component starts need no separate check: the proposition is an identity of operators.

## What the literature already has, and what it does not (read in full, same day)

Cedzich, Rybár, Werner, Alberti, Genske and Werner, arXiv:1302.2081 (7 pages), read in full; the paper is not stored here.

| Statement about the step of G9 with linear gain | Standing |
|---|---|
| ballistic spread for Φ = 2πn/m, with the dispersion relation of W^m (their eq. (7)) | THEIRS, proved; G10 Section 6 already cites it for Table 1 |
| revivals after m or 2m steps with error 2|a|^{m/2} or 2|a|^m (their Theorem 1) | THEIRS, proved; carried to G9's conventions in Z5-07 |
| stability under a change of field: ‖W_Φ^t ψ − W_Φ′^t ψ‖ ≤ (t/2)(t + 2L − 1)|Φ − Φ′| (their eq. (3)) | THEIRS, elementary; not used on this side before today |
| no absolutely continuous spectrum, and hierarchical motion, when the continued-fraction terms grow fast enough | THEIRS, proved |
| localization for Φ/2π of bounded continued-fraction terms | THEIRS, numerical evidence only, stated as such |
| G10 Proposition 6.1 (only the linear gain translates the quasi-momentum exactly) | not in their paper; elementary |
| G10 Proposition 6.2 and the staircases of bounded order | not in their paper |
| G10 Section 7, the averaged ray with the connection, and the first-order bound of Z5-07 | not in their paper, which contains no semiclassical or ray statement; no claim is made here that it is absent from the literature at large (Panati, Spohn and Teufel is the continuous-time analogue; discrete-time adiabatic results were not searched exhaustively) |

Known-answer check of G10 against their eq. (7): `z5_08_ballistic_speed.py` (predicates K0 to K3 fixed first; all hold, exit 0). The root-mean-square speed from the dispersion relation, times 2048, is 1108.37, 520.47, 749.62, 520.47 for Φ = 2π/q, q = 2, 3, 4, 6; the simulated distances at 2048 steps are 1108.37, 520.47, 749.62, 520.47, which round to the values 1108, 520, 750, 520 of G10 Table 1 (column L = 1). The difference in speed is below 8e-7 at 2048 steps and smaller than at 1024 steps; it does not depend on the coin of the one-site start. For odd q the mean square speed is 1 − √(1 − 2^{−q}). The values for q = 3 and q = 6 coincide because adding π to Φ is a gauge change ((−1)^x commutes with the step up to a sign). A first run stopped on a defect of the result writer (a NumPy boolean); no predicate had failed; the partial file was removed and the writer corrected.

Consequence for the map: on the line with a linear gain the long-time behaviour depends discontinuously on Φ (ballistic, hierarchical or apparently localized), so "the classical limit" of this step is a statement at fixed scaled time T = tΦ, as in Z5-07, and not a statement about t → ∞ at fixed Φ. Z5-07's bound and their eq. (3) are consistent: both are finite-time statements.

Comparison with measured data: dropped. Genske et al. and Karski et al. give their measurements as figures (position histograms up to about 20 steps, with decoherence); no tables were found in what was fetched, and reading values off figures would add an uncontrolled error. Recorded as NOT_DONE with this reason.

## Reading, with its limits

1. **OP-09 is answered in one narrow sense.** There is a laboratory system whose idealised step is the step of G9 with a linear gain, exactly, with end-site records as positions of an atom. The identification is of the *form of the operator*; the units, clock and preparation are the laboratory's.
2. **Under that identification the count is contradicted by the reports as read:** the count gives a start-site probability falling monotonically (0.375, 0.273, 0.226, 0.196) and a width growing as the square root of the steps whatever the field; the papers report revivals at 8 and 16 steps for 2π/8, confinement for the golden field, and linear growth at zero field. This rests on the papers' own words, not on their data, which were not extracted.
3. **It explains nothing about why.** The atom is quantum matter. The square is supplied by the laboratory. The experiment also shows the count's signature returning under decoherence, which is the dependence on records that row 7 of the map has no account of.
4. **What it gives the program** is a held-out test bed: statements of G9, G10 and Z5-07 about revival, confinement and ray position are statements about this apparatus, and a prediction that differed from the standard theory of that walk would be testable there. At present the program makes no prediction that differs from that theory, so nothing is tested that the cited theory (Cedzich et al., G10's [1]) does not already cover.

## Open

Read Cedzich et al. and state which results of G9 and G10 on the linear gain are already theirs. Extract the measured values if the published data are available in tabular form. A challenger has not read this note.

## Rerun

```bash
python3 z5_08_electric_walk.py /path/to/new/result.json
```

## Challenger (5 December 2026)

A sub-agent of the director's model family (not independent review), given this note only, with its own programs (`challenger/`; rerun by the director in a fresh directory, both exit 0, identical bytes, sha `a6132871…` and `6929cd83…`). **No kill. Three wounds and three gaps, all taken:**

1. **Proposition: HELD**, including "for every start vector" with the start map Gσ_z (48 random complex starts on 7 sites, 12 fields, 30 ticks, worst 8e-16; without the map the distributions differ by at least 0.62 in L1 in every instance). The map is part of the statement and must not be dropped when the proposition is quoted (it was dropped in the form of candidate ZG2, found by Director G5).
2. **Gap:** "for that start the sign of Φ does not matter" has no step in the proof and is true only for some start spinors: it holds for component 0, component 1 and (1, 1); it fails for (1, ±i)/√2 (L1 1.35) and for a generic complex spinor.
3. **Gap:** equality with the experiment's operator assumes that component 0 moves in the same direction in the experiment's shift as here; with the opposite direction the distribution is the mirror image. The papers' shift direction was not rechecked.
4. **Rings: HELD**, N = 3 to 24: agreement for all times exactly when 4 divides N; otherwise the first difference comes at t = N/2 + 1 (N ≡ 2 mod 4) or t = N + 1 (N odd), never before wrapping, and the spectra differ for every global phase. The values 0.92, 0.47, 0.63 above are the largest single-site differences; in L1 they are 1.83, 1.36, 1.26. The distance should have been named.
5. **Wound (stability estimate):** the form (t/2)(t + 2L − 1)|Φ − Φ′| holds, and is attained, for the ordering with the field first (W = U M); for the ordering with the field last (F S C) it fails at t = 1, L = 0 and needs t + 2L + 1. Which ordering the source's eq. (3) uses was not rechecked; the row of the table is to be read with this caveat.
6. **Wound (convention):** the "root-mean-square width" figures in the table of computed values are second moments about the origin, while E0's 86.32 is a centred variance. Centred widths: golden field 1.97, 1.81, 1.60, 1.98, 2.48; zero field 2.00 to 5.65. The reading is unchanged.
7. **Wound (speeds):** the sentence "the values for q = 3 and q = 6 coincide because adding π to Φ is a gauge change" is incomplete: 2π/6 + π = 2π·(2/3), so it also needs that the speed does not depend on the numerator (true: for odd q the mean square speed is 1 − √(1 − 2^{−q}) for all 19 numerators tested; for even q it is 1 − √(1 − 2^{−q/2})). The revival norms and all four distances at 2048 steps HELD.
8. **Gap:** the "Open" list still asks to read Cedzich et al.; it was read in full on 4 December (table above).

Revival signs differ between the two operators (this step: +1 for even m, −1 for odd m in the forms ‖Π_m + 1‖, ‖Π_2m − 1‖; the literature operator: (−1)^{m/2} and +1); position distributions do not see the sign.

Failed predicates of the challenger are kept in its result files. Not checked by it: the papers themselves, G10 Table 1, N > 24, m > 10.
