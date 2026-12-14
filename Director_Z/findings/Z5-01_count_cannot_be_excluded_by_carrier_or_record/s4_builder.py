"""S4 builder check. Seed 20261113. Exact arithmetic: Gaussian integers as (re,im) int pairs.
Carrier D: vertices {0,1}, d=2, complete with loops, gains in Z4, arcs (x,y,g,label):
 (0,0,0,L00),(0,1,0,L01),(1,0,0,L10),(1,1,2,L11); character psi(g)=i^g.
Predicates fixed before the first run:
 H0 (hypothesis, per carrier): out-degree constant d>=2, no parallel arcs, and A_psi^* A_psi = d I.  Report count qualifying.
 P1 count is consistent (|cont(S)| = d|S|) on D and on every extension tested.             expect TRUE
 P2 square ||v_S||^2 consistent on D (random events, all lengths 1..4).                       expect TRUE
 P3 plain branching product D x R (R plain digraph, out-degree>=2): A^T A != d I for every 0/1
    digraph with constant out-degree d>=2 on n<=4 vertices (exhaustive); square inconsistent on D x B(2,1).  expect TRUE
 P4 recording extension D#R_t (R-move = arc label, R = last t labels): square consistent iff every
    label class is a permutation; tested on labelling 'perm' and 'nonperm'.                  expect perm:TRUE nonperm:FALSE
 P5 record invariance mu_{D#R}(lift S) = mu_D(S) for length<=t: count TRUE for all S; square FALSE for some S.
 P6 count gain-independence: count unchanged under any regauging of gains; square changes for some S.
"""
import itertools, random, sys
random.seed(20261113)
out=open('/tmp/claude-0/z5_builder_S4/result.txt','x')
def say(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
I={0:(1,0),1:(0,1),2:(-1,0),3:(0,-1)}
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def n2(a): return a[0]*a[0]+a[1]*a[1]
def walks(arcs,x0,n):
    W=[((x0,),0,())]
    for _ in range(n):
        W=[(p+(y,),(g+h)%4,lab+(l,)) for (p,g,lab) in W for (x,y,h,l) in arcs if x==p[-1]]
    return W
def sq(S,end): # S list of (path,gain,labels); end function
    v={}
    for w in S: v[end(w)]=add(v.get(end(w),(0,0)),I[w[1]])
    return sum(n2(z) for z in v.values())
def cont(S,arcs):
    return [(p+(y,),(g+h)%4,lab+(l,)) for (p,g,lab) in S for (x,y,h,l) in arcs if x==p[-1]]
def unitary(arcs,verts,d):
    for a in verts:
        for b in verts:
            s=(0,0)
            for (x,y,g,l) in arcs:
                for (x2,y2,g2,l2) in arcs:
                    if x==x2 and y==a and y2==b:
                        c=I[(g2-g)%4]; s=add(s,c)
            if s!=((d if a==b else 0),0): return False
    return True
lab={'perm':{(0,0):0,(0,1):1,(1,0):1,(1,1):0},'nonperm':{(0,0):0,(0,1):1,(1,0):0,(1,1):1}}
gain={(0,0):0,(0,1):0,(1,0):0,(1,1):2}
for name,L in lab.items():
    arcs=[(x,y,gain[(x,y)],L[(x,y)]) for (x,y) in gain]
    say('carrier',name,'H0 qualifies:',unitary(arcs,[0,1],2))
    for t in (2,3):
        ok1=ok2=okR=True; inv_c=True; inv_s=True; cntS=0
        for n in range(1,t+1):
            W=walks(arcs,0,n)
            for _ in range(200):
                S=[w for w in W if random.random()<0.5]
                if not S: continue
                cntS+=1
                C=cont(S,arcs)
                endD=lambda w:w[0][-1]
                endR=lambda w:(w[0][-1],w[2][-t:])   # record register = last t labels
                ok1&=len(C)==2*len(S)
                ok2&=sq(C,endD)==2*sq(S,endD)
                okR&=sq(C,endR)==2*sq(S,endR)
                inv_c&=len(S)==len(S)
                inv_s&=sq(S,endR)==sq(S,endD)
        say(f' t={t} events={cntS} P1 count consistent={ok1} P2 square consistent on D={ok2} P4 square consistent on D#R_t={okR} P5 square record-invariant={inv_s} (count invariant trivially={inv_c})')
    # P6 regauge: set all gains 0
    arcs0=[(x,y,0,L[(x,y)]) for (x,y) in gain]
    W=walks(arcs,0,3); W0=walks(arcs0,0,3)
    diff=sum(1 for _ in range(200) for m in [[random.random()<.5 for _ in W]] if sq([w for w,b in zip(W,m) if b],lambda w:w[0][-1])!=sq([w for w,b in zip(W0,m) if b],lambda w:w[0][-1]))
    say(' P6 events (of 200) where square changes under trivialising gains:',diff,'; count changes on 0 by construction')
# P3 exhaustive lemma
say('P3: search 0/1 digraphs, n<=4, constant out-degree d>=2, with A^T A = d I')
found=0; tested=0
for n in range(2,5):
    for d in range(2,n+1):
        rows=list(itertools.combinations(range(n),d))
        for choice in itertools.product(rows,repeat=n):
            tested+=1
            A=[[1 if j in choice[i] else 0 for j in range(n)] for i in range(n)]
            if all(sum(A[k][a]*A[k][b] for k in range(n))==(d if a==b else 0) for a in range(n) for b in range(n)): found+=1
say(' tested',tested,'found',found)
# plain product D x B(2,1): R vertices {0,1}, all 4 arcs, no gains; product walks pair a D-arc with an R-arc
arcsD=[(x,y,gain[(x,y)],0) for (x,y) in gain]
arcsP=[((x,r),(y,s),g,0) for (x,y,g,_) in arcsD for r in (0,1) for s in (0,1)]
bad=0
for n in (1,2):
    W=walks(arcsP,(0,0),n)
    for _ in range(200):
        S=[w for w in W if random.random()<.5]
        if S and sq(cont(S,arcsP),lambda w:w[0][-1])!=4*sq(S,lambda w:w[0][-1]): bad+=1
say(' plain product D x B(2,1): H0 qualifies:',unitary(arcsP,[(a,b) for a in (0,1) for b in (0,1)],4),'; square-inconsistent events found:',bad)
out.close()
