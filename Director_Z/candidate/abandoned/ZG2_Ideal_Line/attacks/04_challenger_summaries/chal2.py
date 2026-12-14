"""ZG2 challenger 2: own program from SPECIFICATION.md section 1. Seed 20261205. Usage: python3 chal2.py (no args).
Result file chal2_result.txt, refuses overwrite. Line window x in [-L,L], L=40, states supported in [-6,6], t<=8 (no wrap).
TV convention: half the L1 distance. Numeric tolerance 1e-10 (double precision; quantities are sums of <=200 terms of size <=1,
rounding ~1e-14; measured separations are reported so the threshold can be judged).
PREDICATES (fixed before first run; PASS means the files' sentence is reproduced):
 P1  R1 exact (Z[zeta8]): square==count at every site ticks 1,2,3; tick4 site -2: 6/16 vs 4/16; TV tick4 = 1/8.
 P2  grid theta=k*pi/48, k=0..47 (covers [0,pi)): first tick with square!=count from (0,+1) is 3 unless theta=pi/4 mod pi/2, where it is 4.
 P2b fine scan 20000 thetas in [0,pi): the tick-3 TV vanishes only near pi/4, 3pi/4 (report zeros).
 P3  R2: W_{th+pi}=W_th G; G W=-W G; W_{th+pi}^t = sign * W^t G^t ; position weights equal for th,th+pi from 50 random complex states, t<=8.
 P3b K W_th K = W_{-th}; weights equal for th,-th from 50 random REAL states; exists complex state where they differ (report max TV).
 P3c boundary: at th=pi/2 and th=pi weights for th,-th agree from complex states (hypothesis-free corner).
 P3d th -> th+pi/2 is NOT a period (exists instance differing).
 P4  R3: formula pi_t for t=1..7, 50 random density matrices (rank 3, complex), random V; max abs error <1e-10.
 P4b r=0 states (hypothesis tested per state; count qualifying): vertex read == count all t=1..7. r!=0: differs at t=1.
 P4c site read == vertex read (as states) from single vertex; exists state where the states differ; and do POSITIONS differ there?
 P4d H-eigenbasis read: position distribution differs from count (and from square) from start vertex, and from each of 50 random states (count how many differ).
 P4e y-basis read ((|+> +- i|->)/sqrt2): same positions as vertex read from 50 random states; state differs.
 P5  R4 literal: W_E=F S C, F=e^{i Phi x}, Phi=-theta, start G sigma_z psi, G=i^x. (a) single vertex start: equal. (b) one site, both rails: equal?
     (c) random multi-site psi: equal?  (d) with start F^{-1}... variants: F G sz psi, F^{-1} G sz psi : equal? (e) same vector both sides: differ?
 P6  R5 on rings: ||W^m + 1|| for m even, ||W^{2m}-1|| for m odd, theta=2 pi n/m coprime, m<=12, ring N=m*16 (N=16 for m=8 too). Compare 2*2^{-m/4}, 2*2^{-m/2}. Also report ||W^m - 1|| for m even (sign).
 P7  ANSWERS: band gap min_k |lam1-lam2| = sqrt2.
 P8  ANSWERS 'force needs complex numbers': with gains +-1 (V in pi Z, arbitrary sign pattern s(x)) position weights from (0,+1) equal those of V=0 for t<=8?
     tested: s=-1 at site 0 only; V=pi x(x+1)/2; 20 random sign patterns. PASS = no effect in all. (FAIL means a real potential does act.)
 P9  10 ticks -> 1024 histories from a vertex; 0.883/0.273 rounding of 226/256, 70/256.
"""
import os,sys,numpy as np
from math import pi,gcd,comb
from control import run,norm
RES="chal2_result.txt"
if os.path.exists(RES): sys.exit("refuse to overwrite "+RES)
rng=np.random.default_rng(20261205); out=[]
def P(name,ok,info=""): out.append(f"{name}: {'PASS' if ok else 'FAIL'} {info}"); print(out[-1])
L=40; n=2*L+1; D=2*n; TOL=1e-10
idx=lambda x,a:2*(x+L)+(0 if a==1 else 1)
xs=np.arange(-L,L+1)
Hc=np.array([[1,1],[1,-1]])/np.sqrt(2)
def Smat(ring=False,N=None):
    S=np.zeros((D,D))
    for x in xs:
        if x+1<=L:S[idx(x+1,1),idx(x,1)]=1
        if x-1>=-L:S[idx(x-1,-1),idx(x,-1)]=1
    return S
S=Smat(); Hm=np.kron(np.eye(n),Hc)
def Mdiag(V): return np.repeat(np.exp(-1j*V),2)
def Wof(V): return S@Hm@np.diag(Mdiag(V))
def pos(v): return (np.abs(v)**2).reshape(n,2).sum(1)
def posr(rho): return np.real(np.diag(rho)).reshape(n,2).sum(1)
def Bt(t):
    b=np.zeros(2*t+1)
    for k in range(-t,t+1):
        if (t+k)%2==0:b[k+t]=comb(t,(t+k)//2)/2**t
    return b
def conv(t,q): return np.convolve(q,Bt(t))[t:t+n] if t>0 else q.copy()
def vtx(x,a): v=np.zeros(D,complex); v[idx(x,a)]=1; return v
def rstate(real=False,w=6):
    v=np.zeros(D,complex)
    for x in range(-w,w+1):
        for a in(1,-1): v[idx(x,a)]=rng.normal()+(0 if real else 1j*rng.normal())
    return v/np.linalg.norm(v)
tv=lambda p,q:0.5*np.abs(p-q).sum()
# P1
R=run(8); ok=True
for t in (1,2,3):
    A,N=R[t-1]
    for x in range(-t,t+1):
        r=sum(norm(A.get((x,a),(0,)*4))[0] for a in(1,-1)); s=sum(norm(A.get((x,a),(0,)*4))[1] for a in(1,-1))
        ok&=(s==0 and r==sum(N.get((x,a),0) for a in(1,-1)))
A,N=R[3]; sq={x:sum(norm(A.get((x,a),(0,)*4))[0] for a in(1,-1)) for x in range(-4,5)}
irr=[sum(norm(A.get((x,a),(0,)*4))[1] for a in(1,-1)) for x in range(-4,5)]
ct={x:sum(N.get((x,a),0) for a in(1,-1)) for x in range(-4,5)}
l1=sum(abs(sq[x]-ct[x]) for x in sq)
P("P1",ok and sq[-2]==6 and ct[-2]==4 and l1*2==16*2*2//2 and not any(irr),f"tick4 square/16={sq} count/16={ct} L1/16={l1} TV={l1}/32 sqrt2parts={irr}")
# P2
def firstdiff(th,T=8):
    W=Wof(th*xs); v=vtx(0,1); q0=pos(v)
    for t in range(1,T+1):
        v=W@v
        d=tv(pos(v),conv(t,q0))
        if d>TOL:return t,d
    return None,0
fd={k:firstdiff(k*pi/48) for k in range(48)}
exc=[k for k in fd if fd[k][0]!=3]
P("P2",exc==[12,36] and all(fd[k][0]==4 for k in exc),f"k with first diff !=3: {[(k,fd[k]) for k in exc]}; min tick-3 TV elsewhere={min(fd[k][1] for k in fd if fd[k][0]==3):.4g}; theta=0:{fd[0]} theta=pi/2:{fd[24]}")
def tv3(th):
    W=Wof(th*xs); v=vtx(0,1)
    for _ in range(3): v=W@v
    return tv(pos(v),conv(3,pos(vtx(0,1))))
ths=np.linspace(0,pi,20000,endpoint=False); d3=np.array([tv3(t) for t in ths])
mins=[ (ths[i]/pi) for i in range(len(ths)) if d3[i]<1e-3]
P("P2b",all(abs(m-.25)<.01 or abs(m-.75)<.01 for m in mins),f"theta/pi with tick3 TV<1e-3: range {min(mins):.4f}..{max(mins):.4f}, n={len(mins)}; distinct clusters near {sorted(set(round(m,1) for m in mins))}")
# P3
th=0.7; G=np.repeat((-1.0)**np.abs(xs),2); W=Wof(th*xs); Wp=Wof((th+pi)*xs)
a=np.abs(Wp-W@np.diag(G)).max(); b=np.abs(np.diag(G)@W+W@np.diag(G)).max()
signs=[];ok=True;mx=0
Wt=np.eye(D);Wpt=np.eye(D)
for t in range(1,9):
    Wt=W@Wt;Wpt=Wp@Wpt; Gt=np.diag(G**t)
    e1=np.abs(Wpt-Wt@Gt).max();e2=np.abs(Wpt+Wt@Gt).max(); signs.append('+' if e1<1e-9 else '-' if e2<1e-9 else '?')
for _ in range(50):
    v=rstate(); u=v.copy();w=v.copy()
    for t in range(8):
        u=W@u;w=Wp@w; mx=max(mx,tv(pos(u),pos(w)))
P("P3",a<TOL and b<TOL and '?' not in signs and mx<TOL,f"|Wp-WG|={a:.2g} |GW+WG|={b:.2g} signs t=1..8 {''.join(signs)} maxTV={mx:.2g}")
Wm=Wof(-th*xs); c=np.abs(np.conj(W)-Wm).max(); mr=0;mc=0
for _ in range(50):
    for real in (True,False):
        v=rstate(real);u=v.copy();w=v.copy()
        for t in range(8):
            u=W@u;w=Wm@w; d=tv(pos(u),pos(w))
            if real: mr=max(mr,d)
            else: mc=max(mc,d)
P("P3b",c<TOL and mr<TOL and mc>1e-3,f"|KWK-W(-th)|={c:.2g} real maxTV={mr:.2g} complex maxTV={mc:.3g}")
res={}
for name,t0 in (("pi/2",pi/2),("pi",pi)):
    A_=Wof(t0*xs);B_=Wof(-t0*xs);m=0
    for _ in range(20):
        v=rstate();u=v.copy();w=v.copy()
        for t in range(8): u=A_@u;w=B_@w;m=max(m,tv(pos(u),pos(w)))
    res[name]=m
P("P3c",all(v<TOL for v in res.values()),f"complex-state maxTV theta vs -theta: {res}")
W2=Wof((th+pi/2)*xs);m=0
u=vtx(0,1);w=vtx(0,1)
for t in range(8):u=W@u;w=W2@w;m=max(m,tv(pos(u),pos(w)))
P("P3d",m>1e-3,f"theta vs theta+pi/2 from (0,+1), theta=0.7: maxTV={m:.3g}")
# P4
def rrho(r0=False):
    rho=np.zeros((D,D),complex)
    ws=rng.dirichlet([1,1,1])
    for wgt in ws:
        v=rstate(w=4)
        if r0:  # force r=0: make rail- component i*real multiple-phase: put each site on a single rail
            v=v.reshape(n,2); mask=rng.integers(0,2,n); v[np.arange(n),mask]=0; v=v.reshape(D); v/=np.linalg.norm(v)
        rho+=wgt*np.outer(v,v.conj())
    return rho
def qr(rho):
    q=posr(rho); r=np.array([2*np.real(rho[idx(x,1),idx(x,-1)]) for x in xs]); return q,r
def vread(rho): return np.diag(np.diag(rho))
def sread(rho):
    o=np.zeros_like(rho)
    for i in range(n): o[2*i:2*i+2,2*i:2*i+2]=rho[2*i:2*i+2,2*i:2*i+2]
    return o
def bread(U):  # read in rail basis given by columns of U at every site
    UU=np.kron(np.eye(n),U)
    return lambda rho: UU@np.diag(np.diag(UU.conj().T@rho@UU))@UU.conj().T
def evolve(rho,W,read,T=7):
    ds=[];st=[]
    for t in range(T):
        rho=read(W@rho@W.conj().T); ds.append(posr(rho)); st.append(rho)
    return ds,st
def formula(q,r,t):
    c=conv(t,q); br=conv(t-1,r); o=c.copy()
    o[1:]+=0.5*br[:-1]; o[:-1]-=0.5*br[1:]; return o
mx=0
for _ in range(50):
    rho=rrho(); V=rng.uniform(-pi,pi,n); q,r=qr(rho); ds,_=evolve(rho,Wof(V),vread)
    for t in range(1,8): mx=max(mx,np.abs(ds[t-1]-formula(q,r,t)).max())
P("P4",mx<TOL,f"max abs err formula t=1..7, 50 states random V: {mx:.2g}")
nq=0;m0=0;m1=[]
for _ in range(50):
    rho=rrho(r0=True); q,r=qr(rho)
    if np.abs(r).max()<1e-14:
        nq+=1; ds,_=evolve(rho,Wof(rng.uniform(-pi,pi,n)),vread); m0=max(m0,max(np.abs(ds[t-1]-conv(t,q)).max() for t in range(1,8)))
for _ in range(50):
    rho=rrho(); q,r=qr(rho); ds,_=evolve(rho,Wof(rng.uniform(-pi,pi,n)),vread,1); m1.append(np.abs(ds[0]-conv(1,q)).max())
P("P4b",nq==50 and m0<TOL and min(m1)>1e-6,f"r=0 qualifying {nq}/50 maxdev from count {m0:.2g}; r!=0 states: min dev at t=1 {min(m1):.3g}")
Wr=Wof(rng.uniform(-pi,pi,n)); rho=np.outer(vtx(0,1),vtx(0,1))
_,s1=evolve(rho,Wr,vread);_,s2=evolve(rho,Wr,sread); e=max(np.abs(a_-b_).max() for a_,b_ in zip(s1,s2))
v=(vtx(0,1)+vtx(2,1))/np.sqrt(2); rho2=np.outer(v,v.conj()); q2,r2=qr(rho2)
d1,s1=evolve(rho2,Wr,vread);d2,s2=evolve(rho2,Wr,sread); e2=max(np.abs(a_-b_).max() for a_,b_ in zip(s1,s2)); e3=max(tv(a_,b_) for a_,b_ in zip(d1,d2))
P("P4c",e<TOL and e2>1e-3,f"single vertex state diff {e:.2g}; ((0,+)+(2,+))/sqrt2 [r=0: {np.abs(r2).max()==0}] state diff {e2:.3g}, POSITION TV site-read vs vertex-read {e3:.3g}")
ev,U=np.linalg.eigh(Hc); hread=bread(U)
def cmp3(rho,W,read):
    q,_=qr(rho); dv,sv=evolve(rho,W,vread); dh,sh=evolve(rho,W,read)
    psi=rho.copy(); dsq=[]
    for t in range(7): psi=W@psi@W.conj().T; dsq.append(posr(psi))
    return (max(tv(dh[t],conv(t+1,q)) for t in range(7)),max(tv(dh[t],dsq[t]) for t in range(7)),max(tv(dh[t],dv[t]) for t in range(7)),max(np.abs(a_-b_).max() for a_,b_ in zip(sv,sh)),
            next((t+1 for t in range(7) if tv(dh[t],conv(t+1,q))>TOL),None))
W4=Wof(pi/4*xs); c0=cmp3(np.outer(vtx(0,1),vtx(0,1)),W4,hread)
nd=0;mn=9
for _ in range(50):
    c_=cmp3(rrho(),Wr,hread); nd+=c_[0]>1e-6; mn=min(mn,c_[0])
P("P4d",c0[0]>1e-3 and c0[1]>1e-3 and nd==50,f"vertex start th=pi/4: TV(Hread,count)={c0[0]:.4g} TV(Hread,square)={c0[1]:.4g} first tick differing from count={c0[4]}; random states differing from count {nd}/50 (min TV {mn:.3g})")
Y=np.array([[1,1],[1j,-1j]])/np.sqrt(2); yread=bread(Y); mp=0;ms=9
for _ in range(50):
    c_=cmp3(rrho(),Wr,yread); mp=max(mp,c_[2]); ms=min(ms,c_[3])
P("P4e",mp<TOL and ms>1e-6,f"y-read vs vertex-read: max position TV {mp:.2g}; min state diff {ms:.3g}")
# P5
C=np.array([[1,-1],[1,1]])/np.sqrt(2); Cm=np.kron(np.eye(n),C)
def WE(Phi): return np.diag(np.repeat(np.exp(1j*Phi*xs),2))@S@Cm
sz=np.tile([1.0,-1.0],n); Gi=np.repeat(1j**(np.abs(xs)%4)*np.where(xs<0,(-1.0)**np.abs(xs),1),2)  # i^x for negative x: i^x = i^{|x|} * (-1)^{|x|}
assert np.allclose(Gi,np.repeat(np.exp(1j*pi*xs/2),2))
th=0.7; W=Wof(th*xs); E=WE(-th); Ff=np.repeat(np.exp(-1j*th*xs),2)
def cmpw(psi,phi,A_=None,B_=None):
    A_=W if A_ is None else A_; B_=E if B_ is None else B_
    u=psi.copy();w=phi.copy();m=0
    for t in range(8):u=A_@u;w=B_@w;m=max(m,tv(pos(u),pos(w)))
    return m
ra=cmpw(vtx(0,1),Gi*sz*vtx(0,1)); v=(vtx(3,1)+(0.6+0.3j)*vtx(3,-1)); v/=np.linalg.norm(v); rb=cmpw(v,Gi*sz*v)
rc=[];rd1=[];rd2=[];re=[]
for _ in range(50):
    v=rstate(); rc.append(cmpw(v,Gi*sz*v)); rd1.append(cmpw(v,Ff*Gi*sz*v)); rd2.append(cmpw(v,np.conj(Ff)*Gi*sz*v)); re.append(cmpw(v,v))
P("P5",ra<TOL and rb<TOL and max(rc)<TOL,f"theta=0.7 Phi=-0.7, literal W_E=FSC from G sz psi: vertex {ra:.2g}; one site two rails {rb:.2g}; 50 random multi-site: maxTV {max(rc):.3g} minTV {min(rc):.3g}; start F G sz psi maxTV {max(rd1):.2g}; start F^-1 G sz psi maxTV {max(rd2):.3g}; same vector maxTV {max(re):.3g}")
Ep=WE(th); rf=cmpw(vtx(0,1),vtx(0,1),W,Ep); v=rstate(); 
out.append(f"P5 extra: vertex start, W_theta vs W_E(Phi=+theta) same vertex: maxTV {rf:.3g} (real start; sign invisible expected)")
# two-site real start: is Phi=-theta literal W_E right or wrong sign?
v=(vtx(0,1)+vtx(1,1))/np.sqrt(2); out.append(f"P5 extra: start ((0,+)+(1,+))/sqrt2: literal map TV {cmpw(v,Gi*sz*v):.3g}; with F: {cmpw(v,Ff*Gi*sz*v):.2g}"); print(out[-2]);print(out[-1])
# P6 rings
def ringW(N,th):
    Dn=2*N; S_=np.zeros((Dn,Dn))
    for x in range(N): S_[2*((x+1)%N),2*x]=1; S_[2*((x-1)%N)+1,2*x+1]=1
    return S_@np.kron(np.eye(N),Hc)@np.diag(np.repeat(np.exp(-1j*th*np.arange(N)),2))
rows=[];ok=True
for m in range(1,13):
    for nn in range(1,m+1):
        if gcd(nn,m)!=1:continue
        N=m*16; Wr_=ringW(N,2*pi*nn/m); I=np.eye(2*N)
        if m%2==0:
            Pm=np.linalg.matrix_power(Wr_,m); a_=np.linalg.norm(Pm+I,2); b_=np.linalg.norm(Pm-I,2); tgt=2*2**(-m/4)
            ok&=abs(a_-tgt)<1e-6; rows.append(f"m={m} n={nn} |P+1|={a_:.6f} |P-1|={b_:.6f} tgt={tgt:.6f}")
        else:
            Pm=np.linalg.matrix_power(Wr_,2*m); a_=np.linalg.norm(Pm-I,2); tgt=2*2**(-m/2)
            ok&=abs(a_-tgt)<1e-6; rows.append(f"m={m} n={nn} |P2m-1|={a_:.6f} tgt={tgt:.6f} |Pm-1|={np.linalg.norm(np.linalg.matrix_power(Wr_,m)-I,2):.4f} |Pm+1|={np.linalg.norm(np.linalg.matrix_power(Wr_,m)+I,2):.4f}")
r16=np.linalg.norm(np.linalg.matrix_power(ringW(16,pi/4),8)+np.eye(32),2)
P("P6",ok and abs(r16-0.5)<1e-6,f"ring16 m=8: |W^8+1|={r16:.6f}\n   "+"\n   ".join(rows))
# P7
ks=np.linspace(0,2*pi,100001); gap=np.sqrt(4-2*np.sin(ks)**2)
g2=min(abs(np.subtract(*np.linalg.eigvals(np.diag([np.exp(-1j*k),np.exp(1j*k)])@Hc))) for k in np.linspace(0,2*pi,2001))
P("P7",abs(gap.min()-np.sqrt(2))<1e-9 and abs(g2-np.sqrt(2))<1e-6,f"min gap formula {gap.min():.6f} numeric {g2:.6f} max {gap.max():.4f}")
# P8
def eff(V):
    A_=Wof(V);B_=Wof(0*xs);u=vtx(0,1);w=vtx(0,1);m=0;ft=None
    for t in range(1,9):
        u=A_@u;w=B_@w;d=tv(pos(u),pos(w))
        if d>TOL and ft is None:ft=t
        m=max(m,d)
    return m,ft
V1=np.where(xs==0,pi,0.0); V2=pi*xs*(xs+1)/2; e1_=eff(V1);e2_=eff(V2); er=[eff(pi*rng.integers(0,2,n)) for _ in range(20)]
ec=eff(pi*xs)
P("P8",e1_[0]<TOL and e2_[0]<TOL and all(e[0]<TOL for e in er),f"(maxTV vs V=0, first tick) control V=pi x: {ec}; V=pi at site0 only: {e1_}; V=pi x(x+1)/2: {e2_}; random sign patterns acting: {sum(e[0]>TOL for e in er)}/20, max {max(e[0] for e in er):.3g}")
P("P9",2**10==1024 and round(226/256,3)==0.883 and round(70/256,3)==0.273,f"{226/256:.4f} {70/256:.4f}")
open(RES,"x").write("\n".join(out)+"\n")
