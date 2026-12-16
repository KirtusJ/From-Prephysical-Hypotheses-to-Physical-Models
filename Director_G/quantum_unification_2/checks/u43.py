"""Exact discrete checks for Symmetric.md. The analytic proof is separate."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from evidence import need, formal, payload
from u42 import minor

ABC = 'abc'
WORDS = [''.join(a) for a in product(ABC,repeat=4)]
WEIGHTS = {'abab':2,'baba':3,'bbbb':5,'cccc':7,
           'acbc':11,'bcac':11,'cbca':13,'cacb':13}
E = {'aabb':1,'abba':-1,'baab':-1,'bbaa':1}


def xswap(t):
    return t[2]+t[1]+t[0]+t[3]


def yswap(t):
    return t[0]+t[3]+t[2]+t[1]


def sign(t):
    return (-1)**sum(a!='c' for a in t)


def swap(t):
    return (-1)**sum(a!=b for a,b in zip(t,"abba"))


def chars():
    ops=[lambda t:t,xswap,yswap,lambda t:xswap(yswap(t))]
    g={t for t in WORDS if sign(t)==swap(t)==1}
    k={t for t in g if all(f(t) in g for f in ops)}
    need(len(g)==21 and len(k)==13,'invariant dimension')
    need('abcc' in g and yswap('abcc') not in g,'normalizer control')
    need(set(WEIGHTS)|set(E)|{'aaaa'}==k,'common support')
    rows=[]
    for t in sorted(k):
        images=[f(t) for f in ops]
        need(len({WEIGHTS.get(j,0) for j in images})==1,'invariance')
        need(t in E if len(set(images))==4 else t not in E,'alternating orbit')
        e=E.get(t,0)
        need(all(E.get(i,0)==j*e for i,j in zip(images,[1,-1,-1,1])),'orientation')
        rows.append([0,*map(WORDS.index,images),WEIGHTS.get(t,0),int(t in E),e])
    fixed=[sum(f(t)==t for t in k) for f in ops]
    need(fixed==[13,7,7,5],'character traces')
    need([sum(a*b for a,b in zip(p,fixed))//4 for p in
          [(1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)]]==[8,2,2,1],'isotypes')
    rows.append([1,len(g),*fixed,len(E)])
    return rows


def matrix(h,a,b,hidden):
    def coeff(t):
        w=yswap(t) if hidden else t
        return WEIGHTS.get(w,0)+h*(w=='aaaa')+a*(w in E)+b*E.get(w,0)
    return {(t[:2],t[2:]):coeff(t) for t in WORDS}


def det(side,a,b,h):
    m=matrix(h,a,b,side)
    # The hidden matrix has columns in y,z order. Moving from z,y
    # contributes three column transpositions.
    keys=[''.join(t) for t in product(ABC,repeat=2)]
    k = [k for k in keys if k!='aa']
    n = minor({(x,y):m[x,y] for x in k for y in k if m[x,y]})
    pivot=m['bb','bb']
    need(pivot==5 and m['aa','aa']==h,'pivot')
    v=a-b if side else a+b
    need(m['aa','bb']==m['bb','aa']==v,'direction')
    need(all(m['aa',i]==m[i,'aa']==0 for i in k if i!='bb'),'isolated normal')
    need(n==5*7*11**2*13**2*(6-(2*a-v)**2),'complement determinant')
    return (-1 if side else 1)*(n//pivot)*(h*pivot-v*v)


def base():
    # Direct construction of the analytically forced erasure patterns.
    def both(options):
        return [q for p in options for q in (p,p[::-1])]
    pairs = both([(1,2),(1,3)])
    z = list(product(pairs,repeat=2))
    r = list(product(both([(0,1)]),both([(2,3)])))
    z += r+[p[::-1] for p in r]
    rows=[]
    for (x,u),(y,v) in z:
        t=x,y,u,v
        key=sum(c*4**i for i,c in enumerate(t))
        erased = ['abcc'[i] for i in t]
        count = sum(sum(i==j for i,j in zip(w,erased))==1
                    for w in ['abab','baba','bbbb'])
        need(count>0,'singular base')
        mult=2**sum(c<2 for c in t)
        need(mult==4,'coordinate count')
        rows.append([3,key,mult,count])
    need(len({t[1] for t in rows})==24,'distinct')
    # Nonidentity fixed points have homogeneous erasure type cccc,
    # abba or baab. The erasure cccc allows both choices of signs.
    need(not any(['abcc'[i//4**j%4] for j in range(4)] in
                 [list(t) for t in ('cccc','abba','baab')] for _,i,_,_ in rows),
         'deck fixed point')
    return sorted(rows)+[[4,sum(row[2] for row in rows)]]


def main():
    c = len(formal('SymmetryArc','U43'))
    records = payload('U43_Arc')
    rows=chars()
    for h,a,b in product(range(3),range(-1,2),range(-1,2)):
        rows.append([2,h,a,b,det(0,a,b,h),det(1,a,b,h)])
    rows+=base()
    need(records==[' '.join(map(str,t)) for t in rows],'arc evidence')
    print('PASS U43.',len(rows),'guest rows and',c,'recorded Lean declarations.')


if __name__=="__main__":
    main()
