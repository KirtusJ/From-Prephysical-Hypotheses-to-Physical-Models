"""extend.py OUT -- Director Z5, B5 revision 3 candidate. Seed 20261205.
Construction E_t (t >= 5): bits c1, c2 as in Corollary 10's two-bit word? No: use Theorem 9's
three writes (W5) after ticks 1..3, then after each tick s = 5..t-1 write [a = -1] into bit s.
(a_t is fixed by the end vertex.) Width 3 + (t-5).
Predicates, fixed before the first run:
 E0 control: t=5 reproduces Theorem 9 (28 classes; binomial at random V).
 E1 for t = 5..9: the classes of E_t merge at least one pair of distinct histories with the same end vertex.
 E2 for t = 5..9: the class partition is exactly {W5-merged first five steps, identical steps 6..t}:
    h ~ h' iff same end vertex, steps 6..t equal, and the length-5 prefixes are equal or a W5-merged pair.
 E3 for t = 5..9: the vertex law equals the binomial vertex law at 20 random potentials, tolerance 1e-12
    (sums of <= 2^t unit terms scaled by 2^-t; rounding ~1e-15).
 E4 control: the register that records nothing after tick 5 (W5 bits only) fails E3 at t = 6.
"""
import sys, os, json, cmath, math, random
from itertools import product
from collections import defaultdict
out=sys.argv[1]; assert not os.path.exists(out)
def hist(t):
    H=[]
    for w in product((1,-1),repeat=t):
        x,a,sg,vis,xs=0,1,1,[],[]
        for s in w:
            vis.append(x)
            if s==-1 and a==-1: sg=-sg
            x+=s; a=s; xs.append(x)
        H.append(dict(w=w,end=(x,a),sg=sg,vis=vis,xs=xs))
    return H
def w5bits(h):
    w,xs=h['w'],h['xs']; c=0
    if w[0]==-1: c|=1
    if w[1]==-1: c|=2
    if w[2]==-1 and xs[2]!=-1: c|=4
    return c
def tagE(h,t,later=True):
    c=w5bits(h)
    if later:
        for s in range(5,t):            # after tick s, record a_s (1-based tick s)
            if h['w'][s-1]==-1: c|=1<<(s-2)
    return c
def law(H,cls,V):
    amp=defaultdict(complex)
    for h,c in zip(H,cls):
        z=1
        for y in h['vis']: z*=cmath.exp(-1j*V.get(y,0.0))
        amp[(h['end'],c)]+=h['sg']*z
    P=defaultdict(float); n=len(H)
    for (v,c),A in amp.items(): P[v]+=abs(A)**2/n
    return P
rng=random.Random(20261205); rec={'argv':sys.argv}
H5=hist(5); w5={}
for h in H5: w5.setdefault((h['end'],w5bits(h)),[]).append(h['w'])
w5pair={}
for k,ws in w5.items():
    for a in ws:
        for b in ws: w5pair[(a,b)]=True
for t in range(5,10):
    H=hist(t); cls=[tagE(h,t) for h in H]
    classes=defaultdict(list)
    for h,c in zip(H,cls): classes[(h['end'],c)].append(h['w'])
    merged=sum(1 for v in classes.values() if len(v)>1)
    ok2=True
    for h in H:
        for g in H:
            same=(h['end'],tagE(h,t))==(g['end'],tagE(g,t))
            pred=h['end']==g['end'] and h['w'][5:]==g['w'][5:] and (h['w'][:5],g['w'][:5]) in w5pair
            if same!=pred: ok2=False; break
        if not ok2: break
    binom=defaultdict(float)
    for h in H: binom[h['end']]+=1/len(H)
    worst=0
    for _ in range(20):
        V={y:rng.uniform(-math.pi,math.pi) for y in range(-t,t+1)}
        P=law(H,cls,V); worst=max(worst,max(abs(P[v]-binom[v]) for v in binom))
    rec[t]=dict(classes=len(classes),merged_classes=merged,width=3+(t-5),E2=ok2,E3_worst=worst,E3=worst<1e-12)
H=hist(6); cls=[tagE(h,6,later=False) for h in H]
binom=defaultdict(float)
for h in H: binom[h['end']]+=1/64
V={y:rng.uniform(-math.pi,math.pi) for y in range(-6,7)}
P=law(H,cls,V); rec['E4_control_gap']=max(abs(P[v]-binom[v]) for v in binom)
rec['E4']=rec['E4_control_gap']>1e-6
open(out,'x').write(json.dumps(rec,indent=1)+'\n'); print(rec)
