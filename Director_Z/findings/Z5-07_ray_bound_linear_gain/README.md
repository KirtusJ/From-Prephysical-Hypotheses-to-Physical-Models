# Z5-07: An error bound for the position of a ray under a linear gain

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026. **Status: working finding, not issued; challenged once and corrected (see the end).** No gate is passed. This bears on the classical-limit row of [the map](../Z5-04_where_the_ontology_stands/README.md), whose "missing" column reads "no error bound".

## What it is and is not

G10 Section 7 ends: "No corresponding bound is proved here for the step of this paper." This note proves one, at first order, for the linear gain. It is ordinary adiabatic theory for a stipulated two-band step, written out in elementary form. It derives nothing from prephysical structure, it does not choose between count and square (it assumes the squared norm), and it does not reach gains of bounded order: by G10 Proposition 6.1 a linear gain with Φ = 2π/n needs gains of order n, so the limit Φ → 0 needs gains of unbounded order.

The method was prompted by Director G5's smooth-force estimate (continuous time, one band), checked in `../../cross_review/G5_PSH01_review/`. The statement and proof here are for discrete time and two bands and do not use that estimate.

## Setting

Let U(k) be a 2×2 unitary matrix, twice continuously differentiable and 2π-periodic in k, with eigenvalues λ_a(k) = e^{−iω_a(k)}, a = ±, and **gap** g = min_k |λ_+(k) − λ_−(k)| > 0. Let P_a(k) be the spectral projections and v_a = ω_a′. On ℓ²(ℤ) ⊗ ℂ², with ψ̂(k) = Σ_x e^{−ikx} ψ(x), let U act by multiplication by U(k), let X be the position, and let M be the multiplication by e^{−iΦx}. The step is W = U M, with Φ ≥ 0 (for Φ < 0 every Φ in the bounds below is to be read as |Φ|, and tΦ ≤ T as t|Φ| ≤ T). The labels ± are assumed to be 2π-periodic in k (no exchange of the two bands around the circle), so that P_±(K) are operators on ℓ²(ℤ) ⊗ ℂ². Then (Wf)^(k) = U(k) f̂(k + Φ) and X = i∂_k.

For the step of G9 (6.1), U(k) = 2^{−1/2} [[e^{−ik}, e^{−ik}], [e^{ik}, −e^{ik}]], ω_+ = ω = arcsin(sin k/√2), ω_− = π − ω, v_± = ±cos k/√(1 + cos² k), and g = √2.

Write V(k) = U(k)* i U′(k), k_s = k − sΦ, U_s = U(k_s), Π_s = U_s ⋯ U_1, Π_0 = 1.

## Statement

**Theorem.** For every t ≥ 1,

    W^{−t} X W^t − X = S_t^+(K) P_+(K) + S_t^−(K) P_−(K) + R_t(K),      S_t^a(k) = Σ_{s=1}^t v_a(k − sΦ),

where K is the quasi-momentum and R_t(k) is a 2×2 matrix with

    ‖R_t(k)‖ ≤ 2‖Y‖ + (t−1)Φ‖Y′‖ + Σ_{s=1}^t |v_+ − v_−|(k_s) · ( q(s−1) + Φ‖P′‖ ),
    q(s) = Φ( 2‖Z‖ + (s−1)Φ‖Z′‖ ) + sΦ²‖P″‖/2  for s ≥ 1,   q(0) = 0.

Here ‖·‖ on the right are suprema over k; P = P_+; Y(k) and Z(k) are the off-diagonal solutions of U*YU − Y = V − Σ_a v_a P_a and U*ZU − Z = P′, which exist with ‖Y‖ ≤ ‖V − Σ v_a P_a‖/g′ and ‖Z‖ ≤ ‖P′‖/g′, g′ = min_k |λ_+ \bar λ_− − 1| = g.

In particular, for tΦ ≤ T the right side is at most a constant C(T) that does not depend on Φ.

**Corollary (position of a packet).** Let U be three times continuously differentiable (so that v_+″ exists). If ‖ψ‖ = 1, Xψ is in ℓ² and P_+(K)ψ = ψ, then for tΦ ≤ T

    ‖(X_t − x_0 − S_t^+(k_0)) ψ‖ ≤ ‖(X − x_0)ψ‖ + sup|∂_k S_t^+| · ‖(K − k_0)ψ‖ + C(T),

and sup|∂_k S_t^+| ≤ 2 sup|v_+|/Φ + T sup|v_+″|/2. With a packet of width √Φ in k and 1/√Φ in position, the root-mean-square distance of the position from the ray x_0 + S_t^+(k_0), in the scaled unit Φx, is O(√Φ) uniformly for tΦ ≤ T. The ray is the discrete orbit k_s = k_{s−1} − Φ, x_s = x_{s−1} + v_+(k_s); it differs from the solution of k̇ = −Φ, ẋ = v_+(k) at integer times by at most T sup|v_+′|/2 sites (0.71 site for the step of G9 at k_0 = 0, T = 3), which is of the order of the remainder and O(Φ) in the scaled unit.

## Proof

*Step 0 (the identity).* W^t = Π̃_t(K) T^t with T f̂(k) = f̂(k + Φ) and Π̃_t(k) = U(k)U(k+Φ)⋯U(k+(t−1)Φ). T is a translation in k and commutes with X = i∂_k, and T^{−t} G(K) T^t = G(K − tΦ) for a multiplier G, so W^{−t}XW^t − X = T^{−t} [Π̃_t* i ∂_k Π̃_t] T^t, which is the multiplication by G_t(k) = Π_t* i ∂_k Π_t with Π_t = U(k−tΦ)⋯U(k−Φ). By the product rule G_t = Σ_{s=1}^t Π_{s−1}* V(k_s) Π_{s−1}.

*Step 1 (diagonal part of V).* From U = Σ λ_a P_a, V = Σ_a v_a P_a + O with O = i Σ_{a,b} \bar λ_b λ_a P_b P_a′. Since P_a P_a′ P_a = 0 and P_−′ = −P_+′, O has no diagonal blocks.

*Step 2 (the off-diagonal part sums to a bounded quantity).* An off-diagonal matrix O is U*YU − Y for the off-diagonal Y with blocks P_a Y P_b = P_a O P_b /(\bar λ_a λ_b − 1). Then Π_{s−1}* O_s Π_{s−1} = Π_s* Y_s Π_s − Π_{s−1}* Y_s Π_{s−1}, and summing,

    Σ_{s=1}^t Π_{s−1}* O_s Π_{s−1} = Π_t* Y_t Π_t − Y_1 + Σ_{s=1}^{t−1} Π_s* (Y_s − Y_{s+1}) Π_s,

of norm at most 2‖Y‖ + (t−1)Φ‖Y′‖.

*Step 3 (the band is kept).* Let Q_s = Π_s* P(k_s) Π_s − P(k). Since P(k_s) commutes with U_s, Q_s − Q_{s−1} = Π_{s−1}* (P(k_s) − P(k_{s−1})) Π_{s−1}, and P(k_s) − P(k_{s−1}) = −Φ P′(k_s) + E_s with ‖E_s‖ ≤ Φ²‖P″‖/2. P′ is off-diagonal, so Step 2 applies with Z in place of Y: ‖Q_s‖ ≤ q(s).

*Step 4.* The diagonal part of V(k_s) is v_−(k_s) + (v_+ − v_−)(k_s) P(k_s), and Π_{s−1}* P(k_s) Π_{s−1} = P(k) + Q_{s−1} + Π_{s−1}* (P(k_s) − P(k_{s−1})) Π_{s−1}, the last term of norm at most Φ‖P′‖. Summing over s gives the main term and the third part of the bound. ∎

*Corollary.* Apply the theorem to ψ and use the triangle inequality with S_t^+(K) − S_t^+(k_0); the bound on ∂_k S_t^+ compares Σ_{s=1}^t v_+′(k − sΦ) with (1/Φ)∫ v_+′ over [k − tΦ, k], which equals (v_+(k) − v_+(k − tΦ))/Φ; each term differs from its cell average by at most Φ sup|v_+″|/2.

## Check

`z5_07_ray_bound.py OUTFILE` (predicates in the docstring before the first run; result `z5_07_ray_bound_result.json`, SHA-256 `8f9e5e52…6c221`; two runs in fresh directories identical apart from the recorded path; NumPy 2.5.3).

| Predicate | Outcome |
|---|---|
| H: gap positive on the grid | holds, g = 1.41421 |
| C0: free step, ‖R_t‖ ≤ 2‖Y‖ | holds (1.41395 against 1.41435) |
| A1: both telescoping identities to 1e-9 | hold; largest defect 1.9e-13 |
| A2: ‖R_t(k)‖ ≤ bound, periods 64 to 4096, 48 values of k, all t up to one period | holds; sup ‖R_t‖ between 2.80 and 2.86 at every period; the bound at one period is 35.2 to 35.9; least margin 0.001, at small t |
| B1: on the lattice, ‖(W^{−t}XW^t − X − S_t^+(K))ψ‖ ≤ sup‖R‖ for a packet on the + branch | holds: 1.19 to 1.46 at a quarter and half period, periods 64, 256, 1024 |
| **B2: control, a packet with both branches must violate B1** | **FAILED as fixed.** It violates at a quarter and half period (14 to 292 against 2.83) and does not at a full period, where the defect is 0.0000 for both packets |

**The failed predicate is kept.** Its cause is a defect of the control and it says something true: over a full period Σ_s v_a(k − sΦ) returns to (nearly) zero on both branches, so the two predictions coincide there and the mixed packet cannot be told from a pure one by this quantity. The observed defect of 0.0000 at a full period (0.0007 at period 64) is far inside the bound and is not explained by the theorem; it is the revival of a rational field (Cedzich et al., cited in G10 as [1]) and is left as an observation.

Reported, not predicates: sup ‖R_t‖ ≈ 2√2 at every period, so the constant of the theorem is conservative by a factor of about 12. Φ times the root-mean-square distance from the ray through k_0 at a quarter period is 0.208, 0.088, 0.042 for periods 64, 256, 1024, a factor of about 2.2 for each factor 4 in Φ, as the rate √Φ predicts.

## The full-period observation, explained (added the same day)

The defect of 0.0000 at a full period is a published theorem and not an observation of this note. C. Cedzich, T. Rybár, A. H. Werner, A. Alberti, M. Genske and R. F. Werner, "Propagation and spectral properties of quantum walks in electric fields" (arXiv:1302.2081, fetched 4 December 2026, read for its abstract, its table of regimes and its Theorem 1; not read in full) prove a revival relation for Φ = 2πn/m. Carried to the step of G9 by the equivalence of [Z5-08](../Z5-08_electric_walk_correspondence/README.md), which brings a factor i per step, it reads: for m even, sup_k ‖Π_m(k) + 1‖ = 2·2^{−m/4}; for m odd, sup_k ‖Π_{2m}(k) − 1‖ = 2·2^{−m/2}. Checked for m = 3, 4, 5, 6, 7, 8, 16, 32, 64 (`z5_07_revival_check_v2.py`, relative error below 6e-11). **Version 1 of that check failed and is kept** (`z5_07_revival_check_v1_FAILED.json`): it used the paper's sign without the factor i^m, and asked a 400-point grid for nine digits of a supremum.

Consequence for this note: the theorem above is a statement on times up to T/Φ with a constant of order one; at a full period of a rational field the true error is exponentially small in the period, which the theorem does not see. A keyword search of that paper finds no adiabatic or ray estimate, so the theorem here is not taken from it; that is a search, not a reading.

## Scope and what is open

- Linear gain only: a constant force. A gain with slowly varying slope is not covered; that is the analogue of Director G5's smooth-force estimate and needs a different argument, since M no longer acts as a translation in k.
- First order only: the remainder absorbs the connection term of G10 (7.1). The observed sup ‖R_t‖ is 1.4 to 2.9 sites for the step of G9; the proved constant is larger and grows with T and with the inverse gap (for the step of G9, C(0.5) = 3.19, C(1) = 5.72, C(3) = 23.3 by the challenger's computation; about 35 at T = 2π here; about 4200 at T = 1 for a coin with gap 0.10). The criterion of 0.02 site of G9 is not reached by this theorem. G10 Section 8 item (8), "an error bound for (7.1)", asks for the next order, with the connection kept; it stays open.
- Two bands with a gap. The step of G9 has g = √2. Nothing is claimed for steps with band crossings.
- Gains of bounded order remain as in the map: C1, C1b and E1 failed, and this note does not bear on them.
- Challenged once (below). Step 2's telescoping identity is machine-checked in any additive commutative group (`lean/Z507Telescope.lean`, Lean 4.12.0 with Mathlib, exit 0, axioms `propext`, `Classical.choice`, `Quot.sound`). Not done: symbols that are C² and not analytic; t above 4096.

## Challenger (4 December 2026)

A `pcp-challenger` sub-agent, given the Setting, Statement and Proof only, with a control answered first. Same model family as the director: its agreement reduces exposure and is not independent review. Its program was rerun here in a fresh directory: exit 0, result identical to its own except the recorded command line. Files in `challenger/`.

- **Theorem: stands for Φ ≥ 0.** Five gapped symbols (the step of G9, two other coins with gaps 0.59 and 0.10, an exponential symbol, a band-exchange symbol), 1,930,500 instances, no violation; the bound is attained at Φ = 0. Each proof step was checked by hand and numerically, including the direction of the shift and the order of the factors.
- **Defect found in the statement as first written:** Φ ≥ 0 was not stated and the bound used Φ where the proof gives |Φ|. Read literally it failed for Φ < 0 (stated step, Φ = −0.3, t = 10: ‖R‖ = 2.84 against a "bound" of −1.33). Corrected in the Setting.
- **Three hypotheses the Corollary used and did not state:** U three times differentiable; ‖ψ‖ = 1 and Xψ in ℓ²; band labels periodic over 2π (the challenger built a smooth gapped symbol whose bands exchange around the circle, for which P_+(K) is not an operator on the lattice space). Added.
- **One sentence too strong:** "the ray is the solution of k̇ = −Φ, ẋ = v_+(k) sampled at integer times". S_t is the Euler sum and differs from the integral by up to T sup|v_+′|/2 sites (0.705 site in its example). Replaced by the discrete orbit with that difference stated.
- **"The constant is of the order of one site"** was true only of the observed remainder for this step. Replaced by the numbers above.
- When the gap closes the constants grow like g⁻³ and the statement does not become false with finite constants.

Failed predicates kept in the challenger's result: the literal bound for Φ < 0, and "ray = solution of the differential equation".

## Rerun

```bash
python3 z5_07_ray_bound.py /path/to/new/result.json
```

## Addition from GPTAuditor 1 (U1.23 part B, PR 318 comment 7427546401): C² suffices for the packet rate

Recorded as reported; the two quadrature steps were checked by hand here, the auditor's programs were NOT_INSPECTED (not deposited). With h = Φ ≠ 0, t|h| ≤ T, V = sup|v|, L = sup|v′| and J_t(k) = (1/h)∫ from k − th to k of v:

- |S_t(k) − J_t(k)| ≤ t|h|L/2 (each of the t terms is a value of v against its mean over an interval of length |h|);
- |J_t(k) − J_t(k₀)| = (1/|h|)|∫ from k₀ to k of [v(q) − v(q − th)] dq| ≤ 2V|k − k₀|/|h|.

With the operator remainder of the Theorem (which needs Y′, Z′ and P″, hence U ∈ C²) this gives ‖(X_t − x₀ − J_t(k₀))ψ‖ ≤ ‖(X − x₀)ψ‖ + C(T) + TL/2 + (2V/|h|)‖(K − k₀)ψ‖, and so the O(√|h|) rate in scaled units for a packet of width √|h| in k, without v″. The Corollary's hypothesis U ∈ C³ is therefore sufficient and not necessary; the Corollary as stated stands. The auditor's control (a C² symbol with constant projectors and a jump in the third derivative) was not rerun here. Nothing about a varying slope follows.
