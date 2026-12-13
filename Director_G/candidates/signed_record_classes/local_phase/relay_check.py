"""Python 3 standard library. Run with -IBO. Optionally pass the PCP-OS serial log."""
import sys
from collections import deque
from fractions import Fraction as Q
from pathlib import Path

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def graph(n):
    # A fresh pair of outer terminals. Each branch shares just its middle vertex.
    edges = []
    def add(i, j):
        require(i != j, 'loop')
        edges.append((min(i,j),max(i,j)))
    def cell(k, i, j):
        nonlocal count
        if not k:
            add(i,j)
            return []
        interior = []
        for _ in range(2):
            a,m,b = range(count, count+3)
            count += 3
            add(i,a)
            add(b,j)
            interior += [a] + cell(k-1,a,m) + [m] + cell(k-1,m,b) + [b]
        return interior
    count = 2
    order = [0] + cell(n,0,1) + [1]
    require(len(edges) == len(set(edges)) == (7*4**n-4)//3, 'edge set')
    require(sorted(order) == list(range(2*4**n)), 'order')
    neighbors = [set() for _ in order]
    for a,b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    d = [-1]*count
    d[0] = 0
    todo = deque([0])
    while todo:
        i = todo.popleft()
        for j in neighbors[i]:
            if d[j] == -1:
                d[j] = d[i]+1
                todo.append(j)
    require(d[1] == 3*2**n-2 and min(d) == 0,'distance')
    seen = set()
    cut = width = 0
    for i in order:
        cut += len(neighbors[i]) - 2*len(neighbors[i] & seen)
        width = max(width,cut)
        seen.add(i)
    delta = max(map(len,neighbors))
    require(width <= 1+2*n and delta <= 4 and cut == 0,'geometry')
    return edges, (count,len(edges),d[1],delta,width)

def renorm(t,c):
    return 2*(t*c)**2/(1+(t*c)**4)

def ring(n,edges):
    # Full Gibbs law at t=9/10. Check every weight and single-site transition.
    def spin(s,i):
        return 1-2*((s>>i)&1)
    w = [19**sum(spin(s,i)==spin(s,j) for i,j in edges) for s in range(1<<n)]
    z = sum(w)
    for s in range(1<<n):
        for i in range(n):
            k = sum(spin(s,i)==spin(s,a+b-i) for a,b in edges if i in (a,b))
            j = s ^ (1<<i)
            require(w[s]*19**(2-k) == w[j]*19**k, 'balance')
    c = Q(sum(v*spin(s,0)*spin(s,1) for s,v in enumerate(w)),z)
    t = Q(9,10)
    require(c == renorm(t,t),'eight-site reduction')
    require(c > t**4,'single chain')
    print('ring agreement', (1+c)/2, float((1+c)/2))

def transient():
    # Pair correlations close under the heat bath on a cycle, so only four
    # numbers need evolution. Lower and upper rounding in units of 2^-100.
    scale = 1 << 100
    lo = [scale,0,0,0,0]
    hi = lo.copy()
    def step(v,up):
        return [scale]+[(1086*v[k]+180*(v[k-1]+v[k+1 if k<4 else 3])+up)//1448
                       for k in range(1,5)]
    rows = {}
    for n in range(8193):
        if n < 4:
            require(lo[4] == hi[4] == 0,'signal before contact')
        if n == 4:
            require(lo[4] > 0,'missing first signal')
        if not n & (n-1):
            rows[n] = (Q(scale+lo[4],2*scale), Q(scale+hi[4],2*scale))
        lo,hi = step(lo,0),step(hi,1447)
    exact = (1+renorm(Q(9,10),Q(9,10)))/2
    require(0 < exact-rows[8192][0] < Q(1,10**24),'late transient')
    return rows

def check_file(log,rows):
    data = Path(log).read_text(encoding='utf8',errors='replace').splitlines()
    given = [tuple(map(int,r.split()[1:])) for r in data if r.startswith('RELAY ')]
    require([r[0] for r in given] == list(rows),'missing, extra or reordered row')
    for n,l,h,lost in given:
        a,b = rows[n]
        require(0 <= lost <= 256*n and 0 <= h-l <= 2, 'loss or width')
        require(l <= 10**6*a <= 10**6*b <= h, f'bad interval at {n}')
    print('all',len(rows),'transient enclosures checked')

if __name__ == '__main__':
    for n in range(8):
        edges, stats = graph(n)
        if n == 1:
            ring(8,edges)
        print(n,*stats)
    rows = transient()
    for n,(lo,hi) in rows.items():
        print(n,format(float(lo),'.10f'),float(hi-lo))
    if len(sys.argv)>1:
        check_file(sys.argv[1], rows)
    for t in [.85,.875,.88,.9]:
        c = t
        print('t',t)
        for n in range(21):
            if n in (1,4,10,20):
                print(n, format(c,'.9g'),format(t**(3*2**n-2),'.9g'))
            c = renorm(t,c)
