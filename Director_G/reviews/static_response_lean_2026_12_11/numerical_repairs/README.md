# Audited numerical repairs for static-response curvature

This directory contains isolated repairs to the supplied December 2026 replay bundle. The supplied scripts/results are retained separately as evidence. These files address five defect classes and explicit numerical input/range boundaries; they do not establish that every manuscript claim has been proved or that every possible numerical input has been covered.

## Changes and evidence

| Change | Executed failure in supplied v2 | Repaired behavior |
|---|---|---|
| Complex thermal coefficients | A Hermitian Pauli-y port returned 0 while the phase-equivalent Pauli-x port returned about −0.3226062253. | Preserve complex matrix dtype and use squared moduli in spectral moments. Pauli and three-level phase controls pass; all 120 real survey values are unchanged. |
| Compact spin fitting | The duplicated grid point p=0.99 excluded the correct side of the search bracket. Exact spins at q=100, 110, 125 acquired residuals 0.000585, 0.00602, 0.0130. | Use a unique sorted grid and local derivative-root refinement, retaining boundaries and local fallback. Those residuals fall to about 10⁻¹⁶. The numerical search does not certify a global minimum. |
| Large/small readout gain | A finite noisy readout multiplied by 10¹⁶⁰ raised `OverflowError` when the dimensionful residual was squared. | Retain normalized residuals and an RSS mantissa/exponent. Compute T directly from normalized quantities. Delta and T agree across gains 1, 10¹⁶⁰ and 10⁻¹⁶⁰. |
| Frequency evidence | A floating eigengap was called certified even when it exceeded an exactly known true gap by factors 4/3 or 8/5. | Distinguish exact encoded diagonal bounds, estimated dense eigengaps, and conditional externally supplied certificate records. Unresolved positive gaps raise a diagnostic. |
| Weak-port kurtosis | An absolute curvature cutoff returned no K for a transverse port scaled by 10⁻⁵, although K=5. | Compute K from a separately normalized-port recurrence and report explicit unresolved statuses when normalized curvature or numerical range prevents evaluation. |

All five repaired replay/figure programs completed. The focused regression driver also completed. Repeating the affected Monte Carlo calculation changed **none of the 28 rejection counts** (two statistics × seven models × two drives), and therefore changed none of their reported confidence intervals. Small fit/array values can change with improved optimization; unchanged counts are a finding for this fixed seeded design, not a general robustness theorem. `validation_summary.json` contains the bounded results and source hashes.

The final regression run passed eleven focused groups. All 38,000 fits used for Table 2 and its null calibration reported no unsuccessful local optimizer attempts. Normalizing the port changes some sixth-order floating results: the largest absolute change among saved kurtosis values is approximately 0.0001063 for the charge-port transmon value near −1.04 million, or about 1.02×10⁻¹⁰ relative. This is evidence of numerical conditioning, not a certified error estimate. `output_comparison.json` retains every changed saved value and all 28 count comparisons. Figure 1 shared data and Figure 2B bar heights are unchanged.

## Reproduce

The four direct dependencies retain the producer's exact package pins. Validation used Python 3.12.16; the producer reported Python 3.11.2. A full transitive environment record accompanies the audit evidence.

```bash
python -m pip install -r requirements.txt
python test_repairs.py
python run_all.py --outdir replay-output
```

`run_all.py` executes the four replay scripts, generates both figures from their outputs, and runs the regression driver. Commands, source hashes, dependency versions, raw output and exit receipts are written to the chosen output directory. Individual programs retain the producer's default `results/` convention when run directly.

To compare completed runs, use `python verify_repair_outputs.py --original-results ORIGINAL_RESULTS --repaired-results REPAIRED_RESULTS --output comparison.json`. This verifies integer rejection counts and confidence intervals from the saved statistic arrays, and records numerical changes. It does not rerun the simulations.

`numerical_contracts.py` must accompany replay 01 and replay 03. `fixtures/` contains immutable copies of all four supplied v2 replay programs and the exact seeded thermal inputs for regression comparisons. The original programs in that directory intentionally retain known defects as negative controls; they are not replacement entry points. Their hashes are checked by `test_repairs.py`.

## Frequency contract

The routines evaluate response coefficients in floating-point arithmetic. The legacy function names containing `exact` refer to perturbative coefficient formulas; they do not promise exact arithmetic or a rigorous enclosure of numerical results.

For a complete exactly diagonal encoded matrix, its binary64 entries are interpreted as exact rationals, the positive full gap is computed rationally, and the numerical frequency bound is rounded downward. This certificate concerns that finite encoded input. It says nothing about omitted physical levels, uncertain measurements, or the error in the subsequent approximate response calculation.

For a dense matrix, the eigensolver gap is labeled `estimated_full_gap`. It is not silently promoted to a lower bound. `FrequencyCertificate` can carry an externally asserted bound with a model fingerprint and evidence source. The helper checks identity and numeric shape; it does not authenticate or verify the external proof. Such a result is labeled `conditional_external_bound`. A bare float is no longer accepted through `certified_w_min`.

## Fit and residual contract

`spin_shape_fit_details` returns normalized residuals, the data scale, a numerical p estimate, the regime, and an RSS mantissa/exponent. `global_optimality_certified` is false. A compact mathematical family does not turn finite grid/local optimization into an exact global solver.

Local optimizer attempts retain success/failure and messages. Failed candidates are excluded, and grid/boundary or other successful candidates remain available. Table 2 outputs include counts of trials with an unsuccessful local solve, including calibration trials. Regime labels use a numerical 10⁻⁹ distance from the endpoints; `saturated_boundary` may therefore describe a point strictly inside the mathematical interval.

Callers needing optimizer diagnostics must inspect `spin_shape_fit_details`. The compatibility tuple omits those details. In the peer's fault-injection control, disabling both local refinement methods left a grid fallback with a residual about 0.001345 for an exact spin; the detailed result correctly reported partial optimizer failure. A fallback result must not be treated as an accurately solved minimum merely because it is finite.

`spin_shape_fit_compact` retains the four-item tuple interface. The dimensionful RSS component may be infinite or subnormal when physical units exceed binary64 range. This no longer aborts the normalized fit; use the detailed scale representation when that component matters. Use `noise_standardized_rss(details, sigma)` for the test statistic, with sigma transformed consistently with readout gain. A zero readout has a `zero_data` regime and a documented zero-residual convention; it does not identify a spin parameter.

Confidence intervals remain individual binomial intervals under the stated simulation model. Delta intervals condition on the realized estimated calibration threshold. Neither those intervals nor the chi-square reference provide a uniform false-positive guarantee over all boundary shapes or arbitrary noise laws.

## Scope and limitations

The repairs are internal, source-bound computational work. They are not an external professional validation, a Lean proof of these numerical implementations, or certification of the scientific model. The earlier exact finite-support calculation and Arb thermal enclosures remain separate evidence. The float thermal helper requires strictly increasing finite real energies, a matching finite Hermitian port, positive finite inverse temperature and resolved positive off-diagonal normalization. It rejects unordered/degenerate spectra and zero/diagonal normalizations rather than claiming support for them. An out-of-range final ratio raises an explicit numerical range error, without interpreting that failure as a divergence of the exact thermal response. Hermiticity and imaginary trace residue use stated numerical tolerances; these are not error enclosures. The fit search is numerical and may need additional global optimization evidence for a use that requires a certified minimum. Normalized-port kurtosis improves scale handling but does not supply a certified error or conditioning bound near a zero fourth-order coefficient.

`CLAIM_CROSSWALK.md` names actual output keys and distinguishes simulations, analytical plotting and checks that exist only in scripts/regression results. It replaces the producer's inaccurate key map without implying complete theorem coverage.

## Preserved outputs in this contribution

`reference_original/results/` contains the fresh unmodified-v2 replay, including all raw trials. `reference_repaired/results/` and `reference_repaired/figures/` contain the final repaired outputs. The recorded numerical implementations match the reviewed source hashes. Verify the stored comparison without rerunning the simulations:

```sh
python verify_repair_outputs.py --original-results reference_original/results --repaired-results reference_repaired/results --output comparison-rechecked.json
```

The summary published here omits worker routing and host-path logs; complete execution receipts are retained in the session evidence record. Program return codes, source hashes, package versions, numerical results and limitations remain inspectable.

The unified patch reconstructs the twelve core repair source/document files. This publication adds the preserved-output instructions above to that README after patch reconstruction; the numerical implementation bytes remain identical to their reviewed hashes.
