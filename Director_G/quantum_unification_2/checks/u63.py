"""U63. Exact trace compression, moment separation and multiplicity certificate.

Standard library, Python 3.10+. Uses U59 and U52 doubled-root conventions.
"""
from fractions import Fraction as F
from math import comb, lcm, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import need, formal, payload
from u30 import dot, add
from u34 import mul, neg
from u59 import X, C, E, Z, H, O, G, a, b, P

# B, K, KU, U. U alone is a projection control.
LAWS = ([], G[:4], G, G[-1:])
DIMS = (14, 12, 11, 13)
CORE = (5, 6, 5, 6)
ROOTS = [z+O for z in (C, E, Z)] + [O+z for z in X[1:]]
AXIS = O+(0,0,0,0,0,0,-1,1)
LINE = (0,0,-1,1,0,0,0,0)+O
ID = [tuple(int(i==j) for j in range(16)) for i in range(16)]


def orthogonal(rows):
    basis = []
    for v in rows:
        for x in basis:
            v = add(v, mul(-F(dot(x,v),dot(x,x)),x))
        if any(v):
            basis.append(v)
    return basis


def projection(rows):
    basis = orthogonal(rows)
    result = []
    for v in ID:
        for x in basis:
            v = add(v, mul(-F(dot(x,v),dot(x,x)),x))
        result.append(v)
    need(result == list(zip(*result)), 'symmetric projection')
    return result


def apply(M,v):
    return tuple(dot(row,v) for row in M)


def inner(a,b):
    return sum(x*y for x,y in zip(a,b))


def times(A,B):
    cols = list(zip(*B))
    return [[inner(v,w) for w in cols] for v in A]


def tr(A):
    return sum(row[i] for i,row in enumerate(A))


def gram(h,r):
    x,y = h*(1-r)/2, h*(1+r)/2
    weights = [1,1,3,h,h,x,y,1,y,x,1,1-h,1-h]
    rows = list(zip(*ROOTS))
    return [tuple(sum(F(t)*a*b for t,a,b in zip(weights,v,w))/4
                  for w in rows) for v in rows]


def subtract(A,B):
    return [add(v,neg(w)) for v,w in zip(A,B)]


def generators(k):
    cuts = [H+O,O+X[0]]+LAWS[k]
    proj = projection(cuts)
    need(16-tr(proj) == (2,5,6,3)[k], 'independent constraints')
    need(len(orthogonal(cuts+ROOTS))-len(orthogonal(cuts))
         == DIMS[k]-4, 'light rank')
    x,y = apply(proj,a),apply(proj,b)
    need(y==b and not dot(x,b),'reflector')
    base = gram(F(0),F(0))
    inc = subtract(gram(F(1),F(0)),base)
    mix = subtract(gram(F(1),F(1)),gram(F(1),F(0)))
    need(mix==[tuple(F(i*l+j*v,2) for v,l in zip(a,b))
              for i,j in zip(a,b)],'mixing rank')
    gen = [times(proj,T) for T in (base,inc,mix)]
    unit,linear,_ = gen
    for vec,w,c in [(b,1,1),(AXIS,1,-1)]+([(LINE,1,0)] if k in (0,3) else []):
        need(apply(proj,vec)==vec and apply(unit,vec)==mul(w,vec)
             and apply(linear,vec)==mul(c,vec), 'invariant line')
    need(not dot(a,AXIS) and not dot(b,AXIS) and not dot(b,LINE)
         and not dot(a,LINE),'line decoupling')
    if not k:
        vis = [row[:8] for row in unit[:8]]
        # Newton sums and rank certify the three nonzero visible eigenvalues.
        M = vis
        for ref in (10, 58, 406):
            need(tr(M)==ref,'visible spectrum')
            M=times(M,vis)
    return gen


def moment(gen,h,r,n):
    # Scale once, then use integer matrices to form powers.
    B = [[p+h*q+h*r*c for p,q,c in zip(*rows)] for rows in zip(*gen)]
    d = lcm(*(x.denominator for row in B for x in row))
    T = [[int(d*x) for x in row] for row in B]
    cur = T
    out = []
    for i in range(1,n+1):
        out.append(4+F(tr(cur),d**i))
        if i<n:
            cur=times(cur,T)
    return out


def det(M):
    R = [list(row) for row in M]
    d = F(1)
    for i in range(len(M)):
        a = next((k for k in range(i,len(R)) if R[k][i]),None)
        if a is None:
            return F(0)
        if a!=i:
            R[i],R[a]=R[a],R[i]
            d = -d
        d *= R[i][i]
        for j in range(i+1,len(R)):
            c=F(R[j][i],R[i][i])
            for k in range(i+1,len(R)):
                R[j][k] -= c*R[i][k]
    return d


def discriminant(k,h,t):
    # Discard the four transverse unit eigenvalues, the two hidden lines,
    # and the indicated fixed part of the visible spectrum.
    n=CORE[k]
    u,v = 2,9
    sums=[n]
    for i,m in enumerate(t,1):
        x = m-4-(1-h)**i-(1+h)**i
        if k in (0,3):
            x -= 1
        if k==0:
            x -= v
        u,v=v,9*v-12*u
        sums.append(x)
    return det([sums[i:i+n] for i in range(n)])


def interpolate(values):
    # Samples at 0,1,... by Newton forward differences.
    coef = [F(0)]*len(values)
    basis = [F(1)]
    for j in range(len(values)):
        for k,c in enumerate(basis):
            coef[k]+=values[0]*c
        values=[y-x for x,y in zip(values,values[1:])]
        basis=[(a-j*b)/(j+1) for a,b in zip([0]+basis,basis+[0])]
    return coef


def positive_on_unit(c, extra=256):
    # Coefficients of (1+x)^d p(x/(1+x)) in increasing d.
    d=len(c)-1
    a=[sum(c[i]*comb(d-i,j-i) for i in range(j+1)) for j in range(d+1)]
    for n in range(extra+1):
        if min(a)>=0 and max(a)>0:
            return d+n
        a=[x+y for x,y in zip([0]+a,a+[0])]
    raise ValueError('sign inconclusive')


def value(c,x):
    return sum(a*x**i for i,a in enumerate(c))


def poly_product(*args):
    y=[F(1)]
    for x in args:
        z=[F(0)]*(len(x)+len(y)-1)
        for i,a in enumerate(x):
            for j,b0 in enumerate(y):
                z[i+j]+=a*b0
        y=z
    return y


def positive(c):
    need(c[0]>0 and sum(c)>0, 'endpoints')
    positive_on_unit(c)


def compare(a,b0,f):
    return [x-f*y for x,y in zip(a,b0,strict=True)]


def ratio_band(p,q):
    endpoints=[value(p,x)/value(q,x) for x in (0,1)]
    lo=min(endpoints)*100000
    hi=max(endpoints)*100000
    m=lo.numerator//lo.denominator-1
    n=hi.numerator//hi.denominator+2
    positive(q)
    positive(compare(p,q,F(m,100000)))
    positive(compare(mul(F(n,100000),q),p,F(1)))
    return m,n


def bands(k,gen,h):
    # Even polynomial in r of degree <= j for a trace of order j.
    # Evaluate at r=0,1,2 and interpolate as a polynomial in r^2.
    v0,v1,v4=[moment(gen,h,i,4) for i in (0,1,2)]
    s1,s2,s3,s4 = [],[],[],[]
    for j,(a0,a1,a4) in enumerate(zip(v0,v1,v4)):
        d=(a4-4*a1+3*a0)/12
        p=[a0,a1-a0-d,d]
        need(not any(p[(j+1)//2+1:]), 'even order')
        (s1,s2,s3,s4)[j].extend(p)
    # Trim factors deliberately so the polynomials being compared agree in length.
    i12=ratio_band(s2,poly_product(s1[:2],s1[:2]))
    i234=ratio_band(poly_product(s2,s4),poly_product(s3,s3))
    return i12,i234

BANDS = [
 [((15850,16051),(117740,118118)),((16448,16546),(117450,117529))],
 [((19142,19363),(116096,116296)),((19620,19726),(115630,115655))],
 [((11085,11537),(107814,112463)),((10733,10956),(103842,106336))],
 [((16441,16703),(118757,119143)),((17033,17161),(118158,118195))],
]
SIG = [
 (20,5,74,4,17,4,1),
 (944,200,2960,344,513,148,64),
 (3801,1260,3676,909,3222,798,441),
 (260,68,809,58,201,56,16),
]


def signature(k,h,r,t):
    a0,a1,b0,b1,b2,b3,d=SIG[k]
    need(d*t[0]==a0+a1*h,'trace')
    need(d*t[1]==b0+b1*h+(b2+b3*r**2)*h**2,'square trace')


def residue(q):
    return q.numerator*pow(q.denominator,-1,P)%P



def finite_error():
    # Bounds for the ideal leading spectra only. At most 500 light units in all.
    # log(4w/L)<26 for w=10^11, L=10. Taylor lower bound for exp(26).
    need(sum(F(26**i,factorial(i)) for i in range(60)) > 4*10**10,'log bound')
    # log 2 = 2 atanh(1/3) > .69
    log2 = 2*(F(1,3)+F(1,81))
    need(log2 > F(69,100),'log2 bound')
    # S1 >=9, 9<S2<82 and S3,S4>5 from Cauchy and N_v<=14.
    for k in range(4):
        a0,a1,b0,b1,b2,b3,d=SIG[k]
        for h in (F(1,2),F(1,3)):
            need(a0+a1*h>=9*d and 9*d<b0+b1*h+b2*h*h and
                 b0+b1*h+(b2+b3)*h*h<82*d,'moment envelope')
    need(F(9**2,14)>5 and F(9**3,14)>25,'moment means')
    w=10**11
    err=F(1,10**27)
    N=500
    L=10
    a=(F(N*L**2*27,w*w)+err)*8*w/9
    d=(F(15*N*L**3*27,8*w**3)+15*err)*8*w*w/(9*log2)
    need(0<a<1 and 0<d<1,'filter denominator')
    e=max((1+d)/(1-a)**2-1,1-(1-d)/(1+a)**2)
    # I < .2
    need(max(r[0][1] for pairs in BANDS for r in pairs)<20000 and
         e/5<F(12,10**5),'inclusive tolerance')
    w=10**12
    d=(F(14*L,w)+F(N*L**5,5*w)+F(w**4,5*10**53))
    err_ang=F(6,5)*(((1+d)/(1-d))**2-1)
    need(max(r[1][1] for pairs in BANDS for r in pairs)<120000 and
         0<d<1 and err_ang<F(6,10**5),'angular tolerance')


def checks():
    finite_error()
    rows = []
    for k in range(4):
        gen=generators(k)
        n=CORE[k]
        d=n*(n-1)
        discr=[]
        for i in range(d+1):
            t=moment(gen,i,0,2*n-2)
            signature(k,i,0,t)
            x=discriminant(k,i,t)
            discr.append(x)
            rows.append([k,i,*map(residue,t[:4]),residue(x)])
        coeff=interpolate(discr)
        need(positive_on_unit(coeff)==(50,30,31,120)[k],'core discriminant')
        need(all(value(coeff,i)==x for i,x in enumerate(discr)),'reinterpolation')
        for i,(h,r) in enumerate(((F(1,2),1),(F(1,3),1),(F(2,3),F(-1,2))),1):
            t=moment(gen,h,r,4)
            signature(k,h,r,t)
            rows.append([k,-i,*map(residue,t),0])
        for j,h in enumerate((F(1,2),F(1,3))):
            need(bands(k,gen,h)==BANDS[k][j],'ratio bands')
        # Independent tests of reflection and the removal of the profile shares.
        for h in map(F,[0,1,2]):
            need(moment(gen,h,-1,4)==moment(gen,h,1,4),'reflection')
            signature(k,h,1,moment(gen,h,1,2))
    for which in range(2):
        vals=sorted(pair[which] for u in BANDS[:3+which] for pair in u)
        need(all(v[1]<w[0] for v,w in zip(vals,vals[1:])), 'separation')
    return rows


if __name__ == "__main__":
    rows=checks()
    need(payload("U63_Moments")==[' '.join(map(str,r)) for r in rows],
         'spectral evidence')
    n=len(formal("SpectralSampling","U63"))
    print("PASS U63.",len(rows),"guest rows and",n,"recorded Lean declarations.")
