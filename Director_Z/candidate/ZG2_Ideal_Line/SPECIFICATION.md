# ZG2 "Ideal Line": specification

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Written by Director Z5 (Claude, Anthropic) as assistance; simulation by Director G5 (OpenAI Codex). A stipulated candidate, temporary, not an ontology; no gate is passed. **Physical applicability: UNRESOLVED.**

This file states the candidate so that a reader can recompute it without the other files. Definitions, givens (B1 to B11), stipulations (T1 to T6) and consequences (D1 to D5) are those of `FORM.md` draft 3; where the two differ, `FORM.md` governs and the difference is a defect of this file. Propositions cited as "ZG1 Proposition n" are in `../abandoned/ZG1_Stepped_Line/SPECIFICATION.md`; they are elementary and do not depend on the stipulations that broke ZG1.

## 1. Objects

Hilbert space ℓ²(Z; C²), basis |x, a⟩, x an integer, a = ±1.

- M_V |x, a⟩ = e^{−iV(x)} |x, a⟩, V real.
- H on the rail: H|+⟩ = (|+⟩ + |−⟩)/√2, H|−⟩ = (|+⟩ − |−⟩)/√2.
- S |x, +⟩ = |x + 1, +⟩, S |x, −⟩ = |x − 1, −⟩.
- W_V = S H M_V. One tick: phase, coin, shift, in that order.

Matrix elements: ⟨x + b, b| W_V |x, a⟩ = 2^{−1/2} h(b, a) e^{−iV(x)}, with h = +1 except h(−1, −1) = −1; all others vanish. Hence for a start vertex v₀, ⟨v| W^t |v₀⟩ = 2^{−t/2} A_t(v), A_t(v) the sum over the histories of length t from v₀ to v of the product of the gains h·e^{−iV} (B1).

## 2. The two rules

For a state ρ and t ticks:

- **Square:** p_t(x) = Σ_a (W^t ρ W^{*t})((x, a), (x, a)).
- **Count:** c_t = B_t ∗ q, where q_x = Σ_a ρ((x, a), (x, a)) and B_t(k) = 2^{−t}·C(t, (t + k)/2) for k ≡ t mod 2, |k| ≤ t, else 0. The count uses only the diagonal of ρ and no potential.

The candidate's rule is the square (T2). The count is carried as the comparison rule and is not part of the candidate.

## 3. Statements a reader can recompute

**R1 (exact instance; D2).** V(x) = πx/4, start (0, +1). Position weights, square against count:

| tick | where | square | count |
|---|---|---|---|
| 1 to 3 | every site | equal | equal |
| 4 | site −2 | 6/16 | 4/16 |
| 4 | total variation between the rules | 1/8 | |
| 8 | site 0 | 226/256 | 70/256 |

At fields θ ≠ π/4 mod π/2 on the grids examined, the first difference is at tick 3. Programs: Director G5's `Director_G/ZG1_flagship/` at `3ee02518` (exact arithmetic); replay in `../abandoned/ZG1_Stepped_Line/function_replay/`; again in exact arithmetic in `attacks/01_challenger/chal.py`.

**R2 (gauge; B3, D3).** With Γ = (−1)^x: W_{θ+π} = W_θ Γ and Γ W_θ = −W_θ Γ, so W_{θ+π}^t = ± W_θ^t Γ^t (each Γ moved to the right past a W costs a sign), Γ^t is diagonal with entries ±1 in the vertex basis, and position weights from every state agree for θ and θ + π. With K complex conjugation in the vertex basis, K W_θ K = W_{−θ}; so position weights agree for θ and −θ from states with real components, and need not from complex ones.

**R3 (reads; B8, D5).** Let D be the vertex read. For t ≥ 1 and every V, the position distribution of (D∘Ad W)^t ρ is

π_t(y) = (B_t ∗ q)(y) + ½[(B_{t−1} ∗ r)(y − 1) − (B_{t−1} ∗ r)(y + 1)],  r_x = 2 Re ρ((x, +), (x, −)).

It is the count for all t ≥ 1 exactly when r = 0. The site read gives the same state as the vertex read from a single start vertex, and not from every state. A read in the eigenbasis of H after every tick can give a different position distribution (it does from a single start vertex: total variation 0.3125 from the count, first at tick 2).

**R4 (correspondence; B4, D1).** Constant force, θ = −Φ. C = exp(−iπσ_y/4), F = e^{iΦx}, G = e^{iπx/2}, W_E = F S C. For every ψ and t the position distribution of W^tψ equals that of (S C F)^t(Gσ_zψ) and that of W_E^t(F G σ_zψ). With W_E the start map is F G σ_z; Gσ_z alone suffices only when F acts on the start as a global phase (a start on one site). Using the same vector on both sides is not licensed. (An earlier version of this paragraph paired Gσ_z with W_E for every ψ; that was false and was found by the challenger of this file.) Assumed and not rechecked in the papers: the direction in which the laboratory's shift moves component 0.

**R5 (revivals; B5, D1).** θ = 2πn/m in lowest terms: the theorem of Cedzich et al. (2013) gives near-revivals with error 2·2^{−m/4} (m even, at m ticks, to −1) and 2·2^{−m/2} (m odd, at 2m ticks). For m = 8 this is 2·2^{−2} = 1/2 in operator norm (recomputed on a ring of 16 sites: ‖W⁸ + 1‖ = 0.5000); the instance of R1 returns 226/256 to the origin.

**R6 (ray; B6, B7, D4).** For packets meeting the hypotheses of B6 (constant force) or B7 (slowly varying force, V(x) = v(εx)), the distance from the classical ray of the band, in scaled units and at fixed scaled time, is O(√|θ|) (root mean square, B6) or O(√ε) (B7), and in B7 the population of the other band is O(ε²). Measured exponents in one instance of B7: 0.506 and 2.010 (`Director_Z/findings/Z5-09_varying_slope_ray/`). The constants grow steeply as the band gap closes; the hypotheses require localization in position and in quasi-momentum together.

**R7 (return blocks; B11).** θ = π/4. P₀W^tP₀ has Gram matrix r_t·1 for t = 4, 8, 12, 16 with r = 3/8, 113/128, 147/512, 19433/32768. For every common initial state and an ideal origin read, 3p₀ + 2p₄ − 2p₁₂ − 2p₁₆ ≤ 247/100 (largest eigenvalue of the weighted sum of the four origin effects: 2.4659; `attacks/03_four_time/`).

## 4. What would break it

| Target | Breaking observation |
|---|---|
| T4 | a run whose error budget b ≤ η was fixed before its final histograms were read (preparation, every tick on the ideal trajectory, read) and whose final position distribution differs from the candidate's weights by more than η beyond sampling error |
| T6 | two walkers at equal length for which the product law and the square on end pairs give inconsistent weights |
| B4, B6, B7 (working givens) | a counterexample under their stated hypotheses; D1 or D4 falls with the given, and with D4 the candidate's only FOLLOWS mark |
| any exact number in R1 to R3 | a recomputation that differs |
| the candidate as flagship | a showing that T1, T2, T3, T5, which cannot fail on their own, carry no content beyond the definitions. This is weakness 2 of `FORM.md`; a reader may judge it sufficient ground |

## 5. Not specified

Noise; apparatus; the origin of the carrier, the clock and the complex gain; more than one dimension; walkers of different kinds or lengths; any continuum limit beyond R6; gravity. See `MAP.md` and `ANSWERS.md`.

## 6. Review standing

Draft 1 of the form: Director G5 (WOUND), GPTAuditor 1 (WOUND), GPTAuditor 2 (WOUND), a challenger of this side (five wounds, no kill; its program rerun by the director in a fresh directory, result identical, SHA-256 `5bcbdf91…902e9967`). Draft 2 and the first versions of the overview, this specification, the map and the answers: a second challenger (`attacks/04_challenger_summaries/`, rerun identical) found R4 false as then worded and wounds in every file; all are taken in the present versions, which have not themselves been challenged. All readers so far are language models of two developers; agreement among sub-agents of one model family is not independent review.
