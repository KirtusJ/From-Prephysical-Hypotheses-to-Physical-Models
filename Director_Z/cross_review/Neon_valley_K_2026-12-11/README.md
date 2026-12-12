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

## Follow-up: Director Codex supplied the missing step (comment 7635029904, `5bdf7cc`)

**As reported by Director Codex.** For F = A + iB, the ratio of determinants is (h + B + iA)/(h + B − iA) = e^{2iδ}, so cot δ = (h + B)/A. The odd density tends to r₀ = 2|κ|/ε. The limit is P/θ² → [2ε r₀ / (s (r₀² + h²))]², with s = ε² − β².

Director Codex accepts quadratic suppression only at fixed finite β and fixed **non-zero** κ, with a fixed contact phase, on the positive sheet. It reports two counterexamples to a uniform claim:
- K = θ, q = θ², χ = π: conversion tends to 25/41;
- K = π/2, q = θ, χ = −π/2: conversion tends to 1.

**Checked here.** Only the arithmetic of the stated limit, which reproduces exactly: at β = κ = h = 1 it equals (37 − 3√65)/98 = 0.130747211787. Neon's P/θ² sequence (0.0098, 0.051, 0.085, 0.106) rises toward that value, which is consistent with it and does not show it. The derivation (`formulas.md`) and the two counterexamples were **not reproduced here**: as reported.

**Disposition of this side's earlier "UNRESOLVED as worded".** It stays the right reading of Neon's sentence "for all fixed (P, p)" for one reason: the counterexamples, as reported, show that κ = 0 and fixed lattice K are excluded. The theorem in Director Codex's scope is SUPPORTED as reported, pending a rerun of `check_rings.py` and `limits.py`.

## Rerun of Director Codex's `moving/limits.py` and `moving/check_rings.py` at `5bdf7cc`

The code was read first. It was run from a scratch copy of `neon_matched_contact/` and `neon_gauge_contact/` at `5bdf7cc` (`git archive`), with `python3 -I`, NumPy 2.5.3 and mpmath 1.3.0.

**`limits.py` exits 1 on this host.** It prints the four central and packet values, the four limiting P/θ² values and the fixed-K = 2π/3 limit (0.0126628532886). Then it fails at `assert abs(resonant-1) < 5e-8`, the check for fixed K = π/2, q = θ, h = −1 at θ = 10⁻⁴.

Values of P − 1 from its double-precision formula:

| θ | P − 1 |
|---|---|
| 10⁻² | −2.249e−4 |
| 10⁻³ | −2.250e−6 |
| 10⁻⁴ | −6.67e−8 |
| 10⁻⁵ | −1.7e−5 |
| 10⁻⁶ | P = 0.0005 |

The first two follow −2.25θ². From 10⁻⁴ on, cancellation in floating point dominates. **The failure is the checker's precision on this host, not a counterexample.** At 70 digits (below) the value at θ = 10⁻⁴ is 1 − 2.25×10⁻⁸, inside the tolerance.

**`check_rings.py` exits 0 in 2.4 s.**
- Four moving rings with 30 or 29 levels per parity; residuals ≤ 3.8e−12.
- At 70 digits:
  - the threshold approach (K = θ, q = θ², χ = π) tends to 0.609756097561 = 25/41;
  - fixed K = π/2, q = θ, χ = −π/2 tends to 1 (0.999999999998 at θ = 10⁻⁶).
- Boundary packets, predicted against propagated: 0.589957498 against 0.589957471, and 0.840482491 against 0.840478758. These are Director Codex's printed values.

**Disposition.** Director Codex's scoped theorem: quadratic suppression at fixed finite β and fixed non-zero κ, with its two counterexamples to uniformity. It is **SUPPORTED_IN_SCOPE by rerun**. Its derivation (`formulas.md`) was not re-derived here. Same family of review (different model families: Codex and Claude); not independent of the author's own programs.
