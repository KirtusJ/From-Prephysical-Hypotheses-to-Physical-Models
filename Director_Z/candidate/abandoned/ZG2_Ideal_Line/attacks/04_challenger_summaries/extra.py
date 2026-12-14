"""Follow-up to failed P5 (kept). Usage: python3 extra.py (no args). Seed 7. Result extra_result.txt, refuses overwrite.
Predicates fixed before run:
 X1 phase-first walk S C M_theta from G sz psi reproduces W_theta^t psi positions, 50 random complex multi-site states, t<=8 (TV<1e-10).
 X2 literal W_E=F S C: for NO Phi on grid j*pi/60 (j=0..119) does start G sz psi reproduce W_theta (theta=0.7) for a fixed random state; report min over Phi of maxTV.
 X3 literal W_E(Phi=-theta) from G sz psi fails already for the real 2-site state ((0,+)+(2,+))/sqrt2; report TV and first tick.
"""
import os,sys,numpy as np
from math import pi
if os.path.exists("extra_result.txt"): sys.exit("refuse to overwrite")
L=40;n=2*L+1;D=2*n;xs=np.arange(-L,L+1);rng=np.random.default_rng(7)
idx=lambda x,a:2*(x+L)+(0 if a==1 else 1)
S=np.zeros((D,D))
for x in xs:
    if x+1<=L:S[idx(x+1,1),idx(x,1)]=1
    if x-1>=-L:S[idx(x-1,-1),idx(x,-1)]=1
Hc=np.array([[1,1],[1,-1]])/np.sqrt(2);C=np.array([[1,-1],[1,1]])/np.sqrt(2)
ph=lambda a:np.diag(np.repeat(np.exp(1j*a*xs),2))
th=0.7;W=S@np.kron(np.eye(n),Hc)@ph(-th);SC=S@np.kron(np.eye(n),C)
G=np.repeat(np.exp(1j*pi*xs/2),2);sz=np.tile([1.0,-1.0],n)
pos=lambda v:(abs(v)**2).reshape(n,2).sum(1)
def cmp(A,B,u,w):
    m=0;ft=None
    for t in range(1,9):
        u=A@u;w=B@w;d=.5*abs(pos(u)-pos(w)).sum();m=max(m,d)
        if d>1e-10 and ft is None:ft=t
    return m,ft
def rs():
    v=np.zeros(D,complex);v[idx(-6,1):idx(6,-1)+1]=rng.normal(size=26)+1j*rng.normal(size=26);return v/np.linalg.norm(v)
o=[]
x1=max(cmp(W,SC@ph(-th),v,G*sz*v)[0] for v in [rs() for _ in range(50)]);o.append(f"X1 {'PASS' if x1<1e-10 else 'FAIL'} maxTV {x1:.2g}")
v=rs();r=[cmp(W,ph(j*pi/60)@SC,v,G*sz*v)[0] for j in range(120)];o.append(f"X2 {'PASS' if min(r)>1e-3 else 'FAIL'} min over Phi of maxTV {min(r):.3g} at Phi={np.argmin(r)}*pi/60")
v=np.zeros(D,complex);v[idx(0,1)]=v[idx(2,1)]=1/np.sqrt(2);m=cmp(W,ph(-th)@SC,v,G*sz*v);o.append(f"X3 {'PASS' if m[0]>1e-3 else 'FAIL'} TV {m[0]:.4g} first tick {m[1]}")
open("extra_result.txt","x").write("\n".join(o)+"\n");print("\n".join(o))
