"""Independent checks for the companion timing audit. Standard library only."""
from math import pi, sqrt, hypot, cos, sin, gcd
from itertools import product


def need(c):
    if not c:
        raise ValueError('failed check')


def horizon(L):
    m=10*L
    k=m*(2*L-1)
    j=k+L
    need((4*k+1)*(2*m+1)-2*m*(4*j-1)==1)
    r=(8*m+2)/(4*(k+j))
    delta=pi/(4*(k+j))
    t=(4*j-1)*pi/4
    return t*hypot(1,r)*sin(delta/2)


def mean(k):
    D=4*k-1
    c=cos(pi/D)
    error_root=sin(pi/(2*D))/sqrt(1+c)
    t=pi*(1+D*c)/(4*(1+c))
    fractions=[]
    for bias in (-1/D,1/D):
        x,y=pi*(1+bias)/D,pi*bias
        d=(cos(x)+c*cos(y))/(2*(1+c))
        ell=abs(cos(x)-c*cos(y))/(2*(1+c))
        need(0<=.5-d<6/D**2 and ell<6/D**2)
        fractions.append((D**2*(.5-d),D**2*ell))
    return t*hypot(1,2/D)*error_root, fractions


def parity():
    for a,b,c,d in product(range(-5,6),repeat=4):
        det=(4*a+1)*(4*d+1)-(4*b+1)*(4*c+1)
        if (a-b-c+d)%2:
            need(det%8==4)
    for p in range(1,32,2):
        for q in range(2,32,2):
            if gcd(p,q)!=1:
                continue
            m=min(abs(cos(2*pi*q*i/p)) for i in range(p))
            need(abs(m-sin(pi/(2*p)))<1e-12)
            for i in range(p):
                t=2*pi*i/p
                u=(2*p-1)*pi-t
                need(abs(cos(q*t)-cos(q*u))<2e-12)
                need(abs(sin(q*t)+sin(q*u))<2e-12)
                need(abs(cos(p*u)+1)<1e-12)


if __name__=='__main__':
    parity()
    rows=[]
    for k in [10,100,500,1000,10000]:
        b,drift=mean(k)
        a=horizon(k)
        rows.append((a,b))
        print(k,a,b,drift[1])
    need(abs(rows[1][0]-.61701223909435)<1e-13)
    need(abs(rows[-1][0]-pi**2/16)<2e-6 and abs(rows[-1][1]-pi**2/(16*sqrt(2)))<2e-5)
    print('PASS parity, horizon, mean and two-sided fractional drift')
