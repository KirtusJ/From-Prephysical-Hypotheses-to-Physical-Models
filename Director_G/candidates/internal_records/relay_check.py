"""Gap, pulse and residue audit. Python 3.10+."""
import sys
from pathlib import Path
from functools import lru_cache
from fractions import Fraction
from math import gcd
from itertools import permutations, product


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def tours(d):
    # Edges of a binary overlap graph. Fix the all-zero edge first.
    n = 1 << d
    used = {0}
    route = [0]

    def visit(edge):
        if len(used) == n:
            if edge % (n//2) == 0:
                yield route[:]
            return
        for e in (edge*2 % n, edge*2 % n + 1):
            if e not in used:
                used.add(e)
                route.append(e)
                yield from visit(e)
                route.pop()
                used.remove(e)

    yield from visit(0)


def apath(seq, sign):
    wheel = 0
    readings = []
    for x in seq*3:
        readings.append(sign*wheel % 3)
        wheel = (wheel+x) % 3
    seen = set()
    for i in range(3):
        if i in seen:
            continue
        s = i
        events = []
        while s not in seen:
            seen.add(s)
            for c in readings:
                events.append(int((c, s) in {(1, 2), (2, 1)}))
                s = ((0, 1, 2), (0, 2, 1), (1, 2, 0))[c][s]
        yield events


def summarize(pulses, R, bound):
    h = sum(pulses)
    need(h > 0, 'never sounded')
    n = len(pulses)
    g = gcd(R, h)
    dark = [0]*g
    residue = 0
    for bit in pulses:
        residue = (residue+bit) % g
        dark[residue] += 1
    for off in dark:
        period = n*(R//g)
        active = Fraction(period-off, period)
        need(active >= Fraction(R-1,R-1+bound), 'duty floor')
        yield active


def adversary(R, B):
    # For all pairs of permutations and all ready states (up to
    # relabeling, ready=0), light every state outside the quiet orbit.
    # This dominates any allowed output for those dynamics.
    best = Fraction(0)
    for idle, hit in product(permutations(range(R)), repeat=2):
        dark = {0}
        x = idle[0]
        while x != 0:
            dark.add(x)
            x = idle[x]
        on = visits = 0
        while True:
            y = hit[x]
            while y != x:
                visits += 1
                on += y not in dark
                y = hit[y]
            visits += B
            for _ in range(B-1):
                x = idle[x]
            if x == 0:
                break
        best = max(best, Fraction(on, visits))
    need(best == Fraction(R-1, R-1+B), 'minimax')


@lru_cache(None)
def cases():
    for R, B in product(range(1,6), range(1,8)):
        adversary(R,B)
    rows = []
    for d, sign in product((3,4,5), (1,2)):
        duty = {r: [] for r in (3,5,11,67)}
        for w in tours(d):
            jump = [1+x//(1<<(d-1))-x%2 for x in w]
            for seq in apath(jump, sign):
                for r, samples in duty.items():
                    samples.extend(summarize(seq, r, 3*2**d+3))
        for r, samples in duty.items():
            low, high = min(samples), max(samples)
            different = sum(z != Fraction(r-1,r) for z in samples)
            rows.append([d, sign, r, len(samples), different, low.numerator,
                         low.denominator, high.numerator, high.denominator])
    return rows


def raw():
    return iter(cases())


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('RELAY ')]
    need(rows==list(raw()) and len(rows)==24,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['RELAY '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 24 exact rows')

if __name__ == '__main__':
    replay()
    print('PASS 35 minimax checks, 24 orbit summaries,', sum(v[3] for v in cases()), 'counter cycles')
