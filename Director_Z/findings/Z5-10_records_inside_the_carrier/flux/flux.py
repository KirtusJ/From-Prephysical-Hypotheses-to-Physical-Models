#!/usr/bin/env python3
"""flux.py RESULT.json -- registers are fluxes. Director Z5. Seed 20261206.
Claim (Theorem 10, to be proved by hand): for a one-bit write-only tag F(h) = sum_{s=1..t} g_s(x_s,a_s) mod 2 from
(0,+1), and two histories h, h' with the same end vertex,
   F(h) + F(h') = sum over s = 1..t-2 and sites y strictly between x_s(h) and x_s(h') with y = x_{s-1} parity
                  (i.e. y - s + 1 even) of kappa(s,y)  (mod 2),
   kappa(s,y) = g_s(y+1,+1) + g_{s+1}(y,-1) + g_s(y-1,-1) + g_{s+1}(y,+1)   (the plaquette with bottom (s-1,y)).
And (Fourier) for b bits: sum_c |sum_{h in class c} amp(h)|^2 = 2^-b sum_{chi in F_2^b} |sum_h (-1)^{chi.tag(h)} amp(h)|^2
per end vertex.
PREDICATES (fixed first): F1 the flux identity for every same-end pair, 200 random g (g_s values uniform 0/1 on all
vertices), t = 2..8.  F2 every assignment kappa: plaquettes(s<=t-2) -> F_2 arises from some g (t<=6: the map
g -> kappa restricted to such plaquettes has rank (t-1)(t-2)/2).  F3 the Fourier identity, 100 random 2- and
3-bit tags, t = 6, random real V, float (report worst difference).
"""
import sys, json, itertools, random, cmath
random.seed(20261206)
def hist(t): return list(itertools.product((1,-1),repeat=t))
def walk(h):
    xs=[0]
    for a in h: xs.append(xs[-1]+a)
    return xs
def plaqs(t): return [(s,y) for s in range(1,t-1) for y in range(-(s-1),s,2)]
def kappa(g,s,y): return g.get((s,y+1,1),0)^g.get((s+1,y,-1),0)^g.get((s,y-1,-1),0)^g.get((s+1,y,1),0)
def verts(t): return [(s,x,a) for s in range(1,t+1) for x in range(-s,s+1) for a in (1,-1)]
def F(g,h):
    xs=walk(h); v=0
    for s in range(1,len(h)+1): v^=g.get((s,xs[s],h[s-1]),0)
    return v
out=open(sys.argv[1],'x'); R={"argv":sys.argv}
f1={}
for t in range(2,9):
    H=hist(t); W={h:walk(h) for h in H}; viol=0; pairs=0
    for _ in range(200):
        g={v:random.randint(0,1) for v in verts(t)}
        K={p:kappa(g,*p) for p in plaqs(t)}
        Fv={h:F(g,h) for h in H}
        byend={}
        for h in H: byend.setdefault((W[h][-1],h[-1]),[]).append(h)
        for L in byend.values():
            for h,k in itertools.combinations(L,2):
                pairs+=1; xs,ys=W[h],W[k]; fl=0
                for s in range(1,t-1):
                    lo,hi=sorted((xs[s],ys[s]))
                    for y in range(lo+1,hi):
                        if (y-s+1)%2==0: fl^=K[(s,y)]
                if fl!=Fv[h]^Fv[k]: viol+=1
    f1[t]={"pairs_checked":pairs,"violations":viol}
R["F1"]=f1; print("F1",f1,flush=True)
f2={}
for t in range(2,7):
    V=verts(t); P=plaqs(t); rows=[]
    for p in P:
        vec=0
        for i,v in enumerate(V):
            g={v:1}
            if kappa(g,*p): vec|=1<<i
        rows.append(vec)
    basis={}
    rk=0
    for vec in rows:
        for b in sorted(basis,reverse=True):
            if vec>>b&1: vec^=basis[b]
        if vec: basis[vec.bit_length()-1]=vec; rk+=1
    f2[t]={"plaquettes":len(P),"rank":rk,"formula":(t-1)*(t-2)//2}
R["F2"]=f2; print("F2",f2,flush=True)
def amp(h,V):
    xs=walk(h); a=1; prev=1
    for s,c in enumerate(h):
        a*=cmath.exp(-1j*V[xs[s]])
        if c==-1 and prev==-1: a=-a
        prev=c
    return a/2**(len(h)/2)
worst=0; t=6; H=hist(t)
for _ in range(100):
    b=random.choice((2,3)); gs=[{v:random.randint(0,1) for v in verts(t)} for _ in range(b)]
    V={x:random.uniform(-3.14159,3.14159) for x in range(-t,t+1)}
    A={h:amp(h,V) for h in H}; tag={h:tuple(F(g,h) for g in gs) for h in H}
    byend={}
    for h in H: byend.setdefault((walk(h)[-1],h[-1]),[]).append(h)
    for L in byend.values():
        cl={}
        for h in L: cl[tag[h]]=cl.get(tag[h],0)+A[h]
        lhs=sum(abs(z)**2 for z in cl.values())
        rhs=sum(abs(sum((-1)**sum(c*x for c,x in zip(chi,tag[h]))*A[h] for h in L))**2 for chi in itertools.product((0,1),repeat=b))/2**b
        worst=max(worst,abs(lhs-rhs))
R["F3_worst"]=worst; print("F3",worst)
json.dump(R,out,indent=1); out.close()
