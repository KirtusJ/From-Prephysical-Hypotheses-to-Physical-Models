"""Independent counts using one-dimensional level sets. Python 3.10+."""
from itertools import product
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def raw():
    for p in (2, 3, 5, 7, 11):
        for L in range(2, p+2):
            blind = sharp = same = wrap = peak = 0
            for w in product((0,1), repeat=L):
                b = sum(w)
                a = L-b
                if not a or not b:
                    continue
                # The p repeats run once over each line bx-ay = const.
                need(a%p or b%p, 'nonzero displacement')
                n = [0]*p
                level = 0
                for v in w:
                    if v == 0:
                        n[level] += 1
                        level = (level+b)%p
                    else:
                        level = (level-a)%p
                need(level == 0, 'closed levels')
                curr = [n[(j-b)%p]-n[j] for j in range(p)]
                pos = p*sum(max(c,0) for c in curr)
                need((pos == 0) == (a == p or b == p), 'threshold')
                still = all(c%3 == 0 for c in curr)
                blind += pos == 0
                sharp += pos == p
                same += still
                wrap += bool(pos and still)
                peak = max(peak, pos)
            need(blind == (2*L if L > p else 0), 'count')
            yield [p,L,2**L-2,blind,sharp,same,wrap,peak]


def small():
    # All joint initial phases, addresses and rotor settings at p = 2.
    total = 0
    for L in (2,3):
        for w in product((0,1), repeat=L):
            states = set(product(range(L), range(2), range(2),
                                 product(range(3), repeat=4)))
            while states:
                seed = (t,x,y,r) = next(iter(states))
                curr = [0]*4
                while (t,x,y,r) in states:
                    states.remove((t,x,y,r))
                    total += 1
                    if w[t]:
                        y ^= 1
                    else:
                        k = 2*y+x
                        curr[k] -= 1
                        curr[k^1] += 1
                        u = list(r)
                        u[k] = (u[k]-1)%3
                        u[k^1] = (u[k^1]+1)%3
                        r = tuple(u)
                        x ^= 1
                    t = (t+1)%L
                need((t,x,y,r) == seed, 'full permutation')
                need(any(curr) == (sum(w)%2 == 1 and L == 2), 'orbit current')
    need(total == 10368, 'full width-two states')


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('FLOW ')]
    need(rows==list(raw()) and len(rows)==28,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['FLOW '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 28 exact rows')

if __name__ == '__main__':
    small()
    replay()
    data = list(raw())
    print('PASS 28 parameter pairs,',sum(r[2] for r in data),'mixed words,',
          sum(r[3] for r in data),'blind,',sum(r[6] for r in data),'hidden by wrap')
