"""Confirmation independent of the pulse optimizer. Uses Pade exponentials for all 128 segments."""
import json, math, itertools
from pathlib import Path
import numpy as np
from scipy.linalg import expm,block_diag
import sympy as sp
from flint import arb,ctx
ctx.prec=192
def must(test,label):
    if not test:raise ArithmeticError(label)
I=np.eye(4);ix=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
Q=block_diag(X,X)
H=block_diag(0.,[[3.,1.],[1.,1.]],2.)
g=I[:,0]
P=[(I+s*Q)/2 for s in [1,-1]]
sig=[1,-1]
def prop(H,t):return expm(-1j*t*H)
def word(Ks,H,times):
    states=[np.outer(g,g)]
    for t in times:
        V=prop(H,t)
        states=[sum(K@V@a@V.conj().T@K.conj().T for K in group) for a in states for group in Ks]
    p=np.array([np.trace(x).real for x in states])
    must(abs(p.sum()-1)<1e-10 and p.min()>-1e-12,'mass')
    return p
def corr(Ks,H,t):
    return float(word(Ks,H,[0,t])@[1,-1,-1,1])
schedules=json.loads(Path('controls_search.json').read_text())
def kraus(sch):
    V=np.kron(I,np.array([[1.],[0.]],complex))
    for x,z,b in sch['amplitudes']:
        M=np.kron(H,ix)+np.kron(I,x*X+z*Z)+np.kron(Q,b*X)
        V=prop(M,sch['step'])@V
    return [V[::2],V[1::2]]
read,transfer=map(kraus,schedules)
# Independent target isometries constructed as rectangular maps.
swaps=[]
for j in range(2):
    R=np.zeros((4,4))
    R[2:,2*j:2*j+2]=ix
    swaps.append(R)
errors=[float(np.linalg.norm(np.vstack(x)-np.vstack(y),2)) for x,y in [(read,P),(transfer,swaps)]]
must(max(errors)<1e-10,'isometry')
D=[[b@a for b in transfer] for a in read]
exact=[[b@a for b in swaps] for a in P]
def norm(M):return float(np.linalg.norm(M,2))
err_effect=max(norm(sum(k.conj().T@k for k in group)-p) for group,p in zip(D,P))
err_rep=max(norm((I-p)@k) for group,p in zip(D,P) for k in group)
must(max(err_effect,err_rep)<1e-10,'instrument')
out=dict(isometry_errors=errors,effect_error=err_effect,repeat_error=err_rep,
         peak_controls=np.max(abs(np.array([x['amplitudes'] for x in schedules])),axis=(0,1)).tolist())
r=math.sqrt(2)
rng=np.random.default_rng(253821)
tv=0.
for k in range(32):
    times=np.r_[0.,rng.uniform(0,9,5)]
    target=np.array([.5*math.prod((1+s[i-1]*s[i]*math.cos(r*times[i]))/2 for i in range(1,6))
      for s in itertools.product([1,-1],repeat=6)])
    for model in [D,exact]:
        tv=max(tv,float(sum(abs(word(model,H,times)-target))/2))
must(tv<1e-10,'joint laws')
out['max_TV_six_signs']=tv
p=(1-1/r)/2
ana=lambda t:p*math.cos((2-r)*t)+(1-p)*math.cos((2+r)*t)
grid=np.linspace(0.,5.,201)
curves=np.array([[t,math.cos(2*t),corr([[a] for a in P],H,t),corr(D,H,t)] for t in grid])
e=max(max(abs(curves[:,2]-np.array([ana(t) for t in grid]))),max(abs(curves[:,3]-np.cos(r*grid))))
must(e<1e-10,'pair curves')
out['max_correlation_error']=float(e)
np.savetxt('curves.csv',curves,delimiter=',',header='time,spin,four_lueders,four_port_reset',comments='')
ts=math.pi/r
out['at_special_time']={'t':ts,'C2':math.cos(2*ts),'Lueders':ana(ts),'reset':corr(D,H,ts)}
# Finite rectangular probe, ideal sign mapping at zero drift, probe read in rotated basis.
# exp(-i pi/4 Q x Y) |v,0> = (|v,0> + |Qv,1>)/sqrt(2)
Y=np.array([[0,-1j],[1j,0]])
durations=[]
for d in [0.,.001,.01,.1,.25,.5,1.]:
    V=expm(-1j*(d*np.kron(H,ix)+np.pi/4*np.kron(Q,Y)))@np.kron(I,ix[:,:1])
    K=[(V[::2]+s*V[1::2])/r for s in sig]
    err=np.linalg.norm(np.vstack(K)@g-np.vstack(P)@g)
    wrong=sum(np.linalg.norm((I-j)@k@g)**2 for j,k in zip(P,K))
    moved=sum(np.linalg.norm((k@g)[2:])**2 for k in K)
    must(err<=d*math.sqrt(10)+1e-13 and moved<=math.sin(d)**2+1e-13,'duration')
    durations.append(dict(d=d,ket_error=float(err),wrong_sign=float(wrong),moved=float(moved)))
out['short_duration']=durations
# Six-state repeatable-sign compression at the special time.
H6=block_diag(np.diag([0.,2.]),H+3*I)
Q6=block_diag(X,Q)
U=prop(H6,ts);h=-math.cos(2*ts)
for s in sig:
    V=np.kron(np.eye(3),np.array([[1.],[s]]))/r
    must(norm(s*V.T@U.conj().T@Q6@U@V-np.diag([-h,h,-1]))<1e-12,'compressed sign')
    must(norm(V.T@H6@V-block_diag(1.,[[4.5,s/2],[s/2,4.5]]))<1e-12,'compressed energy')
# The relative delay compares to common evolution on a fixed total-energy subspace.
E,R=np.linalg.eigh(H)
U0=np.eye(16)[:,[0,5,10,15]]
W=np.kron(R, I)@U0@R.T
K=np.kron(H,I)
B=np.kron(I,np.diag(max(E)-E))
must(norm((K+B)@W-max(E)*W)<1e-12,'total energy')
joint=W@Q@W.T+np.eye(16)-W@W.T
must(norm(joint@joint-np.eye(16))<1e-12 and norm(joint@(K+B)-(K+B)@joint)<1e-12,'joint sign')
v=W@(P[0]@g)*r
rho=np.outer(v,v.conj())
mask=np.kron(np.ones((4,4)),I)
def mod(M,initial):
    U=prop(M,ts)
    return float(np.trace(joint@U@initial@U.conj().T).real)
triplet=[mod(K,rho),mod(K+B,rho),mod(K,rho*mask)]
must(np.allclose(triplet,[h,1,0],atol=1e-12,rtol=0),'relative clock')
out['relative_common_dephased']=triplet
# Interval separation, using a conservative rational relaxation of the differential bound.
t=arb(13)/20
j=arb(2).sqrt()
loss=(1-((1-1/j)*((2-j)*t).cos()+(1+1/j)*((2+j)*t).cos())/2)/2
beta=arb(28)/25
m=arb(5)/96+arb(1)/200
lower=(beta*t).cos()-m.sqrt()*(beta*t).sin()
must(lower>arb('0.587') and loss>arb('.689') and (beta*t).cos()>0,'Arb')
out['arb']={'y_lower':str(lower),'target_loss':str(loss),'loss_upper':str(1-lower**2+arb(1)/200)}
# Algebra of a continuous family of aliases and calibrated pulse controls.
z,F,D0=sp.symbols('z F D',real=True)
b=sp.sqrt(D0*(2-D0))
A=sp.diag(0,sp.Matrix([[4-D0,b],[b,D0]]),2)
J=sp.diag(sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,1],[1,0]]))
must(sp.expand((z*sp.eye(4)-A+F*J).det()-(z*z-2*z-F*F)*(z*z-4*z+2*D0-F*F))==0,'family')
must(sp.simplify((A[1:3,1:3]-2*sp.eye(2))**2-(4-2*D0)*sp.eye(2))==sp.zeros(2),'frequency')
Path('confirmed.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=1))
