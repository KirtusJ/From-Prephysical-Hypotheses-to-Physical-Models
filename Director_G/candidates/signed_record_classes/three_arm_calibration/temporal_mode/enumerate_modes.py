"""Independent array replay of the four-bin PCP-OS calculation."""
from itertools import product
import numpy as np


def check(test):
    if not test:
        raise ArithmeticError('mode enumeration')


DELAYS = [[1,1,1,1],[1,0,1,0],[0,1,1,1],[0,1,0,0],[4,1,2,1],[3,1,0,1]]


def main():
    cells = [(0,0)] + [(x,0) for x in range(-3,4) if x] + [(0,x) for x in range(-3,4) if x]
    raw = np.array(list(product(cells,repeat=4)),dtype=np.int32)
    waves = raw[(raw**2).sum(axis=(1,2))==12]
    flat = waves.reshape(-1,8)
    ix,iy = np.where((flat@flat.T)==-6)
    check(len(waves)==1280 and len(ix)>0)
    corr = np.array([(waves*np.roll(waves,-d,axis=1)).sum(axis=(1,2)) for d in range(4)]).T
    c = corr[ix]+corr[iy]
    check(np.all(c[:,0]==24))
    modes = (waves.sum(axis=1)**2).sum(axis=1)
    check(np.array_equal(c.sum(axis=1),modes[ix]+modes[iy]))
    print('TIME',len(waves),len(ix))
    for n,w in enumerate(DELAYS):
        total=sum(w)
        alt=w[0]-w[1]+w[2]-w[3]
        beta=max(alt,w[0]-w[2])
        limit=6*(3*total+beta)
        value=c@w
        check(max(value)<=limit)
        print('LAW',n,int(max(value)),limit,24*total,int((value==limit).sum()))


if __name__=='__main__':
    main()
