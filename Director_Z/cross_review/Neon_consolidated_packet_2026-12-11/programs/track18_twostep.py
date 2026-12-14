"""Track 18 two-step leakage: the packet prints 2-step/sin^2(Phi/2) -> 2/9, 8/81 at pi/2, 4/27 at pi;
the bundled script prints only the 1-step leak. This uses Neon's step convention (copied from
prove_track18_flux_melting.py) in a 9x9 box and reports, for each unit-modulus eigenvector of the 3x3 box:
 T1 leak_n = probability outside the 3x3 support after n steps, n=1,2
 T2 1-|<cls|U^n|cls>|^2
Predicates fixed before the run:
 P1 1-step leak = 0 at every Phi tested (tol 1e-12, numerical).
 P2 some reading (T1 or T2, leak or leak/sin^2) gives 8/81 at pi/2 and 4/27 at pi, and ratio->2/9 as Phi->0 (tol 1e-6).
Numerical, not exact."""
import numpy as np, sys
out=open(sys.argv[1],'x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
F=np.array([[0,0],[0,-2/3]],dtype=complex)
DL=np.array([[.5,.5j],[-.5j,-1/6]],dtype=complex)
DR=np.array([[.5,-.5j],[.5j,-1/6]],dtype=complex)
S=np.block([[F,DR,DL],[DL,F,DR],[DR,DL,F]])
P("S unitary dev",np.abs(S.conj().T@S-np.eye(6)).max())
B=3
M=np.zeros((54,54),dtype=complex)
idx=lambda x,y,c:(x*B+y)*6+c
for x in range(B):
  for y in range(B):
    for c in range(6):
      col=idx(x,y,c); o=S[:,c]
      if x+1<B: M[idx(x+1,y,0):idx(x+1,y,2),col]+=o[0:2]
      if y+1<B: M[idx(x,y+1,2):idx(x,y+1,4),col]+=o[2:4]
      if x-1>=0 and y-1>=0: M[idx(x-1,y-1,4):idx(x-1,y-1,6),col]+=o[4:6]
ev,vec=np.linalg.eig(M)
ui=[i for i in range(54) if abs(abs(ev[i])-1)<1e-10]
P("unit eigenvalues",[np.round(ev[i],6) for i in ui])
SZ=9;o0=3
def step(psi,Phi):
    xs=np.arange(SZ)-SZ//2
    ph1=np.exp(1j*Phi*xs)[:,None,None]; ph2=np.exp(-1j*Phi*(xs-.5))[:,None,None]
    sc=np.tensordot(psi.reshape(SZ,SZ,6),S.T,axes=([2],[0])).reshape(SZ,SZ,3,2)
    n=np.zeros_like(psi)
    n[1:,:,0,:]=sc[:-1,:,0,:]
    n[:,1:,1,:]=sc[:,:-1,1,:]*ph1
    n[:-1,:-1,2,:]=sc[1:,1:,2,:]*ph2[1:,:,:]
    return n
ok1=True;hit=False
for i in ui:
    v=vec[:,i].reshape(B,B,3,2)
    psi0=np.zeros((SZ,SZ,3,2),dtype=complex); psi0[o0:o0+3,o0:o0+3]=v; psi0/=np.linalg.norm(psi0)
    P("eig",np.round(ev[i],6))
    rows={}
    for Phi in [1e-3,np.pi/2,np.pi]:
        p=psi0.copy();r=[]
        for n in (1,2):
            p=step(p,Phi)
            tot=float(np.sum(abs(p)**2))
            leak=tot-float(np.sum(abs(p[o0:o0+3,o0:o0+3])**2))
            inf=1-abs(np.vdot(psi0,p))**2
            r+= [leak,inf]
        s2=np.sin(Phi/2)**2
        P(f"  Phi={Phi:.5f} leak1={r[0]:.3e} infid1={r[1]:.10f} leak2={r[2]:.10f} leak2/s2={r[2]/s2:.10f} infid2={r[3]:.10f} infid2/s2={r[3]/s2:.10f} norm={tot:.10f}")
        if abs(r[0])>1e-12: ok1=False
        rows[Phi]=r
    for k in (2,3):
        a=rows[1e-3][k]/np.sin(5e-4)**2; b=rows[np.pi/2][k]; c=rows[np.pi][k]
        for bb,cc in ((b,c),(b/.5,c)):
            if abs(a-2/9)<1e-5 and abs(bb-8/81)<1e-6 and abs(cc-4/27)<1e-6: hit=True
P("targets 2/9=",2/9,"8/81=",8/81,"4/27=",4/27)
P("P1",ok1); P("P2",hit)
