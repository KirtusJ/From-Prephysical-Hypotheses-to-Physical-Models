"""Evaluate the 22 tests in the text, check the arithmetic radius formula and
finite examples of the shifted-block proof. No claim of a finite verification
of the large-word limit. Integer arithmetic and the standard library only."""
from math import comb,lcm
from itertools import product
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
import sys,json

def need(p,s):
    if not p:raise RuntimeError(s)

def power(index,word):
    v=[(int(j==index),0) for j in range(3)]
    h=0
    for c in word:
        if c==0:continue
        for i,j in ([(0,1),(1,2)] if c>0 else [(1,2),(0,1)]):
            a,b=v[i];u,w=v[j]
            v=[(x-y,x+y) for x,y in v]
            v[i]=(a+u,b+w);v[j]=(a-u,b-w)
            if c<0:
                for t in [i,j]:
                    x,y=v[t]
                    v[t]=(-y,x)
            h+=1
        need(sum(a*a+b*b for a,b in v)==2**h,'norm')
    return v,[Q(a*a+b*b,2**h) for a,b in v]
def alt(q):
    if q in [0,1]:return q
    h=q.denominator.bit_length()-1
    need(q.denominator==1<<h,'grid')
    return (1-Q(-1,2)**h)/3

def slot():
    n=0
    for i in range(3):
        for j in range(7):
            a=[0]*7
            if j:a[j-1]=1;a[-1]=-1
            _,law=power(i,a)
            need(law[i]==alt(law[i])==1,'calibration')
            n+=1
    v,law=power(1,[1]*6+[0])
    need(n==21 and v==[(-17,-11),(-11,-24),(35,-42)],'powers')
    for j in range(1,97):
        _,p=power(1,[1]*j)
        need(alt(p[1])==(1-Q(1,4)**j)/3,'alternating')
    return dict(settings=n+1,counts=v,return_wave=str(law[1]),return_alt=str(alt(law[1])),
                variation_wave=str((1-law[1])/(n+1)),variation_alt=str((1-alt(law[1]))/(n+1)))
def shifts():
    # Exact joint state/sum laws for nonuniform time and state dependent maps.
    # These finite tests do not use the asymptotic lemma to compute a score.
    checks=0;control=0
    for m in (1,2,3):
        for B in range(1,6):
            for seed in range(4):
                def move(b,state,j):
                    if seed==0:return (state+j)%m
                    return (seed*b*j+(b+state)*(j+seed)+state*state+j*j*j)%m
                C=Counter()
                for digits in product(range(m+1),repeat=B):
                    a=0;mask=[];gaps=[]
                    for b,j in enumerate(digits):
                        images=[move(b,a,x) for x in range(m+1)]
                        u,v=next((x,y) for y in range(m+1) for x in range(y) if images[x]==images[y])
                        if j in [u,v]:mask.append(None);gaps.append(v-u)
                        else:mask.append(j)
                        a=images[j]
                    C[tuple(mask),a,sum(digits),tuple(gaps)]+=1
                G={}
                for (mask,a,s,g),count in C.items():
                    if mask not in G:G[mask]=[a,g,Counter()]
                    need(G[mask][:2]==[a,g],'state reconstruction')
                    G[mask][2][s]+=count
                for a,g,hist in G.values():
                    ref=Counter({min(hist):1})
                    for d in g:
                        ref+=Counter({k+d:v for k,v in ref.items()})
                    need(hist==ref,'flag fiber')
                    need(all(lcm(*range(1,m+1))%d==0 for d in g),'common period')
                if m>1 and seed==0:
                    need(all(a==s%m for (_,a,s,g) in C),'indivisible shift control')
                    control+=1
                checks+=1
    for n in range(200):
        need(comb(n,n//2)**2*(n+1)<=4**n,'central coefficient')
    return dict(designs=checks,modular_counter_controls=control,binomials=200)
def centers():
    rows=[]
    for i in range(101):
        theta=Q(i,100);s=(1-theta)/3
        r=max((1-s)/2,(2-4*s)/3)
        c=[1-r,r/2,r/2]
        for j in range(3):
            q=[s+int(l==j)*theta for l in range(3)]
            need(sum(abs(x-y) for x,y in zip(c,q))<=2*r,'center')
        need(c[0]-s==r or 1-2*s-c[1]==r,'tightness')
        if i in [0,40,100]:rows.append([str(theta),str(r)])
    return rows
def main():
    ans=dict(finite=slot(),shifts=shifts(),centers=centers())
    print(ans)
    if '--save' in sys.argv:
        Path(sys.argv[sys.argv.index('--save')+1]).write_text(json.dumps(ans,indent=2)+'\n',encoding='utf8')
    print('PASS 22 settings, joint disclosure controls and radius checks')
if __name__=='__main__':main()
