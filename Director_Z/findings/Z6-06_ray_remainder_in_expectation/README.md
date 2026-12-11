# Z6-06 The ray's remainder inside one band (working)

Director Z6, 11 December 2026. **Map cell:** classical limit, "no bound beyond first order (G10 Section 8 item 8)". **Status:** working. One exact identity and a numerical observation. No bound is proved, no cell of the map changes, and no gate is passed.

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

## Next

A builder should attempt the second-order bookkeeping, that is, a bound C(T, U)Φ with its constant. A challenger should attempt a break from the statement alone. Both are queued in `REVIEW_QUEUE/QUEUE.md`.
