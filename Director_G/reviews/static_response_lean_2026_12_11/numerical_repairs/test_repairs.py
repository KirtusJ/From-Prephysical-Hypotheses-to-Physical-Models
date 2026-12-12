"""Targeted regressions for the v2 repairs; no modification of supplied files."""
from pathlib import Path
from fractions import Fraction
import hashlib, importlib.util, json, math, sys
sys.dont_write_bytecode=True
import numpy as np
from types import SimpleNamespace
import replay_01_ground_state_and_twoport as r1
import replay_02_thermal_disproof as r2
import replay_03_kurtosis_aliases_and_benchmarks as r3
import replay_04_finite_bias_noise_and_inference as r4
from numerical_contracts import FrequencyCertificate, model_fingerprint

HERE=Path(__file__).resolve().parent
FIXTURES=HERE/'fixtures'
for relative,expected_hash in json.loads((FIXTURES/'fixture_hashes.json').read_text()).items():
    assert hashlib.sha256((HERE/relative).read_bytes()).hexdigest()==expected_hash
def original(name):
    spec=importlib.util.spec_from_file_location('unmodified_'+name,FIXTURES/'original-v2'/(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
o2=original('replay_02_thermal_disproof');o4=original('replay_04_finite_bias_noise_and_inference')

def must_raise(cls,fn):
    try:fn()
    except cls:return
    raise AssertionError('Expected '+cls.__name__)

checks=[]
H=np.diag([0.,1e-28,1.]);Q=np.array([[0.,1e-13,1.],[1e-13,0.,0.],[1.,0.,0.]])
a=r1.exact_single_port_rs4(H,Q);b=r3.exact_rs_orders_2_4_6(H,Q)
expected=-Fraction(1,10**28)*(10**30+1)/101
assert a['frequency_evidence']['kind']==b['frequency_evidence']['kind']=='exact_encoded_diagonal_bound'
assert abs(a['S_floor']-float(expected))<2e-15 and abs(b['S_floor']-float(expected))<2e-15
two=r1.two_port_exact_corrected(H,Q,Q);assert two['D_AB']<=two['D_mat']
checks.append('weak-line single/sixth/two-port positive regressions with explicit exact-diagonal frequency evidence')
for zero_response_port in [np.zeros((2,2)),np.diag([1.,-1.])]:
    must_raise(ValueError,lambda:r1.exact_single_port_rs4(np.diag([0.,1.]),zero_response_port))
checks.append('single-port zero/diagonal response rejects with an explicit positive-normalization diagnostic')

eps=float(Fraction(3,2**54));Hc=np.array([[1.,eps],[eps,1.]]);Qc=np.diag([1.,-1.])
c=r1.exact_single_port_rs4(Hc,Qc)
assert c['frequency_evidence']['kind']=='estimated_full_gap'
assert Fraction.from_float(c['w_gap'])>2*Fraction.from_float(eps)
cert=FrequencyCertificate(2*Fraction.from_float(eps),model_fingerprint(Hc,[Qc]),'Analytic eigenvalues1±epsilon; externally supplied to this driver')
cc=r1.exact_single_port_rs4(Hc,Qc,certified_w_min=cert)
assert cc['frequency_evidence']['kind']=='conditional_external_bound'
assert Fraction.from_float(cc['w_used'])<=cert.lower_bound
must_raise(TypeError,lambda:r1.exact_single_port_rs4(Hc,Qc,certified_w_min=1.))
bad=FrequencyCertificate(Fraction(1),'not-this-model','fixture mismatch')
must_raise(ValueError,lambda:r1.exact_single_port_rs4(Hc,Qc,certified_w_min=bad))
must_raise(FloatingPointError,lambda:r1.exact_single_port_rs4(np.array([[1.,1e-20],[1e-20,1.]]),Qc))
checks.append('overestimated dense gap labeled estimate; supplied certificate conditional/model-bound; unresolved gap raises clear diagnostic')

E=np.array([0.,1.]);sx=np.array([[0.,1.],[1.,0.]]);sy=np.array([[0.,-1j],[1j,0.]])
sxval=r2.block_expm_thermal_general_np(E,sx,1.);syval=r2.block_expm_thermal_general_np(E,sy,1.)
expected_spin=(.5/(math.cosh(.5)**2)-math.tanh(.5))/math.tanh(.5)**2
assert abs(sxval-syval)<1e-14 and abs(syval-expected_spin)<1e-14
phase_errors=[]
E3=np.array([0.,1.5,3.]);Q3=np.array([[-1.,.3,-.5],[.3,.2,.4],[-.5,.4,.8]])
base=r2.block_expm_thermal_general_np(E3,Q3,1.2)
for angles in [[0.,.3,.7],[.4,-1.,2.]]:
    U=np.diag(np.exp(1j*np.array(angles)));phased=U.conj().T@Q3@U
    value=r2.block_expm_thermal_general_np(E3,phased,1.2);phase_errors.append(abs(value-base))
    assert abs(value-base)<1e-10*max(1,abs(base))
checks.append('complex Hermitian sigma-y and general three-level phase invariance')
for energies,port,beta in [
    (np.array([1.,0.]),sx,1.),
    (np.array([0.,1.,1.]),np.array([[0.,1.,1.],[1.,0.,0.],[1.,0.,0.]]),1.),
    (np.array([0.,1.]),np.zeros((2,2)),1.),
    (np.array([0.,1.]),np.diag([1.,-1.]),1.),
    (np.array([0.,1.]),sx,0.),
    (np.array([0.,1.]),np.array([[0.,1.],[0.,0.]]),1.),
]:
    must_raise(ValueError,lambda:r2.block_expm_thermal_general_np(energies,port,beta))
checks.append('unsupported unordered/degenerate thermal spectra, zero moments, nonpositive beta and non-Hermitian input reject explicitly')
must_raise(FloatingPointError,lambda:r2.block_expm_thermal_general_np(np.array([0.,1.]),np.array([[1.,1e-80],[1e-80,-1.]]),1.))
checks.append('finite exact thermal ratio beyond binary64 range raises an explicit numerical range diagnostic')

inputs=json.loads((FIXTURES/'thermal_120_inputs.json').read_text())
diffs=[];viol=[]
for item in inputs:
    E=np.array(item['E']);Q=np.array(item['Q']);b=item['beta']
    old=o2.block_expm_thermal_general_np(E,Q,b);new=r2.block_expm_thermal_general_np(E,Q,b)
    diffs.append(abs(new-old))
    if new < -1:viol.append(item['trial_zero_based'])
assert max(diffs)<1e-10 and viol==[45,48,71]
checks.append('all120 real thermal results retain classification and stable values')

u=np.linspace(-1.,1.,21);fits=[]
for q in [0.,4.,50.,99.,100.,110.,125.,1000.,1e8,1e12]:
    y=u/np.sqrt(1+q*u*u);fit=r4.spin_shape_fit_details(u,y)
    assert fit['delta']<1e-11
    assert fit['global_optimality_certified'] is False
    fits.append({'q':q,'p':fit['p'],'delta':fit['delta']})
old_bad=o4.spin_shape_fit_compact(u,u/np.sqrt(1+125*u*u))[0]
assert old_bad>1e-3
checks.append('q100/110/125 duplicate-grid defect fixed, ordinary/linear/saturated controls pass; no global-optimality claim')
zero=r4.spin_shape_fit_details(u,np.zeros_like(u))
assert zero['delta_definition']=='zero_data_extension_convention' and zero['parameter_identified'] is False
saved_minimize=r4.minimize_scalar
try:
    r4.minimize_scalar=lambda *args,**kwargs:SimpleNamespace(x=.005,success=False,message='injected unsuccessful bounded solve')
    failed=r4.spin_shape_fit_details(u,u)
finally:r4.minimize_scalar=saved_minimize
assert failed['delta']==0 and failed['p']==0
assert failed['optimization_status']=='partial_optimizer_failure_fallback_used'
assert any(not a['success'] and 'injected' in a['message'] for a in failed['optimizer_attempts'])
checks.append('zero-data convention explicit; injected optimizer failure retained and untrusted candidate excluded')

weak_k=[]
for gain in [1.,1e-5,1e-20]:
    row=r3.exact_rs_orders_2_4_6(np.diag([0.,1.]),gain*sx)
    assert abs(row['K']-5.)<1e-13
    assert row['K_evaluation']['status']=='finite_normalized_port_evaluation'
    weak_k.append({'gain':gain,'chipp':row['chipp'],'K':row['K'],'status':row['K_evaluation']['status']})
checks.append('dimensionless normalized-port K remains5 for weak transverse ports without absolute curvature cutoff')

y0=2*u/np.sqrt(1+4*u*u)+.01*np.cos(3*u)
gain_rows=[]
for gain in [1.,1e160,1e-160]:
    f=r4.spin_shape_fit_details(u,gain*y0)
    T=r4.noise_standardized_rss(f,gain*.001)
    gain_rows.append({'gain':gain,'delta':f['delta'],'T':T,'rss_mantissa':f['rss_scaled']['mantissa'],
        'rss_exponent2':f['rss_scaled']['exponent2'],'rss_float_status':f['rss_scaled']['float_status']})
assert max(x['delta'] for x in gain_rows)-min(x['delta'] for x in gain_rows)<1e-13
assert max(x['T'] for x in gain_rows)-min(x['T'] for x in gain_rows)<1e-9
assert gain_rows[1]['rss_float_status']=='overflow'
must_raise(OverflowError,lambda:o4.spin_shape_fit_compact(u,1e160*y0))
checks.append('nonzero residual at gains1e±160 retains delta/T and explicit physical RSS scale; old implementation fails positive control')

result={'status':'PASS','check_groups':checks,'complex_sigma_values':[float(sxval),float(syval)],
    'phase_errors':phase_errors,'thermal120_max_change':float(max(diffs)),'thermal120_violations':viol,
    'compact_fit_controls':fits,'old_q125_residual':old_bad,'gain_controls':gain_rows,
    'weak_port_kurtosis':weak_k,'optimizer_failure_control':failed['optimizer_attempts'],
    'limitations':'Focused finite controls; numerical minimization is not globally certified; frequency certificate semantics distinguish exact encoded diagonal input, estimated dense gap and unverified external evidence.'}
print(json.dumps(result,indent=2))
