"""Challenger program for QU3, Propositions 1, 2 and summary. Seed 20261224. Predicates fixed before first run.
tol=1e-9 (rounding of dense products of dimension <= 256); separations are printed, not only pass/fail.
C0  tr[(J1xJ2)(r1xr2)] = 0 for random real symmetric trace-one r, skew J.
A1  random covariant V (random element of the commutant, polar part), n=2..5, ancilla dim 2, random c; hypothesis
    jc/pi non-integer tested as min_j dist(2jc,2piZ) > 1e-3: max |[V,P_q]| < tol, and weight unchanged on random entangled states.
A2  each excluded c = pi k/j (1<=j<=n-1, 0<c<pi): the random covariant V has some |[V,P_q]| > 1e-3 (hypothesis necessary).
B1  mixtures of products of real states, with an ancilla correlated classically: initial weights binomial; after V, Pr(1..m agree)<=B+tol, all m.
B2  product marginal with ENTANGLED ancilla (purification): same as B1.
B3  B(n,m)=1 iff n>=2m-1, exact rationals, 2<=m<=n<=40.
D1  U_F = plane with phases +-phi, + one rest vector: if no difference in {+-phi,+-2phi,0} equals 2jc: conserved; if phi=2jc or 2phi=2jc: |[V,P_q]|>1e-3.
D2  n=2, ancilla starts in its REST vector f0, has a plane of phase 2c: a real orthogonal V commuting with U x U_F takes K=-1 to K=+1 with certainty.
E1  unequal phases in [c-D/2,c+D/2], n=2..4: when every dist(2jc,2piZ) > nD, [V,P_q]=0.
E2  sharpness: n=3 phases chosen with nD = 2c exactly at a collision: violated (>1e-3).
P1  Prop 2 map, n=2..6, two basis planes: orthogonal, covariant, agreement of 1..m = B(n,m) for all m on random product states, ties included.
    Also on parts with 4-dim E_j (n=2,3).
X1  channel covariance: n=2, ancilla at rest: "read K; if K=-1 wait a random 0..3 quarter turns on part 1 and reflect part 1".
    Predicate of Prop 1's SUMMARY ("whatever is done"): the channel commutes with rho->U rho U^T on a basis AND agreement stays 1/2.
    c=1.0 generic (quarter turns = J), and c=pi/4 with waits of U itself 0..7.
X2  n=2, c=pi/2 (allowed by the hypothesis): the single reflection R_1 as a map of states commutes with the step as map of states
    (R U = -U R) and exchanges K=+1 and K=-1. Predicate: it does not.
X3  infinite clock ancilla: U_F = shift on Z (no eigenphases), V=sum_x U^x W U^-x (x)|x><x|, W=R_1: block identity U V_x = V_{x+1} U, and [V_x,P_q]=0. Predicate: (d) holds.
S1  mean and rms of |Q| divided by sqrt n, n=10,100,1000.
S2  on two planes, exchange restricted to K=-1 differs from R x R restricted to K=-1 ("nothing is reversed" is a distinguishable fact).
T1  c=pi/2,n=3: a real covariant V with rest ancilla takes f0 x anything into |Q|=3 (note's exception).
"""
import numpy as np, itertools, math, os, sys
from fractions import Fraction as Fr
from functools import reduce
OUT='/tmp/rv1/work/chal_result.txt'
if os.path.exists(OUT): sys.exit('refuse to overwrite')
f=open(OUT,'x'); fails=[]
def say(k,ok,msg):
    s=f"{k} {'PASS' if ok else 'FAIL'} {msg}"; print(s); f.write(s+'\n'); f.flush()
    if not ok: fails.append(k)
rng=np.random.default_rng(20261224); tol=1e-9
J=np.array([[0.,-1],[1,0]]); I2=np.eye(2); R=np.diag([1.,-1])
kr=lambda *a: reduce(np.kron,a)
rot=lambda t: math.cos(t)*I2+math.sin(t)*J
def dist(x): return abs((x+math.pi)%(2*math.pi)-math.pi)
def sgn_classes(n,Js=None):
    """P_sigma by sign strings on planes: real projections"""
    e={+1:(I2-1j*J)/2,-1:(I2+1j*J)/2}; d={}
    for s in itertools.product([1,-1],repeat=n): d[s]=kr(*[e[a] for a in s])
    return d
def Pq(n):
    d=sgn_classes(n); o={}
    for s,p in d.items(): o[abs(sum(s))]=o.get(abs(sum(s)),0)+p
    return {q:p.real for q,p in o.items()}
def agree(n,m):
    d=sgn_classes(n); return sum(p for s,p in d.items() if abs(sum(s[:m]))==m).real
def commutant(W):
    """random real orthogonal commuting with orthogonal W"""
    A=rng.normal(size=W.shape); w,v=np.linalg.eig(W); ph=np.angle(w)
    # cluster eigenphases; orthonormal basis per cluster
    idx=np.argsort(ph); cl=[]
    for i in idx:
        if cl and dist(ph[i]-ph[cl[-1][-1]])<1e-7: cl[-1].append(i)
        else: cl.append([i])
    if len(cl)>1 and dist(ph[cl[0][0]]-ph[cl[-1][-1]])<1e-7: cl[0]+=cl.pop()
    X=0
    for c in cl:
        q,_=np.linalg.qr(v[:,c]); P=q@q.conj().T; X=X+P@A@P
    assert np.abs(X.imag).max()<1e-8; u,_,vt=np.linalg.svd(X.real); V=u@vt
    assert np.abs(V@W-W@V).max()<1e-8 and np.abs(V.T@V-np.eye(len(V))).max()<1e-9
    return V
def leak(V,n,dF): return max(np.abs(V@np.kron(p,np.eye(dF))-np.kron(p,np.eye(dF))@V).max() for p in Pq(n).values())
def rs(d):
    a=rng.normal(size=(d,d)); r=a@a.T; return r/np.trace(r)
def B(n,m): return Fr(sum(math.comb(n,p) for p in range(n+1) if max(p,n-p)>=m),2**n)
# C0
v=0
for _ in range(50):
    d1,d2=rng.integers(2,6,2); a=rng.normal(size=(d1,d1));b=rng.normal(size=(d2,d2))
    v=max(v,abs(np.trace(np.kron(a-a.T,b-b.T)@np.kron(rs(d1),rs(d2)))))
say('C0',v<tol,f'max {v:.1e}')
# A1,B1,B2
q=0;tot=0;mx=0;mw=0;mb=-9;bi=0;b2=-9
for n in (2,3,4,5):
    for _ in range(12 if n<5 else 4):
        tot+=1;c=rng.uniform(0,math.pi)
        if min(dist(2*j*c) for j in range(1,n))<=1e-3: continue
        q+=1;U=kr(*[rot(c)]*n);V=commutant(np.kron(U,I2));mx=max(mx,leak(V,n,2));PP=Pq(n);D=2**n*2
        psi=rng.normal(size=D);psi/=np.linalg.norm(psi);o=V@psi
        mw=max(mw,max(abs(o@np.kron(p,I2)@o-psi@np.kron(p,I2)@psi) for p in PP.values()))
        w=rng.dirichlet(np.ones(3));rho=sum(wi*kr(*[rs(2) for _ in range(n)],rs(2)) for wi in w)
        for Q,p in PP.items():
            bi=max(bi,abs(np.trace(np.kron(p,I2)@rho)-sum(math.comb(n,k) for k in range(n+1) if abs(2*k-n)==Q)/2**n))
        ro=V@rho@V.T
        for m in range(2,n+1): mb=max(mb,np.trace(np.kron(agree(n,m),I2)@ro)-float(B(n,m)))
        if n<=3: # purification of product state: ancilla of dim 2^n
            dF=2**n;V=commutant(np.kron(U,np.eye(dF)));r=[rs(2) for _ in range(n)];r=kr(*r)
            e,u=np.linalg.eigh(r);psi=(u@np.diag(np.sqrt(np.clip(e,0,None)))).reshape(-1);o=V@psi
            for m in range(2,n+1): b2=max(b2,o@np.kron(agree(n,m),np.eye(dF))@o-float(B(n,m)))
say('A1',mx<tol and mw<tol,f'qualify {q}/{tot}; max commutator {mx:.1e}; max weight change {mw:.1e}')
say('B1',mb<tol and bi<tol,f'max(Pr-B) {mb:.3f}; binomial error {bi:.1e}')
say('B2',b2<tol,f'max(Pr-B) {b2:.3f}')
ex=[(n,Fr(k,j)) for n in (2,3,4,5) for j in range(1,n) for k in range(1,j) if math.gcd(k,j)==1]
ls=[leak(commutant(np.kron(kr(*[rot(math.pi*float(x))]*n),I2)),n,2) for n,x in ex]
say('A2',min(ls)>1e-3,f'{len(ex)} excluded (n,c/pi): min leak {min(ls):.3f}; none for n=2: {all(n>2 for n,_ in ex)}')
say('B3',all((B(n,m)==1)==(n>=2*m-1) for n in range(2,41) for m in range(2,n+1)),'n<=40')
# D1
g=[0,0];b=[9,0];ok=True;mg=0;ml=9
for n in (2,3,4):
    for _ in range(12):
        c=rng.uniform(.05,math.pi-.05)
        if min(dist(2*j*c) for j in range(1,n))<1e-2: continue
        for kind in ('gen','phi','half'):
            j=rng.integers(1,n);phi={'gen':rng.uniform(.1,3),'phi':2*j*c,'half':j*c}[kind]
            UF=np.zeros((3,3));UF[:2,:2]=rot(phi);UF[2,2]=1
            hit=min(dist(df-2*k*c) for df in (0,phi,-phi,2*phi,-2*phi) for k in range(1,n))
            l=leak(commutant(np.kron(kr(*[rot(c)]*n),UF)),n,3)
            if hit>1e-3: g[0]+=1;mg=max(mg,l)
            elif hit<1e-9: g[1]+=1;ml=min(ml,l)
say('D1',mg<tol and ml>1e-3,f'no-hit cases {g[0]} max leak {mg:.1e}; hit cases {g[1]} min leak {ml:.3f}')
# D2: charge-carrying reflection
c=1.0;U=kr(rot(c),rot(c));UF=np.zeros((3,3));UF[:2,:2]=rot(2*c);UF[2,2]=1
Ep=(I2-1j*J)/2;Em=Ep.conj();low=R@Ep;ra=R@Em   # low: s=+ -> s=-
gp=np.array([1,-1j,0])/math.sqrt(2);gm=gp.conj();f0=np.array([0,0,1.])
G=np.kron(low,np.outer(gp,f0))+np.kron(ra,np.outer(gm,f0)); G=G+G.conj().T
S1=(G.conj().T@G); W=(np.eye(6)-S1+G)
# W acts on part 1 x F ; condition on K=-1
def on1F(M): # part1 x F -> part1 x part2 x F
    return np.einsum('aibj,kl->akiblj',M.reshape(2,3,2,3),I2).reshape(12,12)
Pm=Pq(2)[0];Pp=Pq(2)[2]
# reading K: extra rest qubit; K=-1 -> flag 1
X=np.array([[0,1.],[1,0]]);n1,n0=np.diag([0,1.]),np.diag([1.,0])
read=np.kron(np.kron(Pp,np.eye(3)),I2)+np.kron(np.kron(Pm,np.eye(3)),X)
act=np.kron(np.eye(12),n0)+np.kron(on1F(W),n1);V=act@read
Ut=np.kron(np.kron(U,UF),I2);im=np.abs(np.imag(V)).max();V=V.real
init=lambda r: kr(r,np.outer(f0,f0),n0)
out=min(np.trace(kr(Pp,np.eye(3),I2)@V@init(rs(4))@V.T) for _ in range(20))
say('D2',im<tol and np.abs(V@Ut-Ut@V).max()<tol and np.abs(V.T@V-np.eye(24)).max()<tol and abs(out-1)<tol,f'min Pr(K=+1) after {out:.12f} for 20 random states; imag {im:.1e}')
# E
q=tot=0;mx=0
for n in (2,3,4):
    for _ in range(60):
        tot+=1;c=rng.uniform(.2,math.pi-.2);D=rng.uniform(0,.3)
        if min(dist(2*j*c) for j in range(1,n))<=n*D+1e-6: continue
        q+=1;U=kr(*[rot(c+rng.uniform(-D/2,D/2)) for _ in range(n)]);mx=max(mx,leak(commutant(np.kron(U,I2)),n,2))
say('E1',mx<tol,f'qualify {q}/{tot} max leak {mx:.1e}')
# collision j=1,n=3: phases must serve both strings with parts of two-valued spectrum: c-D/2 and c+D/2 on each part, 3(c-D/2)=c+3D/2
c=.6;D=2*c/3;U4=np.kron(np.diag([1.,0]),rot(c-D/2))+np.kron(np.diag([0,1.]),rot(c+D/2))
J4=np.kron(I2,J);U=kr(U4,U4,U4);V=commutant(U);K12=-kr(J4,J4,np.eye(4));K13=-kr(J4,np.eye(4),J4)
P3=(np.eye(64)+K12)@(np.eye(64)+K13)/4;l=np.abs(V@P3-P3@V).max()
say('E2',l>1e-3,f'nD=2c: leak {l:.3f}, all three hit: distance equals nD exactly, so strict inequality needed')
# P1
def prop2(n,Js,U1,dE):
    d=dE**n;cl=[s for s in itertools.product([1,-1],repeat=n) if s[0]==1];N=len(cl);I=np.eye(dE);e={a:(I-a*1j*Js)/2 for a in (1,-1)}
    Kb=[];orth=np.zeros((d,d));cov=0;U=kr(*[U1]*n)
    # start f_0: isometry branches T_s = pi_s P_s (ancilla ends in f_s); full V tested for n<=3
    Ts=[];Ps=[];pis=[]
    for s in cl:
        p=(kr(*[e[a] for a in s])+kr(*[e[-a] for a in s])).real
        big=1 if sum(s)>=0 else -1;order=[i for i in range(n) if s[i]==big]+[i for i in range(n) if s[i]!=big]
        T=p.reshape([dE]*n+[d]).transpose(order+[n]).reshape(d,d)
        pi=np.eye(d).reshape([dE]*n+[d]).transpose(order+[n]).reshape(d,d) if n<=3 else None
        Ts.append(T);Ps.append(p);pis.append(pi);orth+=T.T@T;cov=max(cov,np.abs(T@U-U@T).max())
    err=np.abs(orth-np.eye(d)).max()
    if n<=3:
        k=lambda s,t: cl.index(tuple(a*b for a,b in zip(s,t)))
        XX=[np.array([[float(k(s,t)==i) for t in cl] for i in range(N)]) for s in cl]
        V=sum(np.kron(pis[i],np.outer(np.eye(N)[i],np.eye(N)[i])) for i in range(N))@sum(np.kron(Ps[i],XX[i]) for i in range(N))
        err=max(err,np.abs(V.T@V-np.eye(d*N)).max());cov=max(cov,np.abs(V@np.kron(U,np.eye(N))-np.kron(U,np.eye(N))@V).max())
    r=kr(*[rs(dE) for _ in range(n)]);ae=0
    for m in range(2,n+1):
        A=sum(kr(*[e[a]]*m) for a in (1,-1)).real;A=np.kron(A,np.eye(dE**(n-m)))
        ae=max(ae,abs(sum(np.sum((A@T@r)*T) for T in Ts)-float(B(n,m))))
    return err,cov,ae
res=[prop2(n,J,rot(1.1),2) for n in range(2,7)];o=np.linalg.qr(rng.normal(size=(4,4)))[0];J4=o@np.kron(I2,J)@o.T
res+=[prop2(n,J4,math.cos(.9)*np.eye(4)+math.sin(.9)*J4,4) for n in (2,3)]
say('P1',np.max(res)<1e-9,f'orth/cov/attain errors {np.max(res,axis=0)}')
# X1
def channel(kr_ops): return lambda r: sum(k@r@k.T for k in kr_ops)
def x1(c,tw):
    U=kr(rot(c),rot(c));ops=[Pp]+[kr(R@t,I2)@Pm/math.sqrt(len(tw)) for t in tw];E=channel(ops)
    tp=np.abs(sum(k.T@k for k in ops)-np.eye(4)).max();cv=0
    for i in range(16):
        r=np.zeros(16);r[i]=1;r=r.reshape(4,4);cv=max(cv,np.abs(E(U@r@U.T)-U@E(r)@U.T).max())
    return tp,cv,np.trace(Pp@E(kr(rs(2),rs(2))))
r1=x1(1.0,[I2,J,-I2,-J]);r2=x1(math.pi/4,[rot(k*math.pi/4) for k in range(8)])
bad=lambda r: r[0]<tol and r[1]<tol and abs(r[2]-.5)>1e-3
say('X1',not bad(r1) and not bad(r2),f'(trace-pres err, covariance err, Pr K=+1 after): {[round(float(x),12) for x in r1]} ; {[round(float(x),12) for x in r2]}')
U=kr(rot(math.pi/2),rot(math.pi/2));R1=kr(R,I2)
a=np.abs(R1@U+U@R1).max();bb=np.abs(R1@Pm@R1-Pp).max()
say('X2',not(a<tol and bb<tol),f'|RU+UR| {a:.1e}, |R Pm R - Pp| {bb:.1e}')
U=kr(rot(1.),rot(1.));Vx=[np.linalg.matrix_power(U,x)@R1@np.linalg.matrix_power(U.T,x) for x in range(12)]
a=max(np.abs(U@Vx[x]-Vx[x+1]@U).max() for x in range(11));l=min(np.abs(v@Pm-Pm@v).max() for v in Vx)
say('X3',not(a<tol and l>1e-3),f'block covariance error {a:.1e}; min commutator with P_q {l:.3f}')
S=[]
for n in (10,100,1000):
    w=[Fr(math.comb(n,p),2**n) for p in range(n+1)];S.append((n,float(sum(x*abs(2*p-n) for p,x in enumerate(w)))/n**.5,float(sum(x*(2*p-n)**2 for p,x in enumerate(w))/n)**.5))
say('S1',True,f'(n, mean/sqrt n, rms/sqrt n) {[(a,round(b,4),round(c,4)) for a,b,c in S]}')
SW=np.eye(4)[[0,2,1,3]];l=np.abs((SW-kr(R,R))@Pm).max(); l2=np.abs((SW+kr(R,R))@Pm).max()
say('S2',min(l,l2)>1e-3,f'|(SWAP-RxR)P-| {l:.1e}, |(SWAP+RxR)P-| {l2:.1e}')
# T1
U=kr(*[rot(math.pi/2)]*3);d=sgn_classes(3);e3=(kr(*[(1/math.sqrt(2))*np.array([1,-1j])]*3))
w,v=np.linalg.eigh(1j*U) ; # eigenspaces of U
lam=np.vdot(e3,U@e3);PE=(np.eye(8)+U/lam)/2;b_,s_,_=np.linalg.svd(PE);bs=b_[:,:4]
T=sum(np.outer(np.kron(e3,np.eye(4)[k]),bs[:,k].conj()) for k in range(4));T=T+T.conj();im=np.abs(T.imag).max();T=T.real
P3=np.kron(Pq(3)[3],np.eye(4))
say('T1',im<tol and np.abs(T.T@T-np.eye(8)).max()<tol and np.abs(T@U-np.kron(U,np.eye(4))@T).max()<tol and np.abs(P3@T-T).max()<tol,'real covariant isometry from f0 x E into |Q|=3')
f.write('FAILED PREDICATES: '+str(fails)+'\n');print('FAILED',fails)
