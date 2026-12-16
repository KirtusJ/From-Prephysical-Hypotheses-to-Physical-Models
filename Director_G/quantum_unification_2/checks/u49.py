"""Exact checks for the normalized absorptive weights in Spin.md."""
from fractions import Fraction as R
from itertools import combinations, product
from math import prod, factorial as fac, comb, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need, payload


def beta(a,b):
    return R(fac(a-1)*fac(b-1),fac(a+b-1))


def basis(j):
    z, p = j*(j+1), (-1)**j
    x=z*(z-2)
    den=prod(range(j-3,j+5))
    return tuple(R(w,den) for w in (72*(1+p),4*(z+24*p+R(144,z)),x+240*p+R(14400,x)))


def tail(j):
    d,p=prod(range(j-3,j+4)),(-1)**j
    a=j*(j*j-1)
    return (R(24*j+72*p,d),R(2*a+96*p+R(144,j),d),R(a*(j*j-4)+240*p+R(2880,a),d))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def adj(a):
    m,n,l=a
    def cross(u,v):
        return tuple(u[i]*v[j]-u[j]*v[i] for i,j in [(1,2),(2,0),(0,1)])
    t=[cross(n,l),cross(l,m),cross(m,n)]
    d=dot(m,t[0])
    return d,tuple(tuple(x/d for x in r) for r in zip(*t,strict=True)) if d else []


def integral(j,k,power=None):
    # Bernstein form of the Jacobi polynomial, independently of Rodrigues.
    a,b,n=4+k,4-k,j-4
    if power is None:
        u,v=a,b
    else:
        u,v=a+1+power,b+1
    t=sum((-1)**m*comb(n+a,n-m)*comb(n+b,m)*beta(u+m,v+n-m) for m in range(n+1))
    q=R(fac(j+4)*fac(j-4),fac(j+k)*fac(j-k))
    if power is None:
        need(t==beta(a,b+n+1)+(-1)**n*beta(a+n+1,b),'boundary reduction')
    return q*t*t


def compare():
    rows=[]
    for prime in [1000003,1000033]:
        need(all(prime%i for i in range(2,isqrt(prime)+1)),'prime')
        def red(x):
            return x.numerator*pow(x.denominator,-1,prime)%prime
        for k in range(3):
            m=0
            cum=R(0)
            for j in range(4,129):
                w=basis(j)[k]
                cum+=(2*j+1)*w
                need(cum+tail(j+1)[k]==tail(4)[k],'exact tail')
                need(w>=0 and (w==0)==(not k and j%2==1),'selection')
                if prime==1000003:
                    need(integral(j,k)==w,'Jacobi')
                    for power in range(4):
                        if j<=16:
                            u=integral(j,k,power)
                            need((u==0)==(j>4+power),'polynomial support')
                m=(53*m+red(w))%prime
                if j in (4,5,6,7,11,25,64,128):
                    rows.append([prime,j,k,red(w),red(cum),m,red(integral(j,k,0))])
    return rows


def triples():
    t=0
    for i,j,k in combinations(range(4,45),3):
        d,inv=adj([basis(x) for x in (i,j,k)])
        need(bool(d)==(0 in (i%2,j%2,k%2)),'rank')
        t+=1
    near={}
    for i in range(4,12,2):
        for j in range(i+2,54,2):
            for k in range(j+1,56,2):
                a,b,y=(x*(x+1) for x in (i,j,k))
                h=y+24-a-b
                if 0<h and a*h<348:
                    L=R(144*(a+b-2),a*b-144)*(1-R(100,(a-2)*(b-2)))
                    near[i,j,k]=h+R(144,y-2)-L
    need(near=={(6,10,11):R(28633,72735),(6,12,13):R(21866,4895),
                (8,24,25):-R(74500,5632263)},'residual triples')
    return t

def lattice():
    r=[basis(j) for j in range(4,7)]
    need([[int(t*y) for y in x] for t,x in zip([12600,58800,352800],r,strict=True)]
         ==[[45,64,200],[0,7,100],[28,54,375]],'low waves')
    need(tuple(beta(3+k,3-k) for k in range(3))==tail(4),'total weight')
    d,m=adj(r)
    need(d==R(121,2091059712000),'independent rows')
    for scale,level,diff in [(1,65,(14,-13,1)),(2,53,(31,-14,1))]:
        E=R(level,352800)
        # Use the exact inverse for bounds, not the elimination in the proof.
        radius=[int(u*sum(map(abs,t))*E) for u,t in zip([scale,1,1],m,strict=True)]
        wins=set()
        for key in product(*(range(-n,n+1) for n in radius)):
            w=(R(key[0],scale),*key[1:])
            if max(abs(dot(t,w)) for t in r)<=E:
                wins.add(key)
                if any(key):
                    need(dot(r[2],w) in (E,-E),'boundary attained')
                    need(all(abs(dot(basis(j),w))<E for j in range(7,129)),'tail test')
        need(wins=={(0,0,0),diff,tuple(-x for x in diff)},'nearest differences')
    a,b,c=basis(10)
    need(max(16*a+c,14*b)<R(53,352800),'tail majorant')
    # Split A_T minus A_R and the generic U34 motion in review U40.
    for w,F,P in [((-8,0,8),16,1240),((-12,-8,4),0,-252)]:
        need(12*dot(tail(4),w)==F and 12600*dot(basis(4),w)==P,'multiplets')
        need(tuple(dot(t,[dot(u,w) for u in r]) for t in m)==w,'round trip')


def main():
    n=len(formal('SpinCounts','U49'))
    rows=compare()
    need(payload('U49_Spin')==[' '.join(map(str,r)) for r in rows],'spin evidence')
    lattice()
    total=triples()
    print('PASS U49.',len(rows),'guest rows,',total,'triples, both lattice gaps and',
          n,'recorded Lean declarations.')


if __name__=='__main__':
    main()
