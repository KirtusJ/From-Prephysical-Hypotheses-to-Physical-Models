"""Return gaps from full permutation cycles, without forward launches."""
from functools import cache
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def update(w, law, x):
    row = [(x>>i)&1 for i in range(w)]
    out = 0
    for i, b in enumerate(row):
        l, r = row[i-1], row[(i+1)%w]
        v = b*(l!=r) if law else (b+l*r) % 2
        out += v<<i
    return out


def analyze(w, law):
    M = 2**w
    rules = [update(w, law, i) for i in range(M)]
    marks = []
    visited = bytearray(M*M)
    for point in range(M*M):
        if visited[point]:
            continue
        i = point
        size = 0
        where = []
        while not visited[i]:
            visited[i] = 1
            a, b = divmod(i, M)
            if not a:
                where.append(size)
            i = b*M+(a^rules[b])
            size += 1
        need(i==point, 'permutation')
        if not where:
            continue
        need(len(where)<=2 and (len(where)==1 or 2*(where[1]-where[0])==size),
             'zero spacing')
        marks += [(size//len(where),size)]*len(where)
    need(len(marks)==M, 'launches')
    weight = sum(g for g,_ in marks)
    need(weight <= M*M, 'return weight')
    return [[w,law,L,sum(g==L for g,_ in marks),sum(L%g==0 for g,_ in marks),
             sum(L%p==0 for _,p in marks),weight] for L in range(1,49)]


@cache
def raw():
    rows = [r for w in range(3,10) for law in (0,1) for r in analyze(w,law)]
    # F(x)=not x. Starting with 00 gives 001001... rather than constant zero.
    x = [0,0]
    for _ in range(10):
        x.append(x[-2]^(1-x[-1]))
    need(x == [0,0,1]*4, 'nonquiescent')
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('RIMS ')]
    need(rows==list(raw()) and len(rows)==672,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['RIMS '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 672 exact rows')


if __name__ == '__main__':
    replay()
    for law in (0,1):
        ans = [r[4] for r in raw() if r[0] == 8 and r[1] == law]
        print('width 8, law',law, 'first 12 counts',ans[:12],
              'largest',max(ans),'first seen at',ans.index(max(ans))+1)
    print('PASS 672 two-end counts, full cycle decompositions and 4 corruptions rejected')
