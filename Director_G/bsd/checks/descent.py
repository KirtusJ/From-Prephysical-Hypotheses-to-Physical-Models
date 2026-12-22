"""Small certificates for point-rank bounds on specific rational elliptic curves."""
from math import gcd, isqrt
from curves import CURVES, inv, need, primes
import json

# First a good prime with no root, then rational points, then pairs (p, simple root).
INPUT = {
    37: (3, [(0,0)], [(5,2)]),
    389: (5, [(0,0),(1,0)], [(3,2),(11,3)]),
    5077: (3, [(-3,0),(-1,3),(0,2)], [(5,0),(7,3),(11,5)]),
    234446: (3, [(-10,7),(-9,19),(-8,23),(-7,25)], [(5,4),(11,8),(13,7),(17,0)]),
}

def add(basis, bits):
    while bits:
        j=bits.bit_length()-1
        if j not in basis:
            basis[j]=bits
            return True
        bits ^= basis[j]
    return False

def lower(N):
    a=CURVES[N]
    a1,a2,a3,a4,a6=a
    p0,pts,pairs=INPUT[N]
    def g(x): return 4*(((x+a2)*x+a4)*x+a6)+(a1*x+a3)**2
    def deriv(x): return 4*((3*x+2*a2)*x+a4)+2*a1*(a1*x+a3)
    need(all(g(x)==(2*y+a1*x+a3)**2 for x,y in pts), "invalid rational point")
    def good(p): return p>2 and p in primes(p) and inv(a)[0]%p!=0
    need(good(p0) and all(g(j)%p0 for j in range(p0)), "bad irreducibility witness")
    basis={}
    rows=[]
    for p,z in pairs:
        need(good(p) and g(z)%p==0 and deriv(z)%p, "bad residue root")
        vals=[(x-z if (x-z)%p else deriv(z))%p for x,y in pts]
        squares={i*i%p for i in range(1,p)}
        row=[int(v not in squares) for v in vals]
        add(basis,sum(bit<<j for j,bit in enumerate(row)))
        rows.append(row)
    need(len(basis)==len(pts),"insufficient independence")
    return dict(no_root=p0,points=pts,characters=pairs,rows=rows,lower=len(basis))

def polynomial(N):
    a1,a2,a3,a4,a6=CURVES[N]
    return a1*a1+4*a2,8*(a1*a3+2*a4),16*(a3*a3+4*a6)

def disc(a,b,c):
    return a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c

def profile(N):
    A,B,C=polynomial(N)
    D=inv(CURVES[N])[0]
    need(disc(A,B,C)==256*D and D>0,"discriminant")
    if N==234446:
        need((A,B,C)==(-3,-1264,18496) and D==4*117223,"unexpected cubic")
        # Integral lattice with basis 1,theta,(theta-3)(theta-8)/16.
        # A factor in Q_2 of degree one and a nonsquare discriminant give two places.
        need((D//4)%8==7,"2-adic square class")
        places,bound=2,D
    else:
        need(N in (37,389,5077) and D==N, "unexpected prime curve")
        need(A%4==B%8==0 and C%16==0 and C%32!=0, "Eisenstein check")
        places,bound=1,4*D
    d=D
    while d%2==0: d//=2
    need(d>1 and all(d%p for p in primes(isqrt(d))), "odd support")
    return places,isqrt(4*bound)//9

def upper(N):
    places,bound=profile(N)
    A,B,C=polynomial(N)
    def f(x):return ((x+A)*x+B)*x+C
    ps=[p for p in primes(bound) if p!=2]
    roots={p:[z for z in range(p) if f(z)%p==0] for p in ps}
    cols=[(p,z) for p in ps for z in roots[p]]
    idx={pair:j for j,pair in enumerate(cols)}
    basis={}
    relations=[]
    for p in ps:
        if len(roots[p])==3:
            if add(basis,sum(1<<idx[p,z] for z in roots[p])):
                relations.append([p])
    # Principal relations from a+b*theta. Factor only over the listed odd places.
    for b in range(1,25):
        for h in range(0,501):
            for a in ([0] if h==0 else [h,-h]):
                if gcd(a,b)!=1:continue
                u=abs(a**3-A*a*a*b+B*a*b*b-C*b**3)
                need(u!=0,"zero norm")
                while u%2==0:u//=2
                bits=0
                for p in ps:
                    if u%p==0:
                        z=(-a*pow(b,-1,p))%p
                        bit=1<<idx[p,z]
                        while u%p==0:
                            u//=p
                            bits ^= bit
                    if u==1:break
                if u==1 and add(basis,bits):
                    relations.append([a,b])
    q=len(cols)-len(basis)
    cut=0
    if N==37:
        # beta = theta/2. The norm-one unit beta-1 has an impossible sign at the
        # smallest root for X-theta, giving an additional independent condition.
        need((A,B,C)==(0,-16,16) and f(-6)<0<f(0) and f(2)==-8 and f(4)>0, "signature")
        cut=1
    return dict(primes_above_two=places,Minkowski_floor=bound,signature_cut=cut,
                columns=len(cols),independent_relations=len(basis),class_bound=q,
                upper=1+places+q-cut,witnesses=relations)

def results():
    return [{**dict(N=N),**lower(N),**upper(N)} for N in INPUT]
if __name__=="__main__":
    print(json.dumps(results(),indent=2))
