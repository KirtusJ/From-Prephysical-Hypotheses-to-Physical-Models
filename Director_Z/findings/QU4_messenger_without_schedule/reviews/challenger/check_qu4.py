#!/usr/bin/env python3
"""Referee check of QU4 NOTE.md, own program. Usage: check_qu4.py OUTPUT.json   (seed 20261224; refuses to overwrite)

Predicates, fixed before the first run. Each prints the number of qualifying instances.
C0  control: 2 maximally mixed bits + known bit, all 8! permutations reduced to: least entropy rise of bit 3 over all
    injections of the 4 initial states into the 4 states with bits 1,2 equal is 1 bit.
P1  Thm 1: for n=2,3,4 and every site tuple in {-1..5}^(n-1): block entries in {0,+-1}, 2^(2n-1) non-zeros per row and
    column, B^T B = 2^(2n-1). (integers)
P2  Thm 1: n=2 launch y in 0..-15, n=3 all pairs in 0..-8: from every part vector, p=0, every q: (1-K_1j)psi = 0 at every tick
    after the last messenger passed site 4, for 12 more ticks. (integers)
P3  Thm 1: n=2, random integer vector entangled over launch sites 0..-6, parts, q (20 draws): same.
P4  start p=1: (1+K)psi=0 (Cor 5), n=2, all launches 0..-7; p maximally mixed gives 1/2.
P5  hidden schedule, n=2 (EXPECT works): contacts 1,2 exchanged; contacts moved to sites (0,3,8,10,17).
P5x (EXPECT fails) launch at y=1,2,3,4; reversal before second toss; dwell of two ticks at part 1; eigenphases (pi/4, 3pi/4).
P6  Prop 2: messenger packet on sites -60..0, part 2 in orientation s, part 1 in s1: if s1=s p=1 only and momentum distribution
    unchanged; if s1=-s p=0 only and distribution displaced by -2sc (k -> k - s pi/2), error < 1e-10. WV0=V0W on y<=-1 < 1e-12.
P7  entropy of messenger after pass, maximally mixed parts: sharp site 1 bit (n=2), 2 bits (n=3); recorded for a wide packet and
    asked: does it stay 1? (EXPECT not: records value)
P8  Thm 4 epsilon form: random and near-aligning orthogonal maps, n=2,3, m=2..n, F dims 1..8, random phi: slack >= -1e-9.
P9  Cor 5: random orthogonal maps, F maximally mixed: P(agree)=2^(1-m), 1e-10.
P10 Prop 3: n=2,3, ancilla spectra satisfying hypothesis (tested) and random commuting orthogonal map: commutator with P_|Q| < 1e-9.
    For c=pi/4 list n for which "jc/pi no integer, j<=n-1" holds; for n=5 give a conserving map changing P(|Q|=5).
P11 Prop 6: rings N=3..12 integers: S A S = A^T second signing; fails for first signing; S J S = -J.
P12 Prop 7: 0<=theta-pi/4<=k^2/2 on 10^5 k in [0,pi]; sup of exact wrong weight over (k,k',K) / kappa^4 <= 1 for kappa in (0,pi/2];
    ring N=24 direct simulation with random real entangled states, |k|<=kappa, all launches 0..-7: weight <= kappa^4.
P13 whole band: localized product states on N=3..10: is the weight of K=-1 equal to 1/2 (1e-10)? value recorded per N;
    momenta (0, pi) recorded.
P14 n=3 walkers: with both messengers at part 1, is U^(-3) a matrix with entries 0,+-2^(-1/2), two per column? recorded.
P15 known pure parts e0,e0 go to K=+1 by an orthogonal map with no F at all.
P16 copy of p between sites 1 and 2 gives weight 1/2 of K=-1 for 50 random real part states (1e-12).
P17 pure real parts: is the path register of a used messenger maximally mixed? recorded.
"""
import sys, os, json, itertools, math
import numpy as np
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite "+out)
rng=np.random.default_rng(20261224)
R={}
def rec(k,ok,n,**kw):
    R[k]=dict(ok=bool(ok),instances=int(n),**kw); print(k,R[k],flush=True)
u=np.array([[1,-1],[1,1]]); J=np.array([[0,-1],[1,0]]); s=np.array([[1,1],[1,-1]]); ui=u.T
def U1(k): return u@np.linalg.matrix_power(-J,k)
def app(M,psi,ax,sl=None):
    return np.moveaxis(np.tensordot(M,psi,axes=(1,ax)),0,ax)
TAB=dict(t1=0,c1=1,cj=2,t2=3,r=4)
def step(psi,ys,n,tab=TAB,u2=None,dwell=()):
    """psi axes: n parts, n-1 p, n-1 q, rest. returns unnormalised integer step"""
    m=n-1; res=np.zeros_like(psi)
    pu=u if u2 is None else u2
    for ps in itertools.product((0,1),repeat=m):
        idx=[slice(None)]*psi.ndim
        for a in range(m): idx[n+a]=slice(ps[a],ps[a]+1)
        x=psi[tuple(idx)]
        k=sum(1 for a in range(m) if ys[a]==tab['c1'] and ps[a]==1)
        x=app(U1(k),x,0)
        for a in range(m):
            M=pu
            if ys[a]==tab['cj'] and ps[a]==1: M=pu.T
            if ys[a]==tab['r'] and ps[a]==0: M=s
            x=app(M,x,1+a)
        res[tuple(idx)]=x
    for a in range(m):
        res=app(s,res,(n if ys[a] in (tab['t1'],tab['t2']) else n+m)+a)
    return res,tuple(y+1 for y in ys)
def red(psi):
    while psi.any() and not (psi&1).any(): psi=psi>>1
    return psi
def JJ(psi,j): return app(J,app(J,psi,0),j)      # J_1 J_{j+1}
def misal(psi,j): return psi+JJ(psi,j)            # 2*(1-K)/2
def align(psi,j): return psi-JJ(psi,j)
def H(ps):
    ps=np.asarray(ps,float); ps=ps[ps>1e-15]; return float(-(ps*np.log2(ps)).sum())
def S(rho): return H(np.linalg.eigvalsh(rho))
def h(e): return H([e,1-e])
# C0
eq=[(0,0,0),(0,0,1),(1,1,0),(1,1,1)]
rises=[H([sum(1 for v in im if v[2]==0)/4,sum(1 for v in im if v[2]==1)/4]) for im in itertools.permutations(eq)]
rec('C0',abs(min(rises)-1)<1e-12,len(rises),least_rise_bits=min(rises))
# P1
ok=True;cnt=0
for n in (2,3,4):
    d=2**(2*n-1); D=2**(3*n-2)
    for ys in itertools.product(range(-1,6),repeat=n-1):
        if n==4 and list(ys)!=sorted(ys): continue
        B=step(np.eye(D,dtype=np.int64).reshape((2,)*(3*n-2)+(D,)),ys,n)[0].reshape(D,D)
        f=B.astype(float)
        ok&=set(np.unique(B))<={-1,0,1} and (np.abs(B).sum(0)==d).all() and (np.abs(B).sum(1)==d).all() and (f.T@f==d*np.eye(D)).all()
        cnt+=1
rec('P1',ok,cnt,note='n=4 sorted site tuples only')
def launch(ys,n,p0=0,extra=12,**kw):
    m=n-1; nq=2**(n+m)
    psi=np.zeros((2,)*(3*n-2)+(nq,),dtype=np.int64)
    for i,(pt,q) in enumerate(itertools.product(itertools.product((0,1),repeat=n),itertools.product((0,1),repeat=m))):
        psi[pt+(p0,)*m+q+(i,)]=1
    last=kw.get('tab',TAB)['r']; bad=[];
    done=0
    while done<extra:
        psi,ys=step(psi,ys,n,**kw); psi=red(psi)
        if min(ys)>last:
            done+=1
            bad.append((any(misal(psi,j).any() for j in range(1,n)),any(align(psi,j).any() for j in range(1,n))))
    return bad,psi
ok=True;cnt=0
for y in range(0,-16,-1): ok&=not any(b[0] for b in launch((y,),2)[0]); cnt+=1
for ys in itertools.product(range(0,-9,-1),repeat=2): ok&=not any(b[0] for b in launch(ys,3)[0]); cnt+=1
ok&=not any(b[0] for b in launch((0,-1,-1),4,extra=3)[0]); cnt+=1
rec('P2',ok,cnt)
# P3 full track vector
def track_run(vec,y0,T,n=2):
    """vec: dict y-> array(2,2,2,2) (part1,part2,p,q). messenger sites stay orthogonal"""
    v={y:a.copy() for y,a in vec.items()}
    for _ in range(T):
        w={}
        for y,a in v.items():
            b,(yy,)=step(a[...,None],(y,),2); w[yy]=b[...,0]
        g=all(not (b&1).any() for b in w.values()) if all(b.dtype.kind=='i' for b in w.values()) else False
        v={y:(b>>1 if g else b) for y,b in w.items()}
    return v
ok=True
for _ in range(20):
    vec={}
    for y in range(-6,1):
        a=np.zeros((2,)*4,dtype=np.int64); a[:,:,0,:]=rng.integers(-9,10,(2,2,2)); vec[y]=a
    for T in (11,12,17): ok&=not any(misal(b,1).any() for b in track_run(vec,0,T).values())
rec('P3',ok,20)
ok=all(not any(b[1] for b in launch((y,),2,p0=1)[0]) for y in range(0,-8,-1)); rec('P4',ok,8)
t1=dict(t1=0,c1=2,cj=1,t2=3,r=4); t2=dict(t1=0,c1=3,cj=8,t2=10,r=17)
ok=all(not any(b[0] for b in launch((y,),2,tab=t)[0]) for t in (t1,t2) for y in range(0,-8,-1)); rec('P5',ok,16)
fails={}
for y in (1,2,3,4): fails[f'launch_y={y}']=all(b[0] for b in launch((y,),2)[0])
fails['reversal_before_toss']=all(b[0] for b in launch((0,),2,tab=dict(t1=0,c1=1,cj=2,t2=4,r=3))[0][1:])
# dwell two ticks at part 1: product of contacts (-J1)^2(-J2)
def readout(phase1,phase2):
    """weight K=-1 after pass for maximally mixed parts; branch factor phase1 (on part1) x phase2"""
    G=np.kron(phase1,phase2); K=-np.kron(J,J); S2=np.kron(np.eye(2),s/math.sqrt(2))
    B0=S2@(np.eye(4)+G)/2; B1=(np.eye(4)-G)/2; P=(np.eye(4)-K)/2
    return float((np.trace(P@B0@B0.T)+np.trace(P@B1@B1.T))/4)
fails['weight_Kminus_dwell2']=readout(J@J,-J)
u3=np.array([[-1,-1],[1,-1]])
b=launch((0,),2,u2=u3)[0]; fails['phases_pi4_3pi4']=dict(misaligned=all(x[0] for x in b),exactly_opposite=not any(x[1] for x in b),weight=readout(-J,J))
rec('P5x',all(fails[f'launch_y={y}'] for y in (1,2,3,4)) and fails['reversal_before_toss'] and fails['weight_Kminus_dwell2']>.1 and fails['phases_pi4_3pi4']['misaligned'],7,detail=fails)
# P6
def frun(vec,T):
    v=vec
    for _ in range(T):
        w={}
        for y,a in v.items():
            b,(yy,)=step(a[...,None],(y,),2); w[yy]=b[...,0]/math.sqrt(8)
        v=w
    return v
def free(v,t):
    c=np.linalg.matrix_power((u if t>0 else u.T)/math.sqrt(2),abs(t)); sg=np.linalg.matrix_power(s/math.sqrt(2),abs(t))
    return {y+t:app(sg,app(c,app(c,a,0),1),3) for y,a in v.items()}
Lk=512
def mom(v,p):
    arr=np.zeros((2,2,2,Lk),complex)
    for y,a in v.items(): arr[...,y%Lk]=a[:,:,p,:]
    return (abs(np.fft.fft(arr,axis=-1))**2).sum((0,1,2))/Lk
ei={+1:np.array([1,-1j])/math.sqrt(2),-1:np.array([1,1j])/math.sqrt(2)}  # J v = s i v
for sg in (1,-1): assert np.allclose(J@ei[sg],sg*1j*ei[sg])
ok=True;cnt=0;err=0
for k0 in (0.0,0.7,-2.1):
  for width in (3.,12.):
    amp={y:np.exp(-((y+30)/width)**2/2+1j*k0*y) for y in range(-60,1)}; nn=math.sqrt(sum(abs(a)**2 for a in amp.values()))
    for s1,s2 in itertools.product((1,-1),repeat=2):
        vec={}
        for y,a in amp.items():
            t=np.zeros((2,)*4,complex); t[:,:,0,0]=np.outer(ei[s1],ei[s2])*a/nn; vec[y]=t
        f=free(frun(vec,70),-70)
        i0=mom(vec,0); a0,a1=mom(f,0),mom(f,1)
        if s1==s2: e=max(abs(a0).max(),abs(a1-i0).max())
        else: e=max(abs(a1).max(),abs(a0-np.roll(i0,-s2*Lk//4)).max())
        up={y:a for y,a in vec.items() if y<=-1}
        l=free(frun(free(up,1),70),-70); r=free(free(frun(up,70),-70),1)
        e=max(e,max(abs(l[y]-r[y]).max() for y in l)); err=max(err,e); cnt+=1
rec('P6',err<1e-10,cnt,err=err)
# P7 messenger entropy, maximally mixed parts; from integer/float map
def mess_entropy(amp):
    ys=sorted(amp); nn=math.sqrt(sum(abs(a)**2 for a in amp.values())); cols=[]
    for i in range(4):
        vec={}
        for y in ys:
            t=np.zeros((2,)*4,complex); t[i//2,i%2,0,0]=amp[y]/nn; vec[y]=t
        f=frun(vec,-ys[0]+6)
        cols.append(np.stack([f[y] for y in sorted(f)]))   # y,p1,p2,p,q
    M=np.stack(cols).transpose(1,4,5,0,2,3).reshape(len(ys)*4,-1)/2
    return S(M@M.conj().T)
e1=mess_entropy({0:1.}); e1b=mess_entropy({-5:1.}); ew=mess_entropy({y:np.exp(-((y+20)/7)**2/2) for y in range(-40,1)}); e2=mess_entropy({0:1.,-1:1.})
_,psi=launch((0,-3),3,extra=1); psi=psi.astype(float)
sel=psi.reshape(8,4,4,8,4)[:,:,:,:,0]; M=sel.transpose(1,2,0,3).reshape(16,-1); rho=M@M.T; e3=S(rho/np.trace(rho))
rec('P7',abs(e1-1)<1e-9 and abs(e1b-1)<1e-9 and abs(e3-2)<1e-9,3,sharp_n2=e1,sharp_n3=e3,wide_packet_n2=ew,two_sites_n2=e2)
# P8,P9
def orth(D): q,r=np.linalg.qr(rng.normal(size=(D,D))); return q*np.sign(np.diag(r))
def Pagree(n,m):
    D=2**n; P=np.eye(D)
    for j in range(1,m):
        ops=[np.eye(2)]*n; ops[0]=J; ops[j]=J; X=ops[0]
        for o in ops[1:]: X=np.kron(X,o)
        P=P@(np.eye(D)-X)/2
    return P
def expm_skew(X):
    w,v=np.linalg.eigh(1j*X); return ((v*np.exp(-1j*w))@v.conj().T).real
low=9;cnt=0;c5=0
for n in (2,3):
    # exact aligner on parts x F(2^(n-1)): from P2 psi restricted: build isometry via projectors: known-vector control
    for trial in range(120):
        dF=int(rng.integers(1,9)); D=2**n; O=orth(D*dF)
        if trial%2 and dF>=2**(n-1):
            # near aligner: send span(parts x f0) into range(P x 1), plus small rotation
            P=np.kron(Pagree(n,n),np.eye(dF)); w,v=np.linalg.eigh(P); v=v[:,::-1]
            src=[i*dF for i in range(D)]; rest=[i for i in range(D*dF) if i%dF]
            O=np.zeros((D*dF,)*2); O[:,src+rest]=v; X=rng.normal(size=(D*dF,)*2); O=expm_skew((X-X.T)*rng.choice([0,.003,.01,.03,.1]))@O
            f=np.zeros(dF); f[0]=1
        else: f=rng.dirichlet(np.ones(dF)*.3)
        rho=np.kron(np.eye(D)/D,np.diag(f)); rf=O@rho@O.T; r4=rf.reshape(D,dF,D,dF)
        rp=np.einsum('iaja->ij',r4); rF=np.einsum('iaib->ab',r4); rise=S(rF)-H(f)
        rm=(O@(np.eye(D*dF)/(D*dF))@O.T).reshape(D,dF,D,dF); rmp=np.einsum('iaja->ij',rm)
        for m in range(2,n+1):
            P=Pagree(n,m); e=min(1,max(0,1-np.trace(P@rp))); low=min(low,rise-((1-e)*(m-1)-h(e))); cnt+=1
            c5=max(c5,abs(np.trace(P@rmp)-2.**(1-m)))
rec('P8',low>-1e-9,cnt,least_slack=low); rec('P9',c5<1e-10,cnt,err=c5)
# P10 blocks on complexification: random commuting unitary; signs strings diag
ok=True;cnt=0;worst=0;rej=0
for trial in range(200):
    n=int(rng.integers(2,4)); c=rng.uniform(.1,3); 
    ph=rng.uniform(0,math.pi,3); ph=np.concatenate([ph,-ph,ph,-ph])
    bad=any(abs(np.exp(1j*(a-b))-np.exp(2j*j*c))<1e-3 for a in ph for b in ph for j in range(1,n)) or any(abs(np.exp(2j*j*c)-1)<1e-3 for j in range(1,n))
    if bad: rej+=1; continue
    Q=np.array([sum(z) for z in itertools.product((1,-1),repeat=n)]); tot=np.exp(1j*(np.add.outer(Q*c,ph))).ravel(); q=np.repeat(abs(Q),len(ph))
    X=rng.normal(size=(len(tot),)*2)+1j*rng.normal(size=(len(tot),)*2); X=X*(abs(np.subtract.outer(tot,tot))<1e-9)
    V,_=np.linalg.qr(X); assert abs(V*tot-tot[:,None]*V).max()<1e-8
    worst=max(worst,abs(V*(q[:,None]!=q[None,:])).max()); cnt+=1
hyp=[n for n in range(2,12) if all(j%4 for j in range(1,n))]
Q=np.array([sum(z) for z in itertools.product((1,-1),repeat=5)]); 
A5=int((abs(Q)==5).sum()); same=abs(np.exp(5j*math.pi/4)-np.exp(-3j*math.pi/4))<1e-12
rec('P10',worst<1e-9,cnt,rejected=rej,worst=worst,n_allowed_at_c_pi4=hyp,n5_phase_Q5_equals_Qminus3=same,n5_P_all_agree_initial=A5/32,n5_P_all_agree_reachable_by_conserving_map=(A5+int((abs(Q)==3).sum()))/32)
# P11
def ring(N,sign):
    A=np.zeros((2*N,2*N),dtype=int)  # (x,0)=R,(x,1)=L
    for x in range(N):
        for c in (0,1):
            A[2*((x+1)%N),2*x+c]+= -1 if (sign==2 and c==1) else 1
            A[2*((x-1)%N)+1,2*x+c]+= -1 if (sign==1 and c==1) else 1
    return A
ok=True;f1=True
def Jof(Us):
    K=(Us-Us.T)/2; w,v=np.linalg.eigh(K.T@K); return K@(v/np.sqrt(w))@v.T
for N in range(3,13):
    Sg=np.kron(np.eye(N,dtype=int),s); A=ring(N,2); ok&=(Sg@A@Sg==2*A.T).all() and (A.T@A==2*np.eye(2*N)).all()
    JJJ=Jof(A/math.sqrt(2)); ok&=abs(Sg@JJJ@Sg/2+JJJ).max()<1e-10
    B=ring(N,1); f1&=not (Sg@B@Sg==2*B.T).all()
rec('P11',ok and f1,10,first_signing_fails=f1)
# P12
k=np.linspace(0,math.pi,100001); th=np.arccos(np.cos(k)/math.sqrt(2)); g=th-math.pi/4
o1=(g>=-1e-12).all() and (g<=k*k/2+1e-12).all(); mr=0
for kap in np.linspace(.01,math.pi/2,120):
    t=np.arccos(np.cos(np.linspace(0,kap,60))/math.sqrt(2)); a,b=np.meshgrid(t,t)
    mr=max(mr,(np.cos(a+b)**2).max()/kap**4,(np.sin(a-b)**2).max()/(kap**4/4))
def walkpass(N,psi,y,Us,Js):
    """psi (2N,2N) real; one messenger y launch; returns weight of K=-1 after passing, direct tick simulation"""
    d=2*N; Sg=np.kron(np.eye(N),s/math.sqrt(2)); hh=s/math.sqrt(2)
    v=np.stack([psi,np.zeros_like(psi)])
    while y<=6:
        a,b=v
        M1=[Us,Us.T if y==1 else Us]; M2=[Sg if y==4 else Us,Us.T if y==2 else Us]
        v=np.stack([M1[p]@v[p]@M2[p].T for p in (0,1)])
        if y in (0,3): v=np.tensordot(hh,v,axes=(1,0))
        y+=1
    P=(v+np.stack([Js@x@Js.T for x in v]))/2     # (1-K)/2 , K=-J1J2
    return float((P**2).sum())
N=24;Us=ring(N,2)/math.sqrt(2);Js=Jof(Us); worst=0;cnt=0;viol=0
x=np.arange(N)
for mk in (0,1,2,3,4,5,6):
    F=[np.ones(N)]+[f(2*math.pi*m*x/N) for m in range(1,mk+1) for f in (np.cos,np.sin)]
    Bk=np.linalg.qr(np.array(F).T)[0]; Bk=np.kron(Bk,np.eye(2)); kap=2*math.pi*mk/N
    for tr in range(8):
        C=rng.normal(size=(Bk.shape[1],)*2) if tr%2 else np.outer(rng.normal(size=Bk.shape[1]),rng.normal(size=Bk.shape[1]))
        ps=Bk@C@Bk.T; ps/=np.linalg.norm(ps); w=walkpass(N,ps,-tr,Us,Js); cnt+=1
        viol+= w>kap**4+1e-12
        if mk: worst=max(worst,w/kap**4)
rec('P12',o1 and mr<=1+1e-9 and viol==0,cnt,sup_ratio_formula=float(mr),sup_ratio_ring=worst)
# P13
vals={}
for N in range(3,11):
    Us=ring(N,2)/math.sqrt(2);Js=Jof(Us); ps=np.zeros((2*N,2*N)); ps[0,2]=1; vals[N]=walkpass(N,ps,-1,Us,Js)
N=8;Us=ring(N,2)/math.sqrt(2);Js=Jof(Us); a=np.kron(np.ones(N),[1,0])/math.sqrt(N); b=np.kron((-1.)**np.arange(N),[1,0])/math.sqrt(N)
rec('P13',all(abs(v-.5)<1e-10 for v in vals.values()),len(vals),weight_by_N=vals,momenta_0_pi=walkpass(N,np.outer(a,b),0,Us,Js),momenta_pi_pi=walkpass(N,np.outer(b,b),0,Us,Js))
# P14
A=ring(8,2); X=np.linalg.matrix_power(A.T,3); rec('P14',False if len(np.unique(abs(X)))>2 or (abs(X)>0).sum(0).max()>2 else True,1,entries_of_2sqrt2_Uinv3=np.unique(X).tolist(),nonzeros_per_column=int((X!=0).sum(0).max()))
# P15
w=np.array([1,0,0,-1])/math.sqrt(2); e=np.array([1.,0,0,0]); r=e-w; Rf=np.eye(4)-2*np.outer(r,r)/(r@r)
rec('P15',np.allclose(Rf@e,w) and np.allclose(-np.kron(J,J)@w,w),1)
# P16, P17
er=0; ent=[]
for i in range(50):
    ps=rng.normal(size=4); ps/=np.linalg.norm(ps); K=-np.kron(J,J); P=(np.eye(4)-K)/2; S2=np.kron(np.eye(2),s/math.sqrt(2)); Un=np.kron(u,u)/2
    a=ps/math.sqrt(2); b=np.kron(-J,-J)@ps/math.sqrt(2)     # p=0,1 branches, now incoherent
    wt=sum(np.linalg.norm(P@S2@x/math.sqrt(2))**2+np.linalg.norm(P@x/math.sqrt(2))**2 for x in (a,b)); er=max(er,abs(wt-.5))
    a1=rng.normal(size=2);a2=rng.normal(size=2); ps=np.kron(a1,a2);ps/=np.linalg.norm(ps); G=np.kron(-J,-J)
    B=np.stack([S2@(ps+G@ps)/2,(ps-G@ps)/2]); ent.append(S(B@B.T))
rec('P16',er<1e-12,50,err=er); rec('P17',min(ent)>1-1e-9,50,min_entropy=min(ent),max_entropy=max(ent))
with open(out,'x') as f: json.dump(R,f,indent=1,default=str)
