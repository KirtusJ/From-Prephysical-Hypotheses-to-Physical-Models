"""Two-link full echo and arbitrary instruments. NumPy, SciPy, optional serial.log."""
from fractions import Fraction as F
from math import pi, sqrt
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm


def need(ok, why):
    if not ok:
        raise ValueError(why)


I=np.eye(2)
J=np.array([[0.,-1.],[1.,0.]])
X=np.array([[0.,1.],[1.,0.]])
Q=-np.kron(J,J)
z=np.eye(4)[0]
signs=(1,-1)


def frames(s):
    return np.array([[1,0,0,-s],[0,1,s,0]],float).T/sqrt(2)


def projector(s):
    return (np.eye(4)+s*Q)*.5


def instrument(b,swap=False):
    out={}
    for s in signs:
        U=frames(s)
        T=U[:,::-1].copy() if swap else U.copy()
        if not swap:
            T[:,0]=sqrt(1-b*b)*U[:,0]+b*frames(-s)[:,0]
        out[s]=[T@U.T]
    return out


def diagnostic(ops):
    err=C=0.
    for s in signs:
        E=projector(s)
        need(np.linalg.norm(sum(K.T@K for K in ops[s])-E)<1e-12,'effects')
        for K in ops[s]:
            err+=np.linalg.norm(projector(-s)@K@E)**2/4
            for a in signs:
                V=np.kron(I-1j*a*X,I-1j*a*s*X)/2
                C+=np.vdot(V@K@z,K@V@z).real/4
    b=min(.5,sqrt(2*err))
    need(-.5-1e-12<=C<=(1+b-b*b)/2+1e-12,'cap')
    return C,err


def controls():
    for b in (-1.,0.,.1,.25,.5,.75,1.):
        C,r=diagnostic(instrument(b))
        need(abs(C-(1+b-b*b)/2)<1e-12 and abs(r-b*b/2)<1e-12,'family')
    C,r=diagnostic(instrument(0.,True))
    need(abs(C)+abs(r)<1e-12,'swap')
    rng=np.random.default_rng(314159)
    for count in (1,2,4):
        for _ in range(80):
            ops={}
            for s in signs:
                U=np.linalg.qr(rng.normal(size=(4*count,2)))[0]
                ops[s]=np.split(U@frames(s).T,count)
            diagnostic(ops)
    # Random output without measuring Q is not a calibrated instrument.
    try:
        diagnostic({s:[np.eye(4)/sqrt(2)] for s in signs})
    except ValueError as exc:
        need(str(exc)=='effects','unexpected failure')
    else:
        raise ValueError('coin accepted')


def generator():
    # Source, first site, second site. A then B within each pair.
    def at(op,i):
        return np.kron(np.eye(1<<i),np.kron(op,np.eye(1<<(5-i))))
    G=np.zeros((256,256))
    for j,g in enumerate((sqrt(3),2.,sqrt(3)),start=1):
        V=np.eye(64)
        if j<=2:
            for i in (2*j-2,2*j-1):
                V=(V-at(J,i)@at(X,i+2)@V)/sqrt(2)
        L=np.zeros((4,4))
        L[j,j-1]=g
        block=np.kron(L,V)
        G+=block-block.T
    return G


def classical(D,C):
    # Enumeration of two independent history indicators at this local site.
    # Entries index (correct, returned). Only for the listed C >= 0.
    bins=np.zeros((2,2))
    for a in (0,1):
        for b in (0,1):
            for coin in (0,1):
                weight=float((D if a else 1-D)*(D if b else 1-D)/2)
                correct=1 if a else coin
                chance=1. if a==b else float(4*C/3) if correct else 0.
                need(0<=chance<=1,'inadmissible classical control')
                bins[correct,1]+=weight*chance
                bins[correct,0]+=weight*(1-chance)
    return bins


def full():
    G=generator()
    need(np.linalg.norm(expm(pi*G)+np.eye(256))<1e-11,'full cycle')
    starts=np.zeros((256,4))
    starts[:64]=np.kron(np.column_stack([frames(s) for s in signs]),
                         np.kron(z,z).reshape(-1,1))
    table={}
    for tick,D in [(8,F(5,32)),(12,F(1,2)),(16,F(27,32))]:
        mid=expm((tick*pi/48)*G)@starts
        rest=expm(((48-tick)*pi/48)*G)
        for test,b in enumerate([F(0),F(1,4),F(1,2),F(1),F(0),F(-1)]):
            ops=instrument(float(b),test==4)
            values=np.zeros((5,4))
            for s in signs:
                branch=np.kron(np.eye(64),ops[s][0])@mid
                back=rest@branch
                # The repeat check is evaluated separately without applying
                # a second intervention on the return trajectory.
                repeat=np.kron(np.eye(64),projector(s))@branch
                values[0]+=(back**2).sum(axis=0)
                values[1]+=np.array([s==a for a in [1,1,-1,-1]])*(branch**2).sum(axis=0)
                values[2]+=(repeat**2).sum(axis=0)
                values[3]+=(back[:64]**2).sum(axis=0)
                values[4]+=np.array([s==a for a in [1,1,-1,-1]])*(back[:64]**2).sum(axis=0)
            overlap=0 if test==4 else 1+b-b*b
            want=(F(1),(1+D)/2,1-(1-D/2)*b*b,1-D*(1-D)*(2-overlap))
            want=want+(want[-1]-(1-D)**2/2,)
            if overlap>=0:
                bins=classical(D,F(overlap)/2)
                need(abs(bins[1].sum()-float(want[1]))<1e-12 and
                     abs(bins[:,1].sum()-float(want[3]))<1e-12 and
                     abs(bins[1,1]-float(want[4]))<1e-12,'classical joint table')
            need(np.max(abs(values-np.array(want,float)[:,None]))<2e-12,'direct echo')
            for seed in range(4):
                table[seed,tick,test]=want
    return table


def compare(table,lines):
    rows=[[int(x) for x in v.split()[1:]] for v in lines if v.startswith('ECHO ')]
    need(len(rows)==len(table)==72,'row count')
    maximum=F(0)
    for row,key in zip(rows,sorted(table)):
        need(tuple(row[:3])==key and len(row)==8,'key or field count')
        maximum=max(maximum,max(abs(x-y*1000000) for x,y in zip(row[3:],table[key])))
    need(maximum < 3,'3 ppm threshold')
    return maximum


if __name__=='__main__':
    need(len(sys.argv)<=2,'optional serial.log only')
    controls()
    table=full()
    fixture=['ECHO '+' '.join(map(str,(*key,*(round(1000000*x) for x in table[key]))))
             for key in sorted(table)]
    compare(table,fixture)
    for bad in [fixture[1:],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' 0']+fixture[1:]]:
        try:
            compare(table,bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        print('maximum absolute ppm',float(compare(table,Path(sys.argv[1]).read_text(
              errors='replace').splitlines())))
    print('PASS full 256D echo, 72 rows, 240 random instruments and adverse checks')
