"""extend2.py OUT -- Director Z5. Seed 20261206.
Construction F_t (t >= 5): Corollary 10's two-bit word (u=[x2=0], v=[x2=0,a2=+1] after tick 2;
v ^= [a3=-1, x3 != -1] after tick 3), then after each tick s=5..t-1 write [a=-1] into a fresh bit.
Width 2 + (t-5) = t-3.
Predicates, fixed before the first run:
 F0 control: t=5 gives 28 classes (Corollary 10).
 F1 for t=5..9: same partition as E_t of extend.py (W5 bits + a_5..a_{t-1}), checked pair by pair.
 F2 for t=5..9: binomial vertex law at 20 random potentials, tolerance 1e-12.
 F3 Proposition 8 lower bound ceil(log2(t-1)) reported next to the width t-3.
"""
import sys, os, json, cmath, math, random
from itertools import product
from collections import defaultdict
out=sys.argv[1]; assert not os.path.exists(out)
src=open('extend.py').read(); src=src[src.index('def hist'):src.index('rng=random')]
exec(src)
def tagF(h,t):
    w,xs=h['w'],h['xs']; u=int(xs[1]==0); v=int(xs[1]==0 and w[1]==1)
    v^=int(w[2]==-1 and xs[2]!=-1); c=u|(v<<1)
    for s in range(5,t):
        if w[s-1]==-1: c|=1<<(s-3)
    return c
rng=random.Random(20261206); rec={'argv':sys.argv}
for t in range(5,10):
    H=hist(t); cF=[(h['end'],tagF(h,t)) for h in H]; cE=[(h['end'],tagE(h,t)) for h in H]
    F1=all((cF[i]==cF[j])==(cE[i]==cE[j]) for i in range(len(H)) for j in range(len(H)))
    binom=defaultdict(float)
    for h in H: binom[h['end']]+=1/len(H)
    worst=0
    for _ in range(20):
        V={y:rng.uniform(-math.pi,math.pi) for y in range(-t,t+1)}
        P=law(H,[c[1] for c in cF],V); worst=max(worst,max(abs(P[v]-binom[v]) for v in binom))
    rec[t]=dict(classes=len(set(cF)),F1=F1,F2_worst=worst,F2=worst<1e-12,width=t-3,bits_lower_bound=math.ceil(math.log2(t-1)))
open(out,'x').write(json.dumps(rec,indent=1)+'\n'); print(rec)
