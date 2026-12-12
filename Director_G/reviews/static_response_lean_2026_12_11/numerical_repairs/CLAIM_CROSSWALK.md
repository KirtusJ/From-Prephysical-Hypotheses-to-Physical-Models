# Executed output crosswalk for the numerical repairs

This is a mapping of computational artifacts, not a claim that numerical checks prove every theorem. Keys below are actual top-level JSON keys unless a deeper path is shown. Replays create the corresponding files under `results/`.

| Artifact | Actual location | Meaning and limit |
|---|---|---|
| V system | `replay_01_results.json`: `v_system` | Floating coefficient calculation and frequency evidence. |
| Weak-line regression | `replay_01_results.json`: `weak_line_regression` | The formerly omitted tiny line is retained; the exact decimal floor has an additional 10⁻²⁸/101 term beyond −100/101. |
| Degenerate excited star | `replay_01_results.json`: `krylov_star_leakage` | One finite invariant-sector fixture. |
| Pauli two-port result | `replay_01_results.json`: `pauli_twoport` | Symmetrized moments and mixed curvature. The unsymmetrized +i assertion is in replay 01 source/stdout, not a separate JSON sign key. |
| Negative denominator and spin examples | `replay_01_results.json`: `negative_DAB_example`, `remark7_free`, `remark7_int` | Explicit finite fixtures. |
| Independent two-port comparison | `replay_01_results.json`: `complex_500_max_diff` | Maximum numerical discrepancy across 500 seeded cases; not a universal proof. |
| Matrix-floor examples and survey | `replay_01_results.json`: `matrix_optimality_table`, `spectra_5000` | Finite constructions and 5,000 random spectra. Sharpness beyond those points needs the analytical argument. |
| Four-level thermal examples | `replay_02_results.json`: `four_level_benchmarks` | Arbitrary-precision dual-route observations, not certified intervals. |
| Tilted-spin examples | `replay_02_results.json`: `tilted_two_level` | Both signs at the tested temperatures. |
| Random thermal survey | `replay_02_results.json`: `random_curie_120` | Minimum/index/count for the fixed real seeded batch. The regression checks all 120 values. |
| Figure 1 four-level curves | `replay_02_results.json`: `fig1_data` | Shared saved simulation data. The transverse-spin curve is plotted analytically by the figure script. |
| Table 1 benchmarks | `replay_03_results.json`: `table1_benchmarks` | Each entry includes frequency evidence and a normalized-port K evaluation status. A dense computed gap is an estimate. |
| Dense zero-W2 and Kerr tests | `replay_03_results.json`: `dense_W2_zero_100`, `positive_kerr_20pt_max_err` | Finite numerical identity comparisons. |
| Thermal spin formula checks | `replay_03_results.json`: `thermal_spin_K_50digit_max_err` | Taylor-versus-closed-form agreement at six points. This key does not certify strict monotonicity on an interval. |
| Hidden/fixed-gap families | `replay_03_results.json`: `hidden_gap_3level`, `fixed_gap_4level` | Tested family members; exact formula arguments establish the corresponding limits. |
| Alias, mimic and convergence | `replay_03_results.json`: `alias_2spin_max_diff`, `zero_T_thermal_mimic`, `transmon_convergence` | Finite checks and numerical convergence evidence. |
| Random kurtosis range | `replay_03_results.json`: `random_1000_K_range` | Sample extrema; not a proof of unboundedness. |
| Polynomial bias and Monte Carlo | `replay_04_results.json`: `truncation_bias`, `mc_kurtosis` | Results under the specified finite design. |
| Table 2 | `replay_04_results.json`: `power_audit` | Drive/model-specific rates and individual confidence intervals. |
| Table 2 trial statistics | `table2_raw_trials.npz` | Delta and T arrays with 2,000 entries each; not every noisy observation or calibration trial. |
| Compact/gain repair controls | `validation_summary.json`: `focused_regression` | Additional q values, complex phases and nonzero-residual gain controls; not a global optimizer certificate. |
| Repaired output comparison | `output_comparison.json`: `rate_comparisons`, `shared_json_comparisons` | All 28 counts and their intervals unchanged; every shared numerical change retained. |
| Figure 2B | `replay_04_results.json`: `power_audit` | Bars read the exact saved 2,000-trial rejection rates. |
| Figure 2A | `generate_paper_figures.py`: `make_fig2` | Analytically plotted Kerr curve and a displayed mimic reference; it does not read a nonexistent `figure2_data` key. |
