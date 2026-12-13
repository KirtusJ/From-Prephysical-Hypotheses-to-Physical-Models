"""Independent return count and timing attacks. Python 3.10+."""
from pathlib import Path
from math import gcd, lcm
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def raw():
    for P, a, b in ((3,5,7), (4,7,9), (5,7,8), (6,11,13), (7,9,10), (8,11,13)):
        need(lcm(P,a,b) == P*a*b, 'period')
        for independent in range(1+int(P<=5)):
            tests = cycles = pos = zero = alias = changes = 0
            mask = (1 << P)-1
            for h in range(1 << P):
                for g in (range(1 << P) if independent else (h,)):
                    rotated = (g >> 1) | ((g & 1) << (P-1))
                    K = ((h ^ rotated) & mask).bit_count()
                    orbits = 4*gcd(K, 3)
                    cycles += orbits
                    pos += orbits//2 if K else 0
                    zero += 0 if K else orbits
                    alias += K != 0 and K%3 == 0
                    changes += K
                    tests += 1
            yield [P,a,b,independent,tests,12*P*a*b*tests,cycles,pos,pos,zero,alias,changes]


def schedule(P, a, b, h, g, *, phase=0, offset=0, e=0, undo=True, subtract=True):
    # Two clock traversals restore arbitrary toggled bits even if the
    # repeated echo is removed. Work directly with the parity payload.
    ticks = 2*lcm(P,a,b)
    signed = movement = pairs = 0
    for t in range(ticks):
        x, y, s = t%a, (t+offset)%b, (phase+t)%P
        if x == y == 0:
            pairs += 1
            if subtract:
                signed -= e
                movement += e
        if x == y == 3:
            signed += e
            movement += e
        if x == 1 or (undo and x == 1+P):
            e ^= h >> s & 1
        if y == 2 or (undo and y == 2+P):
            e ^= g >> s & 1
    return signed, movement, pairs


def attacks():
    # Unknown initial parity reverses the winding, never its magnitude.
    for h in range(32):
        for g in range(32):
            K = sum((h >> s & 1) != (g >> ((s+1)%5) & 1) for s in range(5))
            for e in range(2):
                S, _, n = schedule(5,7,8,h,g,e=e)
                need((S,n) == ((1-2*e)*2*K,10), 'direct parity path')
    need(schedule(5,11,11,1,1,offset=1) == (0,0,0), 'misalignment')
    need(schedule(5,10,9,1,1)[0] == 0, 'source alias')
    need(schedule(5,7,8,0,0,e=1) == (0,20,10), 'idle rocking')
    need(schedule(5,7,8,0,0,e=1,subtract=False)[0] == 10, 'one comparison')
    # Each mark on a single carrier toggles its own sign if never undone.
    need(schedule(5,7,8,0,1,undo=False)[0] == 0, 'no echo')
    need(schedule(5,7,8,0,1)[0] == 2, 'with echo')
    need(schedule(5,7,8,0,7)[0] == 6, 'complete turns')
    # The R8 low factor, oldest bits 00010111 in the usual order.
    need(schedule(8,11,13,0b11101000,0b11101000)[0] == 8, 'low factor')


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('CURRENT ')]
    need(rows==list(raw()) and len(rows)==9,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['CURRENT '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 9 exact rows')

if __name__ == '__main__':
    attacks()
    replay()
    print('PASS', sum(r[4] for r in raw()), 'cases incl. overlapping sweeps,',
          sum(r[5] for r in raw()), 'states,', sum(r[6] for r in raw()), 'orbits')
