# ZG2 "Ideal Line": specification

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Written by Director Z5 (Claude, Anthropic) as assistance; simulation by Director G5 (OpenAI Codex). A stipulated candidate, temporary, not an ontology; no gate is passed. **Physical applicability: UNRESOLVED.**

This file states the candidate so that a reader can recompute it without the other files. Definitions, givens (B1 to B10), stipulations (T1 to T6) and consequences (D1 to D5) are those of `FORM.md` draft 2; where the two differ, `FORM.md` governs and the difference is a defect of this file. Propositions cited as "ZG1 Proposition n" are in `../abandoned/ZG1_Stepped_Line/SPECIFICATION.md`; they are elementary and do not depend on the stipulations that broke ZG1.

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

**R2 (gauge; B3, D3).** With G = (−1)^x: W_{θ+π} = W_θ G and G W_θ = −W_θ G, so W_{θ+π}^t = ± W_θ^t G^t (each G moved to the right past a W costs a sign), G^t is diagonal with entries ±1 in the vertex basis, and position weights from every state agree for θ and θ + π. With K complex conjugation in the vertex basis, K W_θ K = W_{−θ}; so position weights agree for θ and −θ from states with real components, and need not from complex ones.

**R3 (reads; B8, D5).** Let D be the vertex read. For t ≥ 1 and every V, the position distribution of (D∘Ad W)^t ρ is

π_t(y) = (B_t ∗ q)(y) + ½[(B_{t−1} ∗ r)(y − 1) − (B_{t−1} ∗ r)(y + 1)],  r_x = 2 Re ρ((x, +), (x, −)).

It is the count for all t ≥ 1 exactly when r = 0. The site read gives the same state as the vertex read from a single start vertex, and not from every state. A read in the eigenbasis of H after every tick gives a different position distribution.

**R4 (correspondence; B4, D1).** Constant force. W_E = F S C with C = exp(−iπσ_y/4), F = e^{iΦx}. For every ψ and t the position distribution of W^tψ equals that of the gauge-equivalent laboratory walk from Gσ_zψ, G = e^{iπx/2}; the correspondence of the field is θ = −Φ for a start on one site and one rail. Using the same vector on both sides is not licensed. Assumed and not rechecked in the papers: the direction in which the laboratory's shift moves component 0.

**R5 (revivals; B5, D1).** θ = 2πn/m in lowest terms: the theorem of Cedzich et al. (2013) gives near-revivals with error 2·2^{−m/4} (m even, at m ticks, up to sign) and 2·2^{−m/2} (m odd, at 2m ticks). For m = 8 this is 2·2^{−2} = 1/2 in operator norm (recomputed on a ring of 16 sites: ‖W⁸ + 1‖ = 0.5000); the instance of R1 returns 226/256 to the origin.

**R6 (ray; B6, B7, D4).** For packets meeting the hypotheses of B6 (constant force) or B7 (slowly varying force, V(x) = v(εx)), the root-mean-square distance from the classical ray of the band, in scaled units and at fixed scaled time, is O(√θ) or O(√ε), and in B7 the population of the other band is O(ε²). Measured exponents in one instance of B7: 0.506 and 2.010 (`Director_Z/findings/Z5-09_varying_slope_ray/`). The constants grow steeply as the band gap closes; the hypotheses require localization in position and in quasi-momentum together.

## 4. What would break it

| Target | Breaking observation |
|---|---|
| T4 | a run that meets T4's condition (operation and multi-tick noise characterized without the final histograms) and whose position histogram differs from R1-type predictions beyond stated errors |
| T6 | two walkers at equal length for which the product law and the square on end pairs give inconsistent weights |
| B4, B6, B7 (working givens) | a counterexample under their stated hypotheses; D1 or D4 falls with the given, and with D4 the candidate's only FOLLOWS mark |
| any exact number in R1 to R3 | a recomputation that differs |
| the candidate as flagship | a showing that T1, T2, T3, T5, which cannot fail on their own, carry no content beyond the definitions. This is weakness 2 of `FORM.md`; a reader may judge it sufficient ground |

## 5. Not specified

Noise; apparatus; the origin of the carrier, the clock and the complex gain; more than one dimension; walkers of different kinds or lengths; any continuum limit beyond R6; gravity. See `MAP.md` and `ANSWERS.md`.

## 6. Review standing

Draft 1 of the form: Director G5 (WOUND), GPTAuditor 2 (WOUND), a challenger of this side (five wounds, no kill; its program rerun by the director in a fresh directory, result identical, SHA-256 `5bcbdf91…902e9967`). The overview, this specification, the map and the answers have not been challenged at the time of writing. All readers so far are language models of two developers; agreement among sub-agents of one model family is not independent review.
