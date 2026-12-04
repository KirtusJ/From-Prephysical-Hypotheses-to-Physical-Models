"""p4_misc.py  Sections 3, 4, 5.2, 5.3, 6, 10 checks. sympy + numpy. Seed 20261204 for all random draws.
Predicates fixed before first run:
 D1 (Sec 3) sqrt(-g) R for ds^2=-N^2 dl^2+sum a_i^2 dx_i^2 equals V[sum l'^2-(sum l')^2]/N + d/dlambda(2 V sum l'/N) identically (sympy).
 D2 substitution l_i=x/3+sqrt(2/3) e_ia y_a with an explicit orthonormal e perp (1,1,1): sum l'^2-(sum l')^2 = (2/3)(-x'^2+|y'|^2).
 D3 Legendre transform of L gives N*(6 pi G/V)(-px^2+|py|^2+ptau^2); momenta signs px=-V x'/(12 pi G N), py,ptau positive sign.
 D4 on ptau=-sqrt(px^2-py^2): dx/dtau = xdot/taudot = px/Hcl ; dy/dtau=-py/Hcl ; taudot<0 for N>0 ; xdot has sign -px (so px>0 is CONTRACTION in lambda).
 D5 (Sec 4) e^{mu x} Theta_mu e^{-mu x} phi = hbar^2(-phi''+mu^2 phi) (sympy), and Theta_mu symmetric weight check by parts.
 D6 (Sec 5.3) j(k) increasing bijection; omega=|j|+m; (dk/dj) from inverse k(j)=sgn(j)sqrt((|j|+m)^2-m^2); numeric unitarity of W on random smooth g (rel err<1e-6); [X,j]=i dj/dk symbolic.
 D7 (Sec 6) 0<=1-p/sqrt(p^2+a^2)<=a^2/(2 p^2) for ALL p>0,a (1e6 random draws); and <= a^2/(2(p0-s)^2) on [p0-s,p0+s] for random 0<s<p0 INCLUDING s>=p0/2
    (report count with s>=p0/2 qualifying; expectation: bound still holds, so "s<p0/2" is sufficient, not needed).
 D8 (Sec 10) eq (6): for random (a,b,S,mu) with hypothesis S<a<=k<=b, |s|<=S tested per draw: omega_frozen-omega_exact in [0, S^2/(sqrt(a^2+mu^2)+sqrt(a^2+mu^2-S^2))]. Report qualifying count.
 D9 (Sec 10) slope: hypothesis S<|mu|, k in [a,b], |s|<=S, and flat-allowed k>|s|: flat v>=1; weighted v<=b/sqrt(b^2+mu^2-S^2)<1.
 D10 (Sec 10) sqrt(D'+h2)-sqrt(D') <= h2/(2 sqrt(D)) for D'>=D>0.
 D11 |p_psi(E)-p_phi(E)| <= ||psi-phi|| for random unit vectors and random effects 0<=E<=1 in dim 6 (2e4 draws) [used for (6) and clock noise].
 D12 clock noise: ||(e^{-i delta(om-<om>)}-1)psi|| <= |delta| Delta om, random discrete spectra (2e4 draws).
 D13 (Sec 5.2) variance identity Var_t = Var_0+2tC+t^2 Var v for a band packet g in H^1_0([1,2]) with random smooth phase, mu=1, checked by direct k-space
     computation at t in {-3,-1,0.5,2,7} (rel err<1e-8); Var v>0; flat: Var constant.
 D14 two-reading counterexample: real g (unchirped, C=0) => Var_{-T}=Var_{T}; three readings -T,0,T not all equal.
 D15 box amplitude g=1 on [1,2] (strictly positive on support, band-limited): second moment infinite (||g'||^2 diverges: truncated x^2-moment grows linearly with cutoff).
 D16 c=1 fragility: for z in 0..8 compute 1-c^2 with c^2 from (i) np.sum(abs(v)**2), (ii) python sum, (iii) np.linalg.norm(v)**2, (iv) np.vdot(v,v).real; report any negative radicand.
 D17 fine-grid capture: for t in {0.01,0.1,1,5,15,40}, mu=1, band [1,2], g=sqrt2 sin(pi(k-1)), d=0.7, with 400-node midpoint rule: max_c P(c,t) < P(0,0); gap printed (gap->0 as t->0).
Result p4_result.txt (no overwrite)."""
import os,sys,numpy as np,sympy as sp
out="p4_result.txt"
if os.path.exists(out): sys.exit("refuse")
L=[]
def rec(n,ok,v): L.append(f"{n}\t{'PASS' if ok else 'FAIL'}\t{v}"); print(L[-1],flush=True)
rng=np.random.default_rng(20261204)
# D1
lam=sp.symbols('lambda'); xs=sp.symbols('x1:4'); N=sp.Function('N')(lam); l=[sp.Function(f'l{i}')(lam) for i in range(3)]
co=[lam,*xs]; gm=sp.diag(-N**2,*[sp.exp(2*li) for li in l]); gi=gm.inv()
Gam=[[[sum(gi[a,d]*(sp.diff(gm[d,b],co[c])+sp.diff(gm[d,c],co[b])-sp.diff(gm[b,c],co[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,c): return sum(sp.diff(Gam[a][b][c],co[a])-sp.diff(Gam[a][b][a],co[c])+sum(Gam[a][a][d]*Gam[d][b][c]-Gam[a][c][d]*Gam[d][b][a] for d in range(4)) for a in range(4))
R=sp.simplify(sum(gi[b,b]*Ric(b,b) for b in range(4)))
V=sp.exp(sum(l)); ld=[sp.diff(li,lam) for li in l]
tgt=V*(sum(d**2 for d in ld)-sum(ld)**2)/N+sp.diff(2*V*sum(ld)/N,lam)
rec("D1",sp.simplify(N*V*R-tgt)==0,sp.simplify(N*V*R-tgt))
# D2
xd,y1,y2=sp.symbols('xd y1d y2d'); e=sp.Matrix([[1/sp.sqrt(2),1/sp.sqrt(6)],[-1/sp.sqrt(2),1/sp.sqrt(6)],[0,-2/sp.sqrt(6)]])
lv=[xd/3+sp.sqrt(sp.Rational(2,3))*(e[i,0]*y1+e[i,1]*y2) for i in range(3)]
rec("D2",sp.simplify(sum(v**2 for v in lv)-sum(lv)**2-sp.Rational(2,3)*(-xd**2+y1**2+y2**2))==0,"ok")
# D3,D4
G,Vs,Ns=sp.symbols('G V N',positive=True); td=sp.symbols('taud'); px,py1,py2,pt=sp.symbols('p_x p_y1 p_y2 p_tau')
Lg=Vs/(24*sp.pi*G*Ns)*(-xd**2+y1**2+y2**2+td**2)
mom=[sp.diff(Lg,q) for q in (xd,y1,y2,td)]
sol=sp.solve([mom[0]-px,mom[1]-py1,mom[2]-py2,mom[3]-pt],[xd,y1,y2,td],dict=True)[0]
H=sp.simplify((px*xd+py1*y1+py2*y2+pt*td-Lg).subs(sol))
rec("D3",sp.simplify(H-Ns*6*sp.pi*G/Vs*(-px**2+py1**2+py2**2+pt**2))==0 and sp.simplify(mom[0]+Vs*xd/(12*sp.pi*G*Ns))==0 and sp.simplify(mom[3]-Vs*td/(12*sp.pi*G*Ns))==0,(mom[0],mom[1],mom[3]))
Hc=sp.sqrt(px**2-py1**2-py2**2)
dxdt=sp.simplify((sol[xd]/sol[td]).subs(pt,-Hc)); dydt=sp.simplify((sol[y1]/sol[td]).subs(pt,-Hc))
rec("D4",sp.simplify(dxdt-px/Hc)==0 and sp.simplify(dydt+py1/Hc)==0,("taudot=",sol[td],"xdot=",sol[xd],"=> for p_tau<0,N>0: taudot<0; xdot sign = -sign(p_x)"))
# D5
x,mu,hb=sp.symbols('x mu hbar',real=True); ph=sp.Function('phi')(x); psi=sp.exp(-mu*x)*ph
Th=-hb**2*sp.exp(-2*mu*x)*sp.diff(sp.exp(2*mu*x)*sp.diff(psi,x),x)
rec("D5",sp.simplify(sp.exp(mu*x)*Th-hb**2*(-sp.diff(ph,x,2)+mu**2*ph))==0,"Theta_mu -> hbar^2(-d^2+mu^2); flat -d^2 <-> Theta_mu - hbar^2 mu^2")
# D6
k,m=sp.symbols('k m',positive=True); j=sp.sqrt(k**2+m**2)-m
ok1=sp.simplify(sp.diff(j,k)-k/sp.sqrt(k**2+m**2))==0 and sp.simplify(sp.sqrt(k**2+m**2)-(j+m))==0
ok2=sp.simplify(sp.sqrt((j+m)**2-m**2)-k)==0
kk=np.linspace(-12,12,2400001); mm=1.3; g=np.exp(-(kk-0.7)**2)*(1+0.3*np.sin(3*kk))*np.exp(1j*kk**2)
jj=np.sign(kk)*(np.sqrt(kk**2+mm**2)-mm); dj=np.abs(kk)/np.sqrt(kk**2+mm**2)
msk=dj>0; Wg=g[msk]/np.sqrt(dj[msk]); n1=np.trapezoid(abs(g)**2,kk); n2=np.trapezoid(abs(Wg)**2,jj[msk])
rec("D6",ok1 and ok2 and abs(n1-n2)/n1<1e-6 and bool((np.diff(jj)>0).all()),(n1,n2,"[X,j]=W[i d_k, j(k)]W^-1 = i j'(k) = i k/sqrt(k^2+m^2): varies"))
# D7
p=10**rng.uniform(-4,4,10**6); a=10**rng.uniform(-4,4,10**6)*rng.choice([-1,1],10**6)
lhs=a*a/(p*p+a*a+p*np.sqrt(p*p+a*a))  # exact form of 1-p/sqrt(p^2+a^2), stable
ok=(lhs>=0)&(lhs<=a*a/(2*p*p)*(1+1e-12))
p0=10**rng.uniform(-2,2,10**6); s=p0*rng.uniform(0,1,10**6)*0.999; u=rng.uniform(-1,1,10**6); pp=p0+s*u
l2=a*a/(pp*pp+a*a+pp*np.sqrt(pp*pp+a*a)); ok2=l2<=a*a/(2*(p0-s)**2)*(1+1e-12); big=s>=p0/2
rec("D7",bool(ok.all()) and bool(ok2.all()),("all p>0 ok",int(ok.sum()),"interval draws",10**6,"with s>=p0/2",int(big.sum()),"of which hold",int(ok2[big].sum())))
# D8, D9
n=10**6; a_=10**rng.uniform(-2,2,n); b_=a_*(1+10**rng.uniform(-2,2,n)); S=10**rng.uniform(-2,2,n); muv=10**rng.uniform(-2,2,n)*rng.choice([0,1,1,1],n)
kq=a_+(b_-a_)*rng.uniform(0,1,n); sq=S*rng.uniform(0,1,n)
hyp=S<a_
fz=np.sqrt(kq**2+muv**2); ex=np.sqrt(np.where(hyp,kq**2+muv**2-sq**2,1)); diff=sq**2/(fz+ex); bd=S**2/(np.sqrt(a_**2+muv**2)+np.sqrt(np.where(hyp,a_**2+muv**2-S**2,1)))
rec("D8",bool(((diff>=0)&(diff<=bd*(1+1e-12)))[hyp].all()),("qualify",int(hyp.sum()),"of",n,"mu=0 among qualifying",int((hyp&(muv==0)).sum())))
h9=(S<muv)&(kq>sq)
v0=kq/np.sqrt(np.where(h9,kq**2-sq**2,1)); vm=kq/np.sqrt(np.where(h9,kq**2+muv**2-sq**2,1)); ub=b_/np.sqrt(np.where(h9,b_**2+muv**2-S**2,1))
rec("D9",bool(((v0>=1)&(vm<=ub*(1+1e-12))&(ub<1))[h9].all()),("qualify",int(h9.sum()),"of",n))
D=10**rng.uniform(-3,3,n); Dp=D*(1+10**rng.uniform(-3,3,n)*rng.choice([0,1],n)); h2=10**rng.uniform(-3,3,n)
dq=h2/(np.sqrt(Dp+h2)+np.sqrt(Dp)); rec("D10",bool((dq<=h2/(2*np.sqrt(D))*(1+1e-12)).all()),n)
# D11,D12
bad=0; worst=0
for _ in range(20000):
    A=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)); Hh=A@A.conj().T; ev=np.linalg.eigvalsh(Hh); E=Hh/ev.max()*rng.uniform(0,1)
    ps=rng.normal(size=6)+1j*rng.normal(size=6); ps/=np.linalg.norm(ps); ph_=ps+rng.uniform(0,1.5)*(rng.normal(size=6)+1j*rng.normal(size=6)); ph_/=np.linalg.norm(ph_)
    d_=abs(np.vdot(ps,E@ps).real-np.vdot(ph_,E@ph_).real); nn=np.linalg.norm(ps-ph_); worst=max(worst,d_/nn); bad+=d_>nn*(1+1e-12)
rec("D11",bad==0,("worst ratio",worst))
bad=0; worst=0
for _ in range(20000):
    om=rng.uniform(0,10,8); ps=rng.normal(size=8)+1j*rng.normal(size=8); ps/=np.linalg.norm(ps); pr=abs(ps)**2; mo=(pr*om).sum(); so=np.sqrt((pr*(om-mo)**2).sum()); de=rng.normal()*3
    lhs_=np.linalg.norm((np.exp(-1j*de*(om-mo))-1)*ps); worst=max(worst,lhs_/(abs(de)*so)); bad+=lhs_>abs(de)*so*(1+1e-12)
rec("D12",bad==0,("worst ratio",worst))
# D13,D14
K=np.linspace(1,2,200001); env=np.sin(np.pi*(K-1))**2; phs=2.0*np.sin(5*K)+3*(K-1.4)**2
def stats(gc,t,mu_):
    om=np.sqrt(K**2+mu_**2); gt=gc*np.exp(-1j*t*om); nrm=np.trapezoid(abs(gt)**2,K); dg=np.gradient(gt,K)
    mx=np.trapezoid((np.conj(gt)*1j*dg).real,K)/nrm; m2=np.trapezoid(abs(dg)**2,K)/nrm; return mx,m2-mx**2
def chk(gc,mu_):
    om=np.sqrt(K**2+mu_**2); v=K/om; nrm=np.trapezoid(abs(gc)**2,K); pr=abs(gc)**2/nrm
    mv=np.trapezoid(pr*v,K); vv=np.trapezoid(pr*(v-mv)**2,K); dg=np.gradient(gc,K); xg=1j*dg
    mx0,var0=stats(gc,0,mu_); C=np.trapezoid((np.conj(xg-mx0*gc)*(v-mv)*gc).real,K)/nrm
    errs=[abs(stats(gc,t,mu_)[1]-(var0+2*t*C+t*t*vv))/stats(gc,t,mu_)[1] for t in (-3,-1,0.5,2,7)]
    return max(errs),vv,C,var0
e1,vv1,C1,var0=chk(env*np.exp(1j*phs),1.0); e0,vv0,C0,_=chk(env*np.exp(1j*phs),0.0)
rec("D13",e1<1e-8 and vv1>0 and abs(vv0)<1e-20 and abs(C0)<1e-12,("maxrelerr",e1,"Var v",vv1,"C",C1,"flat Var v",vv0,"flat C",C0))
vm_=stats(env.astype(complex),-4,1.0)[1]; vp_=stats(env.astype(complex),4,1.0)[1]; v00=stats(env.astype(complex),0,1.0)[1]
rec("D14",abs(vm_-vp_)<1e-10 and v00<vm_-1e-6,(vm_,v00,vp_))
# D15: box: |psi(x)|^2 = (1/2pi) (sin(x/2)/(x/2))^2 ; int_{-X}^{X} x^2 |psi|^2 dx ~ (2/pi)(X - sin X)
Xs=[10,100,1000,10000]; vals=[]
for X in Xs:
    xx=np.linspace(-X,X,int(40*X)+1); rho=(1/(2*np.pi))*np.sinc(xx/(2*np.pi))**2; vals.append(np.trapezoid(xx**2*rho,xx))
rec("D15",vals[-1]/vals[-2]>9 and vals[-2]/vals[-3]>9,("truncated second moments (grow ~ 2X/pi)",vals))
# D16
ks=np.arange(-4,5); neg=[]
for z in range(9):
    v=np.exp(-2j*np.pi*ks*z/9)/3
    for nm,c2 in (("npsum",np.sum(abs(v)**2)),("pysum",sum(abs(vv_)**2 for vv_ in v)),("norm",np.linalg.norm(v)**2),("vdot",np.vdot(v,v).real),("sum |.|^2 re/im",float((v.real**2+v.imag**2).sum()))):
        if 1-c2<0: neg.append((z,nm,1-c2))
rec("D16 (PASS means no negative radicand found)",len(neg)==0,neg)
# D17
n=400; kq=1+(np.arange(n)+.5)/n; gq=np.sqrt(2)*np.sin(np.pi*(kq-1)); Dq=kq[:,None]-kq[None,:]; SK=np.sinc(0.7*Dq/np.pi)*np.outer(gq,gq)/n**2
omq=np.sqrt(kq**2+1); Dom=omq[:,None]-omq[None,:]
P00=0.7/np.pi*SK.sum(); resl=[]
for t in (0.01,0.1,1,5,15,40):
    vbar=0.8; cc=np.linspace(t*0.5-3,t*1.0+3,3001); mx=max(0.7/np.pi*np.sum(SK*np.cos(Dq*c-t*Dom)) for c in cc); resl.append((t,P00-mx))
rec("D17",all(g_>0 for _,g_ in resl),("P00",P00,resl))
open(out,"x").write("\n".join(L)+"\n")
