"""Finite tests for Periods.md. The local period argument is separate."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need, payload
from u30 import roots, dot
from u34 import VB, HB, R, C


def roots_with_two():
    out = []
    for sector, (cols,twist) in enumerate([(list(zip(*VB)),C),(HB,R)]):
        expected = (2,2,-2,-2) if sector == 0 else (2,-2,-2,2)
        seen = Counter()
        for r in roots():
            d2 = [dot(r[:5],t) for t in cols]
            need(all(x%2 == 0 for x in d2),'integral degrees')
            d = tuple(x//2 for x in d2)
            # Simultaneous ambient H^2 for d and d-2, using duality.
            def two(t):
                return -1 not in t and sum(x<0 for x in t)==2
            if not (two(d) and two([x-2 for x in d])):
                continue
            w = dot(r,twist)
            need(w%2 == 0 and d in (expected,tuple(-x for x in expected)), 'unexpected line')
            parity = w//2 % 2
            if sector:
                need(r[:2]+r[4:] == (0,)*6 and r[2]==r[3],'extra hidden roots')
            seen[d[0],parity] += 1
            out.append([0,sector,parity,*r,*d])
        need(seen == ({(2,0):3,(-2,0):3,(2,1):2,(-2,1):2} if not sector else
                      {(2,0):1,(-2,0):1}),'opposites')
    return sorted(out,key=lambda row:(row[3]%2,tuple(row[3:11]),row[1]))


def split_normals():
    g = [{(0,0):1,(2,2):-1},{(0,2):1,(2,0):-1}]
    contractions = []
    for m,n in product(range(2),repeat=2):
        block = []
        for a,b in product(range(2),repeat=2):
            c = sum(q*t*g[m].get((x,w),0)*g[n].get((y,z),0)
                    for (x,y),q in g[a].items() for (z,w),t in g[b].items())
            block.append(c)
        contractions.append([1,m,n,*block])
    need([r[3:] for r in contractions]==[[2,0,0,2],[0,-2,-2,0],[0,2,2,0],[-2,0,0,-2]],
         'reflattening')
    # The visible normals are signed multiples of opposite product axes.
    for s in (-1,1):
        xw,yz = (1,0,-s),(1,0,s)
        for i,j,k,l in product(range(3),repeat=4):
            a = g[0].get((i,j),0)+s*g[1].get((i,j),0)
            b = g[0].get((k,l),0)-s*g[1].get((k,l),0)
            need(a*b == xw[i]*xw[l]*yz[j]*yz[k],'factor identity')
    return contractions


def minor(table):
    # Fraction-free elimination with row permutations.
    rows = sorted({x for x,y in table})
    cols = sorted({y for x,y in table})
    need(len(rows)==len(cols)==8,'rank support')
    a = [[table.get((i,j),0) for j in cols] for i in rows]
    sign = prev = 1
    for k in range(7):
        pos = next((i for i in range(k,8) if a[i][k]),None)
        need(pos is not None,'singular')
        if pos!=k:
            a[k],a[pos]=a[pos],a[k]
            sign *= -1
        for i in range(k+1,8):
            for j in range(k+1,8):
                q,r = divmod(a[i][j]*a[k][k] - a[i][k]*a[k][j],prev)
                need(not r,'nonexact determinant')
                a[i][j] = q
        prev = a[k][k]
    return sign*a[-1][-1]


def family():
    digits = list(product(range(3),repeat=4))
    # Each of the three distinct nontrivial characters must occur evenly.
    system = [(x,y,z,w) for x,y,z,w in digits if
              all((x,y,z,w).count(i)%2 == 0 for i in range(3)) and
              3*x+y!=1 and 3*z+w!=3 and 3*x+w!=0 and 3*y+z!=4]
    need(len(system)==14,'dimension')
    h = Counter(sum(all(i!=j for i,j in zip(pos,mon)) for mon in system) for pos in digits)
    need(h=={1:7,2:28,3:27,4:17,6:2},'common zero')
    a,b,t = {},{},[]
    for i,(x,y,z,w) in enumerate(system):
        a[(x,y),(z,w)] = b[(x,w),(y,z)] = f = 1+2**i
        t.append([2,x,y,z,w,f])
    da,db=minor(a),minor(b)
    need((da,db)==(-100924523724375,-338946768110592),'minor')
    return t+[[3,*[h[i] for i in range(15)]],[4,da,db]]


def main():
    count = len(formal('PeriodPair','U42'))
    recorded = payload('U42_Period')
    rows = roots_with_two()+split_normals()+family()
    need(recorded==[' '.join(map(str,row)) for row in rows],'period evidence')
    print('PASS U42.',len(rows),'guest rows and',count,'recorded Lean declarations.')


if __name__ == '__main__':
    main()
