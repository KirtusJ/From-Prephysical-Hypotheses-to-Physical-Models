"""Informational (written after S1-S5): cumulative rank over Q (mod 1000003) of the first k panel fields'
endpoint-probability rows in the 256 seed weights, k = 1..17, for the paper's 'exactly 17 fields'.
Expectation from the paper's count 42 + 13*16 = 250 (+ constant): rank(1 field) and each increment; no predicate asserted
beyond: I1 rank at k=17 is 256; I2 rank at k=16 < 256. Tests only this panel's first-k prefixes, not every 16-field set."""
import sys,hashlib
from collections import defaultdict
from flint import nmod_mat
out=open(sys.argv[1],'x')
rows={1:[1],2:[2,2],3:[1,0,1]}
for s in range(4,10): rows[s]=[1<<(s-2)]*s
write={}
for s,row in rows.items():
    acc=0; ys=list(range(-s,s+1,2)); write[(s,ys[0])]=0
    for i,f in enumerate(row): acc^=f; write[(s,ys[i+1])]=acc
paths=[((),0,1,1,0)]
for t in range(11):
    nx=[]
    for dep,x,r,sg,tag in paths:
        for rn in (1,-1): nx.append((dep+(x,),x+rn,rn,-sg if (r==-1 and rn==-1) else sg,tag^write.get((t+1,x+rn),0)))
    paths=nx
ends=defaultdict(list)
for dep,x,r,sg,tag in paths: ends[(x,r)].append((dep,sg,tag))
E=sorted(ends)
par=lambda a,k: bin(a&k).count('1')&1
def field(i): return [b%2 for b in hashlib.sha256(f"B5 panel {i}".encode()).digest()[:21]]
def block(fld):
    R=[]
    for e in E:
        a=[0]*256
        for d,sg,tag in ends[e]:
            p=sum(fld[v+10] for v in d)&1; a[tag]+=-sg if p else sg
        R.append([sum(-a[t] if par(t,k) else a[t] for t in range(256))**2 for k in range(256)])
    return R
A=[];prev=0;rk=[]
for k in range(17):
    A+=block(field(k)); r=nmod_mat(A,1000003).rank(); rk.append(r)
    s=f"fields {k+1:2d}: rank {r} (+{r-prev})"; print(s); out.write(s+'\n'); prev=r
s=f"I1 {'PASS' if rk[16]==256 else 'FAIL'}; I2 {'PASS' if rk[15]<256 else 'FAIL'}"; print(s); out.write(s+'\n')
