# Z5-09: the ray under a slowly varying force, first order (5 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance. The theorem and its proof are by GPTAuditor 2 (an OpenAI GPT model, at the principal's direction; ZG1-U02 part B, PR 318 comment 7427756900). This note records the statement, the director's reading of the proof step by step, and an independent numerical check. Working record, not issued. No gate is passed.

**Cell of the map this changes:** Classical limit, "none for a varying slope".

## Statement (as given by the auditor)

On ℓ²(Z; C²) let q = εX, 0 < ε ≤ 1, E = e^{iK}. Let U(k) be a smooth periodic unitary symbol with two rank-one spectral projections P and 1 − P, periodic as labelled, with eigenvalue separation at least g > 0. Let V be real with F = V′ bounded by f and Lipschitz with constant L. W = U e^{−iV(q)}. Let v_± be the band velocities and D = v_+P + v_−(1 − P). For a normalized ψ in the domain of X put b₀ = ‖(1 − P)ψ‖, d₀ = ‖(q − q₀)ψ‖, e₀ = ‖(E − e^{ik₀})ψ‖, and define the ray by k_{j+1} = k_j − εF(q_j), q_{j+1} = q_j + εv_+(k_{j+1}). Then for nε ≤ T, with constants depending on U, V, T only:

- ‖(1 − P)W^nψ‖ ≤ b₀ + C_band(T)·ε;
- ‖(q − q_n)W^nψ‖ + ‖(E − e^{ik_n})W^nψ‖ ≤ C(T)(d₀ + e₀ + b₀ + ε).

For a packet prepared on the band with d₀, e₀ of order √ε: scaled root-mean-square distance from the ray O(√ε) and wrong-band population O(ε²). A constant force is the case F constant. First order only: no connection term, no next order.

## The director's reading of the proof

Each step was rederived by hand from the definitions; conventions (Fourier sign, X = i∂_k) were taken as the auditor's. Not machine-checked. Not sent to a challenger of this side yet.

| Step | Claim | Read |
|---|---|---|
| 1 | M*E^lM = exp(−i[V(q + lε) − V(q)])E^l, hence ‖M*AM − A‖ ≤ εf·L₁(A) and ‖M*AM − A + εF(q)A′‖ ≤ ε²(f² + L)L₂(A)/2, with L_j(A) = Σ|l|^j‖A_l‖ | holds: A′ = Σ il·A_l e^{ilk}; Taylor with Lipschitz derivative and |e^{−iz} − 1 + iz| ≤ z²/2 |
| 2 | ‖[F(q), U]‖ ≤ εL·L₁(U) | holds, same shift argument |
| 3 | O = U*iU′ − D and P′ are off-diagonal in the band basis; U*YU − Y = O and U*ZU − Z = P′ are solvable with Y, Z smooth | holds; same equations as Z5-07 |
| 4 | W*PW = M*PM; W*ZW = M*(Z + P′)M; ‖W*FW − F‖ ≤ εL·L₁(U) | holds (P commutes with U); note ‖Z + P′‖ = ‖Z‖ |
| 5 | B = P + εF(q)Z has W*BW − B = O(ε²), so ‖W^{−n}PW^n − P‖ ≤ 2εf‖Z‖ + nε²C_P | holds: the first-order terms −εFP′ and +εFP′ cancel with F on the left in both |
| 6 | W*qW − q = εM*(U*iU′)M on the domain of X; with Q = q − εY: W*QW − Q = εD + R, ‖R‖ ≤ ε²f(L₁(D) + L₁(Y)) | holds: with U*iU′ = D + O, εM*(D + O)M − ε(M*(Y + O)M − Y) = εM*DM + ε(Y − M*YM) |
| 7 | d̃_{j+1} ≤ d̃_j + εL₁(v_+)e_j + ε‖v_− − v_+‖b_j + ε²(C_q + fL₁(v_+)) | holds: ‖(E^l − z^l)ψ‖ ≤ |l|‖(E − z)ψ‖ for unitary E and |z| = 1 |
| 8 | W*EW = M*EM, and e_{j+1} ≤ e_j + εL·d̃_j + ε²L(‖Y‖ + 1/2) | holds: split at e^{ik_j}; |ΔV(q) − εF(q_j)| ≤ ε²L/2 + εL|q − q_j| |
| 9 | discrete Gronwall on d̃ + e with b_j from step 5 | holds |

What the reading does not cover: finiteness and size of the Fourier norms L_j of Y, Z, D, v_+ for a given symbol (finite for analytic symbols; no number was computed); the auditor's own programs (NOT_INSPECTED, not deposited); part D (rounding of the phase to a finite order), read and not rederived.

## Independent numerical check

`z5_09_varying_slope.py` (this side's own implementation; band projector by numerical diagonalization; predicates V0 to V4 fixed before the run; all hold, exit 0; result `z5_09_varying_slope_result.json`). Instance: Director G5's contract, V(q) = q + (1 − cos q)/4, k₀ = 0.3, lapse 1.

| ticks n = 1/ε | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| RMS from the ray / √ε | 0.716 | 0.706 | 0.701 | 0.698 | 0.697 | 0.697 | 0.696 |
| wrong-band population / ε² | 0.141 | 0.138 | 0.136 | 0.135 | 0.135 | 0.135 | 0.135 |

Fitted exponents 0.506 and 2.010. The four values of the root-mean-square distance that G5 published (0.179003, 0.124745, 0.087590, 0.061723) are reproduced to 4.2e-7 or better by code that shares nothing with G5's. This also supplies the second implementation of the packet layer that the replay record of ZG1 said was missing.

## Standing and limits

- A proof by a language model, read step by step by a second language model of another developer, with matching numerics from two independent programs on one instance. No person other than the principal has read it. Not issued.
- First order. The measured constant 0.70·√ε is essentially the initial width; the theorem does not resolve the curvature-induced shift of the mean (G5 measured −0.0058 at n = 128, well inside the width).
- Needs a gap, smooth symbol, periodic band labels, F bounded and Lipschitz. Nothing for band crossings, for forces that are not slow, or for long times (T fixed).
- Reported by the auditor and not read here: Cedzich and Werner (2021) prove, for the constant-field walk, no absolutely continuous spectrum for irrational fields and localization for almost all of them. That concerns t → ∞ at fixed field and is a different question from this one.
- Naming: the simulating director is Director G5 (principal's correction, 5 December 2026); the program's docstring, written before the correction, says G4 and is left as run.

## Challenger (5 December 2026)

A sub-agent of the director's model family (not independent review), given this note only, deriving the nine steps in its own convention (ψ̂(k) = Σψ(x)e^{−ikx}, X = i∂_k, v = i·conj(λ)λ′) and writing its own programs (`challenger/`). **No kill. The statement and all nine steps HELD.** Taken into this note:

- **Wound (summary sentence).** "O(ε²)" and "O(√ε)" hide constants that grow steeply as the gap closes: ‖Z‖ = 0.50, 11.2, 625 for gaps 1.41, 0.30, 0.04. At gap 0.04 the wrong-band population divided by ε² rose from 248 to 2.5e5 between ε = 1/16 and 1/1024 and turned down only at 1/2048; the distance divided by √ε rose from 4.6 to 17.3 and then fell. This agrees with the theorem and means the rate is not visible until ε is far below about the square of the gap. For the Hadamard step the gap is √2 and the rates are visible from ε = 1/16.
- **Gaps in the statement as recorded above.** (i) The sign convention for v_± belongs in the statement: with the opposite Fourier convention the ray is reversed. (ii) "Wrong-band population O(ε²)" needs b₀ = O(ε); "prepared on the band" is to be read as b₀ = 0. (iii) The hypothesis ε ≤ 1 is not used. (iv) Step 5 needs the norm form ‖(1 − P)W^nψ‖ ≤ b₀ + ‖W^{−n}PW^n − P‖. (v) The table's step 6 named an undefined A_v; corrected above.
- **Computed by the challenger:** 10 of 12 instances satisfy the hypotheses; on the 9 with gap at least 0.30 (two symbols; five potentials, including Lipschitz constant 80, a force that changes sign, and a kinked force) no growth at small ε; the Hadamard row agrees with the table above to 3e-3.
- **Rerun by the director:** `chal.py run1.json` in a fresh directory, exit 0, identical bytes (sha `975f8ff6…`). **`chal2.py` (one-step increments with the right and the wrong sign) was NOT reproduced:** in a fresh directory it stops with "refuse to overwrite", and the challenger's folder holds its printed output (`run2.out`) and no result file. Its findings are therefore the challenger's claim only; the auditor reported the same sign check independently.
- Not checked by anyone here: b₀ > 0; T other than 1; the explicit constants against the Fourier norms; part D; no Lean.
