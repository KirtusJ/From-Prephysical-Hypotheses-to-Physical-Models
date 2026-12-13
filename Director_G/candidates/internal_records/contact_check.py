"""Calibrated branch traces and sharp indistinguishability. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from math import gcd
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def row(p, a, c):
    traces = Counter()
    known = {}
    last = 0
    for h in range(1 << p):
        ticks = memory = bits = 0
        first = {}
        for t in range(2*p):
            s = ticks % p
            first.setdefault(s, t+1)
            memory ^= (h >> s) & 1
            bits = 2*bits + memory
            ticks += c if memory else a
        v = len(first)
        traces[bits] += 1
        known[bits] = v
        if v == p:
            last = max(last, max(first.values()))
    need(all(n == 1 << (p-known[k]) for k, n in traces.items()), 'extension count')
    # Shortest phase path from 0 to -a, followed by the closing a edge.
    dist = {0: 0}
    queue = [0]
    for x in queue:
        for y in ((x+a)%p, (x+c)%p):
            if y not in dist:
                queue.append(y)
                dist[y] = dist[x]+1
    bound = dist[(-a)%p]+1
    need(min(known.values()) == bound, 'worst orbit')
    all_known = max(traces.values()) == 1
    need(all_known == (gcd(p, a) == 1 and c in (0, a)), 'universal')
    if all_known:
        need(last == (p if c == a else 2*p-1), 'sharp horizon')
    return [p, a, c, bound, max(traces.values()), len(traces),
            sum(n == 1 for n in traces.values()), last]


def pulse(c):
    # L=6. Simulate a single marked phase in physical ticks.
    ticks = m = correct = long_trips = fresh = 0
    while True:
        hit = int(ticks%5 == 0)
        m ^= hit
        elapsed = c if m else 6
        long_trips += m
        fresh += m*hit
        correct += elapsed*(hit == m)
        ticks += elapsed
        if ticks%5 == 0 and m == 0:
            return ticks, correct, fresh, long_trips


@lru_cache(None)
def cases():
    need(pulse(25) == (55, 49, 1, 1), 'tuned')
    need(pulse(24) == (150, 48, 1, 5), 'detuned')
    return [row(p, a, c) for p in range(2, 12) for a in range(p) for c in range(p)]


def raw():
    return iter(cases())


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('CONTACT ')]
    need(rows==list(raw()) and len(rows)==505,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['CONTACT '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 505 exact rows')

if __name__ == '__main__':
    replay()
    print('PASS', sum(1 << r[0] for r in cases()), 'pattern and duration cases,',
          sum(r[4] == 1 for r in cases()), 'universally identifying designs')
