"""comp.py OUT -- Z5 check of G5's comparator claim (PR 293 comment 7444401284).
Predicates, fixed before the first run:
 P0 control: at V=0 the quantum position law is B(5,1/2) and there are 28 (x,a,tag) cells.
 P1 for each sampled static V on sites -5..5: quantum joint minus classical joint is nonzero
    only in the four cells (+1,+,m1),(+1,+,m2),(-1,-,m1),(-1,-,m2), with values +-C/16, C=cos(V(1)-V(-1)).
 P2 G5's channel (move fraction |C| of the losing cell's mass into its partner, same vertex) applied to
    the classical joint reproduces the quantum joint in all cells; mass moved = |C|/8 = TV(classical, quantum).
 P3 phase-blind bound: TV(quantum at C=1, quantum at C=-1) = 1/4.
Tolerance: 1e-12, i.e. well above double rounding on sums of 32 unit-modulus terms (~1e-15).
Seed 20261205; up to 200 random V. Refuses to overwrite OUT.
"""
import sys, cmath, math, random, json, os
from itertools import product
from collections import defaultdict
out=sys.argv[1]; assert not os.path.exists(out)
def laws(V):
    amp=defaultdict(complex); cl=defaultdict(float)
    for word in product((1,-1),repeat=5):
        x,a,tag,sgn,ph=0,1,0,1,1+0j
        for t,s in enumerate(word,1):
            ph*=cmath.exp(-1j*V.get(x,0.0))   # potential at the site occupied before the tick
            if s==-1 and a==-1: sgn=-sgn
            x+=s; a=s
            if s==-1 and (t<=2 or (t==3 and x!=-1)): tag|=1<<(t-1)
        k=(x,a,tag); amp[k]+=sgn*ph/ (2**2.5); cl[k]+=1/32
    q={k:abs(v)**2 for k,v in amp.items()}
    return q,cl
rec={'argv':sys.argv}
q,cl=laws({})
pos=defaultdict(float)
for (x,a,t),v in q.items(): pos[x]+=v
rec['P0']=len(q)==28 and all(abs(pos[x]-math.comb(5,(x+5)//2)/32)<1e-12 for x in range(-5,6,2))
inter={(1,1,1),(1,1,2),(-1,-1,1),(-1,-1,2)}
rng=random.Random(20261205); P1=P2=True; worst=0
for n in range(200):
    V={y:rng.uniform(-math.pi,math.pi) for y in range(-5,6)}
    q,cl=laws(V); C=math.cos(V[1]-V[-1])
    exp={(1,1,1):C/16,(1,1,2):-C/16,(-1,-1,1):-C/16,(-1,-1,2):C/16}
    for k in cl:
        d=q[k]-cl[k]; e=exp.get(k,0.0); worst=max(worst,abs(d-e)); P1&=abs(d-e)<1e-12
    ch=dict(cl); moved=0
    for vert in ((1,1),(-1,-1)):
        k1,k2=vert+(1,),vert+(2,)
        gain,lose=(k1,k2) if q[k1]>=q[k2] else (k2,k1)
        m=abs(C)*cl[lose]; ch[lose]-=m; ch[gain]+=m; moved+=m
    tv=sum(abs(q[k]-cl[k]) for k in cl)/2
    P2&=all(abs(ch[k]-q[k])<1e-12 for k in cl) and abs(moved-abs(C)/8)<1e-12 and abs(tv-abs(C)/8)<1e-12
rec.update(P1=P1,P2=P2,worst=worst)
qa,_=laws({1:0.0,-1:0.0}); qb,_=laws({1:math.pi,-1:0.0})
rec['P3_tv']=sum(abs(qa[k]-qb[k]) for k in qa)/2
rec['P3']=abs(rec['P3_tv']-0.25)<1e-12
open(out,'x').write(json.dumps(rec,indent=1)+'\n'); print(rec)
