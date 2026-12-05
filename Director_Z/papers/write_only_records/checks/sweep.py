"""sweep.py OUT -- Z5 audit of G5's finite-setting bound (PR 293 comment 7444457888).
Givens: t=5, launch (0,+1), A_h = 2^{-5/2} sigma(h) prod_{s=0}^{4} z_{x_s}, z_y = exp(-i V(y)).
Weights w on sites -4..4 = (55,55,51,14,32,45,26,15,39); V(y) = 2*pi*k*w_y/64.
Predicates fixed before the first run:
 Q0 control: visited sites at times 0..4 lie in -4..4; 32 histories; 6 end vertices... (count reported).
 Q1 the set D of differences n_h - n_h' over ordered pairs with the same end vertex (x,a), d != 0,
    has the size G5 states (31 if counted up to sign, else reported) and the residues w.d mod 64 are
    pairwise distinct over D and all nonzero (so they do not collide with the d=0 frequency).
 Q2 consequence, checked directly: for every register partition at t=5 in a family (all 679 partitions
    are not enumerated here; instead) every single pair-class merge and W5: max_{k=0..32} |P_reg - target|
    >= 1/32 - 1e-12 whenever the identity fails at some k in 0..63, for both targets (binomial, own law).
 Q3 symmetry: |f(k)| = |f(64-k)| for the checked registers.
Exact residues are integers; Q2/Q3 use floats with tolerance 1e-12 (sums of <= 1024 unit terms / 32).
"""
import sys, os, json, cmath, math
from itertools import product, combinations
from collections import defaultdict
out=sys.argv[1]; assert not os.path.exists(out)
W=dict(zip(range(-4,5),(55,55,51,14,32,45,26,15,39)))
H=[]
for word in product((1,-1),repeat=5):
    x,a,sg,vis=0,1,1,[]
    for s in word:
        vis.append(x)
        if s==-1 and a==-1: sg=-sg
        x+=s; a=s
    n=tuple(vis.count(y) for y in range(-4,5))
    H.append(dict(word=word,end=(x,a),sg=sg,n=n,vis=vis))
rec={'argv':sys.argv,'Q0_sites_ok':all(-4<=v<=4 for h in H for v in h['vis']),'histories':len(H),
     'end_vertices':len({h['end'] for h in H})}
D=set()
for h,g in product(H,H):
    if h['end']==g['end']:
        d=tuple(p-q for p,q in zip(h['n'],g['n']))
        if any(d): D.add(d)
res={d:sum(W[y]*d[i] for i,y in enumerate(range(-4,5)))%64 for d in D}
upto={min(d,tuple(-c for c in d)) for d in D}
rec.update(D_ordered=len(D),D_up_to_sign=len(upto),residues_distinct=len(set(res.values()))==len(D),
           residues_nonzero=all(r!=0 for r in res.values()))
def law(cls,V):
    amp=defaultdict(complex)
    for i,h in enumerate(H):
        z=1
        for y in h['vis']: z*=cmath.exp(-1j*V[y])
        amp[cls[i]]+=h['sg']*z/2**2.5
    P=defaultdict(float)
    for c,v in amp.items(): P[c[0]]+=abs(v)**2
    return P
def own(V): return law([(h['end'],0) for h in H],V)
binom={}
for h in H: binom[h['end']]=binom.get(h['end'],0)+1/32
regs={'full_separation':[(h['end'],i) for i,h in enumerate(H)],'W5':None}
tag=[]
for h in H:
    x,t=0,0
    for i,s in enumerate(h['word'],1):
        x+=s
        if s==-1 and (i<=2 or (i==3 and x!=-1)): t|=1<<(i-1)
    tag.append((h['end'],t))
regs['W5']=tag
# every single merge of two histories with the same end vertex (rest separated)
pairs=[(i,j) for i,j in combinations(range(32),2) if H[i]['end']==H[j]['end']]
for i,j in pairs:
    c=[(h['end'],q) for q,h in enumerate(H)]; c[j]=c[i]; regs[f'merge_{i}_{j}']=c
Q2=Q3=True; fails={'binomial':0,'own':0}; minmax=9
for name,cls in regs.items():
    for tgt in ('binomial','own'):
        g=[]
        for k in range(64):
            V={y:2*math.pi*k*W[y]/64 for y in W}
            P=law(cls,V); T=binom if tgt=='binomial' else own(V)
            g.append(max(abs(P[v]-T[v]) for v in T))
        if max(g)>1e-12:
            fails[tgt]+=1; m=max(g[:33]); minmax=min(minmax,m); Q2&= m>=1/32-1e-12
        Q3&=all(abs(g[k]-g[(64-k)%64])<1e-12 for k in range(64))
rec.update(registers=len(regs),failing=fails,least_max_gap_over_k0_32=minmax,Q2=Q2,Q3=Q3)
open(out,'x').write(json.dumps(rec,indent=1)+'\n'); print(rec)
