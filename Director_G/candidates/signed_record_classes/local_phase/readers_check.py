"""Deterministic independent response and counting checks, Python 3 standard library."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from pathlib import Path
import sys

def need(test,what):
    if not test:
        raise ArithmeticError(what)

def count(r):
    # The local syndrome is the pair of relative signs. r selects which
    # syndromes trigger a reflection of the first coordinate.
    def bit(y):
        j=(y>>1) ^ (3 if y&1 else 0)
        return (y&1)^((r>>j)&1)
    truth=sum(bit(y)<<y for y in range(8))
    mass=[sum(19**(3-(y^s).bit_count()) for y in range(8) if bit(y)==0)
          for s in range(8)]
    return (r,truth,*mass)

def curves(k):
    def s(a):
        return a**k+(4000-a)**k
    # Comparison at common denominator 8*8000^k.
    factor=2**(k+1)
    return factor*4*s(3800),factor*(s(3971)+3*s(3629)),factor*4*s(3458)

def tables():
    rules=[count(r) for r in range(16)]
    need(len({v[1] for v in rules})==16,'odd functions')
    need(all(all(((v[1]>>j)^(v[1]>>(7-j)))&1 for j in range(4)) for v in rules),'oddness')
    rows=[]
    for k in range(2,65):
        vals=[sum(x**k+(8000-x)**k for x in v[2:]) for v in rules]
        d,m,w=curves(k)
        need(sorted(vals)==sorted([d]*6+[m]*8+[w]*2),'classification')
        need((d>m if k<=25 else m>d) and d>w,'switch')
        best=max(vals)
        ties=sum(1<<i for i in range(16) if vals[i]==best)
        rows.append((k,ties,best))
        if k in [2,25,26,32,64]:
            z=8*8000**k
            print('group',k,'keep %.10f'%float(Q(d,z)),'vote %.10f'%float(Q(m,z)))
    return rules,rows

def compare(data,expected):
    got=[]
    for line in data.splitlines():
        if line.startswith(('RULE ','GROUP ')):
            key,*fields=line.split()
            got.append((key,*map(int,fields)))
    need(got==expected,'missing, extra, reordered or wrong reader data')

def readback(file,rules,rows):
    expected=[('RULE',*r) for r in rules]+[('GROUP',*r) for r in rows]
    text=Path(file).read_text(encoding='utf8',errors='replace')
    compare(text,expected)
    line=next(x for x in text.splitlines() if x.startswith('GROUP 26 '))
    for mutant in ['',line+'\n'+line,line+'0',line.replace('GROUP 26','GROUP 25')]:
        try:
            compare(text.replace(line,mutant),expected)
        except ArithmeticError:
            continue
        raise ArithmeticError('accepted changed serial data')
    print('guest verified, 16 truth tables, 128 response masses, 63 optima, 4 mutations rejected')

def alternative(law,k=26):
    # Independent launches. Conditional on the number of wrong leaves, choose
    # those leaves uniformly. No selection and no communication during readout.
    need(sum(law.values())==1 and min(law.values())>=0,'count law')
    need(sum(j*p for j,p in law.items())==Q(13,10),'mean')
    need(sum(j*(j-1)*p for j,p in law.items())==Q(13,8),'pair')
    # Unconditionally each string of negative signs is equally likely
    # given its size. Average over the independent fair hidden hub sign.
    sizes={}
    for j,p in law.items():
        for c in (j,k-j):
            sizes[c]=sizes.get(c,0)+p/2
    # Majority is + at all readers iff the three negative sets are disjoint.
    # Count all-minus by global sign reversal.
    m=sum(2*sizes[i]*sizes[j]*sizes[h]*
          Q(comb(k-i,j)*comb(k-i-j,h),comb(k,j)*comb(k,h))
          for i,j,h in product(sizes,repeat=3) if i+j+h<=k)
    d=law.get(0,0)+law.get(k,0)
    return d,m

def attacks():
    k=26
    # Solve the sharp two-moment problem by primal witnesses and an integer dual.
    need(all(6*(j in (0,k))<=(j-2)*(j-3) for j in range(k+1)),'dual')
    for key,law in [('low',{1:Q(149,160),5:Q(7,160),6:Q(1,40)}),
                    ('iid',{i:Q(comb(k,i)*19**(k-i),20**k) for i in range(k+1)}),
                    ('high',{0:Q(97,240),2:Q(39,80),3:Q(13,120)})]:
        d,m=alternative(law)
        if key=='low':
            need(d==0 and m>d,'lower endpoint')
        if key=='high':
            need(d==Q(97,240) and m<d,'upper endpoint')
        if key=='iid':
            a,b,_=curves(k)
            need((d,m)==(Q(a,8*8000**k),Q(b,8*8000**k)),'independent combinatorics')
        print('agreement',key,'keep %.10f'%d,'vote %.10f'%m)

if __name__=='__main__':
    rules,rows=tables()
    attacks()
    if len(sys.argv)>1:
        readback(sys.argv[1],rules,rows)
