"""Exact primal and dual certificate checker for every supplied depth.

Uses a terminal row and the full, unsymmetrized backwards recursion.
It need not trust either simplex algorithm or its basis choices.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
from copy import deepcopy
import json,re,sys


def require(x, why):
    if not x:
        raise ValueError(why)


def parse(src):
    out={}
    expected=2
    lines=src.splitlines()
    require(len(lines)>2 and lines[-1]=="LP fail 0","termination")
    for l in lines[:-1]:
        t=re.fullmatch(r'LP (\d+) ([DOXY]) (\d+) (\d+) (-?(?:[1-9a-f][a-f0-9]*|0))',l)
        require(t is not None, "malformed LP row")
        n,kind,i,j,data=t.groups()
        n,i,j,v=int(n),int(i),int(j),int(data,16)
        if kind=='D':
            require(n==expected and 0<i<=10000 and j==n//2 and v>0, "denominator")
            expected+=1
            row=out[n]={'den':v,'pivots':i,'x':{},'y':{}}
        else:
            require(n==expected-1 and n in out, "order")
            if kind=='O':
                require((i,j)==(0,0) and 'obj' not in row,'objective')
                row['obj']=v
            if kind=='X':
                require(j==0 and 0<i<=n//2 and i not in row['x'],'coordinate')
                row['x'][i]=v
            if kind=='Y':
                require(0<=j<=i and 0<i+j<=n and (i,j) not in row['y'] and v>0,'dual')
                row['y'][i,j]=v
    require(expected==41,"coverage")
    for n,r in out.items():
        require(set(r["x"])==set(range(1,1+n//2)) and "obj" in r and r["y"],"incomplete row")
    return out


def shifted_value(a,b,w):
    # Generating coefficients via multiplication by 1+t and 1-t.
    u=[1]
    for sign in [1]*a+[-1]*b:
        u=[x+sign*y for x,y in zip(u+[0],[0]+u)]
    return sum(ck*v for ck,v in zip(u[2::2],w))


def decode(n,r,host=False):
    d=r['den']
    require(type(d) is int and d>0,'den')
    if host:
        require(set(r)=={'depth','den','w','dual'} and type(r['depth']) is int and r['depth']==n,'schema')
        require(len(r['w'])==n//2 and all(type(z) is int for z in r['w']),'coordinates')
        require(all(len(z)==3 and all(type(w) is int for w in z) for z in r['dual']),'prices')
        g=[n*d-shifted_value(a,n-a,r['w']) for a in range(n+1)]
        y={(a,b):v for a,b,v in r['dual']}
        require(len(y)==len(r['dual']),'uniqueness')
        return d,g,y,r['w'][0]
    # Recover terminal values from the diagonal. A separate formulation
    # below verifies feasibility and a price identity in terminal space.
    x={**r['x'],0:0}
    for gap in range(n+1):
        for b in range(0,1+(n-gap)//2):
            a=b+gap
            if gap<=1:
                x[a,b]=x.get(b,0)
            else:
                x[a,b]=2*x[a-1,b]-x[a-1,b+1]
    g=[n*d+x[max(j,n-j),min(j,n-j)] for j in range(n+1)]
    return d,g,r['y'],r['obj']


def certify(n,d,g,y,inc):
    require(type(d) is int and d>0 and type(inc) is int,'integer')
    require(len(g)==n+1 and all(type(x) is int for x in g),'terminal')
    require(g==g[::-1],'reflection')
    # Full unsymmetrized history in units of d*2^(N-k) for each row k.
    f={}
    row=g
    for k in range(n,-1,-1):
        require(len(row)==k+1 and min(row)>=0,'negative record')
        size=d << (n-k)
        for a,z in enumerate(row):
            f[a,k-a]=F(z,size)
        row=[u+v-2*size for u,v in zip(row,row[1:])]
    require(f[0,0]==0,'start')
    require(f[1,1]==2+F(inc,d),'primal objective')
    # c - f(1,1) = sum y_ab f(a,b)  on f(0,0)=0.
    # A price for an unordered pair is halved on its two ordered lifts.
    for (a,b),v in y.items():
        require(type(v) is int and v>0 and 0<=b<=a and 0<a+b<=n,'bad dual mass')
        require(f[a,b]==0 and f[b,a]==0,'slackness')
    c=f[1,1]
    require(sum(v*(a+b) for (a,b),v in y.items())==inc,'dual cost')
    # Since f(0,0)=0, the remaining linear expression must be a multiple
    # of the normalized binomial total. Test every terminal coordinate.
    def coeff(a,b,j):
        k=n-a-b
        if not a<=j<=a+k:
            return 0
        return comb(k,j-a) << (a+b)
    multiple=2*d+2*sum(y.values())
    for j in range(n+1):
        target=multiple*coeff(0,0,j)
        lhs=2*d*coeff(1,1,j)+sum(v*(coeff(a,b,j)+coeff(b,a,j))
                                         for (a,b),v in y.items())
        require(lhs==target,'dual coefficient')
    # Check the constant on g_j=N, where f(a,b)=a+b.
    require(F(inc,d)==c-2,'constant')
    tight=[(a,b) for a,b in sorted(f) if a+b and a>=b and not f[a,b]]
    return c,tight


def compare(native,host):
    data=parse(native)
    require(len(host)==39,"host coverage")
    stats=[]
    old=F(10)
    for n in range(2,41):
        a=data[n]
        h=host[n-2]
        d,g,y,i=decode(n,a)
        c,tight=certify(n,d,g,y,i)
        c2,_=certify(n,*decode(n,h,True))
        require(2<=c==c2<=old,'order or disagreement')
        old=c
        if n<=6:
            require(c=={2:4,3:3,4:3,5:F(57,20),6:F(57,20)}[n],'initial depths')
        stats.append((n,c,tight,d,g,y))
    return stats


def negative_controls(native,host):
    attacks=0
    for name in ['den','x','y','obj','terminal','row','record','finish']:
        hs=deepcopy(host)
        if name in ['den','x','y','obj']:
            k={'den':'D','x':'X','y':'Y','obj':'O'}[name]
            src=re.sub(r'(?m)^(LP 40 '+k+r' \d+ \d+ )(-?[0-9a-f]+)$',
                       lambda m:m[1]+format(int(m[2],16)+1,'x'),native,count=1)
        else:
            src=native
        if name=='terminal':
            hs[-1]['w'][0]+=1
        if name=='row':
            hs[-1]['dual'].pop()
        if name=='record':
            src=native.replace('LP 7 O','LP 7 OOPS')
        if name=='finish':
            src=native.replace('LP fail 0','LP fail 1')
        require(src!=native or hs!=host,'inactive mutant')
        try:
            compare(src,hs)
        except ValueError:
            attacks+=1
        else:
            raise RuntimeError('accepted altered '+name)
    return attacks


if __name__=='__main__':
    root=Path(__file__).resolve().parent
    src=(root/'native.txt').read_text(encoding='ascii')
    host=json.loads((root/'host.json').read_text(encoding='ascii'))
    import hashlib
    run=json.loads((root/'run.json').read_text(encoding='ascii'))
    require(run['application']=='LP' and run['qemu_reaped'] is True,'incomplete run')
    for k,name in dict(source='guest.c',header='wide.h',solver='depth.c',loader='guest.py',result='native.txt').items():
        require(run[k]==hashlib.sha256((root/name).read_bytes()).hexdigest(),'content '+name)
    rows=compare(src,host)
    print(len(rows),'matched optima, 78 primal-dual pairs')
    print('M40',rows[-1][1],float(rows[-1][1]))
    print('mutations rejected',negative_controls(src,host))
