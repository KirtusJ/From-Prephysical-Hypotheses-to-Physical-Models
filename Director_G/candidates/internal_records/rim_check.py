"""Independent graph construction and finite checks. Python standard library."""
from collections import deque
from functools import cache
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def adj(n, L, mask):
    edges = {(i,j):(set(),set()) for i in range(n) for j in range(L+1)}
    def link(v,w,c):
        edges[v][c].add(w)
        edges[w][c].add(v)
    for i,j in edges:
        if j:
            link((i,j-1),(i,j),1)
        link((i,j),((i+1)%n,L-j if mask>>i&1 else j),0)
    return edges


def parts(edges, color, keep):
    left = set(keep)
    result = []
    while left:
        start = left.pop()
        nodes = {start}
        todo = [start]
        for v in todo:
            for w in edges[v][color] & left:
                left.remove(w)
                nodes.add(w)
                todo.append(w)
        result.append(nodes)
    return result


def view(edges, start, r):
    found = {start}
    front = {start}
    for _ in range(r):
        front = set().union(*(bag for v in front for bag in edges[v])) - found
        found.update(front)
    return found


def audit(n,L,twist):
    e = adj(n,L,twist)
    boundary = {x for x in e if len(e[x][1])==1}
    need(len(parts(e,0,boundary)) == (1 if twist else 2), 'rim count')
    need(len(parts(e,1,e)) == n, 'fibers')
    # Generate the decoration by a second-order recurrence.
    a = [0]*n
    b = [1,0,1] + [0]*(n-3)
    X = [a,b]
    for _ in range(1,L):
        a,b = b,[a[i]^b[i]^(b[i-1]&b[(i+1)%n]) for i in range(n)]
        X.append(b)
    need(X==X[::-1] and not any(X[-1]), 'two blanks')
    val = {(i,j):X[j][i] for i,j in e}
    for v,(s,t) in e.items():
        need(len(s)==2 and len(t) in (1,2) and not s&t, 'degree')
        for a in s:
            for b in t:
                need(len(e[a][1]&e[b][0])==1, 'alternating square')
        if len(t)==2:
            need(sum(val[u] for u in t)%2 == (val[v]^int(all(val[u] for u in s))),
                 'field')
    # Carry a chosen rim through all horizontal edges. Reaching the
    # opposite endpoint of its original path contradicts a common height.
    h = {(0,0):0,(0,L):L}
    q = deque(h)
    consistent = True
    while q:
        v = q.popleft()
        for u in e[v][0]:
            if u in h:
                consistent &= h[u] == h[v]
            else:
                h[u]=h[v]
                q.append(u)
    need(consistent == (not twist), 'endpoint holonomy')
    vol = 0
    for v in e:
        ball = view(e,v,n//2-1)
        vol += len(ball)
        x,y = v
        need(len(ball)==sum(1+2*(n//2-1-abs(y-j)) for j in range(L+1)
                            if abs(y-j) < n//2), 'volume')
    v = (0,0)
    close = view(e,v,n//2)
    rim = parts(e,0,boundary & close)
    need(any(len(c)==n and all(e[u][0]<=c for u in c) for c in rim)==(not twist),
         'cutoff')
    return vol


@cache
def raw():
    rows = []
    for n in range(5,29):
        for L in (6,12):
            count = 0
            if n<=12:
                for m in range(1<<n):
                    e = adj(n,1,m)
                    count += len(parts(e,0,e))==1
                need(count==1<<(n-1), 'odd masks')
            volume = audit(n,L,0)
            need(volume == audit(n,L,1<<(n-1)), 'seam')
            rows.append([n,L,n*(L+1),volume,n//2,count])
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('RIM ')]
    need(rows==list(raw()) and len(rows)==48,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['RIM '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 48 exact rows')


if __name__ == '__main__':
    replay()
    print('PASS 48 pairs,', sum(a[2] for a in raw()), 'root comparisons, 4 corruptions rejected')
