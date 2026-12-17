"""Exact finite checks for the Cartan direction results. Python standard library.

Indexing is zero-based. P(x)[i]=x[p[i]]. On the trace-free real space E,
J(c)=I+(c-1)vv^t/30 is I+k vv^t/25 when c=1+6k/5. All arithmetic below
is integral or rational, including the unbounded integer k obstruction.
"""
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt


def check(v,msg):
    if not v:
        raise ArithmeticError(msg)


V=(2,2,2,-3,-3)
P=tuple(permutations(range(5)))
SWAP=(0,1,4,3,2)


def perm(p,x):
    return tuple(x[t] for t in p)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def act(p,x,k):
    a=F(k,25)*dot(V,x)
    return perm(p,tuple(f+a*g for f,g in zip(x,V,strict=True)))


def matrix(p,k):
    # First four coordinates of E with x5 = -sum(x1,...,x4).
    cols=[act(p,tuple(int(j==i) for j in range(4))+(-1,),k)[:4] for i in range(4)]
    return list(zip(*cols))


def charpoly(A):
    # Coefficients ordered from constant term up, by the Leibniz formula.
    total=[F(0)]*5
    for p in permutations(range(4)):
        sign=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        a=[F(sign)]
        for i,j in enumerate(p):
            a=[x*(-A[i][j])+y*(i==j) for x,y in zip(a+[0],[0]+a)]
        total=[n+m for n,m in zip(total,a,strict=True)]
    return total

def irreducible_mod(a,p):
    # Monic quartic. Reducibility implies a factor of degree 1 or 2.
    for d in [1,2]:
        for coeffs in product(range(p), repeat=d):
            rem=[int(x)%p for x in a]
            for j in range(4,d-1,-1):
                for i,q in enumerate(coeffs):
                    rem[j-d+i]=(rem[j-d+i]-q*rem[j])%p
            if not any(rem[:d]):
                return False
    return True


def example(p,k,a,prime,left):
    f=charpoly(matrix(p,k))
    check(f==[F(x,a[-1]) for x in a],"polynomial")
    check(a[-1]%prime and irreducible_mod(a,prime),"irreducibility")
    def evaluate(x):
        return sum(q*x**i for i,q in enumerate(a))
    check(evaluate(left)*evaluate(left+1)<0,"real root")
    print("k",k,"permuted indices",p,"monic coefficients",*[str(x) for x in f])


def integer_roots(a,b,c):
    # Nonzero polynomial a + b k + c k².
    check((a,b,c)!=(0,0,0),"identically zero")
    if not c:
        return {-a//b} if b and a%b==0 else set()
    disc=b*b-4*a*c
    if disc<0 or isqrt(disc)**2!=disc:
        return set()
    return {u//(2*c) for u in (-b-isqrt(disc),-b+isqrt(disc)) if u%(2*c)==0}


def entries(p,q,v,w):
    # [P(25I+k vv^t),Q(25I+k ww^t)] in the entire coordinate space.
    pv,qw=perm(p,v),perm(q,w)
    pinv,qinv=[tuple(a.index(i) for i in range(5)) for a in (p,q)]
    vw,wv=dot(v,qw),dot(w,pv)
    for i,j in product(range(5),repeat=2):
        yield (625*((q[p[i]]==j)-(p[q[i]]==j)),
               25*(qw[p[i]]*w[j]+pv[i]*v[qinv[j]]-pv[q[i]]*v[j]-qw[i]*w[pinv[j]]),
               pv[i]*vw*w[j]-qw[i]*wv*v[j])


def commuting(p,q,v,w):
    choices=None
    for f in entries(p,q,v,w):
        if any(f):
            roots=integer_roots(*f)
            choices=roots if choices is None else choices & roots
            if not choices:
                break
    return choices  # None means every integer


def compose_test(p,q,v,w,k):
    def M(p,v):
        return [[25*(p[i]==j)+k*v[p[i]]*v[j] for j in range(5)] for i in range(5)]
    a,b=M(p,v),M(q,w)
    c=[dot(row,col) for row in a for col in zip(*b)]
    d=[dot(row,col) for row in b for col in zip(*a)]
    coeffs=[a0+a1*k+a2*k*k for a0,a1,a2 in entries(p,q,v,w)]
    check(coeffs==[u-t for u,t in zip(c,d,strict=True)],"commutator coefficients")


def pair_test(w):
    seen,ordinary=0,0
    for p,q in product(P,repeat=2):
        roots=commuting(p,q,V,w)
        check(roots in (set(),{0}),"commuting ambiguity")
        ordinary+=len(roots)
        seen+=1
    check(seen==14400 and ordinary==840,"pair count")
    print(seen,"permutation pairs with w =",w,ordinary,"commute only at k=0")


def second_moment(x,k):
    y=act(P[0],x,k)
    return dot(y,y)


def main():
    check(len(P)==120 and dot(V,V)==30,"A4")
    example((1,2,3,0,4),5,[-7,-1,-1,-1,1],2,2)
    example((1,2,3,4,0),-1,[-1,-2,2,6,5],3,0)
    check([second_moment(x,5) for x in ((1,-1,0,0,0),(1,0,0,-1,0))]==[2,42],
          "twisted defining representation")
    check(integer_roots(-7,6,1)=={1,-7} and integer_roots(-1,0,4)==set()
          and integer_roots(1,-1,0)=={1} and integer_roots(3,0,0)==set(),"integer roots")
    check(commuting(P[0],P[0],V,V) is None,"same orientation")
    for w in [perm(SWAP,V),(-3,-3,2,2,2)]:
        for i in (0,7,22,57,90,119):
            for k in (-3,0,4):
                compose_test(P[i],P[119-i],V,w,k)
        pair_test(w)


if __name__=="__main__":
    main()
