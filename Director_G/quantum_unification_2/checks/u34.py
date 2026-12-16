"""Exact arithmetic for the three simultaneous deformations in Extensions.md."""
from fractions import Fraction
from itertools import product, combinations
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need, payload
from u30 import roots, dot, add, single, VISIBLE, HIDDEN

# Degree matrices have undoubled coordinates. Each H lists four columns.
VB = [(-1,-1,0,2),(-1,-1,2,0),(0,1,-1,0),(0,1,0,-1),(2,0,-1,-1)]
HB = [(0,0,1,1,2),(1,1,-1,-1,-2),(-1,0,-2,0,1),(0,-1,2,0,-1)]
T = (0,1,-1,1,0,-1,1,1)
R = (0,0,0,0,0,1,-1,0)
C = (0,)*6+(1,1)
ZERO = (0,)*8
AR = ({12:1,13:1,45:1,51:2},{14:1,23:1,53:1,54:1})
A = (0,0,-1,0)
B = (1,-2,0,0)


def label(y):
    if y[0]%2:
        return ''.join('+' if x>0 else '-' for x in y)
    return ''.join(('+' if x>0 else '-')+str(i+1) for i,x in enumerate(y) if x)


def neg(t):
    return tuple(-x for x in t)


def mul(z,r):
    return tuple(z*x for x in r)


def deg(y,h):
    c = [dot(y,v) for v in h]
    need(all(z%2==0 for z in c),'root degrees')
    return mul(Fraction(1,2),c)


def invariant(l,swap):
    # On O(k), use the monomials 0,...,k or Laurent representatives k+1,...,-1.
    # For total degree zero the factors of i cancel. Use the swap determinant.
    l = tuple(int(x) for x in l)
    need(sum(l)==0 and sum(x<0 for x in l)==1 and min(l)<-1,'ambient H1')
    need(sum(x>=2 for x in l)<3,'restriction injection')
    bases = [range(k+1) if k>=0 else range(k+1,0) for k in l]
    n = 0
    for t in product(*bases):
        if sum(t)%2:
            continue
        j = add(l,neg(t))
        if j>t or (j==t and swap==1):
            n += 1
    return n


def has_second(l):
    return -1 not in l and sum(x<0 for x in l)==2


def eliminate(z):
    v = {}
    pivots = []
    for i,t in enumerate(z):
        w = tuple(map(Fraction,t))
        for k,(y,_) in v.items():
            w = add(w,mul(-w[k],y))
        if any(w):
            j = next(k for k,x in enumerate(w) if x)
            v[j]=(mul(1/w[j],w),i)
            pivots.append(w[j])
    return len(v),prod(pivots)


def span(z,rr):
    rank = len(z)
    g = tuple(tuple(Fraction(dot(x,y),4) for y in z) for x in z)
    r,d = eliminate(g)
    need(r==rank and d.denominator==1 and d>0,'independent positive Gram')
    # The leading minors of a positive definite matrix are nonzero.
    return int(d),[y for y in rr if eliminate(z+[y])[0]==rank]


def closure(z,rr):
    # Grow only by one more generator. Jacobi reduces arbitrary words to these.
    u = {x:1 for x in z}
    active = list(u)
    while active:
        y = active.pop()
        for x in z:
            a = add(x,y)
            need(a!=ZERO,'nonpositive subsystem')
            if a in rr:
                if a in u:
                    need(u[a]==u[y]+1,'height')
                else:
                    active.append(a)
                    u[a]=u[y]+1
    need(all(add(x,y) in u and u[add(x,y)]==u[x]+u[y]
             for x,y in combinations(u,2) if add(x,y) in rr),'bracket closure')
    return u

def phase(v,h,y):
    # Use the 16 restrictions for each involution directly.
    cols = [a+b for a,b in zip(v,h,strict=True)]
    need(all(z==0 for z in map(sum,zip(*cols,strict=True))),'column sum')
    need(all(dot(x,w)==(12 if i==j else -4)
             for i,x in enumerate(cols) for j,w in enumerate(cols)),'Gram')
    for x in [*v,*h,C,y]:
        single(mul(2,x))
    def f(t):
        return sum(dot(r,r)%4!=0 for p in product(range(2),repeat=4)
                   for r in [add(sumvec(cols,p),t)])
    return f(ZERO+ZERO),f(C+y),f(C+y)


def sumvec(z,w):
    return tuple(dot(t,w) for t in zip(*z,strict=True))


def checks():
    rr = set(roots())
    labels = {label(y):y for y in rr}
    need(len(labels)==240,'roots')
    specs = [
        (A,T,'-1+2 -3-5 +---+++- +-+-+--+',[3,1,2,2]),
        (A,R,'-1+2 +-----+- +---++-+ +-+-+-+-',[3,1,2,1]),
        (B,R,'-1-5 ------++ +----+-- ++--++++ ++++----',[3,3,3,5,5])]
    rows = []
    for m,(x,y,names,w) in enumerate(specs):
        b = int(x==B)
        v = [p+(0,)*3 for p in zip(*(VB if b else VISIBLE),strict=True)]
        h = [p+(0,)*3 for p in (HB if b else HIDDEN)]
        need(phase(v,h,y)==(0,0,0) and phase(v,h,ZERO)==(0,16,16),'descent')
        if b:
            need(phase(v,h,T)==(0,8,8) and phase(v,h,(0,0,1,-1,0,0,0,0))==(0,0,0),'wrong lift')
        r0 = [t for t in rr if not any(deg(t,h)) and dot(t,y)%4==0]
        inc = [0]*8
        for (src,dst),strength in [(divmod(k,10),j) for k,j in AR[b].items()]:
            inc[src-1]-=strength
            inc[dst-1]+=strength
        need(add(inc,sumvec(v,x))==ZERO,'visible')
        delta = [-12-2*sum(dot(v[j],v[k]) for j,k in combinations(range(4),2)
                           if i not in (j,k)) for i in range(4)]
        need(delta==[-2+4*(i==2-b) for i in range(4)],'FI vector')
        z = [labels[j] for j in names.split()]
        u = [1,1,1,2,2] if b else w
        need(sumvec(z,w)==mul(-2,sumvec(h,x)),'hidden')
        need(mul(2,sumvec(z,u))==sumvec(h,delta),'hidden numerical displacement')
        det,sub = span(z,rr)
        need(all(any(deg(t,h)) for t in sub),'unexpected centralizer root')
        g = closure(z,rr)
        need(not any(has_second(deg(t,h)) for t in g),'ambient obstruction slot')
        brackets = sum(add(s,t) in rr for s,t in combinations(z,2))
        for j,t in enumerate(z):
            l = deg(t,h)
            parity = dot(t,y)//2%2
            count = invariant(l,parity)
            need(count>0 and w[j]>0 and u[j]>0,'positive directions')
            rows.append([1,m,j,*l,parity,count,w[j],u[j]])
        rows.append([2,m,det,brackets,len(g),max(g.values()),0,len(sub),0,len(r0)])
        if m==0:
            # Positive roots and leading moment balance do not imply
            # ambient second-cohomology vanishing.
            wrong = [labels[s] for s in '+2+3 ----++-- -++++-++ ++----++'.split()]
            need(sumvec(wrong,[1,3,1,2])==sumvec(z,w),'control balance')
            need(all(invariant(deg(t,h),dot(t,R)//2%2)>0 for t in wrong),'control H1')
            need([label(a) for a in closure(wrong,rr) if has_second(deg(a,h))]==['-1+5'],
                 'second control')
            need(any(not any(deg(t,h)) for t in span(z+[r0[0]],rr)[1]),'zero control')
    return rows


def main():
    count = len(formal('RootExtension','U34'))
    recorded = payload('U34_Roots')
    rows = checks()
    need(recorded==[' '.join(map(str,row)) for row in rows],'root evidence')
    print('PASS U34.',len(rows),'guest rows and',count,'recorded Lean declarations.')


if __name__ == '__main__':
    main()
