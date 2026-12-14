"""Challenger E for Z5-05. Command: python3 chalE.py   (no arguments). Result: chalE_result.txt (refuses overwrite).
Class tested per carrier: n x n matrix U, entries 0 or character values (signs; cube roots for one family),
every column exactly d>=2 nonzeros, U*U = dI (exact integer / 1e-9 for cube roots: entries are unit roots, Gram
entries are sums of <=3 unit roots, nonzero ones have modulus >= 1). A = support. Convention A[y,x]=1 iff x->y.
Predicates fixed before first run (expected verdict in brackets):
P0 control: [[1,1],[1,1]]/2 column-stochastic and singular.                                   [TRUE]
P1 E1: every qualifying carrier has columns x!=x' with TV(Ae_x/d,Ae_x'/d) <= 1-1/d.           [TRUE]
P2 E3a: n=4,d=2 sign carriers: exactly 960 of 331776 qualify; all have A singular,
        every ROW of U has exactly two entries, A has two equal columns.                      [TRUE]
P3 E3b: skew W(4,3) qualifies, support J-I, det!=0, derived digraph strongly connected.       [TRUE]
P4 FAIR-1: under the square on signed Hadamard, TV of POSITION distributions |v_y|^2 is
        preserved by a tick for all pairs on a grid of states.            [expected FALSE; kept]
P5 FAIR-2: under the count with the full-history record as state (uniform distribution on the
        history set of S), TV is exactly preserved by a tick, all pairs of nonempty events,
        Hadamard lengths 1,2 and W(4,3) length 1,2 from vertex 0.                             [TRUE]
P6 FAIR-3: count lifted to the derived digraph (state = distribution on (vertex,gain)) still
        has a pair of point states whose TV drops below 1 (Hadamard, W43).                    [TRUE]
P7 SUFF-1: every nonempty event has v_S != 0 (ray defined), Hadamard length 2.  [expected FALSE; kept]
P8 SUFF-2: events with equal ray of v have equal count state p (Hadamard len 2).[expected FALSE; kept]
P9 n=4,d=3 sign carriers: report number qualifying and number with A nonsingular (no verdict fixed
        beyond: at least one nonsingular, [TRUE]).
P10 n=3,d=3 cube-root carriers: report qualifying; P1 on them.
"""
import itertools, os, sys, numpy as np
from fractions import Fraction as Fr
out=[]
def rec(name,val,note=""):
    out.append(f"{name}: {val} {note}"); print(out[-1])
def tvcols(A,d):
    n=A.shape[0]; best=None
    for x in range(n):
        for y in range(x+1,n):
            tv=Fr(int(np.abs(A[:,x]-A[:,y]).sum()),2*d)
            if best is None or tv<best: best=tv
    return best
def enum_signs(n,d):
    sup=list(itertools.combinations(range(n),d)); sg=list(itertools.product([1,-1],repeat=d))
    cols=[]
    for s in sup:
        for g in sg:
            c=np.zeros(n,dtype=int); c[list(s)]=g; cols.append(c)
    cols=np.array(cols); G=cols@cols.T
    total=len(cols)**n
    def recur(chosen):
        if len(chosen)==n: yield cols[chosen].T; return
        for i in range(len(cols)):
            if all(G[i,j]==0 for j in chosen): yield from recur(chosen+[i])
    return total, recur([])
# P0
M=np.array([[1,1],[1,1]])/2
rec("P0",bool(np.allclose(M.sum(0),1) and abs(np.linalg.det(M))<1e-12),"column-stochastic yes, invertible no")
# P1,P2,P9
p1=True
for (n,d) in [(2,2),(3,2),(4,2),(4,3),(5,2),(6,2)]:
    total,it=enum_signs(n,d); q=0; sing=0; rows2=0; eqcol=0; nons=0; fail=0
    for U in it:
        q+=1; A=(U!=0).astype(int)
        assert (U.T@U==d*np.eye(n,dtype=int)).all()
        if tvcols(A,d)>Fr(d-1,d): fail+=1
        if round(abs(np.linalg.det(A)))==0: sing+=1
        else: nons+=1
        if (A.sum(1)==d).all(): rows2+=1
        if any((A[:,x]==A[:,y]).all() for x in range(n) for y in range(x+1,n)): eqcol+=1
    if fail: p1=False
    rec(f"class n={n} d={d} signs",f"qualify {q} of {total}; E1 fails {fail}; A singular {sing}; nonsingular {nons}; all rows d entries {rows2}; two equal columns {eqcol}")
    if (n,d)==(4,2): rec("P2",q==960 and total==331776 and sing==q and rows2==q and eqcol==q)
    if (n,d)==(4,3): rec("P9",nons>0)
rec("P1 (signs)",p1)
# P10 cube roots n=3 d=3
w=np.exp(2j*np.pi/3); q=0; fail=0
for e in itertools.product(range(3),repeat=9):
    U=(w**np.array(e)).reshape(3,3)
    if np.abs(U.conj().T@U-3*np.eye(3)).max()<1e-9:
        q+=1
        if tvcols(np.ones((3,3),dtype=int),3)>Fr(2,3): fail+=1
rec("P10 n=3 d=3 cube roots",f"qualify {q} of 19683; E1 fails {fail}")
# P3
W=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
def derived_sc(U):
    n=U.shape[0]; V=[(x,g) for x in range(n) for g in (1,-1)]
    succ={(x,g):[(y,g*U[y,x]) for y in range(n) if U[y,x]!=0] for (x,g) in V}
    def reach(s,adj):
        seen={s}; st=[s]
        while st:
            u=st.pop()
            for v in adj[u]:
                if v not in seen: seen.add(v); st.append(v)
        return seen
    pred={v:[] for v in V}
    for u in V:
        for v in succ[u]: pred[v].append(u)
    return len(reach(V[0],succ))==len(V)==len(reach(V[0],pred)), succ, V
A=(W!=0).astype(int)
rec("P3",bool((W.T@W==3*np.eye(4,dtype=int)).all() and (A==1-np.eye(4,dtype=int)).all() and round(np.linalg.det(A))!=0 and derived_sc(W)[0]),f"det(J-I)={round(np.linalg.det(A))}")
H=np.array([[1,1],[1,-1]])
rec("Hadamard derived strongly connected",derived_sc(H)[0])
# P4
def pos(v): p=np.abs(v)**2; return p/p.sum()
def tv(p,q): return 0.5*np.abs(p-q).sum()
grid=[np.array([np.cos(a),np.sin(a)*np.exp(1j*b)]) for a in np.linspace(0,np.pi/2,7) for b in np.linspace(0,2*np.pi,8,endpoint=False)]
shr=gro=same=0; ws=wg=None
for v in grid:
    for u in grid:
        a=tv(pos(v),pos(u)); b=tv(pos(H@v),pos(H@u))
        if b<a-1e-9:
            shr+=1
            if ws is None or a-b>ws[0]: ws=(a-b,v,u,a,b)
        elif b>a+1e-9:
            gro+=1
            if wg is None or b-a>wg[0]: wg=(b-a,v,u,a,b)
        else: same+=1
rec("P4",shr==0 and gro==0,f"FAILED as expected: pairs shrink {shr}, grow {gro}, same {same}")
rec("P4 witness shrink",f"v={np.round(ws[1],3).tolist()} w={np.round(ws[2],3).tolist()} posTV {ws[3]:.3f} -> {ws[4]:.3f}; |<v,w>| before {abs(np.vdot(ws[1],ws[2])):.3f} after {abs(np.vdot(H@ws[1],H@ws[2]))/2:.3f}")
rec("P4 witness grow",f"v={np.round(wg[1],3).tolist()} w={np.round(wg[2],3).tolist()} posTV {wg[3]:.3f} -> {wg[4]:.3f}")
e0,e1=np.array([1,0]),np.array([0,1])
rec("P4 same pair, count",f"e0,e1 on Hadamard support: count TV 1 -> {tv(np.ones(2)/2,np.ones(2)/2)}; square position-TV 1 -> {tv(pos(H@e0),pos(H@e1))}; square |<v,w>| 0 -> {abs(np.vdot(H@e0,H@e1))/2}")
# histories
def walks(U,x0,t):
    ws=[((x0,),1)]
    for _ in range(t): ws=[(h+(y,),g*U[y,h[-1]]) for (h,g) in ws for y in range(U.shape[0]) if U[y,h[-1]]!=0]
    return ws
def events(ws):
    for r in range(1,len(ws)+1):
        for c in itertools.combinations(range(len(ws)),r): yield c
def histTV(S,T):
    S,T=set(S),set(T); keys=S|T
    return sum(abs(Fr(int(k in S),len(S))-Fr(int(k in T),len(T))) for k in keys)/2
p5=True; npairs=0
for name,U,ts in [("H",H,(1,2)),("W43",W,(1,2))]:
    n=U.shape[0]
    for t in ts:
        ws=walks(U,0,t); hs=[h for h,_ in ws]; evs=list(events(ws))
        if len(evs)>600: 
            rng=np.random.default_rng(1); evs=[evs[i] for i in rng.choice(len(evs),600,replace=False)]
        cont=lambda S:[h+(y,) for h in S for y in range(n) if U[y,h[-1]]!=0]
        for a in evs:
            for b in evs:
                S=[hs[i] for i in a]; T=[hs[i] for i in b]; npairs+=1
                if histTV(S,T)!=histTV(cont(S),cont(T)): p5=False
rec("P5",p5,f"pairs checked {npairs} (W43 length 2: 600 events sampled, seed 1, of 511)")
# P6
p6=True
for name,U in [("H",H),("W43",W)]:
    ok,succ,V=derived_sc(U); d=len(succ[V[0]])
    m=min(1-Fr(len(set(succ[a])&set(succ[b])),d) for a in V for b in V if a!=b)
    rec(f"P6 {name}",m<1,f"min TV of point states after tick on derived digraph = {m}")
    p6&=m<1
rec("P6",p6)
# P7,P8
ws=walks(H,0,2); null=[]; byray={}
for c in events(ws):
    v=np.zeros(2,dtype=int); nvec=np.zeros(2,dtype=int)
    for i in c: v[ws[i][0][-1]]+=ws[i][1]; nvec[ws[i][0][-1]]+=1
    if not v.any(): null.append([ws[i] for i in c]); continue
    k=v//np.gcd.reduce(v); k=tuple(k*(1 if k[np.nonzero(k)[0][0]]>0 else -1))
    byray.setdefault(k,set()).add(tuple(Fr(int(x),int(nvec.sum())) for x in nvec))
rec("P7",len(null)==0,f"FAILED as expected: {len(null)} of 15 nonempty events have v_S=0, e.g. {null[0]}")
bad={k:sorted(map(lambda t:tuple(map(str,t)),v)) for k,v in byray.items() if len(v)>1}
rec("P8",len(bad)==0,f"FAILED as expected: rays with several count states: {bad}")
if os.path.exists("chalE_result.txt"): sys.exit("refuse overwrite")
open("chalE_result.txt","w").write("\n".join(out)+"\n")
