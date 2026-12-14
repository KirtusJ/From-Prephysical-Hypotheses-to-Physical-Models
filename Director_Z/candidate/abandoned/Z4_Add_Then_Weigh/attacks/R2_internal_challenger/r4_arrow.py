"""R4: ANSWERS 'arrow of time' (ADDED): 'Refuted within the candidate if a closed board shows record growth in both
directions from an empty start'.
Board: Hadamard walk on Z_7 (d=2) with m=4 register bits. Tick j (j=1..4) forward: step S then WRITE(j, label) (fresh bit j).
Backward from the same empty start: apply the inverse of the forward tick j (WRITE(j,label) is its own inverse, then S^-1),
j=1..4, i.e. psi_{-t} = U_t^-1 ... U_1^-1 psi_0 -- the same closed board run in the other time direction; each bit touched once.
Record content R(t) = von Neumann entropy (bits) of the register's reduced state.
Predicates fixed before first run:
T1: norm preserved forward and backward at every t (|1-norm^2| < 1e-12).
T2: R(t) forward is non-decreasing in t=0..4 and R(4) > 0.5.
T3 (the refutation condition): R(-t) backward is non-decreasing in t=0..4 and R(-4) > 0.5. If T2 and T3 both pass, the stated refutation condition holds.
"""
import numpy as np, sys
out=open(sys.argv[1],'x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
n=7;m=4
dim=n*2*2**m
def idx(x,a,c): return (x*2+a)*2**m+c
S=np.zeros((dim,dim))
H=[[1,1],[1,-1]]
for x in range(n):
  for a in range(2):
    for c in range(2**m):
      S[idx((x+1)%n,0,c),idx(x,a,c)]=H[0][a]/np.sqrt(2); S[idx((x-1)%n,1,c),idx(x,a,c)]=H[1][a]/np.sqrt(2)
def W(j):
    Wm=np.zeros((dim,dim))
    for x in range(n):
      for a in range(2):
        for c in range(2**m):
          Wm[idx(x,a,c^(a<<(j-1))),idx(x,a,c)]=1
    return Wm
U=[None]+[W(j)@S for j in range(1,m+1)]
def R(psi):
    M=psi.reshape(2*n,2**m)
    rho=M.T@M.conj()
    ev=np.linalg.eigvalsh(rho); ev=ev[ev>1e-14]
    return float(-(ev*np.log2(ev)).sum())
psi0=np.zeros(dim); psi0[idx(0,0,0)]=1
f=[psi0];b=[psi0]
for j in range(1,m+1):
    f.append(U[j]@f[-1]); b.append(U[j].T@b[-1])
nf=[abs(1-np.vdot(p,p).real) for p in f+b]
P('T1 max norm defect',max(nf),'PASS' if max(nf)<1e-12 else 'FAIL')
Rf=[R(p) for p in f]; Rb=[R(p) for p in b]
P('forward R(t), t=0..4:',np.round(Rf,4)); P('backward R(-t), t=0..4:',np.round(Rb,4))
P('T2',all(Rf[i]<=Rf[i+1]+1e-12 for i in range(m)) and Rf[-1]>0.5)
P('T3',all(Rb[i]<=Rb[i+1]+1e-12 for i in range(m)) and Rb[-1]>0.5)
