# Task for sub-director "lean" (depth 1; parent Director Claude; 11 December 2026)

Read `Director_Z/sub_directors/CHARTER.md` first, then `CLAUDE.md` (Mechanics: how to install Lean and Mathlib in a fresh container).

**Control, answered first in NOTES.md:** for s = (1, −1, 1), what is s₁s₂ + s₁s₃ + s₂s₃? (Known answer: −1.)

**Task.** Formalise in Lean 4 (with Mathlib; record the exact toolchain and Mathlib versions) three pure-algebra statements used by candidate Z5 (`Director_Z/candidate/Z5_Gram_Records/`):

1. **Sign-sum bound (F10).** For s ∈ {±1}ⁿ, 2·Σ_{i<j} sᵢsⱼ = (Σᵢ sᵢ)² − n. Hence Σ_{i<j} sᵢsⱼ ≥ −(n−1)/2 for odd n, and ≥ −n/2 for even n. Both bounds are attained. Also prove that the same lower bounds hold for every probability average of such sums.
2. **Balanced-contrast bound (Z6-11, FORM F6).** For non-zero complex vectors v₁, …, vₙ, with K_ij = 2 Re⟨vᵢ, vⱼ⟩ / (|vᵢ|² + |vⱼ|²): Σ_{i<j} K_ij ≥ −n/2. The proof is in `Director_Z/findings/Z6-11*/README.md`. Prove it first for vectors in ℂ, then for vectors in ℂᵈ if time allows.
3. **Closure, if and only if (S2; SPECIFICATION, statement 1, and `builder_whole/attempt2/FINDINGS.md`).** At least the Lemma: a square complex matrix whose entries are 0 or of modulus 1, with Y*Y = D·I, has exactly D non-zero entries in every row and every column.

**For each statement, record:**
- the exact Lean statement;
- the axioms printed by `#print axioms` (a pass is exit 0 with only propext, Quot.sound and Classical.choice);
- how the statement corresponds to the paper's wording, and any weakening.

Keep any failed attempts.

**You may start up to two sub-directors** (charter rule 7), for example one per statement.

**Done when:** the Lean files and the report are on your branch `claude/sd-lean`, with a draft pull request into `claude/laughing-dijkstra-2yz3ud`.
