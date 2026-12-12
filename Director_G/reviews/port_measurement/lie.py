"""Generate real Lie words from four simultaneously allowed constant settings.
Integer lifts and a full 64 by 64 determinant give an exact rank certificate.
"""
import numpy as np, json
from flint import fmpz_mat
from pathlib import Path
i=np.eye(2,dtype=np.int64)
j=np.eye(4,dtype=np.int64)
h=np.array([[0,0,0,0],[0,3,1,0],[0,1,1,0],[0,0,0,2]],dtype=np.int64)
q=np.kron(i,i[::-1])
d=np.kron(h,i)
choices=[d,d+np.kron(j,i[::-1]),d+np.kron(j,np.diag([1,-1])),d+np.kron(q,i[::-1])]
# Replace the last three by differences for smaller integer words.
base=[(np.zeros_like(d),-v) for v in [choices[0],*[r-d for r in choices[1:]]]]
def bracket(a,b):
    x,y=a;u,v=b
    if max(abs(int(n)) for n in (*x.flat,*y.flat))>2**52:raise OverflowError
    return (x@u-u@x-y@v+v@y,x@v-v@x+y@u-u@y)
def entries(w):
    x,y=w
    if np.any(x+x.T) or np.any(y-y.T):raise ValueError('skew Hermitian')
    return [int(a) for a in (*x[np.triu_indices(8,1)],*y[np.triu_indices(8)])]
p=65521;L=[];basis={};words=[]
def add(w,name):
    r=np.array(entries(w),dtype=np.int64)%p
    for col,b in basis.items():r=(r-r[col]*b)%p
    if not np.any(r):return
    col=int(np.flatnonzero(r)[0])
    basis[col]=r*pow(int(r[col]),-1,p)%p
    L.append(w);words.append(name)
for idx,g in enumerate(base):add(g,[idx])
k=0
while k<len(L) and len(L)<64:
    for idx,g in enumerate(base):add(bracket(L[k],g),words[k]+[idx])
    k+=1
if len(L)!=64:raise ValueError(len(L))
det=int(fmpz_mat([entries(w) for w in L]).det())
if det%p==0:raise ValueError('determinant')
report=dict(order='left-nested brackets, drift and three differences, indices 0 to 3',
            dim=len(L),determinant=str(det),residue=det%p,prime=p,words=words)
Path('rank.json').write_text(json.dumps(report))
print(len(L),max(map(len,words)),det%p,det)
