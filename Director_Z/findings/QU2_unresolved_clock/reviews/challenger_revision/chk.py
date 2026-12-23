"""Predicates (fixed before first run). argv[1]=result file (must not exist). Seed 20261223.
P1 Prop2: ||M(X)-X_L||<=beta; same with ancilla (dim 3); joint <=b1+b2 (extreme effects = random projections, and worst over T).
P2 clocks with what(2d)=0 have |what(d)|<=1/sqrt2 (LP max over clocks, 64 directions).
P2x COUNTEREXAMPLE sought to 'sharp effects need separation of scales': phases pi/6,5pi/6, w=(d0+d3)/2: M(X)=X_L exactly.
P2y ring second signing N=3 (all momenta): some clock has |what(sum)|<.02 and |what(diff)-1|<.02.
P3 rank of averaged joint effects =2n1^2n2^2, product = n1^2n2^2; span commutes with J1,J2; XX-YY+ZZ max 3 / 1.
P4 common clock, phases th,pi-th: antilinear K=1 operator fixed by U1xU2.
P5 b': spectrum claim all sectors; leak<=8e^2/(dm-e)^2 for qualifying instances (dm>0,e<dm/2,m*Delta<=2pi), incl 2mc=0; delta_2<=delta of (b).
P6 c: averaging injective on linear K=1 maps, image linear K=1. d: formula, 1/2, also averaged over steps.
P7a premise 1 literal: narrow band, jc!=0 but delta_3<0 and full leak with small fixed V.
P7b premise 3 literal: 2 parts, modulation near frequency c (not 2c) leaks >.9 with small eps.
P7c premises hold, m=2,c=pi/2: weak fixed coupling keeps K=1 but is not J-linear: equal rho-hat, different later statistics.
"""
import sys,itertools,numpy as np
from scipy.linalg import expm,eigvalsh
from scipy.optimize import linprog
out=open(sys.argv[1],'x'); rng=np.random.default_rng(20261223)
def say(*a):
    s=' '.join(map(str,a)); print(s); out.write(s+'\n'); out.flush()
no=lambda A:np.linalg.norm(A,2); j2=np.array([[0,-1.],[1,0]])
def J(n): return np.kron(j2,np.eye(n))
def U(th,t=1): th=np.array(th); return np.kron(np.eye(2),np.diag(np.cos(t*th)))+np.kron(j2,np.diag(np.sin(t*th)))
def proj(N,k):
    q,_=np.linalg.qr(rng.normal(size=(N,N))); return q[:,:k]@q[:,:k].T
def kron(*a):
    r=np.eye(1)
    for x in a:r=np.kron(r,x)
    return r
L=lambda X,j:(X-j@X@j)/2
def M(X,th,w,l=1,r=1):
    R=0
    for t,p in w:
        u=kron(np.eye(l),U(th,t),np.eye(r)); R=R+p*u.T@X@u
    return R
# P1
bad=0;mx=0;q=0
for it in range(400):
    c=rng.uniform(.3,np.pi-.3);D=10**rng.uniform(-3,-.3)
    if c-D/2<=0 or c+D/2>=np.pi: continue
    beta=lambda c,D,T:.5*((1/T+D)/np.sin(c)+D*T/2)
    T=int(rng.integers(1,30));T2=int(rng.integers(1,30));n=2;f=3;q+=1
    th=c+np.array([-1,1])*D/2; w=[(t,1/T) for t in range(T)];w2=[(t,1/T2) for t in range(T2)]
    X=proj(4,int(rng.integers(1,4))); r1=no(M(X,th,w)-L(X,J(2)))/beta(c,D,T)
    X=proj(12,int(rng.integers(1,12)));r2=no(M(X,th,w,1,f)-L(X,np.kron(J(2),np.eye(f))))/beta(c,D,T)
    c2=rng.uniform(.5,2.5);D2=D/2;th2=c2+np.array([-1,1])*D2/2
    X=proj(16,int(rng.integers(1,16)));A=M(M(X,th,w,1,4),th2,w2,4,1)
    B=L(L(X,kron(J(2),np.eye(4))),kron(np.eye(4),J(2)))
    r3=no(A-B)/(beta(c,D,T)+beta(c2,D2,T2)); mx=max(mx,r1,r2,r3); bad+=max(r1,r2,r3)>1+1e-12
say('P1 qualifying',q,'violations',bad,'max ratio',mx)
# P2
best=0;d=.137;t=np.arange(400)
for a in np.linspace(0,2*np.pi,64,endpoint=False):
    r=linprog(-np.cos(d*t-a),A_eq=[np.ones(400),np.cos(2*d*t),np.sin(2*d*t)],b_eq=[1,0,0]);best=max(best,-r.fun)
say('P2 max|w(d)|',best,'<=',2**-.5,best<=2**-.5+1e-9)
th=[np.pi/6,5*np.pi/6];X=[proj(4,k) for k in (1,2,3)]
say('P2x wide band exact: max||M(X)-X_L||',max(no(M(x,th,[(0,.5),(3,.5)])-L(x,J(2))) for x in X))
k=2*np.pi*np.arange(3)/3;th=np.arccos(np.cos(k)/2**.5)
sel=[]
for r in range(8):
    T=np.arange(r,400000,8);e=np.abs(np.exp(1j*T*(th[1]-th[0]))-1);sel.append(T[e.argmin()])
wh=lambda p:np.mean(np.exp(1j*np.array(sel)*p))
say('P2y N=3 ring steps',sel,'max sum',max(abs(wh(a+b)) for a in th for b in th),'max|diff-1|',max(abs(wh(a-b)-1) for a in th for b in th))
# P3
for n1,n2 in((1,1),(1,2),(2,2)):
    a=np.array([1.,1.13])[:n1];b=np.array([1.2,1.31])[:n2]
    def clock(th):
        S=sorted({x+y for x in th for y in th});P=np.array([1.])
        for s in S:P=np.convolve(P,np.array([1,-2*np.cos(s),1])) if np.cos(s)<=0 else np.convolve(P,np.convolve([1,-2*np.cos(s),1],[1.]))
        # nonneg clock by LP
        t=np.arange(60);A=[np.ones(60)]+[f(s*t) for s in S for f in(np.cos,np.sin)]
        return linprog(rng.uniform(size=60),A_eq=A,b_eq=[1]+[0]*(2*len(S))).x
    wa,wb=[[(t,p) for t,p in enumerate(clock(x)) if p>0] for x in(a,b)]
    N1,N2=2*n1,2*n2;J1=np.kron(J(n1),np.eye(N2));J2=np.kron(np.eye(N1),J(n2))
    V=[];W=[]
    for i in range(300):
        X=proj(N1*N2,int(rng.integers(1,N1*N2)));Y=M(M(X,a,wa,1,N2),b,wb,N1,1);V.append(Y.ravel())
        assert no(Y@J1-J1@Y)+no(Y@J2-J2@Y)<1e-8
        W.append(np.kron(M(proj(N1,1),a,wa),M(proj(N2,1),b,wb)).ravel())
    say('P3',n1,n2,'rank joint',np.linalg.matrix_rank(np.array(V),1e-7),2*(n1*n2)**2,'product',np.linalg.matrix_rank(np.array(W),1e-7),(n1*n2)**2)
s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
R=[np.kron(np.eye(2),x.real)+np.kron(j2,x.imag) for x in s]
O=np.kron(R[0],R[0])-np.kron(R[1],R[1])+np.kron(R[2],R[2]);K=-np.kron(J(2),J(2))
for sg in(1,-1):
    w,v=np.linalg.eigh((1+0*K)*0+(np.eye(16)+sg*K)/2);B=v[:,w>.5];say('P3 XX-YY+ZZ K=',sg,np.round(eigvalsh(B.T@O@B),6))
# P4
u=np.kron(U([.7]),U([np.pi-.7]));J1=np.kron(J(1),np.eye(2));J2=np.kron(np.eye(2),J(1));P=(np.eye(4)-J1@J2)/2
S=np.kron(np.diag([1,-1.]),np.diag([1,-1.]));Y=P@S@P;say('P4 ||Y||',no(Y),'anticomm',no(Y@J1+J1@Y),'moved',no(u.T@Y@u-Y))
# P5
def setup(ths):
    m=len(ths);u=kron(*[U(t) for t in ths]);dims=[2*len(t) for t in ths];Js=[]
    for i in range(m):Js.append(kron(*[J(len(ths[k])) if k==i else np.eye(dims[k]) for k in range(m)]))
    P=np.eye(len(u))
    for i in range(1,m):P=P@(np.eye(len(u))-Js[0]@Js[i])/2
    return u,P,Js
def leak(V,P,steps=200):
    Q=np.eye(len(P))-P;A=P.copy();mx=0
    for _ in range(steps):A=V@A;mx=max(mx,no(Q@A))
    W=V.copy()
    for _ in range(25):W=W@W;mx=max(mx,no(Q@W@P))
    return mx**2
def dm(m,c,D):return 2*min(abs(np.sin(j*c)) for j in range(1,m))-4*np.sin(m*D/4)
q=b1=b2=0;mr=0;coin=0
for it in range(500):
    m=int(rng.integers(2,5));c=rng.uniform(.2,np.pi-.2)
    if it%4==0:c=np.pi/m if it%8 else np.pi*(m-1)/m
    D=10**rng.uniform(-3,-.5);de=dm(m,c,D)
    if de<=0 or m*D>2*np.pi or c-D/2<=0 or c+D/2>=np.pi:continue
    n=2 if m==2 else 1
    ths=[c+D/2*rng.choice([-1,1,rng.uniform(-1,1)],size=n) for _ in range(m)]
    u,P,Js=setup(ths);
    ez=np.exp(1j*m*c);r=2*np.sin(m*D/4)
    f=lambda E:np.minimum(abs(E-ez),abs(E-ez.conj()))
    w,v=np.linalg.eigh(P);In=v[:,w>.5];Ou=v[:,w<.5]
    e1=f(np.linalg.eigvals(In.T@u@In)).max();e2=f(np.linalg.eigvals(Ou.T@u@Ou)).min()
    b1+=(e1>r+1e-9)or(e2<r+de-1e-9)
    G=rng.normal(size=u.shape);G=G-G.T
    if it%2:G=P@G@(np.eye(len(P))-P);G=G-G.T
    G/=no(G);V=u@expm(G*de*rng.uniform(.02,.48));e=no(V-u)
    if e>=de/2:continue
    q+=1;coin+=it%4==0;bd=8*e*e/(de-e)**2;l=leak(V,P);b2+=l>bd+1e-9;mr=max(mr,l/bd)
say('P5 qualifying',q,'with 2mc=0',coin,'spectrum violations',b1,'leak violations',b2,'max ratio',mr)
c=rng.uniform(.01,np.pi-.01,200000);x=rng.uniform(0,1,200000)*np.minimum(c,np.pi-c)
say('P5 min(delta_b-delta_2)',np.min(2*np.minimum(np.sin(c-x),np.sin(c+x))-2*np.sin(x)-(2*np.sin(c)-4*np.sin(x))))
# P6
a,b,Om=[1.,1.1],[1.2],[2.1,2.3,2.2]
Dset={abs(x+y-o) for x in a for y in b for o in Om};S={x+y+o for x in a for y in b for o in Om}|{abs(x-y+s*o) for x in a for y in b for o in Om for s in(1,-1)}
t=np.arange(200);A=[np.ones(200)]+[f(s*t) for s in S for f in(np.cos,np.sin)]
w=linprog(rng.uniform(size=200),A_eq=A,b_eq=[1]+[0]*(2*len(S))).x
u,P,Js=setup([np.array(a),np.array(b)]);J0=J(3);T=np.zeros((48,48));bs=np.eye(48)
Ut=[(p,np.linalg.matrix_power(u,i),U(Om,i)) for i,p in enumerate(w) if p>1e-14]
av=lambda W:sum(p*x.T@W@y for p,x,y in Ut)
for i in range(48):T[:,i]=av(bs[i].reshape(8,6)).ravel()
W=av(rng.normal(size=(8,6)));C=np.array([(lambda Z:(Z-Js[0]@Z@J0)/2)(P@bs[i].reshape(8,6)).ravel() for i in range(48)]).T
say('P6c min|w| on D',min(abs(w@np.exp(1j*s*t)) for s in Dset),'image err',no((np.eye(8)-P)@W)+no(W@J0-Js[0]@W)+no(W@J0-Js[1]@W),'rank avg on lin K=1',np.linalg.matrix_rank(T@C,1e-9),'dim',np.linalg.matrix_rank(C),'rank avg total',np.linalg.matrix_rank(T,1e-9))
er=0;h=0;fixed=0
for it in range(200):
    th=[1.,1.4];u,P,Js=setup([np.array(th),np.array([.9,1.7])]);v=P@rng.normal(size=16);v/=no(v[:,None]);rk=1+it%3
    p1=proj(4,rk);ww=rng.dirichlet(np.ones(6));num=den=pre=0
    for i in range(6):
        pp=np.kron(U(th,i).T@p1@U(th,i),np.eye(4));z=pp@v;num+=ww[i]*(z@z-z@P@z);den+=ww[i]*z@z;l=L(pp,Js[0]);pre+=ww[i]*v@(l-l@l)@v
    l=L(np.kron(p1,np.eye(4)),Js[0]);fixed=max(fixed,abs(num-v@(l-l@l)@v))
    er=max(er,abs(num-pre));h=max(h,abs(num/den-.5)) if rk==1 else h
say('P6d formula err (L_t averaged)',er,'rank-1 |cond-1/2|',h,'rank>1 or any: deviation from fixed-L formula',fixed)
# P7a
c=np.pi/2+.01;D=.02;u,P,Js=setup([np.array([np.pi/2])]*3)
G=P@rng.normal(size=u.shape)@(np.eye(8)-P);G=G-G.T;G=sum(np.linalg.matrix_power(u.T,i)@G@np.linalg.matrix_power(u,i) for i in range(4))/4;G/=no(G)
V=u@expm(.001*G);l=leak(V,P,4000);say('P7a delta_3',dm(3,c,D),'jc mod pi',c,(2*c)%np.pi,'eps',no(V-u),'leak prob',l)
# P7b
c=1.;u,P,Js=setup([np.array([c])]*2);bst=(0,)
for eps in(.1,.2):
  for sd in range(6):
    G=rng.normal(size=(4,4));G=G-G.T;G/=no(G);g,v=np.linalg.eig(G);vi=np.linalg.inv(v)
    om=c+np.linspace(-4,4,161)*eps**2;A=np.broadcast_to(P,(161,4,4)).copy()
    for t in range(3000):
        ph=np.exp(eps*np.cos(om*t)[:,None]*g[None]);k=np.real(np.einsum('ij,wj,jk->wik',v,ph,vi));A=u@(k@A)
        if t%5==0:
            l=np.linalg.norm((np.eye(4)-P)@A,2,axis=(1,2))**2;i=l.argmax()
            if l[i]>bst[0]:bst=(l[i],eps,sd,om[i],t+1)
say('P7b two parts c=1, best (leak,eps,seed#,omega,steps)',bst)
# P7c
u,P,Js=setup([np.array([np.pi/2]*2),np.array([np.pi/2])]);w,v=np.linalg.eigh(P);B=v[:,w>.5];j=B.T@Js[0]@B
G=rng.normal(size=(4,4));G=G-G.T;G=(G+j@G@j)/2;G/=no(G);V=u@expm(.01*B@G@B.T)
x=B@rng.normal(size=4);x/=no(x[:,None]);y=Js[0]@x;T=np.linalg.matrix_power(V,78)
rh=lambda z:L(np.outer(z,z),Js[0])*2
say('P7c eps',no(V-u),'||rho-hat diff|| before',no(rh(x)-rh(y)),'after 78 steps',no(rh(T@x)-rh(T@y)),'K=-1 weight',no((np.eye(8)-P)@T@P))
