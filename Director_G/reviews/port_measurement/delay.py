"""Independent matrix, rational and interval tests for the delay protocol."""
import math,json
from pathlib import Path
import numpy as np
from scipy.linalg import expm,block_diag
from flint import arb,ctx
import sympy as sp
ctx.prec=192
def need(ok,msg):
    if not ok:raise ValueError(msg)
def op(x):return float(np.linalg.norm(x,2))
x=np.array([[0.,1.],[1.,0.]])
Q=block_diag(x,x)
def mat(d):return block_diag(0.,[[4-d,np.sqrt(d*(2-d))],[np.sqrt(d*(2-d)),d]],2.)
def obs(H,t):
    U=expm(-1j*t*H)
    return U.conj().T@Q@U
H=mat(1)
T=sp.Matrix(H.astype(int).tolist())
J=sp.Matrix(Q.astype(int).tolist())
v=sp.symbols('v')
need(sp.expand((T-J*T*J).charpoly(v).as_expr()-((v-1)**2-5)*((v+1)**2-5))==0,'commutator')
j=arb(2).sqrt()
c=(j*arb.pi()).cos()
k=(2*j*arb.pi()).cos()
q=(2*j*arb.pi()).sin()
need(-c>0 and k<arb('-.858') and q>0,'angles')
r=arb(1)/100
upper=k*(1-2*r)+2*q*(r*(1-r)).sqrt()+(1+arb(5).sqrt())/100+arb(1)/100
lower=1-2*r-arb(3)/100
need(upper<arb('-.69') and lower>arb('.94'),'robust bounds')
out=dict(c1=str(c),c2=str(k),s2=str(q),agreement=str((1+k)/2),robust_four_upper=str(upper),robust_spin_lower=str(lower))
c1=math.cos(math.pi*math.sqrt(2))
w=np.array([1,-2*c1,1])/(2-2*c1)
out['weights']=w.tolist()
ops=[obs(H,n*math.pi) for n in (1,2,3)]
err=op(sum(a*b for a,b in zip(w,ops)))
out['average_norm']=err
need(err<1e-13,'three delays')
# Delay known in advance permits three different first preparations.
winning=0
for a,b in zip(w,ops):
    _,V=np.linalg.eigh(b)
    winning+=a*np.vdot(V[:,-1],b@V[:,-1]).real
need(abs(winning-1)<1e-13,'adverse timing')
out['delay_disclosed_to_preparer']=float(winning)
# Saturate the first-sign error bound by aligning the adverse quadrature.
P=(np.eye(4)+Q)/2
v=P[:,0]*math.sqrt(2)
R=(ops[1]-float(k)*Q)/float(q)
need(op(R@Q+Q@R)+op(R@R-np.eye(4))<1e-13,'quadrature')
a=math.sqrt(.99)*v+.1*R@v
val=float(np.vdot(a,ops[1]@a).real)
need(abs(val-(.98*float(k)+2*float(q)*math.sqrt(.0099)))<1.e-13,'saturation')
out['saturation_at_r_01']=val
# Family check for the full sign spaces on the chosen clock grid.
peak=0.
samples=[]
for d in [1.e-4,.01,.1,.5,1,1.5,1.9,1.99,1.9999]:
    om=math.sqrt(4-2*d)
    delta=min(om,2-om)
    n=math.ceil(2/(3*delta))
    value=math.cos(n*math.pi*om)
    need(value<=-.5+1.e-12,'separation')
    err=0.
    for tick in (1,2,3,n):
        b=obs(mat(d),math.pi*tick)
        for s in [-1,1]:
            p=(np.eye(4)+s*Q)/2
            err=max(err,op(s*p@b@p-math.cos(tick*math.pi*om)*p))
    peak=max(peak,err)
    samples.append(dict(D=d,n=n,C=value,error=err))
need(peak<1.e-9,'family compression')
out.update(family=samples,peak=peak)
Path('delay.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=1))
