"""Rational enclosures for the two-travel-time concurrence ceiling in Q3.
The table is a bound implied by inequalities, not a feasible measurement.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json,argparse

def require(ok, msg):
    if not ok:raise RuntimeError(msg)

def sine(y):
    require(0<=y<=F(3,2),'sine range')
    # Alternating series, decreasing from its first term here.
    upper=sum((-1)**i*y**(2*i+1)/factorial(2*i+1) for i in range(15))
    return upper-y**31/factorial(31),upper

def decay(t):
    require(0<=t<=F(9,4),'exponential range')
    # The tail is decreasing from degree 3 on.
    upper=sum((-t)**i/factorial(i) for i in range(39))
    return upper-t**39/factorial(39),upper

def sign(y,u):
    a,b=sine(y)
    c,d=decay(y*y/u)
    require(a<=b and c<=d and (a>d or b<c),'unresolved sign')
    return 1 if a>d else -1

def enclose(u, digits=9):
    a,b=F(0),F(3,2)
    require(sign(a,u)==-1 and sign(b,u)==1,'start')
    for _ in range(45):
        m=(a+b)/2
        if sign(m,u)>0:b=m
        else:a=m
    require(sign(a,u)<0 and sign(b,u)>0,'bracket')
    lo=sine(a)[0]
    hi=sine(b)[1]
    scale=10**digits
    k=lo*scale//1
    require(0<k and k<scale and k<lo*scale<=hi*scale<k+1,'rounding')
    return dict(U=u,angle=[str(a),str(b)],w=[f'0.{i:0{digits}d}' for i in (k,k+1)])

def rejection_test():
    # Simultaneous complex disks in section 10. Reserve rounding slack.
    eps=F(1,10000)
    a=1-eps
    nu=2*(1-(a-eps))/(a-eps)
    budget=F(57,1000)
    angle=F(11,100000)
    require(nu<budget and 8*nu<(budget-nu)**2,'upper phase cost')
    require(angle-angle**3/6>eps/a**2,'complex-disk angle')
    require(F(1,10)-3*angle>F(996,10000)>budget,'rejection')
    require(sine(F(1,2))[1]<F(479426,1000000),'one-unit improvement')

if __name__=='__main__':
    rejection_test()
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    rows=[enclose(u) for u in (1,2,4,8,16)]
    require([r['w'][0] for r in rows]==sorted({r['w'][0] for r in rows}),'monotonicity')
    require(rows[2]['w']==['0.804034903','0.804034904'],'four-unit control')
    if a.save:a.save.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('PASS exact upper-curve intersections at T/d=2',*[r['w'] for r in rows])
