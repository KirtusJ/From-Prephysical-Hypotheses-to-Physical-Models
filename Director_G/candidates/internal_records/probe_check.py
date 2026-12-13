"""Tuple enumeration of the two boundary experiments and anonymous local decoder."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import log2
from pathlib import Path
import sys


def need(ok,why):
    if not ok:
        raise ValueError(why)


def sparse(v):
    return all(not(v[i] and v[i-1]) for i in range(len(v)))


def orbit(v):
    return {u[i:]+u[:i] for u in (v,v[::-1]) for i in range(len(v))}


def flow(a,b,q,D):
    x = [a,b]
    def local(l,c,r):
        if q==90:
            return (l+r)%2
        if q==22:
            return int(l+c+r==1)
        return (c+int(l+r>0))%2
    for t in range(1,D):
        v = x[-1]
        x.append(tuple((s+local(l,c,r))%2 for s,l,c,r in
                       zip(x[-2],v[-1:]+v[:-1],v,v[1:]+v[:1])))
    return x


def triple(v,i,r):
    u = tuple(v[(i+d)%len(v)] for d in range(-r,r+1))
    return min(u,u[::-1])


def pulse(x,j,i):
    if not x[j][i]:
        return 0
    a,b = [sum(triple(x[t],i,1)) for t in (j-1,j+1)]
    if {a,b}!={0,3}:
        return 0
    return 1 if b==3 else -1


def guarded(depth1,depth2,bit,first,second):
    """depth is the number of available successive temporal edges, capped at four.
    Depth gives no target bit. Return None for refusal, 0 for an inferred zero,
    and a sign for a positive with a designated side.
    """
    if sorted((depth1,depth2))!=[3,4]:
        return None
    if not bit or {sum(first),sum(second)}!={0,3}:
        return 0
    return -1 if sum(first)==3 else 1


def entropy(v):
    z = sum(v)
    return -sum(a/z*log2(a/z) for a in v if a)


def stats(t):
    events = list(map(sum,zip(*t.values())))
    h = entropy(events)
    cond = sum(sum(v)*entropy(v) for v in t.values())/sum(events)
    return sum(map(max,t.values())),max(events),1-cond/h if h else 0.


def cohort(n,q,mode):
    d = {8:9,13:29}[n]
    zero = (0,)*n
    words = list(product((0,1),repeat=n))
    G = list(filter(sparse,words))
    accepted = []
    for a in (G if mode==4 else [zero]):
        for b in (words if mode==4 else G):
            x = flow(a,b,q,d)
            if mode==4 and not sparse(x[-1]):
                continue
            if mode in (1,2,3) and (any(x[-1]) or not sparse(x[-2])):
                continue
            if mode==2 and not any(b):
                continue
            accepted.append(x)
    if mode!=3:
        return [(x,1) for x in accepted]
    key = lambda x:min(orbit(x[1])|orbit(x[-2]))
    orbits = Counter(map(key,accepted))
    need(sorted(orbits.values())==[1,26],'unmarked cases')
    return [(x,26//orbits[key(x)]) for x in accepted]


def take(n,q,mode,w,group):
    tabs = [defaultdict(lambda:[0,0]) for _ in range(2)]
    mass = yes = no = hit = miss = fp = fn = 0
    for x,m in group:
        mass+=m
        for i in range(n):
            pat = triple(x[3],i,w//2)
            for tab,t in zip(tabs,(1,5)):
                tab[pat][x[t][i]]+=m
            if n==13:
                need(pulse(x,3,i)==-x[1][i], 'seven observed bits')
                if w==9:
                    guess = pat==tuple(map(int,'001010101'))
                    fp+=m*(guess and not x[1][i])
                    fn+=m*(not guess and x[1][i])
                if w==3 and mode==1:
                    for t in range(1,29):
                        j = pulse(x,t,i)
                        # Only edge counts, current bit and two adjacent triples enter.
                        for sense in (1,-1):
                            a,b = (t,29-t) if sense==1 else (29-t,t)
                            out = guarded(min(a,4),min(b,4),x[t][i],
                                          triple(x[t-sense],i,1),triple(x[t+sense],i,1))
                            target = -sense*x[1][i] if t==3 else (
                                sense*x[28][i] if t==26 else None)
                            need(out==target,'guard')
                        if not j:
                            continue
                        right = (j<0)==(t<15)
                        yes+=right
                        no+=not right
                        if t in (3,26):
                            hit+=right
                            miss+=not right
    a,b,u = stats(tabs[0])
    c,d,v = stats(tabs[1])
    return [n,q,mode,w,mass,a,b,c,d,yes,no,hit,miss,fp,fn],(u,v)


@cache
def results():
    out = []
    for q in (54,22,90):
        for m in (0,1,4):
            out.append(take(8,q,m,3,cohort(8,q,m)))
    for m in range(4):
        group = cohort(13,54,m)
        for w in range(1,14,2):
            out.append(take(13,54,m,w,group))
    return out


def raw():
    return [row for row,_ in results()]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('PROBE ')]
    need(rows==list(raw()) and len(rows)==37,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['PROBE '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 37 exact rows')


if __name__ == '__main__':
    replay()
    for row,(u,v) in results():
        if row[3]==3 or (row[2]==1 and row[3]==9):
            print(row, round(u,7),round(v,7))
    print('PASS 37 rows, 4 corruptions rejected')
