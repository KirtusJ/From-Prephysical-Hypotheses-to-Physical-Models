"""Adverse controls for the half-loss proof. No oscillator rerender."""
from pathlib import Path
from fractions import Fraction as Q
from flint import arb,ctx
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr,ndtri
import json,math
ctx.prec=160
def check(cond,what):
    if not cond:raise RuntimeError(what)

def analytic():
    # Spin marginal diag((1+z)/2,(1-z)/2), vacuum variance 1/2, input mean momentum d.
    d=arb(4)
    z=arb('0.082212')
    p=(1+z)/2
    s=(-d*d).exp()
    a=(d/arb(2).sqrt()).erf()
    b=z*(-d*d/2).exp()
    check(a>b and 2*a>arb('1.9998') and 2*a<2,'separable')
    # T uses an even/odd pair of normalized displaced cats. For V alone
    # an alternative setting-dependent unitary maps this pair to |0>,|1>.
    catA=((1-z*z)/(1-s*s)).sqrt()*a
    commonB=p*2*(-d*d/2).exp()/(1+s)
    permitted=2*(catA**2+commonB**2).sqrt()
    switched=2*(catA**2+p**2).sqrt()
    check(permitted<arb('1.994') and switched>arb('2.26'),'setting control')
    # Nonzero vacuum bias with a common preparation and no setting switch.
    # h=(1-m)sign+m, X response shrinks, Z receives m*z.
    m=arb('.001')
    tx=(1-m)*catA
    tz=m*z
    biased=(tx**2+(tz+commonB)**2).sqrt()+(tx**2+(tz-commonB)**2).sqrt()
    check(biased<arb('1.9962') and tz<arb('.0099'),'biased')
    return dict(z=str(z),biased=dict(m=str(m),c=str(tz),score=str(biased)),
        mixture=dict(A=str(a),B=str(b),c=str(a),score=str(2*a)),
        cats=dict(overlap=str(s),A=str(catA),shared_B=str(commonB),switched_B=str(p),
        common=str(permitted),switched=str(switched)))

def polygon():
    cap=Q('0.99685')
    check(cap**2>1-Q('.08')**2+Q('.01')**2,'spin ceiling')
    pieces=[(Q(0),Q('.55')),(Q(-1),Q('1.314')),(Q(-4),Q('4.003'))]
    xs={Q(0),cap}
    for m,h in pieces:
        for n,k in pieces:
            if m!=n and 0<(u:=(k-h)/(m-n))<cap:xs.add(u)
    pairs=[(x,min(m*x+h for m,h in pieces)) for x in sorted(xs)]
    bound=max(4*(x*x+y*y) for x,y in pairs)
    check(bound<Q('1.994')**2,'score bound')
    return dict(squared=str(bound),max_float=math.sqrt(float(bound)),
        candidates=[[str(x),str(y)] for x,y in pairs])

def integration():
    # In standard-normal units X is vacuum and Y=(X+G)/sqrt(2).
    # E[h(Y)|X] for sign, even median, and deliberately unbalanced answers.
    q=math.sqrt(2)*ndtri(.75)
    phi=lambda x:math.exp(-x*x/2)/math.sqrt(2*math.pi)
    def mean(f,points=(0,)):
        return quad(lambda x:f(x)*phi(x),-12,12,points=points,epsabs=2e-13,epsrel=2e-13,limit=250)[0]
    rows={}
    for name,h in [('sign',lambda x:2*ndtr(x)-1),
                   ('even',lambda x:2*(ndtr(x-q)+ndtr(-x-q))-1),
                   ('constant',lambda x:1.)]:
        m=mean(h)
        def error(c):
            cuts=[0.]
            for a,b in [(-12,0),(0,12)]:
                if (h(a)-c)*(h(b)-c)<0:cuts.append(brentq(lambda x:h(x)-c,a,b))
            return mean(lambda x:max(h(x)-c,0),cuts)-(1-c)**2/4
        stop=max(error(k/20) for k in range(-20,21))
        r=[mean(lambda x:1/(k/math.tanh(k)-eps*h(x))) for k in (1,4) for eps in (k,-k)]
        if name=='constant':check(stop>.9 and max(r)>100,'failure')
        else:
            check(abs(m)<1e-12 and stop<1e-12 and max(r)<1+1e-12,'quadrature')
            if name=='sign':check(min(r)>1-1e-12,'sharp')
        rows[name]=dict(mean=m,grid_stop_excess=stop,resolvents=r)
    return rows
if __name__=='__main__':
    out=dict(analytic=analytic(),polygon=polygon(),floating_checks=integration())
    Path('odd_controls.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))
