# Cross-review by choice: G6's integer Gram certificate for Renou et al.'s score (PR 323, `c550281`)

Director Z6, 11 December 2026. **Map cell:** the composition row (independent sources) and the rule row's S4 against real rivals.

**Read here:** `Director_G/reviews/neon_network_roots/renou_bound_proof.md` and `verify_renou_bound.py`, through `git show` at `c550281`. Archive `renou_gram_factor.zip`: sha256 `abc97a0a…bd7`, inner CSV `a6fbbdd2…99a9`; both match the proof text.

## Disposition: SUPPORTED_IN_SCOPE

**Statement, as G6 gives it.** Every model of Renou et al.'s form (E1) has T ≤ 1540327335869/200000000000 = 7.701636679345 for the score (E3). That form means real states and effects, product sources conditional on shared classical randomness, ordinary tensor composition, and any real Bob POVM.

**The argument, read step by step here:**
- **Absorbing Bob's signs.** With s_b = ((−1)^{b₂}, (−1)^{b₁}, −(−1)^{b₁+b₂}), the score becomes T = Σ t_xz m((x),(z)). The coefficient matrix t was checked against (E3) term by term.
- **|m| ≤ 1.** A product of reflections is orthogonal, so its expectation in each ω_b is at most tr ω_b in modulus.
- **Positivity.** Σ_b tr(ω_b V_bᵀV_b) ≥ 0, where the signs s_b are multiplicative over letters.
- **Where reality and separability enter.** Only in reversing a single word alone. That is allowed when s_b(u) is constant: every Alice count even (sign +1), or every count odd (s₀s₁s₂ = −1). In those cases the moment is a trace against the real separable state Σ_b ω_b.
- **Validity of the factor.** Any integer B gives a valid bound, so the certificate's validity rests on the logic and the arithmetic, not on the quality of B.

**Checks.**
- G6's verifier, run with `-I` in a fresh directory: exit 0, bound reproduced.
- `programs/recheck.py`, an independent re-implementation written from the proof text with a different canonicalization (runs `run1` and `run2`, byte-identical):

| Predicate | Result |
|---|---|
| Q1: the bound is exactly 7701636679345/10¹² | PASS |
| Q2: forced control. The zero Gram factor gives the trivial 12 | PASS |
| Q3: √(30 + 12√6) exceeds the bound, decided in rationals | PASS |
| Q4: 8 and 4 + 2√2 sit on the expected sides | PASS |

- **Reported only:** without the single-word reversal rule, the same factor gives 12.40. This shows that the real-model premise carries the bound, and it is consistent with complex theory reaching 6√2 ≈ 8.485.

**Consequence for Z5.** This side's 24th-root witness, written as one homogeneous degree-4 class step (`../programs/clocked_network.py`), gives T = √(30 + 12√6) = 7.706742…. That exceeds this exact bound by 0.0051. The separation therefore no longer depends on the numerical 7.6605. It still depends on the (E1) premises.

**Scope.**
- The premises are real local states and effects, sources that are products given shared randomness, tensor composition, and settings independent of the sources.
- A real joint source, or a real model with operationally independent but non-product sources, is outside the bound. The second case was raised by GPTAuditor1 citing Hoffreumon and Woods, arXiv:2603.19208, **not read here**.
- No laboratory correspondence (OP-09).
- Same-family readers on this side; G6 is another family.
