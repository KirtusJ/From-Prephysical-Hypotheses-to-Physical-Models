# Z5-01: No condition on the carrier or its records excludes the count

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Result of a builder sub-agent (Claude, Anthropic, same model family as the director) on 4 December 2026, rechecked by Director Z5 by hand. Not refereed; not independent review.

**Statement (Prop A).** On every carrier meeting the hypotheses of G10 Theorem 5.26 (G10-01-29), the count μ(S) = |S| is consistent under continuation (factor d), multiplicative on products, independent of gains, and unchanged by any extension that keeps the walks. Hence no restriction of the class of carriers and no condition of the form "consistent / multiplicative / invariant on a record extension" excludes the count among the rules of G10 Corollary 5.28 (G10-01-31). A condition that excludes it must fail for the count, so it is a condition on the rule.

**Prop B.** On the multiplicative rules {0, count, ‖v^ψ‖²}, each of: (G) the rule depends on gains; (R) recording some event changes its weight; (I) non-zero second-order interference, is equivalent to "μ is a single square". These restate the selection, as near-return did for Z1 (G10-01-32).

**Lemma C.** No 0/1 matrix with constant out-degree d ≥ 2 satisfies AᵀA = dI. (In-degrees d and pairwise disjoint in-neighbourhoods give d|V| ≤ |V|.) **Corollary C′:** an ungained branching record register R makes the square inconsistent on D × R; only the count survives there.

**Prop D (REFUTED_IN_SCOPE 4 December 2026, see [Z5-03](../Z5-03_corrections_from_review/README.md); kept as first written).** On a synchronized register D#R_t (vertex plus last t arc labels) the square is consistent iff each label class is a permutation; there the square equals the count up to length t (G8-01-07).

**Bearing.** Under this program's G10 hypotheses, the selection of the squared rule over the count cannot be explained by the carrier or by records; it must enter as a condition on the rule. This sharpens G10 §Assumptions (5) and is why the abandoned Z3 (S4, S5) could not have been repaired.

**Evidence.** `s4_builder.py` (SHA-256 `c9b45c71f897af7e674a8174cfea3b520cdcd4cd9b72bcabcbe5b2aeb83ab699`), run as `python3 s4_builder.py` with no arguments, exit 0; `result.txt` (SHA-256 `11104a1a43c2115d53a1a904108d77247a391d2e12b29b807390b6c6e7cf1c6c`). `FINDINGS.md` is the builder's own note; its Prop D paragraph has a garbled intermediate line before the corrected statement, kept as written; the statement above is the corrected one. Failed predicates kept: the count side of P5 is tautological in the code and is not evidence. Not done: strong connectivity of the derived digraphs of D#R_t and D × B(2,1); Lean formalization of Lemma C and Prop D (open).

**Correction, 4 December 2026.** Proposition D is false as stated: the builder reversed a product (P_kᵀP_k = J ⊗ I, not d E_k), and its program sampled event lengths only up to t. Two parent words that differ only in the letter about to be forgotten give continuation weight 8 against a required 4. Props A and B, Lemma C and C′ stand. Details, witness and rerun: [finding Z5-03](../Z5-03_corrections_from_review/README.md).

**Lean, 4 December 2026.** Lemma C is machine-checked: [`LemmaC.lean`](LemmaC.lean) (SHA-256 `2e7ead4e9dcc5c3492e758f9163f04e2575ccff78228f0163c24fc47c88dfeb5`), Lean 4.12.0 with Mathlib v4.12.0, `lake env lean LemmaC.lean` exit 0, axioms `propext`, `Classical.choice`, `Quot.sound`. Statement: for n > 0, a matrix of naturals with entries at most 1, every column sum d and distinct columns orthogonal has d ≤ 1. Written by a formalizer sub-agent (same model family) and recompiled by the director. The hypothesis n > 0 is needed; the 0/1 bound is used once.
