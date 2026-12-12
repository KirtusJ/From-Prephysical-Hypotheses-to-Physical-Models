"""Compare packet outputs and test two corrections. Pass untouched and rebuilt results paths."""
import sys,json,math
from pathlib import Path
from scipy.optimize import brentq
import numpy as np
from scipy.linalg import expm

def check(ok):
    if not ok:raise RuntimeError('countercheck failed')

def difference(a,b):
    if isinstance(a,dict):
        check(isinstance(b,dict) and a.keys()==b.keys())
        return sum((difference(a[k],b[k]) for k in a),[])
    if isinstance(a,list):
        check(isinstance(b,list) and len(a)==len(b))
        return sum((difference(x,y) for x,y in zip(a,b)),[])
    if type(a) in (int,float):
        check(type(b) in (int,float) and math.isfinite(a) and math.isfinite(b))
        return [abs(a-b)/max(1,abs(a))]
    check(a==b)
    return []
def compare(A,B):
    out={}
    for f in sorted(A.glob('*.json')):
        errs=difference(json.loads(f.read_bytes()),json.loads((B/f.name).read_bytes()))
        out[f.name]=dict(numbers=len(errs),max_scaled=max(errs))
    check(len(out)==8)
    u,v=[np.load(p/'table2_raw_trials.npz',allow_pickle=False) for p in (A,B)]
    check(set(u.files)==set(v.files))
    check(all(u[k].shape==v[k].shape and np.isfinite(u[k]).all() and np.isfinite(v[k]).all() for k in u.files))
    out['table']=dict(arrays=len(u.files),max_abs=max(float(abs(u[k]-v[k]).max()) for k in u.files))
    return out

def controls():
    # A non-scalar unitary on the whole system that acts trivially within each sign.
    Q=np.diag([1.,1.,-1.,-1.]);P=(np.eye(4)+Q)/2
    check(np.array_equal(Q@P,P) and np.array_equal(Q@(np.eye(4)-P),P-np.eye(4)))
    # Biased repeatable sign chain.
    T=expm(np.array([[-3.,3.],[1.,-1.]])*math.log(10)/4)
    corr=float(np.array([.75,-.25])@T@np.array([1.,-1.]))
    check(abs(corr+.125)<1.e-14)
    # Two equal intervals from each fresh first report. Invasive reset mixture.
    p=.3674420931;r=.0698676714
    fun=lambda x:4*p*math.exp(-x)-(3+2*x)*math.exp(-2*x)-r
    check(fun(2.3)>0>fun(2.4))
    x=brentq(fun,2.3,2.4,xtol=1e-14)
    q=2*(p*math.exp(x)-1-x)/x**2
    check(0<q<1)
    # Two mirrored branches. At the absorbing endpoint the sign is reversed.
    R=np.zeros((8,8))
    for j in (0,1,2,4,5,6):R[j,j]=-x;R[j,j+1]=x
    sign=np.array([1,1,1,-1,-1,-1,-1,1])
    mu=np.array([q,1-q,0,0,-q,q-1,0,0])/2
    agreement=[float((1+mu@expm(n*R)@sign)/2) for n in range(4)]
    check(max(abs(np.array(agreement[:3])-[1,p,r]))<1.e-13)
    return dict(biased_correlation=corr,rate_times_spacing=x,reset_probability_three_stages=q,agreement=agreement)
if __name__=='__main__':
    out=dict(controls=controls())
    if len(sys.argv)==3:out['fresh']=compare(*map(Path,sys.argv[1:]))
    print(out['controls'])
    Path('countercheck.json').write_text(json.dumps(out,indent=2)+'\n')
