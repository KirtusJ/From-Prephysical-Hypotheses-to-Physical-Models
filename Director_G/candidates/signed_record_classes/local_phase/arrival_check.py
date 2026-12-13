"""Exact fixed-budget arrival simulator and six-setting witness.
Python 3.10+, standard library. Pass an optional PCP-OS or host output file.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys

points = [F(i,20) for i in (0,2,7,13,18,20)]
weights = [F(9757,4095),-F(2053,396),F(18064,3003),
           -F(11056,3003),F(1037,396),-F(4712,4095)]
cross = [F(i,24) for i in (-12,-10,-9,-6,0,12,15)]


def check(test,msg):
    if not test:
        raise ValueError(msg)


def bins(a,b,d,c):
    return (a+b/2+2*c*d,b/2,(F(3,2)-2*c)*d,d/2)


def target(p,c):
    return bins(p*p,(1-p)**2,p*(1-p),c)


def cond(j,n,c):
    t=n*(n-1)
    return bins(F(j*(j-1),t),F((n-j)*(n-j-1),t),F(j*(n-j),t),c)


def bern(n,j,p):
    return comb(n,j)*p**j*(1-p)**(n-j)


def certificate():
    check(sum(map(abs,weights))==F(631,30),'witness norm')
    for j in range(6):
        val=sum(w*bern(5,j,p) for w,p in zip(weights,points))
        check(val==int(j==2),'wrong coefficient')
    score=sum(w*target(p,-F(1,2))[0] for w,p in zip(weights,points))
    check(score==-F(1,20) and -score/sum(map(abs,weights))==F(3,1262),'margin')
    # The negative Chebyshev mode has alternating extrema on [0,1].
    # Check the polynomial identity at six distinct rationals and the
    # simulator's conditional probabilities at all six count values.
    signs=[1,-9,21,-21,9,-1]
    q=[cond(j,5,-F(1,2))[0]+F(y,420) for j,y in enumerate(signs)]
    check(min(q)>=0 and max(q)<=1,'minimax coin')
    for p in points:
        x=2*p-1
        phase=-16*x**5+20*x**3-5*x
        a=sum(s*bern(5,j,p) for j,s in enumerate(signs))
        b=sum(v*bern(5,j,p) for j,v in enumerate(q))
        check(a==phase and b-target(p,-F(1,2))[0]==phase/420,'Chebyshev')
    print('five flags, scalar minimax',*[str(v) for v in q])
    for n in range(2,7):
        thresholds=[]
        for j in range(1,n):
            thresholds.append(-F(2*j*(j-1)+(n-j)*(n-j-1),4*j*(n-j)))
        check(max(thresholds)==[F(0),-F(1,4),-F(3,8),-F(5,12),-F(1,2)][n-2],
              'threshold')
    print('signed witness',score,'absolute mass',sum(map(abs,weights)),
          'error floor',-score/sum(map(abs,weights)))


def fixture():
    rows=[]
    for t,c in enumerate(cross):
        for n in range(2,7):
            values=[cond(j,n,c) for j in range(n+1)]
            for j,v in enumerate(values):
                check(sum(v)==1 and min(v[1:])>=0,'normalization')
                check(v[0]+v[2]==F(n+j,2*n),'primary flag')
            low=min(v[0] for v in values)
            scaled=low*(24*n*(n-1))
            check(scaled.denominator==1,'integer')
            rows.append([t,n,int(scaled)])
            for p in points:
                # Identity as polynomials, even for invalid negative coefficients.
                out=[sum(bern(n,j,p)*v[i] for j,v in enumerate(values))
                     for i in range(4)]
                check(tuple(out)==target(p,c),'target law')
                if n==6:
                    check(low>=0,'six flags did not suffice')
                if n==3:
                    one=sum(bern(n,j,p)*(1 if j in (0,3) else (1+2*c)/3)
                            for j in range(4))
                    check(one==out[0]+out[1],'return alone')
        for p in points:
            data=[v*46080000000 for v in target(p,c)]
            check(all(v.denominator==1 for v in data),'integral guest comparison')
            rows.append([t,20+int(p*20),*map(int,data)])
    return rows


def compare(table,lines):
    rows=[[int(x) for x in s.split()[1:]] for s in lines if s.startswith('COIN ')]
    check(len(rows)==len(table)==77 and rows==table,'COIN payload mismatch')


if __name__=='__main__':
    check(len(sys.argv)<=2,'one optional serial log')
    certificate()
    table=fixture()
    lines=['COIN '+' '.join(map(str,row)) for row in table]
    compare(table,lines)
    # Defects include a valid total with two bins interchanged.
    row=table[6]
    swapped='COIN '+' '.join(map(str,row[:2]+[row[3],row[2]]+row[4:]))
    for bad in (lines[1:],lines[::-1],lines+lines[:1],lines[:6]+[swapped]+lines[7:]):
        try:
            compare(table,bad)
        except ValueError:
            continue
        raise ValueError('accepted altered fixture')
    if len(sys.argv)==2:
        compare(table,Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('77 guest rows, exact match')
    print('PASS exact thresholds, projection, 4 bins, 4 adverse payloads')
