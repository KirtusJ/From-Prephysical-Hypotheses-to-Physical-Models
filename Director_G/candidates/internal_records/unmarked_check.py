"""Rebuild the integer graph, the trace ranks and exact first-square counts."""
from pathlib import Path
from functools import cache
import sys


def need(x,msg):
    if not x:
        raise ValueError(msg)


def graph():
    rows = []
    for c,targets in enumerate(((12,9,8,15,14,11,13,10),
                                (11,15,13,9,10,12,8,14),
                                (9,8,11,13,15,14,10,12))):
        row = [None]*16
        for i,j in enumerate(targets):
            d = int(i==(4 if c==2 else 6))
            row[i],row[j] = (j,d),(i,-d)
        rows.append(row)
    return rows


def walk(g,v,w):
    i,d = v
    for c in w:
        i,s = g[int(c)][i]
        d += s
    return i,d


def change(g,t):
    a,b,c = (t%3,(t+1)%3,(t+2)%3)
    def route(x):
        y = x
        for _ in range(3):
            y = walk(g,y,[b,a])
            if x[0]==y[0]:
                need(x==y,'short-loop alias')
                return x
        return walk(g,x,[b,a])
    row = [None]*16
    for i in range(16):
        u,d = route((i,0))
        v,e = route(g[c][i])
        need(row[u] is None,'router collision')
        row[u] = (v,e-d)
    g[c] = row


def skeleton():
    g = graph()
    hist = {}
    for t in range(48):
        if not t%3:
            for i in range(16):
                p = (i,0)
                a,b = (walk(g,p,w) for w in ('021021','120102'))
                need(all(u!=i or d==0 for u,d in (a,b)),'selector alias')
                test = p in (a,b)
                w = '10210202' if test else '02021021'
                f,r = walk(g,p,w),walk(g,p,w[::-1])
                need({f,r}=={(i,1),(i,-1)},'sheet neighbors')
                key = test,f[1]
                hist[key] = hist.get(key,0)+1
        change(g,t)
    need(g==graph() and len(hist)==4 and set(hist.values())=={64},'period or balance')


def rank(m,p):
    # Columns are images of the basis from the closed form, not time evolution.
    piv = {}
    for s in (0,1):
        for j in range(m):
            x = [int((t-s)%m==j)+int((s-t)%m==j) for t in range(1,m+1)]
            for i in range(m):
                if x[i]%p:
                    if i not in piv:
                        piv[i] = [(b*pow(x[i],-1,p))%p for b in x]
                        break
                    x = [(b-x[i]*c)%p for b,c in zip(x,piv[i])]
    return len(piv)


def decisions(m,q):
    # Add each square to the excluded set by signed partitions of the m symbols.
    parts = {tuple(range(m)):1}
    counts = []
    for d in range(1,m+1):
        old = list(parts.items())
        first = 0
        for labels,mu in old:
            for j in range(d):
                a,b = sorted((labels[j],labels[(j+d)%m]))
                if a!=b:
                    labels = tuple(a if k==b else k for k in labels)
            first += mu*q**len(set(labels))
            parts[labels] = parts.get(labels,0)-mu
        parts = {l:v for l,v in parts.items() if v}
        counts.append(first)
    need(not parts and sum(counts)==q**m and min(counts)>=0,'partition')
    return counts


@cache
def raw():
    skeleton()
    rows = []
    for m in range(1,13):
        r,b = rank(m,3),rank(m,2)
        need((r,b)==(m,m-(2 if m%2==0 else 1)),'rank')
        counts = decisions(m,3)
        miss = 3**m-counts[-1]
        need(9*miss<=4*3**m,'square error')
        rows.append([m,128*m,b,r,3**m,miss,
                     sum(i*x for i,x in enumerate(counts,1)),0])
    return rows
def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('WAVE ')]
    need(rows==list(raw()) and len(rows)==12,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['WAVE '+' '.join(map(str,row)) for row in raw()]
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
    print("PASS integer skeleton, independent ranks and signed partitions through 12 sheets")
