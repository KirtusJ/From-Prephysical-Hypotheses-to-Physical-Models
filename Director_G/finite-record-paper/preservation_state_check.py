"""Independent floating-point state evolution for the marked-gradient experiment."""
from itertools import combinations
import math
import numpy as np


def fields(t):
    for j in range(1,t-1):
        i = t-j
        k = j*(i-1)
        for m in range(1,k+1):
            for sign in (-1,1):
                yield i-j, i-1, sign*math.pi*m/(2*(k+1))


def sector_and_register(t, marker, slope):
    # The time/site spanning tree sets all right and leftmost edge writes to zero.
    # A final edge merely permutes tag values within one measured vertex.
    edges = [(s,x) for s in range(2,t) for x in range(2-s,s,2)]
    schedules = np.arange(1 << len(edges))
    start = np.zeros((len(schedules),2),complex)
    start[:,0] = 1
    state = {(0,1):start}
    for s in range(1,t+1):
        updated = {}
        for (x,rail), tags in state.items():
            phase = np.exp(-1j*(slope*x+(math.pi/2 if x==marker else 0)))
            for move in (1,-1):
                vertex = (x+move,move)
                value = tags*(phase*(rail if move==-1 else 1)/math.sqrt(2))
                if move==-1 and (s,x-1) in edges:
                    write = (schedules >> edges.index((s,x-1))) & 1
                    value = np.where(write[:,None], value[:,::-1], value)
                if vertex in updated:
                    updated[vertex] += value
                else:
                    updated[vertex] = value
        state = updated
    return state


def subspaces(d):
    for rank in range(d+1):
        for pivots in combinations(range(d),rank):
            free = [(i,j) for i,p in enumerate(pivots) for j in range(p+1,d) if j not in pivots]
            for assignment in range(1<<len(free)):
                basis = [1<<p for p in pivots]
                for k,(i,j) in enumerate(free):
                    if assignment>>k&1:
                        basis[i] |= 1<<j
                span = [0]
                for v in basis:
                    span += [u^v for u in span]
                yield span


def check(t):
    d = (t-1)*(t-2)//2
    recorded, sectors = [], []
    for site, marker, slope in fields(t):
        state = sector_and_register(t,marker,slope)
        norm = sum((abs(v)**2).sum(axis=1) for v in state.values())
        assert np.max(abs(norm-1)) < 2e-13
        endpoint = [state[site,rail] for rail in (-1,1)]
        p = sum((abs(v)**2).sum(axis=1) for v in endpoint)
        plus = sum(abs(v[:,0]+v[:,1])**2 for v in endpoint)
        minus = sum(abs(v[:,0]-v[:,1])**2 for v in endpoint)
        assert np.max(abs(plus-p[0])) < 2e-13
        assert np.max(abs((plus+minus)/2-p)) < 2e-13
        recorded.append(p-p[0])
        sectors.append(minus-p[0])
    bound = math.sqrt(2)/(2**t)
    single = np.max(abs(np.array(recorded)),axis=0)
    assert single[0] == 0 and min(single[1:])+2e-13 >= bound
    print(t, len(single)-1, 'nonzero one-bit schedules; minimum maximum discrepancy',min(single[1:]))
    if t<=5:
        differences = np.array(sectors)
        worst = min(np.max(abs(differences[:,span].mean(axis=1)))
                    for span in subspaces(d) if len(span)>1)
        assert worst+2e-13 >= bound
        print(t,'all nontrivial subspaces; minimum maximum discrepancy',worst)


if __name__ == '__main__':
    for t in range(3,7):
        check(t)
