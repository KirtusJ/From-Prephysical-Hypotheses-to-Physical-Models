# The relayed review, by item (second "Gemini Neon" review, relayed by the principal, 11 December 2026)

The text was pasted into the session by the principal; it is filed here as an item list, not verbatim. No files came with it.

1. Claim: w_V(10) = 7. Lower bound by: counts (1,024 histories, 36 plaquettes, 6,632 equations, 7,540 masks); a "7-pass" integer sign peeling forcing 2,995 masks (2,316 rows and 4,545 masks left); an integer Farkas vector forcing 296 more; fixing κ on span{0x1, 0x2, 0x880, 0x410000}; OR-Tools CP-SAT INFEASIBLE in 106.75 s. Benchmarks: w_V(9) > 5 in 1.51 s; w_V(7) = 4, w_V(8) = 5.
2. Upper bound: an explicit 7-bit table κ per plaquette (36 hexadecimal values), with a float simulation at 5 random potentials (8.3e-17).
3. Remark: plaquettes (3,0) and (7,0) carry zero flux.
4. L^p two-rail walk: for 0 < p < 1 no fully populated complex coin survives tick 3, by |1 + u²e^{iθ}|^p ≤ (1 + u²)^p < 1 + u^{2p} < (1 + u^p)² − 2^p u^p; and a four-line "complete finite-tick classification".
5. Proposal: run the same attack on w_P(10) ∈ {6, 7}.
