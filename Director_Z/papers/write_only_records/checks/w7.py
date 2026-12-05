"""w7.py OUT -- Director Z5. Independent check of a claim by the other director (PR 293 comment 7444743372):
at t=7 from (0,+1), no write-only run with 3 bits gives the binomial VERTEX law at every static V.
Reasoning to be checked by computation: histories ending at (+1,+) and (-1,-) at t=7 are the 20 length-6
prefixes with x_6 = 0, followed by R or L. A write-only register's tag is tau_6(prefix) XOR m(final vertex)
(the tick-7 write depends on (x_7, a_7) only), so both vertices see the same partition of the 20 prefixes,
and a b-bit run gives at most 2^b blocks. Vertex-law criterion (Theorem 6 applied vertex by vertex):
for each vertex and each d (incl. 0), sum over unordered same-class pairs with n_h - n_h' in {d,-d} of
sigma(h) sigma(h') = 0. Signs and visit vectors are computed on the full 7-step histories, independently
of the other director's A/B split.
Predicates fixed before the first run:
 Q0 control: 20 prefixes; 20 histories end at each of the two vertices.
 Q1 control: the 4-bit run of Proposition "Every later horizon" at t=7 induces a partition of the 20 prefixes
    that satisfies the criterion at both vertices (computed from its tags).
 Q2 per-vertex relaxation: with labels <= 7 each vertex alone is UNSAT; with 8 each alone is SAT (reproduces
    the other director's earlier report; reported, not assumed).
 Q3 joint, labels <= 8: UNSAT (z3).
 Q4 joint, labels <= 9: SAT; the model is checked by direct integer sums and by the vertex law at 20 random V.
"""
import sys, os, json, math, cmath, random
from itertools import product, combinations
from collections import defaultdict
import z3
out=sys.argv[1]; assert not os.path.exists(out)
def walk(w):
    x,a,sg,vis=0,1,1,[]
    for s in w:
        vis.append(x)
        if s==-1 and a==-1: sg=-sg
        x+=s; a=s
    return x,a,sg,tuple(vis.count(y) for y in range(-7,8)),vis
pre=[w for w in product((1,-1),repeat=6) if sum(w)==0]
rec={'argv':sys.argv,'Q0_prefixes':len(pre)}
V1={}
for last,vert in ((1,(1,1)),(-1,(-1,-1))):
    H=[]
    for i,w in enumerate(pre):
        x,a,sg,n,vis=walk(w+(last,)); assert (x,a)==vert
        H.append((i,sg,n))
    V1[vert]=H
rec['Q0']=len(pre)==20 and all(len(H)==20 for H in V1.values())
def groups(vert):
    G=defaultdict(list)
    for (i,si,ni),(j,sj,nj) in combinations(V1[vert],2):
        d=tuple(p-q for p,q in zip(ni,nj)); key=min(d,tuple(-c for c in d))
        G[key].append((i,j,si*sj))
    return G
GR={v:groups(v) for v in V1}
def ok(lab,verts):
    for v in verts:
        for key,L in GR[v].items():
            if sum(s for i,j,s in L if lab[i]==lab[j])!=0: return False
    return True
# Q1: the 4-bit construction (Cor 10 two bits + a_5, a_6 records)
def tagF(w):
    xs=[];x=0
    for s in w: x+=s; xs.append(x)
    u=int(xs[1]==0); v=int(xs[1]==0 and w[1]==1); v^=int(w[2]==-1 and xs[2]!=-1)
    return (u,v,w[4],w[5])
lab=[tagF(w) for w in pre]
rec['Q1_blocks']=len(set(lab)); rec['Q1']=ok(lab,list(V1))
def solve(k,verts):
    s=z3.Solver(); L=[z3.Int(f'l{i}') for i in range(20)]
    for i,l in enumerate(L): s.add(l>=0,l<k,l<=i)          # symmetry breaking: label i <= index i
    for i in range(1,20): s.add(L[i]<=z3.Max(*[L[j] for j in range(i)])+1) if False else None
    for v in verts:
        for key,P in GR[v].items():
            s.add(z3.Sum([z3.If(L[i]==L[j],sv,0) for i,j,sv in P])==0)
    r=s.check()
    m=[s.model()[l].as_long() for l in L] if r==z3.sat else None
    return str(r),m
for v in V1:
    rec[f'Q2_{v}_7']=solve(7,[v])[0]; rec[f'Q2_{v}_8']=solve(8,[v])[0]
rec['Q2']=all(rec[f'Q2_{v}_7']=='unsat' and rec[f'Q2_{v}_8']=='sat' for v in V1)
r8,_=solve(8,list(V1)); rec['Q3']=r8=='unsat'; rec['Q3_raw']=r8
r9,m9=solve(9,list(V1)); rec['Q4_raw']=r9
if m9:
    rec['Q4_blocks']=len(set(m9)); direct=ok(m9,list(V1))
    rng=random.Random(20261205); worst=0
    for _ in range(20):
        V={y:rng.uniform(-math.pi,math.pi) for y in range(-7,8)}
        for last,vert in ((1,(1,1)),(-1,(-1,-1))):
            amp=defaultdict(complex)
            for i,w in enumerate(pre):
                x,a,sg,n,vis=walk(w+(last,)); z=1
                for y in vis: z*=cmath.exp(-1j*V[y])
                amp[m9[i]]+=sg*z
            P=sum(abs(A)**2 for A in amp.values())/128
            worst=max(worst,abs(P-20/128))
    rec['Q4_worst']=worst; rec['Q4']=direct and worst<1e-12
else: rec['Q4']=False
open(out,'x').write(json.dumps(rec,indent=1,default=str)+'\n'); print(json.dumps(rec,indent=1,default=str))
