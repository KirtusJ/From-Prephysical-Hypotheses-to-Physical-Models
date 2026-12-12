"""chal06.py -- challenger program for Z5-06 R1-R4.  Usage: python3 chal06.py <seed> <outfile>
Conventions: A[y][x] = chi(g(y,x)) on arc x->y; carrier = n x n 0/1 support with exactly d ones in every row
AND every column (sum of d disjoint permutations; loops allowed), gains in finite abelian G.
U(D) = {chi : A_chi^* A_chi = d I}.  Zero test: |z| < 1e-9; the smallest nonzero modulus met is recorded
(measured separation) so the tolerance is justified by the run, not assumed.
PREDICATES (fixed before first run):
P0 control: 3x3, g=x*y in Z_3: report set of k with A_k^*A_k=3I.
P1a R1 iff: for every carrier, subgroup H, character psi: explicit step S on C^(V x G/H) has S^*S=dI
    <=> psi*Hperp subset U.  (both directions counted separately; qualifying = triples tested, and how many isometric)
P1b R1 weights: psi, psi' with equal restriction to H => equal event weights, weight = ||P_T S ... P_1 S e_(x0,c0)||^2,
    lengths 1..6, three notions: (i) P = position sets (register summed), (ii) P = arbitrary subsets of V x G/H
    (conditioning on register), (iii) as (i) but initial state a random complex superposition over the register.
    Tested on all pairs, flagged whether norm-preserving.
P1c negative control: psi,psi' with DIFFERENT restriction to H: count how often weights (i) differ.
P2 R2: H={0}: no psi gives isometry, d>=2.
P3a R3: d=2: U empty or U = one coset of Lperp, L=<column differences delta>.
P3b R3: d=2, U nonempty: (exists psi with explicit S isometry on V x G/H) <=> H contains L.
P3c wording: d=2, U empty: count subgroups H with H>=L (statement read without 'if non-empty' would call them readable).
P4a R4: U nonempty and some column pair shares exactly 3 rows => U not a coset.
P4b converse at d=3: U nonempty and no pair shares exactly 3 rows => U is a coset.
P4c U = U^-1 always.   P4d: three-term pair and chi in U => chi^3 not in U.
P5 d=4 (n=4 full support): is U always a coset when nonempty? (expected to FAIL; witness kept)
P6 conjugate pair: chi, conj(chi) give equal weights for (i) position events from basis start, (ii) register-conditioning
    events, (iii) complex superposed initial state over positions (no register).
"""
import sys, json, itertools, math, random, hashlib
import numpy as np
seed=int(sys.argv[1]); out=sys.argv[2]
rng=random.Random(seed); nrng=np.random.default_rng(seed)
TOL=1e-9; minnz=[10.0]
class Grp:
    def __init__(s,mods):
        s.mods=tuple(mods); s.el=list(itertools.product(*[range(m) for m in mods])); s.ix={e:i for i,e in enumerate(s.el)}
        s.N=len(s.el); M=1
        for m in mods: M=M*m//math.gcd(M,m)
        s.M=M
        s.add=np.array([[s.ix[tuple((a+b)%m for a,b,m in zip(e,f,mods))] for f in s.el] for e in s.el])
        s.neg=np.array([s.ix[tuple((-a)%m for a,m in zip(e,mods))] for e in s.el])
        s.T=np.array([[sum(k*g*(M//m) for k,g,m in zip(ke,ge,mods))%M for ge in s.el] for ke in s.el])
        s.R=np.exp(2j*np.pi*s.T/M)   # R[k,g]
        s.name='x'.join('Z%d'%m for m in mods)
    def gen(s,gs):
        S={0}; fr=[0]
        while fr:
            a=fr.pop()
            for g in gs:
                b=int(s.add[a,g])
                if b not in S: S.add(b); fr.append(b)
        return frozenset(S)
    def subgroups(s):
        r=set()
        for a in range(s.N):
            for b in range(a,s.N): r.add(s.gen([a,b]))
        return sorted(r,key=lambda x:(len(x),sorted(x)))
    def perp(s,H): return frozenset(k for k in range(s.N) if all(s.T[k,h]==0 for h in H))
    def is_coset(s,U):
        U=sorted(U); u0=U[0]; L={int(s.add[u,s.neg[u0]]) for u in U}
        return all(int(s.add[a,b]) in L for a in L for b in L)
def rand_support(n,d):
    while True:
        m=np.zeros((n,n),int)
        for _ in range(d):
            p=list(range(n)); rng.shuffle(p)
            for x in range(n): m[p[x],x]+=1
        if m.max()==1: return m
def Uset(G,mask,g):
    A=G.R[:,g]*mask      # (chars,n,n)
    P=np.einsum('kyx,kyz->kxz',A.conj(),A); d=int(mask[:,0].sum())
    off=np.abs(P-d*np.eye(mask.shape[0]))
    nz=off[off>TOL]
    if nz.size: minnz[0]=min(minnz[0],float(nz.min()))
    return frozenset(int(k) for k in np.nonzero((off<TOL).all(axis=(1,2)))[0])
def share(mask):
    S=mask.T@mask; n=len(S); return sorted({int(S[i,j]) for i in range(n) for j in range(n) if i!=j})
def step(G,mask,g,H,psi):
    cls={}; reps=[]
    for a in range(G.N):
        c=min(int(G.add[a,h]) for h in H)
        if c not in reps: reps.append(c)
        cls[a]=reps.index(c)
    m=len(reps); n=len(mask); S=np.zeros((n*m,n*m),complex)
    for y in range(n):
        for x in range(n):
            if mask[y,x]:
                for c in range(m):
                    c2=cls[int(G.add[reps[c],g[y,x]])]; S[y*m+c2,x*m+c]=G.R[psi,g[y,x]]
    return S,m
def isom(S,d):
    off=np.abs(S.conj().T@S-d*np.eye(len(S))); nz=off[off>TOL]
    if nz.size: minnz[0]=min(minnz[0],float(nz.min()))
    return bool((off<TOL).all())
def weight(S,projs,v0):
    v=v0.copy()
    for p in projs: v=p*(S@v)
    return float(np.vdot(v,v).real)
res={'seed':seed,'argv':sys.argv,'fails':{}}
def fail(key,w):
    res['fails'].setdefault(key,[])
    if len(res['fails'][key])<5: res['fails'][key].append(w)
def cnt(key,k=1): res[key]=res.get(key,0)+k
# P0
G3=Grp([3]); g=np.array([[G3.ix[((x*y)%3,)] for x in range(3)] for y in range(3)]); res['P0_control']=sorted(Uset(G3,np.ones((3,3),int),g))
groups=[Grp(m) for m in ([2],[4],[6],[8],[2,2],[2,4],[3,3],[3],[12],[2,6])]
# P1,P2,P6 : explicit steps
def P1(G,mask,g,tag):
    n=len(mask); d=int(mask[:,0].sum()); U=Uset(G,mask,g)
    for H in G.subgroups():
        Hp=G.perp(H)
        steps={}
        for psi in range(G.N):
            S,m=step(G,mask,g,H,psi); steps[psi]=S; iso=isom(S,d)
            pred=all(int(G.add[psi,c]) in U for c in Hp)
            cnt('P1a_tested'); cnt('P1a_isometric',iso)
            if iso and not pred: fail('P1a_onlyif',[tag,G.name,mask.tolist(),g.tolist(),sorted(H),psi])
            if pred and not iso: fail('P1a_if',[tag,G.name,mask.tolist(),g.tolist(),sorted(H),psi])
            if len(H)==1 and d>=2:
                cnt('P2_tested')
                if iso: fail('P2',[tag,G.name,mask.tolist(),g.tolist(),psi])
        # weights
        psis=list(range(G.N)); rng.shuffle(psis)
        for psi in psis[:3]:
            for lam in list(range(G.N)):
                p2=int(G.add[psi,lam])
                if p2==psi: continue
                same=lam in Hp
                if not same and rng.random()>0.15: continue
                T=rng.randint(1,6); dim=n*m
                posP=[np.repeat(np.array([rng.random()<0.6 for _ in range(n)],float),m) for _ in range(T)]
                regP=[np.array([rng.random()<0.6 for _ in range(dim)],float) for _ in range(T)]
                e=np.zeros(dim,complex); e[rng.randrange(dim)]=1
                sup=(nrng.normal(size=dim)+1j*nrng.normal(size=dim)); sup/=np.linalg.norm(sup)
                S1,S2=steps[psi],steps[p2]; np_=isom(S1,d)
                w=[(weight(S1,P,v),weight(S2,P,v)) for P,v in ((posP,e),(regP,e),(posP,sup))]
                if same:
                    cnt('P1b_pairs'); cnt('P1b_pairs_normpreserving',np_)
                    for nm,(a,b) in zip(('i_position','ii_register_conditioned','iii_superposed_start'),w):
                        if abs(a-b)>1e-9:
                            cnt('P1b_'+nm+'_differs'); cnt('P1b_'+nm+'_differs_normpreserving',np_)
                            fail('P1b_'+nm,[tag,G.name,mask.tolist(),g.tolist(),sorted(H),psi,p2,T,a,b,np_])
                else:
                    cnt('P1c_pairs'); cnt('P1c_position_weights_differ',abs(w[0][0]-w[0][1])>1e-9)
        # P6 conjugate
        for psi in psis[:2]:
            pc=int(G.neg[psi]); T=rng.randint(1,6); dim=n*m
            posP=[np.repeat(np.array([rng.random()<0.6 for _ in range(n)],float),m) for _ in range(T)]
            regP=[np.array([rng.random()<0.6 for _ in range(dim)],float) for _ in range(T)]
            e=np.zeros(dim,complex); e[rng.randrange(dim)]=1
            sup=(nrng.normal(size=dim)+1j*nrng.normal(size=dim)); sup/=np.linalg.norm(sup)
            cnt('P6_tested'); cnt('P6_tested_psi_in_U_and_nonreal',(psi in U) and pc!=psi)
            for nm,(P,v) in zip(('i_position','ii_register_conditioned','iii_superposed_start'),((posP,e),(regP,e),(posP,sup))):
                a,b=weight(steps[psi],P,v),weight(steps[pc],P,v)
                if abs(a-b)>1e-9: cnt('P6_'+nm+'_differs'); fail('P6_'+nm,[tag,G.name,mask.tolist(),g.tolist(),sorted(H),psi,T,a,b])
for G in groups:
    for (n,d,N) in ((2,2,12),(3,2,12),(4,2,8),(3,3,10),(4,3,6)):
        if G.N*n>40: N=max(2,N//3)
        for _ in range(N):
            mask=rand_support(n,d); g=nrng.integers(0,G.N,size=(n,n)); P1(G,mask,g,'rand')
# structured qualifiers for P1: signed 2x2 and Fourier 3x3 inside bigger groups
for G in groups:
    half=[a for a in range(G.N) if a!=0 and int(G.add[a,a])==0]
    if half:
        for h in half: P1(G,np.ones((2,2),int),np.array([[0,0],[rng.randrange(G.N),0]])*0+np.array([[0,0],[0,h]]),'signed2')
        for _ in range(6):
            a=rng.randrange(G.N); b=rng.randrange(G.N); h=rng.choice(half)
            P1(G,np.ones((2,2),int),np.array([[a,b],[rng.randrange(G.N),0]]) ,'rand2')
    thr=[a for a in range(G.N) if a!=0 and int(G.add[a,G.add[a,a]])==0]
    for t in thr[:2]:
        t2=int(G.add[t,t]); P1(G,np.ones((3,3),int),np.array([[0,0,0],[0,t,t2],[0,t2,t]]),'fourier3')
# P3
for G in groups:
    subs=G.subgroups()
    for n in (2,3,4,5):
        for it in range(4000 if n<5 else 1500):
            mask=rand_support(n,2); g=nrng.integers(0,G.N,size=(n,n)); U=Uset(G,mask,g)
            cnt('P3_carriers'); cnt('P3_loops',int(np.trace(mask)>0))
            deltas=[]; one=False
            for x in range(n):
                for z in range(x+1,n):
                    ys=[y for y in range(n) if mask[y,x] and mask[y,z]]
                    if len(ys)==1: one=True
                    if len(ys)==2:
                        a=int(G.add[g[ys[0],x],G.neg[g[ys[0],z]]]); b=int(G.add[g[ys[1],x],G.neg[g[ys[1],z]]])
                        deltas.append(int(G.add[a,G.neg[b]]))
            L=G.gen(deltas); Lp=G.perp(L)
            if not U:
                cnt('P3_U_empty'); cnt('P3c_emptyU_subgroups_containing_L',sum(1 for H in subs if L<=H)); continue
            cnt('P3_qualify'); cnt('P3_qualify_n%d'%n); cnt('P3_qualify_'+G.name); cnt('P3_qualify_loops',int(np.trace(mask)>0))
            u0=min(U)
            if U!=frozenset(int(G.add[u0,c]) for c in Lp): fail('P3a',[G.name,mask.tolist(),g.tolist(),sorted(U)])
            if res.get('P3b_carriers_'+G.name+str(n),0)<25:
                cnt('P3b_carriers_'+G.name+str(n)); cnt('P3b_carriers')
                for H in subs:
                    rd=any(isom(step(G,mask,g,H,psi)[0],2) for psi in range(G.N)); cnt('P3b_tested')
                    if rd!=(L<=H): fail('P3b',[G.name,mask.tolist(),g.tolist(),sorted(H),sorted(L),rd])
# P4
g4=[Grp(m) for m in ([3],[6],[9],[12],[3,3],[3,6],[2,4],[4],[2,6],[2,2])]
def P4(G,mask,g,tag):
    U=Uset(G,mask,g); cnt('P4_carriers'); sh=share(mask)
    if U!=frozenset(int(G.neg[u]) for u in U): fail('P4c',[tag,G.name,mask.tolist(),g.tolist(),sorted(U)])
    if not U: return
    key='P4_qualify_share'+''.join(map(str,sh)); cnt(key); cnt(key+'_'+tag); cos=G.is_coset(U)
    if 3 in sh:
        cnt('P4a_qualify')
        if cos: fail('P4a',[tag,G.name,mask.tolist(),g.tolist(),sorted(U)])
        for u in U:
            if int(G.add[u,G.add[u,u]]) in U: fail('P4d',[tag,G.name,mask.tolist(),g.tolist(),sorted(U),u])
    else:
        cnt('P4b_qualify')
        if not cos: fail('P4b',[tag,G.name,mask.tolist(),g.tolist(),sorted(U)])
    return U
q3={}; q4={}
for G in g4:
    q3[G.name]=[]; q4[G.name]=[]
    for n,N in ((3,6000),(4,6000),(5,1500),(6,3000),(7,1500)):
        for _ in range(N):
            mask=rand_support(n,3); g=nrng.integers(0,G.N,size=(n,n))
            if rng.random()<0.5:   # bias: gains in a random cyclic subgroup, to raise the qualifying rate
                H=sorted(G.gen([rng.randrange(G.N)])); g=np.array(H)[nrng.integers(0,len(H),size=(n,n))]
            U=P4(G,mask,g,'rand%d'%n)
            if U and n==3 and len(q3[G.name])<40: q3[G.name].append((mask,g))
            if U and n==4 and len(q4[G.name])<40: q4[G.name].append((mask,g))
    # structured: direct sums and bipartite doubles, with random relabelling; mixes two-term and three-term conditions
    for (m3,ga) in q3[G.name]:
        for (m4,gb) in q4[G.name][:10]:
            n=7; mask=np.zeros((7,7),int); g=np.zeros((7,7),int); mask[:3,:3]=m3; g[:3,:3]=ga; mask[3:,3:]=m4; g[3:,3:]=gb
            p=nrng.permutation(7); q=nrng.permutation(7); P4(G,mask[p][:,q],g[p][:,q],'sum3+4')
        for (m3b,gb) in q3[G.name][:10]:
            mask=np.zeros((6,6),int); g=np.zeros((6,6),int); mask[:3,3:]=m3; g[:3,3:]=ga; mask[3:,:3]=m3b; g[3:,:3]=gb
            p=nrng.permutation(6); P4(G,mask[p][:,p],g[p][:,p],'bip3,3')
# P5 d=4
for G in [Grp(m) for m in ([2],[4],[2,2],[8],[2,4],[6],[12],[3],[5])]:
    for _ in range(20000):
        g=nrng.integers(0,G.N,size=(4,4)); g[0,:]=0; g[:,0]=0
        if rng.random()<0.5:
            H=sorted(G.gen([rng.randrange(G.N)])); g=np.array(H)[nrng.integers(0,len(H),size=(4,4))]; g[0,:]=0; g[:,0]=0
        U=Uset(G,np.ones((4,4),int),g); cnt('P5_carriers')
        if U:
            cnt('P5_qualify'); cnt('P5_qualify_'+G.name)
            if not G.is_coset(U): cnt('P5_noncoset'); cnt('P5_noncoset_'+G.name); fail('P5_coset_at_d4',[G.name,g.tolist(),sorted(U),[G.el[u] for u in sorted(U)]])
res['min_nonzero_modulus_met']=minnz[0]; res['tolerance']=TOL
with open(out,'x') as f: json.dump(res,f,indent=1,sort_keys=True)
print(json.dumps({k:v for k,v in res.items() if k!='fails'},indent=1,sort_keys=True)); print('FAILED PREDICATES:',sorted(res['fails']))
