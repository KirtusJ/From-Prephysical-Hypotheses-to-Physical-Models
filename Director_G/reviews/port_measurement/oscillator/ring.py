"""Outward-rounded certificate. python-flint 0.9.0, Arb balls."""
from flint import arb,acb,ctx
import json
ctx.prec=100
def model(K):
    m=K//2
    z=[(acb(0,2*arb.pi()*r/K)).exp() for r in range(1,m+1,2)]
    # Both conjugates combined, except the real frequency at K/2.
    F=[(4 if 2*r==K else 8)/(K*(1/u-1)*(-1)) for r,u in zip(range(1,m+1,2),z)]
    def values(x,difference):
        a=[f*difference((u-1)*x) for u,f in zip(z,F)]
        for _ in range(m):
            yield sum(v.real for v in a)
            a=[v*u for v,u in zip(a,z)]
    if not all(abs(v-1)<arb('1e-20') for v in values(0,lambda t:t.exp())):
        raise ArithmeticError('orientation')
    return values
def exclude(K):
    values=model(K)
    # Tail x >= K^2/2, using 1-cos(2pi/K) >= 8/K^2
    if not (2*K*arb(-8).exp()<1):raise ArithmeticError('tail')
    def cover(center,rad,depth=0):
        if depth>32:raise ArithmeticError((K,center,rad))
        x=arb(center,rad)
        if all(v<arb('1.58146') for v in values(x,lambda t:(3*t).exp()-(2*t).exp())):
            return 1,depth
        a,b=cover(center-rad/2,rad/2,depth+1)
        c,d=cover(center+rad/2,rad/2,depth+1)
        return a+c,max(b,d)
    return cover(K*K/4,K*K/4)
if __name__=='__main__':
    rows={k:exclude(k) for k in range(2,48,2)}
    print('interval counts and maximum depths',rows,flush=True)
    x=arb('18.912')
    v=model(48)
    c2,c3=[next(v(x,lambda t:(n*t).exp())) for n in [2,3]]
    ideal=[(n*arb.pi()*arb(2).sqrt()).cos() for n in [2,3]]
    if not (c2<arb('-.85822') and c3>arb('.72326') and c2<ideal[0] and c3>ideal[1] and ideal[1]-ideal[0]>arb('1.58146')):
        raise ArithmeticError('witness')
    print(c2,c3)
    open('ring.json','w').write(json.dumps(dict(leaves_depth=rows,K48=[str(c2),str(c3)],ideal=[str(a) for a in ideal]),indent=2)+'\n')
