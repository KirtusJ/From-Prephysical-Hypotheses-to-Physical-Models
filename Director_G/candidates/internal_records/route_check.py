"""Independent path assembly for the two-route reader. Python 3.10+."""
import sys
from pathlib import Path
from functools import lru_cache
from collections import Counter


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def words(d):
    # Generate the linear sequence in oldest-first coordinates. Splice zero.
    samples = [0]*(d-1)+[1]
    for _ in range(2**d-1):
        samples.append(samples[-d] ^ samples[-(2 if d == 5 else 1)])
    need(samples[-d:] == samples[:d], 'wrap')
    seq = [(0,)*d]+[tuple(samples[i:i+d]) for i in range(2**d-1)]
    need(len(set(seq)) == len(seq), 'linear generator')
    return seq


def path(L, p, q, value):
    # Ordered arrivals up through the following launch, no tick interpreter.
    fork = L//2
    for v in range(1, fork+1):
        yield v, value
    if value:
        for v in range(L, L+p):
            yield v, 1
        for v in range(L, L+q):
            yield v, 0
    for v in range(fork+1, L):
        yield v, value
    yield 0, value


def one(seq, d, L, p, q):
    n = 2**d
    b = n//2
    N = n*(L+p)
    used = set()
    joint = Counter()
    rival = Counter()
    history = errors = wrong = hit = contact = other = 0
    for x, y in zip(seq, seq[1:]+seq[:1]):
        s, a = x[-1], x[0]
        need(y[-2] == s, 'transfer')
        visits = list(path(L, p, q, s))
        need(len(visits) == L+s*(p+q), 'length')
        contact += visits[L//2-1][1] != s
        other += visits[L//2-1][1] != a
        hit += any(v >= L for v, _ in visits)
        for v, m in visits:
            used.add((v, y[:-2], m, y[-1]))
            joint[y[-1], m] += 1
            rival[a, m] += 1
            history += s
            errors += s != m
            wrong += s != (m or v >= L)
    k = sum(joint.values())
    need(k == len(used) == b*(2*L+p+q), 'occupied set')
    need(history == b*(L+p+q) and N-k == b*(p-q) and errors == b*q, 'sharp')
    need(2*history-k == N-k+2*errors and wrong == 0, 'balanced vs biased')
    need(joint == rival and all(joint[0,m] == joint[1,m] for m in (0,1)), 'independence')
    need(other == b and contact == 0 and hit == (b if p else 0), 'switch')
    return [d, L, p, q, n, k, history, N-k, errors, wrong, hit, contact,
            other, rival[0,1]+rival[1,0], joint[0,1]+joint[1,0]]


@lru_cache(None)
def cases():
    return [one(words(d), d, L, p, q)
            for d in range(3, 8) for L in (4, 6, 9)
            for p in (0, 1, 2, 4, 9, 18) for q in range(p+1)]


def raw():
    return iter(cases())


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('ROUTE ')]
    need(rows==list(raw()) and len(rows)==600,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['ROUTE '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 600 exact rows')

if __name__ == '__main__':
    replay()
    print('PASS 600 sharp cases and', sum(row[5]+row[7] for row in cases()),
          'full states, including', sum(row[7] for row in cases()), 'off orbit')
