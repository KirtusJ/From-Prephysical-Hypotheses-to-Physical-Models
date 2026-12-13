"""Rebuild the integer lift, check the Lean data, classify fixed windows and routes."""
from pathlib import Path
from functools import cache
from itertools import product
import re
import sys
from collections import Counter
base=((12,9,8,15,14,11,13,10,2,1,7,5,0,6,4,3),
(11,15,13,9,10,12,8,14,6,3,4,0,5,2,7,1),
(9,8,11,13,15,14,10,12,1,0,6,2,7,3,5,4))


def init():
    arrows = {(0,6),(1,6),(2,4)}
    return tuple(tuple((j,int((c,i) in arrows)-int((c,j) in arrows))
                       for i,j in enumerate(row)) for c,row in enumerate(base))


def follow(x,A):
    i,d = x
    j,e = A[i]
    return j,d+e


def comp(A,B):
    return tuple(follow(x,A) for x in B)


def transport(g,k):
    A,B,C = [g[(k+i)%3] for i in range(3)]
    def turn(X):
        z = list(X)
        for i in range(len(X)):
            p = (i,0)
            for _ in range(3):
                p = follow(p,X)
                if p[0]==i:
                    need(p[1]==0,'short loop has a nonzero shift')
                    z[i] = (i,0)
        return tuple(z)
    r,inv = turn(comp(A,B)),turn(comp(B,A))
    need(comp(r,inv)==tuple((i,0) for i in range(len(A))),'inverse router')
    h = list(g)
    h[(k+2)%3] = comp(r,comp(C,inv))
    return tuple(h)


def traverse(v,w,t=0,u=0,mobile=False):
    p = (u,0)
    for j,c in enumerate(w):
        p = follow(p,v[(t+(j if mobile else 0))%16][int(c)])
    return p


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def order(g,i):
    p = (i,0)
    for k in range(1,17):
        for c in (2,1,0):
            p = follow(p,g[c])
        if p[0]==i:
            return k,p[1]
    raise ValueError('no base return')


def faces(g):
    v = [sum(order_AB(g,j,k) for j in range(16)) for k in range(3)]
    need(all(x%2==0 for x in v),'face pairing')
    return tuple(x//2 for x in v)


def order_AB(g,i,c):
    p = (i,0)
    for _ in range(16):
        p = follow(follow(p,g[c-1]),g[c])
        if p[0]<i:
            return 0
        if p[0]==i:
            return 1
    raise ValueError('cycle')


def audit():
    g = init()
    frames = []
    packed = []
    for t in range(48):
        need(all(follow(x,row)==(i,0) for row in g for i,x in enumerate(row)),'inverse')
        need(all(-8<=d<8 for row in g for i,d in row),'range')
        packed.append(sum((i+16*(8+d))<<(128*c+8*k)
                          for c,row in enumerate(g) for k,(i,d) in enumerate(row)))
        counts = Counter(order(g,i) for i in range(16))
        need(counts=={(2,0):4,(6,2):6,(6,-2):6},'ordered product')
        if t%3==0:
            need(sum(faces(g))-8==(-2 if (t//3)%2 else 0),'Euler characteristic')
        frames.append(g)
        g = transport(g,t%3)
    need(g==frames[0],'lift closure')
    source = Path(__file__).with_name('SheetRoute.lean').read_text(encoding='utf8')
    need([int(x,16) for x in re.findall(r'0x[0-9a-f]+',source)]==packed,'Lean table')
    # A valid bipartite replacement with identical face counts and a different product
    pm = (8,10,9,12,15,14,11,13)
    alt = g[:2]+(tuple((x,0) for x in pm+tuple(pm.index(i) for i in range(8,16))),)
    need(faces(alt)==faces(g)==(1,4,3),'rival faces')
    need(all(order(alt,i)[0]==8 for i in range(16)),'rival spectrum')
    return frames


def film(tables,m,r,root,tracked):
    # First encounter across times is the ID. Ports are named colors.
    # Anonymous films clear the ID map at every frame.
    names = {}
    frames = []
    for g in tables:
        if not tracked:
            names = {}
        p = (root,0)
        q = [p]
        dist = {p:0}
        def adj(x):
            for row in g:
                i,d = follow(x,row)
                yield (i,d%m)
        for x in q:
            if dist[x]==r:
                continue
            for y in adj(x):
                if y not in dist:
                    dist[y] = dist[x]+1
                    q.append(y)
        for x in q:
            names.setdefault(x,len(names))
        frames.append(tuple((names[x],)+tuple(names[y] if y in dist else -1
                                                for y in adj(x)) for x in q))
    return frames

def fixed(frames):
    for tracked,radius in ((True,17),(False,18)):
        for i in range(16):
            for r in (radius-1,radius):
                eq = film(frames,9,r,i,tracked)==film(frames,10,r,i,tracked)
                need(eq==(r<radius),'first differing film')
    print("tracked 17, anonymous 18")


def radius_case(long):
    def matching(pairs):
        x = [-1]*24
        for a,b in pairs:
            need(x[a]==x[b]==-1 and a%2!=b%2,'matching')
            x[a],x[b] = b,a
        need(-1 not in x,'complete')
        return tuple((i,0) for i in x)
    a = [(i,i+1) for i in range(0,24,2)]
    b = [(i,(i+1)%16) for i in range(1,16,2)]+[(16,21),(17,18)]
    b += [(19,22),(20,23)] if long else [(19,20),(22,23)]
    c = [(0,1),(2,17),(3,4),(5,6),(7,8),(9,16),(10,11),(12,13),(14,15),
         (18,23),(19,22),(20,21)]
    return tuple(matching(x) for x in (a,b,c))


def radius():
    g,h = radius_case(False),radius_case(True)
    need(film([g],1,5,0,True)==film([h],1,5,0,True),'five')
    need(film([g],1,6,0,True)!=film([h],1,6,0,True),'six')
    for z,maxdist in [(g,3),(h,5)]:
        x = transport(z,0)[2][0]
        p = [(0,0)]
        dist = {p[0]:0}
        for j in p:
            for k in z:
                u = follow(j,k)
                if u not in dist:
                    p.append(u)
                    dist[u] = dist[j]+1
        need(len(p)==24 and dist[x]==maxdist,'updated neighbor')


def shortfall(v):
    need(film(v[:1],97,2,0,True)==film(v[:1],97,2,1,True)
         ==film(v[:1],97,2,2,True),'three roots')
    # All 3^8 half words, merging identical triples of endpoints.
    def half(times):
        d = {((0,0),(1,0),(2,0))}
        for t in times:
            d = {tuple(follow(j,row) for j in k) for k in d for row in v[t]}
        return d
    left = half(range(8))
    right = half(range(15,7,-1))
    need((len(left),len(right))==(717,722),'half words')
    for z in left:
        for dirs in product([1,-1],repeat=3):
            need(tuple((j,d+a) for (j,d),a in zip(z,dirs)) not in right,'common word')


@cache
def raw():
    radius()
    frames = audit()
    fixed(frames)
    v = frames[::3]
    shortfall(v)
    sums = Counter()
    for s in range(16):
        for u in range(16):
            yes = False
            for word in ('021021','102102'):
                i,d = traverse(v,word,s,u)
                if i==u:
                    need(d==0,'alias')
                    yes = True
            w = '0000000012110211' if yes else '0000000122201011'
            i,d = traverse(v,w,s,u,True)
            need(i==u and abs(d)==1,'unit stride')
            sums[yes,d] += 1
    need(sums=={(b,k):64 for b in (False,True) for k in (-1,1)},'balance')
    return [[m,16*m,128*m,64*m,256*m if m<=2 else 128*m,0 if m<=2 else 128*m,0]
            for m in range(1,13)]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('GEM ')]
    need(rows==list(raw()) and len(rows)==12,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['GEM '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 12 exact rows')

if __name__=='__main__':
    replay()
    print("PASS integer lift, 16 phases, all roots, route and restriction")
