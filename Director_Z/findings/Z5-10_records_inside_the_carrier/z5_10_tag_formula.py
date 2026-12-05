"""Z5-10, second part: the tagged-history formula and its corollaries; two auditor results recomputed.

Setting: walker (x, a), a in {+1,-1}; tick = M_V, H, S (H|+> = (|+>+|->)/sqrt2, H|-> = (|+>-|->)/sqrt2; S moves
rail +1 right, -1 left); b bits; WRITE(mask, f): bits ^= mask if f(x, a) = 1 (several bits may be written at once,
which is a sequence of single-bit WRITEs of the same predicate). Write-only words: after tick s (s = 1..t) a list of
writes. Start: vertex (x0, a0), bits 0.

A history is the sequence of rails a_1..a_t after each tick; its amplitude is prod_s [2^{-1/2} h(a_s, a_{s-1})
e^{-iV(x_{s-1})}], h = -1 only for (-1,-1); its tag is the XOR of the masks of the writes whose predicate is 1 at the
vertex (x_s, a_s) where the write occurs.

Predicates, fixed before the first run (seed 20261206):
 F1 TAG FORMULA. For 60 random write-only words (t in 2..7, b in 0..3, random masks, random predicates given by
    random tables on the reachable vertices, random real V, random start rail): the joint weight of (x, a, c) from
    the operator simulation equals |sum of amplitudes of histories ending at (x, a) with tag c|^2, max error < 1e-12.
 F2 COUNT FROM INJECTIVE TAGS. In the F1 sample, whenever the tag is injective on the histories to each end vertex,
    the position weights equal the binomial count (error < 1e-12). Report how many words qualify; in addition 10
    words built to qualify (bit s written with the rail after tick s, s = 1..t-1) must all give the count.
 F3 SQUARE FROM ENDPOINT TAGS. Whenever the tag is constant on the histories to each end vertex, the position weights
    equal the walker's square. Report how many qualify; in addition the reused rail bit (one bit, rail written after
    every tick) for t = 2..8 must qualify and give the square.
 F4 NEAR-EDGE FORMULA (GPTAuditor 2, 2-RC01). V = 0, start (0,+1), write-only, any word: the position weight of site
    t-2 equals [1 + sum_c n_c^2]/2^t, n_c the number of the t-1 histories with final rail +1 ending at t-2 that have
    tag c. Checked exactly (integers) on 60 random words with t in 3..8, b in 1..3.
 F5 CAPACITY BOUND AND ATTAINMENT. With R = 2^b, m = t-1 = R*q + s (0 <= s < R): in the F4 sample
    2^t * weight(t-2) >= 1 + R q^2 + s(2q+1); and the cyclic word (after tick j, j = 1..t-1, XOR the binary digits
    of (j-1) mod R into the bits if the rail is -1) attains equality, for b in 1..3 and t in 3..9.
    Consequence checked: weight(t-2) = count(t-2) = t/2^t only if R >= t-1.
 F6 COMPILED GATES (GPTAuditor 1, U1.28), on all basis states of one site, rail, two bits: with ACT(j): a -> -a if
    c_j = 1 and D_j = WRITE(j, [a = -1]): (i) ACT(j), D_j, ACT(j) exchanges the rail value [a = -1] and bit j;
    (ii) ACT(j), D_k, ACT(j), D_k maps c_k -> c_k xor c_j and fixes rail and c_j; (iii) L, H, L with L the word of
    (i) acts as the Hadamard matrix on bit j and as the identity on the rail and the other bit.
Usage: python3 z5_10_tag_formula.py OUT.json   (refuses to overwrite)"""
import sys, os, json, itertools, numpy as np
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
rng=np.random.default_rng(20261206)
from math import comb
SQ=1/np.sqrt(2)

def histories(t,a0,V,writes,x0=0):
    """yield (x_end, a_end, tag, amplitude, sign_int) ; writes: dict s -> list of (mask, table dict (x,a)->0/1)"""
    for rails in itertools.product((1,-1),repeat=t):
        x=x0; a=a0; amp=1+0j; tag=0; sgn=1
        for s,b in enumerate(rails,1):
            h=-1 if (b==-1 and a==-1) else 1
            amp*=SQ*h*np.exp(-1j*V(x)); sgn*=h
            x+=b; a=b
            for mask,tab in writes.get(s,[]):
                if tab(x,a): tag^=mask
        yield x,a,tag,amp,sgn

def simulate(t,a0,V,writes,nb,x0=0):
    """operator simulation on dict states {(x,a,c): amp}"""
    st={(x0,a0,0):1+0j}
    for s in range(1,t+1):
        new={}
        for (x,a,c),v in st.items():
            v=v*np.exp(-1j*V(x))
            for b in (1,-1):
                h=-1 if (b==-1 and a==-1) else 1
                k=(x+b,b,c); new[k]=new.get(k,0)+v*SQ*h
        st=new
        for mask,tab in writes.get(s,[]):
            st2={}
            for (x,a,c),v in st.items():
                k=(x,a,c^mask if tab(x,a) else c); st2[k]=st2.get(k,0)+v
            st=st2
    return st

def rand_word(t,nb):
    writes={}
    for s in range(1,t+1):
        for _ in range(int(rng.integers(0,3)) if nb>0 else 0):
            mask=int(rng.integers(1,2**nb))
            seed=int(rng.integers(0,2**31))
            kind=int(rng.integers(0,4))
            def tab(x,a,seed=seed,kind=kind):
                if kind==0: return a==-1
                if kind==1: return x==0
                if kind==2: return (x%4) in (2,3)
                return (hash((x,a,seed))>>3)&1
            writes.setdefault(s,[]).append((mask,tab))
    return writes

res={}
# F1-F3
worst=0; inj_q=0; inj_ok=True; end_q=0; end_ok=True
import random; random.seed(1)
def analyse(t,a0,V,writes,nb):
    H=list(histories(t,a0,V,writes))
    st=simulate(t,a0,V,writes,nb)
    pred={}
    for x,a,tag,amp,_ in H: pred[(x,a,tag)]=pred.get((x,a,tag),0)+amp
    keys=set(pred)|set(st)
    err=max(abs(abs(pred.get(k,0))**2-abs(st.get(k,0))**2) for k in keys)
    by_end={}
    for x,a,tag,amp,_ in H: by_end.setdefault((x,a),[]).append(tag)
    inj=all(len(set(v))==len(v) for v in by_end.values())
    const=all(len(set(v))==1 for v in by_end.values())
    pos={}
    for (x,a,c),v in st.items(): pos[x]=pos.get(x,0)+abs(v)**2
    cnt={k:comb(t,(t+k)//2)/2**t for k in range(-t,t+1,2)}
    w=simulate(t,a0,V,{},0); sq={}
    for (x,a,c),v in w.items(): sq[x]=sq.get(x,0)+abs(v)**2
    dc=max(abs(pos.get(k,0)-cnt.get(k,0)) for k in set(pos)|set(cnt))
    ds=max(abs(pos.get(k,0)-sq.get(k,0)) for k in set(pos)|set(sq))
    return err,inj,const,dc,ds
for i in range(60):
    t=int(rng.integers(2,8)); nb=int(rng.integers(0,4)); a0=int(rng.choice([1,-1]))
    coef=rng.normal(size=3)
    V=lambda x,c=coef: c[0]*x+c[1]*x*x*0.1+c[2]*np.sin(x)
    writes=rand_word(t,nb)
    err,inj,const,dc,ds=analyse(t,a0,V,writes,nb); worst=max(worst,err)
    if inj: inj_q+=1; inj_ok&=dc<1e-12
    if const: end_q+=1; end_ok&=ds<1e-12
res['F1']=bool(worst<1e-12); res['F1_worst']=float(worst)
built_ok=True
for i in range(10):
    t=int(rng.integers(2,8)); coef=rng.normal(size=2); V=lambda x,c=coef: c[0]*x+c[1]*np.cos(x)
    writes={s:[(1<<(s-1),lambda x,a: a==-1)] for s in range(1,t)}
    err,inj,const,dc,ds=analyse(t,1,V,writes,t-1); built_ok&=inj and dc<1e-12
res['F2']=bool(inj_ok and built_ok); res['F2_random_words_qualifying']=inj_q
reuse_ok=True
for t in range(2,9):
    writes={s:[(1,lambda x,a: a==-1)] for s in range(1,t+1)}
    err,inj,const,dc,ds=analyse(t,1,lambda x: np.pi*x/4,writes,1); reuse_ok&=const and ds<1e-12
res['F3']=bool(end_ok and reuse_ok); res['F3_random_words_qualifying']=end_q
# F4, F5 exact integers at V = 0
def near_edge(t,writes):
    """2^t * weight(site t-2) exactly, and occupancies"""
    amp={}; occ={}
    for x,a,tag,_,sgn in histories(t,1,lambda x:0.0,writes):
        if x==t-2:
            amp[(a,tag)]=amp.get((a,tag),0)+sgn
            if a==1: occ[tag]=occ.get(tag,0)+1
    return sum(v*v for v in amp.values()), occ
f4=True; f5=True
for i in range(60):
    t=int(rng.integers(3,9)); nb=int(rng.integers(1,4)); writes=rand_word(t,nb)
    w,occ=near_edge(t,writes)
    f4&=(w==1+sum(n*n for n in occ.values())) and sum(occ.values())==t-1
    R=2**nb; q,s=divmod(t-1,R); f5&=w>=1+R*q*q+s*(2*q+1)
att=True; cap=True
for nb in (1,2,3):
    R=2**nb
    for t in range(3,10):
        writes={j:[((j-1)%R,lambda x,a: a==-1)] for j in range(1,t) if (j-1)%R!=0}
        w,occ=near_edge(t,writes); q,s=divmod(t-1,R)
        att&=(w==1+R*q*q+s*(2*q+1))
        if R<t-1: cap&=(w>t)       # cannot equal the count t
        else: cap&=(w==t)
res['F4']=bool(f4); res['F5']=bool(f5 and att and cap)
# F6 compiled gates on basis (a in {0,1} for +,-; c1, c2)
def act(j):   return lambda a,c: (a^c[j],c)
def wr(j):    return lambda a,c: (a,tuple(c[k]^a if k==j else c[k] for k in range(2)))
def comp(*fs):
    def g(a,c):
        for f in fs: a,c=f(a,c)
        return a,c
    return g
ok=True
for j in (0,1):
    k=1-j
    L=comp(act(j),wr(j),act(j)); CN=comp(act(j),wr(k),act(j),wr(k))
    for a in (0,1):
        for c in itertools.product((0,1),repeat=2):
            a2,c2=L(a,c); exp=list(c); exp[j]=a; ok&=(a2==c[j] and c2==tuple(exp))
            a3,c3=CN(a,c); exp=list(c); exp[k]=c[k]^c[j]; ok&=(a3==a and c3==tuple(exp))
    # (iii) matrix of L,H,L on the 8 basis states
    def idx(a,c): return a*4+c[0]*2+c[1]
    P=np.zeros((8,8))
    for a in (0,1):
        for c in itertools.product((0,1),repeat=2):
            a2,c2=L(a,c); P[idx(a2,c2),idx(a,c)]=1
    Hr=np.kron(np.array([[1,1],[1,-1]])*SQ,np.eye(4))
    U=P@Hr@P
    Hb=np.array([[1,1],[1,-1]])*SQ
    T=np.kron(np.eye(2),np.kron(Hb,np.eye(2))) if j==0 else np.kron(np.eye(4),Hb)
    ok&=bool(abs(U-T).max()<1e-12)
res['F6']=bool(ok)
res['all']=bool(all(res[k] for k in ('F1','F2','F3','F4','F5','F6')))
json.dump(res,open(out,'x'),indent=1); print(json.dumps(res,indent=1)); sys.exit(0 if res['all'] else 1)
