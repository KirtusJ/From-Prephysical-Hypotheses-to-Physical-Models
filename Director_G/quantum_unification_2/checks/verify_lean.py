"""Build the stated modules from fresh sources in a temporary search path.
Uses an already-built, pinned Mathlib checkout. No network or package changes.
Run: python -IBO -X utf8 checks/verify_lean.py /path/to/mathlib4
"""
from pathlib import Path
from hashlib import sha256
import argparse, json, subprocess as sp, tempfile, os, re, shutil
root=Path(__file__).resolve().parents[1]
src=root/'lean'
pin='c44e0c8ee63ca166450922a373c7409c5d26b00b'
modules={
'HiggsThreshold':'window_limit on_diagonal off_diagonal convex_sinh window_even window_bound box lower_attained supplied upper_attained threshold_box lower_branch unit_possible scaled_ratio continuous_window attainable residual inverse_test matching_projection leading_alignment',
'CrossingOrder':'terminal source_signs switch_sign trichotomy critical',
'RootLift':'even_saturation lift68 lift67 third_column pairing_thresholds primal_square dual_square dual_bound exception_parity',
'RootIndex':'block_schur kernel_unchanged integer_half even_square lifting_step expand_index opposite factor_zero even_triple index_divisible extremal_values',
'RootTriples':'swap_det last_four block_diff ternary_square residual_det ternary_obstruction nonzero_minor dual_completion no_radical_pair norm_eq ternary_sum independent integral_obstruction small_block block_value rad_pair cross_pair no_triple forced orthogonal_product',
'FluxShare':'hidden_even saturated_turn threetoone projected_cap zero_norm lower_norms contraction weighted_floor fraction_value pair_share share_order root_example hidden_class shifted_constraints',
'SplitTest':'squares descent impossible_int impossible_rat dot_pos isometry align_one axes_dot align perpendicular no_axes first_half diagonalize no_visible positive no_room small_columns no_shift square_minimum full_rank_case fixed_ray',
'ChargeBound':'first_atoms merge covers solutions hidden_bound line_min second_min third_min quark_bound weak_line joint_choices joint_bound quarks_attained joint_attained second_joint negative_atom',
'GaugeLattice':'bridge_pair membership simple square levels gap canonical surviving',
'CyclicExtension':'parity kernel_size critical obstruction_degree even_index minimal_index',
'JointCycle':'wtA wtB wtC transverse absorb onto exact_sum residual_pair sharp_arithmetic',
'SecondaryCup':'closed change_middle change_left change_right indeterminacy charts ambiguity rescaling representative correction residual constituents interpolation',
'WeakPairs':'augmented affine directions row_test final_row nullity count one dimensions',
'UnsignedMass':'domain mul_X weight xs_unique phase_elimination necessary_order circle_interval_test R_decreases circle_between cubic signs divided_secant superlevel fit_gap no_three slope both_circles tangent descending_crossing single_contact boundary_envelope must_exceed contact_location encode_positive encode_data choose_sides XWcont inside_fit strict_sides open_at_data open_at_shift robust_split split_open tilt split_exists sharp_test calibrated_boundary',
'ComplexShift':'nonzero_scale invert_gram exact_moduli actual_to_relaxed cone_facts below above rank_one reduce_rank exact_relaxation blend_le le_blend cone_convex relaxed_blend projected_convex interval bridge',
'SoftMatching':'reduction coordinates equivalence coupled_shift exact_coexistence interval_sharp centered max_width projection_formula no_three_edges radial_gap radial_sides radial_zero',
'FilteredFields':'vanish completion highCommutes highTranslate jointCompletion raises oldBoundary noDifferential cluster momentInverse unbrokenNeutral completeBreak chargeBalance',
'HiddenArrows':'targetE targetP targetQ equations sameIdealTest branches level hyperplane noTorsion',
'PhaseClass':'integrated killedByDegree doubleOrder exactFour independent gram pairSums index atLift noCorrection',
'DeckLift':'flagCoeff polarTest hitEq shiftSum oppositeSum corrSum offRadical onRadical row expandRow census gaussProjection nonzeroChoice',
'RootExtension':'bianchi raises liftStep approximate integrate positiveEnergy orbitIsomorphism separateShifts hiddenCompensation visibleCompensation positiveWeights',
'CoupledWindow':'ontoBlock localWindow uniformWindow noUniformity tangentDefect defectNonzero',
'ConeEnergy':'connectedGap cubicBounds inverseMoment primitive modelInt evalInt modelDual slopeConvex middle six chord pieces annularLower fraction cutsExist factor signs modelValid sharp ds de dg dg1 radialConvex energyInequality finiteGap liftedEnergy isotropy separate rankFour fluxSlope integratedSlope',
'GaugeSource':'addThird addFourth twice flip simpleDetermines twoSums samePair twoWind totalSource traceTensor sixTerms adaptiveLower indistinguishable robust midpoint strictGap pairAverage projectedMean orderedFlux uniformSign singletonSide cycleError totientLower denominatorBound',
'PeriodPair':'smallIntegralLift derivativeExclusion factorExclusion symmetricVariation pairedTerm pairedNonzero firstVariationKillsImage factorTests notTwoZeros exceptionalAxes cancelTwo weightBalance pairedMonomial',
'SymmetryArc':'splitDerivative coupledBranch oddSupport fixedWord isolateNormal oneTestSuffices twoProjections criticalProjection schurShift transverseTest sumSymmetry',
'TripleClass':'cycle primitives shiftLeft shiftCenter shiftRight pairing traceFormula transverse oppositeMotion leaveDivisor',
'SpinCounts':'odd_ratios ratio_step ratio_strict odd_reduce two_odd_one_even odd_blind low_waves ff_step vv_step ev_reduce two_even_plus gap_bounds three_even near_crossing integer_cases mixed_separation two_even_one_odd scalar_tail fermion_tail vector_tail full_weight lattice_complex lattice_real',
'HiddenHolonomy':'projector_rigid gap_forces_parallel deficit common_pair independent_partner hidden_balance fixed_beta_bound scaling no_mixing separate_terms orthogonal_profiles coincident_profiles',
'SmallSpectrum':'low_column_bound endpoints factor_positive factor_switch relative_factor static_factor torus_control sharp_remainder crossing_control project_two relative_hilbert mode_polynomial static_square first_mode_guard',
'MarkedResponse':'marked_gram det_bound mode_square stationary_response two_columns contact_matrix persistent_columns contact_inverse disjoint_ratios separate_relative singular_lift lift_attained relative_complement curvature_control yukawa_resolvent mode_tail finite_tail',
'SpectralSampling':'angular_mass spin_polynomials threshold_bounds vector_estimate small_contaminants one_sample spare_slot estimate_min angular_differences angular_estimates bounded_product two_energies three_energies filter_error shape_ratio scaled_overlap count_large',
'JointMatching':'lower_slope unique_target range_ball bijective_left solution_in_box zero_in_box from_rows row_estimate gauge_projections reconstruct_couplings eliminate_scale mssm_one_loop_independence correction_exceeds_residual',
'PositiveBranch':'determinant_bound shift shift_defect phase_failure alpha_bound bound_top lower_minimum scalar_drop interpolate z_chord fade_chord j_cost end_margin begin_margin both comparison faces scalar_box mean_identity thresholds unified below above telescoping no_joint_point exponential_caps exclusion',
'GaugeVacuum':'hidden_bilinear even_square odd_square both_heavy orbit_pair higgs_identity higgs_positive radicand sqrt_floor regular_stationarity shift_control regular_unique stationary_rescale unit_at_input mass_reduction soft_reduction soft_defect kinetic_inversion bilinear_bound bilinear_equality sharp_upper sharp_lower psd_does_not_imply_cap joint_inversion pole_fibre analytic_root_positive',
'MatterMoments':'universal generators projection_eliminates product zero_const below_order at_order as_iterate expansion nine_defects first_unmatched sixth_moment single_measurement sm_determinant projection_capacity threshold_translation case_nine endpoint_bound',
'SpectrumRecovery':'shifted_sqrt bundle_analytic bundle_insert continue_zero separate_min radical_independence part_analytic part_cosh part_sinh evenC_analytic oddH_analytic den_analytic evenC_eq oddH_eq den_eq den_pos oddH_pos polynomial_analytic clear_diagonal diagonal_independence evenProd_mono shape_independence envelope_analytic clear_edge response_independence transition_one transition_equal transition_pair c_nontrivial orientation orientation_ne expand_spectrum finite_spectrum_independence',
'PairCalibration':'axis_values axis_sum axis_neg axis_dot axis_square root_dot twist_apply twist_dot factor_ne twist_norm mixed_indices gram difference_square forced arithmetic obstruction row_sum toReal_mul eigen_commute two_partitions',
'ReadoutWitness':'contribution sum_bound universal rejection small_ratio bounded alternative affine_padding overlap_edges coincidence cutoff equality_case additive buffered arbitrary_gain',
'PhysicalDetector':'bin_transport kinetic defect trilinear pair_factor charged_identity neutral_identity exp_interval spin_prefactor contribution sum_bound universal rejection additive buffered monotone_corners gauss_fourth',
'LinearContrast':'vertex dual_identity optimal unique compact_gap charge matched_total sound loss_threshold uniform_population gain_cutoff round_comoving round_physical',
'TailCriterion':'chart_speed radial uniform swept altered stable_comoving stable_physical tail_error residue_sign after_kick over_test',
'ModeCounts':'comp cyclic positive hs_count nonneg traced upper occupation diagonal expand quadratic determinant cross chordal random_counts budget clock_budget delay_bound error_read complete observed_cap guarded_comoving guarded_physical',
'WeightStrings':'half_pos wt_pos weight_sum weight_moment tilt split_row count_identity two_ends pattern_sum charged_strings strip_constant directional sum_forward sum_backward square_forward square_backward product_mid completions_three truncated_completions full_block full_completions five_rows per_top median_bound neutral_shape whole_error total_error restore joint_budget alt_error control_cap prepared_comoving prepared_physical',
}
def need(p,s):
    if not p:raise RuntimeError(s)
def run(cmd,cwd,env):
    a=sp.run(cmd,cwd=cwd,env=env,stdout=sp.PIPE,stderr=sp.STDOUT,timeout=330,encoding='utf-8')
    need(a.returncode==0,a.stdout[-3200:])
    return a.stdout.strip()
def axiom_report(lines,expected):
    out={}
    for line in lines.splitlines():
        m=re.fullmatch(r"'([\w.]+)' (?:depends on axioms: \[([^\]]+)\]|does not depend on any axioms)",line)
        need(m is not None and m[1] not in out,line)
        keys=m[2].split(', ') if m[2] else []
        need(set(keys)<={'Classical.choice','propext','Quot.sound'},line)
        out[m[1]]=keys
    need(list(out)==expected,(out,expected))
    return out
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('mathlib',type=Path)
    ap.add_argument('--lean',type=Path,default=Path.home()/'.elan/toolchains/leanprover--lean4---v4.19.0/bin/lean.exe')
    ap.add_argument('--save',type=Path)
    ap.add_argument('--only',nargs='+',choices=sorted(modules))
    a=ap.parse_args()
    selected={k:v for k,v in modules.items() if not a.only or k in a.only}
    files={p.stem for p in src.glob('*.lean')}
    need(set(modules)==files,'check all declared sources')
    need(bool(selected),'no module')
    ml=a.mathlib.resolve()
    lean=a.lean.resolve()
    need(lean.is_file(),'point --lean to Lean 4.19.0')
    need(shutil.disk_usage(tempfile.gettempdir()).free>512*2**20,'insufficient scratch')
    env=dict(os.environ,LEAN_NUM_THREADS='1',LEAN_ABORT_ON_PANIC='1')
    need(run(['git','rev-parse','HEAD'],ml,env)==pin,'mathlib revision')
    version=run([lean,'--version'],ml,env)
    need('4.19.0' in version and '6caaee842e94' in version,version)
    result=dict(version=version,mathlib=pin,proofs={})
    print(version,pin,flush=True)
    with tempfile.TemporaryDirectory() as td:
        d=Path(td)
        builds=[ml/'.lake/build/lib/lean',*sorted((ml/'.lake/packages').glob('*/.lake/build/lib/lean'))]
        need((builds[0]/'Mathlib').is_dir(),'build Mathlib first')
        env['LEAN_PATH']=os.pathsep.join(map(str,[d,*builds]))
        for mod,names in selected.items():
            f=src/(mod+'.lean')
            text=f.read_text(encoding='utf8')
            need(not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|implemented_by)\b',text),mod)
            ns=re.search(r'^namespace (\w+)\s*$',text,re.MULTILINE)
            need(ns is not None,mod)
            need(ns[1]==mod,mod)
            declared=re.findall(r"^(?:theorem|lemma) +([A-Za-z0-9_']+)",text,re.MULTILINE)
            need(declared==names.split() and declared,mod+' coverage')
            fullname=[ns[1]+'.'+s for s in names.split()]
            shutil.copyfile(f,d/f.name)
            lines=run([lean,'-j1','--root='+td,'-o',mod+'.olean',f.name],d,env)
            records=axiom_report(lines,fullname)
            need((d/(mod+'.olean')).is_file(),mod)
            result['proofs'][mod]={'sha256':sha256((d/f.name).read_bytes()).hexdigest(),'axioms':records}
            print(mod,len(records),'PASS',flush=True)
    result['total']=sum(len(m['axioms']) for m in result['proofs'].values())
    print('PASS',len(selected),'files,',result['total'],'selected declarations')
    if a.save:a.save.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
