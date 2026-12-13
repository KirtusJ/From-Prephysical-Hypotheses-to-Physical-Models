"""Trace-level replay for the wheel alarm. Python 3.10+."""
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


from itertools import permutations, product

# Alarm as partial transitions. Missing entries fire BEFORE the transition.
quiet = ({0:0, 1:1, 2:2}, {0:0, 1:2}, {0:1, 2:0})


def sweep(q):
    possible = 0
    for rule in product(permutations(range(q)), repeat=3):
        safe = set()
        for order in permutations(range(3)):
            s = 0
            for i in range(q*3):
                a = order[i%3]
                safe.add((s, a))
                s = rule[a][s]
        reach = {0}
        for _ in range(q):
            reach |= {row[s] for row in rule for s in reach}
        possible += len(safe) < 3*len(reach)
    return possible


def launches(turns, sign):
    pos = 0
    seq = []
    for x in turns*3:
        seq.append(sign*pos % 3)
        pos += x
    need(pos % 3 == 0, 'closure')
    return seq


def delays(seq, ideal):
    n = len(seq)
    armed = slow = silent = 0
    for j in range(n):
        for seed in range(3):
            s = seed
            for i in range(1, n+4):
                s = quiet[seq[(j+i-1)%n]].get(s)
                if s is None:
                    if seed == 0:
                        armed = max(armed, i)
                    slow = max(slow, i)
                    break
            else:
                need(ideal, 'rival escaped')
                silent += 1
    if ideal:
        need(silent == 2*n and armed == 0, 'ideal support')
    return armed, slow


@lru_cache(None)
def cases():
    need([sweep(q) for q in range(1, 4)] == [0, 0, 24], 'small automata')
    rows = []
    for d in (3, 4, 5):
        n = 1 << d
        for sign in (1, 2):
            _, dirty = delays(launches([1]*n, sign), True)
            ready = worst = count = 0
            for path in tours(d):
                seq = launches([1+w//(n//2)-w%2 for w in path], sign)
                a, b = delays(seq, False)
                ready = max(ready, a)
                worst = max(worst, b)
                count += 1
            rows.append([d, sign, count, count*9*n, count*6*n, ready, worst, dirty])
    return rows


def raw():
    return iter(cases())


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('ALARM ')]
    need(rows==list(raw()) and len(rows)==6,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['ALARM '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 6 exact rows')

if __name__ == '__main__':
    replay()
    print('PASS 1..3 state census and 6 delay rows', cases())
