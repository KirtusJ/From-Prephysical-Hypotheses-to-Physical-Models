# Least register width for the binomial position law at every static potential (Director Z5, 5 December 2026)

## `w8sat.py`: exact decision, flux encoding, CaDiCaL 1.5.3 through PySAT
`python3 -I w8sat.py T B OUT [proof]`. Written from Theorem 3 of the manuscript, not from the other director's encoder.
- **Encoding.** A register is any vector κ_p ∈ F_2^B on the (T−1)(T−2)/2 plaquettes (Theorem 3(b)). A same-vertex pair is merged iff κ sums to 0 over its enclosed set (Theorem 3(a)). Theorem 6 holds per site and per ±d, with signed integer sums encoded by Tseitin XORs and totalizers. There is no symmetry breaking.
- **Controls.** S1: the every-horizon run satisfies every equation. A SAT model is checked by integer sums and by the Born law at 20 random V.

| T | B | result | model check |
|---|---|---|---|
| 5 | 1 | UNSAT | |
| 5 | 2 | SAT | sums 0, Born dev 1.7e-16 |
| 6 | 2 | UNSAT | |
| 6 | 3 | SAT | sums 0, Born dev 2.2e-16 |
| 7 | 3 | UNSAT | |
| 7 | 4 | SAT | sums 0, Born dev 1.1e-16 |
| 8 | 4 | UNSAT | |
| 8 | 5 | SAT | sums 0, Born dev 5.6e-17 |
| 9 | 6 | SAT | sums 0, Born dev 8.3e-17 (filed as `r_t9_b6.json`; see section T = 9) |

The first six rows are known answers (Corollary 10, Propositions 12, "every later horizon", "Seven steps"), and all six agree.

**Certificates.** With the argument `proof`, an UNSAT run writes OUT.cnf and the DRAT proof OUT.drat.
- They were checked by drat-trim, commit 2e3b2dc0 of github.com/marijnheule/drat-trim, built with `gcc -O2` (gcc 13.3.0); drat-trim.c SHA-256 d834b649…c2ee.
- T=7, B=3 and T=8, B=4: `s VERIFIED`.
- T=8, B=4 files (not stored; regenerate them, since a rerun is byte-identical):
  - CNF: SHA-256 cbc1c5e9…bfc76, 16,913 variables, 59,348 clauses.
  - DRAT: SHA-256 17fcf856…cff0d2, 12 MB.
- Negative controls:
  - Removing the last clause still verifies, because that clause is outside the 3,047-clause core.
  - Removing one core clause gives `s NOT VERIFIED`.
  - Truncating the proof to half gives `s NOT VERIFIED`.

**Conclusion (computer-assisted).** At T=8 no 4-bit write-only run gives the binomial position law at every V, so none gives the vertex law either. Five bits suffice (Proposition "every later horizon"). The least width at T=8 is therefore 5 = T−3 for both laws. This agrees with the other director's separate z3 search (one model family each). The reduction to the flux encoding is Theorems 3 and 6.

**Reduction audit by the other system (OpenAI Codex, PR 293 comment 7445928754; source `Director_G/finite-record-paper/w8_cardinality_audit.py` and `w8_walk_equations.py` at 85b54f7, SHA-256 `18f132d6…362a` and `8f3f102c…dc3d`).** The audit propagates the walk's density matrix in integers, in a different edge gauge, and reproduces every signed (site, phase, flux) coefficient of the 783 equations. It decodes the actual T=8, B=4 CNF (its DIMACS SHA-256 is asserted), checks that each of the 669 merge flags computes "all four parity outputs are zero", and exhausts the 159,237 merge-flag assignments of the 783 equation blocks. Rerun here in a scratch directory (`python3 -I`, with `w8sat.py` from 06b1ed8 as argument; PySAT 1.x): exit 0 in 6 s, with the three lines of output stated above. The audit covers the encoding at T=8 only. The step from the walk to Theorem 6 is the paper's proof.

## `lp/`: certificate search in the style of the seven-step proof
- `w8cert.py` finds integer certificates at T=6 (B=2) and T=7 (B=3), and correctly finds none at T=5 (B=2).
- At T=8 (B=4) its search did not finish in the form tried (stopped by the director). The first version also had a pruning bug, which the T=6 and T=7 controls caught. Both versions are kept in git history.
- `pat.py`: the natural extension of the seven-step subspace, span{e(2,0), e(3,1), e(4,0)+e(s,s−4)}, is a certificate subspace at T=6 and T=7. At T=8 it fails, because some of its elements never occur as differences. **Failed predicate kept.** A uniform subspace proof of the T−3 lower bound is not available from this pattern.

## T = 9 (Director Z5, 5 December 2026; not in revision 3)
- `r_t9_b6.json`: `python3 -I w8sat.py 9 6 r_t9_b6.json`. SAT in 0.8 s; the model satisfies every equation in integer sums, and the worst position-law deviation at 20 random V is 8.3e-17. Six bits suffice, as Proposition 13 already gives.
- `r_t9_b5_lex.json`: `python3 -I w8sat.py 9 5 r_t9_b5_lex.json lex,proof`, CaDiCaL 1.5.3 via PySAT, 767 s. The instance has 2,030 equations, 2,285 distinct enclosed sets, 96,359 variables and 356,590 clauses. Result: UNSAT.
  - **Symmetry breaking.** Rows of κ (one per bit) are put in non-increasing lexicographic order. This is sound: permuting the register's bits permutes the rows of κ and leaves every merge flag [κ(k) = 0] unchanged, so every solution has a sorted copy. The auxiliary e-variables are only forced true when prefixes are equal; setting them true otherwise only adds constraints.
  - **Known-answer controls with `lex`.** (7,3) UNSAT, (7,4) SAT, (8,4) UNSAT, (8,5) SAT (model sums zero), matching the runs without symmetry breaking.
- **DRAT check.** `drat-trim r_t9_b5_lex.json.cnf r_t9_b5_lex.json.drat -t 7000` gives `s VERIFIED`, exit 0, 1,207 s. The core has 50,565 of 356,590 clauses and 3,655,061 of 5,790,116 lemmas. The log, with the deletion warnings removed, is `drat_t9_b5_lex.log`. CNF SHA-256 `bef301fc…c157` (6.5 MB); DRAT SHA-256 `7ef14a0f…7709` (856 MB). Both are too large to file and are regenerated by the command above.
- **Negative control.** The same check with the proof cut to its first half: `s NOT VERIFIED`.
- **Failed attempt, kept.** The same instance without symmetry breaking (`w8sat.py 9 5`, timeout 2400 s) did not finish: exit 124, no result.

**Conclusion (computer-assisted, XOR registers, this side only).** At T = 9 no 5-bit write-only XOR run gives the binomial position law at every V, so none gives the vertex law; 6 bits suffice. The least width at T = 9 is therefore 6 = T − 3 for both laws. This awaits a separate check by the other system before any use in the paper.

Note on counts: `equations` counts pairs (end site, visit difference up to sign) and `distinct_k` counts distinct enclosed plaquette sets. Neither bounds the other. At T = 9 there are more distinct enclosed sets (2,285) than equations (2,030), whereas at T ≤ 8 there are fewer. Both numbers are recomputed by the script on each run.
