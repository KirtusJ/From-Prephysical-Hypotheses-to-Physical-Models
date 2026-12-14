"""Fixed sample plans. Directed balls bound tails without a large factorial."""
from flint import arb,ctx
ctx.prec=192
def need(b,m):
    if not b:raise ArithmeticError(m)
def pmf(n,k,p):
    return (arb(n+1).lgamma()-arb(k+1).lgamma()-arb(n-k+1).lgamma()
            +k*p.log()+(n-k)*(1-p).log()).exp()
def right(n,k,p,steps):
    ratio=lambda j:(n-j)*p/((j+1)*(1-p))
    r=ratio(k)
    need(0<r and r<1 and k+steps<=n,'range')
    m=pmf(n,k,p)
    # Lower bound from a finite geometric minorant using the smallest ratio.
    s=ratio(k+steps-1)
    return m*(1-s**(steps+1))/(1-s),m/(1-r)
def errors(n,k,p0,p1):
    return right(n,k,p0,500),right(n,n-k+1,1-p1,500)
def tail(n,k,p):
    lo,hi=right(n,k,p,500)
    t=pmf(n,k,p)
    s=t
    odds=p/(1-p)
    for j in range(k,n):
        z=(n-j)*odds/(j+1)
        if t*z/(1-z)<arb('1e-18'):
            need(lo<s and s+arb('1e-18')<hi,'coarse bounds')
            return s+arb('0 +/- 1e-18')
        t*=z
        s+=t
    raise ArithmeticError('unexpected endpoint')
def tails(n,k,p,q):
    return tail(n,k,p),tail(n,n-k+1,1-q)
def check():
    for n,k,q,expected in [(800000,666640,'0.83513',('4.2920e-6','5.2543e-6')),
                         (9000000,7487900,'0.83254',('5.2940e-6','4.7875e-6'))]:
        a,b=tails(n,k,arb(439)/528,arb(q))
        need(a<arb('1e-5') and b<arb('1e-5'),'new error')
        need(all(abs(t-arb(e))<arb('5e-11') for t,e in zip([a,b],expected)),'new rounding')
        print('PLAN',n,k,'null',a.str(12),'miss',b.str(12))
    for n,k,q,lower in [(925000,772356,'0.836615','2.124e-5'),
                        (20000000,16673538,'0.83402','3.733e-5')]:
        p=arb(5)/6
        q=arb(q)
        lr=lambda j:j*(q/p).log()+(n-j)*((1-q)/(1-p)).log()
        need(p<q and lr(k-1)<0 and lr(k)>0,'likelihood threshold')
        a,b=tails(n,k,p,q)
        need(a+b>arb(lower),'old optimum')
        print('ORIGINAL',n,k,'null',a.str(12),'miss',b.str(12),'sum',(a+b).str(12))
    for m,f,z in [('.6702657','8e-6','.67026'),('.66508059','8e-7','.66508')]:
        need(arb(m)*(1-arb(f))>arb(z),'independent erasure margin')
    print('PASS conditional binomial comparison')
if __name__=='__main__':check()
