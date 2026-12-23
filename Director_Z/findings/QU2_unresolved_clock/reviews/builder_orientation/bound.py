"""Follow-up to H3/M1 of orient.py (whose predicate 'falls by >2.5 per halving' was not implied by the proof).
Real matrices, n=1, seed 20261113. Usage: python3 bound.py OUT.json.  Fixed before the first run:
With G=[[0,W],[-W',0]], V0, V=e^{gG}V0, Gb=projection of G on the commutant of V0,
B=min-norm solution of V0 B V0^-1 - B = G-Gb, h=|G|, b=|B|, kap=singular value of the slow part Wb,
C1=((h+2b)^2+h^2)/2, e1=g[2b+kap/2+(pi/(2kap)+g/2)C1], T=round(pi/(2 g kap)).
B0  hypothesis: |sin 2c|>.2. Predicate: Wb/kap is an isometry onto K=1 (1e-9) and B is skew.
B1  pair: total misaligned weight (failures included, maximal over ALL input states) <= (2 e1)^2.
B2  three parts, contacts (1,2),(1,3) with different W: weight outside 'all aligned' (max over inputs) <= (2 e1+2 e1')^2.
    Hypothesis for B1, B2: right side < 1.  60 random (c,W,W'), g in 1e-2,1e-3,1e-4. Report q, largest ratio.
B3  control at c=pi/2, g=1e-4: B2's left side, 20 random (W,W'): report min and median, no threshold.
"""
import sys,json,numpy as np
from scipy.linalg import expm
f=open(sys.argv[1],'x');rng=np.random.default_rng(20261113);out={}
R=lambda a:np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
j=R(np.pi/2);j=np.round(j);I=np.eye;nm=lambda A:np.linalg.norm(A,2);K=-np.kron(j,j)
C2=np.kron(I(2),np.diag([1.,-1]))
def data(c,W):
    V0=np.zeros((6,6));V0[:4,:4]=np.kron(R(c),R(c));V0[4:,4:]=R(2*c)
    G=np.zeros((6,6));G[:4,4:]=W;G[4:,:4]=-W.T
    M=np.kron(V0,V0)-I(36);u,s,vt=np.linalg.svd(M);k=s>1e-9
    N=vt[~k];Gb=(N.T@(N@G.reshape(-1))).reshape(6,6)
    B=(vt[k].T@((u[:,k].T@(G-Gb).reshape(-1))/s[k])).reshape(6,6)
    Wb=Gb[:4,4:];kap=np.linalg.norm(Wb)/2**.5
    return V0,G,Gb,B,Wb,kap
def con(c,g,d):
    V0,G,Gb,B,Wb,kap=d;T=round(np.pi/2/g/kap);VT=np.linalg.matrix_power(expm(g*G)@V0,T)
    h,b=nm(G),nm(B);e1=g*(2*b+kap/2+(np.pi/2/kap+g/2)*((h+2*b)**2+h*h)/2)
    a=VT[:4,:4];return [C2@a,VT[:4,4:]@VT[4:,:4]],VT[4:,4:]@VT[4:,:4],e1
sw=np.kron(I(2),I(4)[[0,2,1,3]]);J=[np.kron(j,I(4)),np.kron(np.kron(I(2),j),I(2)),np.kron(I(4),j)]
good=(I(8)-J[0]@J[1])@(I(8)-J[0]@J[2])/4
def mis3(ka,kb):
    S=np.zeros((8,8))
    for A in ka:
        for Bk in kb:
            M=sw@np.kron(Bk,I(2))@sw@np.kron(A,I(2));S+=M.T@good@M
    return 1-np.linalg.eigvalsh(S)[0]
q0=f0=q1=q2=f1=f2=0;r1=r2=0
for _ in range(60):
    while abs(np.sin(2*(c:=rng.uniform(.2,2.9))))<=.2: pass
    W=[rng.normal(size=(4,2)) for _ in 'ab'];W=[w/nm(w) for w in W];D=[data(c,w) for w in W];q0+=2
    for d in D:
        X=d[4]/d[5];f0+=not(nm(X.T@X-I(2))<1e-9 and nm(K@X-X)<1e-9 and nm(d[3]+d[3].T)<1e-9)
    for g in(1e-2,1e-3,1e-4):
        ka,fa,ea=con(c,g,D[0]);kb,_,eb=con(c,g,D[1])
        S=sum(A.T@(I(4)-K)/2@A for A in ka)+fa.T@fa;l=np.linalg.eigvalsh(S)[-1];b=(2*ea)**2
        if b<1:q1+=1;f1+=l>b;r1=max(r1,l/b)
        l=mis3(ka,kb);b=(2*ea+2*eb)**2
        if b<1:q2+=1;f2+=l>b;r2=max(r2,l/b)
out['B0']=dict(q=q0,fail=int(f0));out['B1']=dict(cases=180,q=q1,fail=int(f1),max_ratio=float(r1));out['B2']=dict(cases=180,q=q2,fail=int(f2),max_ratio=float(r2))
v=[]
for _ in range(20):
    k=[con(np.pi/2,1e-4,data(np.pi/2,(w:=rng.normal(size=(4,2)))/nm(w)))[0] for _ in 'ab'];v.append(mis3(*k))
out['B3']=dict(min=float(min(v)),median=float(np.median(v)))
print(json.dumps(out,indent=1));json.dump(out,f,indent=1);f.close()
