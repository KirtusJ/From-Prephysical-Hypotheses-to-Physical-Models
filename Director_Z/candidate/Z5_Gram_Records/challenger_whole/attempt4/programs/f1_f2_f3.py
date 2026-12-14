"""Challenger attempt4: F1, F2, F3 of Z5 "Gram Records" (FORM.md lines 21-23), exact arithmetic in Z[zeta12].

Setting. Walker of N vertices with class step A (D1, gains in mu_12), sharp start v, k ticks: psi = A^k e_v (unnormalised),
sigma = psi psi*.  Instrument at tick k: register R, sharp r0, vectors c_x = C_x|r0> all of one degree d_C; the walker's
reduced state becomes sigma'_xy = sigma_xy <c_y,c_x>/d_C.  We use Delta = d_C*sigma' - d_C*sigma (exact, scaled).
Then the walker evolves by A alone: f(s) = (A^s Delta A*^s)[v,v]  (scaled difference of the launch-vertex read at s ticks
after the intervention).  A second run uses a mixed sigma (an earlier instrument with vectors b_x) for F1 only.

PREDICATES (fixed before the first run; each can fail):
 HYP      instance qualifies for F2/F3 iff Delta != 0 (walker state changed).  Counted.
 F1       Delta != 0  <=>  exists x != y with sigma_xy != 0 and c_x != c_y.   (both directions counted separately: F1a =>, F1b <=)
 F1mix    same with sigma replaced by the mixed state after an earlier instrument b (coherence block read on the mixed state).
 F2       (N even, qualifying) exists a degree-2 class step B on the walker, built from 2x2 blocks [[1,u],[1,-u]] on a pairing,
          u in mu_M0 with M0 = least even M containing every gain of A and of the c_x, with diag(B Delta B*) != 0.
 F2_M2    same with u in {1,-1} only (informational: is the carrier's own M needed?).  May fail.
 F3_s0    (qualifying) exists s in {s0,...,s0+N(N-1)} with f(s) != 0, for s0 = 0, 1, 2 (the text does not fix where the
          window of N(N-1)+1 consecutive ticks starts; varied).
 F3_short (informational, may fail) same with a window of N(N-1) ticks starting at s0 = 1.
 F3_past  one step past: window s in {1,...,N(N-1)+2} (must hold if F3_1 holds; printed for completeness).
 CTRL     forced-failure control: "seen at s = 0 alone" must be False on every instance (the instrument keeps the diagonal).
 F3_all   (informational) some vertex w (not only v) has (A^s Delta A*^s)[w,w] != 0 for an s in {1..N(N-1)+1}.
Carriers: N=2 exhaustive over entries in {0} u mu_4 (625 matrices, filtered by D1) plus mu_12 samples; N=3: F3-type (degree 3,
cube roots) with seeded diagonal/permutation dressings and all phase-permutations sampled; N=4: seeded dressings of H(+)H, HxH, F4.
Seed 20261214.  Usage: python3 f1_f2_f3.py <result-file>
"""
import sys, random, itertools
from ring12 import *
random.seed(20261214)
out=open(sys.argv[1],'x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
R=ROOT
def diagm(ph): return [[R[ph[i]] if i==j else Z for j in range(len(ph))] for i in range(len(ph))]
def perm(p): return [[ONE if p[j]==i else Z for j in range(len(p))] for i in range(len(p))]
H2=[[ONE,ONE],[ONE,R[6]]]
def kron(A,B):
    return [[mul(A[i][j],B[k][l]) for j in range(len(A)) for l in range(len(B))] for i in range(len(A)) for k in range(len(B))]
def dsum(A,B):
    n=len(A);m=len(B)
    return [[A[i][j] if i<n and j<n else (B[i-n][j-n] if i>=n and j>=n else Z) for j in range(n+m)] for i in range(n+m)]
F3m=[[R[(4*i*j)%12] for j in range(3)] for i in range(3)]
F4m=[[R[(3*i*j)%12] for j in range(4)] for i in range(4)]
carriers=[]
# N=2 exhaustive mu_4
ent=[Z,R[0],R[3],R[6],R[9]]
n2=0
for t in itertools.product(ent,repeat=4):
    A=[[t[0],t[1]],[t[2],t[3]]]
    if is_class(A): carriers.append(('N2mu4',A)); n2+=1
for _ in range(40):
    A=mmul(diagm([random.randrange(12) for _ in range(2)]),mmul(H2,diagm([random.randrange(12) for _ in range(2)])))
    assert is_class(A)==2; carriers.append(('N2mu12',A))
for _ in range(25):
    p=list(range(3)); random.shuffle(p); q=list(range(3)); random.shuffle(q)
    A=mmul(mmul(diagm([random.choice([0,4,8,2,6]) for _ in range(3)]),perm(p)),mmul(F3m,mmul(perm(q),diagm([random.choice([0,4,8,6]) for _ in range(3)]))))
    assert is_class(A)==3; carriers.append(('N3F3',A))
for base,name in ((dsum(H2,H2),'N4H+H'),(kron(H2,H2),'N4HxH'),(F4m,'N4F4')):
    for _ in range(8):
        p=list(range(4)); random.shuffle(p); q=list(range(4)); random.shuffle(q)
        A=mmul(mmul(diagm([random.choice([0,3,6,9,2,4]) for _ in range(4)]),perm(p)),mmul(base,mmul(perm(q),diagm([random.choice([0,3,6,9,1]) for _ in range(4)]))))
        assert is_class(A); carriers.append((name,A))
P('carriers',len(carriers),'N2 mu4 exhaustive class steps',n2)
# register vectors (size-2 register), one degree per instrument
V1=[(R[0],Z),(Z,R[0]),(R[3],Z),(R[6],Z),(Z,R[4]),(R[1],Z)]
V2=[(R[0],R[0]),(R[0],R[6]),(R[0],R[3]),(R[6],R[6]),(R[0],R[4]),(R[2],R[9])]
def ip(a,b):  # <a,b> = sum conj(a_i) b_i
    s=Z
    for x,y in zip(a,b): s=add(s,mul(conj(x),y))
    return s
def apply_inst(sig,c,dC):
    n=len(sig)
    return [[mul(sig[x][y],ip(c[y],c[x])) for y in range(n)] for x in range(n)]  # = dC * sigma'
def pairings(n):
    if n==0: yield []; return
    a=0
    for b in range(1,n):
        rest=[i for i in range(n) if i not in (a,b)]
        for pr in pairings(len(rest)):
            yield [(a,b)]+[(rest[i],rest[j]) for i,j in pr]
cnt={}
def tally(name,val):
    c=cnt.setdefault(name,[0,0]); c[0]+=1; c[1]+= (1 if val else 0)
fails={}
def fail(name,desc):
    fails.setdefault(name,[]).append(desc)
tried=0; qual=0
for name,A in carriers:
    N=len(A); Ad=dag(A)
    ks=range(0,5) if N==2 else range(1,4)
    for v in range(N):
        psi=[[ONE if i==v else Z] for i in range(N)]
        for k in range(0,max(ks)+1):
            if k>0: psi=mmul(A,psi)
            if k not in ks: continue
            sig=[[mul(psi[x][0],conj(psi[y][0])) for y in range(N)] for x in range(N)]
            allc=[(1,c) for c in itertools.product(V1,repeat=N)]+[(2,c) for c in itertools.product(V2,repeat=N)]
            if N>2: allc=random.sample(allc,14)
            for dC,c in allc:
                tried+=1
                sp=apply_inst(sig,c,dC)
                Delta=[[sub(sp[x][y],scal(dC,sig[x][y])) for y in range(N)] for x in range(N)]
                changed=any(e!=Z for r in Delta for e in r)
                cond=any(x!=y and sig[x][y]!=Z and c[x]!=c[y] for x in range(N) for y in range(N))
                if changed: tally('F1a',cond); 
                if changed and not cond: fail('F1a',(name,v,k))
                if cond: tally('F1b',changed)
                if cond and not changed: fail('F1b',(name,v,k))
                # mixed state: earlier instrument b = c reversed list, then instrument c on the mixed state (scaled)
                b=tuple(reversed(c)); mix=apply_inst(sig,b,dC)
                mp=apply_inst(mix,c,dC)
                D2=[[sub(mp[x][y],scal(dC,mix[x][y])) for y in range(N)] for x in range(N)]
                ch2=any(e!=Z for r in D2 for e in r)
                cond2=any(x!=y and mix[x][y]!=Z and c[x]!=c[y] for x in range(N) for y in range(N))
                tally('F1mix',ch2==cond2)
                if ch2!=cond2: fail('F1mix',(name,v,k))
                if not changed: continue
                qual+=1
                if N%2==0:
                    M0=2
                    for e in [e for r in A for e in r if e!=Z]+[e for vec in c for e in vec if e!=Z]:
                        o=order(e); M0=M0*o//gcd(M0,o)
                    def seen(us):
                        for pr in pairings(N):
                            for uu in itertools.product(us,repeat=len(pr)):
                                for (a,b2),u in zip(pr,uu):
                                    # rows (1,u),(1,-u) on (a,b2): diag entries Delta_aa+Delta_bb +- 2Re(conj(u) ... ) ; compute exactly
                                    for sgn in (1,-1):
                                        ub=scal(sgn,R[u])
                                        val=add(add(Delta[a][a],Delta[b2][b2]),add(mul(conj(ub),Delta[a][b2]),mul(ub,Delta[b2][a])))
                                        if val!=Z: return True
                        return False
                    f2=seen([j for j in range(12) if order(R[j])%1==0 and (M0% order(R[j])==0)])
                    tally('F2',f2)
                    if not f2: fail('F2',(name,v,k,M0))
                    f2r=seen([0,6]); tally('F2_M2',f2r)
                    if not f2r: fail('F2_M2',(name,v,k,M0))
                W=N*(N-1)+1
                row=[[ONE if i==v else Z for i in range(N)]]
                rows=ident(N)
                fs=[]; fall=[]
                for s in range(0,W+4):
                    if s>0: rows=mmul(rows,A)
                    X=mmul(mmul(rows,Delta),dag(rows))
                    fs.append(X[v][v]!=Z); fall.append(any(X[w][w]!=Z for w in range(N)))
                for s0 in (0,1,2):
                    ok=any(fs[s0:s0+W]); tally('F3_s0=%d'%s0,ok)
                    if not ok: fail('F3_s0=%d'%s0,(name,v,k,dC))
                sh=any(fs[1:W]); tally('F3_short',sh)
                if not sh: fail('F3_short',(name,v,k,dC))
                tally('F3_past',any(fs[1:W+2]))
                tally('CTRL_seen_at_s0_only',fs[0])
                tally('F3_all',any(fall[1:W+1]))
                first=fs.index(True) if True in fs else -1
                c2=cnt.setdefault('first_seen_tick_hist',{}); key=(N,first); c2[key]=c2.get(key,0)+1
P('instances tried',tried,'qualified (Delta != 0)',qual)
for kname in sorted(k for k in cnt if k!='first_seen_tick_hist'):
    P(kname,'evaluated',cnt[kname][0],'true',cnt[kname][1],'false',cnt[kname][0]-cnt[kname][1])
P('first tick s (after intervention) at which launch read differs, by (N, s):',sorted(cnt.get('first_seen_tick_hist',{}).items()))
for kname in sorted(fails):
    P('FAILURES',kname,len(fails[kname]),'first few',fails[kname][:5])
out.close()
