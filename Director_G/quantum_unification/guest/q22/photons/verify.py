"""Q22.D. Helicity projectors and Bose counting for ordered photon pairings."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q22D_Photons'
tag='Q22D'


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


def species():
    for c in product(range(4),repeat=4):
        if c[0]==0 and all(c[i] <= max(c[:i])+1 for i in range(1,4)):
            yield c


def reduced(h,c,x,d):
    a,b,i,j=c
    eye=int(a==i and b==j)
    trace=int(a==b and i==j)
    swap=int(a==j and b==i)
    # Denominator 4d^2. Equal helicities have no angular dependence.
    if h[0]==h[1]:
        return (eye+swap)*4*d*d if h[:2]==h[2:] else 0
    if h[:2]==h[2:]:
        return (eye+trace)*(d+x)**2
    if h[:2]==h[2:][::-1]:
        return (swap+trace)*(d-x)**2
    return 0


def samples():
    patterns=list(species())
    need(len(patterns)==15,'partitions')
    d=5
    for r,x in enumerate([-d,-4,-3,0,3,4,d]):
        for code in range(16):
            h=[(code>>i)&1 for i in range(4)]
            # s=4 for E=1. Factor 2s^2 per contraction and
            # (sqrt(2)d^2)^4 for the four unnormalized input fields.
            yield [r,code,*[32*d**6*reduced(h,c,x,d) for c in patterns]]


def spin():
    # Integrate d^2_22(z)^2, check the two helicity blocks including
    # their ordered copy, then ranks for n=1,...,5. No floating point.
    from fractions import Fraction as F
    from math import comb
    from sympy import eye, zeros, ones, Matrix
    need(sum(F(2*comb(4,k),16*(k+1)) for k in [0,2,4])==F(2,5),'moment')
    for n in range(1,6):
        ps=list(product(range(n),repeat=2))
        P=Matrix([[int(a==j and b==i) for i,j in ps] for a,b in ps])
        tr=Matrix([int(a==b) for a,b in ps])
        I=eye(n*n)
        L=I+P
        R=I+tr*tr.T
        need(L*L==2*L and L.rank()==n*(n+1)//2,'symmetric')
        need(R*tr==(n+1)*tr and (R-I).rank()==1,'trace')
        X=Matrix.vstack(Matrix.hstack(R,R*P),Matrix.hstack(P*R,R))
        lift=Matrix.vstack(I,P)
        need(X*lift==2*lift*R and X*Matrix.vstack(I,-P)==zeros(2*n*n,n*n),'Bose')
        need((n+1>5)==(n==5),'crossover')


def compare(line,fields):
    need(line.split()==[tag,*map(str,fields)],fields[:4])


def main():
    spin()
    path = here / 'logs' / app
    row = json.loads(path.with_suffix('.json').read_bytes())
    serial = path.with_suffix('.serial').read_bytes()
    need(row['serial'] == sha256(serial).hexdigest(), 'serial digest')
    need(row['source'] == sha256((here/(app+'.c')).read_bytes()).hexdigest(), 'source')
    need(row['application'] == app and row['qemu_reaped'] is True, 'receipt')
    body = serial.decode('utf-8',errors='replace')
    need('Research ended DONE: exit 0 ' in body and 'ended FAULT' not in body, 'exit')
    need('SHA-256 '+row['elf']+')' in body and row['kernel']+' (measured; equal' in body, 'measurements')
    out = [s for s in body.splitlines() if s.startswith(tag+' ')]
    cs = list(samples())
    need(out == row['payload'] and out[-1] == tag+' fail 0', 'rows')
    changed=0
    for line,coord in zip(out[:-1],cs,strict=True):
        compare(line,coord)
        for j in range(1,len(coord)+1):
            fields=line.split()
            fields[j]=str(int(fields[j])+1)
            try:
                compare(' '.join(fields),coord)
            except RuntimeError:
                changed+=1
            else:
                raise RuntimeError(('accepted',coord,j))
    need(len(cs)==112 and changed==1904,'coverage')
    print('PASS Q22.D 112 helicity-angle arrays, 1680 amplitudes, 1904 mutations rejected')


if __name__=='__main__':
    main()
