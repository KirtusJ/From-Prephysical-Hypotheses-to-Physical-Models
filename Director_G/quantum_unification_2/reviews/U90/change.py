"""Fixed-spectrum signed matching derivative. Numerical diagnostic only."""
import math
from pathlib import Path
import runpy
P=Path(__file__).resolve().parent
U=runpy.run_path(str(P/'host.py'))
V=runpy.run_path(str(P/'verify.py'))
seeds,need=V['seeds'],U['need']
travel,parts,A=U['travel'],U['PARTS'],U['A0']
R=range(3)

def propagate(idx,order,y,d,res):
    # Augmented system for the a_i and their first variations in log xi.
    x=tuple(A)+(0.,)*3
    raw=[0.]*3
    for j,L in enumerate(d):
        s,c,q=U['segments'](idx,order,y)[j]
        def rhs(v):
            return tuple(c[i]+sum(q[3*i+k]/v[k] for k in R) for i in R)+tuple(
                -sum(q[3*i+k]*v[k+3]/v[k]**2 for k in R) for i in R)
        n=max(1,math.ceil(L/res))
        h=L/n
        for _ in range(n):
            def at(a,w):return tuple(k+w*h*l for k,l in zip(x,a))
            a=rhs(x)
            b=rhs(at(a,.5))
            e=rhs(at(b,.5))
            f=rhs(at(e,1))
            x=tuple(v+h*(l+2*m+2*u+t)/6 for v,l,m,u,t in zip(x,a,b,e,f))
        if j<3:
            B=parts[idx][order[j]][3:]
            jump=[sum(float(B[3*i+k])/x[k] for k in R)/(8*math.pi**2) for i in R]
            x=x[:3]+tuple(x[i+3]+jump[i] for i in R)
            raw=[a+b for a,b in zip(raw,jump)]
    return x[3:],raw

def secant(i,o,y,d,eps):
    a=lambda t:travel(i,o,y,d,t/math.log(2),.04)[0]
    if d[-1]>eps:
        return [(l-r)/(2*eps) for l,r in zip(a(eps),a(-eps))]
    # The exact endpoint does not move to the right. Take the left derivative.
    return [(3*u-4*v+w)/(2*eps) for u,v,w in zip(a(0),a(-eps),a(-2*eps))]

def main():
    highest=undercount=0
    for j,(idx,code,top,ticks,_,_,_) in enumerate(seeds()):
        args=(idx,tuple(map(int,code)),float(top),[v/V['P'] for v in ticks])
        tangent,raw=propagate(*args,.045)
        fine,_=propagate(*args,.0225)
        dif=secant(*args,.0004)
        err=max(abs(a-b) for a,b in zip(dif,fine))
        diff=max(abs(a-b) for a,b in zip(tangent,fine))
        miss=max(abs(a-b) for a,b in zip(raw,fine))
        need(err<3e-7 and diff<3e-8 and min(fine)>.01,'derivative')
        need(miss>1e-5,'no transport')
        highest=max(highest,err)
        undercount=max(undercount,miss)
        print(j,idx,code,'left' if ticks[-1]==0 else 'centred',*(round(v,8) for v in fine))
    print('max difference vs finite displacement',highest)
    print('max absolute discrepancy if transport omitted',undercount)
if __name__=='__main__':main()
