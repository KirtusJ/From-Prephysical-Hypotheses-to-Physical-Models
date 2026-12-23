"""Challenger, QU2 Props 5(b') last sentence, 6, 7, 8. Real matrices. Predicates fixed before first run.
C1 (6) m=2,3, ancillas, adaptive instruments with 1-3 Kraus operators per outcome, mixtures: every sector weight = 2^-(m-1) within 1e-9.
C2 (7a, and reverse) chord reading: max leak over sampled times <= 4 eta^2 in every qualifying instance.
C3 (7a) arc reading: same bound with delta defined by arc. (Expected by hand to FAIL.)
C4 (5b') with |sin mc| in the minimum: transfer between the two aligned discs <= 4 eta^2 and leak out <= 8 eta^2.
C5 (8a) n=1, random W, c in list, qualifying kappa/|W|>0.2: bad(g=5e-4) <= bad(2e-3)/4 (max over 3 nearby g) and bad(5e-4)<1e-2.
C6 (8b) same for m=3 and 4.
C7 (8c) with J_0 of the Setting (eigenphase in (0,pi)), Wbar J_0 = J_1 Wbar for every c != pi/2.
C8 (8c last sentence) c=pi/2, m=3, Wbar an isometry, not linear: (b) fails, i.e. bad(5e-4) > 0.05 in every instance.
C9 c=pi/2 generic W, m=2 and m=3: bad > 0.05 in some instance (separates isometry failure from linearity).
C10 (n=1, unequal phases c1,cj; U_0 phase c1+cj) as C5.
C11 (scope) n_1=2,n_2=1, generic W, matched U_0: Wbar is kappa*isometry within 1e-6. (Expected by hand to FAIL; bad weight reported.)
C12 as C11 but Wbar made an isometry by construction, W has K=-1 and nonresonant parts: as C5.
Usage: python3 chal.py OUTFILE (refuses to overwrite). Seed 20261223."""
import sys, numpy as np
from functools import reduce
from scipy.linalg import expm
out=open(sys.argv[1],'x'); rng=np.random.default_rng(20261223)
def say(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n'); out.flush()
def ver(n,ok,info): say(n,'PASS' if ok else 'FAIL',info)
kr=lambda *a: reduce(np.kron,a)
j2=np.array([[0.,-1],[1,0]]); Z2=np.diag([1.,-1])
def blk(ms):
    n=sum(len(m) for m in ms); M=np.zeros((n,n)); i=0
    for m in ms: M[i:i+len(m),i:i+len(m)]=m; i+=len(m)
    return M
def rot(ph): return blk([np.cos(p)*np.eye(2)+np.sin(p)*j2 for p in ph])
def J(n): return np.kron(np.eye(n),j2)
def C(n): return np.kron(np.eye(n),Z2)
def rs(d):
    A=rng.normal(size=(d,rng.integers(1,d+1))); r=A@A.T; return r/np.trace(r)
def emb(ops,dims): return kr(*[ops.get(i,np.eye(d)) for i,d in enumerate(dims)])
def skew(d): A=rng.normal(size=(d,d)); A=A-A.T; return A/np.linalg.norm(A,2)
def nrm(A): return np.linalg.norm(A,2)
def aligned(Js):  # projector on all orientations +1
    d=len(Js[0]); P=np.eye(d)
    for K in Js[1:]: P=P@(np.eye(d)-Js[0]@K)/2
    return P
# C1
worst=0;cnt=0
for tr in range(60):
    m=2+tr%2; a=2 if m==3 else 3; dims=[2*a]*m
    rho=sum(rng.random()*kr(*[rs(2*a) for _ in range(m)]) for _ in range(3)); rho/=np.trace(rho)
    for s in range(5):
        i=rng.integers(m); d=2*a; nk=[rng.integers(1,4) for _ in range(2)]
        A=rng.normal(size=(sum(nk)*d,d)); Q,_=np.linalg.qr(A); Ks=[Q[k*d:(k+1)*d] for k in range(sum(nk))]
        outs=[Ks[:nk[0]],Ks[nk[0]:]]
        res=[sum(emb({i:K},dims)@rho@emb({i:K},dims).T for K in o) for o in outs]
        p=[np.trace(r) for r in res]; o=int(rng.random()>p[0]/sum(p)); rho=res[o]/p[o]
    Js=[emb({i:np.kron(j2,np.eye(a))},dims) for i in range(m)]; I=np.eye(len(rho))
    for sg in np.ndindex(*[2]*(m-1)):
        P=I
        for k,s in enumerate(sg): P=P@(I-(1-2*s)*Js[0]@Js[k+1])/2
        worst=max(worst,abs(np.trace(P@rho)-2.**-(m-1)));cnt+=1
ver('C1',worst<1e-9,f'sector weights tested {cnt}, worst error {worst:.2e}')
# C2/C3
def leaks(V,Pa,Pb,ts):
    w,S=np.linalg.eig(V); Si=np.linalg.inv(S); return max(nrm(Pb@((S*w**t)@Si)@Pa)**2 for t in ts)
def prop7(arc,N):
    q=0;bad=0;wr=0;ex=None
    for _ in range(N):
        n1,n2,n0=[int(rng.integers(1,3)) for _ in range(3)]; c=rng.uniform(.4,2.7); D=rng.choice([0,1e-3,.05])
        if arc: c=np.pi/2;D=0.
        t1=c+D*(rng.random(n1)-.5);t2=c+D*(rng.random(n2)-.5);t0=rng.uniform(.3,np.pi-.01,n0)
        if arc: t0=np.full(n0,np.pi-1e-3)
        U=np.kron(rot(t1),rot(t2)); dp=len(U); K=-np.kron(J(n1),J(n2)); V0=blk([U,rot(t0)]); d=len(V0)
        Pm=blk([(np.eye(dp)-K)/2,np.zeros((2*n0,2*n0))]); P0=blk([np.zeros((dp,dp)),np.eye(2*n0)])
        ph=np.concatenate([(t1[:,None]+t2).ravel(),t0]); r=2*np.sin(D/2)
        g=np.abs((ph+np.pi)%(2*np.pi)-np.pi) if arc else 2*np.abs(np.sin(ph/2))
        dl=g.min()-r
        if dl<=0: continue
        # adversarial: rotate K=-1 vectors toward E_0 by conjugation, or random left factor
        if rng.random()<.5:
            B=rng.normal(size=(d,d)); B=P0@B@Pm; B=B-B.T; B/=nrm(B); R=expm(rng.uniform(.02,.3)*dl/2*B); V=R@V0@R.T
        else: V=expm(rng.uniform(.02,.45)*dl*skew(d))@V0
        e=nrm(V-V0)
        if e>=dl/2: continue
        q+=1; b=4*(e/(dl-e))**2; L=max(leaks(V,Pm,P0,range(1,60)),leaks(V,P0,Pm,range(1,60))); 
        if L>b*(1+1e-9)+1e-20: bad+=1
        if L/b>wr: wr=L/b; ex=(round(dl,4),round(e,4),L,b)
    return q,bad,wr,ex
q=prop7(False,1500); ver('C2',q[1]==0,f'qualifying {q[0]}, violations {q[1]}, max leak/bound {q[2]:.3f} at (delta,eps,leak,bound)={q[3]}')
q=prop7(True,200); ver('C3',q[1]==0,f'qualifying {q[0]}, violations {q[1]}, max leak/bound {q[2]:.3f} at {q[3]}')
# C4
q=bad=0;wr=0
for _ in range(400):
    m=int(rng.integers(2,5)); c=rng.uniform(.2,2.9); D=rng.choice([0,1e-3,.02]); th=c+D*(rng.random(m)-.5)
    dl=2*min(abs(np.sin(j*c)) for j in range(1,m+1))-4*np.sin(m*D/4)
    if dl<=.02: continue
    U=kr(*[rot([t]) for t in th]); d=2**m; Js=[emb({i:j2},[2]*m) for i in range(m)]; P=aligned(Js); V=expm(rng.uniform(.05,.49)*dl*skew(d))@U; e=nrm(V-U)
    if e>=dl/2: continue
    q+=1; Pp=P@(np.eye(d)-1j*Js[0])/2; et=(e/(dl-e))**2
    x=leaks(V,Pp,Pp.conj(),range(1,80))/(4*et); y=leaks(V,P,np.eye(d)-P,range(1,80))/(8*et); wr=max(wr,x,y); bad+=(x>1)+(y>1)
ver('C4',bad==0,f'qualifying {q}, violations {bad}, max ratio {wr:.3f}')
# Prop 8
def setup(n1,nj,t1,tj,t0,W):
    """returns Wbar by exact spectral averaging, V0"""
    U=np.kron(rot(t1),rot(tj)); U0=rot(t0); d,d0=len(U),len(U0)
    M=np.kron(U.T,U0.T) # vec_row(U^T W U0) = (U^T kron U0^T) vec
    w,S=np.linalg.eig(M); S,_r=np.linalg.qr(S) if False else (S,0)
    sel=abs(w-1)<1e-7; Pi=(S[:,sel]@np.linalg.pinv(S)[sel]).real
    return (Pi@W.ravel()).reshape(d,d0),U,U0
def contact(rho,ns,ths,j,W,g,kap,t0):
    m=len(ns); dims=[2*n for n in ns]; U=np.kron(rot(ths[0]),rot(ths[j])); U0=rot(t0); dp,d0=len(U),len(U0)
    G=np.zeros((dp+d0,)*2); G[:dp,dp:]=W; G=G-G.T; T=round(np.pi/(2*g*kap))
    A=np.linalg.matrix_power(expm(g*G)@blk([U,U0]),T); App,Ap0,A0p,A00=A[:dp,:dp],A[:dp,dp:],A[dp:,:dp],A[dp:,dp:]
    rest=[i for i in range(m) if i not in (0,j)]; order=[0,j]+rest; dr=int(np.prod([dims[i] for i in rest]))
    r=rho.reshape(dims*2).transpose(order+[m+i for i in order]).reshape(dp*dr,dp*dr)
    UR=kr(np.eye(1),*[np.linalg.matrix_power(rot(ths[i]),T) for i in rest])
    a=np.kron(np.kron(np.eye(dims[0]),C(ns[j]))@App,UR); b=np.kron(Ap0@A0p,UR@UR)
    r=a@r@a.T+b@r@b.T
    od=[dims[i] for i in order]; inv=list(np.argsort(order)); D=int(np.prod(dims))
    return r.reshape(od*2).transpose(inv+[m+i for i in inv]).reshape(D,D)
def badw(ns,ths,Ws,kaps,t0s,g):
    b=0; dims=[2*n for n in ns]; Js=[emb({i:J(n)},dims) for i,n in enumerate(ns)]; P=aligned(Js)
    rho0=kr(*[rs(d) for d in dims])
    for f in (1,1.03,1.07):
        rho=rho0
        for j in range(1,len(ns)): rho=contact(rho,ns,ths,j,Ws[j-1],g*f,kaps[j-1],t0s[j-1])
        b=max(b,1-np.trace(P@rho))
    return b
def isok(Wb,n1,nj,tol=1e-6):
    K=-np.kron(J(n1),J(nj)); P=(np.eye(len(K))+K)/2; k=np.sqrt(np.trace(Wb.T@Wb)/Wb.shape[1])
    return k,(nrm(Wb.T@Wb-k*k*np.eye(Wb.shape[1]))<tol*k*k and nrm(Wb@Wb.T-k*k*P)<tol*k*k)
def run8(name,cs,m,N,uneq=False):
    tot=q=bad=lin=0; ws=0;wr=0
    for c in cs:
        for _ in range(N):
            tot+=1; ph=[c]*m
            if uneq: ph=list(rng.uniform(.4,2.7,m))
            ths=[[p] for p in ph]; t0s=[[ph[0]+ph[j]] for j in range(1,m)]; Ws=[];ks=[];ok=True
            for j in range(1,m):
                W=rng.normal(size=(4,2)); Wb,_,_=setup(1,1,ths[0],ths[j],t0s[j-1],W); k,i=isok(Wb,1,1); ok&=i and k/nrm(W)>.2; Ws.append(W/nrm(W));ks.append(k/nrm(W))
                if uneq: s=[abs(np.sin(x)) for x in (ph[0]+ph[j],ph[0],ph[j])]; ok&=min(s)>.2
                J1=np.kron(j2,np.eye(2)); J0=j2*np.sign(np.sin(t0s[j-1][0])); lin+=(nrm(J1@Wb-Wb@J0)>1e-6*k)
            if not ok: continue
            q+=1; b1=badw([1]*m,ths,Ws,ks,t0s,2e-3); b2=badw([1]*m,ths,Ws,ks,t0s,5e-4)
            bad+=not(b2<=b1/4 and b2<1e-2); ws=max(ws,b2); wr=max(wr,b2/b1)
    ver(name,bad==0 and q>0,f'm={m} instances {tot} qualifying {q} violations {bad} worst bad(5e-4)={ws:.2e} worst ratio {wr:.3f}; contacts where literal J0-linearity fails: {lin}')
    return lin
cs=[.3,.6,1.,1.3,1.8,2.2,2.8]
l=run8('C5',cs,2,10); run8('C6',cs,3,6); run8('C6',cs,4,2)
L=[]
for c in cs: 
    Wb,_,_=setup(1,1,[c],[c],[2*c],rng.normal(size=(4,2))); L.append((c,bool(nrm(np.kron(j2,np.eye(2))@Wb-Wb@(j2*np.sign(np.sin(2*c))))<1e-6)))
ver('C7',all(x for _,x in L),L)
c=np.pi/2; Kp=(np.eye(4)-np.kron(j2,j2))/2; w,S=np.linalg.eigh(Kp); B=S[:,w>.5]; Bm=S[:,w<.5]
r8=[];r9={2:[],3:[]}
J1=np.kron(j2,np.eye(2))
for k in range(8):
    Ws=[]
    for j in range(2): Ws.append(B@(np.linalg.qr(rng.normal(size=(2,2)))[0]@(Z2 if k%2 else np.eye(2)))+Bm@rng.normal(size=(2,2))*.5)
    ldef=[min(nrm(J1@B@B.T@W-B@B.T@W@(s*j2)) for s in (1,-1)) for W in Ws]
    r8.append((badw([1]*3,[[c]]*3,Ws,[1,1],[[np.pi]]*2,2e-3),badw([1]*3,[[c]]*3,Ws,[1,1],[[np.pi]]*2,5e-4)))
    for m in (2,3):
        Ws=[];ks=[]
        for j in range(m-1): W=rng.normal(size=(4,2)); kk=nrm(B.T@W)*0+np.sqrt(np.sum((B.T@W)**2)/2); Ws.append(W);ks.append(kk)
        r9[m].append(badw([1]*m,[[c]]*m,Ws,ks,[[np.pi]]*(m-1),5e-4))
ver('C8',all(b>.05 for _,b in r8),'isometric Wbar c=pi/2 m=3 (bad 2e-3, bad 5e-4): '+str([(f'{a:.1e}',f'{b:.1e}') for a,b in r8]))
ver('C9',max(r9[2]+r9[3])>.05,f'generic W: m=2 {np.round(r9[2],3)} m=3 {np.round(r9[3],3)}')
run8('C10',[0],2,40,True); run8('C10',[0],3,15,True)
iso=0;bw=[];ok12=[]
for k in range(10):
    t1=[.8,1.1] if k%2 else [1.,1.]; tj=[1.]; t0=[x+1. for x in t1]; n0=2
    W=rng.normal(size=(8,4)); W/=nrm(W); Wb,U,U0=setup(2,1,t1,tj,t0,W); kk,i=isok(Wb,2,1); iso+=i; bw.append(badw([2,1],[t1,tj],[W],[kk],[t0],5e-4))
    # constructed: natural map u_a -> u_a (x) v, normalised
    X=np.zeros((8,4))
    for a in range(2):
        E=np.zeros((8,2)); s=slice(4*a,4*a+4); x=np.eye(2)[:,0]; f=Kp@np.kron(x,x); f/=np.linalg.norm(f); E[s,0]=f; E[s,1]=J1@f; X[:,2*a:2*a+2]=E
    W2=X+.5*(W-Wb); wb,_,_=setup(2,1,t1,tj,t0,W2); k2,i2=isok(wb,2,1); b1,b2=[badw([2,1],[t1,tj],[W2],[k2],[t0],g) for g in (2e-3,5e-4)]; ok12.append((bool(i2),f'{b1:.1e}',f'{b2:.1e}',bool(b2<b1/4)))
ver('C11',iso==10,f'isometric {iso}/10; bad weight at g=5e-4 {np.round(bw,3)}')
ver('C12',all(a[0] and a[3] for a in ok12),ok12)
