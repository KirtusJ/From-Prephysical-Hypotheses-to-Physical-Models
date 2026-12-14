#!/usr/bin/env python3
"""z507 challenger program (own program, written from Setting/Statement/Proof only).
PREDICATES (fixed before first run):
 H  (hypothesis, per symbol): unitarity, U(k+2pi)=U(k), gap g=min|l+-l-|>0 on grid; labels 2pi-periodic? (reported)
 P2 for Phi>=0: ||R_t(k)|| <= literal bound of Theorem, all tested (k,Phi,t). slack = bound-||R||; report min slack and max ratio.
     tolerance: 1e-7 absolute (finite-difference error of nested 5-point stencils, h=5e-4; measured not thresholded: min slack printed)
 P2neg for Phi<0: literal bound (Phi as written) -- EXPECTED TO FAIL if statement lacks Phi>0; P2abs: bound with |Phi|.
 P3 Step 0: G_t from product rule (k_s=k-s Phi, Pi=U_t..U_1) equals Pi_t^* i d/dk Pi_t by FD (t<=12), err<1e-6;
     wrong variants (k+s Phi; reversed order) must NOT match (discrimination).
 P4 Step 1/2: diag blocks of O vanish (<1e-7); U*YU-Y=O (<1e-7); ||Y(k)||=||O(k)||/|l+-l-| (<1e-9); telescoping identity (<1e-9);
     Step 3: ||Q_s|| <= q(s).
 P5 uniform constant: bound(t,Phi) <= C(T)=2Y+T Y' + T sup|dv| (2Z+T Z'+T P''/2+P') whenever 0<t Phi<=T.
 P6 Corollary on lattice (symbol B03): LHS<=RHS ; sup|dS/dk| <= 2sup|v|/Phi + T sup|v''|/2 ; Phi*LHS/sqrt(Phi) bounded.
 P7 "ray is the ODE solution sampled at integer times": |S_t(k0) - int_0^t v(k0-tau Phi) dtau| < 1e-6  -- EXPECTED TO FAIL (Euler sum).
 P8 gap closing: constants grow without bound as coin angle -> 0.
 P9 lattice check of Step 0 conventions: <X_t>-<X> from position-space evolution equals <psi,G_t(K)psi>.
Seed 20261204. Result file is never overwritten.
"""
import sys, os, json, numpy as np
np.random.seed(20261204); rng=np.random.default_rng(20261204)
OUT=sys.argv[1]
if os.path.exists(OUT): sys.exit("refuse to overwrite "+OUT)
h=5e-4
def fd(f,k): return (-f(k+2*h)+8*f(k+h)-8*f(k-h)+f(k-2*h))/(12*h)
def nrm(A): return np.linalg.norm(A,2,axis=(-2,-1))
def dag(A): return np.conj(np.swapaxes(A,-1,-2))
I2=np.eye(2)
def coin(th):
    C=np.array([[np.cos(th),np.sin(th)],[np.sin(th),-np.cos(th)]])
    def U(k):
        k=np.asarray(k,float); D=np.zeros(k.shape+(2,2),complex); D[...,0,0]=np.exp(-1j*k); D[...,1,1]=np.exp(1j*k); return D@C
    def lp(k): return np.sqrt(1-np.cos(th)**2*np.sin(k)**2)-1j*np.cos(th)*np.sin(k)
    return U,lp
def mono(eps):
    def P(k):
        c,s=np.cos(k/4),np.sin(k/4); M=np.zeros(np.shape(k)+(2,2),complex); M[...,0,0]=c*c;M[...,0,1]=c*s;M[...,1,0]=c*s;M[...,1,1]=s*s; return M
    def U(k):
        k=np.asarray(k,float); a=eps*np.cos(k/2); p=np.exp(1j*k/2)
        return (p*np.cos(a))[...,None,None]*(2*P(k)-I2)+(1j*p*np.sin(a))[...,None,None]*I2
    def lp(k): return np.exp(1j*k/2)*np.exp(1j*eps*np.cos(k/2))
    return U,lp
def expH():
    sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.array([[1,0],[0,-1]],complex)
    def d(k): return 0.4+0.3*np.cos(k),0.5*np.sin(k),0.3+0.2*np.cos(2*k)
    def U(k):
        k=np.asarray(k,float); a,b,c=d(k); n=np.sqrt(a*a+b*b+c*c); ph=np.exp(-0.3j*np.sin(k))
        H=(a/n)[...,None,None]*sx+(b/n)[...,None,None]*sy+(c/n)[...,None,None]*sz
        return ph[...,None,None]*(np.cos(n)[...,None,None]*I2-1j*np.sin(n)[...,None,None]*H)
    def lp(k):
        a,b,c=d(k); n=np.sqrt(a*a+b*b+c*c); return np.exp(-0.3j*np.sin(k))*np.exp(-1j*n)
    return U,lp
class Sym:
    def __init__(s,name,U,lp): s.name=name; s.U=U; s.lp=lp
    def lm(s,k): return np.linalg.det(s.U(k))/s.lp(k)
    def P(s,k):
        l1=s.lp(k); l2=s.lm(k); return (s.U(k)-l2[...,None,None]*I2)/(l1-l2)[...,None,None]
    def V(s,k): return dag(s.U(k))@(1j*fd(s.U,k))
    def v(s,k):  # returns v+, v-
        V=s.V(k); P=s.P(k); vp=np.real(np.trace(P@V,axis1=-2,axis2=-1)); vm=np.real(np.trace(V,axis1=-2,axis2=-1))-vp; return vp,vm
    def O(s,k):
        V=s.V(k); P=s.P(k); vp,vm=s.v(k); return V-vp[...,None,None]*P-vm[...,None,None]*(I2-P)
    def solve(s,A,k):
        P=s.P(k); Q=I2-P; l1=s.lp(k); l2=s.lm(k)
        return P@A@Q/(np.conj(l1)*l2-1)[...,None,None]+Q@A@P/(np.conj(l2)*l1-1)[...,None,None]
    def Y(s,k): return s.solve(s.O(k),k)
    def dP(s,k): return fd(s.P,k)
    def Z(s,k): return s.solve(s.dP(k),k)
    def consts(s,span=4*np.pi,n=4000):
        k=np.linspace(0,span,n,endpoint=False); c={}
        c['gap']=float(np.min(np.abs(s.lp(k)-s.lm(k))))
        c['unit']=float(np.max(nrm(dag(s.U(k))@s.U(k)-I2))); c['per']=float(np.max(nrm(s.U(k+2*np.pi)-s.U(k))))
        c['labels_2pi_periodic']=bool(np.max(np.abs(s.lp(k+2*np.pi)-s.lp(k)))<1e-9)
        c['eigcheck']=float(np.max(nrm(s.U(k)@s.P(k)-s.lp(k)[...,None,None]*s.P(k))))
        c['O']=float(np.max(nrm(s.O(k)))); c['Y']=float(np.max(nrm(s.Y(k)))); c['dY']=float(np.max(nrm(fd(s.Y,k))))
        c['dP']=float(np.max(nrm(s.dP(k)))); c['Z']=float(np.max(nrm(s.Z(k)))); c['dZ']=float(np.max(nrm(fd(s.Z,k))))
        c['ddP']=float(np.max(nrm(fd(s.dP,k)))); vp,vm=s.v(k); c['dv']=float(np.max(np.abs(vp-vm))); c['vp']=float(np.max(np.abs(vp)))
        f1=lambda x: s.v(x)[0]; f2=lambda x: fd(f1,x); c['d2vp']=float(np.max(np.abs(fd(f2,k))))
        c['Ybound_O_over_g']=c['O']/c['gap']; c['Zbound']=c['dP']/c['gap']; s.c=c; return c
    def CT(s,T): c=s.c; return 2*c['Y']+T*c['dY']+T*c['dv']*(2*c['Z']+T*c['dZ']+T*c['ddP']/2+c['dP'])
def scan(s,k,Phi,tmax,PhiB):
    """returns R norms [t,k] and bound [t,k] using PhiB in the bound formula"""
    c=s.c; n=len(k); Pi=np.broadcast_to(I2,(n,2,2)).astype(complex); G=np.zeros((n,2,2),complex)
    Sp=np.zeros(n); Sm=np.zeros(n); P0=s.P(k); third=np.zeros(n); Rn=[]; B=[]; Qmax=0; Qviol=0
    for t in range(1,tmax+1):
        ks=k-t*Phi; G=G+dag(Pi)@s.V(ks)@Pi; vp,vm=s.v(ks); Sp+=vp; Sm+=vm
        q=0.0 if t==1 else PhiB*(2*c['Z']+(t-2)*PhiB*c['dZ'])+(t-1)*PhiB**2*c['ddP']/2
        third+=np.abs(vp-vm)*(q+PhiB*c['dP'])
        R=G-Sp[:,None,None]*P0-Sm[:,None,None]*(I2-P0); Rn.append(nrm(R)); B.append(2*c['Y']+(t-1)*PhiB*c['dY']+third)
        Pi=s.U(ks)@Pi
        Q=nrm(dag(Pi)@s.P(ks)@Pi-P0); qs=PhiB*(2*c['Z']+(t-1)*PhiB*c['dZ'])+t*PhiB**2*c['ddP']/2
        Qviol+=int(np.sum(Q>qs+1e-7))
    return np.array(Rn),np.array(B),Qviol
res={'cmd':' '.join(sys.argv),'seed':20261204,'h':h,'symbols':{}}
syms=[Sym('A_stated_coin_pi/4',*coin(np.pi/4)),Sym('B03_coin_0.3',*coin(0.3)),Sym('B005_coin_0.05_smallgap',*coin(0.05)),
      Sym('D_expH',*expH()),Sym('C_monodromy_eps0.7',*mono(0.7))]
PHIS=[0.0,1e-3,0.01,0.05,2*np.pi/100,2*np.pi/7,0.1234,np.sqrt(2)/10,1.0,2.5,np.pi,2*np.pi,4*np.pi,-0.01,-0.3,-1.0]
kk=np.concatenate([np.linspace(0,2*np.pi,48,endpoint=False),rng.uniform(0,4*np.pi,48),[np.pi/2,np.pi,0.0]])
TMAX=300
for s in syms:
    c=s.consts(); r={'consts':c,'H_qualifies':bool(c['gap']>1e-9 and c['unit']<1e-10 and c['per']<1e-10)}
    # P4 pointwise
    k=kk; P=s.P(k); O=s.O(k); Y=s.Y(k); U=s.U(k)
    r['P4_diag_blocks_O']=float(max(np.max(nrm(P@O@P)),np.max(nrm((I2-P)@O@(I2-P)))))
    r['P4_Y_eq']=float(np.max(nrm(dag(U)@Y@U-Y-O))); r['P4_Z_eq']=float(np.max(nrm(dag(U)@s.Z(k)@U-s.Z(k)-s.dP(k))))
    r['P4_Ynorm_identity']=float(np.max(np.abs(nrm(Y)-nrm(O)/np.abs(s.lp(k)-s.lm(k)))))
    r['P4_O_hermitian']=float(np.max(nrm(O-dag(O))))
    # telescoping
    Phi=0.1234; t=9; Pis=[np.broadcast_to(I2,(len(k),2,2)).astype(complex)]
    for q in range(1,t+1): Pis.append(s.U(k-q*Phi)@Pis[-1])
    lhs=sum(dag(Pis[q-1])@s.O(k-q*Phi)@Pis[q-1] for q in range(1,t+1))
    rhs=dag(Pis[t])@s.Y(k-t*Phi)@Pis[t]-s.Y(k-Phi)+sum(dag(Pis[q])@(s.Y(k-q*Phi)-s.Y(k-(q+1)*Phi))@Pis[q] for q in range(1,t))
    r['P4_telescoping']=float(np.max(nrm(lhs-rhs)))
    # P3 step 0
    def Pit(x,t,sg=1,rev=False):
        M=np.broadcast_to(I2,(len(x),2,2)).astype(complex)
        for q in range(1,t+1): M=(M@s.U(x-sg*q*Phi)) if rev else (s.U(x-sg*q*Phi)@M)
        return M
    hh=1e-4; p3={}
    for t in (1,2,5,12):
        d=lambda f:(-f(k+2*hh)+8*f(k+hh)-8*f(k-hh)+f(k-2*hh))/(12*hh)
        Gfd=dag(Pit(k,t))@(1j*d(lambda x:Pit(x,t)))
        M=np.broadcast_to(I2,(len(k),2,2)).astype(complex); G=0; Gw=0; Mw=M.copy(); Gr=0; Mr=M.copy()
        for q in range(1,t+1):
            G=G+dag(M)@s.V(k-q*Phi)@M; M=s.U(k-q*Phi)@M
            Gw=Gw+dag(Mw)@s.V(k+q*Phi)@Mw; Mw=s.U(k+q*Phi)@Mw
            Gr=Gr+dag(Mr)@s.V(k-(t+1-q)*Phi)@Mr; Mr=s.U(k-(t+1-q)*Phi)@Mr
        p3[t]=[float(np.max(nrm(G-Gfd))),float(np.max(nrm(Gw-Gfd))),float(np.max(nrm(Gr-Gfd)))]
    r['P3_step0_err_[right,wrongshift,reversed]']=p3
    # P2 scan
    sc={}; tot=0
    for Phi in PHIS:
        Rn,B,Qv=scan(s,kk,Phi,TMAX,Phi); e={'max_R':float(Rn.max()),'min_slack_literal':float((B-Rn).min()),'viol_literal':int(np.sum(Rn>B+1e-7)),
            'max_ratio':float((Rn/np.maximum(B,1e-300)).max()),'t1_min_slack':float((B[0]-Rn[0]).min()),'Qviol_literal':Qv,'n':int(Rn.size)}
        if e['viol_literal']:
            i=np.unravel_index(np.argmax(Rn-B),Rn.shape); e['worst']={'t':int(i[0]+1),'k':float(kk[i[1]]),'R':float(Rn[i]),'bound':float(B[i])}
        if Phi<0:
            Rn2,B2,Qv2=scan(s,kk,Phi,TMAX,abs(Phi)); e['abs_min_slack']=float((B2-Rn2).min()); e['abs_viol']=int(np.sum(Rn2>B2+1e-7)); e['abs_Qviol']=Qv2
        if Phi>0:
            for T in (0.5,1.0,3.0):
                tm=np.arange(1,TMAX+1)*Phi<=T
                if tm.any(): e['P5_T%g_maxbound_over_CT'%T]=float(B[tm].max()/s.CT(T)); e['supR_T%g'%T]=float(Rn[tm].max())
        tot+=Rn.size; sc[repr(Phi)]=e
    r['P2']=sc; r['P2_instances']=tot; r['CT']={T:s.CT(T) for T in (0.5,1.0,3.0)}
    res['symbols'][s.name]=r; print(s.name,'done',flush=True)
# P8 gap closing
res['P8']={}
for th in (0.3,0.1,0.03,0.01):
    s=Sym('c',*coin(th)); c=s.consts(span=2*np.pi,n=20000); Rn,B,_=scan(s,kk,0.05,60,0.05)
    res['P8'][th]={x:c[x] for x in ('gap','Y','dY','Z','dZ','dP','ddP')}|{'CT1':s.CT(1.0),'supR_Phi0.05_t<=60':float(Rn.max()),'min_slack':float((B-Rn).min())}
# P7 Euler vs ODE
s=syms[0]; p7={}
for Phi in (0.1,0.01,0.001):
    T=3.0; tm=int(T/Phi); k0=0.0; ts=np.arange(1,tm+1); S=np.cumsum(s.v(k0-ts*Phi)[0])
    fine=np.linspace(0,tm,tm*200+1); vv=s.v(k0-fine*Phi)[0]; integ=np.concatenate([[0],np.cumsum((vv[1:]+vv[:-1])/2)*(fine[1]-fine[0])])[::200][1:]
    p7[Phi]={'max_abs_S_minus_integral_sites':float(np.max(np.abs(S-integ))),'bound_T_sup|v+prime|/2_form':'O(1)'}
res['P7']=p7
# P6/P9 lattice
def lattice(s,Phi,T,k0,N):
    x=np.fft.fftfreq(N,1/N); kj=2*np.pi*np.fft.fftfreq(N); sig=np.sqrt(Phi)
    dk=(kj-k0+np.pi)%(2*np.pi)-np.pi; f=np.exp(-dk**2/(4*sig**2)); w=np.array([1.0,0.3+0.2j])
    ph=(s.P(kj)@w)*f[:,None]; ph/=np.sqrt(np.sum(np.abs(ph)**2)/N)   # so that sum_x |psi|^2=1
    psi=np.fft.ifft(ph,axis=0); rho=np.sum(np.abs(psi)**2,1); x0=np.sum(x*rho); dx=np.sqrt(np.sum((x-x0)**2*rho))
    dK=np.sqrt(np.sum(dk**2*np.sum(np.abs(ph)**2,1))/N); Uk=s.U(kj); M=np.exp(-1j*Phi*x)[:,None]
    tm=int(T/Phi); c=s.c; out=[]; S=0.0
    kg=np.linspace(0,2*np.pi,400,endpoint=False); dS=np.zeros(400)
    Rn,B,_=scan(s,kg,Phi,tm,Phi)
    # P9: <psi,G_t psi> in k space
    Pi=np.broadcast_to(I2,(N,2,2)).astype(complex); G=np.zeros((N,2,2),complex); p9=0
    for t in range(1,tm+1):
        psi=np.fft.ifft(np.einsum('kab,kb->ka',Uk,np.fft.fft(M*psi,axis=0)),axis=0)
        S+=s.v(np.array([k0-t*Phi]))[0][0]; dS+=fd(lambda q:s.v(q-t*Phi)[0],kg)
        G=G+dag(Pi)@s.V(kj-t*Phi)@Pi; Pi=s.U(kj-t*Phi)@Pi
        if t in (1,tm//2,tm):
            rho=np.sum(np.abs(psi)**2,1); lhs=np.sqrt(np.sum((x-x0-S)**2*rho))
            exG=np.real(np.sum(np.einsum('ka,kab,kb->k',np.conj(ph),G,ph))/N); p9=max(p9,abs(np.sum(x*rho)-x0-exG))
            supdS=float(np.max(np.abs(dS))); dSb=2*c['vp']/Phi+T*c['d2vp']/2
            rhs_thm=dx+supdS*dK+float(B[t-1].max()); rhs_act=dx+supdS*dK+float(Rn[t-1].max())
            out.append({'t':t,'LHS':float(lhs),'RHS_thm_bound':rhs_thm,'RHS_actual_supR':rhs_act,'ok':bool(lhs<=rhs_thm),'ok_tight':bool(lhs<=rhs_act+1e-6),
               'supdS':supdS,'dS_bound':dSb,'dS_ok':bool(supdS<=dSb),'scaled_LHS_over_sqrtPhi':float(Phi*lhs/np.sqrt(Phi)),'norm':float(rho.sum()),
               'edge_mass':float(rho[np.abs(x)>0.45*N].sum())})
    return {'x0':float(x0),'dx':float(dx),'dK':float(dK),'tmax':tm,'P9_max_err':float(p9),'rows':out}
res['P6']={}
for name,idx in (('B03',1),('D',3)):
    for Phi,N in ((0.1,2048),(0.02,4096),(0.004,8192)):
        res['P6']['%s_Phi%g'%(name,Phi)]=lattice(syms[idx],Phi,2.0,0.7,N)
json.dump(res,open(OUT,'x'),indent=1,default=float); print('written',OUT)
