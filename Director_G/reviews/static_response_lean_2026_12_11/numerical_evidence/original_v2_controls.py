"""Portable controls of unchanged supplied v2; retains adverse and passing observations.

Example:
  python delta_controls.py --source ../numerical_repairs/fixtures/original-v2 \
      --thermal-inputs thermal_120_inputs.json --output delta_controls_results.json
"""
from pathlib import Path
from fractions import Fraction
import argparse, hashlib, importlib.util, json, math, sys, warnings
sys.dont_write_bytecode=True
import numpy as np
import mpmath as mp

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source',type=Path,required=True,help='Directory with all four unchanged supplied v2 replay scripts.')
parser.add_argument('--thermal-inputs',type=Path,required=True,help='Exact binary64 thermal_120_inputs.json from the first audit.')
parser.add_argument('--output',type=Path,default=Path('delta_controls_results.json'))
args=parser.parse_args()
SOURCE=args.source.resolve();THERMAL_INPUTS=args.thermal_inputs.resolve()
def module(name):
    spec=importlib.util.spec_from_file_location('v2_'+name,SOURCE/(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
r1=module('replay_01_ground_state_and_twoport')
r2=module('replay_02_thermal_disproof')
r3=module('replay_03_kurtosis_aliases_and_benchmarks')
r4=module('replay_04_finite_bias_noise_and_inference')

def clean(x):
    if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [clean(v) for v in x]
    if isinstance(x,complex):return {'real':clean(x.real),'imag':clean(x.imag)}
    if isinstance(x,np.generic):return clean(x.item())
    if isinstance(x,float) and not math.isfinite(x):return repr(x)
    return x

def capture(fn):
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        try: out={'returned':clean(fn()),'exception':None}
        except Exception as exc:out={'returned':None,'exception':type(exc).__name__+': '+str(exc)}
    out['warnings']=[str(w.message) for w in caught]
    return out

out={'provenance':{'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest()
    for p in sorted(SOURCE.glob('replay_0[1-4]_*.py'))},
    'thermal_inputs_sha256':hashlib.sha256(THERMAL_INPUTS.read_bytes()).hexdigest(),
    'numeric_scope':'Approximate numerical observations against unchanged supplied v2; no enclosure claim.'}}
H=np.diag([0.,1e-28,1.]);Q=np.array([[0.,1e-13,1.],[1e-13,0.,0.],[1.,0.,0.]])
out['weak_line_repair']={'single':r1.exact_single_port_rs4(H,Q),'sixth':r3.exact_rs_orders_2_4_6(H,Q),'twoport':r1.two_port_exact_corrected(H,Q,Q)}
assert out['weak_line_repair']['single']['S_floor']>=-1
assert out['weak_line_repair']['twoport']['D_AB']<=out['weak_line_repair']['twoport']['D_mat']
darkH=np.diag([0.,1e-28,1.]);darkQ=np.array([[0.,0.,1.],[0.,0.,0.],[1.,0.,0.]])
out['dark_line_full_gap_is_conservative']=r1.exact_single_port_rs4(darkH,darkQ)

sx=np.array([[0.,1.],[1.,0.]])
sy=np.array([[0.,-1j],[1j,0.]])
E=np.array([0.,1.]); t=math.tanh(.5); expected=(.5/(math.cosh(.5)**2)-t)/(t*t)
complex_np=capture(lambda:r2.block_expm_thermal_general_np(E,sy,1.))
complex_mp=r2.block_expm_thermal_general_mp([0,1],mp.matrix([[0,-1j],[1j,0]]),1)
out['complex_thermal_phase_control']={'H0':[[0,0],[0,1]],'Qx':[[0,1],[1,0]],
    'Qy_description':'[[0,-i],[i,0]], Hermitian and unitarily phase-equivalent to Qx',
    'S_transverse_closed':expected,'S_numpy_real_Qx':float(r2.block_expm_thermal_general_np(E,sx,1.)),
    'complex_Qy_numpy':complex_np,'S_mpmath_complex_Qy':mp.nstr(complex_mp,40)}

out['thermal_domain_and_range_controls']={
    'unordered_same_spin':capture(lambda:r2.block_expm_thermal_general_np(np.array([1.,0.]),sx,1.)),
    'degenerate_excited_bright_dark':capture(lambda:r2.block_expm_thermal_general_np(np.array([0.,1.,1.]),np.array([[0.,1.,1.],[1.,0.,0.],[1.,0.,0.]]),1.)),
    'zero_port':capture(lambda:r2.block_expm_thermal_general_np(E,np.zeros((2,2)),1.)),
    'diagonal_port':capture(lambda:r2.block_expm_thermal_general_np(E,np.diag([1.,-1.]),1.)),
    'finite_exact_ratio_beyond_binary64':capture(lambda:r2.block_expm_thermal_general_np(E,np.array([[1.,1e-80],[1e-80,-1.]]),1.)),
}
out['absolute_kurtosis_cutoff_control']=[{'gain':gain,'result':capture(lambda:r3.exact_rs_orders_2_4_6(np.diag([0.,1.]),gain*sx))}
    for gain in [1.,1e-5,1e-20]]

gaps=[]
for rational_eps in [Fraction(3,2**54),Fraction(5,2**55),Fraction(1,10**20)]:
    epsilon=float(rational_eps); encoded_eps=Fraction.from_float(epsilon)
    Hc=np.array([[1.,epsilon],[epsilon,1.]])
    computed=np.linalg.eigh(Hc)[0];gap=float(computed[1]-computed[0]);true_gap=2*encoded_eps
    row={'epsilon_hex':epsilon.hex(),'epsilon_encoded_exact':str(encoded_eps),
        'H0':'[[1,epsilon],[epsilon,1]]; exact eigenvalues1-epsilon,1+epsilon',
        'exact_gap':str(true_gap),'computed_gap':gap,'computed_gap_exact':str(Fraction.from_float(gap)),
        'computed_gap_is_lower_bound':Fraction.from_float(gap)<=true_gap,
        'computed_to_true_gap_ratio_exact':str(Fraction.from_float(gap)/true_gap),
        'routine_result':capture(lambda:r1.exact_single_port_rs4(Hc,np.diag([1.,-1.])))}
    gaps.append(row)
out['uncertified_full_gap_controls']=gaps

u=np.linspace(-1.,1.,21); shape_rows=[]
for q in [0.,4.,50.,99.,100.,110.,125.,1000.,1e8,1e12]:
    y=u/np.sqrt(1+q*u*u);delta,rss,p,regime=r4.spin_shape_fit_compact(u,y)
    correct_p=q/(1+q)
    v=r4._basis_fp(u,correct_p);ys=y/np.max(abs(y));a=np.dot(v,ys)/np.dot(v,v)
    correct_delta=float(np.linalg.norm(ys-a*v)/np.linalg.norm(ys))
    shape_rows.append({'q':q,'known_p':correct_p,'p_returned':p,'delta_returned':delta,
        'delta_at_known_parameter':correct_delta,'regime':regime,'rss':rss})
out['compact_shape_grid_controls']=shape_rows

ybase=2*u/np.sqrt(1+4*u*u)+.01*np.cos(3*u)
gain_rows=[]
for gain in [1.,1e160,1e-160]:
    gain_rows.append({'gain':gain,'finite_input':bool(np.isfinite(gain*ybase).all()),
        'input_definition':'gain*(2u/sqrt(1+4u^2)+0.01*cos(3u)); u=linspace(-1,1,21)',
        'result':capture(lambda:r4.spin_shape_fit_compact(u,gain*ybase))})
out['nonzero_residual_gain_controls']=gain_rows

previous=json.loads(THERMAL_INPUTS.read_text())
original_rows=[]
for item in previous:
    E=np.array(item['E']);Q=np.array(item['Q']);b=item['beta']
    value=float(r2.block_expm_thermal_general_np(E,Q,b))
    original_rows.append({'trial_zero_based':item['trial_zero_based'],'S_v2':value})
out['thermal_120_v2']={'rows':original_rows,'violating_ids':[r['trial_zero_based'] for r in original_rows if r['S_v2'] < -1],
    'minimum':min(original_rows,key=lambda r:r['S_v2']),
    'independent_reference':'thermal_120_inputs.json and thermal_ball_results.json, sealed v1 evidence'}

out['overall_scope']='Targeted computational checks. An expected defect observation is retained as an observation, not hidden as a driver execution failure.'
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(clean(out),indent=2,allow_nan=False)+'\n')
print(json.dumps(clean({k:v for k,v in out.items() if k!='thermal_120_v2'}),indent=2,allow_nan=False))
