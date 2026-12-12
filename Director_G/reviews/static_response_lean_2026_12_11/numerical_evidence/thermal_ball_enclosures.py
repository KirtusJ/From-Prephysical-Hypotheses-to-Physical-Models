"""Arb enclosures for the 120 specific binary64 inputs, with analytical controls.

Trust boundary: this Python driver and translation, python-flint 0.9.0,
FLINT 3.6.0/Arb and dependencies. This is not a Lean proof or an enclosure
of unknown physical inputs. See NUMERICAL_AUDIT.md for the coefficient identity.
"""
from pathlib import Path
import json, hashlib, time
import flint
from flint import arb, arb_mat, fmpq, ctx

HERE=Path(__file__).resolve().parent
ctx.prec=256

def exact_float(x):
    p,q=float(x).as_integer_ratio(); a=arb(fmpq(p,q))
    assert a.is_exact() and a.fmpq()==fmpq(p,q)
    return a

def calculate(E,Q,b):
    d=len(E); raw=[(-b*x).exp() for x in E]; Z=sum(raw,arb(0)); p=[x/Z for x in raw]
    assert Z>0 and b>0
    B=arb_mat(5*d,5*d)
    for k in range(5):
        for i in range(d):
            B[k*d+i,k*d+i]=-b*E[i]
            if k<4:
                for j in range(d): B[k*d+i,(k+1)*d+j]=b*Q[i][j]
    X=B.exp()
    a=[arb(1)]+[sum((X[i,k*d+i] for i in range(d)),arb(0))/Z for k in range(1,5)]
    ell4=a[4]-a[1]*a[3]-a[2]**2/2+a[1]**2*a[2]-a[1]**4/4
    m1=m2=arb(0)
    for i in range(d):
        for j in range(i+1,d):
            gap=E[j]-E[i]; assert gap>0
            w=(p[i]-p[j])*Q[i][j]**2
            m1+=w/gap; m2+=w/gap**2
    return {'ell4':ell4,'a':a,'M1':m1,'M2':m2,'chi_pp':24*ell4/b,'weights':p}

def record_ball(a):
    return {'decimal_ball':a.str(70),'lower_rational':str(a.lower().fmpq()),
        'upper_rational':str(a.upper().fmpq()),'midpoint_rational':str(a.mid().fmpq()),
        'radius_rational':str(a.rad().fmpq())}

def controls():
    d=calculate([arb(0),arb(1)],[[arb(0),arb(0)],[arb(0),arb(1)]],arb(1))
    p=d['weights'][1]; kappa4=p*(1-p)*(1-6*p*(1-p))
    assert d['chi_pp'].overlaps(kappa4)
    wrong=24*(d['a'][4]-d['a'][2]**2/2)
    assert not wrong.overlaps(kappa4)
    t=calculate([arb(0),arb(1)],[[arb(0),arb(1)],[arb(1),arb(0)]],arb(1))
    S=t['ell4']/(t['M1']*t['M2'])
    x=arb(1)/2; v=x.tanh(); closed=(x/(x.cosh()**2)-v)/(v*v)
    assert S.overlaps(closed) and S>-1 and S<0
    return {'bernoulli_diagonal_chi_pp':record_ball(d['chi_pp']),
        'bernoulli_exact_cumulant_expression':record_ball(kappa4),
        'bernoulli_full_formula_overlaps':True,'bernoulli_odd_omission_disjoint':True,
        'transverse_spin_S':record_ball(S),'transverse_spin_closed_overlap':True,
        'transverse_spin_strictly_between_minus_one_and_zero':True}

begin=time.monotonic(); test_controls=controls()
source=HERE/'thermal_120_inputs.json'; cases=json.loads(source.read_text()); rows=[]; balls=[]
for item in cases:
    assert [float(x).hex() for x in item['E']]==item['E_hex']
    assert [[float(x).hex() for x in row] for row in item['Q']]==item['Q_hex']
    assert float(item['beta']).hex()==item['beta_hex']
    E=[exact_float(x) for x in item['E']]
    Q=[[exact_float(x) for x in row] for row in item['Q']]; b=exact_float(item['beta'])
    calc=calculate(E,Q,b); assert calc['M1']>0 and calc['M2']>0
    S=calc['ell4']/(b*calc['M1']*calc['M2'])
    classification='below_minus_one' if S < -1 else 'above_minus_one' if S > -1 else 'UNRESOLVED'
    rows.append({'trial_zero_based':item['trial_zero_based'],'classification':classification,'S':record_ball(S)})
    balls.append(S)

violations=[r['trial_zero_based'] for r in rows if r['classification']=='below_minus_one']
unresolved=[r['trial_zero_based'] for r in rows if r['classification']=='UNRESOLVED']
minimum48=all(balls[48]<x for i,x in enumerate(balls) if i!=48)
assert violations==[45,48,71] and not unresolved and minimum48
lo=fmpq(-6255995038338907422,10**18);hi=fmpq(-6255995038338907420,10**18)
assert arb(lo)<balls[48] and balls[48]<arb(hi)
summary={'python_flint_version':flint.__version__,'flint_version':flint.__FLINT_VERSION__,
    'precision_bits':ctx.prec,'wall_seconds':time.monotonic()-begin,
    'inputs_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
    'input_contract':'Every stored binary64 input is interpreted as its exact rational value; input balls checked exact.',
    'enclosure_contract':'Arb arithmetic including arb_mat.exp encloses exact finite-dimensional operations; all fourth-order logarithm terms retained. No finite-difference or series-truncation remainder is used.',
    'trust_boundary':'Python, this driver/translation, python-flint, FLINT 3.6.0/Arb and dependencies; not Lean-verified or a physical-input uncertainty bound.',
    'controls':test_controls,'count':len(rows),'violating_ids':violations,'unresolved_ids':unresolved,
    'unique_minimum_is_trial48':minimum48,'trial48_short_interval':[str(lo),str(hi)],
    'trial48_ball':record_ball(balls[48]),'rows':rows}
(HERE/'thermal_ball_results.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k not in ['rows','controls']},indent=2))
