"""Challenger program for QU1 Propositions 1 and 5 (written without reading qu1_check.py).

Predicates, fixed before the first run:
  P0 (control): Frobenius-Schur indicator of the 2-dim irrep of Q8 equals -1.
  For each finite matrix group H (generated from a fixed generator list; H plays the role of H_e,
  rho = inclusion), first test hypothesis (H): rho irreducible (sum |chi|^2 = |H|) and non-trivial.
  Report how many groups qualify. For qualifying groups:
  P1a: chi real on H  <=>  nu != 0.
  P1b: nu != 0 => dim_R W = d^2 and dim_R(W + iW) = 2 d^2 (W cap iW = 0);
       nu  = 0 => dim_R W = 2 d^2 and iI in W.
  P1c: sum_h rho(h) = 0 (sign availability) and the Z-span of rho(H) has rank dim_R W.
  P1d: nu != 0 => an antiunitary J = U K with U rho(h)^conj U^-1 ... commuting with all rho(h) exists
       (U = average of rho(h) M conj(rho(h))^-1 over H for random M, J X = U conj(X)), and every X in W commutes with J.
  P5a: (i)=>(ii) construction, abstract vector model, m=2 records per factor, A=B=C=H, nu != 0:
       q(psi+;T1xT2) == q(psi-;T1xT2) on 300 random product tests from the event lattice,
       and q differs on the entangled test e0e0+e1e1. f_y chosen equal to w_y.
  P5b: (same) with f_0 the vector of a walk whose gain differs from w_{y0} by h with chi(h)=0:
       predicate "the construction still separates psi+ from psi-".
  P5c: (ii)=>(i) asymptotic, abstract: for nu=0 groups with d*d*m <= 8, the real span of
       (a x b)(a x b)^dag over random product lattice vectors has dim (N_A N_B)^2.
  P6: brute-force on actual gain graphs at fixed length k=2, from the G8 definition of D:
      carriers A=B=TRI (Z3, pendant x on a triangle with gain w on one edge) and C=FAN (Z3).
      First test (H) for each carrier (H_e by covering BFS, faithful chi non-trivial on H_e, nu=0).
      Predicate P6: statement (i) holds at k=2 for these complex-type carriers
      (i.e. no pair S,S' of the constructed kind agrees on all product tests but differs on an AB event).
Tolerances: floats only where entries are irrational; we report the measured max residual of
"zero" quantities and the min magnitude of "non-zero" quantities, and use 1e-8 as a separator only
after showing the separation.
Seed 20261222. Result file results.json; the program refuses to overwrite it.
"""
import itertools, json, os, sys
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else "results.json"
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)
rng = np.random.default_rng(20261222)
R = {"predicates": {}, "failed": [], "groups": []}

def key(M):
    return tuple(np.round(M, 6).flatten().view(float).round(6).tolist())

def closure(gens, cap=400):
    d = gens[0].shape[0]
    I = np.eye(d, dtype=complex)
    els = {key(I): I}
    frontier = [I]
    while frontier:
        new = []
        for A in frontier:
            for g in gens:
                B = g @ A
                k = key(B)
                if k not in els:
                    els[k] = B; new.append(B)
                    if len(els) > cap:
                        return None
        frontier = new
    return list(els.values())

w = np.exp(2j*np.pi/3)
X = np.array([[0,1],[1,0]],complex); Y = np.array([[0,-1j],[1j,0]]); Z = np.diag([1,-1]).astype(complex)
qi = np.diag([1j,-1j]); qj = np.array([[0,1],[-1,0]],complex)
Hd = np.array([[1,1],[1,-1]],complex)/np.sqrt(2); Sp = np.diag([1,1j])
def rot(n): t=2*np.pi/n; return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]],complex)
F = np.diag([1,-1]).astype(complex)
gens2 = {"X":X,"Y":Y,"Z":Z,"qi":qi,"qj":qj,"H":Hd,"S":Sp,"r3":rot(3),"r4":rot(4),"r5":rot(5),"r6":rot(6),
         "F":F,"dw":np.diag([w,w*w]),"dwi":np.diag([w,1]),"iI":1j*np.eye(2),"wI":w*np.eye(2),"mI":-np.eye(2),
         "c6":np.diag([np.exp(1j*np.pi/3),np.exp(-1j*np.pi/3)])}
P3 = np.array([[0,0,1],[1,0,0],[0,1,0]],complex); T3 = np.array([[0,1,0],[1,0,0],[0,0,1]],complex)
gens3 = {"P":P3,"T":T3,"D":np.diag([1,-1,-1]).astype(complex),"Dw":np.diag([1,w,w*w]),"mI":-np.eye(3,dtype=complex)}
gens1 = {"w":np.array([[w]]),"i":np.array([[1j]]),"m":np.array([[-1+0j]]),"z5":np.array([[np.exp(2j*np.pi/5)]])}

# P0 control
Q8 = closure([qi,qj])
chiQ = [np.trace(g).real for g in Q8]
fs = np.mean([np.trace(g@g) for g in Q8])
R["control_Q8"] = {"order": len(Q8), "FS": complex(fs).real}
R["predicates"]["P0"] = bool(len(Q8)==8 and abs(fs-(-1))<1e-12)

groups = []
for gd in (gens1, gens2, gens3):
    names = sorted(gd)
    for r in (1,2):
        for combo in itertools.combinations(names, r):
            G = closure([gd[c] for c in combo])
            if G is not None:
                groups.append((combo, G))
# dedupe by element set
seen=set(); uniq=[]
for combo,G in groups:
    s=frozenset(key(g) for g in G)
    if s not in seen: seen.add(s); uniq.append((combo,G))
groups=uniq

def realvec(M): return np.concatenate([M.real.flatten(), M.imag.flatten()])
qual = 0; fails = {"P1a":[], "P1b":[], "P1c":[], "P1d":[]}
maxres = 0.0
for combo,G in groups:
    d = G[0].shape[0]; n=len(G)
    chi = np.array([np.trace(g) for g in G])
    irr = abs(np.sum(abs(chi)**2) - n) < 1e-6
    triv = all(np.allclose(g, np.eye(d)) for g in G)
    nu = np.mean([np.trace(g@g) for g in G]).real
    nur = int(round(nu))
    info = {"gens": combo, "order": n, "d": d, "irreducible": bool(irr), "nontrivial": bool(not triv), "nu": nu}
    if not (irr and not triv):
        R["groups"].append(info); continue
    qual += 1
    chireal = np.max(abs(chi.imag)) < 1e-9
    if chireal != (nur != 0): fails["P1a"].append(combo)
    Wm = np.array([realvec(g) for g in G])
    rW = np.linalg.matrix_rank(Wm, tol=1e-8)
    WiW = np.vstack([Wm, np.array([realvec(1j*g) for g in G])])
    rWiW = np.linalg.matrix_rank(WiW, tol=1e-8)
    info.update(dimW=int(rW), dimWiW=int(rWiW))
    if nur != 0:
        ok = (rW == d*d and rWiW == 2*d*d)
    else:
        coef,res,_,_ = np.linalg.lstsq(Wm.T, realvec(1j*np.eye(d)), rcond=None)
        r_iI = np.linalg.norm(Wm.T@coef - realvec(1j*np.eye(d)))
        maxres = max(maxres, r_iI)
        ok = (rW == 2*d*d and r_iI < 1e-8); info["iI_residual"]=float(r_iI)
    if not ok: fails["P1b"].append(combo)
    s = sum(G); sumzero = np.linalg.norm(s) < 1e-8
    if not sumzero: fails["P1c"].append(combo)
    if nur != 0:
        M = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        U = sum(g @ M @ np.linalg.inv(np.conj(g)) for g in G)/n
        # J X = U conj(X); J commutes with rho(h): U conj(g) = g U
        cm = max(np.linalg.norm(U@np.conj(g) - g@U) for g in G)
        inv = abs(np.linalg.det(U)) > 1e-6
        if not (inv and cm < 1e-8): fails["P1d"].append(combo)
        info["J_comm_res"]=float(cm); info["U_invertible"]=bool(inv); info["UUbar_sign"]=complex(np.trace(U@np.conj(U))).real
    R["groups"].append(info)
R["n_groups"] = len(groups); R["n_qualify_H"] = qual
for p,l in fails.items():
    R["predicates"][p] = (len(l)==0)
    if l: R["failed"].append({p: [list(c) for c in l]})
R["P1_maxres_iI"] = maxres

# ---------- P5 abstract model ----------
def qform(S, T, Rw, m):
    # S: dict (ya,yb,yc)-> matrix (dA dB dC); T: dict (ya,yb)-> matrix (dA dB); Rw: list of C matrices for w_y
    tot = 0.0
    for yc in range(m):
        acc = 0j
        for (ya,yb), Tm in T.items():
            if (ya,yb,yc) in S:
                acc += np.trace(S[(ya,yb,yc)] @ np.kron(Tm, Rw[yc]).conj().T)
        tot += abs(acc)**2
    return tot

def lattice_vec(G, m, amp=2):
    return [sum(int(rng.integers(-amp,amp+1))*g for g in G) for _ in range(m)]

p5a_fail=[]; p5b=[]; sep_min=np.inf; zero_max=0.0
for combo,G in groups:
    d = G[0].shape[0]; chi_=np.array([np.trace(g) for g in G])
    if not (abs(np.sum(abs(chi_)**2)-len(G))<1e-6 and not all(np.allclose(g,np.eye(d)) for g in G)): continue
    nur = int(round(np.mean([np.trace(g@g) for g in G]).real))
    if nur == 0 or d > 2: continue
    gi = rng.integers(len(G), size=4)
    e = [G[gi[0]], G[gi[1]]]           # e0 at record 0, e1 at record 1 (single walks)
    Rw = [G[gi[2]], G[gi[3]]]           # w_y of C
    f = Rw                              # f_y = vector of w_y
    def psi(sign, f):
        S = {}
        k = np.kron
        S[(0,0,0)] = k(k(e[0],e[0]),f[0]); S[(1,1,0)] = sign*k(k(e[1],e[1]),f[0])
        S[(0,1,1)] = k(k(e[0],e[1]),f[1]); S[(1,0,1)] = -sign*k(k(e[1],e[0]),f[1])
        return S
    for variant in ("f=w", "f0 off by chi=0"):
        if variant == "f=w":
            ff = f
        else:
            hz = [h for h in G if abs(np.trace(h))<1e-9]
            if not hz: continue
            ff = [hz[0] @ f[0], f[1]]  # gain differs from w_{y0} by h with chi(h)=0 (left mult)
        Sp, Sm = psi(+1, ff), psi(-1, ff)
        diffs=[]
        for _ in range(300):
            a = lattice_vec(G,2); b = lattice_vec(G,2)
            T = {(ya,yb): np.kron(a[ya],b[yb]) for ya in range(2) for yb in range(2)}
            diffs.append(abs(qform(Sp,T,Rw,2)-qform(Sm,T,Rw,2)))
        Tent = {(0,0): np.kron(e[0],e[0]), (1,1): np.kron(e[1],e[1])}
        qp, qm = qform(Sp,Tent,Rw,2), qform(Sm,Tent,Rw,2)
        rec = {"group": list(combo), "variant": variant, "max_prodtest_diff": float(max(diffs)), "q_ent_plus": qp, "q_ent_minus": qm}
        R.setdefault("P5_runs", []).append(rec)
        if variant == "f=w":
            zero_max=max(zero_max,max(diffs)); sep_min=min(sep_min,abs(qp-qm))
            if not (max(diffs) < 1e-8 and abs(qp-qm) > 1e-6): p5a_fail.append(combo)
        else:
            p5b.append(abs(qp-qm) > 1e-6)
R["predicates"]["P5a"] = len(p5a_fail)==0 and len(R.get("P5_runs",[]))>0
R["P5a_zero_max"]=zero_max; R["P5a_sep_min"]=sep_min
R["predicates"]["P5b"] = all(p5b) if p5b else None
if p5a_fail: R["failed"].append({"P5a":[list(c) for c in p5a_fail]})
if p5b and not all(p5b): R["failed"].append({"P5b":"construction gives psi+ and psi- identical marginals (q=0) when f0 is off w_y0 by a gain with chi=0"})

# P5c: complex groups, small N
p5c=[]
for combo,G in groups:
    d=G[0].shape[0]; chi=np.array([np.trace(g) for g in G])
    if not (abs(np.sum(abs(chi)**2)-len(G))<1e-6 and not all(np.allclose(g,np.eye(d)) for g in G)): continue
    nur=int(round(np.mean([np.trace(g@g) for g in G]).real))
    if nur!=0 or d*d*2>8: continue
    if len(p5c)>=4: break
    NA=d*d*2; NN=NA*NA
    rows=[]
    for _ in range(NN*NN+200):
        a=np.concatenate([v.flatten() for v in lattice_vec(G,2)]); b=np.concatenate([v.flatten() for v in lattice_vec(G,2)])
        v=np.kron(a,b); P=np.outer(v,v.conj())
        rows.append(np.concatenate([P.real[np.triu_indices(NN)], P.imag[np.triu_indices(NN,1)]]))
    r=np.linalg.matrix_rank(np.array(rows), tol=1e-6)
    p5c.append({"group":list(combo),"d":d,"rank":int(r),"target":NN*NN})
R["P5c"]=p5c
R["predicates"]["P5c"]= all(x["rank"]==x["target"] for x in p5c) if p5c else None

# ---------- P6: actual gain graphs at k=2, G8 definition of D ----------
def graph(edges):
    adj={}
    for (u,v,g) in edges:
        adj.setdefault(u,[]).append((v,g%3)); adj.setdefault(v,[]).append((u,(-g)%3))
    return adj
TRI = graph([("x","a",0),("a","b",0),("b","c",1),("c","a",0)])
FAN = graph([("x",f"m{g}",0) for g in range(3)]+[(f"m{g}","y0",g) for g in range(3)]
            +[("x",f"n{g}",0) for g in range(3)]+[(f"n{g}","y1",g) for g in range(3)])
def He(adj, x="x"):
    seen={(x,0,0)}; st=[(x,0,0)]
    while st:
        v,g,p=st.pop()
        for (u,h) in adj[v]:
            s=(u,(g+h)%3,1-p)
            if s not in seen: seen.add(s); st.append(s)
    return sorted({g for (v,g,p) in seen if v==x and p==0})
def walks(adj,k,x="x"):
    W=[((x,),0)]
    for _ in range(k):
        W=[(p+(u,),(g+h)%3) for (p,g) in W for (u,h) in adj[p[-1]]]
    return W
chi = lambda g: w**g
P6={}
for nm,adj in (("TRI",TRI),("FAN",FAN)):
    he=He(adj); nu=np.mean([chi(2*h) for h in he]).real
    P6[nm]={"H_e":he,"nu_on_He":float(round(nu,12)),"H_holds": bool(len(he)>1 and abs(nu)<1e-12 and len(adj)>=3),
            "walks_k2":[(p[-1],g) for p,g in walks(adj,2)]}
k=2
WA=walks(TRI,k); WC=walks(FAN,k)
endsA=sorted({p[-1] for p,_ in WA})
def D(S1,S2):
    # events of product: lists of (walk tuples, gain tuple); rule chi x chi x chi
    tot=0j
    for (ends1,g1) in S1:
        for (ends2,g2) in S2:
            if ends1==ends2:
                tot+=np.prod([chi(a-b) for a,b in zip(g1,g2)])
    return tot
# pick A walks: e0 ends at x, e1 ends at b (both gain 0 at k=2)
eA0=[(p,g) for p,g in WA if p[-1]=="x"][0]; eA1=[(p,g) for p,g in WA if p[-1]=="b"][0]
cw = {y:{g:[(p,gg) for p,gg in WC if p[-1]==y and gg==g][0] for g in range(3)} for y in ("y0","y1")}
def pw(a,b,c): return ((a[0][-1],b[0][-1],c[0][-1]),(a[1],b[1],c[1]))
def pwalk_id(a,b,c): return (a[0],b[0],c[0])
def term(a,b,y,neg):
    # + : the C walk of gain 0 to y ; - : two C walks of gains 1,2 to y (w + w^2 = -1)
    return [ (a,b,cw[y][0]) ] if not neg else [ (a,b,cw[y][1]), (a,b,cw[y][2]) ]
def psi_ev(sign):
    T=[]
    T+=term(eA0,eA0,"y0",False); T+=term(eA1,eA1,"y0",sign<0)
    T+=term(eA0,eA1,"y1",False); T+=term(eA1,eA0,"y1",sign>0)
    ids=[pwalk_id(*t) for t in T]; assert len(set(ids))==len(ids)
    return [pw(*t) for t in T]
Sp,Sm=psi_ev(+1),psi_ev(-1)
wy={"y0":cw["y0"][0],"y1":cw["y1"][0]}
VC=sorted({p[-1] for p,_ in WC})
def q(S,T):
    return sum(abs(D(S,[((a[0][-1],b[0][-1],wy_[0][-1]),(a[1],b[1],wy_[1])) for (a,b) in T]))**2
               for wy_ in [ [(p,g) for p,g in WC if p[-1]==y and g==0][0] for y in VC ])
def subsets(L):
    for r in range(len(L)+1):
        for c in itertools.combinations(L,r): yield list(c)
prod_diffs=[]
for T1 in subsets(WA):
    for T2 in subsets(WA):
        T=[(a,b) for a in T1 for b in T2]
        prod_diffs.append(abs(q(Sp,T)-q(Sm,T)))
Tent=[(eA0,eA0),(eA1,eA1)]
P6["n_product_tests"]=len(prod_diffs); P6["max_prod_diff"]=float(max(prod_diffs))
P6["q_ent_plus"]=q(Sp,Tent); P6["q_ent_minus"]=q(Sm,Tent)
P6["A_event_vectors_real_at_k2"]= bool(all(g==0 for _,g in WA))
counter = P6["max_prod_diff"]<1e-9 and abs(P6["q_ent_plus"]-P6["q_ent_minus"])>1e-6
P6["counterexample_found"]=bool(counter)
R["P6"]=P6
R["predicates"]["P6"]= not counter
if counter: R["failed"].append({"P6":"(ii)=>(i) fails at fixed k=2 for complex-type carriers TRI,TRI,FAN"})

with open(OUT,"x") as fh: json.dump(R, fh, indent=1, default=lambda o: str(o))
print(json.dumps({"predicates":R["predicates"],"n_groups":R["n_groups"],"n_qualify":qual,"control":R["control_Q8"],
                  "P5a_zero_max":zero_max,"P5a_sep_min":sep_min,"P5c":p5c,
                  "P6":{k:v for k,v in P6.items() if k not in ("TRI","FAN")},"P6_TRI":P6["TRI"]["H_e"],"P6_FAN":P6["FAN"]["H_e"],
                  "failed":R["failed"]}, default=str, indent=1))
