# Z6-06 The ray's remainder inside one band (working)

Director Z6, 11 December 2026. **Map cell:** classical limit, "no bound beyond first order (G10 Section 8 item 8)". **Status:** working. One exact identity, a numerical observation, and (later the same day) a proof reported by a builder, read here once; see the Builder section. ~~No bound is proved,~~ no cell of the map changes, and no gate is passed.

## Question

[Z5-07](../Z5-07_ray_bound_linear_gain/README.md) proves an operator identity for a two-band step W = U M with a gap and a linear gain:

    W^{−t} X W^t − X = S_t^+(K) P_+(K) + S_t^−(K) P_−(K) + R_t(K),   with ‖R_t‖ ≤ C(T) for tΦ ≤ T.

So the remainder is O(1) sites against a ray of length O(T/Φ). Z5-07 observes sup ‖R_t‖ ≈ 2√2 at every period for the step of G9, so the operator remainder does not shrink as Φ → 0. That is checked again here as P4: sup ‖R_t‖ is 2.08 at n = 256 to 2048 for T = 2.

The question is whether the part of R_t inside one band also stays O(1). That part is what the mean position of a packet that starts in one band sees.

## An exact reduction

Z5-07 Step 0 shows that W^{−t} X W^t − X is multiplication by the 2×2 matrix G_t(k) = Σ_{s=1}^t Π_{s−1}* V(k_s) Π_{s−1}, where V = U* i U′, k_s = k − sΦ, and Π_s = U(k_s)⋯U(k_1). Suppose ψ̂(k) = φ(k) u_a(k) lies in band a. Then

    ⟨X_t⟩ − ⟨X_0⟩ − ∫ |φ|² S_t^a dk/2π = ∫ |φ(k)|² ρ^a_t(k) dk/2π,      ρ^a_t(k) = tr(P_a(k) G_t(k)) − S_t^a(k).

So the question is about a pointwise quantity that does not depend on the gauge: is sup_k |ρ^a_t(k)| small?

Three facts follow, each with a short proof:
- **The band velocity is a trace.** v_a = tr(P_a V). Suppose U u = λ u and λ = e^{−iω}. Then ⟨u|U*U′u⟩ = λ̄⟨u|U′u⟩, and differentiating U u = λ u gives ⟨u|U′u⟩ = λ′. Hence i λ̄ λ′ = ω′.
- **The two bands are opposite.** ρ^+_t + ρ^−_t = tr G_t − S_t^+ − S_t^− = 0, because tr G_t = Σ_s tr V(k_s).
- **A Berry-connection form.** Let w_t(k) = Π_t(k) u_a(k) and A(k) = ⟨u_a|i∂_k u_a⟩. The product rule gives ⟨u_a|G_t u_a⟩ = ⟨w_t|i∂_k w_t⟩ − A(k).

**Heuristic, not a proof.** Suppose w_t were exactly the adiabatic vector e^{−iΣω_a(k_s)} e^{iγ_t(k)} u_a(k_t), with γ_t the phase of parallel transport from k to k_t. Then ⟨w_t|i∂_k w_t⟩ = S_t^a − (A(k_t) − A(k)) + A(k_t) = S_t^a + A(k). That makes ρ^a_t = 0 exactly: the connection terms cancel at the adiabatic order.

The leaked amplitude is β_t u_{−a}(k_t), with |β_t| = O(Φ). Its k-derivative ∂_kβ_t is O(1), because its phase carries Σ(ω_+ − ω_−). That large derivative meets ⟨u_a|u_{−a}⟩ = 0. This suggests a remainder of O(Φ), but the bookkeeping of the second-order terms is not done.

In one dimension there is no Berry curvature to give an anomalous velocity. Xiao, Chang and Niu, Rev. Mod. Phys. 82, 1959 (2010), arXiv:0907.2021, is the standard review of that semiclassical theory. Only its abstract was read here (fetched 11 December 2026). The velocity formula it contains is NOT_INSPECTED, and whether a correction or erratum exists was not looked for.

## Results

Programs are in `programs/` and result files in `runs/`. Each program refuses to overwrite its result file. All four programs were rerun in fresh directories, and each rerun is byte-identical to the original (SHA-256 2049734…, 1f3abf6…, 30cdb77…, 33add64…). The command line is `python3 programs/<name>.py <out>` with no other argument.

**`check_remainder.py`** checks Gaussian packets on a ring of N sites, with Φ = 2π/N and T = 2.

| | Predicate | Outcome |
|---|---|---|
| E1 | Exactness control and margin to the ring's cut | **Failed, kept.** numpy's eigenvector gauge jumps near k = π/2, so the k0 = 1.5 packet was not localized (margin 0). The docstring's "any gauge" was wrong: the gauge chooses the state. See `runs/run1/FAILURE_NOTE.txt`. |
| E2 | m(2N)/m(N) ≤ 0.6 | Failed only through the k0 = 1.5 rows (0.966, 0.983), which are not about the question. k0 = 0 and 0.7 give 0.4997 to 0.5052. |

**`check_remainder_followup.py`** repeats this with an analytic smooth gauge.

| | Predicate | Outcome |
|---|---|---|
| E0, E1′ | Controls: eigenvector residual < 1e-13; norm and band weight to 1e-12; margin ≥ 40 sites | Pass. The least margin is 54. |
| E2′ | k0 ∈ {0, 0.7, 1.5, 2.5}, N = 320 to 2560, all 12 halvings ≤ 0.6 | Pass. Ratios lie between 0.4946 and 0.5065. m/Φ lies between 0.19 and 1.03. |
| E4 (reported) | m/Φ at width σ_k = 0.05, 0.1, 0.2 | 0.323, 0.327, 0.340 |
| E5 (reported) | numpy gauge against smooth gauge at k0 = 0, 0.7 | Differences ≤ 7.1e-14 |

**`check_pointwise.py`** computes ρ_t(k) directly. It uses 64 values of k, n = 256 to 2048 and T = 2. The families are the step of G9 (A); U = S(k)C with a Haar coin C (B, 6 admitted out of 6 drawn); and U = S(k)C₁S(k)C₂ (C, 4 admitted out of 4 drawn). A symbol is admitted if its gap is at least 0.3 on 4096 points and its band labels return to themselves around the circle.

| | Predicate | Outcome |
|---|---|---|
| P0 | tr(P_+V) = cos k/√(1+cos²k) | **Failed, kept.** The start rule "larger np.angle" picks the − band at k = 0 (value 1.41421 = 2v_+(0)). The same rule made P2 and P3 test, at each starting k, whichever band it picked. See `runs/pointwise_run1/FAILURE_NOTE.txt`. |
| P1 | Ring values equal Σ_j w_j ρ_t(k_j) to 1e-8 | Pass (2.5e-12). This checks the reduction above against the ring computation. |
| P2, P3 | Halving ratio ≤ 0.6 for the band each start rule picked | Pass |
| P4 | sup ‖R_t‖ does not shrink (ratio ≥ 0.9) | Pass. 2.080, 2.055, 2.077, 2.090; ratios 0.988, 1.011, 1.006 |

**`check_pointwise_followup.py`** follows both bands from every starting k.

| | Predicate | Outcome |
|---|---|---|
| P0′ | Label fixed by λ(0) nearest 1 | Pass (6.7e-16) |
| P2′, P3′ | Both bands, 11 symbols, 3 halvings each, 66 ratios ≤ 0.6 | Pass. All ratios lie in [0.4747, 0.5242]. |
| P5 | ρ^+ + ρ^− = 0 to 1e-9 at every point | Pass (5.8e-11) |

The coefficient sup|ρ|/Φ at n = 2048 is 1.165 for the step of G9. The six B symbols (gaps 1.98 to 1.12) give 0.30 to 2.70. The four C symbols give 56.2 (gap 0.70), 2.66 (1.11), 3.81 (1.54) and 29.5 (0.63). The coefficient is not a function of the gap alone.

## What this says and does not say

- **Observation.** For 11 gapped two-band symbols, 64 starting quasi-momenta, Φ = 2π/256 to 2π/2048 and every t with tΦ ≤ 2, the band-diagonal remainder sup|ρ^a_t| halves each time Φ halves, while the operator remainder does not. This is a finite set of instances. The conjecture "sup_k |ρ^a_t(k)| ≤ C(T, U) Φ for tΦ ≤ T, for every gapped two-band step" is **UNRESOLVED**.
- **If the conjecture holds,** the mean position of a packet that starts in one band follows the mean of the classical ensemble of rays to O(Φ) sites, uniformly for tΦ ≤ T. The ensemble has initial momenta distributed as |φ|². In the scaled unit Φx this is O(Φ²) against a ray of length O(1). The O(1) operator remainder would then sit entirely in the interband part.
- That would be a next order for the mean only. It is not a bound on the spread of the packet, not a bound for states spread over both bands, and not the bound of G10 (7.1) that G10 Section 8 item 8 asks for. It is stipulated in the same way as Z5-07: a stipulated step, the squared norm assumed, a gap, and a constant force. It reaches no gain of bounded order.
- Sub-agents of this side have not yet challenged it.

## Builder (11 December 2026): a proof, as reported, read here

A builder of this side (pcp-builder, same model family as the director: not independent review), given only `STATEMENT.md`, reports a **proof of the Conjecture** with an explicit constant C(T, U) (cubic in T), under weaker hypotheses (U ∈ C^{1,1}; labels need not be periodic). The proof is copied in [builder/attempt1/PROOF_AS_REPORTED.md](builder/attempt1/PROOF_AS_REPORTED.md). Its mechanism: the leaked amplitude β_s is Φ c α_s (adiabatic following) plus a remainder γ_s = O(Φ); the cross term of the following part vanishes exactly because f c̄ = −i|M_ba|² is purely imaginary (the absence of an anomalous velocity in one dimension); the remainder's cross terms oscillate with the gap and are summed by parts.

Readback by the director:
- Step 6 checked by hand: (1 − λ̄_aλ_b)λ̄_b = λ̄_b − λ̄_a, so f c̄ = i|M|²(λ̄_b − λ̄_a)/(λ̄_a − λ̄_b) = −i|M|². The builder's Lean file `Z606Cancel.lean` rebuilt here in Lean 4.12 with Mathlib (exit 0; axioms propext, Classical.choice, Quot.sound). Formal hypotheses: λ_a ≠ λ_b and λ̄_bλ_b = 1, which is the step's form.
- `check_lemmas.py run1_T2.txt 2.0` rerun in a fresh directory: exit 0, byte-identical to the builder's file. 5 of 5 symbols qualified (gap > 0.25); predicates P0 to P6 had 0 failures; the measured |ρ| is 3e-5 to 1.25e-3 of the proved bound (the constant is loose).
- Steps 0 to 5 and 7 to 10 were **read, not re-derived** by the director. The builder reports one failed Lean run (a goal left open, fixed) and no failed numerical predicate.

**Disposition:** the Conjecture is SUPPORTED_IN_SCOPE as a theorem with a proof read once, pending the challenger's report and a re-derivation of steps 4 to 8 by a second reader. Not claimed: a bound uniform in T (the builder's T = 6 data suggest it; conjecture), the n-band case.

## Challenger (11 December 2026): not broken; two wording gaps

A challenger of this side (pcp-challenger, same model family; not independent review), given only `STATEMENT.md`, reports **not broken**. Its control was answered (v_+(0) = 1/√2; the gap √2 is attained at k = ±π/2, not at 0); its own first control predicate failed on a labelling of its own and is kept. 16 symbols, all qualifying (gap > 0 on 2^15 points, labels periodic); facts (i) to (iii) confirmed analytically and on 200 k per symbol; T = 2, 10, 20, Φ = 2π/N and 0.618·2π/N.
- The halving predicate failed in 11 of 96 runs, all for two small-gap symbols (gap 0.06 and 0.139) at N ≤ 2048, where sup|ρ| grows like t|v_+ − v_−| (diabatic regime). At larger N (to 2^17) the ratios settle at 0.43 to 0.49: C(T, U) grows roughly like g^{−4} across three rotation symbols and mildly with T (1.17, 1.49, 1.49 at T = 2, 10, 20 for the example). That is growth of the constant, not a break. It agrees with the builder's threshold Φ0 = g/(4K1), with K1 ≤ sup‖U′‖/g, below which the proof applies.
- A direct position-space simulation reproduces the Consequence: D/Φ ≈ 0.19 to 0.22, halving ratios 0.501 and 0.493.
- **Wording gaps in STATEMENT.md's Consequence**, accepted: (a) ∫|φ|² dk/2π = 1 is not stated (otherwise the error is O(Φ‖φ‖²)); (b) φu_a must be in the domain of X (φ differentiable, u_a smooth and periodic, always possible on the circle). STATEMENT.md is left as sent; the Consequence is to be read with (a) and (b).
- Readback by the director: `sim.py sim_result.txt` and `facts.py` rerun in a fresh directory, exit 0, both byte-identical to the challenger's files. `conj.py`, `smallgap.py`, `smallgap2.py` not rerun (as reported).

**Disposition after both reports:** the band-diagonal bound sup_k|ρ^a_t(k)| ≤ C(T, U)Φ for tΦ ≤ T is SUPPORTED_IN_SCOPE: a proof read once by the director (step 6 by hand and Lean; the rest read, not re-derived), a challenger that did not break the statement, both of the director's model family. The proof itself has not yet been sent to a challenger.

## Proof challenger (11 December 2026): stopped by the usage limit; its checks are on file

A challenger given STATEMENT.md and PROOF_AS_REPORTED.md only ran two programs (`proof_challenger/attempt1/check.py`, `check2.py`): 10 symbols (the example, 3 and 5 of the form S(k)C and S C S C₂; all tried qualified), Φ/Φ0 from 1 down to 1/128, every stated bound of steps 2 to 9 measured against its constant, no failed predicate; the two bounds at ratio 1 (|c| ≤ K1/g, |O_xy| ≤ K1Φ) are sharp. Worst |ρ|/(Cb Φ) = 1.5e-3. Its notes say the steps were checked by hand before the runs, but the session ended on the account's limit before a report was written, so that hand check is **not on file**. Readback: `check.py run1_seed1.txt 1` rerun here, byte-identical; `check2.py` not rerun. The disposition above is unchanged.

## Re-derivation by the director (11 December 2026, later)

Steps 2 to 8 of the builder's proof were re-derived by hand here for their structure (identities, the vanishing first-order term, the recursions); the numerical constants (C1, L_c, L_f, L_m, L_H, Cb) were **not** re-derived and rest on the builder's text and on the two programs that measured every bound against them.
- Step 2: ⟨u|U = λ⟨u| gives ⟨u_x(k_s)|w_{s−1}⟩ = λ̄_x ξ_x(s); expanding ⟨w_{s−1}|V|w_{s−1}⟩ in that basis, the diagonal is |α|²v_a + |β|²v_b and, with |α|² + |β|² = 1, leaves |β|²(v_b − v_a) after v_a is subtracted; the (b, a) term is λ_bβ̄ λ̄_aα V_ba = f αβ̄ and the (a, b) term is its conjugate. (E1) holds.
- Step 3: ⟨u_b|U′u_a⟩ = (λ_a − λ_b)⟨u_b|u_a′⟩ (differentiate U u_a = λ_a u_a and apply ⟨u_b|), so V_ba = iλ̄_b(λ_a − λ_b)M_ba and f = i(1 − λ̄_aλ_b)M_ba.
- Steps 4, 5: with k_{s−1} = k_s + Φ, ξ_x(s) = λ_x Σ_y O_xy ξ_y(s−1). In γ_s = β_s − Φc_sα_s the coefficient of α_{s−1} at order Φ is Φ[λ_bM_ba − c(λ_a − λ_b)], zero for c = λ_bM_ba/(λ_a − λ_b). Since |λ_bO_bb| ≤ 1 the errors add: |γ_s| = O(Φ) for sΦ ≤ T.
- Step 6: by hand and Lean (above).
- Step 7: ζ_s = α_sγ̄_s = m_sζ_{s−1} + O(Φ²) with m = λ_aλ̄_bO_aaŌ_bb, and |1 − m| ≥ |λ_b − λ_a| − |1 − O_aaŌ_bb| ≥ g − 2K1Φ.
- Step 8: f_{s−1}ζ_{s−1} = H_s(ζ_s − ζ_{s−1} − ε_s) with H_s = f_{s−1}/(m_s − 1); Abel summation leaves boundary terms O(Φ), a sum of |H_{s+1} − H_s||ζ_s| = O(Φ²) over t ≤ T/Φ terms, and Σ|H_sε_s| = O(Φ). The index shift between Σ f_sζ_s (s = 1..t) and Σ f_{s−1}ζ_{s−1} costs two boundary terms, which the builder's bound includes.

**Disposition, updated:** SUPPORTED_IN_SCOPE as a theorem "sup_k|ρ^a_t(k)| ≤ C(T, U)Φ for tΦ ≤ T and Φ ≤ g/(4K1)" with the structure of the proof read twice (builder; director) and every bound measured by two programs of separate sub-agents; the explicit value of C is as reported. All readers are of one model family.

## Next

A challenger on the builder's proof (steps 4 to 8), from PROOF_AS_REPORTED.md alone. Then a builder should attempt the second-order bookkeeping, that is, a bound C(T, U)Φ with its constant. A challenger should attempt a break from the statement alone. Both are queued in `REVIEW_QUEUE/QUEUE.md`.


**Boundary case K1 = 0 (11 December 2026, from the ACR08 readback).** The hypothesis Φ ≤ g/(4K1) is empty when K1 = 0. Then the band projectors do not depend on k, the potential does not mix the bands, and ρ = 0: the bound holds with nothing to prove. The statement should be read with "Φ ≤ g/(4K1) when K1 > 0".
