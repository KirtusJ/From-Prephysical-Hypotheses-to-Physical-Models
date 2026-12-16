"""Residual certificate on [0,4] for the regular Landau solution in rationals.

The recurrence is an untrusted polynomial generator. Certification only uses
the differential residuals, endpoints and the analytic estimate in Q19.
Runs with Python 3.11+ without third-party libraries.
"""
from fractions import Fraction as Q
import argparse
import json
from pathlib import Path


def need(ok, issue):
    if not ok:
        raise RuntimeError(issue)


def plus(*terms):
    out = [0]*max(map(len,terms))
    for p in terms:
        for i,z in enumerate(p):
            out[i] += z
    return out


def scale(k,p):
    return [k*z for z in p]


def times(p,q):
    out = [0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        if x:
            for j,y in enumerate(q):
                out[i+j] += x*y
    return out


def derivative(p):
    return [i*p[i] for i in range(1,len(p))]


def on_step(j,steps,lam):
    # Coordinate polynomial in t on 0<=t<=1, with s=(j+t)/steps.
    r = [Q(steps+j,steps),Q(1,steps)]
    a = scale(Q(1,2),plus([1],times(r,r)))
    a2 = times(a,a)
    a4 = times(a2,a2)
    W = plus(a4,scale(lam,a2),[-2])
    z = plus(a4,[-1])
    D = times(times(r,a),z)
    N = plus(times(a,z),times(times(r,r),plus(scale(-2,a4),[6])))
    return a2,W,D,N


def dot(p,x,n,lo=0,prime=False):
    if prime:
        return sum(p[i]*(n+1-i)*x[n+1-i] for i in range(lo,min(len(p),n+1)))
    return sum(p[i]*x[n-i] for i in range(lo,min(len(p),n+1)))


def generate(j,steps,lam,degree,start,digits):
    a2,W,D,N = on_step(j,steps,lam)
    x,u = [[int(round(v*digits))] for v in start]
    for k in range(degree):
        xx = -dot(W,u,k)-steps*dot(a2,x,k,1,True)
        x.append(round(xx/(steps*(k+1)*a2[0])))
        if j:
            uu = dot(D,x,k)-dot(N,u,k)-steps*dot(D,u,k,1,True)
            u.append(round(uu/(steps*(k+1)*D[0])))
        else:
            uu = dot(D,x,k+1)-dot(N,u,k+1,1)-steps*dot(D,u,k+1,2,True)
            u.append(round(uu/(steps*(k+1)*D[1]+N[0])))
    return x,u


def certify(j,steps,lam,state,digits):
    x,u = state
    a2,W,D,N = on_step(j,steps,lam)
    rx = plus(times(a2,scale(steps,derivative(x))),times(W,u))
    ru = plus(times(D,scale(steps,derivative(u))),times(N,u),scale(-1,times(D,x)))
    need(j>0 or ru[0]==0, "residual not divisible at zero")
    # a² >= 1, D >= 4s. At j=0 the zero constant cancels t in D.
    xbound = sum(map(abs,rx))
    ubound = Q(steps,4*max(j,1))*sum(map(abs,ru))
    return Q(xbound+ubound,steps*digits)


def coeff(s):
    r=1+s
    a=(1+r*r)/2
    return r*(1-a**(-4))/(a*a)


def enclosure(z,radius,digits=15):
    M=10**digits
    l=(z-radius)*M
    u=(z+radius)*M
    lo,hi=l.numerator//l.denominator,-((-u.numerator)//u.denominator)
    need(hi==lo+1 and lo*hi>0,("insufficient separation",float(radius),float(z)))
    def fmt(b):
        w=abs(b)
        return ('-' if b<0 else '')+str(w//M)+'.'+str(w%M).zfill(digits)
    return [fmt(lo),fmt(hi)]


def proof(steps=16,degree=48,decimals=74,lam=3):
    need(lam==3 and steps>0 and degree>0,"certificate domain")
    digits=10**decimals
    x0,u0=Q(1),Q(0)
    delta=Q(0)
    rows=[]
    mutations=0
    for j in range(4*steps):
        state=generate(j,steps,lam,degree,(x0,u0),digits)
        x,u=state
        need(x[0]==x0*digits and u[0]==u0*digits,"initial or join value")
        inc=certify(j,steps,lam,state,digits)
        if j in (0,steps,3*steps):
            for poly in state:
                # Keep both endpoints fixed and perturb the interior.
                poly[1]+=digits
                poly[2]-=digits
                try:
                    bad=certify(j,steps,lam,state,digits)
                    need(bad>Q(1,100),"missed interior mutation")
                finally:
                    poly[1]-=digits
                    poly[2]+=digits
                mutations+=1
        delta+=inc
        x0,u0=Q(sum(x),digits),Q(sum(u),digits)
        if (j+1)%steps==0:
            s=Q(j+1,steps)
            rows.append([int(s),enclosure(x0,2366*delta),
                         enclosure(-coeff(s)*u0,845*delta)])
    return delta,rows,mutations


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    opt=ap.parse_args()
    d,rows,n=proof()
    need(0 < d < Q(1,10**55) and n==6, "global residual")
    need([r[0] for r in rows]==[1,2,3,4] and rows[-1][2]==["0.027510466812026","0.027510466812027"],"signed amplitude")
    if opt.save:
        opt.save.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf8',newline='\n')
    else:
        need(rows==json.loads(Path(__file__).with_suffix('.json').read_text(encoding='utf8')), "table mismatch")
    print("PASS Q19. Residual < 1e-55 over 64 intervals, 6 interior controls,",rows[-1][2])
