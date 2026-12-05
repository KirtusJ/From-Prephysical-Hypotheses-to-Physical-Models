"""w7possat.py OUT SITES [T] [K] -- Director Z5 (CNF variant of w7pos.py: one-hot labels, totalizer cardinality, CaDiCaL 1.5.3 via PySAT; same predicates R0-R2; R3 decided by SAT; optional horizon T (default 7) and label count K (default 8)). Independent encoding of the t=7 POSITION-law width question
(claim by the other director, PR 293 comments 7444765733 / 7444802482: 3 bits cannot give the binomial
position law at every V at t=7). Written from the givens, not from their encoder.
Relaxation: every write before tick 7 is a function of the 6-step prefix; the tick-7 write depends on the
end vertex only. So at every end vertex the class of a history is the class of its prefix under a map
L: {64 prefixes} -> {0..k-1} (k = 2^b), common to all vertices. Every b-bit run is an instance.
Criterion (Theorem 6, per end SITE, including d=0): for each site x in SITES and each d up to sign,
sum over unordered pairs of distinct histories ending at site x in the same vertex and the same class,
with n_h - n_h' = +-d, of sigma(h) sigma(h') equals 0. Visit vectors over times 0..6.
Predicates fixed before the first run:
 R0 control: 128 histories; 64 prefixes.
 R1 control: the 4-bit construction of Proposition 'Every later horizon' satisfies every equation (integer sums).
 R2 control: random labelings with k=8 violate some equation (report fraction of 200, seed 20261205).
 R3 z3 decision for k=8 on SITES; if sat, the model is checked by integer sums and numerically.
Symmetry breaking: L(p_i) <= i (canonical first-occurrence labelling keeps every partition).
"""
import sys, os, json, random, time
from itertools import product, combinations
from collections import defaultdict
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
out=sys.argv[1]; SITES=[int(s) for s in sys.argv[2].split(',')]; assert not os.path.exists(out)
T=int(sys.argv[3]) if len(sys.argv)>3 else 7; K=int(sys.argv[4]) if len(sys.argv)>4 else 8
pre=list(product((1,-1),repeat=T-1)); idx={w:i for i,w in enumerate(pre)}
H=[]
for w7 in product((1,-1),repeat=T):
    x,a,sg,vis=0,1,1,[]
    for s in w7:
        vis.append(x)
        if s==-1 and a==-1: sg=-sg
        x+=s; a=s
    H.append(dict(p=idx[w7[:T-1]],end=(x,a),sg=sg,n=tuple(vis.count(y) for y in range(-T,T+1))))
rec={'argv':sys.argv,'R0':len(H)==2**T and len(pre)==2**(T-1)}
EQ=defaultdict(list)
for h,g in combinations(H,2):
    if h['end']==g['end'] and h['end'][0] in SITES:
        d=tuple(p-q for p,q in zip(h['n'],g['n'])); key=(h['end'][0],min(d,tuple(-c for c in d)))
        EQ[key].append((h['p'],g['p'],h['sg']*g['sg']))
rec['equations']=len(EQ)
def ok(L): return all(sum(s for i,j,s in P if L[i]==L[j])==0 for P in EQ.values())
def tagF(w):
    xs=[];x=0
    for s in w: x+=s; xs.append(x)
    u=int(xs[1]==0); v=int(xs[1]==0 and w[1]==1); v^=int(w[2]==-1 and xs[2]!=-1)
    return u+2*v+4*(w[4]==-1)+8*(w[5]==-1)
rec['R1']=ok([tagF(w) for w in pre]) if T==7 else None
rng=random.Random(20261205); rec['R2_random_k8_passing']=sum(ok([rng.randrange(K) for _ in pre]) for _ in range(200))
N=len(pre); pool=IDPool(); cnf=CNF()
X=lambda i,c: pool.id(('x',i,c))
for i in range(N):
    lits=[X(i,c) for c in range(min(K,i+1))]          # symmetry breaking: label(p_i) <= i
    for c in range(min(K,i+1),K): cnf.append([-X(i,c)])
    for cl in CardEnc.equals(lits=lits,bound=1,vpool=pool,encoding=EncType.pairwise).clauses: cnf.append(cl)
SAME={}
def same(i,j):
    if (i,j) in SAME: return SAME[(i,j)]
    v=pool.id(('s',i,j)); ys=[]
    for c in range(K):
        y=pool.id(('y',i,j,c)); ys.append(y)
        cnf.extend([[-y,X(i,c)],[-y,X(j,c)],[y,-X(i,c),-X(j,c)]])
    cnf.append([-v]+ys)
    for y in ys: cnf.append([v,-y])
    SAME[(i,j)]=v; return v
for P in EQ.values():
    acc=defaultdict(int)
    for i,j,v in P: acc[(min(i,j),max(i,j))]+=v
    lits=[]; negs=0
    for (i,j),c in acc.items():
        if c==0: continue
        v=same(i,j)
        if c>0: lits+=[v]*c
        else: lits+=[-v]*(-c); negs+=-c
    if lits:
        for cl in CardEnc.equals(lits=lits,bound=negs,vpool=pool,encoding=EncType.totalizer).clauses: cnf.append(cl)
rec['clauses']=len(cnf.clauses); rec['vars']=pool.top
t0=time.time()
with Cadical153(bootstrap_with=cnf.clauses) as S:
    r=S.solve(); rec['R3']='sat' if r else 'unsat'; rec['seconds']=round(time.time()-t0,1)
    if r:
        m=set(x for x in S.get_model() if x>0)
        M=[next(c for c in range(K) if X(i,c) in m) for i in range(N)]
        rec['R3_model_ok']=ok(M); rec['R3_model']=M
open(out,'x').write(json.dumps(rec)+'\n'); print(json.dumps(rec))
