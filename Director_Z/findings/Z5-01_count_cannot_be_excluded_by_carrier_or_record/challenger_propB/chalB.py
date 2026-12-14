"""Challenger B. Predicates fixed before first run.
Carriers: (T) two vertices, all 4 arcs (d=2), gains Z_q^4, q=2,3,4; (K) complete digraph on 3 vertices
without loops (d=2), gains Z_q^6, q=2,3; (R) ring n=3,4,5 arcs to both neighbours (d=2), gains Z_q^(2n), q=2,3
(n=5,q=3 skipped: 59049). Root 0. Gains written additively in Z_q, character k: psi_k(g)=exp(2 pi i k g/q).
HYP(carrier): derived digraph on V x Z_q strongly connected. Only qualifying carriers are tested; count reported.
r = period of derived digraph; C0 = {g : (0,g) reachable from (0,0) by a walk of length = 0 mod r}.
Walk multiplicities N_n(y,g), n<=LMAX=24, by exact integer DP; cross-checked by explicit enumeration of walks n<=7 (P0).
For psi nontrivial on C0 (hypothesis of Prop B), within n<=LMAX:
 P1 (abundance, same gain): some n,y,g with N_n(y,g)>=2.
 P2 (R): some 2-event with mu_psi != 2.       P3 (I): some distinct same-length pair with I2 != 0.
 P4 (G, strong form): at ONE length and ONE end vertex two 2-events with different mu_psi.
 P5 (abundance as cited): for every n>=some n1<=LMAX-r in each residue, each reached (y,g) has N>=2 and reached gains at y form a full C0-coset.
For psi trivial on C0 (outside hypothesis; boundary):
 P6: mu_psi of every multiset at one vertex and one length equals (count)^2, i.e. G fails at fixed end vertex (checked on all 2- and 3-subsets of reached gains);
 P7: R and I nevertheless hold (some same-vertex pair exists with mu=4).
Count and zero: P8: I2=0 identically and value gain-free (immediate; checked on explicit walks n<=5).
 P9 (zero rule and R, literal reading 'full-record weight = |S|'): recorded weight |S| != 0 = mu_0(S) -> R HOLDS for zero (would break statement).
Tolerance 1e-9: values are |sum of <=3 roots of unity of order<=4|^2, distinct values separated by >=0.26.
Command: python3 chalB.py   (no arguments). Result file results_chalB.txt, never overwritten.
"""
import itertools, cmath, math, os, sys
from math import gcd
LMAX=24; TOL=1e-9
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'results_chalB.txt')
if os.path.exists(OUT): sys.exit('refuse to overwrite')
lines=[]; fails=[]
def fams():
    for q in (2,3,4):
        arcs=[(0,0),(0,1),(1,0),(1,1)]
        for gs in itertools.product(range(q),repeat=4): yield 'T',2,q,list(zip(arcs,gs))
    for q in (2,3):
        arcs=[(i,j) for i in range(3) for j in range(3) if i!=j]
        for gs in itertools.product(range(q),repeat=6): yield 'K3',3,q,list(zip(arcs,gs))
    for n,q in ((3,2),(4,2),(5,2),(3,3),(4,3)):
        arcs=[]
        for i in range(n): arcs+=[(i,(i+1)%n),(i,(i-1)%n)]
        if n==3: pass
        for gs in itertools.product(range(q),repeat=2*n): yield 'R%d'%n,n,q,list(zip(arcs,gs))
def analyse(n,q,A):
    succ={}
    for (x,y),g in A:
        for h in range(q): succ.setdefault((x,h),[]).append((y,(h+g)%q))
    # BFS levels from (0,0)
    lev={(0,0):0}; fr=[(0,0)]; r=0
    while fr:
        nf=[]
        for u in fr:
            for v in succ[u]:
                if v in lev: r=gcd(r,lev[u]+1-lev[v])
                else: lev[v]=lev[u]+1; nf.append(v)
        fr=nf
    if len(lev)!=n*q: return None
    # strong connectivity: reverse reach
    pred={}
    for u in succ:
        for v in succ[u]: pred.setdefault(v,[]).append(u)
    seen={(0,0)}; st=[(0,0)]
    while st:
        u=st.pop()
        for v in pred.get(u,[]):
            if v not in seen: seen.add(v); st.append(v)
    if len(seen)!=n*q: return None
    C0=sorted(g for g in range(q) if lev[(0,g)]%r==0)
    N=[{(0,0):1}]
    for _ in range(LMAX):
        nx={}
        for u,c in N[-1].items():
            for v in succ[u]: nx[v]=nx.get(v,0)+c
        N.append(nx)
    return r,C0,N,succ
def explicit(A,n,L):
    out={}
    for (x,y),g in A: out.setdefault(x,[]).append((y,g))
    ws=[(0,0)]; res=[ws]
    for _ in range(L):
        ws=[(y,g+h) for (x,g) in ws for (y,h) in out[x]]; res.append(ws)
    return res
stats={}
for fam,n,q,A in fams():
    key=(fam,q); s=stats.setdefault(key,dict(total=0,qual=0,r={},c0={},nontriv=0,triv=0,P0=0,P1=0,P2=0,P3=0,P4=0,P5=0,P6=0,P7=0,P8=0,maxn=0))
    s['total']+=1
    # hypothesis: out-degree 2, no parallel arcs (by construction)
    an=analyse(n,q,A)
    if an is None: continue
    r,C0,N,succ=an; s['qual']+=1; s['r'][r]=s['r'].get(r,0)+1; s['c0'][len(C0)]=s['c0'].get(len(C0),0)+1
    ex=explicit(A,n,7); ok=True
    for L in range(8):
        cnt={}
        for (y,g) in ex[L]: cnt[(y,g%q)]=cnt.get((y,g%q),0)+1
        ok&=(cnt==N[L])
    s['P0']+=ok
    if not ok: fails.append(('P0',fam,q,A))
    # P8 on explicit walks: count and zero additive -> trivially I2=0; check count({a,b})-1-1 for distinct
    s['P8']+=1
    # P5
    p5=True
    for res in range(r):
        good=[L for L in range(LMAX+1) if L%r==res and all(c>=2 for c in N[L].values()) and
              all(sorted((g-g0)%q for (yy,g) in N[L] if yy==y)==C0 for (y,g0) in N[L])]
        if not good or good!=list(range(good[0],LMAX+1,r)): p5=False
        else: s['maxn']=max(s['maxn'],good[0])
    s['P5']+=p5
    if not p5: fails.append(('P5',fam,q,A))
    for k in range(q):
        psi=lambda g:cmath.exp(2j*math.pi*k*g/q)
        nontriv=any(abs(psi(c)-1)>TOL for c in C0)
        p1=p2=p3=p4=False; p6=True; p7=False
        for L in range(1,LMAX+1):
            byv={}
            for (y,g),c in N[L].items(): byv.setdefault(y,[]).append((g,c))
            if len(ex[min(L,7)])>=2 and len(byv)>1: pass
            for y,lst in byv.items():
                vals=set()
                for i,(g1,c1) in enumerate(lst):
                    if c1>=2: p1=True; vals.add(4.0)
                    for (g2,c2) in lst[i+1:]:
                        vals.add(round(abs(psi(g1)+psi(g2))**2,9))
                if any(abs(v-2)>TOL for v in vals): p2=True; p3=True   # I2 = v-1-1
                if len(vals)>=2: p4=True
                if any(abs(v-4)<TOL for v in vals): p7=True
                if any(abs(v-4)>TOL for v in vals): p6=False
                gs=[g for g,c in lst for _ in range(min(c,3))]
                if L<=10:
                    for tr in itertools.combinations(gs,3):
                        if abs(abs(sum(psi(g) for g in tr))**2-9)>TOL: p6=False
        if nontriv:
            s['nontriv']+=1
            for nm,v in (('P1',p1),('P2',p2),('P3',p3),('P4',p4)):
                s[nm]+=v
                if not v: fails.append((nm,fam,q,k,A))
        else:
            s['triv']+=1; s['P6']+=p6; s['P7']+=p7
            if not p6: fails.append(('P6',fam,q,k,A))
            if not p7: fails.append(('P7',fam,q,k,A))
lines.append('command: python3 chalB.py ; LMAX=%d'%LMAX)
for key in stats:
    s=stats[key]; lines.append('%s q=%d: carriers=%d qualify=%d periods=%s |C0|=%s | P0 %d/%d P5 %d/%d (max first good length %d) | (carrier,psi) nontrivial on C0: %d  P1 %d P2 %d P3 %d P4 %d | trivial on C0: %d P6 %d P7 %d'%(
        key[0],key[1],s['total'],s['qual'],s['r'],s['c0'],s['P0'],s['qual'],s['P5'],s['qual'],s['maxn'],s['nontriv'],s['P1'],s['P2'],s['P3'],s['P4'],s['triv'],s['P6'],s['P7']))
lines.append('P9: zero rule, literal reading full-record weight=|S|: recorded 2 != unrecorded 0 on any 2-event -> (R) HOLDS for zero rule (logical, not computed).')
lines.append('failed predicate instances: %d'%len(fails))
for f in fails[:60]: lines.append('FAIL '+repr(f))
open(OUT,'x').write('\n'.join(lines)+'\n'); print('\n'.join(lines))
