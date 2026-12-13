from functools import reduce
from math import sqrt, pi
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm


def need(ok,what):
    if not ok:
        raise ValueError(what)


def K(word):
    return reduce(np.kron,[pauli[i] for i in word])


pauli={'X':np.eye(2)[::-1],'Z':np.diag([1.,-1.]),
       'J':np.array([[0.,-1.],[1.,0.]]),'I':np.eye(2)}
I=np.eye(8)
A,B,F=map(K,['JXI','XIJ','XJI'])
Q=-K('JJI')
start=np.diag([.5,.5,0,0,0,0,0,0])


def dist(H):
    return abs(np.linalg.eigvalsh(H)).sum()/2


def check_state(rho):
    need(abs(np.trace(rho)-1)<1e-11 and np.linalg.norm(rho.T-rho)<1e-11
         and np.min(np.linalg.eigvalsh(rho))>-1e-12,'state')
    D=(rho-Q@rho@Q)/2
    local=[dist(np.trace(D.reshape((2,)*6),axis1=i,axis2=i+3).reshape(4,4))
           for i in range(3)]
    return dist(D),max(local)

from itertools import product
from collections import Counter
from fractions import Fraction as Fr

word='01011100'


def sigma(m,b):
    # If m=0 the proper part with a visible clue is BT, else AT.
    H=K('ZJJ' if m else 'JZJ')
    W=K('XIX' if m else 'IXX')
    return (I+H)@(I+(-1)**b*W)/8


def law(n,l):
    if l==0:
        return [tuple(int(word[(s+i)%8]) for i in range(n)) for s in range(8)]
    if l==1:
        return [(0,)*n,(1,)*n]
    if l==2:
        return [tuple(x[i//2] for i in range(n)) for x in product(range(2),repeat=(n+1)//2)]
    return list(product(range(2),repeat=n))


def tv(n,pat,l):
    obs=[i for i in range(n) if pat//3**i%3==i%2]
    h=Counter(tuple(x[i] for i in obs) for x in law(n,l))
    N=h.total()
    M=1<<len(obs)
    # Excess mass instead of absolute-value sum.
    d=sum(max(0,e*M-N) for e in h.values())
    return 2*d,Fr(d,N*M)


def patterns(n):
    if n<=6:
        return range(3**n)
    return [0,(3**n-1)//2,sum(3**i for i in range(1,n,2))]


def raw():
    for m,b in product(range(2),repeat=2):
        for i,row in enumerate(32*sigma(m,b)):
            yield [0,m,b,i]+list(map(int,row))
    for n in range(1,9):
        for pat in patterns(n):
            yield [1,n,pat]+[tv(n,pat,l)[0] for l in range(3)]
    for t in range(0,56,7):
        yield [2,t]+list(law(7,0)[t%8])


def same(a,b):
    need(np.max(abs(np.asarray(a)-np.asarray(b)))<3e-11,'matrix or distance')


def cut(r,i):
    return np.trace(r.reshape((2,)*6),axis1=i,axis2=3+i).reshape(4,4)


def direct():
    for m,b in product(range(2),repeat=2):
        p,r,s=[K(w) for w in (['IXJ','XIJ','JIX'] if m else ['XIJ','IXJ','IJX'])]
        V=I
        for X in [p,r if b==0 else p,r if b==0 else p,s]:
            V=expm(-pi/4*X)@V
        same(V@start@V.T,sigma(m,b))
    # The shared-sign comparison is different from independent signs.
    for n in (1,2,3):
        for l in range(4):
            h=law(n,l)
            terms=[[sigma(i%2,b) for i,b in enumerate(w)] for w in h]
            def average(f):
                return sum(reduce(np.kron,[f(i,s) for i,s in enumerate(row)])
                           for row in terms)/len(terms)
            base=lambda i,s:s
            deph=lambda i,s:(s+Q@s@Q)/2
            other=lambda i,s:Q@s@Q
            rho=average(base)
            same(dist(rho-average(deph)),1-2.**(-n))
            same(dist(rho-average(other))/2,.5)
            for pat in patterns(n):
                x=average(lambda i,s:cut(s,pat//3**i%3))
                y=average(lambda i,s:cut(deph(i,s),pat//3**i%3))
                same(dist(x-y),float(tv(n,pat,l)[1]))
                if l==1:
                    z=average(lambda i,s:cut(other(i,s),pat//3**i%3))
                    same(dist(x-z),0)
            for i in range(n):
                same(check_state(sum(row[i] for row in terms)/len(terms)),[.5,0])
    locked=sum(sigma(t%2,int(b)) for t,b in enumerate(word))/8
    same(check_state(locked)[1],1/8)


def blocks():
    need([''.join(word[(i+j)%8] for j in (0,2,4)) for i in range(8)]==
         "001,111,010,110,100,101,000,011".split(","),'stride')
    for n in range(1,17):
        walk=sum(3**i for i in range(1,n,2))
        for pat,k in ((walk,n),(0,(n+1)//2),((3**n-1)//2,n//2)):
            need(tv(n,pat,0)[1]==max(0,1-Fr(8,1<<k)),'R8')
            need(tv(n,pat,1)[1]==max(0,1-Fr(2,1<<k)),'reused')
            if k<n:
                need(tv(n,pat,2)[1]==0,'fixed')
    need(len({(7*a+j)%64 for a in range(8) for j in range(7)})==56,'disjoint')
    need(len({(7*a)%8 for a in range(8)})==8,'starts')
    # Consecutive seven-read runs use different addresses but known spacing.
    need(max(Counter((x,y) for x,y in zip(law(3,0),law(3,0)[-1:]+law(3,0)[:-1])).values())==1,'runs')


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('HIST ')]
    need(rows==list(raw()) and len(rows)==1138,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['HIST '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' 13']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 1138 exact rows')


if __name__=='__main__':
    direct()
    blocks()
    replay()
    print('PASS 4 preparations, 156 reduced histories, 12 whole histories, shared flip, locked phase, R8 runs, 4 damaged logs')
