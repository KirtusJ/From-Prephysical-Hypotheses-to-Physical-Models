#!/usr/bin/env python3
"""sqconj.py RESULT.json -- the converse of Z5-10 4b over multi-bit write-only registers. Director Z5. No randomness.

Setting (Z5-10 Parts 2-3): tick = M_V, H, S from (0,+1), a_0 = +1; history h = (a_1..a_t); x_s = x_{s-1}+a_s;
sigma(h) = (-1)^{#s: a_s=a_{s-1}=-1}; n_h(y) = #{s in 0..t-1 : x_s = y}.  A b-bit write-only tag is a list of b
one-bit tags; one-bit tags are F(h) = sum_s g_s(x_s,a_s) mod 2 (Theorem 9a), i.e. the span of the vertex
indicators [h passes (s,x,a)], s = 1..t.  Choose a basis: the end-vertex indicators (s = t) extended by a
complement C (dimension n).  The tag partition (classes = same end vertex, same tag) depends only on the span R of
the tag's components projected to C; R = 0 <=> tag constant on the histories to each end vertex.
For a pair p = {h,h'} with the same end vertex let delta_p in F_2^n be the XOR of the complement coordinates; p is
split by R iff delta_p is not in A = R^perp.  By Theorem 7's remark, position weights = square for every V iff for
every cell (end site x, class [d] of n_h - n_h') the sum of sigma sigma' over split pairs is 0.

PREDICATES (fixed before the first run):
S0 control: from the pair data, R = 0 (A = whole space) satisfies the condition (trivially) and the
   single-functional case reproduces builder 2's exhaustive one-bit result: number of A of codimension 1 that
   qualify is 0 for t = 3..6.
S1 t = 2..5: over ALL subspaces A of F_2^n other than those containing every delta_p, none satisfies the
   condition (i.e. square for every V => tag constant per end vertex, for any number of bits).
S2 t = 6: same over all A of codimension 1 and 2 (R of dimension <= 2).
S3 t = 7: same over all A of codimension 1.
Hypothesis count reported: number of A examined that do not contain all delta_p (those are the non-constant tags).
"""
import sys, json, itertools
def hist(t): return list(itertools.product((1,-1),repeat=t))
def data(t):
    H=hist(t); verts={}; rows=[]
    for h in H:
        x=0; vs=[]; ns={}; prev=1; sg=1
        for s,a in enumerate(h,1):
            ns[x]=ns.get(x,0)+1
            if a==-1 and prev==-1: sg=-sg
            prev=a; x+=a; vs.append((s,x,a))
        rows.append((h,(x,h[-1]),sg,ns,vs))
        for v in vs: verts.setdefault(v,len(verts))
    N=len(verts)
    # column vectors as ints over histories
    col={v:0 for v in verts}
    for i,(h,ev,sg,ns,vs) in enumerate(rows):
        for v in vs: col[v]|=1<<i
    basis={}  # pivot -> vector, for rank
    def add(vec):
        for p in sorted(basis,reverse=True):
            if vec>>p&1: vec^=basis[p]
        if vec: basis[vec.bit_length()-1]=vec; return True
        return False
    endv=[v for v in verts if v[0]==t]; other=[v for v in verts if v[0]<t]
    for v in endv: assert add(col[v])
    comp=[col[v] for v in other if add(col[v])]
    n=len(comp)
    hv=[sum(((comp[k]>>i)&1)<<k for k in range(n)) for i in range(len(rows))]
    cells={}; S={}
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            if rows[i][1]!=rows[j][1]: continue
            sites=set(rows[i][3])|set(rows[j][3])
            d=tuple((y,rows[i][3].get(y,0)-rows[j][3].get(y,0)) for y in sorted(sites))
            d=tuple(e for e in d if e[1]); nd=tuple((y,-c) for y,c in d); d=min(d,nd)
            cell=(rows[i][1][0],d); delta=hv[i]^hv[j]
            if delta==0: continue
            key=(delta,cell); S[key]=S.get(key,0)+rows[i][2]*rows[j][2]
    bycell={}
    for (delta,cell),v in S.items():
        if v: bycell.setdefault(cell,{})[delta]=v
    deltas=set(dl for dl,_ in S)
    return n,len(verts),bycell,deltas,len(rows)
def span(gens):
    sp={0}
    for g in gens:
        if g not in sp: sp|={x^g for x in sp}
    return sp
def subspaces_codim(n,k):
    # A = R^perp with R of dim k: enumerate R by reduced echelon bases; A as membership test via dot products
    full=list(range(1,1<<n))
    seen=set()
    for R in itertools.combinations(full,k):
        sp=span(R)
        if len(sp)!=1<<k: continue
        key=frozenset(sp)
        if key in seen: continue
        seen.add(key); yield R
def all_subspaces(n):
    # every subspace R of F_2^n, by canonical spanning set (frozenset of elements)
    seen={frozenset([0])}; frontier=[frozenset([0])]
    while frontier:
        nxt=[]
        for sp in frontier:
            for g in range(1,1<<n):
                if g in sp: continue
                ns=frozenset(sp|{x^g for x in sp})
                if ns not in seen: seen.add(ns); nxt.append(ns)
        frontier=nxt
    return seen
def dot(a,b): return bin(a&b).count('1')&1
def check(n,bycell,deltas,Rgens):
    split=lambda dl: any(dot(r,dl) for r in Rgens)
    if not any(split(dl) for dl in deltas): return None  # tag constant per end vertex (R kills nothing)
    for cell,m in bycell.items():
        if sum(v for dl,v in m.items() if split(dl)): return False
    return True
out=open(sys.argv[1],'x'); R={"argv":sys.argv}
for t in range(2,8):
    n,N,bycell,deltas,H=data(t); r={"n_complement":n,"vertices":N,"histories":H}
    if t<=5:
        subs=all_subspaces(n); ex=0; q=0; Qs=[]
        for sp in subs:
            if len(sp)==1: continue
            g=[x for x in sp if x]; c=check(n,bycell,deltas,g)
            if c is None: continue
            ex+=1
            if c: q+=1; Qs.append(sorted(g)[:4])
        r.update({"S1_subspaces_R_nonzero_nonconstant":ex,"qualifying(=violations)":q,"examples":Qs[:3]})
    ks=[1,2] if t==6 else [1] if t==7 else []
    for k in ks:
        ex=0;q=0;Qs=[]
        for Rg in subspaces_codim(n,k):
            c=check(n,bycell,deltas,list(span(Rg)-{0}))
            if c is None: continue
            ex+=1
            if c: q+=1; Qs.append(Rg)
        r[f"dimR{k}"]={"examined_nonconstant":ex,"qualifying(=violations)":q,"examples":Qs[:3]}
    print("t",t,r,flush=True); R[t]=r
json.dump(R,out,indent=1); out.close()
