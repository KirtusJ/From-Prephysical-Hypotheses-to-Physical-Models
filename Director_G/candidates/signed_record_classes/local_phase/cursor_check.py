"""Independent counting and scalar spectral replay. Python 3.10+, no dependencies."""
from cmath import exp
from math import comb, sin, cos, pi, fsum, sqrt
from fractions import Fraction as F
from pathlib import Path
import sys


def need(x, why):
    if not x:
        raise ValueError(why)


def binomial(m,p):
    return [comb(m,j)*p**j*(1-p)**(m-j) for j in range(m+1)]


def uniform(m,t):
    n=m+2
    coeff=[2/n*sin(r*pi/n)*exp(-2j*t*cos(r*pi/n)) for r in range(1,n)]
    return [abs(sum(z*sin((j+1)*r*pi/n) for r,z in enumerate(coeff,1)))**2
            for j in range(m+1)]


def events(k,p):
    # Record correctness on every station, including chance coincidences.
    end=sum(p[k:])
    joint=sum(w*F(1,2**max(k-j,0)) for j,w in enumerate(p))
    return [sum(p),end,1,1-p[0]/2,(1+end)/2,joint]


def period(k):
    m=2*k
    p=[F(comb(2*j,j)*comb(2*(m-j),m-j),4**m) for j in range(m+1)]
    need(sum(p)==1,'arcsine normalization')
    return events(k,p)


def samples():
    for k in range(1,4):
        m=2*k
        for kind in range(2):
            for seed in range(4):
                for tick in range(0,13,2):
                    t=pi*tick/12
                    p=uniform(m,t) if kind else binomial(m,sin(t)**2)
                    need(abs(sum(p)-1)<1e-13,'clock normalization')
                    yield (k,kind,seed,tick),events(k,p)


def verify(lines,table):
    rows=[[int(s) for s in line.split()[1:]] for line in lines if line.startswith('CURSOR ')]
    need(len(rows)==len(table)==168,'missing or duplicate row')
    err=0.
    for row,(key,want) in zip(rows,table):
        need(len(row)==10 and tuple(row[:4])==key,'wrong key')
        err=max(err,max(abs(1e6*w-v) for w,v in zip(want,row[4:])))
    need(err<3,'outside 3 ppm check tolerance')
    return err


def long_run(m,k):
    n=m+2
    # Infinite-time mean from direct sine-eigenvector fourth moments.
    cols=[sum((2/n*sin(pi*l/n)*sin(pi*(j+1)*l/n))**2 for l in range(1,n))
          for j in range(m+1)]
    theory=[(1+.5*(j in (0,m)))/n for j in range(m+1)]
    need(max(abs(a-b) for a,b in zip(cols,theory))<1e-13,'endpoint weights')
    loss=(k-.5+2.**(-k-1))/n
    need(abs(1-events(k,cols)[-1]-loss)<1e-13,'average')
    return loss


def finite(m,k,H,start):
    # Analytic average of the exact spectral series on [start,start+H].
    n=m+2
    lam=[2*cos(r*pi/n) for r in range(1,n)]
    def element(r,s):
        if r==s:
            return 1.
        w=lam[r]-lam[s]
        return (sin(w*(start+H))-sin(w*start))/(w*H)
    result=0
    for j in range(k):
        v=[2/n*sin(r*pi/n)*sin(r*pi*(j+1)/n) for r in range(1,n)]
        result+=(1-2.**(j-k))*fsum(a*b*element(r,s)
                        for r,a in enumerate(v) for s,b in enumerate(v))
    need(abs(result-long_run(m,k))<=2*sqrt((m+1)*k)/H+1e-12,'finite window')
    return result


def first_window():
    # All 56 cursor amplitudes in integer units 1/S. Bound the truncation
    # on vectors of norm <=2 and 8 rounded recurrence terms per step.
    S=10**16
    q=128
    x=[S]+[0]*55
    peak_loss=[0,0,0]
    for tick in range(45*q+1):
        need(sum(v*v for v in x) <= 4*S*S,'Taylor input norm')
        if tick>=15*q:
            losses=[sum(v*v for v in x[:5])*32,
                    sum(v*v for v in x[:5])*16,
                    sum((32-2**j)*v*v for j,v in enumerate(x[:5]))]
            peak_loss=list(map(max,zip(peak_loss,losses)))
        if tick==45*q:
            break
        b=x
        for r in range(1,9):
            a=[0]+b+[0]
            b=[(a[j]-a[j+2])//(r*q) for j in range(56)]
            x=[u+v for u,v in zip(x,b)]
    err=45*q*(F(8*8*64,63*S)+F(4,64**9*362880))
    need(3*err < F(1,10**9),'enclosure')
    intervals=[]
    for j,v in enumerate(peak_loss):
        grid=1-F(v,32*S*S)
        intervals.append((grid-3*err-F(1, (2 if j==1 else 1)*q*q),grid+3*err))
    print('continuous minima (completion, last, all)',[(float(a),float(b))
                                                          for a,b in intervals])
    need(intervals[1][0]>F(9983,10000),'read interval')
    path=list(range(56))+list(range(54,0,-1))
    need(len(path)==110 and
         F(sum(1+(j>=5) for j in path),2*len(path))==F(211,220),'ballistic')


def main():
    first_window()
    table=list(samples())
    fixture=['CURSOR '+' '.join(map(str,(*key,*(round(v*1e6) for v in data))))
             for key,data in table]
    verify(fixture,table)
    for bad in (fixture[:-1],fixture+fixture[:1],fixture[::-1],
                [fixture[0].rsplit(' ',1)[0]+' 0']+fixture[1:]):
        try:
            verify(bad,table)
        except ValueError:
            continue
        raise ValueError('corruption accepted')
    need(len(sys.argv)<=2,'optional serial log')
    if len(sys.argv)==2:
        print('max abs ppm',verify(Path(sys.argv[1]).read_text(errors='replace').splitlines(),table))
    for k in (3,8,26,64):
        a=events(k,binomial(2*k,F(3,4)))
        b=period(k)
        print('k, edge completion, edge all, cycle completion, cycle all',
              k,*map(float,(a[1],a[-1],b[1],b[-1])))
        need(a[-1]>=a[1] and b[-1]>=b[1] and b[-1]<a[-1],'chance')
    for m,k in [(6,3),(23,11),(51,1),(65,64)]:
        for start in (0.,19.6):
            for H in (74.,6000.*k):
                need(0<=finite(m,k,H,start)<=1,'domain')
    print('finite uniform loss at k=1, m=200, H=6000, start 0',finite(200,1,6000.,0))
    print('PASS 168 theoretical rows, four adverse fixtures, clock averages')


if __name__=='__main__':
    main()
