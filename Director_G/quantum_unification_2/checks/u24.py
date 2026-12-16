"""Real Fourier symbol checks for Coupled.md, using an orthonormal six-frame."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from evidence import formal, need


def plus(*args):
    z = {}
    for x in args:
        for i,a in x.items():
            z[i] = z.get(i,0)+a
    return {i:a for i,a in z.items() if a}


def scale(a,x):
    return {i:a*b for i,b in x.items() if a*b}


def wedge(x,y):
    return plus(*({tuple(sorted(i+j)): a*b*(-1)**sum(k>l for k in i for l in j)}
                  for i,a in x.items() for j,b in y.items() if not set(i).intersection(j)))


def contract(i,x):
    return {tuple(k for k in j if k!=i):a*(-1)**j.index(i)
            for j,a in x.items() if i in j}


def lam(x):
    return plus(*(contract(k+1,contract(k,x)) for k in range(0,6,2)))


def rank(columns):
    pivots = {}
    for c in columns:
        while c:
            k = min(c)
            if k not in pivots:
                pivots[k]=scale(Q(1,c[k]),c)
                break
            c = plus(c,scale(-c[k],pivots[k]))
    return len(pivots)


def hermitian():
    for i in range(0,6,2):
        yield {(i,i+1):1}
        for j in range(i+2,6,2):
            yield {(i,j):1,(i+1,j+1):1}
            yield {(i,j+1):1,(i+1,j):-1}


def mixed(a):
    x = {(i,):t for i,t in enumerate(a) if t}
    dc = {(i^1,):t*(-1)**(i%2) for i,t in enumerate(a) if t}
    return x,wedge(x,dc)


def check():
    b = list(hermitian())
    omega = {(i,i+1):1 for i in range(0,6,2)}
    omega2 = wedge(omega,omega)
    need(rank(b)==9 and rank([wedge(omega,v) for v in b])==9,'Hermitian basis')
    for v in b:
        tr = lam(v).get((),0)
        Z = plus(scale(2,wedge(omega,v)),scale(-Q(tr,2),omega2))
        need(lam(Z)==scale(2,v),'inverse of balanced variation')

    negative = [0,0,0]
    n = 0
    ranks = set()
    # Homogeneous quartics are determined by the 126 nonnegative integer
    # multiindices of sum four. Restrict to sum=4 and use simplex interpolation.
    for a in product(range(5),repeat=6):
        if sum(a)!=4:
            continue
        x,k = mixed(a)
        norm = sum(z*z for z in a)
        domain = [wedge(omega,v) for v in b]
        image = [wedge(k,v) for v in b]
        ranks.add((rank(image),9-rank([wedge(x,u) for u in domain])))
        for Z in image:
            v = scale(Q(1,2),lam(Z))
            # Symbol of i∂∂bar on a Fourier mode with wave covector a.
            source = scale(-Q(1,2),wedge(k,v))
            tangent = scale(Q(norm,2),v)
            need(not wedge(x,Z),'closed')
            need(source==scale(-Q(norm,4),Z),'balanced Laplacian symbol')
            need(tangent==scale(-1,lam(source)),'actual tangent defect')
            negative[0] += tangent!=lam(source)
            negative[1] += source!=scale(-Q(norm,2),Z)
            n += 1
        for Z in domain:
            if wedge(x,Z):
                negative[2]+=wedge(k,lam(Z))!=scale(norm,Z)
    need(n==1134 and ranks=={(4,4)} and min(negative)>0,'counts or adverse symbols')
    return n,negative


def main():
    count = len(formal('CoupledWindow','U24'))
    n,controls = check()
    print('PASS U24.',n,'quartic tests, control detections',controls,
          'and',count,'recorded Lean declarations.')


if __name__=='__main__':
    main()
