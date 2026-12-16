"""Origin escape threshold for two unit-separated-from-centre extremal holes.
Rational recurrence in Q(sqrt(15)), evaluated using Arb enclosures."""
from flint import ctx,arb
from fractions import Fraction
ctx.prec=320
def need(test,reason):
    if not test: raise ValueError(reason)
def coefficients(N,q=arb(51)/100):
    v=arb(15).sqrt()
    a=4-v
    need(q<1 and q>0 and a>0 and 1/q+a/10<2,'majorant')
    c=[a]
    for j in range(1,N+1):
        b=(j*c[-1]+sum(c[i]*c[j-i] for i in range(1,j))/10)/(2*j+v/5)
        need(0<b<a*q**j,'coefficient')
        c.append(b)
    return c,a*q**(N+1)/(1-q)
def interval(N):
    c,bound=coefficients(N)
    t=sum(c)
    return t,t+bound
def number(v,digits):
    # Round down, then explicitly prove that the printed bounds contain v.
    unit=10**digits
    return int((v*unit).floor().unique_fmpz())
def test():
    for N,p in [(30,8),(86,22),(210,57)]:
        lo,hi=interval(N)
        m=number(lo,p)
        need(arb(m)/10**p<lo and hi<arb(m+1)/10**p,'printed interval')
        print('N',N,' t = 0.'+str(m),' to 0.'+str(m+1))
    need(arb(20791)/100000<lo and hi<arb(20793)/100000,'preliminary estimate')
    need(hi<arb('0.210') and lo>arb('0.20'),'adverse order')
    print('tau',(-10*lo).str(52))
    print('asymptotic areas', (8*arb.pi()*(5-2*arb(5).sqrt())**2).str(20),(4*arb.pi()*(5-arb(15).sqrt())**2).str(20))
if __name__=='__main__':test()
