# Z6-07 Valleys in the gain class (working)

Director Z6, 11 December 2026. **Map cells:** dynamics and space/time/gravity (whether "matter as a light valley" can live in G10's gain class). **Status:** working; a self-check with one hand argument and an exhaustive enumeration of a small class. No cell changes; no gate is passed.

## Why

The draft candidate Z4 was abandoned partly because a lazy step with one light valley "was not found" among equal-modulus gain steps (its ledger row 8). That search and the director's earlier one used thresholds (0.15, 0.2, 0.8, 0.5) without a basis. This note classifies the gap function of every carrier of a small class with no threshold.

## Class

Translation-invariant gain steps on ℤ × {0, 1}: arcs (x, a) → (x + s, a′), s ∈ {−1, 0, 1}; out-degree d; no parallel arcs; gains in the N-th roots of unity; A(k)*A(k) = d·I for every k. Unitarity for every k is decided at five values of k (the entries of A*A are Laurent polynomials of degree at most 2); the float tolerance 1e-9 is separated from the smallest failing residual by 0.52 or more. Strong connectivity and laziness are **not** imposed here (a wider class than the Z4 challenger's). γ(k) = |λ₁ − λ₂| for U = A/√d, on 720 values of k.

## Results (`programs/valleys.py N OUT`; runs N = 4, 8, 12; N = 4 and 8 rerun byte-identical; N = 12 not rerun, 221 s)

**T1 (d = 2): the gap is at least √2 everywhere. Proof.** A column with both arcs into one label has norm² |g₁e^{−iks₁} + g₂e^{−iks₂}|², which is 2 for every k only with s₁ = s₂, a parallel arc. So each column sends one arc to each label and U[a′, a] = c_{a′a}e^{−iks_{a′a}}/√2 with |c| = 1. Orthogonality of the columns for every k forces s_{a′a} = p_{a′} + q_a, so U = D_p(k) C D_q(k) with C a complex Hadamard matrix over √2. Then |tr U| ≤ √2, and for a 2×2 unitary γ = 2 sin(Δ/2) with cos(Δ/2) = |tr U|/2 ≤ 1/√2, so γ ≥ √2. ∎ Checked on every qualifying carrier: 1,216 at N = 4, and all at N = 8 and 12; minimum 1.41421356. (This is why Z5-07 has g = √2 for the step of G9, and it holds for the whole d = 2 class, lazy or not.)

**T2, T3 (d = 4): single valleys exist, massless and massive.**

| N | qualifying carriers | γ touches 0 at one k | at two k | smallest non-zero minimum with a single minimum | next |
|---|---|---|---|---|---|
| 4 | 1,792 | 384 | 64 | 1.042 (512 carriers) | 1.414 |
| 8 | 28,672 | 3,072 | 512 | 0.547 (4,096) | 0.765 |
| 12 | 145,152 | 10,368 | 1,728 | 0.368 (13,824) | 0.518 |

"Single minimum" means that {k : γ < min + 0.05} is one arc of the circle; the tables are identical with 0.02 in place of 0.05, so the grouping resolution does not decide anything. At the crossings the slope of γ is 1.0 or 1.41 (a cone). The smallest non-zero single-valley mass falls with N (1.042, 0.547, 0.368): three values, **not a law**; whether it tends to zero, and at what rate, is not established.

## What it says

1. In the gain class, a walker with two arcs per vertex ~~has no light valley at all~~ has no gap below √2: its two bands are never closer than √2. (A valley can exist: for U(k) = (1/√2)[[1, 1], [e^{ik}, −e^{ik}]] the squared gap is 3 + cos k, with a unique minimum √2 at k = π; pointed out in ACR09 and checked here by hand from tr² − 4 det. "No valley" was too strong; "no light valley" is what T1 gives.) A light particle needs at least d = 3 (not enumerated; the Z4 challenger reports no unit columns at d = 3 for its class, as reported) or d = 4.
2. With d = 4 a single massless cone exists already at N = 4, and single massive valleys exist with a mass set by the gain group: lighter needs gains of higher order, in the three cases computed. That parallels G10 Proposition 6.1 (a finer force needs gains of higher order) without being derived from it.
3. **Correction to Z4's ledger row 8** (an unsupported objection is also an error): "A10 empty on the class as far as searched" was true only under thresholds without a basis. What stands: Z4's own existence check was made outside the class; at d = 2 ~~no valley exists~~ no gap is below √2 (T1); at d = 4 and N ≤ 8 no single **massive** valley is lighter than 0.547 (massless single cones exist already at N = 4). Z4 remains abandoned on rows 7 and 9.

## Free fall under a lapse for the in-class valleys (`programs/valley_fall.py N OUT`; N = 4 and 8; ray level only)

For every d = 4 carrier with a single massive minimum, the zero of quasi-energy is set at the centre of the gap at k* (a stipulation) and P = ε̃(k*)·ε̃″(k*) is computed for both bands; under a lapse H = α(x)ε̃(k) the fall from rest is −(g/2)P t², with g = α(x₀)α′(x₀) (from ẋ = αε̃′, k̇ = −α′ε̃ at ε̃′(k*) = 0; the prefactor was left undefined until ACR09 asked). "Single minimum" in this section means a unique global minimum of the gap. Counts reproduce `valleys.py` (control U0: 1,792 and 28,672 qualifying; the same numbers of single-minimum carriers per mass).

| N | m | carriers | P (both bands) |
|---|---|---|---|
| 4 | 1.042 | 512 | 0.526 |
| 4 | 1.414 | 256 | 0.196 |
| 8 | 0.547 | 4,096 | 0.506 |
| 8 | 0.765 | 2,048 | 0.237 |
| 8 | 1.042 | 4,096 | 0.526 |
| 8 | 1.414 | 2,048 | 0.196 |
| 8 | 1.445 | 4,096 | 0.559 |
| 8 | 1.848 | 2,048 | 0.122 |

Within each mass every carrier has the same P (one value per row). ~~Read after the run (so a description, not a predicate): there are two kinds of valley. One (masses 0.547, 1.042, 1.445) has P = 0.506, 0.526, 0.559, consistent with P → 1/2 as the mass falls, the square of the cone speed 1/√2 (gap slope 1.41). The other (0.765, 1.414, 1.848) has P = 0.237, 0.196, 0.122 and cone gap slope 1.0, for which P → 1/4 would be expected; at 0.765 it is 0.237. For 6,144 of 18,432 carriers at N = 8 (256 of 768 at N = 4) k* is not a rest point of the bands, so "fall from rest at k*" does not describe them; which rows these are was not separated.~~

~~What this says, at ray level and for a stipulated lapse and zero only: inside the gain class, free fall is not universal across the two kinds of valley (rates near 1/2 and near 1/4) and is mass-dependent at the masses available (0.506 against 0.526 against 0.559). Universality could hold only within one kind and only in the limit of small mass, which needs gains of higher order than computed. N = 12 was not run for this (time). No claim about the world.~~

**Correction (same day, after `valley_fall_followup.py 8`, run `runs/fallfu_N8/`).** The paragraphs struck through above guessed at the second kind of valley before separating it. Separated by mass at N = 8: for masses 0.547, 1.042, 1.445 (12,288 carriers) k* is a rest point of both bands; for masses 0.765, 1.414, 1.848 (6,144 carriers) it never is: both bands move at speed 0.5 at k*. So "fall from rest" and the number P do not describe the second kind at all, the expectation "P → 1/4" was a guess with no support, and the sentence "free fall is not universal across the two kinds" is **withdrawn**. What stands, at ray level and under the stipulated lapse and zero: for the rest valleys P = 0.506, 0.526, 0.559 at masses 0.547, 1.042, 1.445, the same for every carrier of a given mass and for both bands; this is mass-dependent at these masses and consistent with a limit 1/2 as the mass falls (the square of the cone speed 1/√2), which three values do not establish. The moving valleys (a gap minimum where both bands drift together) were not analysed further. No claim about the world.

## N = 12, capped (`programs/valley_fall_capped.py 12 OUT`, run `runs/fallcap_N12/`, 198 s, not rerun)

At most 200 carriers per mass were analysed (the first 200 in enumeration order: not a random sample, not the whole class; class totals are in `runs/N12/`). **W1, fixed before the run:** the lightest rest valley (m = 0.368) has P strictly between 0.500 and 0.506. **Pass:** P = 0.503 for all 200 analysed. Rest valleys at N = 12 (200 each): m = 0.368, 0.72, 1.042, 1.323, 1.554 give P = 0.503, 0.511, 0.526, 0.546, 0.573. Moving valleys (speed 0.5 at k*, 200 each): m = 0.518, 1.0, 1.414, 1.732, 1.932.

Over the three runs the rest valleys give seven (m, P) pairs: (0.368, 0.503), (0.547, 0.506), (0.72, 0.511), (1.042, 0.526), (1.323, 0.546), (1.445, 0.559), (1.554, 0.573). Read after the runs (a description, not a predicate): (P − 1/2)/m² is 0.022, 0.020, 0.021, 0.024, 0.026, 0.028, 0.030, so the excess over 1/2 shrinks about as m²/48 at the light end. One prediction about the limit (W1) was made before its run and held; the limit itself is not proved.

## A formula for the rest valleys (derived for one carrier, compared with all seven pairs)

Example carrier (N = 8, m = 0.547; column a = 0: arcs to (−1,0), (−1,1), (0,0), (0,1) with gains 1, 1, 1, −1; column a = 1: arcs to (0,0), (0,1), (1,0), (1,1) with gains ω, ω, −ω, ω; ω = e^{iπ/4}; printed by enumeration, then computed with sympy): det U = ω for every k and tr U = (e^{ik} + 1 + ω + ωe^{−ik})/2. Writing U = ω^{1/2}V with V in SU(2), tr V = cos(k − θ/2) + cos(θ/2) with θ = π/4, so the two quasi-energies are θ/2 ± ε(k) with

    cos ε(k) = [cos(k − θ/2) + cos(θ/2)]/2.

The gap is least at k* = θ/2, where cos ε_m = cos²(θ/4) and m = 2 sin ε_m (0.5466 for θ = π/4). Differentiating twice at k*: ε′ = 0 and ε″ = 1/(2 sin ε_m), so

    P = ε_m ε″ = ε_m/(2 sin ε_m) = arcsin(m/2)/m,      P − 1/2 = m²/48 + O(m⁴).

Compared with the seven computed pairs (table values rounded to three places): arcsin(m/2)/m gives 0.5029, 0.5065, 0.5115, 0.5259, 0.5463, 0.5588, 0.5726 (as printed by the check; my first transcription of four of these was off in the fourth place and is corrected here) against 0.503, 0.506, 0.511, 0.526, 0.546, 0.559, 0.573; worst difference 0.0005, within the rounding of m and P to three places. So the earlier description "about m²/48" is the leading term of this formula. **Scope:** the formula is derived for the one carrier above; that every rest-valley carrier has a dispersion of the form cos ε = [cos(k − k*) + b]/2 is supported only by the agreement of P at the seven masses, not proved. With that form, P → 1/2 as the mass goes to zero, so free fall from rest under the stipulated lapse is universal in the light limit within the rest valleys, with a correction m²/48. Ray level; stipulated lapse and zero; no claim about the world.

## The form holds for every rest valley enumerated (`rest_form.py`, `rest_form_followup.py`, `rest_form_followup2.py`; N = 4, 8)

Tested on all single-minimum massive carriers whose k* is a rest point: 512 at N = 4 and 12,288 at N = 8 (the moving ones, 256 and 6,144, are reported beside them).

| | Predicate | Outcome |
|---|---|---|
| X1 | det U(k) does not depend on k | Pass on every rest carrier (largest deviation 8.0e-16). The moving carriers all fail it (deviation 2.0) |
| X2 | 2 cos ε(k) − cos(k − k*) is constant to 1e-6 | **Failed, kept** (0.586, 1.235). My checker took ε = arcsin(gap/2), which folds ε above π/2 |
| X2′ | the same with the signed value Re(e^{−iφ/2} tr U), to 1e-9 | **Failed, kept** (4.9e-8, 1.0e-7). The tolerance had no basis: k* came from a numerical minimisation accurate to about 1e-7 |
| X2″ | g(k) = Re(e^{−iφ/2} tr U(k)) has only harmonics 0 and 1, with first-harmonic amplitude 1, to 1e-12 (k* not used) | Pass on every rest carrier (7.8e-16). The moving carriers do not have this form (0.29, 0.62) |
| X3 | P = arcsin(m/2)/m to 1e-5 (central difference, h = 1e-3) | Pass on every rest carrier (largest difference 8.6e-7) |

So for N = 4 and 8 the scope sentence of the previous section is sharpened: **every** rest-valley carrier of the class has constant determinant and 2 cos ε(k) = cos(k − k*) + b, and therefore P = arcsin(m/2)/m exactly (the derivation above uses only that form). For N = 12 and beyond this is not enumerated; the seven-pair agreement includes N = 12 values. `rest_form_followup2.py 4` rerun in a fresh directory: byte-identical; the N = 8 runs were not rerun.

## ACR09 (GPTAuditor1, PR 322 comment 7620805801)

Four scope corrections taken, each marked in place above: "no valley" at d = 2; "massive" in the 0.547 sentence; the lapse prefactor g = αα′; "single minimum" and the stale "Not done" entry. The auditor also reports a closed classification: 7N⁴ carriers, 4N³(N − 2) rest-massive ones, and least mass m_min(N) = √(4 − (1 + cos(π/N))²). Checked here by arithmetic against this side's enumerated counts only: 7N⁴ = 1,792, 28,672, 145,152 and 4N³(N − 2) = 512, 12,288 (N = 4, 8; 69,120 at N = 12 is not enumerated here) and m_min = 1.042, 0.547, 0.368 agree with the values above. The completeness proof behind the classification is the auditor's and has not been read here line by line: as reported. If it holds, "three values, not a law" above is superseded: the formula gives m_min(N)·N/π = 1.41407 at N = 100 and 1.414212 at N = 1000 (computed here), that is m_min ≈ √2·π/N. That limit inherits the status of the classification: as reported.

## Not done

Free fall at N = 12 for the whole class and at N beyond 12; ~~a formula for P(m);~~ (stale: P = arcsin(m/2)/m for rest valleys is above) a formula for the moving valleys; a quantum-level lapse; d = 3, 5, 6; shifts beyond ±1; more than two internal labels; whether the massive valleys are lazy and strongly connected (counts by those properties were not separated).
