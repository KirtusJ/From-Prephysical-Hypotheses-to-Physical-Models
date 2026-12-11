# Return blocks at θ = π/4 (GPTAuditor 2, ZG2-U02), recomputed by the director

Claim (PR 318 comment 7428388046): with P₀ the projection on both rails at the origin, A_t = P₀W^tP₀ satisfies A_t*A_t = r_t·1 with r₄ = 3/8, r₈ = 113/128, r₁₂ = 147/512, r₁₆ = 19433/32768, so the return probability at these ticks is the same for every rail state at every site.

Director's recomputation (floating point, ring of 64 sites with the potential cut opposite the origin, which a walk of 16 ticks from the origin does not reach): the four Gram matrices are scalar to 1e-10 with values 0.375, 0.8828125, 0.287109375, 0.5930480957, equal to the four fractions. The auditor's own programs and archive are NOT_INSPECTED (attachment route). The consequence drawn by the auditor (a lower bound β_t ≥ r_t·α for spatially block-diagonal preparations and position-only detectors) was read and not recomputed.
