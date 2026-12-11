"""R1: control, F3 with one-bit records (D5), F2 (Sorkin I3).
Predicates fixed before first run:
P0 (control): A3 weight of two walks to one vertex with amps 1/2,-1/2 is 0; with distinct records 1/2.
P1 (F3 as D5 allows): on the Hadamard walk (d=2, Z_n, labels {1,2}) with ONE fresh bit per tick written
   with predicate f, the A3 weight of every end-vertex event equals count*d^-t, for every predicate f
   in a family (label, x mod 2, x>0, x mod 3==0, constant 0). Expected to FAIL for some f -> F3 needs
   records that separate walks (G8 7.1 hypothesis), not 'a fresh record' per tick.
P2 (F3 with full vertex record, ceil(log2 #vertices) bits per tick): weights = counts * d^-t for all end events. Expected pass.
P3 (F2): Sorkin I3 = 0 for 200 random triples of disjoint walk sets (seed 1), |I3| < 1e-12 (float; values O(1)).
"""
import numpy as np, itertools, math, sys
OUT=sys.argv[1]
out=open(OUT,'x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
# P0
w=abs(0.5-0.5)**2; wr=0.5**2+0.5**2
P('P0 A3 weight',w,'recorded',wr,'PASS' if w==0 and wr==0.5 else 'FAIL')
n=7; t=4; d=2
# Hadamard walk arcs: from (x,a): to (x+1,0) gain h[0][a], to (x-1,1) gain h[1][a], H=[[1,1],[1,-1]]
H=[[1,1],[1,-1]]
def walks(t):
    res=[]
    def rec(path,g):
        if len(path)==t+1: res.append((tuple(path),g)); return
        x,a=path[-1]
        for b,dx in ((0,1),(1,-1)):
            rec(path+[((x+dx)%n,b)], g*H[b][a])
    rec([(0,0)],1); return res
W=walks(t)
preds={'label':lambda v:v[1],'xmod2':lambda v:v[0]%2,'x>0':lambda v:int(0<v[0]<=n//2),
       'xmod3==0':lambda v:int(v[0]%3==0),'const0':lambda v:0}
def weights(recfun):
    acc={}
    for p,g in W:
        key=(p[-1],recfun(p))
        acc[key]=acc.get(key,0)+g*d**(-t/2)
    byend={}
    for (y,r),a in acc.items(): byend[y]=byend.get(y,0)+abs(a)**2
    return byend
cnt={}
for p,g in W: cnt[p[-1]]=cnt.get(p[-1],0)+d**(-t)
for name,f in preds.items():
    wt=weights(lambda p:tuple(f(v) for v in p[1:]))
    bad=[y for y in cnt if abs(wt.get(y,0)-cnt[y])>1e-12]
    P('P1 one-bit record f=%s: end events with weight != count*d^-t: %d of %d'%(name,len(bad),len(cnt)), 'example', (bad[0],wt[bad[0]],cnt[bad[0]]) if bad else '')
nb=math.ceil(math.log2(2*n))
wt=weights(lambda p:p[1:])
bad=[y for y in cnt if abs(wt.get(y,0)-cnt[y])>1e-12]
P('P2 full vertex record (%d bits/tick): mismatches %d of %d'%(nb,len(bad),len(cnt)),'PASS' if not bad else 'FAIL')
# P3
rng=np.random.default_rng(1); mx=0
for _ in range(200):
    amps=np.exp(2j*np.pi*rng.integers(0,8,9)/8)*rng.random(9)
    idx=rng.permutation(9); A,B,C=[amps[idx[i*3:(i+1)*3]].sum() for i in range(3)]
    m=lambda *z: abs(sum(z))**2
    I3=m(A,B,C)-m(A,B)-m(A,C)-m(B,C)+m(A)+m(B)+m(C)
    mx=max(mx,abs(I3))
P('P3 max|I3| over 200 triples',mx,'PASS' if mx<1e-12 else 'FAIL')
