"""Half-loss envelope. Replay the existing trajectory certificate without a new simulation."""
from midpoint import midpoint,arb,ctx,Path,check,json
from fractions import Fraction as Q
from math import sqrt
from scipy.integrate import quad
import math

def run():
    ctx.prec=120
    c,e,tail=midpoint()
    z=sum((-1)**(i+j)*abs(c[i,j])**2 for i in range(c.nrows()) for j in range(c.ncols()))
    check(z-e>arb('0.0822') and z+e<arb('0.083'),'spin interval')
    record=dict(midpoint=str(z),expense=str(e),tail=str(tail),supports={},adverse={})
    import numpy as np
    end=np.load('endpoint.npy',allow_pickle=False).astype(object)
    signs=(-1)**np.indices(end.shape[:2]).sum(axis=0)
    zend=arb(int(((end*end).sum(2)*signs).sum()))/2**68
    check(zend-e>arb('0.0822') and zend+e<arb('0.085'),'release spin interval')
    record['release']=str(zend)
    # Sharp states on the uniform coordinate. Evaluate in log distance
    # to the pole as a cross-check on the exact scalar integrals.
    for k,L in [(1,'1.314'),(4,'4.003')]:
        t=arb(k)
        root=t/t.tanh()
        def J(x):return ((x+t)/(x-t)).log()/(2*t)
        check(J(arb(L))<1 and J(arb(L)-arb('.001'))>1,'threshold')
        lamb=k/math.tanh(k)
        d=math.sqrt(lamb*lamb-k*k)
        def moment(r):
            # y=log(lambda-ku), f=d/(lambda-ku)
            def integrand(y):
                w=math.exp(y)
                return (d/w)**r*w/(2*k)
            return quad(integrand,math.log(lamb-k),math.log(lamb+k),epsabs=1e-13)[0]
        n=moment(2)
        b=moment(1)**2
        a=quad(lambda u:u*(d/(lamb-k*u))**2/2,-1,1,epsabs=1e-12,epsrel=1e-12)[0]
        check(abs(n-1)<1e-11 and abs(k*a+b-lamb)<1e-10,'sharp')
        record['supports'][str(k)]=dict(exact=str(root),test=L,J=str(J(arb(L))),a=a,b=b,
             gap=k*a+b-lamb,infeasible_minus_001=str(J(arb(L)-arb('.001'))))
    # Independent rational vertex enumeration under the relaxed hypotheses.
    top=Q('0.99662')
    check(top**2+Q('0.0822')**2>1,'horizontal cut')
    lines=[(Q(0),Q('.543')),(Q(-1),Q('1.314')),(Q(-4),Q('4.003'))]
    points={Q(0),top}
    for m,h in lines:
        for n,j in lines:
            if m!=n and 0<(x:=(j-h)/(m-n))<top:points.add(x)
    R=[(a,min(m*a+h for m,h in lines)) for a in sorted(points)]
    worst=max(a*a+b*b for a,b in R)
    check(4*worst<Q('1.99352')**2,'CHSH')
    record['vertices']=[[str(a),str(b),2*sqrt(a*a+b*b)] for a,b in R if b>=0]
    record['squared_score_bound']=str(4*worst)
    record['adverse']={'plus_spin_vacuum':[0,1,2],
       'note':'At z=1 the parity response alone saturates. A strict bound needs a state premise.'}
    print(record)
    Path('half.json').write_text(json.dumps(record,indent=2)+'\n')
if __name__=='__main__':run()
