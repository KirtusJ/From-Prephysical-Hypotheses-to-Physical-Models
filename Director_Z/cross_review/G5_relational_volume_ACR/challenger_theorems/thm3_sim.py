"""Theorem 3 + Section 8.1 + finite-time version, by position-space simulation (states radial in s).
psi(x,rho,t)=(2pi)^-3/2 int dk e^{ikx} int 2pi r dr J0(r rho) g(k,r) e^{-i t omega_mu};  density |psi|^2 on (x, y in R^2), |y|=rho.
Gauss-Legendre in k (per sign) and r; trapezoid in x and rho.  Independent r-grids for flat and embedded states
(embedded amplitude is the function g(k, sqrt(r'^2-mu^2)) on a GL grid in r'), so isometry is not built in.
States:
 F   flat mu=0: g=bump(|k|-2) * bump((r/|k|)/0.8) * (1 if k>0 else 0.6e^{0.7i})   [both signs of k; |v_x|<=5/3]
 JF  weighted mu=2: the Theorem-1 image of F.
 Wst weighted mu=2 inner: g=bump((|k|-1)/0.5)*bump(r) * same sign factor  [|k|<=b=1.5, |s|<=S=1<|mu|; gamma=3/5.25]
Hypothesis checks reported per state: support inside cone (min f on support), S<|mu| for Wst, JF support in |s|>=|mu|.
Predicates (fixed before run):
 T3a  E W_t(F) decreases toward 0 along t=5,10,20,40,80.
 T3b  |E W_t(JF) - <mu^2/(omega^2+mu^2)>| decreases along the same t; limit value > 0.
 T3c  E G_t(F) -> 1/2 and E G_t(JF) -> <1/2+mu^2/(2(2k^2+mu^2))> (differences decrease).
 T3d  Theorem 1 through position space: |P_F{|x|<3t/4} - P_JF{|x|<3t/4}| at each t is at the level of the mass deficit of the grids (reported), i.e. no separation.
 T3e  Sec 8.1: A_T (T=10) from position second moments equals <v_x^2> for F, JF, Wst within the tail/mass deficit (reported).
 T3f  finite-time Thm 3: second difference of <x^2-|y|^2>/(2T^2) equals 1-mu^2<omega^-2> (F: 1).
 T3g  flat F has max fourth moment of x over the slices >= T^4 (claim derived by challenger: C>=T^4 is forced for any flat state).
 T3h  with C=max fourth moments over F and Wst slices, R^2=1.01*4C/(gamma T^2): clipped A_T(F) > clipped A_T(Wst), each clipping error <= 2C/(R^2 T^2).
 T3i  with C'=max E|z|^4 over F, JF slices, Omega=sup omega on JF (=3), w=1, R'^2=1.01*4C' Omega^2/(mu^2 T^2): clipped Q-differences disjoint and errors <= 2C'/(R'^2 T^2).
Command: python3 thm3_sim.py thm3_result.jsonl    (deterministic; no RNG)
"""
import numpy as np, json, sys
from numpy.polynomial.legendre import leggauss
from scipy.special import j0
def bump(u):
    u=np.asarray(u,float); o=np.zeros_like(u); m=np.abs(u)<1; o[m]=np.exp(-1/(1-u[m]**2)); return o
sg=lambda k: np.where(k>0,1.0,0.6*np.exp(0.7j))
def gF(k,r): return bump(np.abs(k)-2)*bump((r/np.abs(k))/0.8)*sg(k)
def gJF(k,rp): return gF(k,np.sqrt(np.maximum(rp*rp-4,0)))*(rp>=2)
def gW(k,r): return bump((np.abs(k)-1)/0.5)*bump(r)*sg(k)
#        mu, g, k-interval(|k|), r-interval, vxmax, vymax
ST={'F':(0.0,gF,(1,3),(0,2.4),5/3,4/3),'JF':(2.0,gJF,(1,3),(2,np.sqrt(4+5.76)),5/3,3.6),'Wst':(2.0,gW,(0.5,1.5),(0,1),0.75,0.6)}
def nodes(nm,t):
    mu,g,(k0,k1),(r0,r1),vx,vy=ST[nm]; X=vx*abs(t)+40; Y=vy*abs(t)+40
    nk=int(0.8*(X+vx*abs(t))*(k1-k0))+120; nr=int(0.8*(Y+vy*abs(t))*(r1-r0))+120
    x,w=leggauss(nk); kp=k0+(x+1)*(k1-k0)/2; wk=w*(k1-k0)/2
    k=np.concatenate([-kp[::-1],kp]); wk=np.concatenate([wk[::-1],wk])
    x,w=leggauss(nr); r=r0+(x+1)*(r1-r0)/2; wr=w*(r1-r0)/2
    K,R=np.meshgrid(k,r,indexing='ij'); amp=g(K,R); f=K*K+mu*mu-R*R
    return mu,k,wk,r,wr,amp,f,X,Y
def fourier_stats(nm):
    mu,k,wk,r,wr,amp,f,X,Y=nodes(nm,40.0)
    d=np.abs(amp)**2*wk[:,None]*(2*np.pi*r*wr)[None,:]; n=d.sum(); sup=d>0
    om2=np.where(sup,f,1.0); K=k[:,None]; R=r[None,:]
    E=lambda h: float((d*h).sum()/n)
    return {'state':nm,'norm2':float(n),'min_f_on_support':float(f[sup].min()),'min_r_on_support':float(np.broadcast_to(R,f.shape)[sup].min()),
            'max_r_on_support':float(np.broadcast_to(R,f.shape)[sup].max()),'max_omega':float(np.sqrt(f[sup].max())),
            'lim_W':E(mu*mu/(om2+mu*mu)),'lim_G':E(0.5+mu*mu/(2*(2*K*K+mu*mu))),'<vx^2>':E(K*K/om2),'<vy^2>':E(R*R/om2),
            '1-mu^2<om^-2>':E(1-mu*mu/om2),'<vx^4>':E((K*K/om2)**2)}
def density(nm,t,dx=0.2,drho=0.15):
    mu,k,wk,r,wr,amp,f,X,Y=nodes(nm,t)
    om=np.sqrt(np.where(f>0,f,0)); Gt=amp*np.exp(-1j*t*om)*wk[:,None]*(r*wr)[None,:]
    nrm=(np.abs(amp)**2*wk[:,None]*(2*np.pi*r*wr)[None,:]).sum()
    xs=np.arange(-X,X+dx/2,dx); rho=np.arange(0,Y+drho/2,drho)
    psi=(np.exp(1j*np.outer(xs,k))@Gt)@j0(np.outer(r,rho))*(2*np.pi)/(2*np.pi)**1.5
    wx=np.full(len(xs),dx); wx[[0,-1]]=dx/2; wrho=np.full(len(rho),drho); wrho[[0,-1]]=drho/2
    dens=np.abs(psi)**2*wx[:,None]*(2*np.pi*rho*wrho)[None,:]/nrm
    return xs[:,None],rho[None,:],dens
def stats(nm,t):
    x,rho,d=density(nm,t); m=d.sum(); E=lambda h: float((d*h).sum())
    o={'state':nm,'t':t,'mass':float(m),'mass_deficit':float(1-m),'<x^2>':E(x*x),'<rho^2>':E(rho*rho),'<x^4>':E(x**4),'<|z|^4>':E((x*x+rho*rho)**2)}
    if t>0:
        Q=(x*x-rho*rho)/t**2; p=np.maximum(1-Q,0); o['E_W']=E(p/(1+p)); o['E_G']=E((1+rho**2/t**2)/(1+(x*x+rho*rho)/t**2))
        o['P(|x|<3t/4)']=E((np.abs(x)<0.75*t)*1.0)
    return o,(x,rho,d)
fo=open(sys.argv[1],'x')
def emit(d): fo.write(json.dumps(d)+'\n'); fo.flush(); print(d,flush=True)
FS={nm:fourier_stats(nm) for nm in ST}
for nm in ST: emit(FS[nm])
for t in (5.,10.,20.,40.,80.):
    for nm in ('F','JF'):
        o,_=stats(nm,t); o['lim_W']=FS[nm]['lim_W']; o['lim_G']=FS[nm]['lim_G']; emit(o)
T=10.; sl={}
for nm in ST:
    for t in (-T,0.,T): sl[nm,t]=stats(nm,t)
    A=(sl[nm,T][0]['<x^2>']+sl[nm,-T][0]['<x^2>']-2*sl[nm,0.][0]['<x^2>'])/(2*T*T)
    Qd=A-(sl[nm,T][0]['<rho^2>']+sl[nm,-T][0]['<rho^2>']-2*sl[nm,0.][0]['<rho^2>'])/(2*T*T)
    emit({'state':nm,'T':T,'A_T':A,'<vx^2>':FS[nm]['<vx^2>'],'Qdiff':Qd,'1-mu^2<om^-2>':FS[nm]['1-mu^2<om^-2>'],
          'x4_slices':[sl[nm,t][0]['<x^4>'] for t in (-T,0.,T)],'z4_slices':[sl[nm,t][0]['<|z|^4>'] for t in (-T,0.,T)],
          'x2_slices':[sl[nm,t][0]['<x^2>'] for t in (-T,0.,T)],'mass_deficits':[sl[nm,t][0]['mass_deficit'] for t in (-T,0.,T)],'T^4':T**4})
def clipA(nm,R):
    v=[float((sl[nm,t][1][2]*np.minimum(sl[nm,t][1][0]**2,R*R)).sum()) for t in (-T,0.,T)]; return (v[2]+v[0]-2*v[1])/(2*T*T)
def clipQ(nm,R):
    v=[]
    for t in (-T,0.,T):
        x,rho,d=sl[nm,t][1]; z2=x*x+rho*rho; v.append(float((d*(x*x-rho*rho)*np.minimum(1,R*R/np.maximum(z2,1e-300))).sum()))
    return (v[2]+v[0]-2*v[1])/(2*T*T)
C=max(sl[nm,t][0]['<x^4>'] for nm in ('F','Wst') for t in (-T,0.,T)); gam=3/5.25; R=np.sqrt(1.01*4*C/(gam*T*T))
AF=(sl['F',T][0]['<x^2>']+sl['F',-T][0]['<x^2>']-2*sl['F',0.][0]['<x^2>'])/(2*T*T); AW=(sl['Wst',T][0]['<x^2>']+sl['Wst',-T][0]['<x^2>']-2*sl['Wst',0.][0]['<x^2>'])/(2*T*T)
emit({'sec81':True,'C':C,'C/T^4':C/T**4,'gamma':gam,'R':R,'R/T':R/T,'2/sqrt(gamma)':2/np.sqrt(gam),'bound_2C/(R^2T^2)':2*C/(R*R*T*T),
      'A_F':AF,'A_F_clipped':clipA('F',R),'A_W':AW,'A_W_clipped':clipA('Wst',R),'1-gamma':1-gam})
C2=max(sl[nm,t][0]['<|z|^4>'] for nm in ('F','JF') for t in (-T,0.,T)); Om=3.0; R2=np.sqrt(1.01*4*C2*Om**2/(4*T*T))
QF=FS['F']['1-mu^2<om^-2>']; QJ=FS['JF']['1-mu^2<om^-2>']
emit({'finite_time_thm3':True,'Cprime':C2,'Rprime':R2,'bound':2*C2/(R2*R2*T*T),'Qdiff_F_clipped':clipQ('F',R2),'Qdiff_JF_clipped':clipQ('JF',R2),
      'ideal_F':QF,'ideal_JF':QJ,'upper_bound_1-w mu^2/Om^2':1-4/Om**2})
fo.close()
