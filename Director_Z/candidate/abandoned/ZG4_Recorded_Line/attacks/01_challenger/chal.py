"""ZG4 draft 0 challenger program (own, from FORM.md section 1 only).
Usage: python3 chal.py <seed> <resultfile>     (refuses to overwrite resultfile)
Conventions: rail index 0 = +1, 1 = -1. H = [[1,1],[1,-1]]/sqrt2 in order (+1,-1) ("std");
"alt" = same matrix in order (-1,+1). S: rail +1 -> x+1. Words in time order. Bit j <-> bit j-1 of c.
Float tolerance 1e-10: unitaries on <=64x2x16 complex doubles, <=40 ops, rounding ~1e-14; observed max error is printed.
PREDICATES (fixed before first run; expected value from the text in brackets):
C0   exact: TICK^8 from (0,+1), V=pi x/4: weight at site 0 == 226/256.
Y1a  for random words without WRITE and ACT (n in 0..2, pure/mixed starts): bits stay 0, position weights = walker alone.
Y1a2 (not claimed; edge) same for words with ACT but no WRITE.
Y1b  exact: TICK^8, WRITE(1,[x=0]): weight of c1=1 == 226/256 and position weights == those of TICK^8.
Y2a  random words with K<=3 records (+ non-record bits with arbitrary WRITE/ACT, incl. written twice; rail-dependent,
     repeated predicates; records at same place; records first): weight of vertex with record bits d == weight at the
     corresponding vertex (record bits summed out) of the projected run. Hypothesis tested per case: no other op touches a record bit.
Y2b  same cases: position weights == those with each record replaced by the non-selective read.
Y3   exact: TICK^4, WRITE(1,[x=0]), TICK^4 origin weight == 118/256.
Y4   t=1..6, random pure complex / mixed starts, 3 potentials: weights == B_t*q + [(B_{t-1}*r)(y-1)-(B_{t-1}*r)(y+1)]/2.
Y4alt same with the alt H ordering (convention sensitivity; text does not fix the ordering).
Y4iff for the same starts (all have r != 0, tested per case): weights != count at t=1 (and at every t<=6).
Y5   t=1..12: (TICK,WRITE(1,[a=-1]))^t from single-site starts (basis, complex superposition of rails, mixed), random nonlinear V:
     position weights == TICK^t. Y5x exact for t<=8, V=pi x/4, both basis starts. Y5multi (not claimed): two-site starts.
Y6a  first word final weights: site +1 : 1.  Y6b H,S,H,S: +1: 1/2, -1: 1/2.
Y6c  walker marginal after H,S,WRITE == marginal after H,S.  Y6d ACT(1),S on that marginal with bit fixed 0 and fixed 1 == walker final state of H,S,H,S.
Y7a  record bit started at 1: Y2b holds; Y2a holds with d_j flipped for that bit.
Y7a2 NON-record bit (used by ACT) started at 1: Y2b holds; Y2a unflipped holds; Y2a with record d flipped (counted how often it fails).
Y7b  record bit started in |+>: state identical to word without that WRITE; count cases where Y2a fails, Y2b fails.
Y7b2 NON-record bit in |+>: ACT(1), WRITE(1,[a=-1]), H, S vs ACT(1), H, S from (0,+1): does the WRITE change position weights?
Y7b3 instance: start (|0,+>+i|0,->)/sqrt2, bit |+>, word WRITE(1,[a=-1]), H: do Y2a and Y2b hold (i.e. Y2 not failing)?
CONV exact: 226/256 and 118/256 under alt H ordering.
"""
import sys, os, numpy as np
from fractions import Fraction as Fr
seed=int(sys.argv[1]); out=sys.argv[2]
fh=open(out,'x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); fh.write(s+'\n'); fh.flush()
rng=np.random.default_rng(seed)
TOL=1e-10
# ---------- exact part: Z[zeta8], H unnormalised ----------
def zmul(z,k):
    k%=8; z=list(z)
    for _ in range(k): z=[-z[3],z[0],z[1],z[2]]
    return tuple(z)
def zadd(a,b): return tuple(x+y for x,y in zip(a,b))
def zneg(a): return tuple(-x for x in a)
def zn(z):
    a0,a1,a2,a3=z; return (a0*a0+a1*a1+a2*a2+a3*a3, a0*a1+a1*a2+a2*a3-a0*a3)
def xrun(word,start,alt=False):
    st={start:(1,0,0,0)}; nh=0
    for op in word:
        new={}
        def put(k,v):
            new[k]=zadd(new.get(k,(0,0,0,0)),v)
        for (x,a,c),v in st.items():
            if op[0]=='M': put((x,a,c),zmul(v,-x))
            elif op[0]=='H':
                if not alt:
                    put((x,1,c),v); put((x,-1,c), v if a==1 else zneg(v))
                else:
                    put((x,-1,c),v); put((x,1,c), v if a==-1 else zneg(v))
            elif op[0]=='S': put((x+a,a,c),v)
            elif op[0]=='W': put((x,a,c^(op[2](x,a)<<(op[1]-1))),v)
            elif op[0]=='A': put((x,-a if (c>>(op[1]-1))&1 else a,c),v)
        if op[0]=='H': nh+=1
        st=new
    return st,nh
def xpos(st,nh):
    d={}
    for (x,a,c),v in st.items():
        r,s=zn(v); p=d.get(x,(0,0)); d[x]=(p[0]+r,p[1]+s)
    o={}
    for x,(r,s) in d.items():
        assert s==0,('irrational',x,r,s)
        if r: o[x]=Fr(r,2**nh)
    return o
T=[('M',),('H',),('S',)]
fx0=lambda x,a:int(x==0); fam=lambda x,a:int(a==-1)
for alt in (False,True):
    tag='alt' if alt else 'std'
    st,nh=xrun(T*8,(0,1,0),alt); p8=xpos(st,nh)
    P('C0' if not alt else 'CONV', tag,'TICK^8 origin weight =',p8.get(0,0),'= %s/256'%(p8.get(0,0)*256),'PASS' if p8.get(0,0)==Fr(226,256) else 'FAIL', 'sum',sum(p8.values()))
    st,nh=xrun(T*8+[('W',1,fx0)],(0,1,0),alt)
    w1=sum(Fr(zn(v)[0],2**nh) for (x,a,c),v in st.items() if c==1); s2=sum(zn(v)[1] for (x,a,c),v in st.items() if c==1)
    P('Y1b',tag,'weight c1=1 =',w1,'sqrt2part',s2,'pos equal TICK^8:',xpos(st,nh)==p8,'PASS' if (w1==Fr(226,256) and s2==0 and xpos(st,nh)==p8) else 'FAIL')
    st,nh=xrun(T*4+[('W',1,fx0)]+T*4,(0,1,0),alt); p=xpos(st,nh)
    P('Y3',tag,'origin weight =',p.get(0,0),'= %s/256'%(p.get(0,0)*256),'PASS' if p.get(0,0)==Fr(118,256) else 'FAIL','full',{k:str(v) for k,v in sorted(p.items())})
    st,nh=xrun(T*8,(0,-1,0),alt); P('INFO',tag,'TICK^8 from (0,-1) origin weight =',xpos(st,nh).get(0,0))
ok=0;tot=0
for a0 in (1,-1):
    for t in range(1,9):
        s1,n1=xrun((T+[('W',1,fam)])*t,(0,a0,0)); s2,n2=xrun(T*t,(0,a0,0)); tot+=1; ok+=xpos(s1,n1)==xpos(s2,n2)
P('Y5x exact t<=8 both basis starts: pass',ok,'of',tot)
# ---------- float part ----------
X=64; O=X//2
s2=np.sqrt(0.5)
def apply(v,op,V,alt=False):
    k=op[0]
    if k=='M': return v*np.exp(-1j*V)[:,None,None]
    if k=='H':
        n=np.empty_like(v)
        if not alt: n[:,0]=(v[:,0]+v[:,1])*s2; n[:,1]=(v[:,0]-v[:,1])*s2
        else: n[:,1]=(v[:,1]+v[:,0])*s2; n[:,0]=(v[:,1]-v[:,0])*s2
        return n
    if k=='S':
        n=np.empty_like(v); n[:,0]=np.roll(v[:,0],1,axis=0); n[:,1]=np.roll(v[:,1],-1,axis=0); return n
    if k=='W':
        B=v.shape[2]; perm=np.arange(B)^(1<<(op[1]-1)); n=v.copy(); f=op[2]; n[f]=v[f][:,perm]; return n
    if k=='A':
        B=v.shape[2]; n=v.copy(); cs=[c for c in range(B) if (c>>(op[1]-1))&1]
        n[:,0,cs]=v[:,1,cs]; n[:,1,cs]=v[:,0,cs]; return n
    if k=='P':
        n=v.copy(); n[op[1]!=bool(op[2])]=0; return n
    raise ValueError(k)
def run(ens,word,V,alt=False):
    """ens: list of unnormalised vectors (density operator = sum of projectors). 'N' = non-selective read."""
    for op in word:
        if op[0]=='N':
            ens=[apply(v,('P',op[1],d),V) for v in ens for d in (0,1)]
        else: ens=[apply(v,op,V,alt) for v in ens]
    return ens
def wts(ens): return sum(np.abs(v)**2 for v in ens)
def pos(ens): return wts(ens).sum(axis=(1,2))
def rho_w(ens):  # walker reduced density matrix
    return sum(np.einsum('ic,jc->ij',v.reshape(X*2,-1),v.reshape(X*2,-1).conj()) for v in ens)
def rand_walker(kind,width=4):
    def one():
        w=np.zeros((X,2),complex); w[O-width:O+width+1]=rng.normal(size=(2*width+1,2))+1j*rng.normal(size=(2*width+1,2)); return w/np.linalg.norm(w)
    if kind=='pure': return [one()]
    ps=rng.dirichlet(np.ones(3)); return [np.sqrt(p)*one() for p in ps]
def lift(ws,n,bits=None):
    B=2**n; o=[]
    for w in ws:
        v=np.zeros((X,2,B),complex)
        if bits is None: v[:,:,0]=w
        else: v[:]=w[:,:,None]*bits[None,None,:]
        o.append(v)
    return o
def randV(): return rng.uniform(-3,3,size=X)
def randf(): 
    m=rng.integers(0,4)
    if m==0: f=rng.integers(0,2,size=(X,2)).astype(bool)
    elif m==1: f=np.zeros((X,2),bool); f[:,1]=True         # [a=-1]
    elif m==2: f=np.zeros((X,2),bool); f[O+rng.integers(-2,3)]=True   # [x=x0]
    else: f=np.repeat(rng.integers(0,2,size=(X,1)).astype(bool),2,axis=1)
    return f
maxerr=0.0
def close(a,b):
    global maxerr
    e=float(np.max(np.abs(a-b))); 
    if e<TOL: maxerr=max(maxerr,e)
    return e<TOL
# Y1a / Y1a2
for name,ops in (('Y1a','MHS'),('Y1a2','MHSA')):
    ok=tot=0
    for i in range(60):
        n=int(rng.integers(0,3)) if name=='Y1a' else int(rng.integers(1,3))
        V=randV(); L=int(rng.integers(1,13))
        word=[]
        for _ in range(L):
            o=ops[rng.integers(0,len(ops))]
            word.append(('A',int(rng.integers(1,n+1))) if o=='A' else (o,))
        if name=='Y1a2' and not any(o[0]=='A' for o in word): word.append(('A',1))
        ws=rand_walker('pure' if i%2 else 'mixed')
        e=run(lift(ws,n),word,V); e0=run(lift(ws,0),[o for o in word if o[0]!='A'],V)
        w=wts(e); tot+=1
        ok+= (np.abs(w[:,:,1:]).sum()==0) and close(pos(e),pos(e0))
    P(name,'cases',tot,'qualify',tot,'pass',ok)
# Y2 machinery
def make_case(K,n_other,special=None):
    n=K+n_other; recbits=list(range(1,K+1)); other=list(range(K+1,n+1))
    L=int(rng.integers(3,16)); word=[]
    for _ in range(L):
        ch=rng.integers(0,5 if other else 3)
        if ch<3: word.append(('MHS'[ch],))
        elif ch==3: word.append(('W',int(rng.choice(other)),randf()))
        else: word.append(('A',int(rng.choice(other))))
    fs=[randf() for _ in recbits]
    if special=='samepred': fs=[fs[0]]*K
    if special=='first': places=[0]*K
    elif special=='sameplace': places=[int(rng.integers(0,len(word)+1))]*K
    else: places=sorted(int(rng.integers(0,len(word)+1)) for _ in recbits)
    for j,pl,f in sorted(zip(recbits,places,fs),key=lambda t:-t[1]): word.insert(pl,('R',j,f))
    return n,recbits,other,word
def hyp_ok(word,recbits):
    for j in recbits:
        if sum(1 for o in word if o[0] in('W','A','R') and o[1]==j)!=1: return False
    return True
def y2check(ens0,n,recbits,word,V,flip=()):
    """returns (a_ok,b_ok). flip: record bits whose d is replaced by d xor 1."""
    real=[('W',o[1],o[2]) if o[0]=='R' else o for o in word]
    act=wts(run(ens0,real,V))
    nons=[('N',o[2]) if o[0]=='R' else o for o in word]
    b_ok=close(act.sum(axis=(1,2)),pos(run(ens0,nons,V)))
    B=2**n; K=len(recbits); rm=sum(1<<(j-1) for j in recbits); a_ok=True
    rest=[c for c in range(B) if c&rm==0]
    for dcode in range(2**K):
        d={j:(dcode>>i)&1 for i,j in enumerate(recbits)}
        proj=[('P',o[2],d[o[1]]^(1 if o[1] in flip else 0)) if o[0]=='R' else o for o in word]
        pw=wts(run(ens0,proj,V))
        # sum projected run over record bits -> walker and remaining bits
        red=np.zeros((X,2,len(rest)))
        for c in range(B): red[:,:,rest.index(c&~rm)]+=pw[:,:,c]
        dm=sum(d[j]<<(j-1) for j in recbits)
        a_ok&=close(act[:,:,[c|dm for c in rest]],red)
    return a_ok,b_ok
for special in (None,'samepred','sameplace','first'):
    tot=q=A=Bk=0; twice=0
    for i in range(60):
        K=int(rng.integers(1,4)); no=int(rng.integers(0,2)) if K==3 else int(rng.integers(0,3))
        n,rec,oth,word=make_case(K,no,special); V=randV(); tot+=1
        if not hyp_ok(word,rec): continue
        q+=1; twice+= any(sum(1 for o in word if o[0]=='W' and o[1]==j)>=2 for j in oth)
        a,b=y2check(lift(rand_walker('pure' if i%2 else 'mixed',3),n),n,rec,word,V); A+=a; Bk+=b
    P('Y2',special,'cases',tot,'qualify',q,'with a non-record bit written twice',twice,'Y2a pass',A,'Y2b pass',Bk)
# Y4
def conv(b,r): return np.convolve(r,b,mode='same') if len(b)%2 else None
def binom(t):
    b=np.zeros(2*t+1); 
    from math import comb
    for k in range(t+1): b[2*k]=comb(t,k)/2**t
    return b
fA=np.zeros((X,2),bool); fA[:,1]=True
for alt in (False,True):
    tot=ok=neq1=neqall=rn=oksign=0
    for i in range(40):
        ws=rand_walker('pure' if i%2 else 'mixed',3); V=[np.zeros(X),np.pi*(np.arange(X)-O)/4,randV()][i%3]
        rho=sum(np.einsum('xa,xb->xab',w,w.conj()) for w in ws); qd=(rho[:,0,0]+rho[:,1,1]).real; r=2*rho[:,0,1].real
        rn+= np.abs(r).max()>1e-6
        for t in range(1,7):
            word=[]
            for k in range(1,t+1):
                word+=T
                if k<t: word.append(('W',k,fA))
            p=pos(run(lift(ws,t-1),word,V,alt))
            cnt=np.convolve(qd,binom(t),mode='same'); br=np.convolve(r,binom(t-1),mode='same')
            form=cnt+(np.roll(br,1)-np.roll(br,-1))/2; form2=cnt-(np.roll(br,1)-np.roll(br,-1))/2
            tot+=1; ok+=close(p,form); oksign+=close(p,form2)
            d=np.abs(p-cnt).max()>1e-6
            if t==1: neq1+=d
            neqall+=d
    P('Y4','alt' if alt else 'std','cases',tot,'starts',40,'starts with r!=0',rn,'formula pass',ok,'opposite-sign formula pass',oksign,'t=1 differs from count',neq1,'of 40; (start,t) differing from count',neqall,'of',tot)
# Y5
fam_=fA
def single(kind):
    w=np.zeros((X,2),complex)
    if kind==0: w[O,0]=1; return [w]
    if kind==1: w[O,1]=1; return [w]
    if kind==2: w[O]=rng.normal(size=2)+1j*rng.normal(size=2); return [w/np.linalg.norm(w)]
    a=single(2)[0]; b=single(2)[0]; return [np.sqrt(.3)*a,np.sqrt(.7)*b]
tot=ok=0
for i in range(24):
    ws=single(i%4); V=randV() if i%2 else (np.arange(X)-O)**2*0.37
    for t in range(1,13):
        tot+=1; ok+=close(pos(run(lift(ws,1),(T+[('W',1,fam_)])*t,V)),pos(run(lift(ws,0),T*t,V)))
P('Y5 cases',tot,'qualify (single-site start)',tot,'pass',ok)
tot=ok=0
for i in range(10):
    ws=rand_walker('pure',1); V=randV()
    for t in range(2,6):
        tot+=1; ok+=close(pos(run(lift(ws,1),(T+[('W',1,fam_)])*t,V)),pos(run(lift(ws,0),T*t,V)))
P('Y5multi (hypothesis NOT met: three-site starts; not claimed) cases',tot,'equal',ok)
# Y6
V0=np.zeros(X)
a=np.zeros((X,2),complex); a[O-1,0]=1; a=apply(a[:,:,None],('H',),V0)[:,:,0]
b=np.zeros((X,2),complex); b[O+1,1]=1; b=apply(b[:,:,None],('H',),V0)[:,:,0]
ws=[np.sqrt(.5)*a,np.sqrt(.5)*b]
w1=[('H',),('S',),('W',1,fA),('A',1),('S',)]
p1=pos(run(lift(ws,1),w1,V0)); P('Y6a first word weights',{int(x-O):round(float(p1[x]),12) for x in np.nonzero(p1>1e-12)[0]},'PASS' if abs(p1[O+1]-1)<TOL else 'FAIL')
e2=run(lift(ws,0),[('H',),('S',),('H',),('S',)],V0); p2=pos(e2)
P('Y6b H,S,H,S weights',{int(x-O):round(float(p2[x]),12) for x in np.nonzero(p2>1e-12)[0]},'PASS' if abs(p2[O+1]-.5)<TOL and abs(p2[O-1]-.5)<TOL else 'FAIL')
m3=rho_w(run(lift(ws,1),w1[:3],V0)); m2=rho_w(run(lift(ws,0),w1[:2],V0))
P('Y6c marginal after H,S,WRITE == marginal after H,S:', 'PASS' if close(m3,m2) else 'FAIL')
# marginal m2 as ensemble: eigen-decompose
ev,U=np.linalg.eigh(m2); ensm=[np.sqrt(l)*U[:,k].reshape(X,2) for k,l in enumerate(ev) if l>1e-13]
fin=rho_w(e2)
for bit in (0,1):
    bv=np.array([1.,0.]) if bit==0 else np.array([0.,1.])
    f_=rho_w(run(lift(ensm,1,bv),[('A',1),('S',)],V0))
    P('Y6d bit fixed',bit,': ACT(1),S on marginal == walker final state of H,S,H,S:','PASS' if close(f_,fin) else 'FAIL')
for alt in (True,):
    aa=np.zeros((X,2,1),complex); aa[O-1,0]=1; aa=apply(aa,('H',),V0,True); bb=np.zeros((X,2,1),complex); bb[O+1,1]=1; bb=apply(bb,('H',),V0,True)
    e=[np.sqrt(.5)*np.concatenate([aa,0*aa],axis=2),np.sqrt(.5)*np.concatenate([bb,0*bb],axis=2)]
    p=pos(run(e,w1,V0,True)); P('Y6a alt-H weights',{int(x-O):round(float(p[x]),12) for x in np.nonzero(p>1e-12)[0]})
# Y7
plus=np.array([s2,s2])
def bitvec(n,spec):
    v=np.array([1.0])
    for j in range(1,n+1):
        s=spec.get(j,'0'); b={'0':np.array([1.,0]),'1':np.array([0.,1]),'+':plus}[s]; v=np.kron(b,v)  # bit j -> position j-1
    return v
tot=q=A=Bk=Aun=0
for i in range(60):
    K=int(rng.integers(1,4)); no=int(rng.integers(0,2)); n,rec,oth,word=make_case(K,no); V=randV(); tot+=1
    if not hyp_ok(word,rec): continue
    q+=1; j=int(rng.choice(rec)); ens=lift(rand_walker('pure' if i%2 else 'mixed',3),n,bitvec(n,{j:'1'}))
    a,b=y2check(ens,n,rec,word,V,flip=(j,)); A+=a; Bk+=b; Aun+=y2check(ens,n,rec,word,V)[0]
P('Y7a record bit at 1: cases',tot,'qualify',q,'Y2b pass',Bk,'Y2a with d flipped pass',A,'Y2a unflipped pass',Aun)
tot=q=A=Bk=Afl=0
for i in range(60):
    K=int(rng.integers(1,3)); n,rec,oth,word=make_case(K,1); V=randV(); tot+=1
    if not hyp_ok(word,rec) or not any(o[0]=='A' for o in word): continue
    q+=1; ens=lift(rand_walker('pure' if i%2 else 'mixed',3),n,bitvec(n,{oth[0]:'1'}))
    a,b=y2check(ens,n,rec,word,V); A+=a; Bk+=b; Afl+=y2check(ens,n,rec,word,V,flip=tuple(rec))[0]
P('Y7a2 NON-record bit (used by ACT) at 1: cases',tot,'qualify',q,'Y2b pass',Bk,'Y2a unflipped pass',A,'Y2a with record d flipped pass',Afl)
tot=q=same=A=Bk=0
for i in range(60):
    K=int(rng.integers(1,3)); n,rec,oth,word=make_case(K,int(rng.integers(0,2))); V=randV(); tot+=1
    if not hyp_ok(word,rec): continue
    q+=1; j=int(rng.choice(rec)); ens=lift(rand_walker('pure',3),n,bitvec(n,{j:'+'}))
    real=[('W',o[1],o[2]) if o[0]=='R' else o for o in word]; wo=[o for o in real if not(o[0]=='W' and o[1]==j)]
    same+=close(run(ens,real,V)[0],run(ens,wo,V)[0])
    a,b=y2check(ens,n,rec,word,V); A+=a; Bk+=b
P('Y7b record bit in |+>: cases',tot,'qualify',q,'state unchanged by the WRITE',same,'Y2a HOLDS in',A,'Y2b HOLDS in',Bk)
w=np.zeros((X,2),complex); w[O,0]=1; ens=lift([w],1,plus)
pa=pos(run(ens,[('A',1),('W',1,fA),('H',),('S',)],V0)); pb=pos(run(ens,[('A',1),('H',),('S',)],V0))
P('Y7b2 non-record bit in |+>, from (0,+1): ACT(1),WRITE(1,[a=-1]),H,S weights',{int(x-O):round(float(pa[x]),12) for x in np.nonzero(pa>1e-12)[0]},'; without the WRITE',{int(x-O):round(float(pb[x]),12) for x in np.nonzero(pb>1e-12)[0]},'; WRITE changes something:',not close(pa,pb))
w=np.zeros((X,2),complex); w[O,0]=s2; w[O,1]=1j*s2; ens=lift([w],1,plus)
a,b=y2check(ens,1,[1],[('R',1,fA),('H',)],V0)
P('Y7b3 start (|0,+>+i|0,->)/sqrt2, bit |+>, word WRITE(1,[a=-1]),H: Y2a holds',bool(a),'Y2b holds',bool(b))
P('max float error among passing comparisons',maxerr,'tolerance',TOL)
P('seed',seed,'argv',sys.argv)
fh.close()
