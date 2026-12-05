#!/usr/bin/env python3
"""min5.py RESULT.json -- Director Z5, independent check of G5's horizon claim. No randomness.
Registers from (0,+1) modulo end-vertex functions = subspaces R of the complement C (dim n = (t-1)(t-2)/2),
as in square_converse/sqconj.py; pair p={h,h'} (same end vertex) is MERGED iff delta_p in A = R^perp.
PREDICATES (fixed first):
M1 t = 2,3,4: no subspace R gives a merged pair AND the binomial position law for every V
   (criterion: for each end site x and class [d] (d = 0 included), sum of sigma sigma' over merged pairs = 0).
M2 t = 5: at least one R does (W5 exists); report how many R (all subspaces of F_2^6) qualify.
M3 control: for every t, R = whole space (A = 0, nothing merged) passes the criterion.
"""
import sys, json, itertools
def data(t):
    H=list(itertools.product((1,-1),repeat=t)); rows=[]; verts={}
    for h in H:
        x=0; vs=[]; ns={}; prev=1; sg=1
        for s,a in enumerate(h,1):
            ns[x]=ns.get(x,0)+1
            if a==-1 and prev==-1: sg=-sg
            prev=a; x+=a; vs.append((s,x,a))
        rows.append(((x,h[-1]),sg,ns,vs))
        for v in vs: verts.setdefault(v,len(verts))
    col={v:0 for v in verts}
    for i,r in enumerate(rows):
        for v in r[3]: col[v]|=1<<i
    basis={}
    def add(vec):
        for p in sorted(basis,reverse=True):
            if vec>>p&1: vec^=basis[p]
        if vec: basis[vec.bit_length()-1]=vec; return True
        return False
    for v in verts:
        if v[0]==t: add(col[v])
    comp=[col[v] for v in verts if v[0]<t and add(col[v])]
    n=len(comp); hv=[sum(((c>>i)&1)<<k for k,c in enumerate(comp)) for i in range(len(rows))]
    pairs=[]
    for i,j in itertools.combinations(range(len(rows)),2):
        if rows[i][0]!=rows[j][0]: continue
        sites=set(rows[i][2])|set(rows[j][2])
        d=tuple((y,rows[i][2].get(y,0)-rows[j][2].get(y,0)) for y in sorted(sites)); d=tuple(e for e in d if e[1])
        d=min(d,tuple((y,-c) for y,c in d))
        pairs.append((hv[i]^hv[j],(rows[i][0][0],d),rows[i][1]*rows[j][1]))
    return n,pairs
def subspaces(n):
    seen={frozenset([0])}; fr=[frozenset([0])]
    while fr:
        nx=[]
        for sp in fr:
            for g in range(1,1<<n):
                if g in sp: continue
                ns=frozenset(sp|{x^g for x in sp})
                if ns not in seen: seen.add(ns); nx.append(ns)
        fr=nx
    return seen
def dot(a,b): return bin(a&b).count('1')&1
out=open(sys.argv[1],'x'); R={"argv":sys.argv}
for t in range(2,6):
    n,pairs=data(t); assert all(dl for dl,_,_ in pairs)
    q=0; ctrl=None; ex=0
    for sp in subspaces(n):
        Rg=[x for x in sp if x]
        merged=[(c,s) for dl,c,s in pairs if not any(dot(r,dl) for r in Rg)]
        S={}
        for c,s in merged: S[c]=S.get(c,0)+s
        ok=all(v==0 for v in S.values())
        if len(sp)==1<<n: ctrl=ok and not merged
        if merged: ex+=1
        if merged and ok: q+=1
    R[t]={"n":n,"pairs":len(pairs),"subspaces_with_merged_pair":ex,"qualifying":q,"control_full_separation":ctrl}
    print(t,R[t],flush=True)
json.dump(R,out,indent=1)
