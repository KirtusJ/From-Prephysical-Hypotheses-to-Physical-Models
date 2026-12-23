"""Orientation K=-J1(x)J2 : no-go for local operations, fusion herald, spreading to m parts.
Real matrices only (every array is asserted real). Seed 20261113. Usage: python3 orient.py OUT.json
Predicates, fixed before the first run. 'q' = number of cases that satisfy the hypothesis.
C0  |tr (J1xJ2)(XxY)| = 0 for symmetric X,Y.
N1  200 cases: product real state with real local ancillas, 3 rounds of adaptive real local Kraus operators.
    Hypothesis: branch probability > 1e-6. Predicate: |conditional <K>| < 1e-9.
    (Roundoff about 1e-15 / 1e-6 = 1e-9.) Contrast: the same with one random NONlocal Kraus
    operator; report the median |<K>| (separation, no threshold).
N2  n1=n2=1, 200 orthogonal V: V'KV is in Skew(x)Skew iff V'KV=+-K. Half of the V are built to commute or
    anticommute with K, half are random. Predicate: (Sym(x)Sym part<1e-10) == (min|V'KV -+ K|<1e-10).
N3  m=3 parts, 50 random product states: all four sectors have weight 1/4 (1e-12).
H1  200 cases, n1,n2,n0 in {1,2}, random c, narrow band, ANY random real W, random strength g.
    Hypothesis: eps<delta/2. Predicate: max_{t<=3000} |P_- V^t P_out|^2 <= 4 eps^2/(delta-eps)^2, and the
    same for P_out V^t P_-. Report the largest ratio to the bound.
H2  exact contact (W = isometry onto K=1, U0 the copy of the step there), 50 product states, n in {1,2}:
    P('one')=1/2; branch 'one, then two' has K=+1 and equals P_+ rho P_+ carried by the step;
    branch 'two' has K=-1, and K=+1 after the local reflection. (1e-9)
H3  generic random real W, n=1, c=1.1, g=.04,.02,.01,.005: total misaligned weight after the
    deterministic protocol, on the maximally mixed pair. Reported; predicate: falls by >2.5 per halving.
M1  three parts, reference 1, contacts (1,2) then (1,3), generic W, c=1.1: total weight outside
    'all orientations agree' . Same reporting and predicate as H3.
M2  attempted: M1 also works at c=pi/2. Predicate as in M1. (A failure is a result.)
F1  attempted: H1 without 'fixed V': the coupling is multiplied by cos(2c s) at step s, c=1.1,g=.01.
    Predicate: K=-1 -> 'one' stays below the H1 bound for the same g, t<=2000. (A failure is a result.)
"""
import sys, json, numpy as np
from scipy.linalg import expm, null_space
rng=np.random.default_rng(20261113); out={}
f=open(sys.argv[1],'x')
R=lambda a:np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
j=np.array([[0.,-1],[1,0]]); s=np.diag([1.,-1]); I=np.eye
nm=lambda A:np.linalg.norm(A,2)
def bd(*M):
    n=sum(len(m) for m in M); Z=np.zeros((n,n)); k=0
    for m in M: Z[k:k+len(m),k:k+len(m)]=m; k+=len(m)
    return Z
def step(th): return bd(*[R(t) for t in th])
def Jn(n): return np.kron(I(n),j)
def st(d):
    A=rng.normal(size=(d,rng.integers(1,d+1))); r=A@A.T; return r/np.trace(r)
def orth(d): q,r=np.linalg.qr(rng.normal(size=(d,d))); return q*np.sign(np.diag(r))
def rec(k,**v): out[k]=v; print(k,v,flush=True)
# C0
X=st(4);Y=st(6);rec('C0',value=float(abs(np.trace(np.kron(Jn(2),Jn(3))@np.kron(X,Y)))))
# N1
bad=0;q=0;mx=0;con=[]
for _ in range(200):
    n1,n2=rng.integers(1,3,2);a1,a2=rng.integers(1,3,2);d1,d2=2*n1*a1,2*n2*a2
    K=-np.kron(np.kron(Jn(n1),I(a1)),np.kron(Jn(n2),I(a2)))
    r0=np.kron(st(d1),st(d2)); r=r0.copy(); 
    for k in range(3):
        A=rng.normal(size=(d1,d1));B=rng.normal(size=(d2,d2));M=np.kron(A/nm(A),B/nm(B)); r=M@r@M.T
    p=np.trace(r)
    if p>1e-6:
        q+=1;v=abs(np.trace(K@r))/p;mx=max(mx,v);bad+=v>=1e-9
    G=rng.normal(size=r0.shape);z=G@r0@G.T;con.append(abs(np.trace(K@z))/np.trace(z))
rec('N1',cases=200,q=q,fail=int(bad),max=float(mx),nonlocal_median=float(np.median(con)),passed=bool(q>0 and bad==0))
# N2
K=-np.kron(j,j);w,Q=np.linalg.eigh(K);bad=0;cnt=0
def pt(M): return M.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)
for i in range(200):
    if i<100:
        V=Q@bd(orth(2),orth(2))@Q.T
        if i%2: V=np.kron(s,I(2))@V
    else: V=orth(4)
    N=V.T@K@V; a=nm(N+pt(N))/2<1e-10; b=min(nm(N-K),nm(N+K))<1e-10; bad+=a!=b;cnt+=a
rec('N2',cases=200,unbiased=int(cnt),fail=int(bad),passed=bad==0)
# N3
J3=[np.kron(np.kron(j,I(2)),I(2)),np.kron(np.kron(I(2),j),I(2)),np.kron(I(4),j)];mx=0
for _ in range(50):
    r=np.kron(np.kron(st(2),st(2)),st(2))
    for a in(1,-1):
        for b in(1,-1):
            mx=max(mx,abs(np.trace(r@(I(8)-a*J3[0]@J3[1])@(I(8)-b*J3[0]@J3[2]))/4-.25))
rec('N3',max=float(mx),passed=bool(mx<1e-12))
def coup(W,mask=None):
    d,e=W.shape;G=np.zeros((d+e,d+e));G[:d,d:]=W;G[d:,:d]=-W.T;return G
# H1
q=0;bad=0;rat=0
for _ in range(200):
    n1,n2,n0=rng.integers(1,3,3);c=rng.uniform(.3,2.8);D=rng.uniform(0,.05)
    U=np.kron(step(c+D*rng.uniform(-.5,.5,n1)),step(c+D*rng.uniform(-.5,.5,n2)))
    V0=bd(U,step(2*c+D*rng.uniform(-1,1,n0)));d=len(U)
    K=-np.kron(Jn(n1),Jn(n2));Pm=bd((I(d)-K)/2,np.zeros((2*n0,2*n0)));Po=I(len(V0))-Pm
    W=rng.normal(size=(d,2*n0));V=expm(10**rng.uniform(-3,-.7)*coup(W/nm(W)))@V0
    e=nm(V-V0);r=2*np.sin(D/2);dl=2*min(np.sin(c-D/2),np.sin(c+D/2))-r
    if not e<dl/2: continue
    q+=1;b=4*(e/(dl-e))**2;m=0;Z=Pm.copy();Y=Po.copy()
    for t in range(3000):
        Z=V@Z;Y=V@Y
        if t%7==0 or t<50: m=max(m,nm(Po@Z)**2,nm(Pm@Y)**2)
    rat=max(rat,m/b);bad+=m>b
rec('H1',cases=200,q=q,fail=int(bad),max_ratio=float(rat),note='t<50 every step, then every 7th',passed=bool(q>0 and bad==0))
# H2
mx=0
for _ in range(50):
    n1,n2=rng.integers(1,3,2);th1=rng.uniform(.2,2.9,n1);th2=rng.uniform(.2,2.9,n2)
    U=np.kron(step(th1),step(th2));d=len(U);K=-np.kron(Jn(n1),Jn(n2));w,Q=np.linalg.eigh(K);W=Q[:,w>0]
    e=W.shape[1];V0=bd(U,W.T@U@W);T=40;V=expm(np.pi/2/T*coup(W))@V0
    VT=np.linalg.matrix_power(V,T);UT=np.linalg.matrix_power(U,2*T)
    r=bd(np.kron(st(2*n1),st(2*n2)),np.zeros((e,e)));P2=bd(I(d),np.zeros((e,e)));P1=I(d+e)-P2
    one=P1@VT@r@VT.T@P1;two=(P2@VT@r@VT.T@P2)[:d,:d];ot=(P2@VT@one@VT.T@P2)[:d,:d];Pp=(I(d)+K)/2
    C=np.kron(I(2*n1),np.kron(I(n2),s));tc=C@two@C
    mx=max(mx,abs(np.trace(one)-.5),abs(np.trace(K@ot)-.5),nm(ot-UT@Pp@r[:d,:d]@Pp@UT.T),abs(np.trace(K@two)+.5),abs(np.trace(K@tc)-.5))
rec('H2',max=float(mx),passed=bool(mx<1e-9))
# generic contact as list of Kraus operators on part a (reference), part b
C2=np.kron(I(2),s);K=-np.kron(j,j);w,Q=np.linalg.eigh(K);B=Q[:,w>0]
def contact(c,g,W):
    V0=bd(np.kron(R(c),R(c)),R(2*c))
    # slow part of W: average over the step, by projection on the commutant of V0
    S=np.kron(np.kron(R(c),R(c)),R(2*c));ev,vec=np.linalg.eigh((S+S.T)/2)
    P=vec[:,ev>1-1e-9];Wb=(P@(P.T@W.reshape(-1))).reshape(4,2)
    kap=np.linalg.norm(Wb)/np.sqrt(2);T=round(np.pi/2/g/kap)
    VT=np.linalg.matrix_power(expm(g*coup(W))@V0,T);E=np.eye(6)
    p2,p1=E[:4],E[4:]
    return [C2@p2@VT@p2.T, p2@VT@p1.T@p1@VT@p2.T, p1@VT@p1.T@p1@VT@p2.T],kap,T   # last: failure branch 'one,one'
gs=[.04,.02,.01,.005];W0=rng.normal(size=(4,2));W0/=nm(W0);W1=rng.normal(size=(4,2));W1/=nm(W1)
def scan(fn):
    v=[float(fn(g)) for g in gs];return v,[v[i]/v[i+1] for i in range(3)]
def h3(g):
    k,_,_=contact(1.1,g,W0);r=I(4)/4
    return sum(np.trace((I(4)-K)/2@A@r@A.T) for A in k[:2])+np.trace(k[2]@r@k[2].T)
v,rr=scan(h3);rec('H3',misaligned=v,ratios=rr,passed=bool(min(rr)>2.5))
SW=np.eye(4)[[0,2,1,3]]
def m3(c):
    def fn(g):
        ka,_,_=contact(c,g,W0);kb,_,_=contact(c,g,W1);r=I(8)/8;good=(I(8)-J3[0]@J3[1])@(I(8)-J3[0]@J3[2])/4;tot=0
        sw=np.kron(I(2),SW)
        for A in ka[:2]:
            for Bk in kb[:2]:
                M=sw@np.kron(Bk,I(2))@sw@np.kron(A,I(2));tot+=np.trace(good@M@r@M.T)
        return 1-tot
    return fn
v,rr=scan(m3(1.1));rec('M1',misaligned=v,ratios=rr,passed=bool(min(rr)>2.5))
v,rr=scan(m3(np.pi/2));rec('M2',misaligned=v,ratios=rr,passed=bool(min(rr)>2.5))
# F1
c,g=1.1,.01;V0=bd(np.kron(R(c),R(c)),R(2*c));G=coup(W0);e=nm(expm(g*G)-I(6));b=4*(e/(2*np.sin(c)-e))**2
Z=bd((I(4)-K)/2,np.zeros((2,2)));m=0;tm=0
for t in range(2000):
    Z=expm(g*np.cos(2*c*t)*G)@V0@Z;x=nm(Z[4:])**2
    if x>m:m,tm=x,t+1
rec('F1',bound=float(b),max=float(m),at_step=tm,passed=bool(m<=b))
json.dump(out,f,indent=1,default=bool);f.close()
