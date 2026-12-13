"""Alternating positive response. Independent permutation and cycle oracle."""
from functools import cache
from itertools import permutations, product
from math import factorial, gcd
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def parts(f):
    left = set(range(len(f)))
    while left:
        a = left.pop()
        orbit = {a}
        x = f[a]
        while x != a:
            left.remove(x)
            orbit.add(x)
            x = f[x]
        yield orbit


def exhaustive(q, r):
    pure = {}
    for f in permutations(range(q)):
        pure[f] = set().union(*(c for c in parts(f) if min(c) < r))
    hits = [0, 0]
    for a, b in product(pure, repeat=2):
        joint = pure[a] | pure[b]
        low = [1, 1]
        for block in parts([b[i] for i in a]):
            after = {a[i] for i in block}
            for k, on in enumerate((len(block-joint)+len(after-joint),
                                    len(block-pure[a])+len(after-pure[b]))):
                gap = q*on - (2*q-2*r-2+k)*len(block)
                low[k] = min(low[k], gap)
        for k, g in enumerate(low):
            need(g <= 0, 'upper ceiling')
            hits[k] += int(g == 0)
    need(min(hits) > 0, 'missing optimizer')
    return [factorial(q)**2] + hits


@cache
def raw():
    rows = []
    for q in range(2, 21):
        for r in range(1, q):
            a = list(range(r)) + list(range(r+1, q)) + [r]
            b = list(range(1, r+1)) + [0] + list(range(r+1, q))
            need(len(list(parts([b[x] for x in a]))) == 1, 'pair orbit')
            for h, f in enumerate((a, b)):
                need(all(max(c) <= r-1+h for c in parts(f) if min(c) < r),
                     'constant control')
            # Powered blocks with coprime exponents still give a full orbit.
            def power(f, n):
                v = list(range(q))
                for _ in range(n):
                    v = [f[x] for x in v]
                return v
            aa, bb = power(a, q-r), power(b, r+1)
            need(aa == bb == list(range(q)), 'silent mixed word')
            A, B = power(a, 2*(q-r)+1), power(b, r)
            need(len(list(parts([B[i] for i in A]))) == 1, 'powered pair')
            # No trip around the rotor is inferred from the final position.
            rows.append([q, r] + (exhaustive(q, r) if q <= 5 else [0]*3)
                        + [gcd(3, 2*q-2*r-2+k) for k in range(2)])
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('SWITCH ')]
    need(rows==list(raw()) and len(rows)==190,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['SWITCH '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 190 exact rows')


if __name__ == '__main__':
    replay()
    print('PASS', sum(r[2] for r in raw()), 'permutation-pair tests, 190 examples, 4 corruptions rejected')
