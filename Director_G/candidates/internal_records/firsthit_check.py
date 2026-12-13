"""Integer first-detection path amplitudes and adverse tests."""
from functools import cache
from math import pi, sin, cos, prod
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def power(c, s, n):
    a, b = 1, 0
    for _ in range(n):
        a, b = c*a - s*b, s*a + c*b
    return a, b


def gaps(T, mask):
    points = [0] + [i for i in range(1, T) if mask & (1 << (i-1))] + [T]
    return [b-a for a, b in zip(points, points[1:])]


@cache
def raw():
    rows = []
    for c, s, d in ((4, 3, 5), (12, 5, 13), (40, 9, 41)):
        for T in range(1, 8):
            for mask in range(1 << (T-1)):
                seq = gaps(T, mask)
                tags = []
                t, u = 0, 1
                for k in seq:
                    t += k
                    a, b = power(c, s, k)
                    x, y = power(c, s, T-t)
                    # y-axis at first hit, then unobserved rotation of that branch.
                    tags.append((-u*b*y, u*b*x))
                    u *= a
                vector = [u, 0] + [v for p in reversed(tags) for v in p]
                need(sum(v*v for v in vector) == d**(2*T), 'norm')
                rows.append([c, s, d, T, mask, len(seq), d**T] + vector)
    return rows


def costs():
    checks = 0
    for n in range(2, 12):
        t = pi/(2*n)
        for T in range(1, 13):
            cases = [gaps(T, m) for m in range(1 << (T-1))]
            for limit in range(1, min(n, T)+1):
                packed = cos(limit*t)**(2*(T//limit))*cos((T % limit)*t)**2
                best = min(prod(cos(k*t)**2 for k in w) for w in cases if max(w) <= limit)
                need(abs(best-packed) < 1e-13, 'spacing optimum')
                checks += 1
    # Counterexample past the capacity of a two-slot first-detection store.
    # At each check the reader flips, hence the controlled age sequence.
    age = 0
    path = []
    for signal in (1, 0, 1):
        age = ((age+1) % 3) if signal else (age % 2 + 1 if age else 0)
        path.append(age)
    need(path == [1, 2, 0], 'wrap')
    print('schedules', checks, 'wrap', path)
    n = 16
    t = pi/(2*n)
    print('pure peak', sin(t)**2, 'pure if every contact retained', 1-cos(t)**(4*n))
    print('alternating', [(b, 1-cos(b*t)**(2*(n//b))) for b in (1, 2, 4, 8, 16)])


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('HIT ')]
    need(rows==list(raw()) and len(rows)==381,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['HIT '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 381 exact rows')


if __name__ == '__main__':
    replay()
    costs()
    print('PASS 381 joint amplitude vectors, 4 damaged logs rejected')
