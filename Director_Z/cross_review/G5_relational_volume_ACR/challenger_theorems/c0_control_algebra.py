"""Control + algebra checks. Predicates fixed before first run.
A1 control: omega=4/5, k/omega=5/4, mu^2/(omega^2+mu^2)=25/29 (exact rationals).
A2 G(v) for v=(k,-s)/omega equals 1/2+mu^2/(2(2k^2+mu^2)) (sympy simplify ==0).
A3 |grad G| <= 2|u|/(1+|u|^2) <= 1 on 10^6 random u in R^3 (log-uniform norm 1e-3..1e3). PASS iff max ratio<=1+1e-12 (rounding only).
A4 |d/dlog(lam) G(lam u)| <= 1/2 on same sample.
A5 W at limiting velocity equals mu^2/(omega^2+mu^2) (sympy), using v_x^2-|v_y|^2=1-mu^2/omega^2.
A6 mode values: flat shape speed 3/4, weighted sqrt(109)/4, both vol speeds 5/4.
A7 sup |v_mu| over |k|<|mu|/2,|s|<|mu|/2 is <= 1/2 (grid, mu=2 and mu=0.3).
A8 gamma: for random (b,S,mu) with S<|mu| (hypothesis tested, count reported) sup v^2 on |k|<=b,|s|<=S equals 1-gamma.
A9 truncation bound eq:trunc: random (a,b,S,mu) with S<a (count reported): max_{k in[a,b],s<=S} [sqrt(k^2+mu^2)-sqrt(k^2+mu^2-s^2)] <= S^2/(sqrt(a^2+mu^2)+sqrt(a^2+mu^2-S^2)).
A10 appendix aperture numbers 0.1792553539 and 0.1780172418 (c=12.2,t=15,mu=1) to 1e-9.
A11 clipping pointwise: |x^2-min(x^2,R^2)|<=x^4/R^2 ; |Q-Q*min(1,R^2/|z|^2)|<=|z|^4/R^2 on random sample.
Command: python3 c0_control_algebra.py   (seed 20261204)
"""
import numpy as np, sympy as sp, json, os
out={}
mu,k=sp.Integer(2),sp.Integer(1); s2=sp.Rational(436,100)
om=sp.sqrt(k**2+mu**2-s2)
out['A1']=[str(om),str(k/om),str(sp.nsimplify(mu**2/(om**2+mu**2)))]
K,S,M=sp.symbols('k s mu',positive=True)
w2=K**2+M**2-S**2
G=(1+S**2/w2)/(1+(K**2+S**2)/w2)
out['A2']=str(sp.simplify(G-(sp.Rational(1,2)+M**2/(2*(2*K**2+M**2)))))
Q=(K**2-S**2)/w2
out['A5']=str(sp.simplify((1-Q)/(1+(1-Q))-M**2/(w2+M**2)))
out['A6']=[str(sp.Rational(6,10)/om), str(sp.nsimplify(sp.sqrt(s2)/om)), str(sp.simplify(sp.sqrt(s2)/om-sp.sqrt(109)/4))]
rng=np.random.default_rng(20261204)
n=10**6
d=rng.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]
u=d*10**rng.uniform(-3,3,size=(n,1))
ux=u[:,0]; a=u[:,1]**2+u[:,2]**2; b=ux**2; D=1+a+b
gx=-2*ux*(1+a)/D**2; gy=2*b*np.sqrt(a)/D**2
gn=np.hypot(gx,gy); bound=2*np.sqrt(a+b)/D
out['A3']={'max_gradnorm':float(gn.max()),'max_ratio_to_2u/(1+u^2)':float((gn/bound).max()),'max_bound':float(bound.max())}
out['A4']={'max_abs_dil':float((2*b/D**2).max())}
# finite-difference cross-check of gradient formula
def Gf(u): return (1+u[:,1]**2+u[:,2]**2)/(1+(u**2).sum(1))
e=1e-6; fd=np.stack([(Gf(u+e*np.eye(3)[i])-Gf(u-e*np.eye(3)[i]))/(2*e) for i in range(3)],1)
sel=(np.linalg.norm(u,axis=1)>1e-1)&(np.linalg.norm(u,axis=1)<1e1)
out['A3']['fd_check_max_abs_diff_norm']=float(np.abs(np.linalg.norm(fd[sel],axis=1)-gn[sel]).max())
for m in (2.0,0.3):
    kk,ss=np.meshgrid(np.linspace(-m/2,m/2,801),np.linspace(0,m/2,801))
    out['A7_mu%s'%m]=float((np.abs(kk)/np.sqrt(kk**2+m*m-ss**2)).max())
q=0;bad=0;tot=2000;mx=0
for _ in range(tot):
    b_,S_,m_=rng.uniform(0.1,5),rng.uniform(0.05,5),rng.uniform(0.05,5)*rng.choice([-1,1])
    if not S_<abs(m_): continue
    q+=1
    kk,ss=np.meshgrid(np.linspace(-b_,b_,201),np.linspace(0,S_,201))
    sup=(kk**2/(kk**2+m_*m_-ss**2)).max(); gam=(m_*m_-S_*S_)/(b_*b_+m_*m_-S_*S_)
    mx=max(mx,abs(sup-(1-gam)));  bad+= sup>1-gam+1e-12
out['A8']={'sampled':tot,'qualify':q,'violations':int(bad),'max_abs(sup-(1-gamma))':mx}
q=0;bad=0
for _ in range(tot):
    a_,b_,S_,m_=rng.uniform(0.1,3),rng.uniform(0.1,6),rng.uniform(0.05,3),rng.uniform(0,4)*rng.choice([-1,1])
    if not (S_<a_ and a_<b_): continue
    q+=1
    kk,ss=np.meshgrid(np.linspace(a_,b_,101),np.linspace(0,S_,101))
    lhs=(np.sqrt(kk**2+m_*m_)-np.sqrt(kk**2+m_*m_-ss**2)).max()
    rhs=S_**2/(np.sqrt(a_*a_+m_*m_)+np.sqrt(a_*a_+m_*m_-S_*S_)); bad+= lhs>rhs*(1+1e-12)
out['A9']={'sampled':tot,'qualify':q,'violations':int(bad)}
kn=1+(np.arange(64)+.5)/64; g=np.sqrt(2)*np.sin(np.pi*(kn-1)); dd=0.7
def P(c,t,m):
    w=np.sqrt(kn**2+m*m) if m else np.abs(kn)
    dk=kn[:,None]-kn[None,:]
    return dd/np.pi*np.sum(np.outer(g,g)*np.sinc(dd*dk/np.pi)*np.cos(dk*c-t*(w[:,None]-w[None,:])))/64**2
scan=max(P(15*(0.6+0.005*i),15,1) for i in range(81))
out['A10']={'P0':P(0,0,1),'flat_c15_t15':P(15,15,0),'weighted_c12.2_t15':P(12.2,15,1),'P0-maxscan':P(0,0,1)-scan}
x=rng.normal(size=n)*10**rng.uniform(-2,2,size=n); R=10**rng.uniform(-2,2,size=n)
e1=np.abs(x**2-np.minimum(x**2,R**2))-x**4/R**2
z=rng.normal(size=(n,3))*10**rng.uniform(-2,2,size=(n,1)); z2=(z**2).sum(1); Qz=z[:,0]**2-z[:,1]**2-z[:,2]**2
e2=np.abs(Qz-Qz*np.minimum(1,R**2/z2))-z2**2/R**2
out['A11']={'max_excess_x':float(e1.max()),'max_excess_Q':float(e2.max())}
fn='c0_result.json'
with open(fn,'x') as f: json.dump(out,f,indent=1)
print(json.dumps(out,indent=1))
