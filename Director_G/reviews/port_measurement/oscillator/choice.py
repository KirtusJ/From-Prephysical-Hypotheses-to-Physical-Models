"""Conditional record cost and two-qubit selector replay.
Run beside remote.json from the earlier split-oscillator calculation.
"""
from pathlib import Path
import json
import numpy as np
from flint import arb, ctx

N = range(3)
EPS = 3e-13


def check(ok, what):
    if not ok:
        raise RuntimeError(what)


def certified():
    # Do not infer strict inequalities from the rounded input probability file.
    ctx.prec = 240
    h,q,t = arb(1)/5,arb(1)/16,arb(2)/3
    p,k = t*q,(t/arb.pi()).sqrt()
    b = q*(arb(1)/2-k*k)
    a = (q*(1+2*k*k)+h*h*(1-q)-4*h*k*(q*(1-q)).sqrt())/(4*(1+h*h)) + p*h*h/(1+h*h)
    u = [a,b,a]
    m = [arb(1)/4+q*k*k/2,(1-q)/2+b,arb(1)/4+q*k*k/2]
    delta = p-2*a-b
    check(delta > 0 and all(v > p for v in m), 'margin')
    # For any row with fixed active diagonal and off-diagonal increments
    # between zero and delta, put all click/yes mass at the diagonal.
    for j in N:
        f=(j-1)*h
        yes=p*f*f/(1+f*f)
        for i in N:
            x,y=(arb(1)/4,(1+2*k*k)/4) if i!=1 else (arb(1)/2,arb(1)/2-k*k)
            cross=(i-1)*k*f*(q*(1-q)).sqrt()
            no_w=(x*f*f*(1-q)+q*y-cross)/(1+f*f)
            if i==j:
                check((no_w+yes).overlaps(u[i]) and m[i]-no_w>yes and p-yes>no_w, 'cap')
            else:
                check(no_w>u[i]+delta, 'off-diagonal room')

    def rows(x):
        return [[a,b+x,a+delta-x], [a+delta/2,b,a+delta/2], [a+delta-x,b+x,a]]

    def evaluate(x, audit):
        z=rows(x)
        g=[[arb(0) for i in N] for j in N]
        cost=arb(0)
        for i in N:
            for sign in ([1] if audit else [1,-1]):
                v=[row[i] if sign==1 else m[i]-row[i] for row in z]
                avg=sum(v)/3
                if audit:
                    r=sum(c.sqrt() for c in v)/3
                    cost+=avg-r*r
                    for j in N:
                        g[j][i]+=1-r/v[j].sqrt()
                else:
                    for j in N:
                        w=(v[j]/avg).log()
                        cost+=v[j]*w/(3*arb(2).log())
                        g[j][i]+=sign*w
        return cost,g

    def solve(audit):
        def derivative(x):
            _,g=evaluate(x,audit)
            return g[0][1]-g[0][2]
        lo,hi=arb(0),3*delta/4
        check(derivative(lo)<0<derivative(hi), 'root signs')
        for _ in range(120):
            mid=(lo+hi)/2
            f=derivative(mid)
            if f<0:
                lo=mid
            elif f>0:
                hi=mid
            else:
                raise ArithmeticError('ambiguous bisection')
        check(derivative(lo)<0<derivative(hi), 'final bracket')
        x=lo.union(hi)
        value,g=evaluate(x,audit)
        for j in N:
            k1,k2=[i for i in N if i!=j]
            check(g[j][j]<0<g[j][k1] and g[j][k1].overlaps(g[j][k2]), 'row certificate')
        # Root existence by continuity, not by interval overlap.
        return x,value,g

    xi,info,gi=solve(False)
    xa,cost,ga=solve(True)
    alpha=delta/p
    xf=3*b*delta/(2*(p-delta))
    check(0<xf<delta and 0<alpha<1, 'floor table')
    # Three cyclic permutations of a shift law (1/2,1/4,1/4).
    check(max(u)/(p-delta)<arb(1)/2, 'transport')
    lower=(65*delta-2*p)/4158
    check(cost>lower>0 and info>arb('.00006057') and info<arb('.00006058'), 'costs')
    # Uniform dephasing of the source suppresses only the W/no cross terms.
    vc=1-delta*(1+h*h)/(2*h*k*(q*(1-q)).sqrt())
    check(0<vc<1,'dephasing')
    endpoint=[(p-b)/2,b,(p-b)/2]
    for j in N:
        f=(j-1)*h
        yes=p*f*f/(1+f*f)
        for i in N:
            x,y=(arb(1)/4,(1+2*k*k)/4) if i!=1 else (arb(1)/2,arb(1)/2-k*k)
            no_w=(x*f*f*(1-q)+q*y-vc*(i-1)*k*f*(q*(1-q)).sqrt())/(1+f*f)
            if i==j:
                check((no_w+yes).overlaps(endpoint[i]) and m[i]-no_w>yes,'critical diagonal')
            else:
                check(no_w>endpoint[i],'critical off-diagonal')
    # Integer event score. Positive diagonal precision is rounded outward.
    from fractions import Fraction
    S=10**9
    K=[12801480,21144440,12801480]
    L=[48607930,47769938,48607930]
    def dual(i,loss):
        return sum(Fraction(S,S-K[j]+(loss if i==j else 0)) for j in N)
    for i in N:
        check(dual(i,L[i])<=3<dual(i,L[i]-1),'coefficient boundary')
    raw=(sum(K)*p-sum(l*x for l,x in zip(L,u)))/(3*S)
    check(0<cost-raw<arb('2e-11') and raw>lower,'event gap')
    # Design calculation for the ideal, independent alternative. At audit
    # probability 1/4 the science multiplier is 0.33, the audit one 0.99.
    growth,second=arb(0),arb(0)
    for j in N:
        yes=p*((j-1)*h)**2/(1+((j-1)*h)**2)
        for mass,z in [(u[j]-yes,-L[j]),(yes,K[j]-L[j]),(p-yes,K[j])]:
            logf=(1+arb(33)*z/(100*S)).log()
            growth+=mass*logf/8
            second+=mass*logf**2/8
    variance=second-growth**2
    trials=20000000
    margin=trials*growth-arb(1000).log()
    check(growth>0 and variance>0 and margin>0,'log wealth')
    power=margin**2/(trials*variance+margin**2)
    return dict(visibility=vc,design=dict(trials=trials,growth=growth,variance=variance,
                            cantelli=power,mean_log_target=arb(1000).log()/growth),
                score=dict(scale=S,click=K,penalty=L,lower=raw,gap=cost-raw),
                p=p,delta=delta,active=u,masses=m,information_root=xi,bits=info,
                information_gradient=gi,audit_root=xa,min_joint_failure=cost,
                audit_gradient=ga,minimum_alpha=alpha,floor_root=xf,
                floor_bits=evaluate(xf,False)[0],linear_failure_floor=lower,
                conditional_failure=cost/p,ideal_raw_score=65*delta-2*p)


def calibration(cert):
    # Independent matrix control for the scalar event test.
    sc=cert["score"]
    A,L=[np.asarray(sc[x])/sc["scale"] for x in ("click","penalty")]
    M=np.array([np.diag(x) for x in [[1.,0,0,1],[0.,1,0,0],[0.,0,1,0]]])
    r=np.array([1.,1.,1.,0])/np.sqrt(3)
    F=np.eye(4)-np.outer(r,r)
    def eigen(W,G):
        B=np.einsum("i,ijk->jk",A,W)
        return np.array([np.linalg.eigvalsh(G-B+L[i]*W[i])[0] for i in N])
    base=eigen(M,F)
    check(base.min()>0,'ideal audit slack')
    out={}
    for angle in (.001,.01,.1,.5):
        U=np.eye(4)
        c,s=np.cos(angle),np.sin(angle)
        U[:2,:2]=[[c,-s],[s,c]]
        G=U@F@U.T
        common=eigen(U@M@U.T,G)
        mismatch=eigen(M,G)
        check(abs(common-base).max()<EPS and mismatch.min()<0,'joint control')
        out[str(angle)]=dict(common_min=common.min(),audit_only_gamma=-mismatch.min(),
                             distance=np.linalg.norm(G-F,2))
    return dict(ideal=base.tolist(),rotation=out)


def reconstruct(m,click,z):
    # All axes indexed from 0. The diagonal is the matching W and Y label.
    no=np.diag(click[:,1])
    joint=np.stack([z-no,no],axis=2)
    law=np.stack([m-joint,joint],axis=2)
    check(law.min()>-EPS and np.max(abs(law.sum(2)-m))<EPS and
          np.max(abs(law[:,:,1].sum(1)-click))<EPS, 'all outcomes')
    return law


def table(m,click,a,b,d,x):
    z=np.array([[a,b+x,a+d-x],[a+d/2,b,a+d/2],[a+d-x,b+x,a]])
    return reconstruct(m,click,z)


def selector(law):
    # Unitary target preparation. First rotate the high bit, then
    # apply a Hadamard to the low bit controlled on high bit zero.
    a,b=np.sqrt([2/3,1/3])
    R=np.array([[a,-b],[b,a]])
    F=np.eye(4)
    F[:2,:2]=np.array([[1,1],[1,-1]])/np.sqrt(2.)
    U=F@np.kron(R,np.eye(2))
    check(np.max(abs(U.T@U-np.eye(4)))<EPS,'unitarity')
    mu=law.sum(3)
    prior=mu.mean(0)
    setting=mu/(3*prior)
    amp=np.zeros((3,2,4))
    amp[:,:,:3]=np.sqrt(setting.transpose(1,2,0))
    fail=np.sum(((amp@U)[:,:,1:])**2,axis=2)
    joint=(prior*fail)[:,1].sum()
    # Reapply the forward generative model to check each response path.
    meas=(amp[:,:,:3]**2).transpose(2,0,1)
    bob=law/mu[:,:,:,None]
    rebuilt=3*prior[None,:,:,None]*meas[:,:,:,None]*bob
    check(abs(rebuilt-law).max()<EPS and abs((prior*meas).sum((1,2))-1/3).max()<EPS,
          'same frequencies')
    bits=(mu*np.log2(3*setting)).sum()/3
    return dict(information_bits=bits,setting_suppression=1-3*setting.min(),
                guess=mu.max(0).sum()/3,joint_failure=joint,
                overall_failure=(prior*fail).sum(),prior=prior.tolist(),
                amplitudes=amp.tolist(),bob_given_y_w_d=bob.tolist())


def dephasing(m,click,vc):
    zero=m.copy()
    zero[[0,2]]=(m[0]+m[2])/2
    at=zero+vc*(m-zero)
    v=at[range(3),range(3),0]+click[:,1]
    law=reconstruct(at,click,np.tile(v,(3,1)))
    # At zero, sample the number branch, then the two independent
    # laboratory readouts given that branch.
    k2=2/(3*np.pi)
    classical=np.zeros_like(law)
    for prob,W,D,spin in [(15/16,[.25,.5,.25],[1.,0.],[0.,1.]),
                          (1/16,[.25+k2/2,.5-k2,.25+k2/2],[1/3,2/3],[1.,0.])]:
        for j in N:
            z=((j-1)/5)**2
            B=(np.array(spin)+z*np.array(spin[::-1]))/(1+z)
            classical[j]+=prob*np.einsum("i,d,b->idb",W,D,B)
    for t in (0.,.25,.5,.75,1.):
        L=t*law+(1-t)*classical
        check(abs(L.sum(2)-(zero+t*vc*(m-zero))).max()<EPS and
              abs(L.sum(1)[:,1]-click).max()<EPS and
              abs(L.sum(3)-L[0].sum(2)).max()<EPS,'local interpolation')
    # Independent full local polytope, without the cap or routing argument.
    from itertools import product
    from scipy.optimize import linprog
    A=[]
    for w,d,*b in product(range(3),*[range(2)]*4):
        x,y=np.zeros_like(m),np.zeros_like(click)
        for j in N:
            x[j,w,b[j]]=1
            y[j,b[j]]=d
        A.append(np.r_[x.ravel(),y.ravel()])
    A.append(np.r_[(zero-m).ravel(),np.zeros(click.size)])
    fit=linprog(np.r_[np.zeros(48),-1],A_eq=np.array(A).T,
                b_eq=np.r_[zero.ravel(),click.ravel()],bounds=(0,1),method="highs")
    check(fit.success and abs(fit.fun+vc)<EPS and
          abs(fit.eqlin.residual).max()<EPS,"local polytope")
    return dict(critical=law.tolist(),zero=classical.tolist(),lp_visibility=-fit.fun)


def intervention(m,click,u,d,alpha):
    # U is known early. The rows below are conditional on U and the
    # recorded shift. The null can preassign two possible spin answers.
    blocked=[]
    allowed=[]
    p=click[0].sum()
    for early in N:
        order=[(early+i)%3 for i in N]
        # Off-diagonal slack can all go to the omitted index.
        z=u.copy()
        z[order[2]]+=d
        from scipy.optimize import linprog
        pair=[]
        for y in order[:2]:
            # Find T[i,b]=P(W=i,click,b|y) with row totals z.
            L=np.vstack([np.kron(np.eye(3),np.ones((1,2))),np.tile(np.eye(2),(1,3))])
            sol=linprog(np.zeros(6),A_eq=L,b_eq=np.r_[z,click[y]],
                        bounds=[(0,x) for x in m[y].ravel()],method='highs')
            check(sol.success and abs(L@sol.x-np.r_[z,click[y]]).max()<EPS,'two shifts')
            T=sol.x.reshape((3,2))
            pair.append(np.stack([m[y]-T,T],axis=1))
        check(abs(pair[0].sum(2)-pair[1].sum(2)).max()<EPS,'common record')
        blocked.append(dict(early=early,possible=order[:2],pair_laws=np.array(pair).tolist()))

        r=np.full(3,.25)
        r[early]=.5
        # Zero-diagonal transport from r to the normalized caps.
        v=u/(p-d)
        lo=max(0.,v[1]-r[2],r[0]-v[2])
        hi=min(r[0],v[1],v[0]+v[1]-r[2])
        check(lo<hi,'transport range')
        x=(lo+hi)/2
        T=np.array([[0,x,r[0]-x],[v[0]-r[2]+v[1]-x,0,r[1]-v[0]+r[2]-v[1]+x],
                    [r[2]-v[1]+x,v[1]-x,0]])
        check(T.min()>=0 and abs(T.sum(1)-r).max()<EPS and abs(T.sum(0)-v).max()<EPS,
              'transport margins')
        z=u+d*T/r[:,None]
        law=reconstruct(m,click,z)
        mu=law.sum(3)
        prior=(r[:,None,None]*mu).sum(0)
        q=r[:,None,None]*mu/prior
        residual=(q-(1-alpha)*r[:,None,None])/alpha
        check(residual.min()>-EPS and abs(residual.sum(0)-1).max()<EPS and
              abs(1-(q/r[:,None,None]).min()-alpha)<EPS,'sharp setting floor')
        allowed.append(dict(early=early,r=r.tolist(),transport=T.tolist(),
                            prior=prior.tolist(),residual=residual.tolist(),law=law.tolist()))
    return dict(two_shifts=blocked,three_shifts_at_floor=allowed)


def run():
    base=json.loads(Path(__file__).with_name('remote.json').read_text())
    m,click=np.array(base['W']),np.array(base['D'])
    cert=certified()
    u=np.array(list(map(float,cert['active'])))
    a,b,_=u
    d=float(cert['delta'])
    alpha=float(cert['minimum_alpha'])
    cases={name:selector(table(m,click,a,b,d,float(cert[name+'_root'])))
           for name in ['information','floor','audit']}
    cases['TV']=selector(table(m,click,a,b,d,d/2))
    check(abs(cases['information']['information_bits']-float(cert['bits']))<EPS and
          abs(cases['audit']['joint_failure']-float(cert['min_joint_failure']))<EPS and
          abs(cases['floor']['setting_suppression']-alpha)<EPS, 'independent replay')
    iv=intervention(m,click,u,d,alpha)
    print({k:float(cert[k]) for k in ['bits','minimum_alpha','min_joint_failure','linear_failure_floor']})
    print({k:[v['information_bits'],v['joint_failure'],v['setting_suppression']] for k,v in cases.items()})
    Path('choice.json').write_text(json.dumps(dict(certificates=cert,cases=cases,shifts=iv,dephased=dephasing(m,click,float(cert['visibility'])),
                                            calibration=calibration(cert)),
                                            indent=2,default=str)+'\n',encoding='utf8')


if __name__=='__main__':
    run()
