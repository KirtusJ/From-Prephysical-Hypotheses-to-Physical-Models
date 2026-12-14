"""Integer Bell preparation census on 4 complex labels with fixed local reads.
Reconstruct explicit raw histories. No floating-point amplitudes or optimizer.
"""
from math import isqrt
from fractions import Fraction as F
from collections import Counter
from itertools import product
from pathlib import Path
import json,sys

def need(p,msg):
    if not p:raise RuntimeError(msg)
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def turn(x,e=1):
    for j in range(e%4):x=(-x[1],x[0])
    return x
def size(x):return x[0]**2+x[1]**2
def divG(x):
    a,b=x
    need((a+b)%2==0,'gaussian divide')
    return ((a+b)//2,(b-a)//2)
def mix(z,pairs):
    t=[add(a,turn(a)) for a in z]
    for i,j in pairs:t[i],t[j]=add(z[i],z[j]),sub(z[i],z[j])
    return t
def count(c,pairs):
    d=[2*a for a in c]
    for i,j in pairs:d[i]=d[j]=c[i]+c[j]
    return d
def compile_list(goal,k):
    z=goal
    stack=[]
    for h in reversed(range(k)):
        odd=[j for j,a in enumerate(z) if size(a)%2]
        need(len(odd)%2==0,'odd remainder')
        pairs=list(zip(odd[::2],odd[1::2]))
        e=[0]*len(z)
        for i,j in pairs:e[j]=(z[i][0]-z[j][0])%2
        t=mix([turn(a,u) for a,u in zip(z,e)],pairs)
        z=tuple(divG(divG(a)) for a in t)
        need(sum(map(size,z))==2**h,'descent')
        stack.append((pairs,e))
    return z,list(reversed(stack))
def check(goal,k):
    z,stack=compile_list(goal,k)
    c=list(map(size,z))
    need(sum(c)==1,'start')
    init=z
    for pairs,e in stack:
        c=count(c,pairs)
        z=mix(z,pairs)
        for i,j in pairs:
            z[i]=turn(z[i]);z[j]=turn(z[j])
        z=[turn(a,-u) for a,u in zip(z,e)]
    need(tuple(z)==goal,'exact synthesis')
    wave=F(0);raw=F(0)
    ZZ=[1,-1,-1,1]
    def corr(d):return F(sum(a*b for a,b in zip(d,ZZ)),sum(d))
    settings=[]
    for x,y in product(range(2),repeat=2):
        t=z;d=c
        for flag,pairs in [(x,[(0,2),(1,3)]),(y,[(0,1),(2,3)])]:
            if flag:t,d=mix(t,pairs),count(d,pairs)
        q=list(map(size,t))
        need(sum(q)==sum(d)==2**(k+x+y),'readout norm')
        wave+=(-1)**(x*y)*corr(q)
        raw+=(-1)**(x*y)*corr(d)
        settings.append(dict(setting=(x,y),count=d,wave=q,total=sum(q)))
    need(raw==corr(c) and abs(raw)<=1,'count law check')
    return dict(vector=goal,initial=init,reversed_steps=stack,
                settings=settings,wave=str(wave),count=str(raw),
                violation_for_count_below=str((wave-2)/(wave-raw)))
def census(k):
    # Join independent (a,d), (b,c) lists. Compare all four complex entries.
    n=2**k
    z=[(r,j) for r in range(-isqrt(n),isqrt(n)+1)
             for j in range(-isqrt(n-r*r),isqrt(n-r*r)+1)]
    ad=[[] for j in range(n+1)];bc=[[] for j in range(n+1)]
    for a in z:
        for d in z:
            m=size(a)+size(d)
            if m>n:continue
            x,y=sub(a,d);p=x*x+y*y
            t,u=add(a,d);q=t*t+u*u
            ad[m].append((x,y,p,q,a,d))
            bc[m].append((t,u,q,p,a,d))
    hist=Counter();maxi=0;witness=None
    for m in range(n+1):
        for x,y,p,r,a,d in ad[m]:
            for t,u,q,w,b,c in bc[n-m]:
                v=p-q+2*(x*t+y*u)
                h=r+w
                if h==0 and abs(v)>2*n:raise RuntimeError('zero-residual sector')
                if k and h==1:raise RuntimeError('parity obstruction')
                if v*v>2*(2*n-h)**2 or (n-v)%2:raise RuntimeError('bound')
                hist[v]+=1
                if v>maxi:maxi=v;witness=(a,b,c,d)
    need(all(hist[-a]==b for a,b in hist.items()),'symmetry')
    # Independent 1-coordinate DP for number of integer vectors.
    h0=[1]+[0]*n
    for _ in range(8):
        h0=[sum(h0[j-v*v] for v in range(-isqrt(j),isqrt(j)+1)) for j in range(n+1)]
    need(h0[n]==sum(hist.values()),'coverage')
    return dict(k=k,N=n,num=h0[n],max_numerator=maxi,attain=hist[maxi],
                witness=witness,strict=sum(b for a,b in hist.items() if a>2*n))
def main():
    rows=[census(k) for k in range(7)]
    for r in rows:print(r)
    need([r['max_numerator'] for r in rows[:5]]==[1,4,8,18,42],'analytic optima')
    witnesses=[check(((2,0),(1,0),(1,0),(-1,-1)),3),
               check(((3,0),(1,0),(1,0),(-2,1)),4)]
    for r in rows[3:]:
        need(F(check(r['witness'],r['k'])['wave'])==F(r['max_numerator'],r['N']),'witness')
    need([w['wave'] for w in witnesses]==['9/4','21/8'],'simple optima')
    for w in witnesses:print(w)
    if '--save' in sys.argv:
        Path(sys.argv[sys.argv.index('--save')+1]).write_text(
            json.dumps(dict(census=rows,constructions=witnesses),indent=2)+'\n',encoding='utf8')
    print('PASS exact join, independent count, circuit synthesis and local reads')
if __name__=='__main__':main()
