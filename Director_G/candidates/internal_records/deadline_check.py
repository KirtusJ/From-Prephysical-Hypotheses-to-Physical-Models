"""Compute stopping distributions by equality constraints on periodic words."""
from pathlib import Path
from functools import cache
from fractions import Fraction
from bisect import bisect_right
import sys


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def extra(q,d):
    # Integer powers avoid logs near a change of interval.
    if d==1:
        return 2
    def order(n):
        return bisect_right([q**i for i in range(n.bit_length()+1)],n)-1
    k = order(d)
    return min(d,6+k+2*order(k+1))


def count(q,m,cuts):
    # Number of length-m inputs satisfying every listed prefix test.
    adj = [set() for i in range(m)]
    for d in cuts:
        for j in range(extra(q,d)):
            a,b = j%m,(j+d)%m
            adj[a].add(b)
            adj[b].add(a)
    roots,seen = 0,set()
    for i in range(m):
        if i not in seen:
            roots += 1
            stack = [i]
            seen.add(i)
            while stack:
                for k in adj[stack.pop()]:
                    if k not in seen:
                        stack.append(k)
                        seen.add(k)
    return q**roots


def firsts(q,m):
    f = [0]*(m+2)
    for d in range(1,m+1):
        need(count(q,m,[d])==(q**m if d==m else
             q if m==2 else q**(m-extra(q,d))),'individual comparison probability')
        for mask in range(1<<(d-1)):
            cuts = [d]+[i+1 for i in range(d-1) if (mask>>i)&1]
            f[d] += (-1)**(len(cuts)-1)*count(q,m,cuts)
    need(sum(f)==q**m and min(f)>=0,'first-stop partition')
    return f


def budgets(q):
    sq = Fraction(1,q**2)
    bound = sq+Fraction(1,q*(q-1))-Fraction(1,q**3)+Fraction(q-1,q**5)
    need(bound<Fraction(1,q+1),'risk bound')
    prev = 0
    for d in list(range(1,500))+[q**j+k for j in range(7,32) for k in (-1,0,1)]:
        r = extra(q,d)
        need(d+r>prev and 2<=r<=max(d,2),'deadline order')
        prev = d+r
    need(sum((Fraction(1,q**extra(q,d)) for d in range(1,500)),
             Fraction(0))<=Fraction(1,q),'prefix budget')


@cache
def raw():
    for q in range(3,31):
        budgets(q)
    rows = []
    for q,n in [(3,12),(4,8),(5,8),(7,6)]:
        for m in range(1,n+1):
            f = firsts(q,m)
            total = q**m
            miss = total-f[m]
            correct = q*f[1] if m==1 else (q+1)*f[m]+(f[1] if m==2 else 0)
            loss = (q+1)*total-correct
            need((q*miss==total)==(m==2) and q*miss<=total,'one-sided')
            need((loss==total)==(m<=2) and loss<=total,'randomized')
            reads = sum((d+extra(q,d))*f[d] for d in range(1,m+1))
            rows.append([q,m,m+extra(q,m),total,miss,loss,reads,f[1],f[2]])
    return rows
def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('STOP ')]
    need(rows==list(raw()) and len(rows)==34,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['STOP '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 34 exact rows')
if __name__=='__main__':
    replay()
    print('PASS 34 stopping laws, single-test counts, risk and deadline checks')
