"""E1. Deterministic arithmetic cross-checks, no physical sampling.

Run from this directory or its parent with Python >=3.10, including -IBO.
"""
from fractions import Fraction as F
from itertools import product
from math import comb


def require(ok, tag):
    if not ok:
        raise RuntimeError(tag)


def add(x, y):
    return (x[0]+y[0], x[1]+y[1])


def prod(x, y):
    a,b = x
    c,d = y
    return (a*c-b*d, a*d+b*c-b*d)


def conjugate(x):
    a,b = x
    return (a-b,-b)


def charges(z):
    a,b = z
    return (a*a-a*b+b*b, (a+b)*(a-2*b)*(2*a-b), a*b*(a-b))


def ring_charges(z):
    aa,bb = prod(z,conjugate(z))
    require(bb == 0, "norm")
    a,b = prod(z,prod(z,z))
    require(b%3 == 0, "cubic residue")
    return aa,2*a-b,b//3


def total(tokens):
    return tuple(map(sum, zip(*(charges(z) for z in tokens))))


def hits(raw):
    a,b,c = raw
    # Independent raw count formula for squared norm
    x,y = a-c,b-c
    q,r,h = charges((x,y))
    require(2*q == (a-b)**2+(b-c)**2+(c-a)**2, "counts")
    require((q,r,h) == ring_charges((x,y)), "ring")
    require((q,r,h) == charges((c-b,a-b)), "cycle")
    require(r*r+27*h*h == 4*q**3, "charges")
    require(q >= 0, "positive")


def count_test():
    marks = ((1,0),(0,1),(-1,-1))
    count = 0
    for raw in product(range(13), repeat=3):
        hits(raw)
        hits(tuple(j+5 for j in raw))
        count += 1
    for x in product(range(-8,9), repeat=2):
        require(total([add(x,y) for y in marks]) ==
                total([x]*3+list(marks)), "pool")
    # Alter the last direction. Some contexts (including 0) cannot see it.
    bad = ((1,0),(0,1),(-1,0))
    left = total([add((1,0),z) for z in bad])
    right = total([(1,0)]*3+list(bad))
    require(left != right, "direction adverse")
    require(total([(2,1)]) == (3,0,2), "A")
    require(total([(1,0)]*3) == (3,6,0), "B")
    for n in (1,2,3,10,17):
        for m in (1, 27*n*n, 36*n*n+6*n, 36*n*n+6*n+1):
            # Whether the joint NECESSARY inequality holds. No sufficiency.
            s = tuple(m*((1+3*n)*x-n*y)
                      for x,y in zip(charges((1,0)),charges((2,1))))
            q,r,h = s
            require((r*r+27*h*h <= 4*q**3) ==
                    (m >= 36*n*n+6*n+1), "budget")
    # Raw local mark change. On isolated marks these agree.
    # H=the normalized all-ones matrix, compared with I/2.
    def same(x,y):
        return F(charges(add(x,y))[0],2)
    def separate(x,y):
        return F(charges(x)[0]+charges(y)[0],2)
    for k in marks:
        require(same(k,(0,0)) == separate(k,(0,0)), "isolated")
    require(same(marks[0],marks[0]) == 2 and
            same(marks[0],marks[1]) == F(1,2) and
            separate(marks[0],marks[1]) == 1, "relative cycle")
    return count


def depth(N):
    def f(x):
        q,r,h = charges(x)
        ans = F(q) + (F(h,N+2) if q <= (N+2)**2 else 0)
        require(ans >= 0, "depth sign")
        return ans
    count = 0
    for x in product(range(-2*N,2*N+1),repeat=2):
        if charges(x)[0] > N*N:
            continue
        for s in (1,2):
            marks = ((s,0),(0,s),(-s,-s))
            require(sum(f(add(x,k))-f(x) for k in marks) == 3*s*s,
                    "finite pool")
            count += 1
    v = sum((-1)**(3-i-j)*comb(2,i)*f((i,j))
            for i in range(3) for j in range(2))
    require(v == F(2,N+2), "third")
    # Just outside the square-only region positivity fails for uncut cubic
    a = 2*(N+2)
    q,_,h = charges((a,2*a))
    require(q+F(h,N+2)<0 and f((a,2*a)) == q, "uncut sign")
    return count


def recovery_control():
    # Finite subcase of the monomial collision calculation.
    # Exact count distribution at p=(1/3,2/3). Two generators +2,-1.
    for n in (4,6,12,26,60):
        for r,s in product(range(3),repeat=2):
            t = r+s
            measure = sum(F(comb(n,i)*2**(n-i),3**n) *
                          F(i*3,n)**r*F((n-i)*3,2*n)**s *
                          ((1+3*i-n)**2-2*n)
                          for i in range(n+1))
            # Direct ordered surjection count, separating collisions.
            rhs = F(0)
            for h,j in product(range(r+1),range(s+1)):
                def onto(k,a):
                    return sum((-1)**u*comb(a,u)*(a-u)**k
                               for u in range(a+1))
                mult = comb(n,h)*comb(n-h,j)*onto(r,h)*onto(s,j)
                norm = F(3**(t-h-j),n**t*2**(s-j))
                rhs += mult*norm*((1+2*h-j)**2-2*(h+j))
            require(rhs == measure, "collision")
    # Failure with one scale only
    def f(a,b):
        return F(3,2)**a * F(1,2)**b - 1+a+b
    inc = lambda i,j,k: (f(i+k,j)+f(i,j+k))/2-f(i,j)
    require(inc(0,0,1)==inc(2,3,1)==1 and inc(0,0,2)!=inc(2,3,2),
            "missing scale")
    require(sum((-1)**(3-i)*comb(3,i)*f(i,0) for i in range(4))
            == F(1,8), "third adverse")


if __name__ == "__main__":
    print("raw arrays",count_test())
    print("finite pooled contexts and scales",sum(depth(t) for t in (1,2,7,12,24)))
    recovery_control()
    print("45 exact collision comparisons and specific adverse controls passed")
