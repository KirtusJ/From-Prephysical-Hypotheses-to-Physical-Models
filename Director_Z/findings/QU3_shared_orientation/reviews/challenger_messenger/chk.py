"""Challenger check of NOTE.md (Prop 3, Thm 4, Cor 5, Thm 6). Usage: python3 chk.py OUTFILE   (seed 20261224)
Predicates, fixed before the first run. PASS means the note's statement (or my stated prediction, marked *) holds.
A1 control: Pr(e1)=(1-tr rX)/2 for random real states r and orthogonal involutions X (1e-12).
B1 Prop 3: for random orthogonal U1,U2 without eigenvalue +-1 (tested per instance, count reported), branch operators from
   explicit tick simulation equal the formula, commute with J1,J2,K; pair and solo probabilities as stated, random real density (1e-9).
B2 Thm 4 independence: the joint law of 5 passes (solo1,solo2,pair,solo1,pair) with final reading of K, random superposed state,
   equals the mixture over (theta,theta',K) of independent Bernoullis (1e-9).
C1 Thm 4 bound: exact error <= 6exp(-r s^2/18), theta grid (s=sin sin' as computed), both K, r in {1,2,5,10,20,40,75,100}.
   Count of instances and of those with bound<1 reported.
C2 Cor 5, n=3 planes, r=1: explicit orthogonal V (5 messengers) commutes with UUU x 1; agreement of outputs 1,2 from a product
   state equals the mixture value; same for non-flat 4-dim parts, commutation only via r=1 block operators (reported by C2b).
C3 second-signing ring, N=3..40: min sin^2(theta) = 1/2 within 1e-12 for each N; no eigenvalue +-1.
C4 P6: worst pair error over N=3..40, r=75, rounds to 1.7e-4.
C5 P7: three walkers N=3, r=100: some natural reading (vertex start / worst theta triple) gives 3.2e-6 to two digits.
D1 Thm 6 rebuilt from the table: 1280x1280 integer A, entries 0,+-1, 32 nonzero per row and column, A^T A=32.
D2 (1-K12) A^10 restricted to stage 0, messengers (0,0), all 8 part basis states, is exactly the zero integer matrix.
D3 after tick 6 p_a=1 iff K12=+1, p_b=1 iff K13=+1, exactly.
D4 ten-tick map on stage 0, all 128 states, commutes exactly with the free step of the parts.
D5 without routing the K12=-1 weight is 1/2 for every real PRODUCT input (20 random) -- and D5b for every real input.
D6 path of ONE messenger copied between visits gives 3/8: D6a messenger a, D6b messenger b. D7 both copied: 1/2.
D8 "three parts are the least number": no TWO-part signed digraph made of the same gates has the Thm 6 property.
   Tested on: ticks 1-6 as in the table with messenger a, tick 7 part 2 takes S if p_a=0 else U, tick 8 idle/free.
D9 persistence: K12=-1 weight stays 0 at steps 20,30,40 of the same fixed step (vertex start).
D10 the property also holds when the start stage is 1..9 (ten steps, vertex start).
D11 no reflection acts on a part: the part operator used while waiting has determinant +1 and commutes with J.
D12 Prop 1(d) hypothesis holds for the stage register: no difference of two eigenphases of the Z_10 shift equals 2jc, j=1,2, c=pi/4.
"""
import sys,os,itertools,math
from fractions import Fraction as F
import numpy as np
from scipy.stats import binom
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
fh=open(out,"x"); rng=np.random.default_rng(20261224)
def rep(n,ok,*x):
    s=f"{n} {'PASS' if ok else 'FAIL'} "+" ".join(map(str,x)); print(s,flush=True); fh.write(s+"\n"); fh.flush()
def kr(*m):
    r=np.eye(1,dtype=m[0].dtype)
    for a in m: r=np.kron(r,a)
    return r
def orth(n): return np.linalg.qr(rng.normal(size=(n,n)))[0]
def dens(n):
    g=rng.normal(size=(n,n)); r=g@g.T; return r/np.trace(r)
I2=np.eye(2); H=np.array([[1,1],[1,-1]])/2**.5
# A1
w=0
for t in range(200):
    n=int(rng.integers(2,7)); q=orth(n); X=q@np.diag(rng.choice([-1,1],n))@q.T; r=dens(n)
    M=(np.eye(n)-X)/2; w=max(w,abs(np.trace(M@r@M.T)-(1-np.trace(r@X))/2))
rep("A1",w<1e-12,w)
# B
def randU(m):
    th=rng.uniform(.1,math.pi-.1,m); q=orth(2*m); D=np.zeros((2*m,2*m)); J=D.copy(); C=D.copy()
    for i,t in enumerate(th):
        s=slice(2*i,2*i+2); D[s,s]=[[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]]; J[s,s]=[[0,-1],[1,0]]
    P=[]
    for i in range(m):
        p=np.zeros((2*m,2*m)); p[2*i,2*i]=p[2*i+1,2*i+1]=1; P.append(q@p@q.T)
    return q@D@q.T,q@J@q.T,th,P
w=0;qual=0
for t in range(100):
    m1,m2=rng.integers(1,4,2); U1,J1,a,PA=randU(m1); U2,J2,b,PB=randU(m2)
    if min(abs(np.abs(np.linalg.eigvals(u)**2-1)).min()+0*0 if 0 else abs(np.linalg.eigvals(u)**2-1).min() for u in(U1,U2))<1e-6: continue
    qual+=1; n1,n2=2*m1,2*m2; A=np.kron(U1,np.eye(n2)); B=np.kron(np.eye(n1),U2); K=-np.kron(J1,J2); I=np.eye(n1*n2)
    e0,e1=np.diag([1.,0]),np.diag([0,1.])
    T1=np.kron(e0,A@B)+np.kron(e1,B); T2=np.kron(e0,A@B)+np.kron(e1,A); HH=np.kron(H,I)
    G=(HH@T2@T1@HH)[:, :n1*n2]; g=[G[:n1*n2],G[n1*n2:]]
    G=(HH@T1@HH)[:, :n1*n2]; h=[G[:n1*n2],G[n1*n2:]]
    for k,sg in((0,1),(1,-1)):
        w=max(w,abs(g[k]-.5*(I+sg*A.T@B.T)@A@A@B@B).max())
        for Z in(np.kron(J1,np.eye(n2)),np.kron(np.eye(n1),J2),K): w=max(w,abs(g[k]@Z-Z@g[k]).max())
    r=dens(n1*n2); mix=mx1=0
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            for s in(1,-1):
                pr=np.trace(np.kron(PA[i],PB[j])@(I+s*K)/2@r); mix+=pr*(1-math.cos(x+s*y))/2; mx1+=pr*(1-math.cos(x))/2
    w=max(w,abs(np.trace(g[1]@r@g[1].T)-mix),abs(np.trace(h[1]@r@h[1].T)-mx1))
    if t<20:
        T3=np.kron(e0,A@B)+np.kron(e1,A); G=(HH@T3@HH)[:, :n1*n2]; h2=[G[:n1*n2],G[n1*n2:]]
        v=rng.normal(size=n1*n2); v/=np.linalg.norm(v); w2=0
        for o in itertools.product((0,1),repeat=5):
            u=v
            for f,k in zip((h,h2,g,h,g),o): u=f[k]@u
            for s in(1,-1):
                p=np.linalg.norm((I+s*K)/2@u)**2; q=0
                for i,x in enumerate(a):
                    for j,y in enumerate(b):
                        pr=v@np.kron(PA[i],PB[j])@(I+s*K)/2@v; ps=[(1-math.cos(z))/2 for z in(x,y,x+s*y,x,x+s*y)]
                        for z,k in zip(ps,o): pr*=z if k else 1-z
                        q+=pr
                w2=max(w2,abs(p-q))
        globals()['W2']=max(globals().get('W2',0),w2)
rep("B1",w<1e-9,"qualifying",qual,"of 100, max dev",w); rep("B2",W2<1e-9,"20 states",W2)
# C
def err(r,x,y,K):
    k=np.arange(r+1); 
    P=lambda c:binom.pmf(k,r,(1-c)/2)
    # exact tie handling: chat12<c1c2  <=> r(r-2k)<(r-2k1)(r-2k2)
    pr=np.multiply.outer(r-2*k,r-2*k).ravel(); W=np.multiply.outer(P(math.cos(x)),P(math.cos(y))).ravel()
    c12=math.cos(x+K*y); pm=P(c12); lhs=r*(r-2*k)
    cum=np.append(0,np.cumsum(pm[::-1])) # lhs ascending order
    less=cum[np.searchsorted(lhs[::-1],pr,'left')]
    p=(W*less).sum(); return 1-p if K==1 else p
cnt=nt=bad=0;tight=0
g=np.linspace(.05,math.pi-.05,25)
for r in(1,2,5,10,20,40,75,100):
    for x in g:
        for y in g:
            s=math.sin(x)*math.sin(y); bd=6*math.exp(-r*s*s/18)
            for K in(1,-1):
                e=err(r,x,y,K); cnt+=1; nt+=bd<1; bad+=e>bd+1e-12; tight=max(tight,e/bd)
rep("C1",bad==0,"instances",cnt,"with bound<1",nt,"max err/bound",tight)
# C2 explicit n=3,r=1
cs,sn=math.cos(1.),math.sin(1.); U=np.array([[cs,-sn],[sn,cs]])
def onpart(j,M): 
    l=[I2]*3; l[j]=M; return kr(*l)
UU=[onpart(j,U) for j in range(3)]; free=UU[0]@UU[1]@UU[2]
def msg(k,M0,M1): # messenger k of 5 controls
    a=[I2]*5;b=[I2]*5; a[k]=np.diag([1.,0]); b[k]=np.diag([0,1.]); return np.kron(M0,kr(*a))+np.kron(M1,kr(*b))
def coin(k): a=[I2]*5; a[k]=H; return np.kron(np.eye(8),kr(*a))
V=np.eye(256)
for k,parts in enumerate([(0,),(1,),(2,),(0,1),(0,2)]):
    V=coin(k)@V
    for j in parts: V=msg(k,free,free@UU[j].T)@V
    V=coin(k)@V
def swap(i,j):
    M=np.zeros((8,8))
    for b in itertools.product((0,1),repeat=3):
        c=list(b); c[i],c[j]=c[j],c[i]; M[int(''.join(map(str,c)),2),int(''.join(map(str,b)),2)]=1
    return M
def dec(o):
    c=[1-2*x for x in o]; return (c[3]<c[0]*c[1]),(c[4]<c[0]*c[2])
R=np.zeros((256,256)); 
def route(ka,kb): return np.eye(8) if ka else swap(1,2) if kb else swap(0,2)
for i,o in enumerate(itertools.product((0,1),repeat=5)):
    q=np.zeros((32,32)); q[i,i]=1; R+=np.kron(route(*dec(o)),q)
V=R@V; F8=np.kron(free,np.eye(32)); co=abs(V@F8-F8@V).max(); oo=abs(V.T@V-np.eye(256)).max()
j=np.array([[0,-1.],[1,0]]); K12=-onpart(0,j)@onpart(1,j)
def mis(o,s): 
    ka,kb=dec(o); 
    if ka: t=s
    elif kb: t=(s[0],s[2],s[1])
    else: t=(s[2],s[1],s[0])
    return t[0]!=t[1]
v=kr(*[x/np.linalg.norm(x) for x in rng.normal(size=(3,2,1))]); st=np.kron(v,np.eye(32)[:,:1])
val=np.linalg.norm(np.kron((np.eye(8)-K12)/2,np.eye(32))@V@st)**2; mv=0
for s in itertools.product((1,-1),repeat=3):
    ps=[(1-cs)/2]*3+[(1-math.cos(1+s[0]*s[1]))/2,(1-math.cos(1+s[0]*s[2]))/2]
    for o in itertools.product((0,1),repeat=5):
        if mis(o,s): mv+=np.prod([p if k else 1-p for p,k in zip(ps,o)])/8
rep("C2",max(co,oo,abs(val-mv))<1e-9,"comm",co,"orth",oo,"weight K12=-1",val,"mixture",mv)
lo=[];ev=[]
for N in range(3,41):
    A=np.zeros((2*N,2*N))
    for x in range(N):
        A[2*((x+1)%N),2*x]+=1; A[2*((x-1)%N)+1,2*x]+=1; A[2*((x+1)%N),2*x+1]+=-1; A[2*((x-1)%N)+1,2*x+1]+=1
    assert (A.T@A==2*np.eye(2*N)).all()
    c=np.linalg.eigvalsh((A+A.T)/2/2**.5); lo.append((1-c**2).min())
rep("C3",max(abs(x-.5) for x in lo)<1e-12,"min,max over N of min sin^2",min(lo),max(lo))
worst=(0,)
for N in range(3,41):
    ths=sorted({round(math.acos(math.cos(2*math.pi*k/N)/2**.5),13) for k in range(N)})
    for x in ths:
        for y in ths:
            for K in(1,-1): worst=max(worst,(err(75,x,y,K),N,x,y,K))
rep("C4",f"{worst[0]:.1e}"=="1.7e-04",worst)
def three(r,x,y,z,s):
    k=np.arange(r+1); P=lambda c:binom.pmf(k,r,(1-c)/2); p1=P(math.cos(x)); tot=0
    def plus(k1,yy,K): # Pr(decide +1 | k1)
        cum=np.append(0,np.cumsum(P(math.cos(x+K*yy))[::-1])); lh=(r*(r-2*k))[::-1]
        return (P(math.cos(yy))*cum[np.searchsorted(lh,(r-2*k1)*(r-2*k),'left')]).sum()
    for k1 in k:
        a=plus(k1,y,s[0]*s[1]); b=plus(k1,z,s[0]*s[2])
        tot+=p1[k1]*(a*(s[0]!=s[1])+(1-a)*b*(s[0]!=s[2])+(1-a)*(1-b)*(s[2]!=s[1]))
    return tot
t0,t1=math.acos(1/2**.5),math.acos(-.5/2**.5); tab={}
for tr in itertools.product((t0,t1),repeat=3): tab[tr]=np.mean([three(100,*tr,s) for s in itertools.product((1,-1),repeat=3)])
ver=sum(v*math.prod(1/3 if t==t0 else 2/3 for t in tr) for tr,v in tab.items())
rep("C5",any(f"{v:.1e}"=="3.2e-06" for v in(ver,max(tab.values()))),"vertex start",ver,"worst triple",max(tab.values()))
# D exact
i2=np.eye(2,dtype=np.int64); u=np.array([[1,-1],[1,1]]); S=np.array([[1,1],[1,-1]]); Ji=np.array([[0,-1],[1,0]])
# registers: q1 q2 q3 pa ia pb ib
bits=list(itertools.product((0,1),repeat=7))
def tick(t,routing=True):
    M=np.zeros((128,128),dtype=np.int64)
    with_={2:(0,2),3:(0,2),4:(1,0),5:(1,0)}.get(t)
    for c,b in enumerate(bits):
        q=list(b[:3]); pa,ia,pb,ib=b[3:]
        ops=[u,u,u]
        if with_:
            if pa: ops[with_[0]]=S
            if pb: ops[with_[1]]=S
        if t==7 and routing and not pa:
            if pb: q[1],q[2]=q[2],q[1]
            else: q[0],q[2]=q[2],q[0]
        for n in itertools.product((0,1),repeat=5):
            am=ops[0][n[0],q[0]]*ops[1][n[1],q[1]]*ops[2][n[2],q[2]]
            if t in(1,6): am*=S[n[3],pa]*S[n[4],pb]; f=(*n[:3],n[3],ia,n[4],ib)
            else: am*=S[n[3],ia]*S[n[4],ib]; f=(*n[:3],pa,n[3],pb,n[4])
            M[int(''.join(map(str,f)),2),c]+=am
    return M
T=[tick(t) for t in range(1,11)]
A=np.zeros((1280,1280),dtype=np.int64)
for t in range(10): x=128*((t+1)%10); A[x:x+128,128*t:128*t+128]=T[t]
nz=(A!=0)
rep("D1",set(np.unique(A))=={-1,0,1} and (nz.sum(0)==32).all() and (nz.sum(1)==32).all() and (A.T@A==32*np.eye(1280,dtype=np.int64)).all(),A.shape)
I16=np.eye(16,dtype=np.int64)
Kij=lambda i,k: np.kron(-kr(*[Ji if l in(i,k) else i2 for l in range(3)]),I16)
K12,K13=Kij(0,1),Kij(0,2); I128=np.eye(128,dtype=np.int64)
inp=I128[:,[16*x for x in range(8)]]
Y=np.zeros((1280,8),dtype=np.int64); Y[:128]=inp
for t in range(10): Y=A@Y
rep("D2",not ((I128-K12)@Y[:128]).any() and not Y[128:].any() and (Y.T@Y==32**10*np.eye(8,dtype=np.int64)).all(),"max|entry|",abs(Y).max())
Z=inp
for t in range(6): Z=T[t]@Z
pa=np.array([b[3] for b in bits]); pb=np.array([b[5] for b in bits]); 
rep("D3",not((I128-K12)@(Z*pa[:,None])).any() and not((I128+K12)@(Z*(1-pa)[:,None])).any() and not((I128-K13)@(Z*pb[:,None])).any() and not((I128+K13)@(Z*(1-pb)[:,None])).any())
def prod(Ts,X=None):
    X=I128 if X is None else X
    for m in Ts: X=m@X
    return X
W=prod(T); fr=np.kron(kr(u,u,u),I16); rep("D4",(W@fr==fr@W).all(),"single tick 2 commutes:",bool((T[1]@fr==fr@T[1]).all()))
def wt(X,v,n=10): # weight K12=-1 of integer map X on int vector v
    y=X@v; z=(I128-K12)@y; return F(int((z.astype(object)**2).sum()),4*32**n*int((v**2).sum()))
def prodv(): return inp@kr(*[rng.integers(-5,6,(2,1))*1+np.array([[11],[0]]) for _ in range(3)])[:,0]
NR=T[:6]+[tick(7,False)]+T[7:]; Xn=prod(NR)
l={wt(Xn,prodv()) for _ in range(20)}; l2={wt(Xn,inp@rng.integers(-5,6,8)) for _ in range(5)}
rep("D5",l=={F(1,2)},*l); rep("D5b",l2=={F(1,2)},*l2)
def deph(which):
    res=set()
    for _ in range(20):
        v=prodv(); tot=0
        for vals in itertools.product((0,1),repeat=len(which)):
            y=prod(T[:3],v); 
            for r,x in zip(which,vals): y=y*(r==x)
            y=prod(T[3:],y); z=(I128-K12)@y; tot+=F(int((z.astype(object)**2).sum()),4*32**10*int((v**2).sum()))
        res.add(tot)
    return res
for n,wh,tgt in(("D6a",[pa],F(3,8)),("D6b",[pb],F(3,8)),("D7",[pa,pb],F(1,2))): d=deph(wh); rep(n,d=={tgt},*d)
# D8 two parts, one messenger: q1 q2 pa ia, 8 stages
b4=list(itertools.product((0,1),repeat=4)); T2=[]
for t in range(1,9):
    M=np.zeros((16,16),dtype=np.int64)
    for c,(q1,q2,p,i) in enumerate(b4):
        o=[u,u]
        if p and t in(2,3): o[0]=S
        if p and t in(4,5): o[1]=S
        if t==7 and not p: o[1]=S
        for n in itertools.product((0,1),repeat=3):
            am=o[0][n[0],q1]*o[1][n[1],q2]; f=(n[0],n[1],n[2],i) if t in(1,6) else (n[0],n[1],p,n[2]); am*=S[n[2],p if t in(1,6) else i]
            M[int(''.join(map(str,f)),2),c]+=am
    T2.append(M)
A2=np.zeros((128,128),dtype=np.int64)
for t in range(8): x=16*((t+1)%8); A2[x:x+16,16*t:16*t+16]=T2[t]
ok=set(np.unique(A2))=={-1,0,1} and (A2.T@A2==8*np.eye(128,dtype=np.int64)).all() and ((A2!=0).sum(0)==8).all() and ((A2!=0).sum(1)==8).all()
Y=np.eye(128,dtype=np.int64)[:,[0,4,8,12]]
for t in range(8): Y=A2@Y
k2=np.kron(-np.kron(Ji,Ji),np.eye(4,dtype=np.int64)); zero=not((np.eye(16,dtype=np.int64)-k2)@Y[:16]).any() and not Y[16:].any()
W2_=np.eye(16,dtype=np.int64)
for m in T2: W2_=m@W2_
f2=np.kron(np.kron(u,u),np.eye(4,dtype=np.int64))
rep("D8",not(ok and zero),"two-part digraph 128 vertices degree 8 norm-preserving:",ok,"K12=-1 component exactly zero after 8 steps:",zero,"8-tick map covariant:",bool((W2_@f2==f2@W2_).all()))
v=inp[:,0]; Ws=W/32**5; y=v.astype(float); r=[]
for k in range(4): y=Ws@y; r.append(round(float(np.linalg.norm((I128-K12)@y/2)**2),12))
rep("D9",max(r)<1e-12,"weights at 10,20,30,40:",*r)
r=[]
for s in range(1,10): r.append(str(wt(prod(T[s:]+T[:s]),v)))
rep("D10",set(r)=={"0"},*r)
rep("D11",round(np.linalg.det(S/2**.5))==1 and (S@Ji==Ji@S).all(),"det",round(np.linalg.det(S/2**.5)),"S J = -J S:",bool((S@Ji==-Ji@S).all()))
hit=[(k,jj) for k in range(10) for jj in(1,2) if F(2*k,10)==F(2*jj,4)]
rep("D12",not hit,"(k,j) with 2 pi k/10 = 2jc:",hit)
