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
