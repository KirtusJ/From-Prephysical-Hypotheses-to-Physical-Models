"""Reconstruct the split oscillator and solve for the cost of remote dependence.
No external inputs. The numerical LPs only cross-check the analytic certificates.
"""
from itertools import product, combinations
from pathlib import Path
import math
import json
import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog
from flint import arb, ctx

EPS = 2e-12


def check(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def optical(q=1/16, h=.2, visibility=1., tau=2/3):
    """Tensor order M,R,dump,spin. Momentum-real basis i^n|n>.
    Return P(W=i,b|y), P(D=click,b|y), b=0 for no, b=1 for yes.
    """
    I = np.eye(2)
    k = quad(lambda p: 2*math.sqrt(2/math.pi)*p*math.exp(-p*p),
             0, np.inf, epsabs=1e-13, epsrel=1e-13)[0]
    S = np.array([[0., k], [k, 0.]])
    sign = [(I-S)/2, (I+S)/2]
    W = [np.zeros((4,4)) for _ in range(3)]
    for i,j in product(range(2),repeat=2):
        W[i+j] += np.kron(sign[i], sign[j])
    D = np.diag([0., 1., 1., 1.])
    # The click convention on |11> is immaterial. It is unoccupied.
    vac = np.eye(16)[0]
    exc = np.zeros(16)
    exc[[9,5,3]] = np.sqrt([tau/2,tau/2,1-tau])
    rho = (1-q)*np.outer(vac,vac)+q*np.outer(exc,exc)
    rho += visibility*math.sqrt(q*(1-q))*(np.outer(vac,exc)+np.outer(exc,vac))
    check(abs(np.trace(rho)-1)<EPS and np.linalg.eigvalsh(rho).min()>-EPS, 'state')
    m=np.zeros((3,3,2))
    d=np.zeros((3,2))
    for y in range(3):
        v=np.array([1., (y-1)*h])
        B=np.outer(v,v)/np.dot(v,v)
        for j,F in enumerate([I-B,B]):
            def prob(E):
                return np.trace(rho @ np.kron(E,np.kron(I,F)))
            m[y,:,j] = [prob(E) for E in W]
            d[y,j] = prob(D)
    check(np.min(m)>-EPS and np.min(d)>-EPS and np.min(m.sum(1)-d)>-EPS, 'positive')
    check(np.max(np.ptp(m.sum(2),axis=0))<EPS and np.ptp(d.sum(1))<EPS, 'signals')
    return m,d


def score(m,d):
    return d[1,0]-sum(m[j,j,0] for j in range(3))-d[0,1]-d[2,1]


def bounds():
    pi=arb.pi()
    q,h,t=arb(1)/16,arb(1)/5,arb(2)/3
    k=(t/pi).sqrt()
    x=4*h*k*(q*(1-q)).sqrt()
    y=2*q*(1-t)+h*h*(1+2*q*(t-k*k))
    g=(x-y)/(2*(1+h*h))
    check(g>arb('.0025323') and g<arb('.0025324'), 'strict gap')
    check(pi/(pi+2)<t<3*pi/(3*pi+4), 'threshold interval')
    # Local bound on each trial, independent uniform settings.
    pplus=q*t/6
    pminus=pplus-g/6
    bet=arb(3)/100
    rate=pplus*(1+bet).log()+pminus*(1-bet).log()
    check(rate>0 and y/x>arb('.94') and y/x<arb('.941'),'calibration')
    return dict(gap=g,nonlocal_weight=3*g/2,threshold=pi/(pi+2),binary_threshold=3*pi/(3*pi+4),
                vis_fixed=y/x,vis_optimal=pi.sqrt()/2,positive=pplus,negative=pminus,
                log_growth=rate,drift_scale=arb(1000).log()/rate)


def proof_cells():
    """Validate tight-event identities and strict residual inequalities by Arb.
    The construction sets z_i^i = U_i exactly, not by a float comparison."""
    tau,q,h=arb(2)/3,arb(1)/16,arb(1)/5
    k=(tau/arb.pi()).sqrt()
    labels=[-1,0,1]
    high,low={},{}
    for y in labels:
        f=y*h
        d=[tau*q/(1+f*f),tau*q*f*f/(1+f*f)]
        for i in labels:
            x,z=(arb(1)/4,(1+2*k*k)/4) if i else (arb(1)/2,arb(1)/2-k*k)
            cross=i*k*f*(q*(1-q)).sqrt()
            m=[(x*f*f*(1-q)+z*q-cross)/(1+f*f),
               (x*(1-q)+z*q*f*f+cross)/(1+f*f)]
            check(d[1]<m[1], 'click yes term')
            if i==y:
                check(m[0]<d[0],'diagonal minimum')
            high[y,i]=min(m[0],d[0])+d[1]
            bob=[(f*f*(1-q)+q)/(1+f*f),((1-q)+f*f*q)/(1+f*f)]
            low[y,i]=sum(max(arb(0),m[j]+d[j]-bob[j]) for j in [0,1])
    top={i:high[i,i] for i in labels}
    delta=tau*q-sum(top.values())
    check(delta.overlaps(bounds()['gap']),'event identity')
    for y,i in product(labels,repeat=2):
        check(low[y,i]<top[i], 'lower box')
        if i!=y:
            check(high[y,i]>top[i]+delta/2, 'off diagonal slack')
    return dict(delta=delta,diagonal_bounds=[top[i] for i in labels])


def local_weight(m,d):
    """Maximize dominated local probability mass by deterministic vertices."""
    n,k,_=m.shape
    def flatten(M,D):
        return np.r_[M.ravel(), D.ravel(), (M.sum(1)-D).ravel()]
    columns=[]
    for w,click in product(range(k),range(2)):
        for response in product(range(2),repeat=n):
            M=np.zeros_like(m)
            M[np.arange(n),w,response]=1
            columns.append(flatten(M,M.sum(1)*click))
    res=linprog(-np.ones(len(columns)),A_ub=np.array(columns).T,
                b_ub=flatten(m,d),bounds=(0,None),method='highs')
    check(res.success,'local weight LP')
    return -res.fun


def fill(m,d,z):
    """T[i,b] is the part of m assigned to D=click."""
    lo=np.maximum(0,z-m[:,1])
    hi=np.minimum(z,m[:,0])
    check(np.min(hi-lo)>-EPS and lo.sum()-EPS<=d[0]<=hi.sum()+EPS,'flow feasibility')
    left=lo.copy()
    remain=d[0]-lo.sum()
    for j in range(len(z)):
        add=min(hi[j]-lo[j],remain)
        left[j]+=add
        remain-=add
    T=np.stack([left,z-left],axis=-1)
    return np.stack([m-T,T],axis=1)  # w,click,b


def simulator(m,d):
    p=d[0].sum()
    u=np.minimum(m,d[:,None,:]).sum(2)
    l=np.maximum(m+d[:,None,:]-m.sum(1)[:,None,:],0).sum(2)
    top=u.min(0)
    delta=p-top.sum()
    check(np.min(top-l.max(0))>=-EPS and abs(score(m,d)-delta)<EPS,'active events')
    # Spending exactly half the deficit in each off-diagonal position.
    z=top[None,:]+delta/2*(1-np.eye(3))
    paths=np.array([fill(a,b,c) for a,b,c in zip(m,d,z)])
    check(np.min(paths)>-EPS and np.max(abs(paths.sum(2)-m))<EPS and
          np.max(abs(paths[:,:,1,:].sum(1)-d))<EPS,'replay every pair')
    lam=paths.sum(3)
    distances=[float(abs(lam[j]-lam[k]).sum()/2) for j,k in combinations(range(3),2)]
    common=lam.min(0)
    check(max(abs(v-delta) for v in distances)<EPS,'distance')
    check(abs(1-common.sum()-1.5*delta)<EPS,'shared fraction')
    # Explicit common local histories from the subdistribution. Zero law
    # entries get an arbitrary conditional response, used with zero weight.
    response=np.divide(paths,lam[:,:,:,None],out=np.full_like(paths,.5),
                       where=lam[:,:,:,None]>EPS)
    sub=common[None,:,:,None]*response
    leftover=paths-sub
    check(leftover.min()>-EPS and np.max(np.ptp(leftover.sum((2,3)),axis=0))<EPS and
          np.max(np.ptp(leftover.sum((1,3)),axis=0))<EPS,'non-signalling remainder')
    return dict(upper=u.tolist(),lower=l.tolist(),delta=delta,TV=distances,
                common_weight=common.sum(),joint_y_i_click_b=paths.tolist(),
                shared_i_click=common.tolist())


def polygon(n):
    """Independent complex-amplitude cross-check of the n-setting lift."""
    tau=(1-math.cos(2*math.pi/n))/n
    t=1/(2*n)
    psi=np.diag([1,math.sqrt(t)])/math.sqrt(1+t)
    D=np.diag([0,tau])
    M=np.zeros((n,n,2))
    d=np.zeros((n,2))
    for y in range(n):
        z=np.exp(2j*math.pi*y/n)
        # E has upper-right entry conjugate(z)/n. u = -conjugate(z).
        b=np.array([-math.sqrt(t)*z,1])
        no=np.outer(b,b.conj())/(1+t)
        for j,F in enumerate((no,np.eye(2)-no)):
            def prob(A):
                return np.trace(A@psi@F.T@psi).real
            d[y,j]=prob(D)
            for i in range(n):
                v=np.array([1,np.exp(2j*math.pi*i/n)])
                M[y,i,j]=prob(np.outer(v,v.conj())/n)
    loss=tau*t/(1+t)*(1-n*t/(1+t))
    check(abs(d[0].sum()-sum(M[i,i,0]+d[i,1] for i in range(n))-loss)<EPS,
          'polygon probabilities')
    local=local_weight(M,d)
    deleted=local_weight(M[:-1],d[:-1])
    check(abs(deleted-1)<1e-10 and local<1-1e-6,'setting removal')
    return dict(settings=n,click_strength=tau,gap=loss,local=local,one_deleted=deleted)


def run():
    ctx.prec=160
    r=bounds()
    m,d=optical()
    f=simulator(m,d)
    check(abs(f['delta']-float(r['gap']))<EPS,'independent gap')
    w=local_weight(m,d)
    check(abs(w-f['common_weight'])<EPS,'LP vs explicit decomposition')
    # Remove settings, restore, then bin signs and lower visibility.
    pairs=[local_weight(m[list(p)],d[list(p)]) for p in combinations(range(3),2)]
    bins=[local_weight(np.stack([m[:,i,:],m.sum(1)-m[:,i,:]],axis=1),d) for i in range(3)]
    controls={str(v):[score(*optical(visibility=v)),local_weight(*optical(visibility=v))]
              for v in [0,.94,.95,1]}
    check(max(abs(x-1) for x in pairs+bins)<EPS and
          abs(controls['0.94'][1]-1)<EPS and controls['0.95'][1]<1 and
          abs(controls['1'][1]-w)<EPS, 'adverse test')
    print('score',score(m,d),'common',w,'TV',f['TV'],'controls',controls)
    result=dict(intervals=r,proof=proof_cells(),polygons=[polygon(n) for n in range(3,8)],W=m.tolist(),D=d.tolist(),simulator=f,LP_local_weight=w,
                LP_pairs=pairs,LP_binnings=bins,visibility_score_local=controls)
    Path('remote.json').write_text(json.dumps(result,default=str,indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    run()
