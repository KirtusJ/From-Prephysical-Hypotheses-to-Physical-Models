"""Vectorised rewrite of chal.py; same predicates P1-P7 (see chal.py). Exact int64 arithmetic; overflow asserted absent.
Direct read change: diag(B Delta B*) computed by full matrix products with Delta_ab=delta, Delta_ba=conj(delta), delta in {1,i}.
"""
import itertools, numpy as np, sys
units=[(1,0),(-1,0),(0,1),(0,-1)]
cols=[]
for i,j in itertools.combinations(range(4),2):
    for u in units:
        for v in units:
            c=[(0,0)]*4; c[i]=u; c[j]=v; cols.append(tuple(c))
C=np.array(cols,dtype=np.int64); n=len(cols)
cr,ci=C[:,:,0],C[:,:,1]
ipr=cr@cr.T+ci@ci.T; ipi=cr@ci.T-ci@cr.T
orth=(ipr==0)&(ipi==0)
As=[]
for p in range(n):
  for q in np.nonzero(orth[p])[0]:
    m=orth[p]&orth[q]
    for r in np.nonzero(m)[0]:
      for s in np.nonzero(m&orth[r])[0]: As.append((p,q,r,s))
N=len(As); out=[f"P1 count={N} expect 73728 -> {'PASS' if N==73728 else 'FAIL'}"]
idx=np.array(As)
Re=np.transpose(C[idx][:,:,:,0],(0,2,1)).copy(); Im=np.transpose(C[idx][:,:,:,1],(0,2,1)).copy()
def mul(a,b,c,d): return a@c-b@d, a@d+b@c
def adj(a,b): return np.transpose(a,(0,2,1)), -np.transpose(b,(0,2,1))
hr,hi=mul(*adj(Re,Im),Re,Im)
out.append(f"P2 A*A=2I all -> {'PASS' if (hr==2*np.eye(4,dtype=np.int64)).all() and (hi==0).all() else 'FAIL'}")
# count of distinct column supports patterns for (c)
TM=40
pr=[np.broadcast_to(np.eye(4,dtype=np.int64),(N,4,4)).copy()]; pi=[np.zeros((N,4,4),dtype=np.int64)]
for T in range(TM): a,b=mul(pr[-1],pi[-1],Re,Im); pr.append(a); pi.append(b)
assert max(np.abs(x).max() for x in pr+pi) < 2**30
K=np.arange(N)
P3=True; P4=True; lastinc=0
cnt={'reach_inv':0,'unreach_inv':0,'none':0,'rank0':0}; colmis=0; reachmis=0
for x0 in range(4):
  nzm=(Re[:,:,x0]!=0)|(Im[:,:,x0]!=0)
  sup=np.argsort(~nzm,axis=1,kind='stable')[:,:2]; a=sup[:,0]; b=sup[:,1]
  assert nzm.sum(1).min()==2
  ar,ai=Re[K,a,x0],Im[K,a,x0]; br_,bi_=Re[K,b,x0],Im[K,b,x0]
  rr=ar*br_+ai*bi_; ri=ai*br_-ar*bi_   # rho_ab = psi_a conj psi_b
  # constraint rows per T,y: (coef for delta real, coef for delta imag) via direct product
  rowsR=np.zeros((N,TM+1,4),dtype=np.int64); rowsI=np.zeros((N,TM+1,4),dtype=np.int64)
  alR=np.zeros((N,TM+1,4),dtype=np.int64); alI=np.zeros((N,TM+1,4),dtype=np.int64)
  for (dr,di,tgt) in [(1,0,rowsR),(0,1,rowsI)]:
    DR=np.zeros((N,4,4),dtype=np.int64); DI=np.zeros((N,4,4),dtype=np.int64)
    DR[K,a,b]=dr; DI[K,a,b]=di; DR[K,b,a]=dr; DI[K,b,a]=-di
    for T in range(TM+1):
      xr,xi=mul(pr[T],pi[T],DR,DI); yr,yi=mul(xr,xi,*adj(pr[T],pi[T]))
      d_r=np.diagonal(yr,axis1=1,axis2=2); d_i=np.diagonal(yi,axis1=1,axis2=2)
      assert (d_i==0).all()
      tgt[:,T,:]=d_r
  for T in range(TM+1):
    Bar,Bai=pr[T][K,:,a],pi[T][K,:,a]; Bbr,Bbi=pr[T][K,:,b],pi[T][K,:,b]
    alR[:,T,:]=Bar*Bbr+Bai*Bbi; alI[:,T,:]=Bai*Bbr-Bar*Bbi
  if not ((rowsR==2*alR).all() and (rowsI==-2*alI).all()): P3=False
  # exact rank of 2-column integer matrices, cumulative in T
  def rank_upto(Tm):
    R=rowsR[:,:Tm+1,:].reshape(N,-1); I=rowsI[:,:Tm+1,:].reshape(N,-1)
    nz=(R!=0)|(I!=0); anynz=nz.any(1)
    first=np.argmax(nz,axis=1); fR=R[K,first]; fI=I[K,first]
    det=(fR[:,None]*I-fI[:,None]*R)!=0
    return np.where(~anynz,0,np.where(det.any(1),2,1))
  rk=[rank_upto(T) for T in range(TM+1)]
  if not (rk[15]==rk[TM]).all(): P4=False
  for T in range(1,TM+1):
    if (rk[T]>rk[T-1]).any(): lastinc=max(lastinc,T)
  rF=rk[TM]
  cnt['none']+=int((rF==2).sum()); cnt['rank0']+=int((rF==0).sum()); cnt['reach_inv']+=int((rF==0).sum())
  one=rF==1
  R=rowsR.reshape(N,-1); I=rowsI.reshape(N,-1); nz=(R!=0)|(I!=0); first=np.argmax(nz,axis=1)
  u=-I[K,first]; v=R[K,first]          # kernel: delta = s(u+iv)
  wr=u*rr+v*ri                         # Re((u+iv) conj(rho)), rho unit
  reach=wr!=0
  cnt['reach_inv']+=int((one&reach).sum()); cnt['unreach_inv']+=int((one&~reach).sum())
  # claim (4) checks using alphas T<=15
  aR=alR[:,:16,:].reshape(N,-1); aI=alI[:,:16,:].reshape(N,-1); anz=(aR!=0)|(aI!=0)
  f=np.argmax(anz,axis=1); fR=aR[K,f]; fI=aI[K,f]
  colin=~(((fR[:,None]*aI-fI[:,None]*aR)!=0).any(1)) & anz.any(1)
  colmis+=int((colin!=one).sum())
  imc=fR*ri+fI*rr
  reachmis+=int((one&((imc!=0)!=reach)).sum())
out.append(f"P3 direct read change == 2Re(alpha delta) -> {'PASS' if P3 else 'FAIL'}")
out.append(f"P4 rank(T<=15)==rank(T<=40) all -> {'PASS' if P4 else 'FAIL'}; last T at which rank increases = {lastinc}")
out.append(f"counts {cnt} total={cnt['reach_inv']+cnt['unreach_inv']+cnt['none']}")
ok5=cnt['reach_inv']==0 and cnt['unreach_inv']==86016 and cnt['none']==208896
out.append(f"P5 counts as claimed -> {'PASS' if ok5 else 'FAIL'}")
out.append(f"P6 collinear<->rank1 mismatches={colmis}, reach-criterion mismatches={reachmis} -> {'PASS' if colmis==0 and reachmis==0 else 'FAIL'}")
out.append(f"P7 rank0 (all alphas zero) cases={cnt['rank0']}")
with open(sys.argv[1],'x') as fh: fh.write("\n".join(out)+"\n")
print("\n".join(out))
