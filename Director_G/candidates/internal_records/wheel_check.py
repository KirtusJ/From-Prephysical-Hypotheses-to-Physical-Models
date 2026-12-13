"""Enumerate tours, without a feedback table or tick interpreter. Python 3.10+."""
import sys
from pathlib import Path
from functools import lru_cache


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


def sharp(d):
    # Reserve the cycle of k weight-one vertices, then splice an
    # Euler tour of the residual graph after traversing that cycle.
    k, n = d-1, 1 << d
    reserve = [(2 << i) | (i == k-1) for i in range(k)]
    remaining = set(range(n)).difference(reserve)
    stack, out = [reserve[-1]], []
    while stack:
        e = stack[-1]*2 % n
        if e not in remaining:
            e += 1
        if e in remaining:
            remaining.remove(e)
            stack.append(e)
        else:
            out.append(stack.pop())
    need(not remaining and out[-1] == reserve[-1], 'Euler tour')
    path = reserve + out[-2::-1]
    need(len(path) == len(set(path)) == n, 'coverage')
    need(all(a % (n//2) == b//2 for a, b in zip(path, path[1:]+path[:1])), 'shift')
    need(all(t//(n//2) == t%2 for t in path[:k]), 'sharp prefix')
    need(path[k]//(n//2) != path[k]%2, 'must break')


@lru_cache(None)
def census():
    for d in range(3, 17):
        sharp(d)
    rows = []
    for d in (3, 4, 5):
        n = 2**d
        bins = [0]*(d+1)
        total = 0
        for path in tours(d):
            total += 1
            step = [(1 + w//(n//2) - w%2) % 3 for w in path]
            need(sum(step) == n and sum(step)%3, 'full wheel')
            # Under any renaming, acceptable equals a constant nonzero turn
            # over the observed increments. Three starting colors per word.
            for j, direction in enumerate(step):
                for t in range(d):
                    if direction == 0 or step[(j+t)%n] != direction:
                        bins[t+1] += 3
                        break
                else:
                    raise ValueError('undetected rival')
        need(sum(bins) == 3*n*total and bins[d] > 0, 'coverage and sharpness')
        rows.append([d, total, sum(bins)] + bins[1:])
    return rows


def raw():
    return iter(census())


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('WHEEL ')]
    need(rows==list(raw()) and len(rows)==3,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['WHEEL '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 3 exact rows')

if __name__ == '__main__':
    replay()
    print('PASS all starts, sharp examples d=3..16', census())
