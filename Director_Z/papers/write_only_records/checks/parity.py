"""parity.py OUT -- Director Z5. Site-visit-parity register (Camilleri-Rohde-Twamley 2014, theta_M=pi/2, theta_B=theta_C):
tag(h) = n_h mod 2 (visits at times 0..t-1). Predicates fixed first:
 P0 control: t=5 class count from (0,+): G5 reports 28 classes, 4 of size 2.
 P1 at V=0 exact integer: is the position law B_t for t=1..10 (report per t)?
 P2 t=5, V(+1)=pi/2 others 0: G5 reports position law (1,5,14,6,5,1)/32.
 P3 at random V (seed 1): does the position law equal B_t (report max dev for t=5..8)?
 P4 symmetric start (|+>+i|->)/sqrt2 and (|+>+|->)/sqrt2 at V=0, t=1..8: binomial? (report)"""
import sys,os,json,math,cmath,random
from itertools import product
from collections import defaultdict
out=sys.argv[1]; assert not os.path.exists(out)
def hists(t,a0=1):
    for w in product((1,-1),repeat=t):
        x=0;a=a0;sg=1;n=defaultdict(int)
        for b in w:
            n[x]+=1
            if a==-1 and b==-1: sg=-sg
            x+=b;a=b
        yield w,x,a,sg,dict(n)
def law(t,V,a0=1):
    cls=defaultdict(complex)
    for w,x,a,sg,n in hists(t,a0):
        ph=cmath.exp(-1j*sum(V.get(y,0)*k for y,k in n.items()))
        key=(x,a,tuple(sorted(y for y,k in n.items() if k%2)))
        cls[key]+=sg*ph
    P=defaultdict(float)
    for (x,a,_),A in cls.items(): P[x]+=abs(A)**2/2**t
    return P,cls
B=lambda t:{2*k-t:math.comb(t,k)/2**t for k in range(t+1)}
dev=lambda P,Q:max(abs(P.get(k,0)-Q.get(k,0)) for k in set(P)|set(Q))
r={}
P,cls=law(5,{})
sizes=defaultdict(int)
for w,x,a,sg,n in hists(5):
    sizes[(x,a,tuple(sorted(y for y,k in n.items() if k%2)))]+=1
r['P0_classes']=len(sizes); r['P0_size2']=sum(1 for v in sizes.values() if v==2)
r['P1']={t:dev(law(t,{})[0],B(t)) for t in range(1,11)}
P,_=law(5,{1:math.pi/2}); r['P2']=[round(P.get(x,0)*32,9) for x in range(-5,6,2)]
rng=random.Random(1)
r['P3']={t:dev(law(t,{y:rng.uniform(0,2*math.pi) for y in range(-t,t+1)})[0],B(t)) for t in range(5,9)}
# symmetric starts: combine a0=+1 and a0=-1 amplitudes with weights
def law_mix(t,c):
    cls=defaultdict(complex)
    for a0,amp in ((1,1/math.sqrt(2)),(-1,c/math.sqrt(2))):
        for w,x,a,sg,n in hists(t,a0):
            key=(x,a,tuple(sorted(y for y,k in n.items() if k%2)))
            cls[key]+=amp*sg
    P=defaultdict(float)
    for (x,a,_),A in cls.items(): P[x]+=abs(A)**2/2**t
    return P
r['P4_i']={t:dev(law_mix(t,1j),B(t)) for t in range(1,9)}
r['P4_1']={t:dev(law_mix(t,1),B(t)) for t in range(1,9)}
open(out,'x').write(json.dumps(r,indent=1)); print(json.dumps(r,indent=1))
