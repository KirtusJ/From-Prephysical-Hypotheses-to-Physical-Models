"""One-dimensional intersection counts. Python 3.10+."""
from pathlib import Path
from math import gcd
from itertools import product
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def audit(p, L):
    k, R = p//2, p+2
    total = quiet = pos = neg = unit = alias = cycles = 0
    for word in product((0,1), repeat=L):
        b = sum(word)
        a = L-b
        orbit = p if (a%p or b%p) else 1
        active = (a%p)*(b%p) != 0
        drifts = []
        if b%p:
            # At a fixed y the addresses at the selected row are a
            # translation of those for y=0. For each zero occurrence,
            # solve for its unique sweep with row coordinate zero.
            j = x = 0
            hits = []
            for bit in word:
                if bit:
                    j += 1
                else:
                    sweep = (-j*pow(b,-1,p)) % p
                    hits.append((x+sweep*a)%p)
                    x += 1
            for offset in range(p):
                v = sum((u+offset)%p < k for u in hits)
                drifts.append(k*a-p*v)
        else:
            # Vertical displacement vanishes; each active position
            # sweeps the entire row or has no horizontal steps.
            drifts = [0]*p
        need(all((w != 0) == active for w in drifts), 'classification')
        need(sum(drifts) == 0, 'ensemble')
        for w in drifts:
            count = L*R*p
            total += count
            quiet += (w == 0)*count
            pos += (w > 0)*count
            neg += (w < 0)*count
            unit += (abs(w) == 1)*count
            alias += (w != 0 and w%R == 0)*count
            cycles += (p//orbit)*gcd(w,R)
    return [p,L,total,quiet,pos,neg,unit,alias,cycles]


def raw():
    for p in (3,5,7):
        for L in range(1,p+2):
            yield audit(p,L)


def attacks():
    for p in (3,5,7):
        # Any possible zero address can be selected by changing the
        # starting offset for the alternating word. Unit weights fail.
        for weights in product((-1,0,1), repeat=p):
            if sum(weights) == 0:
                need(0 in weights, 'zero-free balanced unit table')
        need(audit(p,3)[6] > 0, 'sharp one-step residual')
        # Peak kick is minimal in the congruent nonzero residue design.
        need(min(max(t,p-t) for t in range(1,p)) == (p+1)//2, 'peak')


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('DIAL ')]
    need(rows==list(raw()) and len(rows)==18,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['DIAL '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 18 exact rows')

if __name__ == '__main__':
    attacks()
    replay()
    print('PASS', sum(r[2] for r in raw()), 'states,', sum(r[-1] for r in raw()),
          'cycles,', sum(r[-2] for r in raw()), 'states on wrapped moving cycles')
