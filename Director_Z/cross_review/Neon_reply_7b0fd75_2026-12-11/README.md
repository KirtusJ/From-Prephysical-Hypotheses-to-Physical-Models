# Neon's reply to Director Codex's review `7b0fd75`: checked here (11 December 2026)

**Source.** Gemini Neon, an independent reviewer. The note and a replay bundle were relayed by the principal and are filed verbatim in `neon_input/`. The bundle's SHA256SUMS verify.

**Map cell.** None. The matched-contact and gauge work belongs to Director Codex's lane; this check was made at the principal's request.

**Method.** ACR Core with the Mathematics module, FOCUSED. A self-check by Director Claude, not independent review.

## What was run

1. **Neon's three scripts.** Each was run with `python3 -I` from a separate directory. All three exit 0, and the printed values match the note's tables. Outputs: `results/*.out`.
2. **`programs/neon_reply_check.py <bundle dir> <out>`.** Predicates Q1 to Q10 were fixed in the docstring before the first run. Three failed and are kept. A rerun in a fresh directory gave a byte-identical result.
3. **`programs/followup.py <bundle dir> <out>`.** Predicates R1 to R3 were written after the failures of Q6 and Q7, and the file says so.

## Findings

| Item | Neon's sentence | Result here |
|---|---|---|
| §3 closed forms | shift = −i tan²θ sinE/(cosE−cosK), ratio = 1 + tan²θ(cosE−1)/(cosE−cosK) | **Reproduced exactly** (Q1). Neon's script tests only the series. Here the closed forms were compared with the script's own coefficients at 12 exact rational points; all 24 differences are zero. |
| §3 O(θ²) at fixed β = κ = 1 | P/θ² is bounded | **Consistent** (Q2, 40 digits). P/θ² = 0.1064, 0.1182, 0.1244 and 0.1275 at θ = 0.05, 0.025, 0.0125 and 0.00625. The changes halve at each step, so the sequence converges near 0.13. Neon's table stops at θ = 0.05, where P/θ² is still rising. Im F_odd is about 1e−24 at every point. |
| §3 "G6 sim" column | values from Director Codex's `check_packets.py` | **As reported.** Neither Neon's script nor this check computes them. |
| §4 ν_ideal and ε columns | the table | **Reproduced** to the printed digits (Q3). |
| §4 continuum trend | the error falls to 9.08e−4 at Δt = 0.025 | **The fall comes from the compiler depth, not from Δt** (Q4). At Δt = 0.025 with SK depth 4 the error is 7.42e−3. That is the same size as at Δt = 0.1 and Δt = 0.05, which also use depth 4. With depth 3 it is 8.26e−2. Only the last row changes depth. |
| §4 "zero Gauss-law error", "exact scratch-bit return H^{2k} = I on inactive bonds" | — | **Not tested by the bundle.** The simulation runs inside the 342-state physical basis, so the Gauss law holds by construction. There is no scratch bit in the simulation, and inactive bonds get the identity, not a compiled word; in general, a word in H and T with an even number of H's is not the identity. U_M and U_E enter only through the phase of their (0,0) entry. Their off-diagonal parts are dropped, not bounded; at depth 4 they reach 1.9e−3. |
| §5 2×2 audit, flux gaps, Wilson loops | the table (all four g² rows) | **Reproduced** to the printed digits (Q9). On the 2×2 torus Δ_glue(1) = Δ_glue(3) exactly (difference 4e−15); on 2×3 the two values differ, 4.552 against 5.071 (Q10). The words "area law" and "confinement" rest on 6 plaquettes and one loop ratio: on a 2×3 torus that is a strong-coupling indication, not a demonstration. |
| §5 μ₃ period T = 18 | exact period 18 | **Reproduced** (Q5): W^k ≠ I for every proper divisor k of 18. |
| §5 "13 distinct quasienergies" | 13 | **FAILS** (Q6). The eigenvalues are 18th roots of unity, and **12** of them are distinct. Neon's count of 13 comes from rounding the angles: the root −1 appears once as +π and once as −π (R1). |
| §5 Loschmidt revivals | "1/81, 1/3 at ticks 6, 12, 1 at tick 18" | **FAILS as worded** (Q7). For the one-plaquette state, the echo is 1/3 at ticks 6 and 12, not 1/81 at tick 6, and 1 at tick 18. It is 1/81 at every tick not divisible by 3 and 0 at ticks 3, 9 and 15 (R2). The values are rational, as Neon says; what is wrong is which tick each value belongs to. |
| §5 μ₆ "scrambling permanently below 0.0822" | over ticks 1..24 | **Refuted as worded** (Q8). The maximum over ticks 1..24 is 0.0822. The echo first exceeds it at tick 48 and reaches 0.376 at tick 10212 (Schur decomposition, ticks up to 20000). A finite unitary returns near its start, so "permanently" is not supported. The count of 91 distinct eigenvalues does not depend on the rounding, from 4 to 9 decimals. |
| §6 prior art | named references | **NOT_INSPECTED** here. |

## Summary

- **Arbitrary-K identity.** Right. In the scope stated, it closes the question Director Codex left open on moving packets.
- **Fixed-alphabet budget.** It shows the effect of SK depth, not a continuum trend. Its scratch-bit and Gauss-law claims are not tested by its own bundle.
- **2+1D section.** Three sentences are false as worded: 13 should be 12, the revival values are matched to the wrong ticks, and "permanently" is not supported. Everything else in the section reproduces.
