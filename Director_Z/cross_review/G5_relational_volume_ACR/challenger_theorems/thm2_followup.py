"""Theorem 2 simulation: P_t{|x|<3t/4} by own quadrature (fibre in shear radius r; states radial in s).
psi_r(x,t)=(2pi)^-1/2 int g(k,r) exp(ikx - i t omega_mu(k,r)) dk on the cone, Gauss-Legendre in k
(with k=+-kappa*cosh(eta), kappa^2=r^2-mu^2, when the fibre meets the cone boundary, so the sqrt singularity is resolved);
P_t = sum_r 2pi r w_r int_{-3t/4}^{3t/4}|psi_r|^2 dx / norm  (trapezoid in x, dx given).
States:
 A flat (mu=0), BOTH signs of k, nonzero amplitude AT the cone boundary:
   g=k exp(-k^2/2) exp(-r^2/2) * (1 for k>0 ; 0.6 exp(0.7i) for k<0) * 1{|k|>r}.
 B weighted mu=2 inner disk: g=bump(k)bump(r), bump(u)=exp(-1/(1-u^2)) on |u|<1 (so |k|,|s|<|mu|/2).
 C weighted mu=2 with mass up to the cone boundary (v unbounded): g=(k+0.5i) exp(-k^2/2) exp(-r^2/8) 1{k^2+4-r^2>0}.
Hypothesis checks per state (reported): A: fraction of Fourier mass with |v_0|<1 (must be 0) ; B: sup|v_mu| (must be <=1/2);
 C: limit value L_C=P(|v_mu|<3/4) by direct quadrature, and mass with |v|>10.
Predicates (fixed before run):
 T2a  P_A(t) decreases toward 0 along t=10,20,40,80,160 (report values; PASS iff last < first and last < 0.05).
      [0.05 has no derivation; it is a reporting line only, values are recorded.]
 T2b  1-P_B(t) decreases toward 0 along the same t (PASS iff last < first and last < 0.05, same caveat).
 T2c  |P_C(t)-L_C| decreases along t (weak convergence with boundary mass; +-3/4 carries no atom of v).
 T2d  quadrature self-check at t=40: doubling k nodes and halving dx changes P by < 1e-6 (basis: GL on analytic integrand; if it fails the numbers are not trusted to that level and the failure is kept).
Command (follow-up, same functions, new main): python3 thm2_followup.py thm2_followup_result.jsonl
Follow-up predicate (fixed before run): T2c failed to match because L_C used a 400-node r rule and P_C a 32-node rule across the kink at r=|mu|. With the SAME r nodes (nr=32,64,128) for both, |P_C(t)-L_C(nr)| decreases along t=40,160,320.
"""
import numpy as np, json, sys, time
from numpy.polynomial.legendre import leggauss
def bump(u): 
    o=np.zeros_like(u,dtype=float); m=np.abs(u)<1; o[m]=np.exp(-1/(1-u[m]**2)); return o
def gA(k,r): return k*np.exp(-k*k/2)*np.exp(-r*r/2)*np.where(k>0,1.0,0.6*np.exp(0.7j))
def gB(k,r): return bump(k)*bump(np.array([r]))[0]*(1+0j)
def gC(k,r): return (k+0.5j)*np.exp(-k*k/2)*np.exp(-r*r/8)
STATES={'A':(0.0,gA,6.5,(0,4.2)),'B':(2.0,gB,1.0,(0,1.0)),'C':(2.0,gC,6.5,(0,6.8))}
def fibre_nodes(mu,r,kmax,t,a,mult):
    """returns k nodes, weights(dk), omega"""
    kap2=r*r-mu*mu
    if kap2>0:
        kap=np.sqrt(kap2)
        if kap>=kmax: return None
        em=np.arccosh(kmax/kap); n=int(mult*(0.8*kmax*(a+t)*em+200))
        x,w=leggauss(n); eta=(x+1)*em/2; w=w*em/2
        kp=kap*np.cosh(eta); om=kap*np.sinh(eta); dk=w*om
        return np.concatenate([kp,-kp]),np.concatenate([dk,dk]),np.concatenate([om,om])
    n=int(mult*(0.8*2*kmax*(a+t)+200)); x,w=leggauss(n); k=x*kmax
    return k,w*kmax,np.sqrt(k*k-kap2)
def P_state(name,t,mult=1,dx=0.2,nr=32,thr=0.75):
    mu,g,kmax,(r0,r1)=STATES[name]; a=thr*t
    xr,wr=leggauss(nr); rs=r0+(xr+1)*(r1-r0)/2; wr=wr*(r1-r0)/2
    nx=int(np.ceil(2*a/dx)); nx+= nx%2; xs=np.linspace(-a,a,nx+1); h=xs[1]-xs[0]
    num=0.0; nrm=0.0
    for r,w in zip(rs,wr):
        fn=fibre_nodes(mu,r,kmax,t,a,mult)
        if fn is None: continue
        k,dk,om=fn; G=g(k,r)*np.exp(-1j*t*om)*dk
        nrm+=2*np.pi*r*w*np.sum(np.abs(g(k,r))**2*dk)
        acc=0.0
        for i in range(0,len(xs),150):
            psi=np.exp(1j*np.outer(xs[i:i+150],k))@G
            wt=np.full(len(psi),h); 
            if i==0: wt[0]=h/2
            if i+150>=len(xs): wt[-1]=h/2
            acc+=np.sum(wt*np.abs(psi)**2)
        num+=2*np.pi*r*w*acc/(2*np.pi)
    return num/nrm,nrm
def vstats(name):
    mu,g,kmax,(r0,r1)=STATES[name]
    xr,wr=leggauss(400); rs=r0+(xr+1)*(r1-r0)/2; wr=wr*(r1-r0)/2
    k=(np.arange(400000)+0.5)/400000*2*kmax-kmax; dk=2*kmax/400000
    tot=0;m1=0;m34=0;m10=0;sup=0
    for r,w in zip(rs,wr):
        f=k*k+mu*mu-r*r; al=f>0
        if not al.any(): continue
        d=np.abs(g(k[al],r))**2; v=np.abs(k[al])/np.sqrt(f[al]); c=2*np.pi*r*w*dk
        tot+=c*d.sum(); m1+=c*d[v<1].sum(); m34+=c*d[v<0.75].sum(); m10+=c*d[v>10].sum()
        if (d>0).any(): sup=max(sup,v[d>0].max())
    return {'mass_|v|<1':m1/tot,'mass_|v|<3/4':m34/tot,'mass_|v|>10':m10/tot,'sup_|v|_on_grid':float(sup),'norm2':tot}
def L_same(name,nr,thr=0.75):
    mu,g,kmax,(r0,r1)=STATES[name]
    xr,wr=leggauss(nr); rs=r0+(xr+1)*(r1-r0)/2; wr=wr*(r1-r0)/2
    k=(np.arange(2000000)+0.5)/2000000*2*kmax-kmax
    tot=0;m=0
    for r,w in zip(rs,wr):
        f=k*k+mu*mu-r*r; al=f>0
        if not al.any(): continue
        d=np.abs(g(k[al],r))**2; v=np.abs(k[al])/np.sqrt(f[al]); tot+=r*w*d.sum(); m+=r*w*d[v<thr].sum()
    return m/tot
f=open(sys.argv[1],'x')
for nr in (32,64,128):
    L=L_same('C',nr); row={'state':'C','nr':nr,'L_same_nodes':L}
    for t in ((40,160,320) if nr==32 else (40,160)):
        P,_=P_state('C',float(t),nr=nr); row['P_t=%d'%t]=P; row['diff_t=%d'%t]=P-L
    f.write(json.dumps(row)+'\n'); f.flush(); print(row,flush=True)
f.close()
