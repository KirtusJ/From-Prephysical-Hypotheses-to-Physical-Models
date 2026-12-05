#!/usr/bin/env python3
"""twobits.py RESULT.json -- Director Z5 independent check of G5's two-bit claim and t=5 partition count. No randomness
except V draws (seed 20261206).
PREDICATES (fixed first):
B1 G5's 2-bit word (tick 2: u ^= [x=0], v ^= [x=0 and a=+]; tick 3: v ^= [a=- and x != -1]) induces, per end vertex,
   exactly the same partition of the 32 histories as W5 (three bits).
B2 its position law equals the binomial law at 5 random real potentials (float, report worst).
B3 over all flux subgroups at t=5 (all widths), the distinct induced partitions that pass the criterion number exactly 2:
   full separation and W5's partition; report the number of distinct partitions overall (G5: 679 'separation patterns'
   for those attainable; we report ours) and, for each passing partition, the least width = n - (max dim of a subgroup
   A of merged-delta space inducing it), computed as min over qualifying subgroups of (n - dim A).
B4 at V = 0 no 1-bit register gives the binomial law at t = 5 (near-edge bound needs >= 4 tags).
"""
import sys, json, itertools, cmath, math, random
src=open('min5.py').read(); exec(src[:src.index('out=open')])
random.seed(20261206)
def hist(t): return list(itertools.product((1,-1),repeat=t))
def walk(h):
    xs=[0]
    for a in h: xs.append(xs[-1]+a)
    return xs
def tagW5(h):
    xs=walk(h); return (h[0]==-1, h[1]==-1, h[2]==-1 and xs[3]!=-1)
def tag2(h):
    xs=walk(h); u=v=0
    u^= xs[2]==0; v^= (xs[2]==0 and h[1]==1)
    v^= (h[2]==-1 and xs[3]!=-1)
    return (u,v)
def part(tag):
    P={}
    for h in hist(5):
        P.setdefault((walk(h)[-1],h[-1]),{}).setdefault(tag(h),[]).append(h)
    return {k:sorted(sorted(c) for c in v.values()) for k,v in P.items()}
out=open(sys.argv[1],'x'); R={"argv":sys.argv}
R["B1"]=part(tagW5)==part(tag2)
def amp(h,V):
    xs=walk(h); A=1; prev=1
    for s,a in enumerate(h):
        A*=cmath.exp(-1j*V[xs[s]])
        if a==-1 and prev==-1: A=-A
        prev=a
    return A/2**2.5
worst=0
for _ in range(5):
    V={x:random.uniform(-3.2,3.2) for x in range(-5,6)}
    cl={}
    for h in hist(5): k=(walk(h)[-1],h[-1],tag2(h)); cl[k]=cl.get(k,0)+amp(h,V)
    P={}
    for (x,a,c),z in cl.items(): P[x]=P.get(x,0)+abs(z)**2
    worst=max(worst,max(abs(P.get(2*k-5,0)-math.comb(5,k)/32) for k in range(6)))
R["B2_worst"]=worst
n,pairs=data(5)
parts={}; 
for sp in subspaces(n):
    Rg=[x for x in sp if x]
    merged=frozenset(i for i,(dl,c,s) in enumerate(pairs) if not any(dot(r,dl) for r in Rg))
    S={}
    for i in merged: S[pairs[i][1]]=S.get(pairs[i][1],0)+pairs[i][2]
    ok=all(v==0 for v in S.values())
    # width = n - dim A where A = R^perp; dim R = log2 len(sp)
    w=int(math.log2(len(sp)))
    if merged not in parts: parts[merged]=[ok,w]
    else: parts[merged][1]=min(parts[merged][1],w)
passing=[(len(m),w) for m,(ok,w) in parts.items() if ok]
R["B3"]={"distinct_partitions":len(parts),"passing_(merged_pairs,least_width)":sorted(passing)}
# B4: one-bit at V=0
ok1=0
for g in range(1,1<<n):
    S={}
    for dl,c,s in pairs:
        if not dot(g,dl): S[c[0]]=S.get(c[0],0)+s
    if all(v==0 for v in S.values()): ok1+=1
R["B4_one_bit_binomial_at_V0"]=ok1
print(R)
json.dump(R,out,indent=1)
