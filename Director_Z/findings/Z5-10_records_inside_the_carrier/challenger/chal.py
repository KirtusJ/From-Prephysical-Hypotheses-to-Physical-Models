"""z510_chal1 challenger program. Usage: python3 chal.py OUT.json   (seed 20261205 fixed inside; refuses to overwrite OUT)
PREDICATES FIXED BEFORE FIRST RUN (failures kept in output, never deleted):
P1ab  T1(a),(b): random H_S=C^3 x extra bit (A_i act on walker AND the extra bit), K=3 records, random c0: final vector == sum_c K_c psi (x) |c+c0>. 40 instances.
P1c   T1(c): starts (i) basis string, (ii) product with diagonal register, (iii) sum_k p_k rho_k (x) |k><k|. H2 tested per instance; reduced state == formula.
P1cN  literal 'classical correlations with the walker' = separable sum_k p_k rho_k (x) sigma_k with sigma_k NOT diagonal: count H2-qualifiers; does formula hold?
P1d   bit in (|0>+|1>)/sqrt2: R_j acts as identity on joint vector.
P2id  one-tick identity, random complex states, random V.
P2a   random MIXED complex start (2 pure parts, sites -2..2), random V, t=1..6, rail into fresh 0-bit after ticks 1..t-1: pi_t == B_t*q + [(B_{t-1}*r)(y-1)-(B_{t-1}*r)(y+1)]/2.
P2aF  'fresh' bit started in |+> state (not 0): does (a) still give the count from vertex, t=3,V=0? (expected: no => unstated hypothesis)
P2b   exact, V in {0, pi x/4}, start (0,+1) and (0,-1), t=1..9: writes after ticks 2..t-1 give the count. Bits used = max(0,t-2).
P2bO  exact: V=0 omitting any one tick of 2..t-1 loses the count (t=3..9); V=pi x/4 omitting one even tick does not.
P2c   random site/rail/time-indep predicates on window; hypothesis f(x+1,+)!=f(x-1,-) tested per predicate (qualifiers counted) + constructed qualifiers; random V; both start rails; t=1..7; write after every tick -> count. Example [x mod 4 in {2,3}] satisfies hypothesis for all x in -40..40.
P2d   [x odd] written (fresh bits; and one reused bit) every tick, random complex start on even sites, random V, t<=6: equals no-register square.
P2e   [x=0] fresh every tick, start (0,+1), V=0 and pi x/4, t=1..8: report for which t it equals count / square ('gives neither rule').
P3    T3 formula: amplitude(x,a,m) == W^t amplitude * [m == m0 + (x-x0-t)/2 mod 2], all x0 in 0..3,a0,m0,t=1..8, random V; also variant (t-(x-x0))/2. Histories of wrong parity excluded and counted.
P3s   spread start (random complex, sites -3..3, both rails, m0=0): position weights == sum over classes of x0 mod 4 of squares of parts. Also: != plain square in general.
P3g   exact: reused bit, V=pi x/4, (0,+1), t=1..32: weights == square, bit == parity of (t-x)/2.
P4    tag formula vs operator simulation: 80 random words t<=7,b<=3, 0..3 writes per tick, same bit rewritten, rail/time-dependent predicates, random V, joint weights.
P4s   non-vertex start: (i) coherent pure start over two vertices: weights == |sum over start vertices and histories with same (end, tag)|^2 (amplitudes of different start vertices with the same tag ADD); (ii) literal reading 'classes separate start vertices' (each start vertex its own class) tested: expected FALSE, smallest case recorded.
P4ab  4a,4b on the 80 words: hypothesis tested per word, qualifiers counted; converse probes: words with non-injective tag but count; non-constant tag but square.
P5    exact, V=0,(0,+1), b=0..3, t=2..10: histories to site t-2: count, rails, signs; cyclic word weight at site t-2 == [1+R q^2+s(2q+1)]/2^t; equals count t/2^t iff 2^b>=t-1; brute force min of sum n_c^2 over all tag assignments for (t-1)<=8,R<=4 equals bound; also whole-law == count for cyclic word? (reported, not claimed)
P6    ASSUMPTION (ACT undefined in the file): ACT(j) = flip rail iff bit j = 1. (i) swap rail-value/bit j exactly; (ii) adds bit j to bit k, rail restored; (iii) L,H,L == Hadamard on bit j (0<->rail +1), identity elsewhere, H = bare coin. All basis states, 3 bits.
PG    G5 rank remark: fully recorded diagonal law, 1 - sum of top 4 weights == 1/4 at tick 3 and 29/64 at tick 8.
"""
import sys, os, json, itertools, math, cmath, random
from fractions import Fraction as Fr
import numpy as np
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite "+out)
random.seed(20261205); rng=np.random.default_rng(20261205)
R={}; TOL=1e-10  # tolerance: float roundoff of O(1e-15) vs O(1) quantities; separations reported
def rec(k,ok,**kw): R[k]=dict(holds=bool(ok),**kw); print(k,"HOLDS" if ok else "FAILS",kw,flush=True)
# ---------- float simulator ----------
def tick(st,V):
    new={}
    for (x,a,c),z in st.items():
        z=z*cmath.exp(-1j*V(x))/math.sqrt(2)
        k=(x+1,1,c); new[k]=new.get(k,0)+z
        k=(x-1,-1,c); new[k]=new.get(k,0)+(z if a==1 else -z)
    return new
def write(st,j,f,s):
    new={}
    for (x,a,c),z in st.items():
        c2=list(c); c2[j]^=f(x,a,s); k=(x,a,tuple(c2)); new[k]=new.get(k,0)+z
    return new
def run(st,V,word):  # word: list over ticks of lists of (j,f)
    for s,ws in enumerate(word,1):
        st=tick(st,V)
        for j,f in ws: st=write(st,j,f,s)
    return st
def pos(st):
    w={}
    for (x,a,c),z in st.items(): w[x]=w.get(x,0)+abs(z)**2
    return w
def dist(u,v): return max(abs(u.get(k,0)-v.get(k,0)) for k in set(u)|set(v))
def randV():
    tab={x:random.uniform(-3,3) for x in range(-60,61)}; return lambda x:tab[x]
def count(q,t):  # B_t * q
    w={}
    for x,p in q.items():
        for k in range(t+1): y=x+t-2*k; w[y]=w.get(y,0)+p*math.comb(t,k)/2**t
    return w
rail=lambda x,a,s:int(a==-1)
# ---------- exact simulator Z[zeta8], V = kk*pi*x/4 ----------
def mulz(z,n):
    n%=8; z=list(z)
    for _ in range(n): z=[-z[3],z[0],z[1],z[2]]
    return tuple(z)
def addz(u,v): return tuple(a+b for a,b in zip(u,v))
def xtick(st,kk):
    new={}
    for (x,a,c),z in st.items():
        z=mulz(z,-kk*x)
        k=(x+1,1,c); new[k]=addz(new.get(k,(0,0,0,0)),z)
        k=(x-1,-1,c); new[k]=addz(new.get(k,(0,0,0,0)),z if a==1 else tuple(-u for u in z))
    return new
def xrun(st,kk,word):
    for s,ws in enumerate(word,1):
        st=xtick(st,kk)
        for j,f in ws: st=write(st,j,f,s) if False else xwrite(st,j,f,s)
    return st
def xwrite(st,j,f,s):
    new={}
    for (x,a,c),z in st.items():
        c2=list(c); c2[j]^=f(x,a,s); k=(x,a,tuple(c2)); new[k]=addz(new.get(k,(0,0,0,0)),z)
    return new
def xpos(st,t):
    w={}
    for (x,a,c),z in st.items():
        a_,b_,c_,d_=z; p=a_*a_+b_*b_+c_*c_+d_*d_; q=a_*b_+b_*c_+c_*d_-a_*d_
        u=w.get(x,(0,0)); w[x]=(u[0]+p,u[1]+q)
    return {x:(Fr(p,2**t),Fr(q,2**t)) for x,(p,q) in w.items() if (p,q)!=(0,0)}
def xcount(x0,t): return {x0+t-2*k:(Fr(math.comb(t,k),2**t),Fr(0)) for k in range(t+1)}
ONE=(1,0,0,0)
# ---------- P1 ----------
def runitary(n):
    q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); return q
def rproj(n):
    k=rng.integers(1,n); u=runitary(n)[:,:k]; return u@u.conj().T
def rstate(n):
    m=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); m=m@m.conj().T; return m/np.trace(m)
n=6; K=3; I2=np.eye(2); X=np.array([[0,1],[1,0]],complex)
def embed_bit(op,j):  # op on bit j of K bits
    m=np.eye(1)
    for i in range(K): m=np.kron(m,op if i==j else I2)
    return m
def Rj(P,j): return np.kron(P,embed_bit(X,j))+np.kron(np.eye(n)-P,np.eye(2**K))
worst=0
for inst in range(40):
    A=[runitary(n) for _ in range(K+1)]; P=[rproj(n) for _ in range(K)]
    psi=rng.normal(size=n)+1j*rng.normal(size=n); psi/=np.linalg.norm(psi)
    c0=tuple(int(v) for v in rng.integers(0,2,size=K)); idx=lambda c:int("".join(map(str,c)),2)
    e=np.zeros(2**K); e[idx(c0)]=1; v=np.kron(psi,e)
    v=np.kron(A[0],np.eye(2**K))@v
    for j in range(K): v=Rj(P[j],j)@v; v=np.kron(A[j+1],np.eye(2**K))@v
    pred=np.zeros(n*2**K,complex)
    for c in itertools.product([0,1],repeat=K):
        k=A[0]@psi
        for j in range(K): k=(P[j] if c[j] else np.eye(n)-P[j])@k; k=A[j+1]@k
        e=np.zeros(2**K); e[idx(tuple(a^b for a,b in zip(c,c0)))]=1; pred+=np.kron(k,e)
    worst=max(worst,np.abs(v-pred).max())
rec("P1ab",worst<TOL,worst=float(worst),instances=40)
def ptr_bits(Om):  # trace all bits
    return np.einsum('aibi->ab',Om.reshape(n,2**K,n,2**K))
def H2(Om0):
    m=0
    for j in range(K):
        T=np.kron(np.eye(n),embed_bit(X,j))@Om0
        T=T.reshape([n]+[2]*K+[n]+[2]*K); T=np.trace(T,axis1=1+j,axis2=2+K+j); m=max(m,np.abs(T).max())
    return m
def test_c(Om0):
    A=[runitary(n) for _ in range(K+1)]; P=[rproj(n) for _ in range(K)]
    U=np.kron(A[0],np.eye(2**K))
    for j in range(K): U=np.kron(A[j+1],np.eye(2**K))@Rj(P[j],j)@U
    fin=ptr_bits(U@Om0@U.conj().T)
    s=A[0]@ptr_bits(Om0)@A[0].conj().T
    for j in range(K):
        Q=np.eye(n)-P[j]; s=P[j]@s@P[j]+Q@s@Q; s=A[j+1]@s@A[j+1].conj().T
    return np.abs(fin-s).max()
def diagreg():
    p=rng.random(2**K); return np.diag(p/p.sum()).astype(complex)
res={"basis":[],"diag":[],"cc":[]}
for inst in range(20):
    e=np.zeros((2**K,2**K),complex); i=rng.integers(0,2**K); e[i,i]=1
    for nm,Om in (("basis",np.kron(rstate(n),e)),("diag",np.kron(rstate(n),diagreg())),
                  ("cc",sum(p*np.kron(rstate(n),np.diag(np.eye(2**K)[k]).astype(complex)) for k,p in enumerate(np.diag(diagreg()).real)))):
        res[nm].append((H2(Om),test_c(Om)))
q={k:sum(1 for h,_ in v if h<TOL) for k,v in res.items()}
rec("P1c",all(d<TOL for v in res.values() for h,d in v if h<TOL),qualify=q,of=20,worst=float(max(d for v in res.values() for h,d in v)))
rs=[]
for inst in range(20):
    Om=sum(p*np.kron(rstate(n),rstate(2**K)) for p in (0.3,0.7)); rs.append((H2(Om),test_c(Om)))
rec("P1cN",all(d<TOL for h,d in rs if h<TOL),qualify=sum(1 for h,_ in rs if h<TOL),of=20,min_H2_violation=float(min(h for h,_ in rs)),min_formula_error=float(min(d for _,d in rs)),note="separable starts with non-diagonal register: none satisfy H2, formula fails on all => phrase 'classical correlations with the walker' needs 'register side diagonal'")
plus=np.array([1,1])/math.sqrt(2); P0=rproj(n); R1=np.kron(P0,X)+np.kron(np.eye(n)-P0,I2)
psi=rng.normal(size=n)+0j; v=np.kron(psi,plus); rec("P1d",np.abs(R1@v-v).max()<TOL,err=float(np.abs(R1@v-v).max()))
# ---------- P2 ----------
def rstart(sites,nb=0):
    st={(x,a,(0,)*nb):complex(random.gauss(0,1),random.gauss(0,1)) for x in sites for a in (1,-1)}
    nn=math.sqrt(sum(abs(z)**2 for z in st.values())); return {k:z/nn for k,z in st.items()}
def qr(st):
    q={};r={}
    for (x,a,c),z in st.items(): q[x]=q.get(x,0)+abs(z)**2
    for x in q: r[x]=2*(st.get((x,1,()),0)*np.conj(st.get((x,-1,()),0))).real
    return q,r
worst=0
for i in range(50):
    V=randV(); st=rstart(range(-3,4)); q,r=qr(st); w=pos(tick(st,V))
    for y in range(-5,6): worst=max(worst,abs(w.get(y,0)-((q.get(y-1,0)+q.get(y+1,0))/2+(r.get(y-1,0)-r.get(y+1,0))/2)))
rec("P2id",worst<TOL,worst=worst,instances=50)
def conv(f,t):
    w={}
    for x,p in f.items():
        for k in range(t+1): y=x+t-2*k; w[y]=w.get(y,0)+p*math.comb(t,k)/2**t
    return w
worst=0; sepmin=1
for i in range(20):
    V=randV(); parts=[(0.35,rstart(range(-2,3))),(0.65,rstart(range(-2,3)))]
    q={};r={}
    for p,st in parts:
        q1,r1=qr(st)
        for x in q1: q[x]=q.get(x,0)+p*q1[x]; r[x]=r.get(x,0)+p*r1[x]
    for t in range(1,7):
        w={}
        for p,st in parts:
            st2={(x,a,(0,)*(t-1)):z for (x,a,c),z in st.items()}
            word=[[(s-1,rail)] if s<t else [] for s in range(1,t+1)]
            for x,v in pos(run(st2,V,word)).items(): w[x]=w.get(x,0)+p*v
        Bq=conv(q,t); Br=conv(r,t-1)
        pred={y:Bq.get(y,0)+(Br.get(y-1,0)-Br.get(y+1,0))/2 for y in range(-12,13)}
        worst=max(worst,dist(w,pred)); sepmin=min(sepmin,dist(w,Bq))
rec("P2a",worst<TOL,worst=worst,instances=120,min_distance_from_plain_count=sepmin)
# P2aF: bit starts in |+>
st={(0,1,c):0.5 for c in itertools.product([0,1],repeat=2)}
w=pos(run(st,lambda x:0,[[(0,rail)],[(1,rail)],[]]))
rec("P2aF",dist(w,count({0:1},3))<TOL,weights={k:round(v,6) for k,v in sorted(w.items())},note="bits started in (|0>+|1>)/sqrt2: writes after ticks 1,2 into 'fresh' (never-written) bits do NOT give count; Theorem 2 never states the register start")
fails=[]
for kk in (0,1):
    for a0 in (1,-1):
        for t in range(1,10):
            nb=max(0,t-2); word=[[(s-2,rail)] if 2<=s<=t-1 else [] for s in range(1,t+1)]
            if xpos(xrun({(0,a0,(0,)*nb):ONE},kk,word),t)!=xcount(0,t): fails.append((kk,a0,t))
rec("P2b",not fails,fails=fails,cases=36,note="t=1: 'writes after ticks 2..t-1 (t-2 bits)' is an empty list with 0 bits, not -1 bits; t=2: 0 bits")
om={}
for kk in (0,1):
    for t in range(3,10):
        for o in range(2,t):
            word=[[(s-2,rail)] if (2<=s<=t-1 and s!=o) else [] for s in range(1,t+1)]
            om[(kk,t,o)]=xpos(xrun({(0,1,(0,)*(t-2)):ONE},kk,word),t)==xcount(0,t)
c1=all(not v for (kk,t,o),v in om.items() if kk==0)
ev=[(t,o) for (kk,t,o),v in om.items() if kk==1 and o%2==0 and not v]
od=[(t,o) for (kk,t,o),v in om.items() if kk==1 and o%2==1 and v]
rec("P2bO",c1 and not ev,V0_all_lose=c1,Vpi4_even_omissions_that_LOSE_count=ev,Vpi4_odd_omissions_that_KEEP_count=od)
win=range(-12,13); nq=0; nt=0; worst=0
preds=[]
for i in range(4000):
    tab={(x%4,a):random.randint(0,1) for x in range(4) for a in (1,-1)}  # period-4 random predicates
    nt+=1
    if all(tab[((x+1)%4,1)]!=tab[((x-1)%4,-1)] for x in range(4)): nq+=1; preds.append(tab)
for i in range(30):  # constructed aperiodic qualifiers
    tab={}
    for x in range(-12,13): tab[(x,1)]=random.randint(0,1)
    for x in range(-14,11): tab[(x,-1)]=1-tab.get((x+2,1),0) if (x+2,1) in tab else random.randint(0,1)
    preds.append(tab)
ex=all(int((x+1)%4 in(2,3))!=int((x-1)%4 in(2,3)) for x in range(-40,41))
preds.append({(x%4,a):int(x%4 in (2,3)) for x in range(4) for a in (1,-1)})
ntest=0
for tab in preds[:60]+preds[-31:]:
    per=(0,1) in tab and (5,1) not in tab
    f=(lambda x,a,s,tab=tab:tab[(x%4,a)]) if per else (lambda x,a,s,tab=tab:tab[(x,a)])
    for a0 in (1,-1):
        for t in range(1,8):
            V=randV(); w=pos(run({(0,a0,(0,)*t):1},V,[[(s-1,f)] for s in range(1,t+1)])); worst=max(worst,dist(w,count({0:1},t))); ntest+=1
rec("P2c",worst<TOL and ex,worst=worst,random_predicates=nt,qualify=nq,tested_runs=ntest,example_satisfies_hypothesis=ex)
worst=0; odd=lambda x,a,s:x%2
for i in range(20):
    V=randV(); t=random.randint(1,6); st=rstart([-2,0,2]); sq=pos(run(st,V,[[]]*t))
    stf={(x,a,(0,)*t):z for (x,a,c),z in st.items()}
    worst=max(worst,dist(pos(run(stf,V,[[(s-1,odd)] for s in range(1,t+1)])),sq),dist(pos(run(stf,V,[[(0,odd)] for s in range(1,t+1)])),sq))
rec("P2d",worst<TOL,worst=worst,instances=20)
e={}; x0f=lambda x,a,s:int(x==0)
for kk in (0,1):
    for t in range(1,9):
        w=xpos(xrun({(0,1,(0,)*t):ONE},kk,[[(s-1,x0f)] for s in range(1,t+1)]),t); sq=xpos(xrun({(0,1,()):ONE},kk,[[]]*t),t)
        e[f"V{kk}_t{t}"]=dict(eq_count=w==xcount(0,t),eq_square=w==sq,count_eq_square=sq==xcount(0,t))
bad=[k for k,v in e.items() if v["eq_count"] or v["eq_square"]]
rec("P2e",not bad,cases_where_it_DOES_equal_a_rule=bad,detail=e)
# ---------- P3 ----------
worst=0; nchk=0; mism={"lit":0,"alt":0}; excl=0
for x0 in range(4):
    for a0 in (1,-1):
        for m0 in (0,1):
            V=randV()
            for t in range(1,9):
                st=run({(x0,a0,(m0,)):1},V,[[(0,rail)]]*t); w=run({(x0,a0,()):1},V,[[]]*t)
                for x in range(x0-t,x0+t+1):
                    if (x-x0-t)%2: excl+=1; continue
                    for a in (1,-1):
                        for m in (0,1):
                            nchk+=1; amp=st.get((x,a,(m,)),0); wa=w.get((x,a,()),0)
                            lit=int(m==(m0+(x-x0-t)//2)%2); alt=int(m==(m0+(t-(x-x0))//2)%2)
                            if abs(amp-wa*lit)>TOL: mism["lit"]+=1
                            if abs(amp-wa*alt)>TOL: mism["alt"]+=1
rec("P3",mism["lit"]==0,checked=nchk,mismatch=mism,wrong_parity_sites_excluded=excl)
worst=0; sep=[]
for i in range(20):
    V=randV(); t=random.randint(1,7); st=rstart(range(-3,4),1)
    w=pos(run(st,V,[[(0,rail)]]*t)); pred={}
    for cl in range(4):
        part={k:z for k,z in st.items() if k[0]%4==cl}
        for x,v in pos(run(part,V,[[]]*t)).items(): pred[x]=pred.get(x,0)+v
    worst=max(worst,dist(w,pred)); sep.append(dist(w,pos(run(st,V,[[]]*t))))
rec("P3s",worst<TOL,worst=worst,instances=20,min_distance_from_plain_square=min(sep))
bad=[]
st=dict({(0,1,(0,)):ONE}); sq={(0,1,()):ONE}
for t in range(1,33):
    st=xwrite(xtick(st,1),0,rail,t); sq=xtick(sq,1)
    if xpos(st,t)!=xpos(sq,t) or any(z!=(0,0,0,0) and c[0]!=((t-x)//2)%2 for (x,a,c),z in st.items()): bad.append(t)
rec("P3g",not bad,bad=bad,ticks=32)
# ---------- P4 ----------
def histories(x0,a0,t,V,word,nb):
    for hs in itertools.product([1,-1],repeat=t):
        x,a=x0,a0; amp=1; tag=[0]*nb
        for s,b in enumerate(hs,1):
            amp*=cmath.exp(-1j*V(x))/math.sqrt(2)*(-1 if (b==-1 and a==-1) else 1); x+=b; a=b
            for j,f in word[s-1]: tag[j]^=f(x,a,s)
        yield hs,(x,a),tuple(tag),amp
def rword(t,nb):
    w=[]
    for s in range(t):
        ws=[]
        for _ in range(random.randint(0,3) if nb else 0):
            tab={(x,a,ss):int(random.random()<random.choice([0.2,0.5,1.0])) for x in range(-9,10) for a in (1,-1) for ss in range(1,9)}
            kind=random.choice(["rand","rail","site","const"])
            f={"rand":lambda x,a,s,tab=tab:tab[(x,a,s)],"rail":rail,"site":lambda x,a,s,tab=tab:tab[(x,1,1)],"const":lambda x,a,s:1}[kind]
            ws.append((random.randrange(nb),f))
        w.append(ws)
    return w
worst=0; qa=qb=0; fa=fb=0; conv_a=[];conv_b=[]
for i in range(80):
    t=random.randint(1,7); nb=random.randint(0,3); V=randV() if i%4 else (lambda x:0.0); a0=random.choice([1,-1]); word=rword(t,nb)
    st=run({(0,a0,(0,)*nb):1},V,word); cls={}; byend={}
    for hs,endv,tag,amp in histories(0,a0,t,V,word,nb):
        cls[(endv,tag)]=cls.get((endv,tag),0)+amp; byend.setdefault(endv,[]).append(tag)
    keys=set(cls)|{(( x,a),c) for (x,a,c) in st}
    worst=max(worst,max(abs(abs(cls.get(k,0))**2-abs(st.get((k[0][0],k[0][1],k[1]),0))**2) for k in keys))
    w=pos(st); cnt=count({0:1},t); sq=pos(run({(0,a0,()):1},V,[[]]*t))
    inj=all(len(set(v))==len(v) for v in byend.values()); con=all(len(set(v))==1 for v in byend.values())
    isc=dist(w,cnt)<TOL; iss=dist(w,sq)<TOL
    if inj: qa+=1; fa+=not isc
    if con: qb+=1; fb+=not iss
    if isc and not inj: conv_a.append((i,t,nb))
    if iss and not con: conv_b.append((i,t,nb))
rec("P4",worst<TOL,worst=worst,words=80)
rec("P4ab",fa==0 and fb==0,injective_qualify=qa,constant_qualify=qb,of=80,fail_4a=fa,fail_4b=fb,count_without_injective_tag=conv_a,square_without_constant_tag=conv_b,note="converses are not claimed in the text; listed cases show they fail")
# P4s
worst=0
for i in range(20):
    t=random.randint(1,5); nb=random.randint(1,2); V=randV(); word=rword(t,nb)
    sv=[(0,1),(0,-1),(2,1),(-4,-1)]; al=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in sv]; nn=math.sqrt(sum(abs(z)**2 for z in al)); al=[z/nn for z in al]
    st=run({(x,a,(0,)*nb):z for (x,a),z in zip(sv,al)},V,word); cls={}
    for (x0,a0),z in zip(sv,al):
        for hs,endv,tag,amp in histories(x0,a0,t,V,word,nb): cls[(endv,tag)]=cls.get((endv,tag),0)+z*amp
    keys=set(cls)|{((x,a),c) for (x,a,c) in st}
    worst=max(worst,max(abs(abs(cls.get(k,0))**2-abs(st.get((k[0][0],k[0][1],k[1]),0))**2) for k in keys))
st0={(0,1,()):1/math.sqrt(2),(0,-1,()):1/math.sqrt(2)}; act=pos(run(st0,lambda x:0,[[]]))
lit={1:0.5,-1:0.5}
rec("P4s",worst<TOL,worst_coherent_reading=worst,instances=20,literal_reading_start_vertices_always_separated_holds=dist(act,lit)<TOL,smallest_case="start (|0,+>+|0,->)/sqrt2, no writes, t=1, V=0: actual "+str({k:round(v,6) for k,v in act.items()})+" vs separated-start-vertices {1:0.5,-1:0.5}")
# ---------- P5 ----------
bad=[]; det={}
for t in range(2,11):
    hs=[h for h in histories(0,1,t,lambda x:0,[[]]*t,0) if h[1][0]==t-2]
    okh=len(hs)==t and sum(1 for h in hs if h[1][1]==-1)==1 and all(abs(h[3]-2**(-t/2))<1e-12 for h in hs) and all(h[0].count(-1)==1 for h in hs)
    if not okh: bad.append(("hist",t))
    for b in range(0,4):
        Rr=2**b; q_,s_=divmod(t-1,Rr); bound=Fr(1+Rr*q_*q_+s_*(2*q_+1),2**t)
        def mk(j,bit): return lambda x,a,s:int(a==-1 and (((j-1)%Rr)>>bit)&1)
        word=[[(bit,mk(j,bit)) for bit in range(b)] if j<=t-1 else [] for j in range(1,t+1)]
        w=xpos(xrun({(0,1,(0,)*b):ONE},0,word),t); got=w[t-2]
        eqc=got==(Fr(t,2**t),0); whole=w==xcount(0,t)
        if got!=(bound,0): bad.append(("attain",t,b,str(got[0]),str(bound)))
        if eqc!=(Rr>=t-1): bad.append(("iff",t,b))
        if t-1<=8 and Rr<=4:
            mn=min(sum(tg.count(c)**2 for c in range(Rr)) for tg in itertools.product(range(Rr),repeat=t-1))
            if Fr(1+mn,2**t)!=bound: bad.append(("brute",t,b))
        det[f"t{t}_b{b}"]=dict(site_weight=str(got[0]),bound=str(bound),eq_count_at_site=eqc,whole_law_is_count=whole)
rec("P5",not bad,bad=bad,cases=36,detail=det)
# ---------- P6 ----------
nbit=3; basis=[(a,c) for a in (1,-1) for c in itertools.product([0,1],repeat=nbit)]
def ACT(j): return lambda a,c:[((-a if c[j] else a),c,1)]
def D(j): return lambda a,c:[(a,tuple(v^(i==j and a==-1) for i,v in enumerate(c)),1)]
def Hc(a,c): return [(1,c,1/math.sqrt(2)),(-1,c,(1 if a==1 else -1)/math.sqrt(2))]
def app(word,a,c):
    st={(a,c):1}
    for g in word:
        new={}
        for (a_,c_),z in st.items():
            for a2,c2,f in g(a_,c_): new[(a2,tuple(int(v) for v in c2))]=new.get((a2,tuple(int(v) for v in c2)),0)+z*f
        st=new
    return {k:z for k,z in st.items() if abs(z)>1e-14}
ok1=ok2=ok3=True
for j in range(nbit):
    L=[ACT(j),D(j),ACT(j)]
    for a,c in basis:
        tgt=list(c); tgt[j]=int(a==-1); ok1&=app(L,a,c)=={((-1 if c[j] else 1),tuple(tgt)):1}
        out_=app(L+[Hc]+L,a,c); exp={}
        for v in (0,1):
            cc=list(c); cc[j]=v; exp[(a,tuple(cc))]=(-1 if (v==1 and c[j]==1) else 1)/math.sqrt(2)
        ok3&=set(out_)==set(exp) and all(abs(out_[k]-exp[k])<1e-12 for k in exp)
        for k in range(nbit):
            if k==j: continue
            tgt=list(c); tgt[k]^=c[j]; ok2&=app([ACT(j),D(k),ACT(j),D(k)],a,c)=={(a,tuple(tgt)):1}
rec("P6",ok1 and ok2 and ok3,i=ok1,ii=ok2,iii=ok3,ASSUMED="ACT(j)=flip rail iff bit j=1 (ACT is not defined in the file); H in (iii) = bare coin, not a tick; bit 0 <-> rail +1")
def rem(t):
    ws=sorted([math.comb(t-1,k) for k in range(t)]*2,reverse=True); return Fr(sum(ws[4:]),2**t)
rec("PG",rem(3)==Fr(1,4) and rem(8)==Fr(29,64),tick3=str(rem(3)),tick8=str(rem(8)))
json.dump(R,open(out,"x"),indent=1,default=str)
print("FAILED:",[k for k,v in R.items() if not v["holds"]])
