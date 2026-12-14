# Failed predicates at predicate level, keyed (4 December 2026)

Derived from `false_predicate_inventory.csv.gz` by keeping key paths that end in `/passed` (or a summary key such as `P5`). Every row occurs in `edition/COMPUTATION/Baseline_Additions/` and, except R8, as a byte-identical copy under `Director_Z/computation/`. The remaining 3265 distinct false values in the raw inventory are per-row data (hypothesis flags, per-carrier tables), not predicates; that sorting was done by key shape, not by reading each program, and is the weak point of this list. The count, 18, agrees with GPTAuditor 3's bounded count.

| # | Result file | Full predicate key | Disposition on record |
|---|---|---|---|
| 1 | `Block_Law/results_gauge_bl.json` | `summary[0]/P5` (Fourier d = q = 3) | No prose disposition under this key; the dimension-three outlier is in the bridge register (auditor's reading, not rechecked here). **Open.** |
| 2 | `Block_Law/results_poly_bl.json` | `[85]/passed` (Q4) | `poly_bl.py` docstring; outlier scan |
| 3 | `Bounded_Order_Confinement_Results.json` | `C1_bands_flat_for_orders_2_3_4_and_dispersive_for_8_12_24` | Named in Z5-02 only; consistent with G10 §Assumptions (7). No earlier prose disposition. |
| 4 | same | `C1b_localized_start_stays_bounded_for_orders_2_3_4` | as 3 |
| 5 | `Continuation_Selection_Results.json` | `S5_linear_gain_oscillates_and_periodic_staircase_drifts` | Z-049, REFUTED_IN_SCOPE (recorded as "S5", not per key) |
| 6 | same | `S5_superlattice_bands_have_nonzero_group_velocity` | as 5 |
| 7 | `Degree_Two_Quadratic_Rule_Results.json` | `Q1_consistent_modulus_rule_is_quadratic_on_40_degree_two_signed_carriers` | Addendum Z5; Z-057 |
| 8 | `Fourier_Blocks_Any_Degree_Results.json` | `A1_dimension_is_half_the_totient` | Addendum Z18 (Z-108) |
| 9 | same | `A3_controls` | Addendum Z18 (Z-108) |
| 10 | `Kernel_Rules_General_Followup_Results.json` | `G2b_two_registers_with_the_hypothesis` | Named in Z5-02 only: coverage failure (one carrier qualified) |
| 11 | `Kernel_Rules_General_Results.json` | `G4_at_least_three_carriers_with_the_hypothesis_in_each_family` | Addendum Z10 |
| 12 | `Kernel_Rules_Results.json` | `K1_dimension_of_consistent_kernels` | Addendum Z9 |
| 13 | same | `K2_consistent_kernels_change_sign_under_the_central_element` | Addendum Z9 |
| 14 | same | `K3_odd_characters_and_lift_kernel_in_even_characters_out` | Addendum Z18 |
| 15 | `Modulus_Rules_and_Local_Spectra_Results.json` | `M1_consistent_modulus_rule_is_quadratic` | Z-054 |
| 16 | same | `L3_staircases_of_order_3_4_6_confine_and_order_2_does_not` | Z-049 |
| 17 | `Ray_Error_Scaling_Results.json` | `E1_residual_after_offset_scales_as_first_power_of_the_field` | G10 ray section; Z-050 |
| 18 | `Reversible_Walk_Rays_Results.json` | `R8_residual_below_0.02_site_after_connection_offset` | Z-039 |

Unparsable JSON files (3 paths, 2 distinct): `Vertex_Law/run1_crash_partial_output.json` and `Character_Separation/two_rail_start/result_v1.json` (empty). Both are crashed first runs kept on purpose and named as such in their folders.

All 18 reproduce byte for byte in the rerun of this comb; they remain failures.
