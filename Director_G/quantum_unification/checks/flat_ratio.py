"""Enclose the positive-mass endpoint factor by radial moments and by closed form.
Uses python-flint ball arithmetic and the quadrature residue from gap_cost.py.
"""
import argparse
from fractions import Fraction as Q
import json
from math import comb, factorial
from pathlib import Path
import runpy
from flint import arb, ctx

here=Path(__file__).resolve().parent

def need(ok,problem):
    if not ok:raise RuntimeError(problem)

def val(v):
    return arb(v.numerator)/v.denominator

def precise(v):
    unit=10**9
    lo=int((unit*v).lower().floor().fmpz())
    hi=int((unit*v).upper().ceil().fmpz())
    need(lo>0 and hi==lo+1 and arb(lo)<unit*v and unit*v<arb(hi),'decimal width')
    return [str(a//unit)+'.'+str(a%unit).zfill(9) for a in (lo,hi)]

def weights(N):
    # Coefficients of exp(-z) sinhc(b z), sinhc(z) sinhc(b z).
    # A common factorial is removed before summing the integers.
    out=[]
    for n in range(N+1):
        half=n//2
        powers=[3**i*2**(half-i) for i in range(half+1)]
        den=2**half
        y=sum(comb(n+1,2*i+1)*p for i,p in enumerate(powers))
        v=sum(comb(n+2,2*i+1)*p for i,p in enumerate(powers)) if n%2==0 else 0
        out.append((Q((-1)**n*y,(n+2)*den*factorial(n+1)),
                    Q(v,(n+3)*den*factorial(n+2))))
    return out

def radial(x,table):
    N=len(table)-1
    bound=9*x/4
    need(N>=2*bound and N%2==0,'remainder ratio')
    Y=V=arb(0)
    z=val(x)
    for y,v in reversed(table):
        Y=z*Y+val(y)
        V=z*V+val(v)
    err=2*bound**(N+1)/factorial(N+1)
    Y=1+z*z/2*(Y+arb(0,val(err).upper()))
    V=V+arb(0,val(err).upper())
    # L = sum over even orders n>=6 of (n/4-1)(2x)^n/n!
    L=sum((arb(n)/4-1)*(2*z)**n/factorial(n) for n in range(6,N+1,2))
    L+=arb(0,val(2*(2*x)**(N+1)/factorial(N)).upper())
    need(Y>0 and V>0 and L>0,'moment signs')
    return z**4*V/(L*Y),Y,V

def run():
    ctx.prec=384
    residue=runpy.run_path(str(here/'gap_cost.py'))['coefficient']
    b=(arb(3)/2).sqrt()
    floor=4*(b-1)/(b+1)
    table=weights(320)
    rows=[]
    for m in (Q(1,1024),Q(1,16),Q(1,4),Q(1),Q(4),Q(16),Q(64)):
        v,y,vol=radial(m/2,table)
        x=val(m)/2
        s,c=x.sinh(),x.cosh()
        B,C=(b*x).sinh(),(b*x).cosh()
        den=x*c*s+x*x-2*s*s
        direct=2*x*x.exp()*(b*C*s-c*B)/(den*(b*C+B))
        pole=residue(m)*4*arb.pi()*vol/(8*y)
        for other in (direct,pole):
            need(v.overlaps(other) and abs(other-v)<arb('1e-23')*v,('comparison',m))
        need(v>floor and 3*floor>1,('lower bound',m))
        rows.append([str(m),*precise(v)])
    return dict(degree=320,precision=384,ratio=rows,limit=precise(floor),
                pressure_window=precise(8/(3*arb.pi()**2)))

def article(d,path):
    s=path.read_text(encoding='utf8')
    values=[*d['limit'],*d['pressure_window']]
    for _,lo,hi in d['ratio']:values.extend([lo,hi])
    need(len(set(values))==len(values),'repeated data')
    listed=[*d['ratio'],[r'\infty',*d['limit']]]
    def check(src):
        for m,lo,hi in listed:
            need(src.count(f'${m}$ & {lo} & {hi} '+r'\\')==1,('row',m))
        for x in values:need(src.count(x)==1,('bound in article',x))
    check(s)
    n=0
    for x in values:
        for i,a in enumerate(x):
            if not a.isdecimal():continue
            bad=x[:i]+str((int(a)+1)%10)+x[i+1:]
            try:check(s.replace(x,bad))
            except RuntimeError:n+=1
            else:raise RuntimeError(('digit accepted',x,i))
    for a,b in zip(listed,listed[1:]):
        ta,tb='$'+a[0]+'$ &','$'+b[0]+'$ &'
        try:check(s.replace(ta,'LABEL_').replace(tb,ta).replace('LABEL_',tb))
        except RuntimeError:continue
        raise RuntimeError('swapped mass labels accepted')
    return n

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    ap.add_argument('--table',action='store_true')
    args=ap.parse_args()
    d=run()
    if args.save:args.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    if args.table or args.save:print('PASS altered digits',article(d,here.parent/'math'/'flattests.tex'))
    print('PASS',json.dumps(d))

if __name__=='__main__':main()
