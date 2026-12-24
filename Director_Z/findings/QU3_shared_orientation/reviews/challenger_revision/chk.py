"""Challenger check of QU3 (repaired text). Predicates fixed before the first run. seed 20261224.
C0 control: det S=-1, S^2=1, S J S=-J.
A1 Thm6 rebuilt from text: 1280 vertices; entries of A in {0,1,-1}; 32 arcs out and in at each vertex; A^T A=32 (integers).
A2 Thm6: all 8 part basis states, messengers (0,0), stage 0: after 10 ticks (1-K12)v = 0 exactly (integers).
A3 Thm6: ten-tick map commutes with U^3 (x) 1 when begun at stage 0; reported ALSO for begin stages 1..9 (predicate: all commute).
A4 controls: misaligned weight averaged over sign classes, for every product of basis states: none-routing 1/2; copy a 3/8; copy b 1/4; both 1/2.
A5 after 20 steps the outputs of Thm6 can be misaligned (weight>0 for some basis state); same for Thm7 n=2 after 16.
B1 Thm7 n=2,3: vertices 8(n-1)2^(3n-2), degree 2^(2n-1), A^T A=degree, entries 0,+-1, in/out arcs = degree.
B2 Thm7 n=2,3 integers: every part basis state (messengers at (0,0), stage 0): all K_1j=+1 exactly.
B3 Thm7 n=2: the same with messenger path starting in 1, or starting at stage 1..7 (predicate: alignment still exact).
B4 Thm7: tick 7 commutes with J_i, i != j, and block map does not commute with U.
D1 Prop1(d): for random orthogonal V in the commutant of U(x)U_F, [V,P_q]=0 iff no eigenphase difference of U_F = 2jc, 1<=j<=n-1.
   Hypothesis tested per instance; qualifying count reported.
D2 random wait c=pi/4: L covariant for uniform T in 0..7 and output K=+1 weight 1; non-uniform T: covariance (predicate: also covariant).
D3 'a larger process that contains a reflection and commutes with U(x)U_F needs eigenphases differing by 2jc': Thm6 map with one-tick S gates, U_F=1 (predicate: Thm6 changes needed ancilla, i.e. does not commute).
G1 unqualified summary 'without an exchange of phase the balance cannot change', on the second-signing ring N=4, n=3, all conserving V:
   predicate: joint eigenphases of |Q|=3 and |Q|=1 are disjoint mod 2pi. Also: is there a product state for which a conserving V aligns all 3 with certainty.
G2 Prop 2: exact B(n,m) for n=2..5 from sign-class weights, all m at once.
"""
import numpy as np, itertools, os, sys, math
from functools import reduce
out='/tmp/rv4/work/result.txt'
if os.path.exists(out): sys.exit('refuse to overwrite')
L=[]
def say(*a):
    s=' '.join(map(str,a)); print(s,flush=True); L.append(s)
rng=np.random.default_rng(20261224)
I=np.eye(2,dtype=np.int64); S=np.array([[1,1],[1,-1]]); U=np.array([[1,-1],[1,1]]); J=np.array([[0,-1],[1,0]])
kr=lambda *m: reduce(np.kron,m)
pr=[np.diag([1,0]),np.diag([0,1])]
say('C0',round(np.linalg.det(S/np.sqrt(2))),(S@S==2*I).all(),(S@J@S==-2*J).all())
def swap(n,a,b):
    P=np.zeros((2**n,2**n),dtype=np.int64)
    for x in itertools.product((0,1),repeat=n):
        y=list(x);y[a],y[b]=y[b],y[a]
        P[int(''.join(map(str,y)),2),int(''.join(map(str,x)),2)]=1
    return P
# ordering: parts, then (p,idle) per messenger
def tick6(t,route=True):
    if t in(1,6): return kr(U,U,U,S,I,S,I)
    M=0
    for pa in(0,1):
        for pb in(0,1):
            g=[U,U,U]
            if t in(2,3): g=[S if pa else U,U,S if pb else U]
            if t in(4,5): g=[S if pb else U,S if pa else U,U]
            G=kr(*g)
            if t==7 and route:
                if pa==0: G=G@(swap(3,1,2) if pb else swap(3,0,2))
            M=M+kr(G,pr[pa],S,pr[pb],S)
    return M
def tick7(n,t):
    j=(t-1)//8+1; k=(t-1)%8+1   # part index j (0-based), messenger j-1
    mess=lambda p: sum([[ (S if k in(1,6) else (p if p is not None else I)) , I if k in(1,6) else S] if m==j-1 else [I,S] for m in range(n-1)],[])
    if k in(1,6,8): return kr(*([U]*n+mess(None)))
    M=0
    for p in(0,1):
        g=[U]*n
        if k in(2,3) and p: g[0]=S
        if k in(4,5) and p: g[j]=S
        if k==7 and not p: g[j]=S
        M=M+kr(*(g+mess(pr[p])))
    return M
def full(T):
    m=len(T);d=T[0].shape[0];A=np.zeros((m*d,m*d))
    for t in range(m): A[((t+1)%m)*d:((t+1)%m)*d+d,t*d:t*d+d]=T[t]
    return A
def graph(A,deg):
    z=(A!=0); return A.shape[0],set(np.unique(A))<= {-1.,0.,1.},(z.sum(0)==deg).all(),(z.sum(1)==deg).all(),(A.T@A==deg*np.eye(len(A))).all()
def JJ(n,a,rest):
    g=[I]*n;g[a]=J;return kr(*g,np.eye(rest,dtype=np.int64))
T6=[tick6(t) for t in range(1,11)]
say('A1',graph(full(T6),32))
K12=-JJ(3,0,16)@JJ(3,1,16)
def run(T,v):
    for M in T: v=M@v
    return v
def rundiv(T,v): # float, normalised
    for M in T: v=M@v/np.sqrt((M[:,0]**2).sum())
    return v
B=np.zeros((128,8),dtype=np.int64)
for i in range(8): B[i*16,i]=1
v=run(T6,B); say('A2 zero',not (v-K12@v).any(),'gram ok',(v.astype(object).T@v.astype(object)==32**10*np.eye(8,dtype=int)).all())
U3=kr(U,U,U,np.eye(16)); 
def comm(M,X): return np.abs(M@X-X@M).max()
res=[]
for b in range(10):
    M=np.eye(128)
    for t in range(10): M=T6[(b+t)%10]@M/np.sqrt(32)
    res.append(round(float(comm(M,U3/np.sqrt(8))),6))
say('A3 commutator by start stage',res)
def weight(copya,copyb,route=True):
    T=[tick6(t,route) for t in range(1,11)]
    ws=[]
    for i in range(8):
        tot=0
        for ca in ((0,1) if copya else (None,)):
            for cb in ((0,1) if copyb else (None,)):
                w=B[:,i].astype(float)
                w=rundiv(T[:3],w)
                if ca is not None: w=kr(I,I,I,pr[ca],I,I,I)@w
                if cb is not None: w=kr(I,I,I,I,I,pr[cb],I)@w
                w=rundiv(T[3:],w); x=(w-K12@w)/2; tot+=x@x
        ws.append(round(tot,12))
    return set(ws)
say('A4 noroute',weight(0,0,False),'full',weight(0,0),'a',weight(1,0),'b',weight(0,1),'ab',weight(1,1))
w=rundiv(T6+T6,B.astype(float));x=(w-K12@w)/2; say('A5 thm6 after 20',(x**2).sum(0).round(6))
for n in(2,3):
    T=[tick7(n,t) for t in range(1,8*(n-1)+1)]; r=4**(n-1); deg=2**(2*n-1)
    g=graph(full(T),deg); say('B1 n',n,g,'formula',8*(n-1)*2**(3*n-2),deg)
    b=np.zeros((2**n*r,2**n),dtype=np.int64)
    for i in range(2**n): b[i*r,i]=1
    v=run(T,b); Ks=[-JJ(n,0,r)@JJ(n,a,r) for a in range(1,n)]
    say('B2 n',n,'zero',[not (v-K@v).any() for K in Ks],'gram',(v.astype(object).T@v.astype(object)==np.diag([deg**len(T)]*2**n).astype(object) if deg**len(T)<2**62 else np.array([[deg**len(T) if i==k else 0 for i in range(2**n)] for k in range(2**n)],dtype=object)==v.astype(object).T@v.astype(object)).all())
    say('B4 n',n,'tick 7 of each block vs J_i',[[int(comm(T[8*(j-1)+6],JJ(n,a,r))) for a in range(n)] for j in range(1,n)])
    M=rundiv(T,np.eye(2**n*r)); UU=kr(*([U]*n),np.eye(r))/2**(n/2); say('   block map commutator with U',round(comm(M,UU),4))
    if n==2:
        K=Ks[0]; b1=np.zeros((16,4))
        for i in range(4): b1[i*4+2,i]=1
        w=rundiv(T,b1);x=(w-K@w)/2; say('B3 path starts 1: misaligned',(x**2).sum(0).round(6))
        o=[]
        for s in range(1,8):
            w=rundiv(T[s:]+T[:s],b.astype(float));x=(w-K@w)/2;o.append(round((x**2).sum(0).max(),4))
        say('   start stage 1..7: worst misaligned',o)
        w=rundiv(T+T,b.astype(float));x=(w-K@w)/2; say('A5 thm7 n=2 after 16',(x**2).sum(0).round(6))
# D1 complex-diagonal model of commutant with real structure: build real matrices and project
def rot(a): return np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
def bd(*b):
    d=sum(len(x) for x in b);M=np.zeros((d,d));k=0
    for x in b: M[k:k+len(x),k:k+len(x)]=x;k+=len(x)
    return M
one=np.eye(1); q=nq=0;bad=[]
for n in(2,3):
  for c in(0.5,0.9,math.pi/4,math.pi/3,1.3,2.1):
    if any(abs(math.sin(j*c))<1e-9 for j in range(1,n)): say('D1 skipped nongeneric',n,c);continue
    fs={'rest':[0.],'c':[c,-c],'0,2c':[0,2*c,-2*c],'0,4c':[0,4*c,-4*c],'.3':[.3,-.3],'0,.7':[0,.7,-.7],'pi/2':[0,math.pi/2,-math.pi/2]}
    for nm,ph in fs.items():
        UF=bd(*([one] if 0. in ph else []),*[rot(a) for a in ph if a!=0 and a==ph[-2]]) if nm!='rest' else np.eye(2)
        hyp=not any(abs(np.exp(1j*(a-b2))-np.exp(2j*j*c))<1e-9 for a in ph for b2 in ph for j in range(1,n))
        W=kr(*([rot(c)]*n),UF);d=len(W);Q=sum(kr(*[I]*a,-1j*J,*[I]*(n-1-a),np.eye(len(UF))) for a in range(n))
        X=rng.normal(size=(d,d)); ev,Vv=np.linalg.eig(W); Vv,_=np.linalg.qr(Vv) if False else (Vv,0)
        # projection onto commutant through spectral projections of normal W
        used=np.zeros(d,bool);Y=np.zeros((d,d),complex)
        for i in range(d):
            if used[i]: continue
            s=abs(ev-ev[i])<1e-7; used|=s; b_,_=np.linalg.qr(Vv[:,s]); P=b_@b_.conj().T; Y+=P@X@P
        Y=Y.real;u_,_,vt=np.linalg.svd(Y);O=u_@vt
        assert np.abs(O@W-W@O).max()<1e-7
        cq=np.abs(O@(Q@Q)-(Q@Q)@O).max()  # Q^2 determines |Q|
        ok=(cq<1e-6)
        if hyp: q+=1
        else: nq+=1
        if ok!=hyp: bad.append((n,round(c,3),nm,hyp,round(float(cq),4)))
say('D1 qualify',q,'not',nq,'mismatch',bad)
# D2
u=rot(math.pi/4);U1=kr(u,I);U2=kr(I,u);K=-kr(J,J);Pp=(np.eye(4)+K)/2;Pm=(np.eye(4)-K)/2;R=kr(np.diag([1,-1]),I);W=U1@U2
def chan(r,p): 
    o=Pp@r@Pp
    for T_,pt in enumerate(p):
        X=R@np.linalg.matrix_power(U1,T_)@Pm;o=o+pt*X@r@X.T
    return o
a=rng.normal(size=(4,4));r=a@a.T;r/=np.trace(r)
for nm,p in(('uniform',[1/8]*8),('nonuniform',[.5,.5,0,0,0,0,0,0]),('uniform on 0..3',[1/4]*4)):
    say('D2',nm,'covariance defect',round(np.abs(chan(W@r@W.T,p)-W@chan(r,p)@W.T).max(),6),'K=+1 weight',round(np.trace(Pp@chan(r,p)),12))
say('D3 Thm6 at start stage 0 commutes with U x 1 (defect',res[0],') yet its single waiting tick defect is',round(comm(T6[1]/np.sqrt(32),U3/np.sqrt(8)),4))
# G1 ring N=4 second signing: arcs (x,c)->(x+1,R),(x-1,L), gain -1 on (x,L)->(x+1,R)
N=4;A=np.zeros((2*N,2*N))
for x in range(N):
    for c_ in(0,1):
        A[2*((x+1)%N),2*x+c_]=-1 if c_ else 1; A[2*((x-1)%N)+1,2*x+c_]=1
Ur=A/np.sqrt(2); assert np.allclose(Ur.T@Ur,np.eye(8))
th=np.sort(np.abs(np.angle(np.linalg.eigvals(Ur)))); say('G1 ring eigenphases/pi',(th/np.pi).round(4))
t=sorted(set(th.round(9)))
hit=[(x,y) for x in itertools.product(t,repeat=3) for y in itertools.product(t,repeat=3) for s in(1,-1) if abs(np.exp(1j*sum(x))-np.exp(1j*s*(y[0]+y[1]-y[2])))<1e-7]
say('   coincidences |Q|=3 with |Q|=1:',len(hit),'example/pi',(np.array(hit[0])/np.pi).round(3).tolist() if hit else None)
C=(Ur+Ur.T)/2;Kk=(Ur-Ur.T)/2;ew,ev=np.linalg.eigh(Kk.T@Kk);Jr=Kk@ev@np.diag(ew**-.5)@ev.T
# real planes: phase a=pi/4, b=3pi/4
def plane(cs):
    w,v=np.linalg.eigh(C); f=v[:,np.abs(w-cs)<1e-9][:,0]; return f/np.linalg.norm(f)
fa,fb=plane(1/np.sqrt(2)),plane(-1/np.sqrt(2))
z=lambda f,s:(f-1j*s*Jr@f)/np.sqrt(2)   # Jr z = i s z
src=[];tgt=[]
F=np.eye(4)
for k in range(3):
    s=[1,1,1];s[k]=-1
    src.append(kr(*[z(fb,e) for e in s],F[0])); tgt.append(kr(z(fa,1),z(fa,1),z(fa,1),F[k+1]))
# V = swap src<->tgt plus complex conjugate, identity elsewhere : real orthogonal
Z=np.array(src).T;Y=np.array(tgt).T;D=Z-Y
Ap=lambda w: (w-D@(D.conj().T@w)-D.conj()@(D.T@w))
W3=lambda w: np.einsum('ai,bj,ck,ijkf->abcf',Ur,Ur,Ur,w.reshape(8,8,8,4)).reshape(-1)
w=rng.normal(size=2048); Vw=Ap(w)
say('   V real',np.abs(np.imag(Vw)).max()<1e-12,'norm',round(np.linalg.norm(Vw)/np.linalg.norm(w),12),'commutator with U x 1',np.abs(Ap(W3(w))-W3(np.real(Vw))).max()<1e-10)
def Kij(w,i,j):
    x=w.reshape(8,8,8,4); x=np.moveaxis(np.tensordot(Jr,x,(1,i)),0,i); return -np.moveaxis(np.tensordot(Jr,x,(1,j)),0,j).reshape(-1)
def allagree(w): x=(w+Kij(w,0,1))/2; x=(x+Kij(x,0,2))/2; return float(x@x)
p=kr(fb,fb,fb,F[0]); say('   product state |b,b,b>: Pr(all three agree) before',round(allagree(p),9),'after conserving V',round(allagree(np.real(Ap(p))),9),'bound B(3,3)=0.25')
for n in range(2,6):
    r=[]
    for m in range(2,n+1):
        cnt=0
        for s in itertools.product((1,-1),repeat=n):
            maj=1 if sum(s)>=0 else -1; o=sorted(s,key=lambda e:-e*maj); cnt+=len(set(o[:m]))==1
        r.append((cnt/2**n,sum(math.comb(n,p_) for p_ in range(n+1) if max(p_,n-p_)>=m)/2**n))
    say('G2',n,r,all(a==b for a,b in r))
open(out,'x').write('\n'.join(L)+'\n')
