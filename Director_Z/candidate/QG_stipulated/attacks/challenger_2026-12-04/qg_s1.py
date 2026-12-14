"""QG-S1 challenger. Predicates fixed before first run.
Instance: n=4 vertices, out-degree d=2, no loops, no parallel arcs, gains in Z_q (q=2,4),
character chi(k)=exp(2 pi i k/q) faithful. Class K (Q1.1 + Q1.4 needs): A^chi* A^chi = 2I
(chi in U(D), G10 eq. after 561) AND derived digraph hat D strongly connected (Thm 5.26).
Move (Q1.2, reading R): u,v adjacent (arc either way), arcs u->a, v->b, a!=b, become u->b, v->a,
each arc keeps its gain. Holonomy h of rewired 4-cycle = g(u->a) g(v->a)^-1 g(v->b) g(u->b)^-1
with new arcs' gains.
P1: number of carriers in K is > 0 (hypothesis per instance; report count).
P2: every move from a carrier in K keeps "no parallel arcs, no loops" (Q1.2 claim). Expect FALSE?
P3: under reading R, h = identity for every move (so psi(h)=1, Q1.3 factor vacuous).
P4: count moves from K that land in K (Q1.1 needs >0 from each reachable carrier).
P5: combined step T on span{(D,x): D in K}, T(D,x)=sum_{moves D->D' in K} sum_{arcs x->y in D'} chi*psi(h) (D',y)
    satisfies T*T = c I for one c>0 (norm preservation). Variant P5b: arcs taken in D not D'.
Exact: entries Gaussian integers in complex128 (|values| small, exact in float64); checks use ==.
"""
import itertools, numpy as np, sys
def run(q):
    n=4; V=range(n)
    chi=[complex(round(np.cos(2*np.pi*k/q)),round(np.sin(2*np.pi*k/q))) for k in range(q)]
    outs=[ [c for c in itertools.combinations([y for y in V if y!=x],2)] for x in V]
    K={}
    for st in itertools.product(*outs):
        arcs=[(x,y) for x in V for y in st[x]]
        for gs in itertools.product(range(q),repeat=8):
            A=np.zeros((n,n),complex)
            for (x,y),g in zip(arcs,gs): A[y,x]=chi[g]
            if not np.array_equal(A.conj().T@A,2*np.eye(n)): continue
            # derived digraph strong connectivity
            N=n*q; adj={}
            for (x,y),g in zip(arcs,gs):
                for h in range(q): adj.setdefault((x,h),[]).append((y,(h+g)%q))
            def reach(s):
                seen={s};st2=[s]
                while st2:
                    u=st2.pop()
                    for w in adj.get(u,[]):
                        if w not in seen: seen.add(w);st2.append(w)
                return seen
            if len(reach((0,0)))!=N: continue
            if not all((0,0) in reach(s) for s in adj): continue
            K[frozenset(zip(arcs,gs))]=A
    print(f"q={q} P1 |K|={len(K)}")
    bad_par=0; hol_nontriv=0; tot=0; stay=0; moves={}
    for D in K:
        G=dict(D); 
        for (u,a),(v,b) in itertools.permutations(G,2):
            if u==v or a==b: continue
            if (u,v) not in G and (v,u) not in G: continue
            tot+=1
            new=dict(G); gua=new.pop((u,a)); gvb=new.pop((v,b))
            if (u,b) in new or (v,a) in new or u==b or v==a: bad_par+=1; continue
            new[(u,b)]=gua; new[(v,a)]=gvb
            h=(G[(u,a)]-new[(v,a)]+G[(v,b)]-new[(u,b)])%q
            if h: hol_nontriv+=1
            D2=frozenset(new.items())
            if D2 in K: stay+=1; moves.setdefault(D,[]).append(D2)
    print(f"q={q} moves={tot} P2 parallel/loop-creating={bad_par} -> P2 {'HOLDS' if bad_par==0 else 'FAILS'}")
    print(f"q={q} P3 nontrivial holonomy={hol_nontriv} -> P3 {'HOLDS' if hol_nontriv==0 else 'FAILS'}")
    print(f"q={q} P4 moves staying in K={stay}; carriers with >=1 such move={len(moves)}/{len(K)}")
    idx={(D,x):i for i,(D,x) in enumerate((D,x) for D in K for x in range(n))}
    for var in ("new","old"):
        T=np.zeros((len(idx),len(idx)),complex)
        for D,lst in moves.items():
            for D2 in lst:
                A=K[D2] if var=="new" else K[D]
                for x in range(n):
                    for y in range(n):
                        if A[y,x]!=0: T[idx[(D2,y)],idx[(D,x)]]+=A[y,x]
        M=T.conj().T@T; dg=np.diag(M).real
        offd=np.count_nonzero(M-np.diag(np.diag(M)))
        print(f"q={q} P5[{var}] diag(T*T) values={sorted(set(dg.tolist()))} offdiag nonzero={offd} -> "
              f"{'HOLDS' if offd==0 and len(set(dg.tolist()))==1 and dg[0]>0 else 'FAILS'}")
for q in map(int,sys.argv[1:] or ["2","4"]): run(q)
