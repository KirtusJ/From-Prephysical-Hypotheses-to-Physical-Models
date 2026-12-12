"""Piecewise source from the fork, finite rectangular Hamiltonian. Integer defect + Arb."""
from pathlib import Path
from math import isqrt
import json,numpy as np
import reference_bound as rb
from banks import counts,thin
from evolve import check
from flint import ctx,arb
U=1<<88
J=28
def ceilroot(q):
    n=isqrt(q)
    return n+(n*n<q)
def norm(v):
    return ceilroot(sum(x*x for x in v.flat))
def advance():
    i,k=np.indices((68,48))
    D=(i+2*k+2*((i+k)%2)).astype(object)*U
    check(int(D.max())<=163*U,'diagonal')
    a=np.zeros((68,48,2),dtype=object)
    a[0,0,0]=U
    total=0
    def hop(n,b,c,g):
        return np.array([isqrt((U*b*g)**2*t//(2*(8*c)**2)) for t in range(1,n)],dtype=object)
    for g in (8,7,5,3,1):
        X=hop(68,5,2,g)[:,None,None]
        Y=hop(48,16,5,g)[None,:,None]
        check(int(X.max()+Y.max())*2<=62*U,'hopping')
        for _ in range(400 if g==8 else 1):
            v=a
            z=a.copy()
            for j in range(1,J+1):
                # Full step h=1/128. Real and imaginary parts stored separately.
                w=D[:,:,None]*v[:,:,::-1]
                w[:,:,1]*=-1
                w[1:]+=X*v[:-1];w[:-1]-=X*v[1:]
                w[:,1:]+=Y*v[:,:-1];w[:,:-1]-=Y*v[:,1:]
                # At most 4 off-diagonal generator entries per row are
                # rounded down by <1/U. norm(v) <= 512 U from component cap.
                check(int(abs(v).max())<=6*U,'component cap')
                total+=41+16
                v=(w+64*j*U)//(128*j*U)
                z+=v
            total+=(2*norm(v)+J)//(J+1)
            a=z
    check(all(type(x) is int for x in a.flat),'integer path')
    return a,dict(cost=total,denominator=U)
def run():
    ctx.prec=160
    last,cert=advance()
    check(cert['cost']*10**17<U,'trajectory budget')
    saved=rb.audit,rb.U
    try:
        rb.audit=lambda:(last,cert)
        rb.U=U
        X,Y,_,cost,m=rb.source()
    finally:rb.audit,rb.U=saved
    v=counts(7,thin(m))
    B=sum((-1 if i in (1,5) else 1)*u for i,u in enumerate(v))
    result,_=rb.test(32,arb(0),X,Y,B,cost)
    lo=arb(result['lower']);hi=arb(result['upper'])
    check(lo>arb("2.02251153") and hi<arb("2.02251155"),'enclosure')
    def crit(s):return (6+(36+38*(s-2)).sqrt())/(s-2)
    print(cert,result,crit(lo),crit(hi))
    Path('latch_score.json').write_text(json.dumps(dict(integer=cert,score=result,
       ratio_lower=str(crit(hi)),ratio_upper=str(crit(lo))),indent=2)+'\n')
if __name__=='__main__':run()
