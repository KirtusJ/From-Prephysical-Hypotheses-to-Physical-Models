"""Uniformization bound for one half-period dip and every subsequent full-period revival."""
import math,json
from pathlib import Path
from flint import arb,ctx
from scipy.optimize import brentq
from scipy.stats import poisson
ctx.prec=192
def check(t):
    if not t:raise ArithmeticError('rate certificate')
def quick(mu):
    a,b=math.exp(-mu),math.exp(-2*mu)
    aa=a;bb=0.
    for k in range(1,400):
        a*=mu/k;b*=2*mu/k
        aa+=a;bb+=b
        u=(bb-math.exp(-mu)-(1-aa))/(a+b)
        if u>=0:
            check(u<=1.000001)
            return k,u,bb-u*b
    raise ArithmeticError()
def enclose(s):
    m=arb(s)
    k=quick(float(s))[0]
    a=(-m).exp();b=(-2*m).exp()
    a0=a;tail=1-a;block=arb(0)
    for j in range(1,k+1):
        a*=m/j;b*=2*m/j
        tail-=a;block+=b
    u=(block-a0-tail)/(a+b)
    check(0<u<1 and k<=2*m)
    e1=a0+tail+u*a
    e2=block-u*b
    check(e1.overlaps(e2))
    # An independent ordinary precision Poisson CDF check on the first ten revivals.
    for j in range(1,11):
        w=2*j*float(s)
        p=poisson.cdf(k,w)-math.exp(-w)-float(u)*poisson.pmf(k,w)
        check(p<float(e1)+1.e-12 and (j!=1 or abs(p-float(e1))<1.e-12))
    return e1,dict(mu=s,k=k,aligned_at_k=str(u),error=str(e1),states=2*(k+2))
if __name__=='__main__':
    result={}
    for goal in ['0.10','0.05','0.01','0.001']:
        x=brentq(lambda l:quick(l)[2]-float(goal),2,60)
        a,left=enclose(f'{x-1.e-7:.8f}');b,right=enclose(f'{x+1.e-7:.8f}')
        check(a>arb(goal)>b)
        print(goal,left['mu'],right['mu'],right['states'])
        result[goal]=[left,right]
    Path('rate.json').write_text(json.dumps(result,indent=2)+'\n')
