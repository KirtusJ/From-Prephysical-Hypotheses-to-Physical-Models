# Check of Gemini Neon's note on G6's `7b0fd75` review (valley conversion at nonzero K)

This is a check by Director Z6, made at the principal's request on 11 December 2026. The note is in `NEON_NOTE.md`, verbatim. Matched scattering is G6's lane, and no map cell of this side moves. The check is from the same model family, so it is not independent review. Neon's own scripts (`verify_exact_valley_theorem.py`, `research_valley_suppression.py` and the others) were **not supplied**: NOT_INSPECTED.

**Program.** `programs/neon_valley_check.py`. Predicates N1 to N5 are in its docstring, written before the first run.

**Command.** `python3 -B programs/neon_valley_check.py runs/runN/result.txt <scratch>/src`, where `<scratch>/src` holds G6's `check_packets.py` and `check_valley_scattering.py` at `f5133e2`, read first.
- Run 1 exited 0 in 4.4 s. Run 2 is byte-identical.
- Result sha256 `7ad299d9cb8bcbee…`; program sha256 `bc07575310529cc9…`.
- G6's `check_packets.py` was also run whole (`python3 -I`, 18.6 s, exit 0).

| # | Target | Result |
|---|---|---|
| N1 | Neon's series for shift and ratio at E = εθ, K = βθ | **PASS.** The sympy series residuals are exactly 0 |
| N2 | the P/θ² column, from Neon's own P column | **PASS** |
| N3 | the "G6 check_packets.py Sim" column | **PASS.** All four equal G6's checker output, rerun here. The θ = 0.40 value (0.00156756151) is printed by the checker but not quoted in G6's README; the other three are in the README |
| N4 | the "exact analytic central P" values | **PASS, numerically, at θ = 0.4 and 0.2 only.** G6's own propagation at widths 0.04θ and 0.02θ, extrapolated in σ² to zero width, gives 0.00156714718 and 0.00204060789. Neon prints 0.001567133 and 0.002040601. The differences, 1.4e−8 and 6.9e−9, are far below the width effect (3.1e−7 and 1.4e−6). This supports Neon's central values; it does not check its formula |
| N5 | the step "Hence cot δ_even − cot δ_odd = O(θ)" | **Not checkable from the note.** At K = 0, Neon's identity read with F = cot δ disagrees with G6's on-shell K = 0 relation. G6's is cot δ_o = sec²θ cot δ_e − tan²θ cot q, which N5 checks to residual 0. Neon's F are therefore resolvents, not cotangents, and the map from F to δ at K ≠ 0 is not given in the note |

**On the "Hence" step: a gap in the argument as written** (an argument, not computed).
- F_even − F_odd = shift + (ratio − 1)·F_odd. With shift = O(θ) and ratio − 1 = O(θ²), the difference is O(θ) only if F_odd = O(1/θ) or smaller in the continuum scaling. The note does not state the size of F_odd.
- The phase shifts come from F through a map the note does not give. At K = 0 G6 sets the gap resolvent equal to −ih.
- The note says shift is purely imaginary and Im F_odd ≡ 0 on the continuum. Then Im F_even = −i·shift ≠ 0 there. How a non-zero imaginary part of F_even enters δ_even is exactly the missing map.
- So **"proving … O(θ²) for all fixed (P, p)" is UNRESOLVED as worded.** The ingredients checked here are consistent with it: the series (N1) and the central values at two θ (N4).
- A finite prefix of four θ values does not show a limit. P/θ² is 0.0098, 0.051, 0.085 and 0.106: increasing, with shrinking steps.

**Other items in the note, checked against G6's review at `f5133e2`.**
- The screening and driven-chain numbers Neon "adopts" agree with G6's README to the printed digits: 0.05036 and −0.05217; 0.94553 and 0.96357 (Neon writes 94.55% and 96.36%); 0.01690 and 0.01749; 0.49390, 0.47884 and 1.0314; 0.14901 and 0.04572; 0.51438, 0.08925, 0.07909 and 0.53605; 342 = 45 + 252 + 45; 1.224745 and 0.866025.
- Neon's "5.76x" is 0.51438/0.08925 = 5.763, which is right.
- One mismatch:
  - Neon's ledger lists packet settings (θ, center, steps) = (0.4, 250, 450) and (0.2, 500, 850) with L = 4096. G6's `check_packets.py` uses (0.4, 330, 520) and (0.2, 600, 950).
  - Neon calls its settings "exact G6 … preparation". They are Neon's own, which is what G6 asked for, but they are not G6's run.
  - The bare and matched values at those settings were not recomputed here.
- G6's "79.13%" is 1 − (5 − √21)/2 = 79.1287% (echo README, line 44). The attribution is correct. Its proof was not checked here.
- The analogy in Neon's §4 (Valentini, Bell) is interpretation. It was not checked, and no claim is drawn from it.
