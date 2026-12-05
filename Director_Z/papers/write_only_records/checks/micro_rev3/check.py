"""Micro-review of prop:seven (t=7). Predicates fixed before first run:
P0 control: #6-step prefixes from (0,+1) with x_6=0 equals 20.
P1 histories at (1,+) and (-1,-) are exactly the 20 prefixes + R / + L.
P2 sigma(p+L)/sigma(p+R) = -1 iff a_6=-1, for each of the 20; and sigma(p+R)=sigma(p).
P3 visit vectors over times 0..6 of p+R and p+L coincide.
P4 number of (site, {d,-d}) groups with >=1 same-end-vertex pair at sites +-1,+-3 = 262 (also report per site, d=0 groups).
P5 zero-field example: P(x)*128 == C(7,k) at V=0 for all x.
P6 at V(-4)=pi: 128*P changes by -8 at -3, +8 at -1, 0 elsewhere.
P7 (z3) vertex reduction: no labelling of 20 prefixes with <=8 labels has A_d=B_d=0 all d; one with 9 exists.
P8 (z3) position relaxation, 64 prefixes, 8 labels, sites +-1,+-3: unsat; sites +-1 alone: sat.
Conventions: a_0=+1, x_0=0, visits at times 0..t-1, sigma per eq:amp.
"""
import itertools, sys
from math import comb
from collections import defaultdict, Counter
t=7
def walk(h):
    xs=[0]; 
    for a in h: xs.append(xs[-1]+a)
    return xs
def sigma(h):
    a=(1,)+tuple(h); return (-1)**sum(1 for s in range(1,len(a)) if a[s-1]==a[s]==-1)
def visits(h,T):
    xs=walk(h); return Counter(xs[:T])
H=list(itertools.product((1,-1),repeat=t))
P6=list(itertools.product((1,-1),repeat=6))
pre=[p for p in P6 if walk(p)[6]==0]
res={}
res['P0']=(len(pre),len(pre)==20)
end=lambda h:(walk(h)[-1],h[-1])
A=set(h for h in H if end(h)==(1,1)); B=set(h for h in H if end(h)==(-1,-1))
res['P1']=A==set(p+(1,) for p in pre) and B==set(p+(-1,) for p in pre)
res['P2']=all(sigma(p+(1,))==sigma(p) and (sigma(p+(-1,))*sigma(p+(1,))==-1)==(p[5]==-1) for p in pre)
res['P3']=all(visits(p+(1,),7)==visits(p+(-1,),7) for p in pre)
def dvec(h,g):
    v=visits(h,7); w=visits(g,7); ks=sorted(set(v)|set(w))
    d=tuple((k,v[k]-w[k]) for k in ks if v[k]-w[k]); 
    neg=tuple((k,-c) for k,c in d); return min(d,neg)
groups=defaultdict(list)  # (site,d) -> list of (h,g,signprod)
for h,g in itertools.combinations(H,2):
    if end(h)==end(g): groups[(end(h)[0],dvec(h,g))].append((h[:6],g[:6],sigma(h)*sigma(g)))
cnt={x:sum(1 for k in groups if k[0]==x) for x in (-7,-5,-3,-1,1,3,5,7)}
z0={x:sum(1 for k in groups if k[0]==x and k[1]==()) for x in cnt}
tot=sum(cnt[x] for x in (-3,-1,1,3))
res['P4']=(cnt,'d0',z0,tot,tot==262)
# zero-field example
mask=(0,1,2,3,4,5,0)
def tag(h):
    xs=walk(h); a=(1,)+h; c=0
    for s in range(1,8):
        if a[s]==-1: c^=mask[s-1]
        if s==2 and xs[s]==0 and a[s]==1: c^=6
        if s==4 and xs[s]==0 and a[s]==-1: c^=3
    return c
def law(Vm4):
    amp=defaultdict(int); P=defaultdict(int)
    for h in H:
        xs=walk(h); z=sigma(h)*((-1)**sum(1 for s in range(7) if xs[s]==-4) if Vm4 else 1)
        amp[(end(h),tag(h))]+=z
    for (e,c),v in amp.items(): P[e[0]]+=v*v
    return dict(P)
L0=law(False); Lpi=law(True)
res['P5']=all(L0.get(x,0)==comb(7,(x+7)//2) for x in range(-7,8,2))
diff={x:Lpi.get(x,0)-L0.get(x,0) for x in range(-7,8,2) if Lpi.get(x,0)!=L0.get(x,0)}
res['P6']=(diff,diff=={-3:-8,-1:8})
res['tags_used']=sorted(set(tag(h) for h in H))
for k,v in res.items(): print(k,v,flush=True)
import z3
def vertex(k):
    idx={p:i for i,p in enumerate(pre)}; l=[z3.Int('l%d'%i) for i in range(20)]
    s=z3.Solver(); s.set('timeout',40000)
    for v in l: s.add(v>=0,v<k)
    s.add(l[0]==0)
    for i in range(1,20): s.add(z3.Or([l[i]==l[j] for j in range(i)]+[l[i]<=z3.Sum([z3.If(l[j]==0,0,0) for j in range(1)])+i]))
    eqs=defaultdict(lambda:[[],[]])
    for p,q in itertools.combinations(pre,2):
        d=dvec(p+(1,),q+(1,)); same=p[5]==q[5]
        eqs[d][0 if same else 1].append(sigma(p)*sigma(q)*z3.If(l[idx[p]]==l[idx[q]],1,0))
    for d,(a,b) in eqs.items():
        for part in (a,b):
            if part: s.add(z3.Sum(part)==0)
    return s.check()
def position(sites,k=8):
    idx={p:i for i,p in enumerate(P6)}; l=[z3.Int('m%d'%i) for i in range(64)]
    s=z3.Solver(); s.set('timeout',60000)
    for v in l: s.add(v>=0,v<k)
    n=0
    for (x,d),pl in groups.items():
        if x in sites:
            n+=1; s.add(z3.Sum([sg*z3.If(l[idx[p]]==l[idx[q]],1,0) for p,q,sg in pl])==0)
    return n,s.check()
for k in (8,9): print('P7 vertex k=%d'%k, vertex(k),flush=True)
print('P8 pos +-1,+-3 k=8',position((-3,-1,1,3)),flush=True)
print('P8 pos +-1 k=8',position((-1,1)),flush=True)
