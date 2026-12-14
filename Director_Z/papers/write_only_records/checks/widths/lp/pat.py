r"""pat.py T OUT -- Director Z5. Is the subspace S_T = span{e(2,0), e(3,1), e(4,0)+e(s,s-4) for s=5..T-1} (free left edges,
ticks 2..T-1) a certificate subspace at horizon T? LP over weights f[x,{d,-d}]: c(k) >= 0 for all occurring k and
c(k) >= 1 on S_T\0, then an integer program (|f|<=64) verified in integers. Control: T=7 must be feasible (other
director's certificate exists for this S). Report dims, feasibility."""
import sys, os, json
from itertools import product
from collections import defaultdict
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
T=int(sys.argv[1]); out=sys.argv[2]; assert not os.path.exists(out)
free=[(t,x) for t in range(2,T) for x in range(-t+2,t-1,2)]; fi={e:i for i,e in enumerate(free)}
H=[]
for w in product((1,-1),repeat=T):
    xs=[0];a=1;sg=1
    for b in w:
        if a==-1 and b==-1: sg=-sg
        xs.append(xs[-1]+b);a=b
    h=0
    for t in range(1,T):
        if w[t-1]==-1 and (t,xs[t]) in fi: h^=1<<fi[(t,xs[t])]
    n=defaultdict(int)
    for s in range(T): n[xs[s]]+=1
    H.append((w,xs,sg,h,n,(xs[-1],w[-1])))
sites=sorted({y for q in H for y in q[4]})
byv=defaultdict(list)
for i,q in enumerate(H): byv[q[5]].append(i)
pairs=[]
for v,L in byv.items():
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            p,q=H[L[i]],H[L[j]]
            d=tuple(p[4][y]-q[4][y] for y in sites); key=(v[0],max(d,tuple(-z for z in d)))
            pairs.append((p[3]^q[3],key,p[2]*q[2]))
ks=sorted({p[0] for p in pairs}); ki={k:i for i,k in enumerate(ks)}
fk=sorted({p[1] for p in pairs}); fx={k:i for i,k in enumerate(fk)}
C=lil_matrix((len(ks),len(fk)))
for k,key,s in pairs: C[ki[k],fx[key]]+=s
C=csr_matrix(C)
basis=[1<<fi[(2,0)],1<<fi[(3,1)]]+[(1<<fi[(4,0)])|(1<<fi[(s,s-4)]) for s in range(5,T)]
span={0}
for v in basis: span|={v^s for s in span}
rec={'T':T,'dim_S':len(basis),'S_size':len(span),'distinct_k':len(ks),'S_all_occur':all(v in ki for v in span if v)}
if rec['S_all_occur']:
    lb=np.zeros(len(ks))
    for v in span:
        if v: lb[ki[v]]=1
    r=milp(c=np.zeros(len(fk)),constraints=LinearConstraint(C,lb,np.inf),integrality=np.ones(len(fk)),bounds=Bounds(-64,64))
    rec['milp_status']=int(r.status)
    if r.status==0:
        f=[int(round(z)) for z in r.x]; c=defaultdict(int)
        for k,key,s in pairs: c[k]+=s*f[fx[key]]
        rec['verified']=all(c[k]>=0 for k in ks) and all(c[v]>=1 for v in span if v)
open(out,'x').write(json.dumps(rec)+'\n'); print(json.dumps(rec))
