"""Challenger program. Predicates fixed before first run.
usage: python3 chk.py OUTFILE SEED   (refuses to overwrite)
P0 control: tr(JS)=0.
P1 T4a: for carriers passing (NR), averaged joint effects have rank 2 n1^2 n2^2 and commute with J1,J2.
P2 T4b: averaged product effects have rank n1^2 n2^2 and are trace-orthogonal to K.
P3 T4b wording "product effects cannot read K": max of a product-effect witness (XX-YY+ZZ) is equal on K=+1, K=-1.
P4 5b: leakage <= 4e^2/(d-e)^2 for random static V, instances with delta>0 and e<delta/2.
P5 5b read as premise 3: the same bound survives step-dependent V_t each within e of U1xU2.
P6 5b read for three parts at c=pi/2: weak static V keeps K13=1.
P7 5c: averaged W is K=1 and intertwines J0,J1,J2, instances meeting the disjointness hypothesis.
P8 5d: tr rho(L-L^2) for projections of every rank, rho on K=1, WITH and WITHOUT commuting with J1; rank one gives 1/2.
P9 summary: a rank-one record with an UNRESOLVED clock keeps K=1 (probability of K=-1 is 0).
P10 summary "exactly the statistics": for (NR) carrier phases 2pi/7,4pi/7 some clock gives |w^(theta1-theta2)|=1; CHSH reaches 2sqrt2.
P11 summary network: independent product sources score at most 4sqrt2.
P12 premise 1 implies delta>0 with a useful size on odd second-signing rings.
P13 remark: the four-phase sum 2pi occurs on odd rings (where NR holds).
Numerical zero: 1e-7 (LP feasibility tolerance 1e-9 times dimension).
"""
import sys,os,itertools,numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog,minimize
out=sys.argv[1]; seed=int(sys.argv[2])
f=open(out,'x'); r=np.random.default_rng(seed); Z0=1e-7
def say(*a):
    s=' '.join(map(str,a)); print(s); f.write(s+'\n')
j=np.array([[0.,-1],[1,0]]); z=np.diag([1.,-1]); x=np.array([[0,1.],[1,0]])
kr=np.kron
def J(n): return kr(np.eye(n),j)
def step(th,t=1): 
    n=len(th); return np.cos(np.kron(np.diag(th),np.eye(2)).diagonal()*t)*np.eye(2*n)+J(n)@np.diag(np.repeat(np.sin(np.array(th)*t),2))
def wr(a): return (a+np.pi)%(2*np.pi)-np.pi
def far(D,S): return min(abs(wr(d-s)) for d in D for s in S)
def NR(th):
    S=[s*(a+b) for a in th for b in th for s in(1,-1)]; D=[a-b for a in th for b in th]; return far(D,S)
def clock(S,D,T=60):
    t=np.arange(T); A=np.vstack([np.cos(np.outer(S,t)),np.sin(np.outer(S,t)),np.ones(T)]); b=np.r_[np.zeros(2*len(S)),1]
    ws=[]
    for _ in range(6):
        q=linprog(r.normal(size=T),A_eq=A,b_eq=b,bounds=(0,None),method='highs')
        if q.status!=0: return None
        ws.append(q.x)
    w=np.mean(ws,0); return w,min(abs(np.exp(1j*np.outer(D,t))@w))
def one(th): 
    return clock([a+b for a in th for b in th],[a-b for a in th for b in th])
def M(w,th,X): return sum(w[t]*step(th,t).T@X@step(th,t) for t in range(len(w)) if w[t]>0)
def sym(d): a=r.normal(size=(d,d)); return a+a.T
def rk(v): s=np.linalg.svd(np.array(v),compute_uv=0); return int((s>1e-6*s[0]).sum())
say('P0',max(abs(np.trace(j@sym(2))) for _ in range(9))<Z0)
q=0;ok1=ok2=0
for n1,n2 in [(1,1),(2,1),(2,1),(2,2),(2,2)]:
    a=r.uniform(.4,2.7,n1);b=r.uniform(.4,2.7,n2)
    if min(NR(a),NR(b))<.05: say(' P1 skip: NR margin',a,b); continue
    c1,c2=one(a),one(b)
    if c1 is None or c2 is None: say(' P1 skip: no clock in window'); continue
    q+=1;d1,d2=2*n1,2*n2;J1=kr(J(n1),np.eye(d2));J2=kr(np.eye(d1),J(n2));K=-J1@J2
    Us=[(c1[0][s]*c2[0][t],kr(step(a,s),step(b,t))) for s in range(60) for t in range(60) if c1[0][s]*c2[0][t]>0]
    # superoperator by factors: apply M1 on the first factor, then M2
    def MM(X):
        for w,U in [(c1[0],[kr(step(a,s),np.eye(d2)) for s in range(60)]),(c2[0],[kr(np.eye(d1),step(b,s)) for s in range(60)])]:
            X=sum(w[s]*U[s].T@X@U[s] for s in range(60) if w[s]>0)
        return X
    D=d1*d2; im=[MM(sym(D)) for _ in range(D*(D+1)//2)]
    c=max(max(abs(Y@J1-J1@Y).max(),abs(Y@J2-J2@Y).max()) for Y in im)
    p=[kr(M(c1[0],a,sym(d1)),M(c2[0],b,sym(d2))) for _ in range(3*(n1*n2)**2+5)]
    A=rk([Y.ravel() for Y in im]);B=rk([Y.ravel() for Y in p])
    say(' n',n1,n2,'rank joint',A,'want',2*(n1*n2)**2,'comm',f'{c:.1e}','rank product',B,'want',(n1*n2)**2)
    ok1+=A==2*(n1*n2)**2 and c<1e-6; ok2+=B==(n1*n2)**2 and max(abs(np.trace(K@Y)) for Y in p)<1e-6
say('P1',ok1==q,'qualify',q);say('P2',ok2==q,'qualify',q)
# P3
one2=np.eye(2); Zr=kr(z,one2);Xr=kr(x,one2);Yr=kr(j,j).copy() # iY-type Hermitian operator on C^2 as real 4x4: Y = -i(|0><1|-|1><0|)
J4=kr(one2,j); Yr=-(J4@kr(np.array([[0,1.],[-1,0]]),one2)); 
assert abs(Yr-Yr.T).max()<Z0 and abs(Zr@Xr+0-J4@Yr).max()<Z0
J1=kr(J4,np.eye(4));J2=kr(np.eye(4),J4);K=-J1@J2;W=kr(Xr,Xr)-kr(Yr,Yr)+kr(Zr,Zr)
mx=[np.linalg.eigvalsh((np.eye(16)+s*K)/2@W@(np.eye(16)+s*K)/2).max() for s in(1,-1)]
say('P3',abs(mx[0]-mx[1])<Z0,'max witness K=+1,-1:',mx)
# P4
q=v=0;worst=0
for _ in range(60):
    n1,n2=r.integers(1,4,2);Dl=r.uniform(0,1.2);c=r.uniform(.3,2.8)
    a=c+r.uniform(-.5,.5,n1)*Dl;b=c+r.uniform(-.5,.5,n2)*Dl
    d=2*min(np.sin(c-Dl/2),np.sin(c+Dl/2))-2*np.sin(Dl/2)
    if d<=0 or c-Dl/2<=0 or c+Dl/2>=np.pi: continue
    U=kr(step(a),step(b));J1=kr(J(n1),np.eye(2*n2));J2=kr(np.eye(2*n1),J(n2));K=-J1@J2;I=np.eye(len(K))
    G=r.normal(size=K.shape);G-=G.T;G/=np.linalg.norm(G,2);V=U@expm(r.uniform(.05,.45)*d*G);e=np.linalg.norm(V-U,2)
    if e>=d/2: continue
    q+=1;bd=4*e*e/(d-e)**2;Vt=I;m=0
    for t in range(400): Vt=V@Vt;m=max(m,np.linalg.norm((I-K)/2@Vt@(I+K)/2,2)**2)
    worst=max(worst,m/bd);v+=m>bd
say('P4',v==0,'qualify',q,'worst ratio to bound',round(worst,3))
# P5
Zj=z;U=kr(step([1.5]),step([1.6]));J1=kr(j,np.eye(2));J2=kr(np.eye(2),j);K=-J1@J2;I=np.eye(4)
G=kr(z,j);e=.01;R=expm(e*G);Vt=I;Up=I;T=157;md=0
assert abs(G@K+K@G).max()<Z0
for t in range(T):
    V=U@Up@R@Up.T;md=max(md,np.linalg.norm(V-U,2));Vt=V@Vt;Up=U@Up
d=2*min(np.sin(1.5),np.sin(1.6))-2*np.sin(.05);p=np.linalg.norm((I-K)/2@Vt@(I+K)/2,2)**2
say('P5',p<=4*md**2/(d-md)**2,'eps',md,'delta',d,'bound',4*md**2/(d-md)**2,'P(K=-1) after',T,'steps',p)
# P6
def L(*m):
    o=np.eye(1)
    for a in m:o=kr(o,a)
    return o
i=np.eye(2);U=L(j,j,j);G=L(z,z,j);K13=-L(j,i,j);Vt=np.linalg.matrix_power(U@expm(.01*G),157)
al=(np.eye(8)-L(j,j,i))/2@(np.eye(8)+K13)/2
say('P6',np.linalg.norm((np.eye(8)-K13)/2@Vt@al,2)**2<.01,'three-body eps .01, 157 steps, P(K13=-1)=',np.linalg.norm((np.eye(8)-K13)/2@Vt@al,2)**2)
for e in(.02,.05):
  H=np.zeros((8,8))
  for (u,v) in [(0,1),(0,2),(1,2)]:
    for S1,S2 in itertools.product([i,x,z,j],repeat=2):
        m=[i,i,i];m[u]=S1;m[v]=S2;Q=L(*m)
        if abs(Q+Q.T).max()<Z0:H+=r.normal()*Q
  H/=np.linalg.norm(H,2);V=U@expm(e*H);m=0;Vt=np.eye(8)
  for t in range(20000):Vt=V@Vt;m=max(m,np.linalg.norm((np.eye(8)-al)@Vt@al,2)**2)
  say('   random TWO-body static eps',e,'max misaligned prob in 20000 steps',m,'two-part bound',4*e*e/(2-e)**2)
# P7
q=0;bad=0;small=9
for _ in range(12):
    n1,n2,n0=r.integers(1,3,3);a=r.uniform(.5,1.2,n1);b=r.uniform(.5,1.2,n2);o=r.uniform(1.3,2.2,n0)
    D=[s*(p+u-w) for p in a for u in b for w in o for s in(1,-1)]
    S=[s*(p+u+w) for p in a for u in b for w in o for s in(1,-1)]+[s*(p-u+k*w) for p in a for u in b for w in o for s in(1,-1) for k in(1,-1)]
    if far(D,S)<.03 or far([0],S)<.03: continue
    c=clock(S,D,120)
    if c is None: say(' P7 skip no clock'); continue
    q+=1;W=r.normal(size=(4*n1*n2,2*n0));A=sum(c[0][t]*kr(step(a,t),step(b,t)).T@W@step(o,t) for t in range(120) if c[0][t]>0)
    J1=kr(J(n1),np.eye(2*n2));J2=kr(np.eye(2*n1),J(n2))
    bad+=max(abs(J1@A-A@J(n0)).max(),abs(J2@A-A@J(n0)).max())>1e-6;small=min(small,np.linalg.norm(A))
say('P7',bad==0,'qualify',q,'least norm of averaged W',small)
# P8,P9
e8=0;h=[];un=[]
for _ in range(60):
    n1,n2=2,2;J1=kr(J(2),np.eye(4));J2=kr(np.eye(4),J(2));Pp=(np.eye(16)-J1@J2)/2;Pm=np.eye(16)-Pp
    g=r.normal(size=(16,16));rho=Pp@g@g.T@Pp
    if _%2: rho=(rho-J1@rho@J1)/2
    rho/=np.trace(rho);k=1+_%3;Q=np.linalg.qr(r.normal(size=(4,k)))[0];P=Q@Q.T;Lp=(P-J(2)@P@J(2))/2;Pb=kr(P,np.eye(4))
    pr=np.trace(Pm@Pb@rho@Pb);e8=max(e8,abs(pr-np.trace(rho@kr(Lp-Lp@Lp,np.eye(4)))))
    if k==1:
        h.append(pr/np.trace(rho@Pb))
        a=[.9,1.3];w=r.dirichlet(np.ones(20));nu=de=0
        for t in range(20):
            R=kr(step(a,t).T@P@step(a,t),np.eye(4));nu+=w[t]*np.trace(Pm@R@rho@R);de+=w[t]*np.trace(R@rho)
        un.append(nu/de)
say('P8',e8<Z0 and max(abs(np.array(h)-.5))<Z0,'(half of the states do not commute with J1)')
say('P9',max(un)<Z0,'unresolved clock, rank one: P(K=-1|outcome) in',min(un),max(un))
# P10: on Z7 clock laws: zero at 2,3,4,5; maximise |w^(1)|
t=np.arange(7);best=0
say(' NR margin',NR([2*np.pi/7,4*np.pi/7]))
A=np.vstack([np.cos(2*np.pi*np.outer([2,3],t)/7),np.sin(2*np.pi*np.outer([2,3],t)/7),np.ones(7)])
for ph in np.linspace(0,2*np.pi,2801):
    best=max(best,-linprog(-np.cos(2*np.pi*t/7+ph),A_eq=A,b_eq=[0,0,0,0,1],bounds=(0,None)).fun)
s=[x.astype(complex),np.array([[0,-1j],[1j,0]]),z.astype(complex)]
def ob(v,u):
    # extreme averaged dichotomic effects: +-1 or Bloch vector (best*x,best*y,z)
    v=v/np.linalg.norm(v);return best*(v[0]*s[0]+v[1]*s[1])+v[2]*s[2]
def ch(p):
    a,b,c,d=[ob(p[3*i:3*i+3],0) for i in range(4)];return -np.linalg.eigvalsh(kr(a,c+d)+kr(b,c-d)).max()
cm=max(-minimize(ch,r.normal(size=12),method='BFGS').fun for _ in range(60))
say('P10',best>1-Z0,'sup |w^(d)| over all clocks',best,'max CHSH found',cm,'vs',2*2**.5)
# P11 deterministic product sources; score=sum over (j,k) of |CHSH| with Bob signs t_i(b); b uniform from source AB1
Wt=0
for b in itertools.product((0,1),repeat=2):
    tz=(-1)**b[0];tx=(-1)**b[1];T={'Z':tz,'X':tx,'Y':-tz*tx}
    aO=T      # Alice's outputs, fixed by the classical bits she shares with Bob's half B1; Charlie always +1
    for (u,v) in [('Z','X'),('Z','Y'),('X','Y')]:
        Wt+=.25*(T[u]*aO[u]*(1)+T[u]*aO[u]*(1)+T[v]*aO[v]*1-T[v]*aO[v]*1)
say('P11',Wt<=4*2**.5+Z0,'classical product-source score',Wt,'vs 4sqrt2',4*2**.5)
# P12,P13
for N in(3,5,7,11,51,101):
    k=2*np.pi*np.arange(N)/N;th=np.arccos(np.cos(k)/2**.5);lo,hi=th.min(),th.max()
    d=2*min(np.sin(lo),np.sin(hi))-2*np.sin((hi-lo)/2)
    u=np.unique(th.round(12));pairs=(u[:,None]+u).ravel()
    m4=min(abs(pairs[:,None]+pairs-2*np.pi).ravel())
    say(' ring',N,'NR margin',f'{NR(th) if N<=11 else float("nan"):.4f}','delta',f'{d:.5f}','dist of 4-sums to 2pi',f'{m4:.2e}')
f.close()
