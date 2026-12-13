"""Branch-preserving finite records. Run with python -IBO writing.py."""
import itertools
import json
from pathlib import Path
from math import comb
import numpy as np
from flint import arb, ctx

ctx.prec = 240
EPS = 3e-12


def require(claim, where):
    if not claim:
        raise ArithmeticError(where)


def critical():
    # Redo the oscillator formula from Choice.md independently of the table file.
    q, h = arb(1)/16, arb(1)/5
    p, k = 2*q/3, (2/(3*arb.pi())).sqrt()
    outer = (h*h*(1-q)+q*(1+2*k*k))/4+p*h*h
    middle = q*(arb(1)/2-k*k)
    v = (outer+(middle-p)*(1+h*h)/2)/(h*k*(q*(1-q)).sqrt())
    require(arb('0.940954') < v < arb('0.940955'), 'optical boundary')
    return v


def moments(n, bias, vc):
    # Neighboring attainable squares of the empirical mean.
    D = arb(bias)
    s = (1+(n-1)*D*D)/n
    grid = [(arb(k)/n)**2 for k in range(n % 2, n+1, 2)]
    a, b = next((x,y) for x,y in zip(grid,grid[1:]) if x<s<y)
    r = (s-a)/(b-a)
    def radial(t,x):
        return (1+t*t*x).sqrt()
    def bias_at(t):
        return t*((1-r)*a/radial(t,a)+r*b/radial(t,b))
    lo, hi = arb(0), arb(128)
    require(bias_at(lo)<D<bias_at(hi),'range')
    for _ in range(130):
        t = (lo+hi)/2
        if bias_at(t)<D:
            lo=t
        elif bias_at(t)>D:
            hi=t
        else:
            raise ArithmeticError('undecided root')
    require(bias_at(lo)<D<bias_at(hi),'root bracket')
    l = lo.union(hi)
    ra, rb = radial(l,a), radial(l,b)
    d = l*l/(ra+rb)
    c = ra-d*a
    require(c>0 and d>0 and all((c+d*x)>radial(l,x) for x in grid
                                 if x<a or x>b),'dual grid')
    best = (1-r)/ra + r/rb
    iid = (1-D*D).sqrt()**n
    relaxed = (1-D*D/s).sqrt()
    require(best.overlaps(c+d*s-l*D) and iid<best<relaxed,'primal dual')
    if n in (3,4):
        require(iid<vc<best,'side')
    if n<=10:
        X=np.array(list(itertools.product([1,-1],repeat=n)),dtype=float)
        m=X.mean(1)
        P=np.zeros(len(m))
        for z,w in [(a,1-r),(b,r)]:
            take=np.abs(m*m-float(z))<EPS
            P[take]=float(w)*(1+float(l/radial(l,z))*m[take])/take.sum()
        gram=(X.T*P)@X
        require(P.min()>=0 and abs(P.sum()-1)<EPS and abs(P@X-float(D)).max()<EPS
                and np.max(abs(gram-(np.eye(n)*(1-float(D)**2)+float(D)**2)))<EPS
                and abs(np.sqrt(P*P[::-1]).sum()-float(best))<EPS,'shell table')
    return dict(n=n,D=bias,s=s,a=a,b=b,upper_weight=r,multiplier=l,dual_c=c,dual_d=d,
                independent=iid,best=best,continuous_relaxation=relaxed)


def parity(vc):
    # Same first n-1 conditional marginals, perturb only full parity.
    out=[]
    for n in (3,4,5,8,12,20):
        d0=(1-(2*vc.log()/n).exp()).sqrt()
        def scores(D):
            A=(1+D)*(1-D)**(n-1)/4
            def f(k):
                return ((1+D)**(n-k)*(1-D)**k+(-1)**(n+k)*A)/2**n
            def g(k):
                return (1+D)**(n-k)*(1-D)**k/2**n
            # Concavity gives a positive slope into the allowed interval.
            def slope(k):
                return arb((-1)**(n+k))/2**n*(g(n-k)/g(k)).sqrt()
            derivative=sum(comb(n,k)*slope(k) for k in range(n+1))
            expected=(D/(1-D*D).sqrt())**n
            require(derivative.overlaps(expected) and derivative>0,'slope')
            # An arbitrarily positive derivative need not justify a large step.
            for _ in range(240):
                P=[f(k) for k in range(n+1)]
                V=sum(comb(n,k)*(P[k]*P[n-k]).sqrt() for k in range(n+1))
                iid=(1-D*D).sqrt()**n
                if V>vc:
                    require(min(P)>0 and V>iid and V-iid<A*expected,'tangent')
                    require(all((P[k]+P[k+1]).overlaps(g(k)+g(k+1))
                                for k in range(n)),'each deletion')
                    return dict(n=n,D=D,step=A,slope=expected,independent=iid,best_example=V)
                A/=2
                if A<expected/10000:
                    return None
        # Positive changes scale very differently with n.
        ans=scores(d0+arb(10)**(-2*n-5))
        require(ans is not None and ans['independent']<vc,'proper marginal crossing')
        out.append(ans)
    return out


def signs(d,t):
    X=np.array(list(itertools.product([1,-1],repeat=3)))
    u=X.sum(1)
    P=(1+d*u+d*d*(u*u-3)/2+t*X.prod(1))/8
    require(P.min()>=0 and abs(P.sum()-1)<EPS,'triple law')
    return P


def instrument(P):
    # Memory sectors are ready, two undelivered bits, one undelivered bit.
    A=np.zeros((2,7,7))
    for bit in range(2):
        A[bit,1:5,0]=np.sqrt(P).reshape(2,4)[bit]
        for tail in range(2):
            A[bit,5+tail,1+2*bit+tail]=1
        A[bit,0,5+bit]=1
    require(np.max(abs(sum(K.T@K for K in A)-np.eye(7)))<EPS,'isometry')
    return A


def apply(A,B,M):
    return sum(K@M@L.T for K,L in zip(A,B))


def majority(A,sign,B):
    # Pull the effect of a wrong or tied majority back to the initial memory.
    effects={0:np.eye(7)}
    for _ in range(B):
        nxt={}
        for k,E in effects.items():
            for s,K in zip([1,-1],A):
                nxt[k+s]=nxt.get(k+s,0)+K.T@E@K
        effects=nxt
    require(np.max(abs(sum(effects.values())-np.eye(7)))<EPS,'complete block')
    effect=sum(E for k,E in effects.items() if k*sign<=0)
    return np.linalg.eigvalsh(effect)[-1]


def writer(d,t):
    P=signs(d,t)
    A=instrument(P)
    B=instrument(P[::-1])
    M=np.diag([1.]+[0.]*6)
    V=np.sqrt(P*P[::-1]).sum()
    state=M.copy()
    trace=[]
    for step in range(1,31):
        state=apply(A,B,state)
        trace.append(float(np.trace(state)))
        if step%3==0:
            require(np.max(abs(state-V**(step//3)*M))<EPS,'clock return')
    for K,branch in [(A,1),(B,-1)]:
        vec=[M[:,0]]
        for _ in range(3):
            vec=[L@v for v in vec for L in K]
        recovered=np.array(vec)[:,0]**2
        require(abs(recovered-(P if branch==1 else P[::-1])).max()<EPS,'output')
        # All 49 starting offsets and 49 positive gaps (d_memory squared).
        base=M.copy()
        def signed(T):
            return K[0]@T@K[0].T-K[1]@T@K[1].T
        for _ in range(49):
            first=signed(base)
            require(abs(np.trace(first)-branch*d)<EPS,'single')
            for _ in range(49):
                require(abs(np.trace(signed(first))-d*d)<EPS,'pair')
                first=apply(K,K,first)
            base=apply(K,K,base)
    return dict(D=d,triple=t,plus=P.tolist(),overlap=V,visibility=trace),A,B

def exact_block(m):
    # Triple sign sums for D=1/2, t=-1/4, plus branch.
    from fractions import Fraction as F
    triple={3:F(6,16),1:F(9,16),-1:F(0),-3:F(1,16)}
    bit={1:F(3,4),-1:F(1,4)}
    def convolve(a,b):
        r={}
        for i,x in a.items():
            for j,y in b.items():
                r[i+j]=r.get(i+j,0)+x*y
        return r
    phases=[]
    for pending in range(3):
        k,rem=divmod(m-pending,3)
        law={-pending:F(1)}
        for _ in range(k):
            law=convolve(law,triple)
        for _ in range(rem):
            law=convolve(law,bit)
        require(sum(law.values())==1,'exact law')
        phases.append(sum(v for x,v in law.items() if x<=0))
    return max(phases)


def fault():
    # Frozen flag shared between the two branch alternatives.
    d=arb(1)/4
    e=arb(1)/1000000
    healthy=d/(1-e)
    pair=(1-e)*healthy**2
    require(healthy<1 and 0<pair-d*d<arb('0.000000063'),'fault pair')
    v=e+(1-e)*(1-healthy**2).sqrt()**2000
    require(e<v<e+arb('1e-26'),'visibility floor')
    return dict(D=d,stuck=e,pair_excess=pair-d*d,at_2000=v)


def observers(e):
    from fractions import Fraction as F
    # Thirty-two blocks give an even exponent. All error bounds here are rational.
    per=(4*e)**16
    union=101*per
    require(100*per<F(211,10**14) and union<F(146,10**8)**2, 'observer bounds')
    # Small direct quantum check. One retained group of three signs and a
    # lost group of three signs. Compare the actual partial trace with
    # the mixture formed by projecting onto correct majority in both groups.
    P=signs(.5,-.25)
    plus=np.array([sum(x)>0 for x in itertools.product([1,-1],repeat=3)])
    q=1/16
    vec=[]
    good=[]
    for p,keep,weight in [(P,plus,1-q),(P[::-1],~plus,q)]:
        w=np.sqrt(np.outer(p,p))
        v=w*np.outer(keep,keep)
        vec.append(np.sqrt(weight)*w)
        good.append(np.sqrt(weight)*v/np.linalg.norm(v))
    psi,phi=np.vstack(vec),np.vstack(good)
    actual=psi@psi.T
    ideal=phi@phi.T
    dist=np.abs(np.linalg.eigvalsh(actual-ideal)).sum()/2
    require(abs(ideal[:8,8:]).max()<EPS and abs(actual[:8,8:]).max()>EPS
            and dist<=np.sqrt(1-np.vdot(psi,phi)**2)+EPS,'partial trace')
    return dict(records=101*21*32,per_group=per,retained_union=100*per,
                distance_squared_bound=union,small_trace_distance=float(dist))


def run():
    vc=critical()
    triples=[]
    for d,t in [(0.19942,0.19942**3),(0.19942,0.),(.1,.001),(.1,.35),(.5,-.25)]:
        trial,A,B=writer(d,t)
        triples.append(trial)
    require(triples[0]['overlap']<float(vc)<triples[1]['overlap'] and
            triples[3]['overlap']<float(vc)<triples[2]['overlap'],'triple crossings')
    errors={str(m):float(max(majority(A,1,m),majority(B,-1,m))) for m in [3,6,9,12,15,18,21]}
    exact={i:exact_block(int(i)) for i in errors}
    require(errors['21']<.25 and all(abs(float(exact[i])-errors[i])<EPS for i in errors),
            'uniform majority')
    shells=[moments(n,d,vc) for n,d in [(3,'0.19942'),(4,'0.175'),(10,'0.105'),
                                        (100,'0.125'),(1000,'0.125'),(10000,'0.125')]]
    cross=parity(vc)
    with Path('writing.json').open('w',encoding='utf8') as f:
        json.dump(dict(visibility_boundary=vc,triples=triples,majority_errors=errors,
                       sharp=shells,proper=cross,exact_errors=exact,hidden_flag=fault(),
                       observers=observers(exact['21'])),f,default=str,indent=2)
        f.write('\n')
    print('triple overlaps', [v['overlap'] for v in triples])
    print('block errors',errors)
    print('ceilings',[(s['n'],float(s['best'])) for s in shells])
    print('proper',[(s['n'],float(s['step'])) for s in cross])


if __name__=='__main__':
    run()
