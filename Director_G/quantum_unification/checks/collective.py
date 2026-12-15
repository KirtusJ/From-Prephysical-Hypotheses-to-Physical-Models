"""Rational enclosures for collective signs, the crossing and the maximum."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from math import factorial as fac, comb, isqrt
from pathlib import Path
import json


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def pibracket():
    def atan(d):
        t = [Q((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(21)]
        return sum(t[:-1]), sum(t)
    a,b = atan(5)
    c,d = atan(239)
    return 16*a-4*d,16*b-4*c


def critical(c):
    """Enclose h^2−1 and 2c I_0(c) times the log derivative of h.
    On 0<c<=1 all three positive series have successive ratio <=1/2
    after 22 terms. The difference between the endpoints encloses the tail.
    """
    need(0<c<=1,'series domain')
    lo,hi=pibracket()
    v=[c**k/fac(k) for k in range(23)]
    # exp(+c), I0 and I1
    def band(w):
        z=sum(w[:-1])
        return z,z+2*w[-1]
    a,b=band(v)
    i,j=band([x*x/4**k for k,x in enumerate(v)])
    l,u=band([c*x*x/(2*(k+1)*4**k) for k,x in enumerate(v)])
    f=1-2*c
    return ((2*lo*c*i**2/b**2-1, 2*hi*c*j**2/a**2-1),
            (min(f*i,f*j)+2*c*l, max(f*i,f*j)+2*c*u))


def enclose(k,decimals=11):
    # h^2−1 increases through its only zero. The derivative changes + to −.
    scale=10**decimals
    def sign(t):
        a,b=critical(Q(t,scale))[k]
        if k:a,b=-b,-a
        need(a<=b and (a>0 or b<0),'unresolved')
        return a>0
    x,y=1,scale
    need(not sign(x) and sign(y),'initial signs')
    while y-x>1:
        m=(x+y)//2
        if sign(m):y=m
        else:x=m
    return [x,y,scale]


def spin(n,p):
    """Joint binomial counts of a first and a second collective result."""
    a,b=p.numerator,p.denominator
    den=2**n*b**n
    scale=10**21
    ans=0
    for j in range(n//2+1):
        term=(b-a)**n
        count=term
        for t in range(1,j+1):
            numer=term*(j-t+1)*(n-j-t+1)*a*a
            term,rem=divmod(numer,t*t*(b-a)**2)
            need(rem==0,'non-integer')
            count+=term
        w=comb(n,j)*count
        root=isqrt(w*scale**2//den)
        need(root**2*den<=w*scale**2<(root+1)**2*den,'square root')
        ans+=(2 if j*2<n else 1)*root
    return ans,ans+n+1,scale


def digits(z,k=7):
    a,b,s=z
    def rnd(x):return (2*x*10**k+s)//(2*s)
    a,b=rnd(a),rnd(b)
    need(a==b,'insufficient precision')
    return f'{a//10**k}.{a%10**k:0{k}d}'


def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    ns=(4,8,16,32,64,128,256,512,1024)
    rows=[]
    for n in ns:
        cases=[Q(1,4*n),Q(1,2*n),Q(1,n),Q(1,4)]
        brackets=[spin(n,p) for p in cases]
        rows.append(dict(n=n,bounds=brackets,display=list(map(digits,brackets))))
        print(n,*rows[-1]['display'])
    x,y=enclose(0),enclose(1)
    need(x[1]*2<x[2] and y[0]*2>y[2],'extrema')
    result=dict(rows=rows,crossing=x,peak=y,
                critical_points=[digits(t,9) for t in (x,y)])
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS',len(ns)*4,'columns',result['critical_points'])


if __name__=='__main__':main()
