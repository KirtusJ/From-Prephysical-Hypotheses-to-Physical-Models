"""Build the stated modules from fresh sources in a temporary search path.
Uses an already-built, pinned Mathlib checkout. No network or package changes.
Run: python -IBO -X utf8 checks/verify_lean.py /path/to/mathlib4
"""
from pathlib import Path
from hashlib import sha256
import argparse, json, sys, subprocess as sp, tempfile, os, re, time, shutil
root=Path(__file__).resolve().parents[1]
src=root/'lean'
pin='c44e0c8ee63ca166450922a373c7409c5d26b00b'
modules={
'GaussMove':'parity descend pair_wt align alignOnce mismatch',
'LabelSums':'',
'FixedLevel':'even_zero sum_zero deep_zero fixed_zero',
'FourLabels':'err_zero four_labels calibrated',
'ThreeLabels':'same_mass qzero qpos qbasis three_labels separated',
'BlankTrade':'blank_trade one_sixth attainable',
'Cross':'no_third addL skew square_negative',
'MarkedSums':'inner_pair mixed_weight dark_weight count_nonneg',
'RouteMixture':'read_marker no_correlated_copies match_slots form_eventually count_or_wave',
'FinitePanels':'to_tests finite_panels',
'OneHistory':'history_lower primary_attain primary_lower small_attain small_lower power_cap',
'RayChain':'ray_invariant ray_no_return colorAlt colorMatches even_formula strict_error',
'TritTest':'table robust witness',
'SixSlots':'sixth slots',
'PanelForty':'one_sign forty forty_stability',
'RandomWidth':'prime_hit both_hits cost_cases collision_tail random_coordinate necessary_tail level_mixture',
'RotationTest':'loss_scale rotation_moment rounding_error coefficient_limit cap_remainder net_witness',
'SparseLift':'enters sparse clip_range bernoulli correction thin fallback',
'PrefixCost':'interpolation kraft frontier',
'CellTransfer':'compose unit_row mean_parent real_part signed_cross',
'ThreePlanes':'spectral_guard focus_trace focus_floor focus_flag bright bright_average bright_total',
'QutritCover':'overlap_floor qutrit_angle mass_ratio trial_three trial_four fallback_balance',
'QutritSpread':'determinant straddling bounds tangent mixing total_spread',
'ThresholdLaw':'exchange triangle low middle high radial adjust',
'FluxTensor':'columns flux plus_bound minus_bound',
'FluxCost':'charge lower_core local_bound trial_cone sharp',
'FieldCross':'null_pair axial contact shell transverse directions block_low block_high',
'Enclosure':'alternate alternating_triple',
'TidalWindow':'timing tail harmonic angular monopole hexadecapole',
'TidalMoment':'shifted plateau',
'WeightedTail':'fill order',
'Visibility':'spin_squares crossed low_bound witness_bound filter loop',
'ProbeWitness':'complement scalar product ensemble conjugate_norm four five_settings score_mean mean_bounds calibration',
'CommonPlanes':'negative_block symm orth restrict_eigen small',
'PhaseTest':'interval coarse affine angle_real plane',
'SineProbe':'basis_cover amplitude terms uniform_error partition sine_error choices transfer coherent_cost',
'ConeRows':'h1 h2 h3 h4',
'ConeTerms':'val_term val_total accepted',
'ConeBound':'recurrence halving budget pressure',
'ConeRayleigh':'pair schur gap_lt low high four',
'GaussianOrder':'positive_step exp_one exp_gram price kernel_ratio',
'PairedEvidence':'tensor wins filter_product fidelity filter_corners success mgf',
'OneLayer':'response leakage residual exact_ceiling rigidity',
'SmallPair':'occupation bounds oriented positive negative survives erased',
'LabelGrid':'normalizations first_three last_eight normalization_sum beyond',
'PhaseGrid':'vanishing perturb count',
'FinitePort':'recurrence propagated selected rigid',
'SquareWeights':'shift edge step axis growth',
'EnergyProjection':'difference minimum defect value bounds uniform',
'SignedRows':'compare absorb uniform_output signed_input',
'EnergyTangent':'slope_ratio logs tangent',
'EnergyAllocation':'inverse pair cancelled small combine split',
'BoundaryValue':'collapse variation boundary_limit',
'LeafMetric':'palatini selectorEquation blocks positive',
'VisibleCone':'sphere heredity blocked earliest hidden_core no_wrap',
'LateSymplectic':'vertical reconstruct',
'RemoteRead':'recover read cancel',
'InitialFrame':'flow_bound momentum energy energy_flow',
'ConformalPulse':'rescale ambiguous potential cancellation moment fixed_input null_input',
'PulseBound':'displacement channel tighter_pair mid_identity central paired_probe',
'SmallReadout':'onto coverage scaled',
'CommonProfile':'glue realize',
'FourierControl':'shells transfer partials',
'PairWitness':'reversed one_pair rank_loss',
'PureBridge':'shear inverse complex_structure weighted separate',
'JetRank':'expand samples values kill identify root_nonzero degree jets',
'TailSelection':'tail_max choose separation',
'PulseAlias':'centered_cubic rescue filter projected recover_time fold two_branches monotone_branch collision tilt normalized_difference',
'TreeFrames':'multiplicative conjugate child_swap recover diagonal pole dimensions',
'ProbeStability':'perturb unique recovery bank',
'WaveProduct':'move_box product_jet diagonal split low_cos low_sin cross',
'PairPlane':'det virtual differentials total_zero degrees',
'LimitStencil':'annihilator reduce collapse',
'PulseCopies':'off_diagonal independent advantage testing gaussian',
'SignDimension':'small_volume choose_scales halfstep zero_dimension',
'WidthBudget':'tails step forward power_gap tail_step backward',
'SignInverse':'stabilize branches reach signed_digit',
'SignResolution':'ordered_cost sublinear three_patch error_budget',
'TimeWaves':'pass van lower diagonal distribute top independent',
'GramCongruence':'preserve single common',
'AnalyticGram':'signs global',
'MetricJets':'spatialTrace curveFourth contraction second third sixth eigen curvature',
'CurveMoments':'times lower leading centered same separate anti',
'EinsteinRates':'waveEnergy propagate focus decay onset',
'PlanarShell':'proj chord twice projective variance affine',
'WindingPair':'length residues distinguish content',
'ShapeCircle':'normal freeTrace solve lift fixed',
'NullCurrents':'nullForm charge primitive integrate average',
'PairedWaves':'product mixtures allOutcomes measured negative classical fullScore',
'MetricTrace':'component metricLower atCurvature radial squareCompletion reciprocal laplacian',
'EndpointTest':'split change window lower noJointReturn',
'ShiftPeak':'tilt other maximum',
'ShearScale':'rotational angular free dilation radialFour radialSix finite inverseSeries coefficient',
'TagLower':'row frobenius obstruction',
'EdgeShift':'matrix crossed split square coefficients scaled correction top ratio',
'VolumeMatch':'halfDensity mixed logLocal difference localShift detShift matchOne matchTwo finiteResidual lowResidual',
'GradientWindow':'dual test split equality frontier lowerLine',
'SignedShells':'strip unweighted parity exceptional lowOrders',
'MomentTransfer':'smallPart largePart endpoint mixture',
'SpectralTest':'tail radial vacuum',
'PairCommutator':'pair telescoping vacuum',
'SoftGram':'cross generating surplus variance varianceBound same opposite angular coefficient',
'LatticeJet':'fourth sixth midpoint midpointLoss sixthHeat midpointQuadratic volumeResidual',
'CreatorEstimate':'cross creator pairScale',
'VisitAlgebra':'parity odd widths moments forced scaling',
'VisitClock':'noFlat hasSlope moments flat3 duty',
'VisitAnalytic':'bounded rectangle vertical realOnRay endpoints uncertainty',
'SpinRows':'same split flat obstruction openBox shift closedBox',
'SpinDFT':'orth invert uniform',
'SpinCharge':'parityPeriod evenRoot sameParityLaw',
'SpinAngle':'zero flip absolute multiples reach edge supported endpoints erase',
'SpinBudget':'evenSquares oddSquares oddTotal evenTotal price sharp',
'NoiseJet':'flat.add flat.mul remainder step unique',
'NoiseDecode':'act inj read flat_one last recover',
'NoisePole':'complete forced bracket first',
'NoiseRange':'small large cost trace closeEdge',
'NoiseReach':'outward inward blind',
'ShellBudget':'combine normalized price excess minimum normalizedCost cancel quadratic',
'ShellShear':'reverse onto bijective preserves symplectic',
'ShellSplit':'complement everyIndex everySource exactPermutation noLoss',
'ShellGraph':'bilinear divergence reference wins both',
'ShellMoments':'row both shrink',
'ShellRange':'completion symplectic gram support occupancy positive excited',
'ShellMesh':'absorb annuli packed split solidAngle balance chain',
'WindowClock':'fit good mono step pad price advance repeatBound overtake dominate',
'WindowCycles':'reverse join shortcut closePaths along forced treePaths allPositive',
'WindowLift':'original twoMidpoints legs limitPass causalOpen CauchyMargin order',
'WindowProjection':'debit twoProjections nearby orient commonTarget safeLift unstable',
'WindowGrowth':'smallProfile divisor floorUpper floorLower quotient growth close scale price',
'DensityLoops':'block two three four traces scaleTwo weights transverse scales polarization negative',
'DensitySlopes':'shape pIdentity qIdentity increasing lower upper slope oneTurn secant',
'DensityBoxes':'logform sides reverse small large witness scale overlap',
'DensityGain':'density massScale determinant injective magnitude response',
'DensityDirections':'cover phase strict invert',
'DensitySpectrum':'addRoot vanishing isolate uniqueness multiplicities',
'DensityRoute':'identity solve straight transverse separate detector zeroFactor legAssignments',
'DensityFusion':'commutator mixed recover trace transverse timeCross spaceCross tensorMass meanScale',
'DensityJets':'consecutive positive first pivots later scalarCancel angular difference scalarThird',
'DensityTilt':'massSecond massFirst total even indistinguishableAtRest secondDifference flatTrace',
'GapDynamics':'preserve cost sym kernel difference floorEnergy rootTest coefficient',
'GapCrossover':'parameter scaled remainder minimal unique massless squareCost',
'GapResidues':'phase modulus realNode splitSquare num denominator simplifyWeight interpolation',
'GapContraction':'compress shifted cancellation costRange mixDet geometric mix',
'GapPanels':'divisor squareDisk diskSum tail moment positiveExact',
'GapBeam':'boundary stencil sumByParts relation norm total closed residual sharp',
'FlatRatio':'slope den_slope den_pos slope_bound weight_bound upper_den product_sinh tangent direction geometry ratio_lower strict_third excludes_balance',
'FlatStress':'null trace vacuum_shift flat_sign mode stationary escaped endpoint time_scale',
'FlatPrepare':'det_identity sufficient low added_cost annulus adjustment reserve',
'FlatProfile':'unit divided first_image pressure_image higher zero_mass mismatch mass_operator',
'FlatMotion':'diff_vector diff_massive difference scale triangle transverse circle_front edge',
'FlatWindow':'mode_bound determinant sample strict',
'RadStress':'components constantShift crossCoefficient traceVacuum vacuumSign vacuumCurvature shape solution balance twoJets obstruction',
'RadShell':'origin inner radial quarter mismatch defect epoch comparison',
'RadCost':'critical excess resolved bound attained grid highCoefficient',
'RadChord':'inverse power point quad chord slope',
'RadDual':'tangent scale gap minimum equal lowEndpoint lowerZero sharpZero',
'RadPositive':'det excess high low mixedPrice cancellation tune core',
'SpectralFlat':'sandwich upper err bound flat',
'SpectralTensor':'angular tensorDensity traceDensity exchange kinetic cutTrace mismatch',
'SpectralPositive':'component plane point imagNumerator negative noZero signed',
'SpectralThreshold':'root summability boundary bump weight',
'SpectralEdge':'width bandEnd outer strip mass bound extraPole',
'SpectralPole':'low mono existsRoot uniqueRoot derivativeSign angularDerivative',
'SpectralPlateau':'certificates derivative integrals evenBudget both',
'WardBound':'diagonal linear_term dual weighted_bessel finite_floor',
'WardWedge':'opposing_slopes null_form positive_margin scaled_margin compact_transition graph_lower',
'WardHeat':'heat_derivative rate_positive exponent_floor rate_floor normalized_floor attenuation',
'WardClock':'cosine_pair double_count trace_floor pair_sum absorb cutoff_ratio off_origin duration_fit',
'WardTrace':'gram_bound weighted_rows cutoff_contract collective weight_independent finite_duration',
'WardKernel':'mass_reproduction contraction symplectic initial unequal_frequency difference_weight frequency_type',
'WardTransfer':'square_to_trace channel_normalization packet_sign concrete_packets energy_identity strict_pair radial_pair scaling',
'WardSampling':'energy_sum sampling_trace operator_diagonal spectral_row',
'PhaseColumn':'phase_choice partition_cost coordinate_cost coarsening perturbation',
'PhaseCluster':'spatial_budget band_fraction separation no_small_pair no_convergent_subsequence noncharacteristic',
'PhaseReturn':'return_column column_bound index_bound spin_parameter conditional_compose geometric occupancy_ceiling',
'PhaseBessel':'transform weighted_derivative weighted_anti one_stationary log_sign',
'PhaseWeight':'divided_identity divide_annihilator zero_safe multiply_annihilator zero_weight_bound',
'PhaseDamping':'sandwich high_sheet low_sheet strict_all damping_gap',
'PhaseMehler':'square_column root_column fourth_power odd_harmonics alternating_harmonics coefficient intermediate',
'PhaseLens':'inside_cylinder sweep margin height grid_error',
'FluxSpeed':'g_deriv b_deriv rise tangent_exists excess_deriv reflect_sin support expected',
'FluxWedge':'antisymmetric algebraic bianchi general ricci euclideanGram collinear_estimate',
'FluxCharge':'trace_sign spatial_trace divergence shell locality_obstruction buffer',
'FluxMoment':'angle_pos tends quotient limit_value finite_test moment_bound law',
'FluxFold':'argument cosine sine folded_cost fold_control distance near_grid relative_bound',
'FluxCommutator':'right left square two_squares nested recover',
'FluxFilter':'on_eigenvector filter_zero filter_one create rotation_plane commutation',
'FluxSignal':'chord odd_modes shear_norm energy_budget packet_ratio leading choose_cost',
'CylHistory':'component complete summed column rigidity balance',
'CylStrip':'sharp head remove all_zero power exact_order fractional',
'CylSlice':'full test slice_vector independent centered scalar',
'CylTimes':'difference powers gaps order labels',
'CylFilter':'phase diff product bound limit vanish positive',
'CylOverlap':'shift normal positive rows schur finish',
'CylTail':'remove_min tends dyadic tail clip limit',
'CylEnclosure':'step_mono law_mono bracket shift kernel',
'CylReturn':'left right negative spectral restored detuned loss',
'CylTuning':'crossing uniqueness reflection measured identify',
'CylRange':'contour jet energy logarithm scale squeeze',
'CylModes':'resolvent truncation cover subsequence',
'DriveFrame':'fromLower toLower rightColumn leftRow generator transport reduced check',
'DriveChain':'right_stable matrix_products kernel_value first_support gap',
'DriveIntegral':'pairing exact_pair test_bound scale isolate',
'DriveDamping':'cancel control weighted strip orthogonal bare',
'DriveShift':'forward_closed shift_cancel backward_closed all_times restricted',
'DriveDual':'ratio contact bias value supporting budget_tight lossless',
'DriveThree':'derivative deriv_pos convex_gap balance average strict_improvement',
'DriveInterval':'width lobe pair vote better vote_mono phase_cost exponential',
'TimingSchur':'entry row columns block_bound cross',
'TimingModes':'prefix_sum row_prefix root_ne_one eigen_product eigen distinct_cancel',
'TimingRank':'chord scalar_tail tail small_term small_sum rank_estimate',
'TimingFlow':'root_identity root_bound fourth_bound pair_lower via_mixture absorption time_interval boundary integrated',
'TimingOverlap':'quarter_sum geometric from_first overlap count',
'TimingInterpolation':'subtract_quad subtract_linear adjusted_concave interpolation cell first_cell',
'TimingWindows':'combine desired preemption covered inactive mixture early net',
'TimingGibbs':'log_term binary compare weight deficit slack second_moment',
'TimingSine':'product step_difference telescope sum_cos overlap normalization',
'TimingProfile':'rate cumulative endpoint height averaged slope_gain margin',
'TimingSector':'same_label relative both transfer matching compression commutation',
'TimingLocal':'band outside interval phase term squares',
'RingsWalls':'match_static rates dust capacity wall_surplus ceiling doubled sharp_choice',
'RingsVirial':'current weighted potential gradient correction window bound',
'RingsParity':'odd_int odd_product bessel integral_sum twice_sum parity nonzero',
'RingsMoments':'separate triangular independence',
'RingsCrest':'times_sine half_angle times_cosine crest seven saturated',
'RingsCone':'first greatest construct ratio',
'RingsRates':'diff slope material reversal increasing',
'RingsResonance':'coefficient asymptotic gain choose',
'MotionFlux':'pressure work balance tangent geometry lower measure',
'MotionWall':'force constraint cone acceleration',
'MotionGap':'scale lower clearance',
'MotionNull':'split reflected orientation positive nontrivial determinant',
'MotionBalance':'current impulse inner loss layer speed',
'MotionCanonical':'split branch product outer rate cancellation',
'MotionBoost':'timecomp timejump spacejump norm transverse',
'MotionLayer':'energy duration',
'OpticalMirror':'doppler adapted curvature rigid',
'OpticalReturn':'symmetrize parity positive rayA rayB logWeight',
'OpticalOrbit':'matchCone turning boost orbit nonzero',
'OpticalMoment':'weightedPair termBound tailPower fluctuation',
'SolderCone':'auxiliary gap cone parallel neutral radiusRatio reducedScalar magneticFloor',
'SolderSymbol':'invert characteristic fast transverse ordinary',
'SolderCCR':'product squares nested obstruction',
'SolderTuning':'radical nullRadical cost common critical squareTerm',
'CrossGeometry':'eins crossing tangency upper lower',
'CrossWronskian':'derivative residue line conjugate constant gram noZero light',
'CrossContinuity':'pole oneLine',
'FoldWaves':'reciprocal_bracket tuned_transverse speed_product unavoidable optimum',
'FoldTriad':'expansion energy_at_root flow_D flow_J endpoint forcing other_root regular_bound',
'FoldPulse':'derivative_r derivative_V gauss second_derivative reconstruct initial_pulse',
'FoldMass':'sum_positive sum_bound determinant',
'FoldResidue':'nilpotent parametrix add_logs',
'FoldDetector':'pulse_positive equal_density gram pulse_cross separation',
'GramThreshold':'comass_identity comass saturation complex_entry gram_cross threshold_value marginal_failure below',
'GramInclusion':'schur positive_quadratic estimate neighborhood explicit_radius shifted_root',
'GramAligned':'split deviation balanced slower equality_forbidden longitudinal cone_speed',
'GramCovariance':'radius_tenth nuclear enough_margin magnetic_sign magnetic_endpoint',
'GramControls':'first_integral conserved_stress dominant born_check poles pole_mismatch',
'StressEdge':'gram_max cauchy_margin small_gap edge_absorption endpoint wide adverse negative',
'StressClock':'clock boost trace_index shoulder_bound short_bound sharp_family delay_bound resolutions spectrum',
'StressSpin':'stress_trace crossed moment same opposite crossover perturbative polarization spin_one_residue contact_subtract',
'LinkSpectrum':'minimum missing_direction neutral_rotation splitting strict_order coupling symmetric_count index',
'LinkMagnetic':'chiral_norm split split_origin jacobian_ray zero_family critical gaussian_real gaussian_imag longitudinal',
'LinkRunning':'projection D_margin G_margin bound completion rate angle uniform small_remainder',
'RigidVacuum':'mass_identity no_flat_point rank_trace constant_rank one_constant tracefree ten_block signed_pair',
'RigidRunning':'gamma gauge_margin ratio_bound inverse_relation active_ray slope_split tree_match late_exclusion',
'RigidLevels':'vacuum_contraction vacuum_gap exclude_four_one left_max right_max admissible',
'BundleCharge':'line_index component integrated finite_charge equal_columns row_intersection normal_slot',
'BundleMoment':'obstruction projection residual_nonneg lower attains nonzero offdiag'}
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
    a=ap.parse_args()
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
        for mod,names in modules.items():
            f=src/(mod+'.lean')
            text=f.read_text(encoding='utf8')
            need(not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|implemented_by)\b',text),mod)
            ns=re.search(r'^namespace (\w+)\s*$',text,re.MULTILINE)
            need(ns is not None,mod)
            fullname=[ns[1]+'.'+s for s in names.split()]
            shutil.copyfile(f,d/f.name)
            lines=run([lean,'-j1','--root='+td,'-o',mod+'.olean',f.name],d,env)
            records=axiom_report(lines,fullname)
            need((d/(mod+'.olean')).is_file(),mod)
            result['proofs'][mod]={'sha256':sha256((d/f.name).read_bytes()).hexdigest(),'axioms':records}
            print(mod,len(records),'PASS',flush=True)
    result['total']=sum(len(m['axioms']) for m in result['proofs'].values())
    print('PASS',len(modules),'files,',result['total'],'selected declarations')
    if a.save:a.save.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
