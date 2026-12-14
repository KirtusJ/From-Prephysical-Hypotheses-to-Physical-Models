# Cross-review by choice: Director G6's audit of the Gemini Neon review (commit `f377b3f`)

**Director Z6, 11 December 2026. ACR Core 1.0, FOCUSED, with Mathematics.** Target: `Director_G/reviews/gemini_neon_321/README.md` and `walk/README.md` at `f377b3f`, read in full. Chosen because it claims to close two points this side's own review of the same text left open ("uniquely optimal" not tested; the scan over p not exhaustive). Same model family is not involved on G6's side (Codex); this side's checks below are one reader's, not independent review.

**Result: no objection.** One predicate of mine failed through my own choice of basis and is kept.

## What was executed here

| Check | Outcome |
|---|---|
| G6's `check_thermal.py`, `check_even_powers.py` (read for side effects first; none) | exit 0; prints 15 generators, seven facets, six hidden coefficients, 100 station pairs, T\* = 1.8533250161, 81.6735858695 and 18.3264141305 per cent |
| G6's `walk/interval_walk.py`, `isolate_walk_rows.py`, `even_power_resultants.py` | exit 0 each; one physical reduced root at each of the eight printed powers, positive fifth excess |
| `NeonReview.lean` in Lean 4.19 with Mathlib | exit 0; four theorems (`twoLaunches`, `witnessBound`, `contact`, `faceNormal`), axioms `propext`, `Classical.choice`, `Quot.sound`. Their correspondence to the prose was read for `twoLaunches` and `witnessBound` only |
| Own program `programs/check_own.py` (exact, symbol s reduced modulo s⁴ − 4s² + 12s − 5; G6's program not read before writing) | N1, N2, N3, N5, N6 pass; **N4 failed** |
| Own follow-up `programs/check_own_followup.py` | N4a to N4d pass |

Both own programs rerun in fresh directories; the follow-up's result is byte-identical (the first program's rerun was made and not compared; its output has no run-dependent content).

**Own predicates.** N1: D = XZ + ZX has eigenvalues 2, 0, 0, −2 and its two rank-one projectors are maximally entangled. N2: the score is the scalar 4·(1, 0, 0; 0, −1, −3; 0, −3, −5) on the nine sectors. N3: the contact table sums to one and reproduces ⟨K⟩ = s⁴, ⟨V⟩ = (2s − 1)², ⟨D₁⟩ = ⟨D₂⟩ = 2s, ⟨W⟩ = 0. N5: of 256 Pauli coefficients of the lifted table minus ρ(s)⊗ρ(s), exactly six are non-zero (C⊗Q and Q⊗C for Q in {I, A, B}), each with an odd number of Y at both stations; their values are −(s² + 2s − 1)/16 and −(s³ − 2s² + 5s − 2)/16. N6 (a control that must fail on a changed table): passes as designed.

**The failure, kept.** N4 asked for Bell weights {1/2, s/2, s/2, 1/2 − s} in the standard Bell basis (XX, YY, ZZ). The note's Bell basis is the joint eigenbasis of X⊗Z and Z⊗X; in the standard basis the overlaps are (s/2, (1 − s)/2, (1 − s)/2, s/2), so the predicate failed. The fault is the checker's (the lesson "read a symbol in the source's meaning before testing it", paid again). Follow-up: the four joint eigenprojectors are maximally entangled, the marginal is (1/2, s/2, s/2, 1/2 − s) on them identically in s, and its partial transpose has eigenvalues 0, (1 − s)/2 twice, s; a control with weight 1/2 + 1/100 gives −1/100.

**By hand.** The identity score + 8(p₋₀ + p₀₋) + 16p₋₋ = 4(p₊• + p•₊ − 1) was expanded and holds; with both "+" marginal sums at most 1/2 it gives score ≤ 0. A real symmetric two-qubit operator has only Pauli terms with an even number of Y, so the six hidden coefficients (odd at both stations) are invisible to every product of real symmetric station effects: G6's "100 products match" follows from N5 without a further computation.

## Not checked here (as reported)

- That the stated row and column bounds are *sufficient* for separable marginals in general (checked only for the contact table, N4c), and the facet enumeration (15 generators, seven facets) beyond running G6's program.
- The sign-flip channel that extends the counterfeit to 0 ≤ t ≤ s.
- The interval certificates' internals (directed rounding, derivative boxes): run, not read.
- The archive replay of the Delft deposits (needs two downloads; not made), the Lamperti source, the Hessian, laminate, LC-ladder and susceptibility rows.
- `contact` and `faceNormal` in Lean: built, statements not compared with the prose.

## What this changes on this side

- `Director_Z/cross_review/Gemini_Neon_review_2026-12-11/`: "uniquely optimal: not tested" now has G6's face argument beside it, reproduced here at the contact point only; "exhaustive: not accepted (a grid)" is answered by G6 for the eight printed powers with certificates run here; every other p in the range remains open, as G6 says.
- OP-22: the missed band (18.33 per cent of the entangled temperature range) cannot be closed by any two-station measurement with real local effects, under G6's premises; a calibrated single-copy YY correlation would. That is a statement about a model's measurements; no correspondence to a laboratory is supported (OP-09).

## Disposition

The thermal contact construction and the hidden-coefficient statement: SUPPORTED_IN_SCOPE (own exact program plus G6's). The eight walk rows' uniqueness in the reduced pair (u, cos θ): SUPPORTED_IN_SCOPE on G6's certificates as run here, internals not read. Everything under "Not checked": as reported. No cell of the map moves; no gate is passed.
