"""Replay the 25 rotations by summing basis paths, plus exact noisy votes."""
from itertools import product
from pathlib import Path
from fractions import Fraction as F
import sys


def require(result, reason):
    if not result:
        raise ValueError(reason)


def rotate(n, i, t):
    # Output (basis index, sign, additional inverse sqrt(2) powers).
    # Positive turn of angle n*pi/4. Enumerate using octant entries.
    cos = [1, 1, 0, -1, -1, -1, 0, 1]
    if cos[n % 8]:
        yield i, cos[n % 8], n % 2
    if cos[(2-n) % 8]:
        yield i ^ t, cos[(2-n) % 8] * (-1 if i & t else 1), n % 2


def expand(paths, control, target, angle):
    for i, s, e in paths:
        n = angle if control == 0 or i & control else 0
        for j, sign, exponent in rotate(n, i, target):
            yield j, s*sign, e+exponent


def matrix(drop):
    # Read from left to right. Middle targets use controls c,b,b XOR c,
    # a,a XOR c,a XOR b,a XOR b XOR c. Undo the signed data moves.
    pre = [(2,8,-2), (4,8,-2), (0,2,1), (0,4,1)]
    mid = [(2,1,1), (4,1,1), (4,2,2), (2,1,-1), (4,2,-2),
           (8,1,1), (8,2,2), (2,1,-1), (8,2,-2),
           (8,4,2), (4,1,-1), (8,4,-2),
           (4,2,2), (8,2,2), (2,1,1), (8,2,-2), (4,2,-2)]
    gates = pre + mid + [(c,t,-a) for c,t,a in reversed(pre)]
    out = {}
    for col in range(16):
        paths = [(col, 1, 0)]
        for j, (c,t,a) in enumerate(gates, 1):
            if j != drop:
                paths = list(expand(paths,c,t,a))
        for row, s, e in paths:
            # Store the rational and sqrt(2) coefficients in units of 1/64.
            addr = row, col, e % 2
            out[addr] = out.get(addr,0) + s * (1 << (6 - (e+1)//2))
    return {(r,c): (out.get((r,c,0),0),out.get((r,c,1),0))
            for r,c in product(range(16),repeat=2)}


def target(i,j):
    # O = I + (Z1 Z2 Z3 - I) (I + J1 J2 - J2 J3 + J1 J3)/4.
    # Sign for J on a computational bit is + at zero, - at one.
    v = 64*int(i == j)
    if (i >> 1).bit_count() % 2:
        for flips, sign in ((0,1), (12,1), (6,-1), (10,1)):
            if j ^ flips == i:
                v -= 32 * sign * (-1)**((j & flips).bit_count())
    return v, 0


def replay():
    results = []
    for skip in range(26):
        m = matrix(skip)
        bad = sum(m[i,j] != target(i,j) for i,j in m)
        off = sum((i^j)&1 and m[i,j] != (0,0) for i,j in m)
        nonid = sum(m[i,j] != m[i+1,j+1] for i,j in m if (i|j)&1 == 0)
        require((bad == 0) == (skip == 0), 'missing gate')
        results.append((skip,bad,off,nonid))
    return results


def crossings():
    # Condition on the three hub signs, then on the three independent flips.
    signs = list(product([-1,1],repeat=3))
    def biased(h):
        total = 0
        for noise in signs:
            if sum(x*y for x,y in zip(noise,h)) > 0:
                total += 19**noise.count(1)
        return total
    require(sorted(map(biased, signs)) == [58]+[742]*3+[7258]*3+[7942], 'vote')
    for eta, want in [(F(-1,5),(51,20)), (F(0),(26,26)), (F(1,10),(18,29))]:
        def first(sign):
            branches = []
            for a,b,c in signs:
                prob = (1+eta*(a*b+a*c+b*c))/8
                branches.append((prob,biased((a,b,sign*c))))
            require(sum(p for p,_ in branches) == 1, 'law')
            return next(k for k in range(2,100) if
                        sum(p*(w**k+(8000-w)**k) for p,w in branches)
                        > 7600**k + 400**k)
        result = first(1),first(-1)
        require(result == want,'crossing')
        print('correlation, ordinary and signed first wins',eta,*result)
    # At each hub class w, sum the two equal accepted outcomes at two readers.
    accepts = [(19**3,1)] + [(19**2,19)]*3
    keep = sum((a+b)**2 for a,b in accepts)
    ok = sum(a*a+b*b for a,b in accepts)
    print('retained and conditional agreement',F(keep,4*8000**2),F(ok,keep))


if __name__ == '__main__':
    require(len(sys.argv) <= 2, 'optional path to serial.log')
    series = replay()
    if len(sys.argv)==2:
        lines = Path(sys.argv[1]).read_text(errors='replace').splitlines()
        got = [tuple(map(int,x.split()[1:])) for x in lines if x.startswith('TURN ')]
        require(got == series, 'guest')
        print('26 guest rows matched')
    crossings()
    print('PASS exact 16x16 target and all 25 single omissions')
