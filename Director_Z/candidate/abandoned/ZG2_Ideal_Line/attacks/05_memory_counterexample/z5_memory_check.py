"""Director's recomputation of GPTAuditor 2's two-tick memory counterexample to T4 of ZG2 Form draft 3 (ZG2-U04).
Predicates fixed before the first run:
 M1 walker marginal after actual step 1 (W, then copy rail into bit h) from rho0 = W*(P0/2)W equals ideal rho1 = P0/2.
 M2 actual step 2 (flip rail iff h = 1, then S) applied to the ideal rho1 with h = 0 and with h = 1 gives, on the walker,
    exactly W rho1 W* (so the reduced-state budget of T4 is zero at every step).
 M3 the actual uninterrupted two-step process gives position distribution (site +1: 1), the ideal gives (+1: 1/2, -1: 1/2);
    total variation 1/2.
 M4 negative control: bit reset to a fair independent bit before step 2 gives total variation 0.
Sites -2..2, V = 0. Usage: python3 z5_memory_check.py OUT.json (refuses to overwrite)."""
import sys, os, json, numpy as np
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
L=5; off=2                       # sites -2..2, open (walk of 2 ticks from 0 stays inside after W* preparation: uses sites -1..1 then)
def idx(x,a,h=None): return (2*(x+off)+a) if h is None else 2*(2*(x+off)+a)+h   # a: 0 = +, 1 = -
d=2*L
S=np.zeros((d,d))
for x in range(-2,3):
    if x+1<=2: S[idx(x+1,0),idx(x,0)]=1
    else: S[idx(-2,0),idx(x,0)]=1          # wrap, never reached
    if x-1>=-2: S[idx(x-1,1),idx(x,1)]=1
    else: S[idx(2,1),idx(x,1)]=1
H=np.kron(np.eye(L),np.array([[1,1],[1,-1]])/np.sqrt(2)); X=np.kron(np.eye(L),np.array([[0,1],[1,0]]))
W=S@H
P0=np.zeros((d,d)); P0[idx(0,0),idx(0,0)]=P0[idx(0,1),idx(0,1)]=1
rho0=W.T@(P0/2)@W; rho1=P0/2; rho2=W@rho1@W.T
I2=np.eye(2)
CN=np.zeros((2*d,2*d))                      # copy rail into bit: h -> h xor a
for x in range(-2,3):
    for a in (0,1):
        for h in (0,1): CN[idx(x,a,h^a),idx(x,a,h)]=1
CX=np.zeros((2*d,2*d))                      # flip rail iff h = 1
for x in range(-2,3):
    for a in (0,1):
        for h in (0,1): CX[idx(x,a^h,h),idx(x,a,h)]=1
U1=CN@np.kron(W,I2); U2=np.kron(S,I2)@CX
def ptr(R): return R.reshape(d,2,d,2).trace(axis1=1,axis2=3)
def pos(r): return np.real(np.diag(r)).reshape(L,2).sum(1)
h0=np.diag([1.,0.]); h1=np.diag([0.,1.])
j1=U1@np.kron(rho0,h0)@U1.T
M1=bool(np.allclose(ptr(j1),rho1))
M2=bool(all(np.allclose(ptr(U2@np.kron(rho1,hh)@U2.T),rho2) for hh in (h0,h1)))
act=pos(ptr(U2@j1@U2.T)); ide=pos(rho2); tv=0.5*abs(act-ide).sum()
M3=bool(abs(tv-0.5)<1e-12 and abs(act[1+off]-1)<1e-12)
ctl=pos(ptr(U2@np.kron(ptr(j1),np.eye(2)/2)@U2.T)); tvc=0.5*abs(ctl-ide).sum(); M4=bool(tvc<1e-12)
res=dict(M1=M1,M2=M2,M3=M3,M4=M4,tv=float(tv),tv_control=float(tvc),actual=act.tolist(),ideal=ide.tolist())
json.dump(res,open(out,"x"),indent=1); print(res)
