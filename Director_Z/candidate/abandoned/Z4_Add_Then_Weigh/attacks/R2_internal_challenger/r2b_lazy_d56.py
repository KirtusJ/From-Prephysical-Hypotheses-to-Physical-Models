"""R2b: same as r2_lazy_carriers.py, same predicates Q1-Q4, with d in (5,6).
Class enumerated (an instance qualifies under A1/A4/A10-laziness iff all hold, tested per instance):
 translation-invariant arcs (x,a)->(x+s,a'), s in {-1,0,1}, a,a' in {0,1}; out-degree d (2..4) per vertex, no parallel arcs;
 gains in the N-th roots of unity (N given on command line); A*A = d I (A4); lazy = some arc with s=0;
 strongly connected on Z_n (tested on n=7: digraph reachability).
Gap g(k) = circular distance between the two eigenphases of A(k)/sqrt(d), k on a grid of 2001 points.
Predicates fixed before first run:
Q1: the number of qualifying carriers is > 0 (non-emptiness of A1&A4&lazy in this class).
Q2 (A10 literal, continuum): there is a qualifying carrier with min g <= 0.2 at some k* and g >= 0.8 at every other grid k.
    Expected FAIL by continuity (g is continuous); reported anyway.
Q3 (A10 read as 'valley': set {k: g<0.8} is one interval of measure <= 0.5 and min g <= 0.2): count of carriers.
Q4 (discrete ring reading): for carriers passing Q3, the largest n such that exactly one k in 2*pi*Z/n has g<0.8, at that k g<=0.2 (n up to 200).
Floats decide unitarity: residual threshold 1e-9; separation reported (min residual over failing instances).
"""
import numpy as np, itertools, sys
N=int(sys.argv[1]); OUT=sys.argv[2]; out=open(OUT,'x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
targets=[(s,b) for s in (-1,0,1) for b in (0,1)]
roots=np.exp(2j*np.pi*np.arange(N)/N)
K=np.linspace(-np.pi,np.pi,2001)
def cols(d):
    res=[]
    for sup in itertools.combinations(range(6),d):
        for ph in itertools.product(range(N),repeat=d):
            if ph[0]!=0: continue  # column phase fixed; restored below by a relative phase between columns
            c=np.zeros((3,2),complex)
            for j,p in zip(sup,ph): s,b=targets[j]; c[s+1,b]=roots[p]
            # column norm constant in k: <c_s,c_s'>=0 for s!=s'
            ok=all(abs(np.vdot(c[i],c[j]))<1e-9 for i in range(3) for j in range(3) if i<j)
            if ok: res.append(c)
    return res
def strongly_connected(c0,c1,n=7):
    adj={}
    for a,c in ((0,c0),(1,c1)):
        for x in range(n):
            adj[(x,a)]=[((x+s-1)%n,b) for s in range(3) for b in range(2) if abs(c[s,b])>0]
    V=list(adj)
    def reach(v,A):
        seen={v};st=[v]
        while st:
            u=st.pop()
            for w in A[u]:
                if w not in seen: seen.add(w);st.append(w)
        return seen
    radj={v:[] for v in V}
    for u in V:
        for w in adj[u]: radj[w].append(u)
    return len(reach(V[0],adj))==len(V) and len(reach(V[0],radj))==len(V)
summary=[]
minfail=1e9
for d in (5,6):
    C=cols(d); qual=[]
    for c0 in C:
        for c1 in C:
          for rp in range(N):
            c1r=c1*roots[rp]
            r=0
            for Dl in (-2,-1,0,1,2):
                r=max(r,abs(sum(np.vdot(c0[s],c1r[s+Dl]) for s in range(3) if 0<=s+Dl<3)))
            if r>1e-9: minfail=min(minfail,r); continue
            lazy=np.any(np.abs(c0[1])>0) or np.any(np.abs(c1r[1])>0)
            if not lazy: continue
            if not strongly_connected(c0,c1r): continue
            qual.append((c0,c1r))
    P('d=%d N=%d: unit-columns %d, qualifying (A1,A4,lazy,strongly connected) %d'%(d,N,len(C),len(qual)))
    gaps=[]
    for c0,c1 in qual:
        A=np.zeros((len(K),2,2),complex)
        for s in range(3):
            e=np.exp(-1j*K*(s-1))[:,None]
            A[:,:,0]+=e*c0[s][None,:]; A[:,:,1]+=e*c1[s][None,:]
        ev=np.linalg.eigvals(A/np.sqrt(d)); ph=np.angle(ev)
        dd=np.abs(ph[:,0]-ph[:,1]); g=np.minimum(dd,2*np.pi-dd)
        gaps.append(g)
    if not gaps: continue
    G=np.array(gaps)
    q2=sum(1 for g in G if g.min()<=0.2 and np.sum(g<0.8)<=1)
    q3=[];q4=[]
    for i,g in enumerate(G):
        low=g<0.8
        if g.min()<=0.2 and low.mean()*2*np.pi<=0.5:
            # one interval (circular)
            runs=np.sum(low!=np.roll(low,1))//2
            if runs==1:
                q3.append(i)
                best=0
                for n in range(3,201):
                    kk=2*np.pi*np.arange(n)/n; kk=(kk+np.pi)%(2*np.pi)-np.pi
                    gi=np.interp(kk,K,g)
                    if np.sum(gi<0.8)==1 and gi.min()<=0.2: best=n
                q4.append(best)
    P('  min gap over carriers: distribution of min_k g:',np.round(np.unique(np.round(G.min(1),3)),3)[:20])
    P('  Q2 literal (g small at one k*, >=0.8 at all other grid k): %d of %d'%(q2,len(G)))
    P('  Q3 valley reading: %d of %d'%(len(q3),len(G)), ' Q4 largest ring n with exactly one low k:',sorted(set(q4)))
    summary.append((d,len(qual),q2,len(q3)))
P('smallest failing unitarity residual (separation from 1e-9):',minfail)
P('summary (d,qualifying,Q2,Q3):',summary)
