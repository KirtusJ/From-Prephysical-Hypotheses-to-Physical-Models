"""Finite bulk selection and Janus check. Standard library, integer and rational arithmetic."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path
import sys


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def forward(q,n):
    x,y = q
    return y,x ^ y ^ (rot(y,n) | ((y>>1) | ((y&1)<<(n-1))))


def rot(x,n):
    return (x<<1)% (1<<n) | (x>>(n-1))


def mirror(x,n):
    return int(format(x,'0%db'%n)[::-1],2)


def seq(q,n,k):
    for _ in range(k):
        yield q[0]
        q = forward(q,n)


def groups(states,n,duration):
    # BFS on adjacent row pairs. Reverse the interval using its last two rows.
    seen = {}
    for u in states:
        if u in seen:
            continue
        bag = [u]
        seen[u] = u
        for q in bag:
            x,y = q
            r = q
            for _ in range(duration-2):
                r = forward(r,n)
            nxt = [(rot(x,n),rot(y,n)),(mirror(x,n),mirror(y,n)),r[::-1]]
            if not duration:
                nxt.append(forward(q,n))
            for t in nxt:
                if t not in seen:
                    seen[t] = u
                    bag.append(t)
                need(seen[t]==u,'orbit clash')
    need(set(seen)==set(states),'closure')
    size = Counter(seen.values())
    return len(size),{q:len(size)*size[v] for q,v in seen.items()}


def baseline():
    all6 = list(product(range(64),repeat=2))
    k,p = groups(all6,6,6)
    m,q = groups(all6,6,7)
    d,_ = groups(all6,6,0)
    tv = sum(abs(F(1,p[z])-F(1,q[z])) for z in all6)/2
    need((k,m,d,tv)==(237,240,47,F(39,395)),'bulk')
    # Exact failure of independence. Compare with actual marginals.
    counts = Counter()
    for u in all6:
        r = forward(u,6)[1]
        counts[r&3,(r>>3)&3] += F(1,p[u])
    px = sum(counts[0,j] for j in range(4))
    py = sum(counts[j,0] for j in range(4))
    need(counts[0,0]==F(56,711) and px*py!=counts[0,0],'dependent')
    print('bulk',k,m,d,tv,'p00',counts[0,0],'px*py',px*py)
    sparse = lambda x: not (x & rot(x,8))
    histories = {u:list(seq(u,8,10)) for u in product(range(256),repeat=2) if sparse(u[0])}
    sample = [u for u,v in histories.items() if sparse(v[-1])]
    c,inv = groups(sample,8,10)
    need((len(sample),c)==(3965,176),'Janus')
    out = []
    for unequal in (False,True):
        for idx in (1,5):
            table = Counter()
            for u in sample:
                v = histories[u]
                w = F(1,8*(inv[u] if unequal else len(sample)))
                for j in range(8):
                    x = ((v[3]*257)>>((j-1)%8))&7
                    table[x,(v[idx]>>j)&1] += w
            need(sum(table.values())==1,'probability')
            out.append(sum(max(table[x,0],table[x,1]) for x in range(8)))
    need(out==[F(182,305),F(2349,3965),F(1651,2816),F(421,704)],'sign reversal')
    print('Janus',len(sample),c,'past minus future',out[0]-out[1],out[2]-out[3])


def chars(x,y):
    return 2*x-1,2*y-1,(2*x-1)*(2*y-1)


@cache
def factor(a,b):
    x,y = chars(*a),chars(*b)
    z = sum(i*j for s,i in enumerate(x) for t,j in enumerate(y) if s!=t)
    need(z%2==0 and abs(z)<=6,'factor')
    return z//2


def tilt(q,n):
    z = [((q[0]>>j)&1,(q[1]>>j)&1) for j in range(n)]
    u = 0
    for _ in range(4):
        w = 1
        for j in range(0,n,4):
            if z[j]!=(1,1) or z[j+1]!=(1,1):
                w = 0
                break
            w *= factor(z[j+2],z[j+3])
        u += w
        z = z[1:]+z[:1]
    return u


@cache
def raw():
    rows = []
    for n in (4,8):
        law = {q:tilt(q,n) for q in product(range(1<<n),repeat=2)}
        scale = 8*3**(n//4)
        left,words = Counter(),Counter()
        pos = neg = peak = num = 0
        for q,t in law.items():
            x,y = q
            need(t==law[forward(q,n)]==law[y,x]==law[rot(x,n),rot(y,n)]
                 ==law[mirror(x,n),mirror(y,n)] and abs(t)<scale,'symmetries')
            if not t:
                continue
            left[x] += t
            words[tuple(r%(1<<(n-3)) for r in seq(q,n,12))] += t
            num += 1
            pos += max(0,t)
            neg += max(0,-t)
            if (x&y)%(1<<(n-2)) == (1<<(n-2))-1:
                peak += t
        need(all(v==0 for v in [*left.values(),*words.values()]),'visible')
        need(peak==scale//8 and law[(1<<n)-1,(1<<n)-1]==scale//2,'separation')
        mask = sum(1<<j for j in range(n) if j%4 in (2,3))
        need(sum(t for (x,y),t in law.items() if x&y&mask==mask)==peak,'scattered')
        need(pos==neg and pos+neg==4*18**(n//4),'absolute mass')
        rows.append([n,len(law),num,pos,neg,len(words),peak,0])
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('FILM ')]
    need(rows==list(raw()) and len(rows)==2,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['FILM '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 2 exact rows')

if __name__=='__main__':
    baseline()
    replay()
    print('PASS',raw())
