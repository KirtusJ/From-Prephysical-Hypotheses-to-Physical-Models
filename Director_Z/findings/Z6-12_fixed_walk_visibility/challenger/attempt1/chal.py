"""Challenger program, Z6 instrument-invisibility claim. Exact integer arithmetic only.
Predicates (fixed before first run):
 P1 number of class steps A == 73728 (enumerated by orthogonal columns).
 P2 for every A: A*A == 2I exactly (checks enumeration).
 P3 formula (2): direct diag(B Delta B*) equals 2Re(alpha delta) for delta in {1,i}, all A,x0,T<=16.
 P4 bound (3): the real rank of the visibility constraints over T=0..15 equals that over T=0..40, all cases.
 P5 counts (5) from direct decision: reachable-invisible == 0, unreachable-invisible == 86016, none == 208896.
 P6 (4) iff: rank-1 cases <=> nonzero alphas real-collinear; reachability decided directly equals Im(alpha_ref rho)!=0.
 P7 cases with all alphas zero (rank 0) counted; claim (4) needs >=1 nonzero alpha.
 Also reports the minimal T_max needed (largest T at which rank first increases).
"""
import itertools, numpy as np, sys
units=[(1,0),(-1,0),(0,1),(0,-1)]
cols=[]
for i,j in itertools.combinations(range(4),2):
    for u in units:
        for v in units:
            c=[(0,0)]*4; c[i]=u; c[j]=v; cols.append(tuple(c))
def ip(c,d): # sum conj(c) d
    re=sum(a[0]*b[0]+a[1]*b[1] for a,b in zip(c,d)); im=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(c,d)); return (re,im)
n=len(cols); orth=[[ip(cols[p],cols[q])==(0,0) for q in range(n)] for p in range(n)]
As=[]
for p in range(n):
  for q in range(n):
    if not orth[p][q]: continue
    for r in range(n):
      if not(orth[p][r] and orth[q][r]): continue
      for s in range(n):
        if orth[p][s] and orth[q][s] and orth[r][s]: As.append((p,q,r,s))
N=len(As); out=[]
out.append(f"P1 count={N} expect 73728 -> {'PASS' if N==73728 else 'FAIL'}")
C=np.array(cols,dtype=np.int64) # n,4,2
idx=np.array(As)
Re=np.transpose(C[idx][:,:,:,0],(0,2,1)).copy(); Im=np.transpose(C[idx][:,:,:,1],(0,2,1)).copy() # A[y,x]
def mul(a,b,c,d): return a@c-b@d, a@d+b@c
def adj(a,b): return np.transpose(a,(0,2,1)), -np.transpose(b,(0,2,1))
hr,hi=mul(*adj(Re,Im),Re,Im)
ok=(hr==2*np.eye(4,dtype=np.int64)).all() and (hi==0).all()
out.append(f"P2 A*A=2I all -> {'PASS' if ok else 'FAIL'}")
TM=40
pr=[np.broadcast_to(np.eye(4,dtype=np.int64),(N,4,4)).copy()]; pi=[np.zeros((N,4,4),dtype=np.int64)]
for T in range(TM): a,b=mul(pr[-1],pi[-1],Re,Im); pr.append(a); pi.append(b)
assert max(abs(x).max() for x in pr+pi) < 2**40
P3=True
cnt={'reach_inv':0,'unreach_inv':0,'none':0,'rank0':0}; ranks15={}; P4=True; P6=True; lastinc=0; collin_mismatch=0; reach_mismatch=0
for x0 in range(4):
  for k in range(N):
    ar,ai=Re[k,:,x0],Im[k,:,x0]
    a,b=[y for y in range(4) if ar[y] or ai[y]]
    rr=int(ar[a]*ar[b]+ai[a]*ai[b]); ri=int(ai[a]*ar[b]-ar[a]*ai[b]) # psi_a conj psi_b
    rows=[]; alphas=[]; rank_at=[]
    for T in range(TM+1):
      Br,Bi=pr[T][k],pi[T][k]
      for y in range(4):
        # direct: diag of B Delta B*, Delta_ab=delta, Delta_ba=conj delta
        vals=[]
        for (dr,di) in [(1,0),(0,1)]:
          # B_ya*delta*conj(B_yb) + B_yb*conj(delta)*conj(B_ya)
          p_r=Br[y,a]*dr-Bi[y,a]*di; p_i=Br[y,a]*di+Bi[y,a]*dr
          t1=p_r*Br[y,b]+p_i*Bi[y,b]; t1i=p_i*Br[y,b]-p_r*Bi[y,b]
          q_r=Br[y,b]*dr+Bi[y,b]*di; q_i=Bi[y,b]*dr-Br[y,b]*di
          t2=q_r*Br[y,a]+q_i*Bi[y,a]; t2i=q_i*Br[y,a]-q_r*Bi[y,a]
          assert t1i+t2i==0
          vals.append(int(t1+t2))
        al_r=int(Br[y,a]*Br[y,b]+Bi[y,a]*Bi[y,b]); al_i=int(Bi[y,a]*Br[y,b]-Br[y,a]*Bi[y,b])
        if vals!=[2*al_r,-2*al_i]: P3=False
        if T<=15 and (al_r or al_i): alphas.append((al_r,al_i))
        rows.append(vals)
      M=np.array(rows,dtype=object)
      # exact rank of integer n x 2
      nz=[r for r in rows if r!=[0,0]]
      rk=0 if not nz else (2 if any(nz[0][0]*r[1]-nz[0][1]*r[0]!=0 for r in nz) else 1)
      rank_at.append(rk)
    r15=rank_at[15]; rF=rank_at[TM]
    if r15!=rF: P4=False
    for T in range(1,TM+1):
      if rank_at[T]>rank_at[T-1]: lastinc=max(lastinc,T)
    if rF==2: cnt['none']+=1; continue
    if rF==0: cnt['rank0']+=1; cnt['reach_inv']+=1; continue
    nzr=[r for r in rows if r!=[0,0]][0]
    u,v=-nzr[1],nzr[0]   # kernel delta = s(u+iv)
    # w = (u+iv)/rho ; rho unit so 1/rho=conj rho
    wr=u*rr+v*ri  # Re((u+iv)(rr-i ri))
    reach = wr!=0   # |1+s w|<=1 for some s!=0 iff Re w !=0
    cnt['reach_inv' if reach else 'unreach_inv']+=1
    # P6 checks of claim (4)
    ref=alphas[0]; col=all(ref[0]*al[1]-ref[1]*al[0]==0 for al in alphas)
    if not col: collin_mismatch+=1
    imc=ref[0]*ri+ref[1]*rr
    if (imc!=0)!=reach: reach_mismatch+=1
out.append(f"P3 direct read change == 2Re(alpha delta) -> {'PASS' if P3 else 'FAIL'}")
out.append(f"P4 rank(T<=15)==rank(T<=40) all -> {'PASS' if P4 else 'FAIL'}; last T where rank increases = {lastinc}")
out.append(f"counts {cnt}")
ok5=cnt['reach_inv']==0 and cnt['unreach_inv']==86016 and cnt['none']==208896
out.append(f"P5 counts as claimed -> {'PASS' if ok5 else 'FAIL'}")
out.append(f"P6 collinear mismatches={collin_mismatch}, reach-criterion mismatches={reach_mismatch} -> {'PASS' if collin_mismatch==0 and reach_mismatch==0 else 'FAIL'}")
out.append(f"P7 rank0 (all alphas zero) cases={cnt['rank0']}")
# rank-2 cases: are alphas non-collinear? (converse of iff) checked implicitly: rank2 <=> non-collinear by construction of rows=(2Re a,-2Im a)
with open(sys.argv[1],'x') as f: f.write("\n".join(out)+"\n")
print("\n".join(out))
