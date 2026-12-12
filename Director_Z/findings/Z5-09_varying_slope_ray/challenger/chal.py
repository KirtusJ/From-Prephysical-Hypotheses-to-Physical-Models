"""Challenger program for Z5-09 (own implementation). Command: python3 chal.py <outfile.json>   (no other arguments; seed 12345)
Convention: psi^(k)=sum_x psi(x) e^{-ikx} (numpy fft), X=i d/dk, E=mult by e^{ik}, (E psi)(x)=psi(x+1).
W = U(K) e^{-iV(eps X)}.  U(k)=diag(e^{-ik},e^{ik}) C(theta), C=[[c,s],[s,-c]]; lam_pm=-i c sin k +- sqrt(1-c^2 sin^2 k).
v_+ = i conj(lam_+) lam_+'.  Y,Z solve U*YU-Y=O, U*ZU-Z=P' componentwise (offdiag/(conj(lam_a)lam_b-1)).
PREDICATES (fixed before first run):
 C0  control: min_k |lam_+-lam_-| for Hadamard = sqrt2 at k=+-pi/2 (tol 1e-12, grid contains pi/2).
 H0  per instance: gap>0 on grid; F bounded and Lipschitz (analytic knowledge; numeric sup|F|, sup|dF| on run range reported). Count qualifying.
 S3  O=U*iU'-D and P' off-diagonal: ||P O P||,||(1-P)O(1-P)||,same for P' < 1e-8 (spectral-derivative accuracy); residuals of cohomological eqs < 1e-8; Y,Z selfadjoint? (reported).
 P1  ||(W*BW-B) restricted to centre columns||, B=P+eps F(q)Z(K): fitted exponent in eps over 1/16..1/512 in [1.8,2.2].
 P1w wrong sign B=P-eps F Z: exponent in [0.8,1.2].
 P2  ||(W*QW-Q-eps D) centre||, Q=q-eps Y: exponent in [1.8,2.2].   P2w wrong sign Q=q+eps Y: exponent in [0.8,1.2].
 P3  packets on band (b0=0), sigma_X=1/sqrt(2 eps), n=1/eps (T=1): for each instance, R(eps)=(||(q-q_n)psi_n||+||(E-e^{ik_n})psi_n||)/sqrt(eps) at eps=1/512
     is <= 1.5 * max over eps in {1/16..1/256}; (1.5 = no basis, a tripwire only; tables are the evidence). FAIL means "grows with decreasing eps".
 P4  leak(eps)=||(1-P)psi_n||^2/eps^2: same tripwire.
 P5  step-7 inequality ||(E^l-z^l)psi||<=|l| ||(E-z)psi|| on 200 random psi,l in -6..6, z random on circle: no violation beyond 1e-12.
Thresholds 1.8/2.2, 0.8/1.2 are tripwires around the claimed integer exponents; no other basis.
"""
import sys, os, json, numpy as np
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
rng=np.random.default_rng(12345)
res={"cmd":" ".join(sys.argv),"pred":{}, "tables":{}}

def symbol(theta,N):
    k=2*np.pi*np.fft.fftfreq(N)  # fft ordering, k_m=2pi m/N
    c,s=np.cos(theta),np.sin(theta)
    U=np.zeros((N,2,2),complex)
    U[:,0,0]=np.exp(-1j*k)*c; U[:,0,1]=np.exp(-1j*k)*s
    U[:,1,0]=np.exp(1j*k)*s;  U[:,1,1]=-np.exp(1j*k)*c
    rt=np.sqrt(1-(c*np.sin(k))**2)
    lp=-1j*c*np.sin(k)+rt; lm=-1j*c*np.sin(k)-rt
    I=np.eye(2)[None]
    P=(U-lm[:,None,None]*I)/(lp-lm)[:,None,None]
    return k,U,lp,lm,P
def dk(A,N):
    # spectral derivative in k of periodic function sampled on fft grid
    m=np.fft.fftfreq(N)*N
    sh=(N,)+(1,)*(A.ndim-1)
    return np.fft.ifft(np.fft.fft(A,axis=0)*(1j*m).reshape(sh),axis=0)
def mm(*a):
    r=a[0]
    for b in a[1:]: r=r@b
    return r
def dag(A): return np.conj(np.swapaxes(A,-1,-2))
def build(theta,N):
    k,U,lp,lm,P=symbol(theta,N)
    I=np.eye(2)[None]+0*P; Pm=I-P
    Up=dk(U,N); Pp=dk(P,N)
    vp=(1j*np.conj(lp)*dk(lp,N)); vm=(1j*np.conj(lm)*dk(lm,N))
    D=vp.real[:,None,None]*P+vm.real[:,None,None]*Pm
    O=1j*mm(dag(U),Up)-D
    def solve(R):
        a=(np.conj(lp)*lm-1)[:,None,None]; b=(np.conj(lm)*lp-1)[:,None,None]
        return mm(P,R,Pm)/a+mm(Pm,R,P)/b
    Y=solve(O); Z=solve(Pp)
    nrm=lambda A: float(np.max(np.linalg.norm(A,ord=2,axis=(1,2))))
    chk=dict(gap=float(np.min(abs(lp-lm))),kgap=float(k[np.argmin(abs(lp-lm))]),
      imag_v=float(max(abs(vp.imag).max(),abs(vm.imag).max())),
      O_diag=max(nrm(mm(P,O,P)),nrm(mm(Pm,O,Pm))), Pp_diag=max(nrm(mm(P,Pp,P)),nrm(mm(Pm,Pp,Pm))),
      resY=nrm(mm(dag(U),Y,U)-Y-O), resZ=nrm(mm(dag(U),Z,U)-Z-Pp),
      Y_sa=nrm(Y-dag(Y)), Z_sa=nrm(Z-dag(Z)), nY=nrm(Y), nZ=nrm(Z), proj=nrm(mm(P,P)-P), comm=nrm(mm(P,U)-mm(U,P)))
    return dict(k=k,U=U,P=P,Pm=Pm,D=D,Y=Y,Z=Z,vp=vp.real,lp=lp,chk=chk)

# potentials: (name, V, F, analytic sup|F|, analytic Lipschitz L, note)
def Vkink(q):
    h=np.pi/2; return np.floor(q/h)+(1-np.cos(2*np.mod(q,h)))/2
POT={
 "ref_q+(1-cos q)/4":(lambda q:q+(1-np.cos(q))/4, lambda q:1+np.sin(q)/4, 1.25,0.25),
 "bigL_q+0.05cos40q":(lambda q:q+0.05*np.cos(40*q), lambda q:1-2*np.sin(40*q), 3,80),
 "signchange_cos3q":(lambda q:np.cos(3*q), lambda q:-3*np.sin(3*q),3,9),
 "kink_F=|sin2q|":(Vkink, lambda q:np.abs(np.sin(2*q)),1,2),
 "sqrt_2sqrt(1+q^2)":(lambda q:2*np.sqrt(1+q*q), lambda q:2*q/np.sqrt(1+q*q),2,2),
 "NOTLIP_F=sign-like_V=|q|":(lambda q:np.abs(q), lambda q:np.sign(q),1,np.inf),
}
SYM={"hadamard":np.pi/4,"smallgap_theta0.15":0.15,"tinygap_theta0.02":0.02,"NOGAP_theta0":0.0}

# C0
k,U,lp,lm,P=symbol(np.pi/4,4096); g=abs(lp-lm); i=np.argmin(g)
res["pred"]["C0"]=dict(min=float(g.min()),k=float(k[i]),ok=bool(abs(g.min()-np.sqrt(2))<1e-12 and abs(abs(k[i])-np.pi/2)<1e-12))

# S3
res["pred"]["S3"]={}
for sn,th in SYM.items():
    if th==0: continue
    c=build(th,4096)["chk"]; c["ok"]=bool(max(c["O_diag"],c["Pp_diag"],c["resY"],c["resZ"])<1e-8); res["pred"]["S3"][sn]=c

# P5
viol=0
for t in range(200):
    n=64; psi=rng.normal(size=n)+1j*rng.normal(size=n); psi/=np.linalg.norm(psi)
    kk=2*np.pi*np.fft.fftfreq(n); ph=np.fft.fft(psi)/np.sqrt(n); z=np.exp(1j*rng.uniform(0,2*np.pi)); l=int(rng.integers(-6,7))
    a=np.linalg.norm((np.exp(1j*l*kk)-z**l)*ph); b=abs(l)*np.linalg.norm((np.exp(1j*kk)-z)*ph)
    if a>b+1e-12: viol+=1
res["pred"]["P5"]=dict(violations=viol,ok=viol==0)

# P1,P2 dense operators
def dense(theta,N,eps,V,F):
    S=build(theta,N); x=np.arange(N)-N//2
    Fm=np.exp(-1j*np.outer(S["k"],x))/np.sqrt(N)   # psi^ = Fm psi
    def op(A):  # A[k,2,2] -> matrix on (x,spin), index 2*x+s
        M=np.einsum('kx,kab,ky->xayb',np.conj(Fm),A,Fm,optimize=True); return M.reshape(2*N,2*N)
    q=eps*x; rep=lambda d: np.diag(np.repeat(d,2).astype(complex))
    W=op(S["U"])@rep(np.exp(-1j*V(q)))
    return S,op,rep,q,W
def incr(theta,eps,V,F,N=256):
    S,op,rep,q,W=dense(theta,N,eps,V,F)
    cen=np.repeat(np.abs(np.arange(N)-N//2)<N//4,2)
    r={}
    for sg,tag in ((1,""),(-1,"w")):
        B=op(S["P"])+sg*eps*rep(F(q))@op(S["Z"]); Q=rep(q)-sg*eps*op(S["Y"])
        r["B"+tag]=float(np.linalg.norm((dag(W)@B@W-B)[:,cen],2))
        r["Q"+tag]=float(np.linalg.norm((dag(W)@Q@W-Q-eps*op(S["D"]))[:,cen],2))
    return r
EPS=[1/16,1/32,1/64,1/128,1/256,1/512]
def fit(e,y): return float(np.polyfit(np.log(e),np.log(y),1)[0])
res["pred"]["P1P2"]={}
for sn in ("hadamard","smallgap_theta0.15"):
    for pn in ("ref_q+(1-cos q)/4","bigL_q+0.05cos40q","signchange_cos3q","kink_F=|sin2q|"):
        V,F,f,L=POT[pn]; rows=[incr(SYM[sn],e,V,F) for e in EPS]
        ex={t:fit(EPS,[r[t] for r in rows]) for t in ("B","Bw","Q","Qw")}
        ex2={t:fit(EPS[-3:],[r[t] for r in rows[-3:]]) for t in ("B","Bw","Q","Qw")}
        ok=dict(P1=1.8<=ex["B"]<=2.2,P1w=0.8<=ex["Bw"]<=1.2,P2=1.8<=ex["Q"]<=2.2,P2w=0.8<=ex["Qw"]<=1.2)
        res["pred"]["P1P2"][sn+"|"+pn]=dict(exp_all=ex,exp_last3=ex2,ok=ok,B_over_eps2=[r["B"]/e**2 for r,e in zip(rows,EPS)],
            Q_over_eps2=[r["Q"]/e**2 for r,e in zip(rows,EPS)],Bw_over_eps=[r["Bw"]/e for r,e in zip(rows,EPS)],Qw_over_eps=[r["Qw"]/e for r,e in zip(rows,EPS)])

# P3,P4 packets
def run(theta,pn,eps,k0,q0,T=1.0):
    V,F,f,L=POT[pn]; n=int(round(T/eps)); N=int(max(2048,2**int(np.ceil(np.log2(24/eps)))))
    S=build(theta,N); k=S["k"]; x=np.arange(N)-N//2; q=eps*x
    sx=1/np.sqrt(2*eps); x0=q0/eps
    dkk=np.angle(np.exp(1j*(k-k0)))
    w,vec=np.linalg.eig(S["U"][np.argmin(abs(dkk))]); j=np.argmin(abs(w-S["lp"][np.argmin(abs(dkk))])); wv=vec[:,j]
    g=np.exp(-(dkk*sx)**2)*np.exp(-1j*k*x0)
    ph=g[:,None]*np.einsum('kab,b->ka',S["P"],wv)
    toX=lambda ph: np.fft.ifft(ph*np.exp(-1j*k*(N//2))[:,None],axis=0)   # psi(x_j), x_j=j-N/2
    toK=lambda ps: np.fft.fft(ps,axis=0)*np.exp(1j*k*(N//2))[:,None]
    ps=toX(ph); ps/=np.linalg.norm(ps)
    def meas(ps,qq,kk):
        ph=toK(ps)/np.sqrt(N)
        d=np.sqrt(np.sum(abs(ps)**2*((q-qq)**2)[:,None])); e=np.sqrt(np.sum(abs(ph)**2*(abs(np.exp(1j*k)-np.exp(1j*kk))**2)[:,None]))
        b=np.linalg.norm(np.einsum('kab,kb->ka',S["Pm"],ph)); return float(d),float(e),float(b)
    qq,kk=q0,k0; d0,e0,b0=meas(ps,qq,kk); M=np.exp(-1j*V(q))[:,None]
    from numpy import interp
    ks=np.sort(k); vs=S["vp"][np.argsort(k)]
    vplus=lambda kk: float(np.interp(np.mod(kk+np.pi,2*np.pi)-np.pi,ks,vs,period=2*np.pi))
    Fs=[]
    for j in range(n):
        ps=toX(np.einsum('kab,kb->ka',S["U"],toK(ps*M)))
        Fs.append(float(F(qq))); kk=kk-eps*F(qq); qq=qq+eps*vplus(kk)
    d,e,b=meas(ps,qq,kk)
    edge=float(np.sum(abs(ps[:N//16])**2)+np.sum(abs(ps[-N//16:])**2))
    return dict(eps=eps,n=n,N=N,d0=d0,e0=e0,b0=b0,d=d,e=e,b=b,R=(d+e)/np.sqrt(eps),d_s=d/np.sqrt(eps),leak=b*b/eps**2,qn=qq,kn=kk,edge=edge,norm=float(np.linalg.norm(ps)),Fmin=min(Fs),Fmax=max(Fs))
EPS2=EPS+[1/1024,1/2048]
INST=[("hadamard","ref_q+(1-cos q)/4",0.3,0.0),("hadamard","bigL_q+0.05cos40q",0.3,0.0),("hadamard","signchange_cos3q",0.3,0.9),
      ("hadamard","kink_F=|sin2q|",0.3,np.pi/2),("hadamard","sqrt_2sqrt(1+q^2)",0.3,0.0),
      ("smallgap_theta0.15","ref_q+(1-cos q)/4",2.0,0.0),("smallgap_theta0.15","bigL_q+0.05cos40q",2.0,0.0),("smallgap_theta0.15","signchange_cos3q",1.2,0.9),
      ("smallgap_theta0.15","kink_F=|sin2q|",2.0,np.pi/2),("tinygap_theta0.02","ref_q+(1-cos q)/4",2.0,0.0),
      ("NOGAP_theta0","ref_q+(1-cos q)/4",2.0,0.0),("hadamard","NOTLIP_F=sign-like_V=|q|",0.3,0.0)]
qual=0; res["pred"]["P3P4"]={}
for sn,pn,k0,q0 in INST:
    th=SYM[sn]; kk_,U_,lp_,lm_,P_=symbol(th,4096); gap=float(np.min(abs(lp_-lm_))); L=POT[pn][3]
    hyp=bool(gap>1e-9 and np.isfinite(L)); qual+=hyp
    key=f"{sn}|{pn}|k0={k0}|q0={q0:.4f}"
    if th==0:
        res["tables"][key]=dict(hyp=False,gap=gap,note="hypothesis fails (gap 0); P undefined at crossing; not run"); continue
    rows=[run(th,pn,e,k0,q0) for e in EPS2]
    R=[r["R"] for r in rows]; lk=[r["leak"] for r in rows]
    res["tables"][key]=dict(hyp=hyp,gap=gap,f=POT[pn][2],L=L,rows=rows)
    res["pred"]["P3P4"][key]=dict(hyp=hyp,P3=bool(R[5]<=1.5*max(R[:5])),P4=bool(lk[5]<=1.5*max(lk[:5])),
        P3_ext2048=bool(R[7]<=1.5*max(R[:5])),P4_ext2048=bool(lk[7]<=1.5*max(lk[:5])),
        exp_d=fit(EPS2[2:],[r["d"] for r in rows[2:]]),exp_leak=fit(EPS2[2:],[max(r["b"],1e-300)**2 for r in rows[2:]]))
res["qualify"]=dict(total=len(INST),qualify=qual)
json.dump(res,open(out,"x"),indent=1)
print(json.dumps(res["pred"],indent=1)); print(res["qualify"])
for key,t in res["tables"].items():
    print(key,"hyp",t["hyp"],"gap %.3g"%t["gap"])
    for r in t.get("rows",[]): print("  1/eps=%5d d0/√e=%.3f e0/√e=%.3f | d/√e=%.3f e/√e=%.3f leak/e²=%.4g edge=%.1e F∈[%.2f,%.2f]"%(1/r["eps"],r["d0"]/r["eps"]**.5,r["e0"]/r["eps"]**.5,r["d_s"],r["e"]/r["eps"]**.5,r["leak"],r["edge"],r["Fmin"],r["Fmax"]))
