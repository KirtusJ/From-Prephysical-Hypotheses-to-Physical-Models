"""All directed phases are labelled. Only rotation is quotiented. Python 3.10+."""
import json, math
from itertools import product
from collections import defaultdict, Counter
from pathlib import Path


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def matchings(n):
    # Reuse a vector until the caller requests the next matching.
    j = [-1]*n
    def rec(mask):
        if mask == 0:
            yield j
            return
        low = mask & -mask
        x = low.bit_length()-1
        tail = mask ^ low
        choices = tail
        while choices:
            other = choices & -choices
            y = other.bit_length()-1
            j[x],j[y] = y,x
            yield from rec(tail ^ other)
            choices ^= other
    yield from rec((1 << n)-1)


def passes(j, d):
    # Initial step is a matched pair. At each later step both endpoints
    # of each selected pair occur. A repeated endpoint persists to depth d.
    n = len(j)
    for start in range(n):
        if j[start] < start:
            continue
        frontier = [start, j[start]]
        for _ in range(1,d):
            seen = 0
            following = []
            for v in frontier:
                y = (v+1) & (n-1)
                if (seen >> y) & 1:
                    return False
                z = j[y]
                seen |= (1 << y) | (1 << z)
                following.extend((y,z))
            frontier = following
    return True


def orbit(j):
    n = len(j)
    return {tuple((j[(x+k)%n]-k)%n for x in range(n)) for k in range(n)}


def windows(marks,d):
    return {tuple(marks[(x+i)%len(marks)] for i in range(d)) for x in range(len(marks))}


def paths(j,x,k):
    for word in product((0,1),repeat=k):
        v=x
        for branch in word:
            v=(v+1)%len(j)
            if branch:
                v=j[v]
        yield v


def explicit(j,d):
    n=len(j)
    require(all(j[j[x]]==x and j[x]!=x for x in range(n)), 'pairing')
    require(all(sorted(paths(j,x,d))==list(range(n)) for x in range(n)), 'strings')
    h=[frozenset(paths(j,x,d-1)) for x in range(n)]
    marks=[int(h[(x+1)%n]==h[(j[x]+1)%n]) for x in range(n)]
    types=len(set(h))
    if types==2:
        require(len(windows(h,d))==n, 'two-row recovery')
    return dict(J=list(j), rotations=len(orbit(j)), row_types=types,
                row_windows=len(windows(h,d)), D=''.join(map(str,marks)),
                ones=sum(marks), addresses=len(windows(marks,d)))


def feedback(d):
    n=2**d
    classes=defaultdict(list)
    for g in range(1 << (n//2)):
        def bit(i):
            return (g >> i) & 1
        w=0
        cycle=[]
        while w not in cycle:
            cycle.append(w)
            w=((w*2)%n) | ((w//(n//2)) ^ bit(w%(n//2)))
        if len(cycle)!=n:
            continue
        require(w==0,'full cycle')
        j=tuple(cycle.index(w^1) for w in cycle)
        rep=min(orbit(j))
        classes[rep].append(g)
        data=explicit(j,d)
        marks=[int(bit(w%(n//2))==bit((w^1)%(n//2))) for w in cycle]
        require(data['D']==''.join(map(str,marks)), 'feedback identity')
        if d>=3:
            require(g.bit_count()%2==1 and sum(marks)%8==4,'parity')
    return classes


def census(d):
    n=2**d
    passed=set()
    tested=0
    for j in matchings(n):
        tested+=1
        if passes(j,d):
            require(tuple(j) not in passed,'duplicate survivor')
            passed.add(tuple(j))
    require(tested==math.prod(range(1,n,2)), 'denominator')
    reps=sorted({min(orbit(j)) for j in passed})
    require(set().union(*(orbit(j) for j in reps))==passed, 'rotation closure')
    f=feedback(d)
    rows=[dict(**explicit(j,d),feedback=f.get(j,[])) for j in reps]
    require(set(f)=={tuple(row['J']) for row in rows if row['row_types']==2},'representation')
    require(sum(map(len,f.values()))==2**(n//2-d),'cycle count')
    print('depth',d,'tested',tested,'passed',len(passed),'classes',len(reps),
          'feedback classes',len(f),'(types,addresses)',sorted(Counter(
              (r['row_types'],r['addresses']) for r in rows).items()),flush=True)
    return dict(d=d, tested=tested, passing=len(passed),classes=len(rows),
                cycles=sum(map(len,f.values())),feedback_classes=len(f),representatives=rows)


if __name__=='__main__':
    results=[census(d) for d in (2,3,4)]
    Path('census.json').write_text(json.dumps(results,indent=2)+'\n')
