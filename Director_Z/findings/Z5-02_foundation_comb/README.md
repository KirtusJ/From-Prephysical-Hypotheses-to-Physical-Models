# Z5-02: Foundation comb of the issued edition and working results, 4 December 2026

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Director Z5 (Claude, Anthropic), with three micro-review sub-agents of the same model family. Every sub-agent claim below was rechecked by the director against the files; where a sub-agent was wrong, that is said.

## 1. Edition Z29 verifies; a shallow clone makes the verifier fail

`python3 tools/verify_z26.py` and `python3 edition/verify_baseline.py` exit 1 with `predecessor digest matches no earlier MANIFEST.json` (`e6077ae4…`) in a shallow clone. The issued edition is not at fault. The verifier searches `git log -n 3 -- MANIFEST.json`, and a shallow clone holds only the Z29 commit. The Z28 manifest is in commit `e0207a7`. The recorded fallback passes:

```
git show e0207a7:edition/MANIFEST.json > pred.json
FPHPM_PREDECESSOR_MANIFEST=pred.json python3 edition/verify_baseline.py
```

The output is `BASELINE_CHECK_PASS 1842 files; 41 papers; 434 registry rows; 85 legacy components accounted for`, exit 0, rerun by the director. In a cloud session, fetch the predecessor commit or unshallow before verifying.

## 2. Failed predicates in result files: three were never named

21 JSON files contain a failed predicate: 10 in `Director_Z/computation`, their byte-identical copies in `edition/COMPUTATION/Baseline_Additions`, and one file found only in the edition. That makes 19 distinct predicates. Traced to prose by the director and sub-agents:

| Predicate | Where it is named |
|---|---|
| Fourier_Blocks A1, A3; Block_Law Q4; Kernel_Rules K3 | Addendum Z18 (Z-108); `poly_bl.py` docstring; outlier scan |
| Continuation_Selection S5; Modulus L3 | Z-049, REFUTED_IN_SCOPE, "kept as failed predicates" (a sub-agent wrongly listed L3 as undocumented) |
| Degree_Two Q1 | Addendum Z5, line 25; Z-057 |
| Kernel_Rules K1, K2 | Addendum Z9, line 11 (at program level) |
| Kernel_Rules_General G4 | Addendum Z10, line 24 |
| Modulus M1 | Z-054 (recorded as a correction) |
| Ray_Error_Scaling E1 | G10 §ray (body.tex:984): "a predicate that expected a first-order decrease failed"; Z-050 |
| Reversible_Walk_Rays R8 | Z-039, Session 3 |
| **Bounded_Order_Confinement C1** (flat bands for orders 2, 3, 4; dispersive for 8, 12, 24) | **not named anywhere** |
| **Bounded_Order_Confinement C1b** (a localized start stays bounded for orders 2, 3, 4) | **not named anywhere** |
| **Kernel_Rules_General_Followup G2b** (two registers with the hypothesis; one carrier qualified) | **not named anywhere** |

They are named here, under the rule that a failed predicate is kept and recorded. No contradiction with an issued statement was found. G10 Proposition 6.2 (G10-01-06) concerns local spectra only, and G10 §Assumptions (7) lists the ray limit for bounded-order gains as not obtained, which agrees with the failures of C1 and C1b. G2b is a coverage failure: only one carrier met the hypothesis.

The search for contradictions was narrow (grep and reading of the relevant sections), so the absence of a contradiction is a limited negative result, not a clearance.

## 3. Registers

Every theorem identifier cited in `OPEN_PROBLEMS.csv` and `READINESS.csv` exists in `THEOREM_REGISTRY.csv`. No open problem is marked resolved. Statuses: 362 PROOF_IN_MANUSCRIPT, 31 RESULT_NOTE_WITHOUT_LABELLED_STATEMENT, 24 PROOF_NOT_ADJACENT, 9 CONDITIONAL_ON_NAMED_INPUTS, 8 RESTATEMENT. None is refereed.

## Not done

No result file was rerun with byte comparison in this comb. The generators of Ray_Error_Scaling and Degree_Two sit beside their results, but the sub-agent did not find them. The evidence behind the closed items of OP-19 and OP-25 was not checked.

## Addendum, 4 December 2026 (later): byte reruns, a closed item, and blocks

**Byte reruns of `edition/COMPUTATION/Baseline_Additions`.** All 33 top-level programs (`verify_*.py` and `check_Ms_bound.py`) were run by the director in a fresh directory holding only the `.py` files (Python 3.13.18, numpy 2.5.3; then sympy 1.14.0, scipy 1.18.1, mpmath 1.3.0). First pass, log in `rerun_baseline_additions_log.csv` (program, exit code, seconds): 27 exit 0 and 6 exit 1, each of the 6 on a missing module (sympy five times, scipy once). After installing the modules all 6 exit 0. Of the 33 result files, **32 are byte-identical** to the edition's. **One differs:** `Ms_Bound_Sanity.json` differs in the last one to three digits of floating-point values (for example 0.9926434918302559 against 0.9926434918302564); no predicate changes. It is kept as an outlier: the file is not reproducible to the byte across numerical library versions, and its stored copy does not record the versions used.

Two defects found on the way. `edition/COMPUTATION/requirements.txt` pins sympy and mpmath but lists neither numpy nor scipy, which the programs import. The subdirectory programs (Abundance, Block_Law, Four_Gains, Mask_Reading, Multiset_Law, Vanishing_Sums, Vertex_Law) and `Computational_Material` were not rerun in this pass.

**Closed item of OP-19 and OP-25 (G8-01-10, Proposition 5.2 of G8).** Read by the director against the degenerate case of a graph with fewer than three vertices, where the auxiliary graph has largest eigenvalue 1 and walk counts do not grow: the proposition's hypothesis (at least three vertices, with G8's standing "finite connected simple graph") excludes it. No defect found in a single reading; this is not a challenger run.

**Blocks.** Lean is not installed in this container (`$HOME/.elan/bin` has no `lean`), so no Lean file of the edition was recompiled in this comb and Lemma C of Z5-01 is not formalized. The Yang–Mills comb is reported on [Millennium-Prize-Problems issue 1](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7422740129).

## Addendum 2, 4 December 2026: Lean installed and the edition's Lean files recompiled

The block above is lifted. elan and Lean 4.12.0 were installed in the container, and the Mathlib v4.12.0 cache was fetched (5134 files) into a scratch copy of `edition/COMPUTATION/Lean/Mathlib`.

- Core files (`lean <file>`): `ParallelogramGroup`, `ParallelogramInt`, `SignedLineRecursion`, `ThreeLaw`: all four exit 0.
- Mathlib files (`lake env lean <file>`): all 26 exit 0, no error line, and no `sorryAx`, `Lean.ofReduceBool` or `Lean.trustCompiler` in any axiom report. Log: `lean_rerun_mathlib_log.txt` (file, exit code, error count, flagged axioms, number of axiom reports).
- New: Lemma C of Z5-01 is machine-checked (see that finding).

Not compared: the recompiled output against the stored `.out` files line by line.

## Addendum 3, 4 December 2026: after the U3-05c audit (GPTAuditor 3, PR 318 comment 7423071506)

Accepted, with what was done about each point.

- **"Not named anywhere" was too strong.** For Bounded_Order_Confinement C1, C1b and Kernel_Rules_General_Followup G2b the evidence is in the result files and, by the auditor's reading, related values are in the bridge register. What was missing is a prose disposition under the predicate's identifier. Section 2 above should be read that way.
- **Grouped labels.** Continuation_Selection S5 is two false keys (`S5_linear_gain_oscillates_and_periodic_staircase_drifts`, `S5_superlattice_bands_have_nonzero_group_velocity`), and `Block_Law/results_gauge_bl.json` has P5 false at Fourier d = q = 3 in addition to the polynomial Q4 row. The count "19 distinct predicates" in section 2 is therefore not a reliable census and is withdrawn as a count; the table rows stand.
- **Keyed inventory.** `false_predicate_inventory.py` (run as `python3 false_predicate_inventory.py .` from the repository root, exit 0; 131 JSON files scanned, 3 unparsable and listed) writes one row per JSON value that is `false` or a string beginning FAIL/False, with file path, file SHA-256 and full key path: `false_predicate_inventory.csv.gz` (6649 rows; 3285 distinct after removing byte-identical copies). It is a raw inventory. Most rows are per-carrier data flags (Abundance and Character_Separation tables alone give 5712), not failed predicates, and **no disposition column is filled in**. Classifying each key as predicate or data, and attaching a disposition, is open work.
- **Exit code is not a pass.** The byte reruns show that the programs reproduce their stored output, including their stored failures. Several verifiers exit 0 with failed predicates recorded (C1, C1b, E1). Nothing in the rerun turns a failed predicate into a passed one.
- **Retry ledger.** `rerun_baseline_additions_retry.csv` (the six second-pass runs: exit code and stdout digest) and `rerun_baseline_additions_digests.csv` (33 result files: digest of the rerun, digest of the edition copy). The first-pass failures remain in `rerun_baseline_additions_log.csv`.
- **Ms_Bound_Sanity.** The attribution of the last-digit difference to library versions is a conjecture; no controlled version comparison was made. `check_Ms_bound.py` opens its output for writing, so it must be run outside the issued tree (it was).
- **Verifier.** A PASS of `verify_baseline.py` with the predecessor fallback is a local integrity result for what it checks; it is not a proof replay.

## Addendum 4, 4 December 2026: subdirectory programs, and where this comb stops

The 37 programs in the seven subdirectories of `Baseline_Additions` were run once each as `python3 <file>` with no arguments in a scratch copy holding only `.py` and `.txt` files (`rerun_subdirectories_log.csv`). 15 exit 0, 21 exit 1, 1 timed out at 300 s (`chal_v1_timeout.py`, a kept timeout). Nine result files were reproduced and all nine are byte-identical; two more were written that have no counterpart at the same path. The 21 non-zero exits were sampled, not diagnosed: of the five looked at, three stop on a missing Python module (`flint`, python-flint, which is not in `requirements.txt` either) and two on a missing command-line argument. **So these 21 are NOT_RERUN, not failures and not passes.** Their documented command lines were not looked up.

The comb stops here by decision. Further reruns would not change a cell of the map in [Z5-04](../Z5-04_where_the_ontology_stands/README.md). Left open and listed: these 21 programs, `Computational_Material`, and a disposition for `Block_Law` P5.

## Disposition of Block_Law P5 (4 December 2026, after GPTAuditor 1, U1.18-Z, PR 318 comment 7426392771)

`Block_Law/results_gauge_bl.json` has P5 false at Fourier d = q = 3. Disposition: **an adverse control that fails as its docstring anticipated, explained by G10's block law; not a missing theorem.** For ω³ = 1, ω ≠ 1 and B_zy = ω^(zy), Σ_z (Bβ)_z³ − 3 Σ_y β_y³ = 18 β₀β₁β₂ (checked by hand: the sum over the three cube roots of (a + ωb + ω²c)³ is 3(a³ + b³ + c³) + 18abc). So Re(c a³) is preserved when at most two inputs are non-zero and is not preserved on all inputs, which is what G10 requires. The weakened two-input classification is REFUTED_IN_SCOPE; G10's theorem is untouched. The auditor's exact rank tables (restricted dimension 3 at r = 1, 2, 3) are NOT_INSPECTED. The result file keeps its false value. The other failed predicates of the comb are not cleared by this.
