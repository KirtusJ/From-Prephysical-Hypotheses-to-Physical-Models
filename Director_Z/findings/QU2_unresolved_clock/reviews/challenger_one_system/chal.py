"""Challenger, section 'One system'. Written from the statement alone. Seed 20261223. Predicates fixed before first run:
P1 Lemma 0: for random finite symmetric D,S disjoint (gap>=0.05 between D and S and S from 0), incl. pi in S, pi in D, 0 in D:
   LP over clocks on 0..60 with w^=0 on S has max Re w^(d)>1e-6 or max -Re or +-Im >1e-6 for each d in D.
P2 Thm 1 factors: directly built M_w (real 2n x 2n matrices) kills all X_A and has rank n^2 on all symmetric X
   for NR instances (n=1..4, incl. degenerate phases), with an LP-built clock; count qualifying instances.
P3 Thm 1 converse: for instances built to violate NR, any clock (LP) killing S has w^=0 (|.|<1e-7) at the coinciding difference.
P4 statistics: tr rho M_w(X) = tr_C rhohat Xhat_w to 1e-9.
P5 Prop 2: bound holds on random and extreme (rank-one, random projection) effects; report max ratio lhs/rhs.
P6 Prop 3, N=3..40: second signing: N eigenphases = arccos(cos k/sqrt2), NR iff N odd, least sum pi/2;
   first signing: +-1 eigenvalues; least remaining eigenphase decreasing to 0; also report NR on complement.
P7 theta=(d,2d), d=0.4: NR holds, sup |w^(d)| over clocks on 0..200 <= 1/sqrt2 (+1e-7).
P8 step change/partial-sum constants: ||X_A||<=1/2 for effects (possible improvement).
"""
import numpy as np, sys, os
from scipy.optimize import linprog
out=sys.argv[1]
if os.path.exists(out): sys.exit("refusing to overwrite")
f=open(out,"x")
def say(*a):
    s=" ".join(map(str,a)); print(s); f.write(s+"\n"); f.flush()
rng=np.random.default_rng(20261223); pi=np.pi
dist=lambda a,b: abs((a-b+pi)%(2*pi)-pi)
def lp(S,obj,M):
    t=np.arange(M+1); A=[np.ones(M+1)]; b=[1.]
    for s in S: A+= [np.cos(s*t),np.sin(s*t)]; b+=[0,0]
    r=linprog(-obj(t),A_eq=np.array(A),b_eq=b,bounds=(0,None),method="highs")
    return (-r.fun,r.x) if r.status==0 else (None,None)
def best(S,d,M):
    B=(0,None); feas=False
    for a in np.arange(8)*pi/4:
        v,w=lp(S,lambda t:np.cos(d*t-a),M)
        if v is not None:
            feas=True
            if v>B[0]: B=(v,w)
    return feas,B
half=lambda S:[s for s in S if 0<=s<=pi+1e-12]
# P1
q=bad=0; mn=9
while q<60:
    S=list(rng.uniform(.05,pi,rng.integers(1,4))); D=list(rng.uniform(0,pi,rng.integers(1,4)))+[0.]
    c=rng.integers(3)
    if c==0:S.append(pi)
    if c==1:D.append(pi)
    if any(dist(a,b)<.05 for a in S for b in D): continue
    q+=1
    for d in D:
        fe,(v,w)=best(S,d,60); mn=min(mn,v)
        if not fe or v<1e-6: bad+=1; say("P1 fail",S,d,fe,v)
say("P1 qualifying",q,"bad",bad,"min best",mn)
# real model: E=R^{2n}, coordinates (Re,Im), H basis rotated randomly by a unitary
def real(A): return np.block([[A.real,-A.imag],[A.imag,A.real]])
def NRgap(th):
    d=[a-b for a in th for b in th]; s=[a+b for a in th for b in th]
    return min(min(dist(x,y),dist(x,-y)) for x in d for y in s)
def model(th):
    n=len(th); Q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return real(Q@np.diag(np.exp(1j*np.array(th)))@Q.conj().T), real(1j*np.eye(n)), Q
def Mw(U,w,X):
    Y=np.zeros_like(X); V=np.eye(len(U))
    for p in w: Y+=p*V.T@X@V; V=V@U
    return Y
def symb(m):
    for i in range(m):
        for j in range(i+1):
            X=np.zeros((m,m)); X[i,j]=X[j,i]=1; yield X
q={};bad=0;s4=0
for tr in range(400):
    n=int(rng.integers(1,5)); th=list(rng.uniform(.1,pi-.1,n))
    if n>1 and tr%3==0: th[1]=th[0]
    if NRgap(th)<.03: continue
    if q.get(n,0)>=12: continue
    S=half([ (a+b) if a+b<=pi else 2*pi-a-b for a in th for b in th]); S=[S[i] for i in range(len(S)) if all(dist(S[i],S[j])>1e-9 for j in range(i))]
    ws=[best(S,abs(a-b),80)[1][1] for a in th for b in th]
    if any(w is None for w in ws): say("P2 LP infeasible at M=80",th); continue
    r=rng.dirichlet(np.ones(len(ws))); w=sum(x*y for x,y in zip(r,ws))
    q[n]=q.get(n,0)+1
    U,J,Q=model(th); rows=[];ma=0
    for X in symb(2*n):
        XA=(X+J@X@J)/2; ma=max(ma,np.abs(Mw(U,w,XA)).max()); rows.append(Mw(U,w,X).ravel())
    sv=np.linalg.svd(np.array(rows),compute_uv=0); rk=(sv>1e-7).sum()
    if ma>1e-8 or rk!=n*n: bad+=1; say("P2 fail",th,ma,rk,sv)
    B=rng.normal(size=(2*n,2*n)); rho=B@B.T; rho/=np.trace(rho); X=rng.normal(size=(2*n,2*n)); X=X+X.T
    L=lambda X:(X-J@X@J)/2; hat=lambda Y:Y[:n,:n]+1j*Y[n:,:n]
    s4=max(s4,abs(np.trace(rho@Mw(U,w,X))-np.trace(hat(2*L(rho))@hat(Mw(U,w,L(X))))))
say("P2 qualifying by n",q,"bad",bad,"; P4 max error",s4)
# P3
q=0;worst=0;inf=0
while q<30:
    l,m,k=rng.uniform(.1,1.2,3); j=k+l+m
    if j>pi-.05: continue
    q+=1; th=[l,m,k,j]
    S=half([(a+b) if a+b<=pi else 2*pi-a-b for a in th for b in th])
    fe,(v,_)=best(S,j-k,80); inf+=not fe; worst=max(worst,v)
say("P3 violating instances",q,"max |w^| at coincidence",worst,"LP infeasible",inf)
# P5,P8
mr=0;mb=0;xa=0;c0=0
for tr in range(3000):
    n=int(rng.integers(1,5)); c=rng.uniform(.05,pi-.05); De=min(rng.choice([0,1e-3,.05,.3,1,2]),2*min(c,pi-c)*.999)
    th=c+De/2*rng.choice([-1,1,rng.uniform(-1,1)],n); T=int(rng.integers(1,40))
    U,J,Q=model(th); O,_=np.linalg.qr(rng.normal(size=(2*n,2*n))); r=int(rng.integers(1,2*n+1)); X=O[:,:r]@O[:,:r].T
    lhs=np.linalg.norm(Mw(U,np.ones(T)/T,X)-(X-J@X@J)/2,2); rhs=(1/T+De)/np.sin(c)+De*T/2
    ratio=lhs/rhs; mr=max(mr,ratio); mb+=lhs>rhs+1e-9; xa=max(xa,np.linalg.norm((X+J@X@J)/2,2))
say("P5 3000 instances, violations",mb,"max lhs/rhs",mr,"; P8 max ||X_A||",xa)
# P6
def ring(N,sg):
    A=np.zeros((2*N,2*N))
    for x in range(N):
        R,Lf=2*((x+1)%N),2*((x-1)%N)+1
        A[R,2*x]+=1;A[Lf,2*x]+=1
        A[R,2*x+1]+= -1 if sg==2 else 1; A[Lf,2*x+1]+= -1 if sg==1 else 1
    return A/2**.5
b6=0;info=[]
for N in range(3,41):
    U=ring(N,2); e=np.linalg.eigvals(U); assert np.allclose(U.T@U,np.eye(2*N))
    a=np.sort(np.abs(np.angle(e)))[::2]; th=np.sort(np.arccos(np.cos(2*pi*np.arange(N)/N)/2**.5))
    ok=np.allclose(a,th,atol=1e-7) and (NRgap(th)>1e-9)==(N%2==1) and abs(2*a.min()-pi/2)<1e-7
    if not ok: b6+=1; say("P6a fail",N,NRgap(th))
    g=NRgap(th)
    p=np.abs(np.angle(np.linalg.eigvals(ring(N,1)))); one=(p<1e-6).sum(); mone=(p>pi-1e-6).sum()
    c=np.sort(p[(p>1e-6)&(p<pi-1e-6)])[::2]
    if one<1 or mone<1: b6+=1; say("P6b fail",N)
    info.append((N,"second NRgap %.2e"%g,"first mult(+1,-1)",int(one),int(mone),"least %.4f"%c[0],"w(2pi/N) %.4f"%abs(np.arcsin(np.sin(2*pi/N)/2**.5)),"NRgap compl %.2e"%NRgap(c)))
say("P6 bad",b6); [say(*i) for i in info]
# P7
d=.4; say("P7 NRgap",NRgap([d,2*d])); S=[2*d,3*d,4*d]
v=0
for a in np.linspace(0,2*pi,48,endpoint=False):
    x,_=lp(S,lambda t:np.cos(d*t-a),200); v=max(v,x or 0)
say("P7 sup |w^(d)|",v,"bound",2**-.5, v<=2**-.5+1e-7)
