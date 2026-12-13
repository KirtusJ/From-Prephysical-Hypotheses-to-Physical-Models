"""Circuit discrimination by relative signs. Standard Python, optional native output."""
import sys
from itertools import combinations, product
from fractions import Fraction as Q
from pathlib import Path

def need(x,tag):
    if not x:
        raise ArithmeticError(tag)

E=list(combinations(range(4),2))
def law(kind):
    if kind>=2:
        return list(range(8))
    return [4*z+2*y+x for x,y,z in product(range(2),repeat=3)
            if (z if x else y)==kind]

def signbit(w,e):
    a,b=E[e]
    return (((w<<1)>>a)^((w<<1)>>b))&1

def table(kind,first,yes,no):
    a=law(kind)
    t=[0]*4
    for w in a:
        b=signbit(w,first)
        t[2*b+signbit(w,no if b else yes)]+=1024//len(a)
    return tuple(t)

def tv(u,v):
    return Q(sum(abs(a-b) for a,b in zip(u,v)),2048)

def rows():
    return [(kind,x,y,*table(kind,x,y,y))
            for kind,x,y in product(range(4),range(6),range(6))]

def check(data):
    given=[tuple(map(int,r.split()[1:])) for r in data.splitlines() if r.startswith('WIRE ')]
    need(given==rows(),'native parity histograms')

def compare():
    fixed=[]
    adaptive=[]
    for x,y,z in product(range(6),repeat=3):
        d=tv(table(0,x,y,z),table(1,x,y,z))
        if y==z:
            fixed.append(d)
        adaptive.append(d)
        need(table(2,x,y,z)==table(3,x,y,z),'invisible coordinate')
    need(max(fixed)==Q(1,2) and max(adaptive)==1,'separation')
    need(tv(table(0,0,1,2),table(1,0,1,2))==1,'address')
    print('fixed',len(fixed),max(fixed),'adaptive',len(adaptive),max(adaptive))
    print('adaptive histograms',table(0,0,1,2),table(1,0,1,2))

def partitions(n,g,m=1):
    if g==1:
        if n>=m:
            yield (n,)
        return
    for i in range(m,n//g+1):
        for t in partitions(n-i,g-1,i):
            yield (i,)+t

def same(parts,p):
    a=Q(1)
    for n in parts:
        a*=p**n+(1-p)**n
    return a

def forests():
    p=Q(19,20)
    # Every forest partition of n readers can be realized on the complete graph.
    for n in (6,13,26):
        for b in range(n):
            g=n-b
            a,r=divmod(n,g)
            best=(a,)*(g-r)+(a+1,)*r
            v=same(best,p)
            need(all(same(t,p)>=v for t in partitions(n,g)),('balance',n,b))
            if n==26 and b in (1,5,13,20,25):
                print('transfers',b,'distance %.10f'%(1-v))

def bell():
    # No gate connects the two sites during evaluation. A shared data input
    # (|00>+|11>)/sqrt(2) has already linked their phase conventions.
    for a,b in product((1,-1),repeat=2):
        phase=(1j*a)*(1j*b)
        for u,v in product((1,-1),repeat=2):
            scaled=abs(1+u*v*phase)**2  # probability times eight
            need(scaled==(4 if u*v==-a*b else 0),'Bell test')

if __name__=='__main__':
    compare()
    forests()
    bell()
    if len(sys.argv)>1:
        data=Path(sys.argv[1]).read_text(encoding='utf8',errors='replace')
        check(data)
        r=next(x for x in data.splitlines() if x.startswith('WIRE 0 0 1 '))
        for m in ('',r+'\n'+r,r.replace('0 0 1 ','0 1 0 '),r+'1'):
            try:
                check(data.replace(r,m))
            except ArithmeticError:
                continue
            raise ArithmeticError('undetected change')
        print('native verification passed: 144 four-bin histograms and four mutations')
