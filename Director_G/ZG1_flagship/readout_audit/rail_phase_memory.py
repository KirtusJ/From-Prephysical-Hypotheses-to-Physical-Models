"""Eight-tick ZG1 history pairs with independently refreshed rail phase signs."""
from collections import defaultdict
from itertools import product
from math import comb
import numpy as np


def return_polynomial(ticks):
    by_rail = defaultdict(list)
    for bits in product((0,1), repeat=ticks):
        x = phase = mask = last = 0
        for b in bits:
            phase += -x + 4*last*b  # integer power of exp(i pi/4)
            mask = 2*mask+b
            x += 1-2*b
            last = b
        if x == 0:
            by_rail[last].append((phase,mask))
    # Real part of each root of unity in basis (1,sqrt(2)), scaled by two.
    roots = ((2,0),(0,1),(0,0),(0,-1),(-2,0),(0,-1),(0,0),(0,1))
    coeffs = [[0,0] for _ in range(ticks+1)]
    for histories in by_rail.values():
        for a,m in histories:
            for b,n in histories:
                r,s = roots[(a-b)%8]
                degree = (m^n).bit_count()
                coeffs[degree][0] += r
                coeffs[degree][1] += s
    return coeffs


if __name__ == "__main__":
    cs = return_polynomial(8)
    if any(s or r%2 for r,s in cs):
        raise ValueError(cs)
    integer = [r//2 for r,s in cs]
    if integer[0] != comb(8,4) or sum(integer) != 226:
        raise ValueError(integer)
    print("ascending coefficients over 256:",integer)
    # Separate check by averaging wave evolutions for entire noise strings.
    x=np.arange(-9,10)
    phase=np.exp(-1j*np.pi*x/4)
    returns={}
    for signs in product((-1,1),repeat=8):
        wave=np.zeros((2,len(x)),complex)
        wave[0,9]=1
        for sign in signs:
            a,b=phase*wave
            wave=np.array([np.roll(a+b,1),sign*np.roll(a-b,-1)])/np.sqrt(2)
        returns[signs]=sum(abs(wave[:,9])**2)
    for visibility in (0,.5,1):
        p=(1+visibility)/2
        fresh=sum(value*p**seq.count(1)*(1-p)**seq.count(-1) for seq,value in returns.items())
        held=p*returns[(1,)*8]+(1-p)*returns[(-1,)*8]
        predicted=sum(c*visibility**i for i,c in enumerate(integer))/256
        if max(abs(fresh-predicted),abs(held-226/256))>1e-12:
            raise ArithmeticError((visibility,fresh,held))
        print(f"one-step coherence={visibility:g}, refreshed={fresh:.9f}, held={held:.9f}")
