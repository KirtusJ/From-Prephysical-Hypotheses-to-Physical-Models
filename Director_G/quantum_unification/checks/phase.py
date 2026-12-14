"""Q9. Exact oscillator returns for signed pulses.

Every step multiplies the coefficient vector by an extra 4. The basis is
1,h,h²,h³,c,ch,ch²,ch³ with 4h⁴=3, c²=1+h². Bounds on real embeddings
are used only on components with a strict margin. No Fock cutoff.
"""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations,product
import json
from pathlib import Path

def need(b,why):
    if not b:raise RuntimeError(why)

O=(0,)*8
I=(1,)+(0,)*7
def add(x,y,s=1):
    return tuple(u+s*v for u,v in zip(x,y,strict=True))
def scale(x,s):
    return tuple(s*a for a in x)
def mul4h(x):
    return tuple(4*x[i-1] if i%4 else 3*x[i+3] for i in range(8))
def mul4c(x):
    return (4*x[4]+3*x[6],4*x[5]+3*x[7],4*x[6]+4*x[4],4*x[7]+4*x[5],
            4*x[0],4*x[1],4*x[2],4*x[3])
def bounds(x):
    # One rational box around the positive embedding.
    lo=hi=Q(0)
    for j,v in enumerate(x):
        if not v:continue
        a=v*Q(93,100)**(j%4)*Q(136,100)**(j//4)
        b=v*Q(931,1000)**(j%4)*Q(1367,1000)**(j//4)
        lo+=min(a,b)
        hi+=max(a,b)
    return lo,hi
def sgn(x):
    if x==O:return 0
    lo,hi=bounds(x)
    need(lo>0 or hi<0,'refine box')
    return 1 if lo>0 else -1
def walk(word,a=1,b=1):
    # Y first and X second within each chronological pair.
    p,q,r,s=I,O,O,I
    den=1
    for j,u in enumerate(word):
        if not j%2 and b:
            p,q,r,s=[add(mul4c(x),mul4h(x),z) for x,z in
                     ((p,u),(q,u),(r,-u),(s,-u))]
            den*=4
        if j%2 and a:
            p,q,r,s=[add(mul4c(x),mul4h(y),-u) for x,y in
                     ((p,r),(q,s),(r,p),(s,q))]
            den*=4
        yield (p,q,r,s),den
def closed(z):
    (p,q,r,s),den=z
    return p==s==scale(I,den) and q==r==O
def alpha(z):
    (p,q,r,s),d=z
    return add(p,s),add(r,q,-1),2*d
def balanced(k):
    for a in combinations(range(k),k//2):
        yield tuple(1 if j in a else -1 for j in range(k))
def classify(w):
    tr=list(walk(w))
    if not closed(tr[-1]):return 'open'
    # A single signed squeeze sends alpha along the positive cone
    # between consecutive endpoints. Count crossings of the negative ray.
    pts=[(1,0)]+[(sgn(x),sgn(y)) for x,y,d in map(alpha,tr)]
    crossings=0
    for (a,b),(c,d) in zip(pts,pts[1:]):
        # Horizontal segments on the real axis are harmless. A step
        # at the lower lip is oriented oppositely on entry and exit.
        if b<0 and d>=0 or d<0 and b>=0:
            if b==0:cut=a<0
            elif d==0:cut=c<0
            else:
                need(a*c>=0 and a+c!=0,'ambiguous crossing')
                cut=a+c<0
            if cut:crossings+=1 if d<0 else -1
    return str(crossings)
def test():
    need(Q(93,100)**4<Q(3,4)<Q(931,1000)**4 and
         Q(136,100)**2<1+Q(93,100)**2 and
         Q(1367,1000)**2>1+Q(931,1000)**2,'box')
    w=(-1,-1,1,1)*3
    for a,b in product(range(2),repeat=2):
        need(closed(list(walk(w,a,b))[-1]),'failed branch')
    # Check the full complex endpoint table in twice actual units.
    h2=(0,0,1,0,0,0,0,0)
    c=(0,0,0,0,1,0,0,0)
    ch2=(0,0,0,0,0,0,1,0)
    row=[(scale(I,2),O),(scale(c,2),O),(scale(add(I,h2),2),scale(h2,-2)),
         (scale(c,2),scale(ch2,-4)),(scale(I,-1),add(scale(h2,-4),I,-3)),
         (scale(c,-4),scale(ch2,-4)),(scale(add(I,h2),-4),O)]
    row.extend([(x,scale(y,-1)) for x,y in row[-2::-1]])
    for z,(x,y) in zip(walk(w),row[1:],strict=True):
        xx,yy,d=alpha(z)
        need(xx==scale(x,d//2) and yy==scale(y,d//2),'phase table')
    census={}
    for k in (2,4,6):
        counts={}
        for b,a in product(balanced(k),repeat=2):
            path=sum(zip(b,a),())
            tag=classify(path)
            counts[tag]=1+counts.get(tag,0)
        census[str(2*k)]=counts
    need(classify(w)=='-1','target winding')
    need(all(set(census[k])<={'open','0'} for k in ['4','8']),'short return')
    return census

def main():
    p=ArgumentParser()
    p.add_argument('--save',type=Path)
    a=p.parse_args()
    d={'balanced_equal_magnitudes':test()}
    if a.save:a.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    print('PASS phase',d)
if __name__=='__main__':main()
