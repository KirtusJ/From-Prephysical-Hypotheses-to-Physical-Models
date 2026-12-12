"""Reversed S3 echo in all 6^4 group coordinates, with a pointer on occupation."""
from itertools import product
import numpy as np
from scipy.linalg import block_diag, expm
from check_clock import fermion_hop, gauge_color

def run():
    groups = list(product(range(2), range(3)))
    signs = np.array([(-1)**a for a,b in groups])
    spectator_sign = np.prod(np.array(list(product(signs, repeat=3))), axis=1)
    loop = (np.repeat(signs, 16)[:,None] * spectator_sign).astype(float)
    hop = block_diag(*[sum(fermion_hop(l,2+r,gauge_color(a,b)[l,r])
                          for l,r in product(range(2),repeat=2)) for a,b in groups])
    pulse = expm(-1j*np.pi/4*hop)
    electric = np.eye(6)-np.kron([[0,1],[1,0]],np.ones((3,3))/3)
    count = np.array([(n&3).bit_count() for n in range(16)])
    mark = np.tile(count==2,6)
    middle = np.kron(expm(-1j*np.pi/2*electric),np.diag((-1j)**count))
    echo = pulse.conj().T @ middle @ pulse
    sea = np.zeros((96,216))
    sea[12::16,:] = 1/36
    initial_sign = sea*loop
    for fringe in (1,-1,1j):
        coherent = (sea + fringe*initial_sign)/np.sqrt(2)
        midway = echo @ coherent
        assert abs(np.sum(abs(midway)**2*loop)) < 2e-12
        for x,y in [(1,0),(.6,.8),(0,1),(-.6,.8),(-1,0)]:
            def positive(initial):
                mid = echo @ initial
                # Conditional normalized pointer: (1,0) for n<2, (x,y) for n=2.
                first = echo.conj().T @ (mid*np.where(mark,x,1)[:,None])
                second = echo.conj().T @ (mid*(mark*y)[:,None])
                weights = abs(first)**2 + abs(second)**2
                assert abs(weights.sum()-1) < 2e-12
                return weights[loop==1].sum()
            value = positive(coherent)
            assert abs(value-(1+fringe.real*x)/2)<2e-12
            mixed = (positive(sea)+positive(initial_sign))/2
            assert abs(mixed-.5)<2e-12
            print(fringe,x,round(value,10),round(mixed,10))

if __name__ == "__main__":
    run()
