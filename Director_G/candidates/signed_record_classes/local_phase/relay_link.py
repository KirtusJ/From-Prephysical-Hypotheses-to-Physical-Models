"""First majority win on the unadjusted contact family. Rational intervals."""
from fractions import Fraction as Q

def cell(c):
    x=Q(81,100)*c*c
    return 2*x/(1+x*x)

def probabilities(t):
    p=(1+t)/2
    return p,p*p*(3-2*p),p*p+2*p*(1-p)**2

def values(t,k):
    def sc(x):
        return x**k+(1-x)**k
    p,a,b=probabilities(t)
    return sc(p),(sc(a)+3*sc(b))/4

def first(lo,hi):
    # A and B are monotone in p >= 1/2. B' = 6p^2-6p+2 > 0.
    for k in range(2,130):
        dl,ml=values(lo,k)
        du,mu=values(hi,k)
        if ml>du:
            return k
        if mu>=dl:
            raise ArithmeticError(('interval too wide',k))
    raise ArithmeticError('no crossing')

if __name__=='__main__':
    scale=10**16
    lo=hi=Q(9,10)
    for n in range(11):
        print(n,'%.10f'%lo,first(lo,hi))
        lo=Q(int(cell(lo)*scale),scale)
        hi=Q(int(cell(hi)*scale)+1,scale)
    # Trap the whole remaining orbit. Monotonicity of cell covers both edges.
    L,H=Q(9567,10000),Q(9571,10000)
    if not (L<=lo<=hi<=H and cell(L)>=L and cell(H)<=H):
        raise ArithmeticError('tail')
    results={first(L+(H-L)*i/32,L+(H-L)*(i+1)/32) for i in range(32)}
    if results!={55}:
        raise ArithmeticError(results)
    print('all n >= 11, first strict majority win',min(results))
