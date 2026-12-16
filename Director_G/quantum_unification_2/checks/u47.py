"""Third order relative obstruction in Motion.md.

Each cochain entry is indexed by ((patch labels, e), exponents).
A patch label of 2 denotes the intersection. e is the Koszul bit.
The chart exponents exclude the homogeneous degree.
"""
from pathlib import Path
import sys
from itertools import combinations_with_replacement
from itertools import product
from functools import lru_cache
from collections import defaultdict
sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, payload, need

D=(2,)*4
O=(0,)*4
def plus(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))
def minus(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))

def clean(a):
    return {k:v for k,v in a.items() if v}

def add(*pairs):
    out=defaultdict(int)
    for k,d in pairs:
        for i,j in d.items():
            out[i]+=k*j
    return clean(out)

@lru_cache(None)
def prod_info(a,b):
    # a,b=(four patch codes, e)
    if a[4] and b[4]: return
    sign=1
    out=[]
    odd=a[4]
    for i in range(3,-1,-1):
        if b[i]==2:
            if a[i]!=0:return
            out.append(2)
            if odd: sign*=-1
        elif a[i]==2:
            if b[i]!=1:return
            out.append(2)
            odd^=1
        elif a[i]==b[i]:
            out.append(a[i])
        else: return
    return tuple(reversed(out))+(a[4]+b[4],),sign

def cup(a,b):
    out=defaultdict(int)
    u,v=defaultdict(list),defaultdict(list)
    for (p,e),c in a.items():u[p].append((e,c))
    for (p,e),c in b.items():v[p].append((e,c))
    for p,i in u.items():
        for q,j in v.items():
            z=prod_info(p,q)
            if not z:continue
            r,sign=z
            for e,c in i:
                for f,d in j:
                    out[r,(e[0]+f[0],e[1]+f[1],e[2]+f[2],e[3]+f[3])]+=sign*c*d
    return clean(out)

def dif(a,P):
    out=defaultdict(int)
    for (p,e),c in a.items():
        s=c
        for i,h in enumerate(p[:4]):
            if h==2:
                s=-s
            else:out[p[:i]+(2,)+p[i+1:],e]+=(s if h else -s)
        if p[4]:
            for f,k in P.items():
                out[p[:4]+(0,),plus(e,f)]+=s*k
    return clean(out)

@lru_cache(None)
def local(p,e,k,flip):
    pre=[()]
    ops=[]
    sg=1
    for i,r in enumerate(p[:4]):
        u=e[i]>=0
        v=e[i]<=k[i]
        if r==2:
            if not (u or v):
                sg=-sg
                pre=[w+(2,) for w in pre]
                continue
            go=1 if v and (flip or not u) else 0
            return [(w+(go,)+p[i+1:],sg*(2*go-1)) for w in pre]
        if not (u and v and (r==0 if flip else r==1)):return []
        pre=[w+(a,) for w in pre for a in (0,1)]
    return []

def hom(a,k,flip):
    out=defaultdict(int)
    for (p,e),c in a.items():
        for r,s in local(p,e,k,flip):out[r,e]+=s*c
    return clean(out)

def solve(a,k,P,flip=1):
    # upper summand e=1 first
    q=hom({(p,e):c for (p,e),c in a.items() if p[4]},minus(k,D),flip)
    rem=add((1,a),(-1,dif(q,P)))
    if any(p[4] for p,e in rem):raise ArithmeticError(('shift obstruction',len(rem)))
    sol=add((1,q),(1,hom(rem,k,flip)))
    if dif(sol,P)!=a:raise ArithmeticError(('obstruction',len(add((1,a),(-1,dif(sol,P))))))
    return sol

# dual x^0, x^1, x^2 pair with x^-1, x^-2, x^-3
def start(indices,f,k,P,flip):
    a={}
    for i,j in product(range(3),repeat=2):
        if not f[i][j]: continue
        for z in product(range(2),repeat=2):
            zz=iter(z)
            p=tuple(2 if n in indices else next(zz) for n in range(4))+(1,)
            e=[0]*4
            e[indices[0]]=-1-i
            e[indices[1]]=-1-j
            a[p,tuple(e)]=f[i][j]
    b=dif(a,P)
    z=add((1,a),(-1,hom(b,k,flip)))
    if dif(z,P):raise ArithmeticError('not closed')
    return z

def residue(a):
    return a.get(((2,2,2,2,1),(-1,-1,-1,-1)),0)

def obstacle(P,l,r,fr,fl,flip=1):
    k=tuple(-2 if i in l else 2 for i in range(4))
    a=start(l,fr,k,P,flip)
    b=start(r,fl,minus(O,k),P,flip)
    ab=cup(a,b);ba=cup(b,a)
    x=solve(ab,O,P,flip)
    y=solve(ba,O,P,flip)
    aa=add((1,cup(a,y)),(1,cup(x,a)))
    bb=add((1,cup(b,x)),(1,cup(y,b)))
    if dif(aa,P) or dif(bb,P):raise ArithmeticError('Massey cocycle')
    d=residue(cup(aa,b));e=residue(cup(bb,a))
    if d!=e:raise ArithmeticError((d,e,'cyclic'))
    # Normal direction -dppd in original coordinates.
    normal=residue(cup(dif(a,add((1,P),(-1,word((0,1,1,0))))),b))
    need(normal==-16,'normal projection')
    return d

ax=[(1,0,-1),(1,0,1),(0,1,0)]
basis=[t for t in product(range(3),repeat=4) if not (t[0]^t[1]^t[2]^t[3]) and t[:2]!=(0,1) and t[2:]!=(1,0) and (t[0],t[3])!=(0,0) and t[1:3]!=(1,1)]
def equation(q):
    out=defaultdict(int)
    for t,c in zip(basis,q,strict=True):
        if not c: continue
        for f in product(range(3),repeat=4):
            v=c
            for j,i in zip(t,f):v*=ax[j][i]
            out[f]+=v
    return clean(out)
def ker(i,j):
    return [[x*y for y in ax[j]] for x in ax[i]]
def dual(q,flip=1):
    P=equation(q)
    v=obstacle(P,(0,1),(2,3),ker(0,1),ker(1,0),flip)
    h=obstacle(P,(0,3),(1,2),ker(0,0),ker(1,1),flip)
    return v,h,v+h

def word(t):
    return {e:ax[t[0]][i]*ax[t[1]][j]*ax[t[2]][k]*ax[t[3]][l]
            for e in product(range(3),repeat=4) for i,j,k,l in [e]
            if all(ax[u][v] for u,v in zip(t,e))}


def expected(q):
    a,b,_,_,e,f,_,_,_,_,_,l,m,n=q
    return 16*(a*e*n-a*f*l-b*e*m)


def main():
    proof=formal('TripleClass','U47')
    rows=[]
    need(len(basis)==14,'dimension')
    triples=[]
    for ids in combinations_with_replacement(range(14),3):
        if not all({basis[i][l] for i in ids}=={0,1,2} for l in range(4)):
            continue
        triples.append(ids)
        q=[int(i in ids) for i in range(14)]
        for flip in (0,1):
            a,b,total=dual(q,flip)
            need(total==0 and a==expected(q)!=0,'coefficient')
            rows.append([0,*ids,flip,len(equation(q)),a,b])
    need(triples==[(0,4,13),(0,5,11),(1,4,12)],'characters')
    rows.append([1,len(basis),len(triples)])
    need(payload('U47_Cube')==[' '.join(map(str,r)) for r in rows],'cube evidence')
    for q in [[1+2**i for i in range(14)],list(range(-12,2))]:
        a=expected(q)
        need(dual(q)==(a,-a,0),'dense')
    print('PASS U47.',len(rows),'guest rows and',len(proof),'recorded Lean declarations.')


if __name__=='__main__':
    main()
