"""Challenger program for the two-factor clock statement. PREDICATES FIXED BEFORE FIRST RUN.
Exact part: Gaussian-integer factors, python-int arithmetic (object arrays), no float decides.
P1  (C1) A*A == 2*delta*I exactly, all equal-d pairs in catalogue, m=1..5.
P1x (info) for a d1!=d2 pair A*A is NOT scalar (expected; shows d1=d2 is used).
P2  (C2) start clock (0,0): for all pairs, all starts (x1,x2), m=1..5, n=0..m, every W_s has rank<=1.
P2b same with start clock (1,0).
P3  (C3) at n=m+1, start (0,0): count instances (pair,start,m) where independence HOLDS; list by pair.
    Prediction before run: fails generically, holds for 1x1 factors and diagonal factors; unsure for permutations/Hadamards.
P3b same with start clock (1,0).
P4  (C4) for n<=m, weight at clock state (i,j)/(2delta)^n is the same for every pair and start (exact rationals).
P4a with m>n: sum over i gives, for k=0..n: n=3 -> (1/8,1/8,5/8,1/8); n=4 -> (1/16,1/8,1/8,5/8,1/16).
P4b with m==n: "sum over i at each j gives the law of k" (n+1 values).  Prediction: FAILS as worded (k=0 and k=m share j=0).
P4c start clock (1,0): law equals the (0,0) law (prediction: fails, mirrored).
P5  Hadamard walk on line, coin H=[[1,1],[1,-1]]/sqrt2 then shift, sharp start; four conventions
    (start coin 0/1) x (coin0 moves +1 / coin0 moves -1); position x=2k-n. Report which equal clock law, n=1..6.
P6  random complex factors (sqrt(delta)*Haar-ish unitary via QR, sizes 1..4, seed 20261211), float:
    C1 residual, C2 max relative minor for n<=m, C3 min relative minor at n=m+1.
    rel minor = max|W_ab W_xy - W_ay W_xb| / max(W)^2. Tolerance 1e-9: basis = double rounding ~1e-15 times
    <=~1e3 operations; I report the observed max among n<=m and min at n=m+1 so the separation is measured, not assumed.
"""
import numpy as np, itertools, sys, json
from fractions import Fraction as Fr
out=open('results.txt','x')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n'); out.flush()
I=1j
def G(M): return np.array(M,dtype=complex)
H2=G([[1,1],[1,-1]]); Y2=G([[1,I],[I,1]])
cat={ # name:(matrix,d)
 '1x1[1]':(G([[1]]),1),'1x1[i]':(G([[I]]),1),
 'perm3cyc':(G([[0,0,1],[1,0,0],[0,1,0]]),1),
 'perm4cyc':(G(np.roll(np.eye(4),1,axis=0)),1),
 'swap2':(G([[0,1],[1,0]]),1),
 'diag(1,i)':(G([[1,0],[0,I]]),1),
 'monomial3':(G([[0,0,I],[1,0,0],[0,-1,0]]),1),
 'H2':(H2,2),'Y2':(Y2,2),'H2*swapphase':(H2@G([[0,I],[1,0]]),2),
 'diag(1+i,1-i)':(G([[1+I,0],[0,1-I]]),2),
 'H4':(np.kron(H2,H2),4),'F4':(G([[I**(a*b) for b in range(4)] for a in range(4)]),4),
 'H2xY2':(np.kron(H2,Y2),4),'F4*cyc':(G([[I**(a*b) for b in range(4)] for a in range(4)])@G(np.roll(np.eye(4),1,axis=0)),4),
 '2*I2':(2*np.eye(2,dtype=complex),4),
}
for k,(M,d) in cat.items(): assert np.array_equal(M.conj().T@M, d*np.eye(len(M))),k
def toobj(M):
    r=np.empty(M.shape,dtype=object); i_=np.empty(M.shape,dtype=object)
    for idx in np.ndindex(M.shape): r[idx]=int(round(M[idx].real)); i_[idx]=int(round(M[idx].imag))
    return r,i_
def T12(m):
    T1=np.zeros((2*m,2*m)); T2=np.zeros((2*m,2*m)); ix=lambda i,j:i*m+j
    for i in range(2):
        for j in range(m):
            T1[ix(0,(j+1)%m),ix(i,j)]=1; T2[ix(1,j),ix(i,j)]=1 if i==0 else -1
    return T1,T2
def bigA(A1,A2,m):
    T1,T2=T12(m); n1,n2=len(A1),len(A2)
    return np.kron(np.kron(A1,np.eye(n2)),T1)+np.kron(np.kron(np.eye(n1),A2),T2)
def step(vr,vi,A1,A2,m,exact):
    # v[x1,x2,i,j]; exact: (re,im) object arrays ; else complex in vr
    def ap(M,v,ax):
        return np.moveaxis(np.tensordot(M,v,axes=([1],[ax])),0,ax)
    def cm(A,vr,vi,ax):
        if exact:
            Ar,Ai=A; return ap(Ar,vr,ax)-ap(Ai,vi,ax), ap(Ar,vi,ax)+ap(Ai,vr,ax)
        return ap(A,vr,ax),None
    ar,ai=cm(A1,vr,vi,0); br,bi=cm(A2,vr,vi,1)
    def clock(ar,br):
        if ar is None: return None
        new=np.zeros_like(ar)
        if exact: new[...]=0
        # T1: (i,j)->(0,j+1); T2: (0,j)->+(1,j),(1,j)->-(1,j)
        new[:,:,0,:]=np.roll(ar[:,:,0,:]+ar[:,:,1,:],1,axis=2)
        new[:,:,1,:]=new[:,:,1,:]+br[:,:,0,:]-br[:,:,1,:]
        return new
    return clock(ar,br),clock(ai,bi)
def run(A1,A2,m,x1,x2,i0,nmax,exact):
    n1,n2=(len(A1[0]),len(A2[0])) if exact else (len(A1),len(A2))
    if exact:
        vr=np.empty((n1,n2,2,m),dtype=object); vr[...]=0; vi=vr.copy(); vr[x1,x2,i0,0]=1
    else:
        vr=np.zeros((n1,n2,2,m),dtype=complex); vr[x1,x2,i0,0]=1; vi=None
    Ws=[]
    for n in range(nmax+1):
        Ws.append(vr*vr+vi*vi if exact else np.abs(vr)**2)
        vr,vi=step(vr,vi,A1,A2,m,exact)
    return Ws
def rank1_exact(W):
    nz=[idx for idx in np.ndindex(W.shape) if W[idx]!=0]
    if not nz: return True
    a,b=nz[0]
    return all(W[x,y]*W[a,b]==W[x,b]*W[a,y] for x,y in np.ndindex(W.shape))
def relminor(W):
    mx=W.max()
    if mx==0: return 0.0
    r=0.0
    for a,b in np.ndindex(W.shape):
        r=max(r,np.abs(W*W[a,b]-np.outer(W[:,b],W[a,:])).max())
    return r/mx**2
names=list(cat); pairs=[(a,b) for a in names for b in names if cat[a][1]==cat[b][1]]
P('catalogue',len(names),'equal-d ordered pairs',len(pairs))
MS=[1,2,3,4,5]
# P1
ok=tot=0
for a,b in pairs:
    for m in MS:
        A=bigA(cat[a][0],cat[b][0],m); tot+=1
        ok+= np.array_equal(A.conj().T@A, 2*cat[a][1]*np.eye(len(A)))  # small ints in float: exact
P('P1',ok,'/',tot)
A=bigA(cat['H2'][0],cat['swap2'][0],3); AA=A.conj().T@A
P('P1x d1=2,d2=1 scalar?',bool(np.allclose(AA,AA[0,0]*np.eye(len(A)))),'diag values',sorted(set(np.round(np.diag(AA).real,6))),'offdiag max',float(np.abs(AA-np.diag(np.diag(AA))).max()))
# P2,P2b,P3,P3b,P4
E={k:toobj(M) for k,(M,d) in cat.items()}
for i0,tag in [(0,''),(1,'b')]:
    ok2=tot2=0; fails2=[]; hold3={}; tot3={}; laws={}; p4ok=p4tot=0
    for a,b in pairs:
        d=cat[a][1]; n1,n2=len(cat[a][0]),len(cat[b][0])
        for m in MS:
            for x1 in range(n1):
                for x2 in range(n2):
                    Ws=run(E[a],E[b],m,x1,x2,i0,m+1,True)
                    for n in range(m+1):
                        for i in range(2):
                            for j in range(m):
                                tot2+=1; r=rank1_exact(Ws[n][:,:,i,j]); ok2+=r
                                if not r and len(fails2)<5: fails2.append((a,b,m,x1,x2,n,i,j))
                        law=tuple(Fr(int(Ws[n][:,:,i,j].sum()),(2*d)**n) for i in range(2) for j in range(m))
                        p4tot+=1
                        if (m,n) not in laws: laws[(m,n)]=law
                        p4ok+= laws[(m,n)]==law
                    h=all(rank1_exact(Ws[m+1][:,:,i,j]) for i in range(2) for j in range(m))
                    key=(a,b); tot3[key]=tot3.get(key,0)+1; hold3[key]=hold3.get(key,0)+h
    P('P2'+tag,ok2,'/',tot2,'first fails',fails2)
    P('P4'+(' start(1,0)' if i0 else ''),'factor/start-independent clock weights:',p4ok,'/',p4tot)
    P('P3'+tag,'instances independent at n=m+1:',sum(hold3.values()),'/',sum(tot3.values()))
    full=[k for k in tot3 if hold3[k]==tot3[k]]; part=[(k,hold3[k],tot3[k]) for k in tot3 if 0<hold3[k]<tot3[k]]; none=[k for k in tot3 if hold3[k]==0]
    P('  pairs always independent (%d):'%len(full),full)
    P('  pairs sometimes (%d):'%len(part),part)
    P('  pairs never (%d):'%len(none),none)
    for (m,n),law in sorted(laws.items()):
        if n<=m: P('  law start i0=%d m=%d n=%d (i=0 j=0..m-1 | i=1 j=0..m-1):'%(i0,m,n),[str(x) for x in law[:m]],[str(x) for x in law[m:]],' sum over i by j:',[str(law[j]+law[m+j]) for j in range(m)])
    if i0==0: laws0=laws
    else: laws1=laws
want={3:[Fr(1,8),Fr(1,8),Fr(5,8),Fr(1,8)],4:[Fr(1,16),Fr(1,8),Fr(1,8),Fr(5,8),Fr(1,16)]}
for n in (3,4):
    l=laws0[(5,n)]; byk=[l[j]+l[5+j] for j in range(n+1)]
    P('P4a n=%d m=5 law k=0..n'%n,[str(x) for x in byk],'PASS' if byk==want[n] else 'FAIL')
    l=laws0[(n,n)]; byj=[l[j]+l[n+j] for j in range(n)]
    P('P4b n=m=%d sum over i by j'%n,[str(x) for x in byj],'PASS' if byj==want[n] else 'FAIL (n values, not n+1; j=0 merges k=0,k=m)')
    l=laws1[(5,n)]; byk1=[l[j]+l[5+j] for j in range(n+1)]
    P('P4c n=%d start(1,0) law'%n,[str(x) for x in byk1],'PASS' if byk1==want[n] else 'FAIL', 'mirror of (0,0) law?',byk1==want[n][::-1])
# P5 Hadamard
def clocklaw(n,i0):
    m=n+1; a={(i0,0):1}
    for _ in range(n):
        b={}
        for (i,k),v in a.items():
            b[(0,k+1)]=b.get((0,k+1),0)+v
            b[(1,k)]=b.get((1,k),0)+(v if i==0 else -v)
        a=b
    return [Fr(sum(v*v for (i,k),v in a.items() if k==kk),2**n) for kk in range(n+1)]
def had(n,c0,dir0):
    a={(c0,0):1}
    for _ in range(n):
        b={}
        for (c,x),v in a.items():
            for c2 in (0,1):
                amp=v*(-1 if (c==1 and c2==1) else 1); x2=x+(dir0 if c2==0 else -dir0)
                b[(c2,x2)]=b.get((c2,x2),0)+amp
        a=b
    return [Fr(sum(v*v for (c,x),v in a.items() if x==2*kk-n),2**n) for kk in range(n+1)]
for c0 in (0,1):
    for dir0 in (1,-1):
        res=[had(n,c0,dir0)==clocklaw(n,0) for n in range(1,7)]
        res1=[had(n,c0,dir0)==clocklaw(n,1) for n in range(1,7)]
        P('P5 Hadamard start coin %d, coin0 moves %+d, x=2k-n: equals clock(0,0) law n=1..6:'%(c0,dir0),res,' equals clock(1,0) law:',res1)
P('   clock law n=5',[str(x) for x in clocklaw(5,0)],'n=6',[str(x) for x in clocklaw(6,0)])
# P6 random
rng=np.random.default_rng(20261211)
def ru(n,delta):
    Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Q,R=np.linalg.qr(Z); return np.sqrt(delta)*Q*(np.diag(R)/np.abs(np.diag(R)))
c1=0;mx2=0;mn3=1e9;cnt=0;n3=0;mn3_no1=1e9
for t in range(200):
    n1,n2=rng.integers(1,5),rng.integers(1,5); delta=float(rng.uniform(0.3,3)); m=int(rng.integers(1,6))
    A1,A2=ru(n1,delta),ru(n2,delta); A=bigA(A1,A2,m)
    c1=max(c1,np.abs(A.conj().T@A-2*delta*np.eye(len(A))).max()/(2*delta))
    x1,x2,i0=int(rng.integers(n1)),int(rng.integers(n2)),int(rng.integers(2))
    Ws=run(A1,A2,m,x1,x2,i0,m+1,False); cnt+=1
    for n in range(m+1): mx2=max(mx2,max(relminor(Ws[n][:,:,i,j]) for i in range(2) for j in range(m)))
    r3=max(relminor(Ws[m+1][:,:,i,j]) for i in range(2) for j in range(m))
    if n1>1 and n2>1: mn3_no1=min(mn3_no1,r3); n3+=1
    mn3=min(mn3,r3)
P('P6 random trials',cnt,'C1 max rel residual',c1,'| C2 max rel minor n<=m',mx2,'PASS' if mx2<1e-9 else 'FAIL','| C3 min rel minor at n=m+1 over all',mn3,'; over the',n3,'trials with both sizes>=2:',mn3_no1)
