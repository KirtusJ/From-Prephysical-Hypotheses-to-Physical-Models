"""Semantic reference for the compiled gate test. Requires Python 3.10+."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def update(x, size, joined):
    taps = [0, 0, 1, 1, 1, 2, 1, 1, 14, 8]
    head, suffix = divmod(x, 2**(size-1))
    bit = (head + (x & taps[size]).bit_count() + (joined and suffix == 0)) % 2
    return suffix*2 + bit


def case(d, r, twist):
    words, ctx = 2**d, 2**r
    n = words * ctx
    masks = []
    for z in range(ctx):
        m = 0
        for _ in range(d):
            m = m*2 + z%2
            z = update(z, r, False)
        masks.append(m if twist else 0)
    nxt = []
    different = digest = 0
    for i in range(n):
        z, w = divmod(i, words)
        zp = update(z, r, False)
        wp = update(w ^ masks[z], d, True) ^ masks[zp]
        need(wp//2 == w%(words//2), 'shift')
        if z >= 2:
            different += wp != nxt[words+w] % words
        nxt.append(zp*words + wp)
        digest = (31*digest + nxt[-1]) % 1000003
    need(sorted(nxt) == list(range(n)), 'permutation')
    need(bool(different) == bool(twist and r > 1), 'context dependence')
    for start, size in ((0, words), (words, n-words)):
        x = start
        visits = set()
        while x not in visits:
            visits.add(x)
            x = nxt[x]
        need(x == start and len(visits) == size, 'cycle')
        need(all((v ^ 1) in visits for v in visits), 'context partners')
        need(all((v >= words) == bool(start) for v in visits), 'support')
        hist = Counter(v % words for v in visits)
        need(hist == {w: size//words for w in range(words)}, 'uniform counts')
    return [d, r, twist, words, n-words, 0, different, digest]


@lru_cache(None)
def cases():
    return [case(d, r, t) for d in range(3, 10) for r in range(1, 6) for t in (0, 1)]


def raw():
    return iter(cases())


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('SPARE ')]
    need(rows==list(raw()) and len(rows)==70,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['SPARE '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 70 exact rows')

if __name__ == '__main__':
    replay()
    print('PASS 70 maps,', sum(x[3]+x[4] for x in cases()), 'state transitions')
