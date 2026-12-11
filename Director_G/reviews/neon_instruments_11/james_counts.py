"""Real-state calibration check using James et al., Table 1 and Eq. (3.21) data.

Standard library only. All upper bounds for the Poisson fourth moment are
rounded outwards using integer roots. R is (H-iV)/sqrt(2) in this paper.
"""
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt, prod

COUNTS = ((34749, 324, 17238), (444, 35805, 13171), (16324, 17521, 15132))
PERMS = list(permutations(range(3)))


def determinant(m):
    n = len(m)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               * prod(m[i][p[i]] for i in range(n)) for p in permutations(range(n)))


def ceil_sqrt(k):
    return 0 if k == 0 else 1+isqrt(k-1)


def poisson_box(k):
    # Invert the two one-sided Poisson Chernoff inequalities at x=12.
    # The lower endpoint zero also covers every k smaller than x.
    x = 12
    lower = max(0, k-ceil_sqrt(2*x*k-x*x)) if k>=x else 0
    upper = k+x+ceil_sqrt(2*x*k+x*x)
    return lower,upper


def centered_fourth_bound(m):
    # Assume det(lambda)=0 and nonnegative lambda in the simultaneous box.
    lo = [[poisson_box(k)[0] for k in row] for row in m]
    hi = [[poisson_box(k)[1] for k in row] for row in m]
    variance = cumulant = 0
    for i,j in product(range(3),repeat=2):
        a,b = [v for v in range(3) if v!=i]
        c,d = [v for v in range(3) if v!=j]
        bound = max(abs(lo[a][c]*lo[b][d]-hi[a][d]*hi[b][c]),
                    abs(hi[a][c]*hi[b][d]-lo[a][d]*lo[b][c]))
        variance += bound**2*hi[i][j]
        cumulant += bound**4*hi[i][j]
    root4 = lambda n: ceil_sqrt(ceil_sqrt(n))
    linear = root4(3*variance**2+cumulant)
    l4 = [[root4(k+3*k*k) for k in row] for row in hi]
    remainder = 0
    for perm in PERMS:
        for active in ((0,1),(0,2),(1,2),(0,1,2)):
            remainder += prod((l4 if i in active else hi)[i][perm[i]] for i in range(3))
    # 18*exp(-12) < 18/160000. The exponential inequality follows from
    # the first 21 positive terms of the exponential series (through k=20).
    from math import factorial
    assert sum(F(12**i,factorial(i)) for i in range(21)) > 160000
    return F(linear+remainder,abs(determinant(m)))**4 + F(18,160000)


def minimum_corner(delta):
    # Multiaffinity puts the minimum over a product of intervals at a corner.
    return min(determinant([[COUNTS[i][j]*(1+signs[3*i+j]*delta)
                             for j in range(3)] for i in range(3)])
               for signs in product((-1,1), repeat=9))


def rephased_control():
    # A fixed first-side basis change maps model D to laboratory R. The
    # second analyzer has relative efficiency 9/10 in its D setting.
    H,V,D = ((1,0),(0,1),(1,1))
    gain = F(9,10)
    h,v,r = COUNTS
    a,b = h[:2]
    c,d = v[:2]
    total = a+b+c+d
    x = h[2]/gain-F(a+b,2)
    y = v[2]/gain-F(c+d,2)
    u = r[0]-F(a+c,2)
    w = r[1]-F(b+d,2)
    z = 2*r[2]/gain-F(total,2)-x-y-u-w
    state = ((a,x,u,z),(x,b,0,w),(u,0,c,y),(z,w,y,d))
    for n in range(1,5):
        assert determinant([row[:n] for row in state[:n]]) > 0
    for i,local in enumerate((H,V,D)):
        for j,remote in enumerate((H,V,D)):
            ket = [s*t for s in local for t in remote]
            weight = sum(state[k][l]*ket[k]*ket[l] for k,l in product(range(4),repeat=2))
            measured = F(weight,sum(t*t for t in ket))*(gain if j==2 else 1)
            assert measured == COUNTS[i][j]
    # In this basis the lab's D analyzer on the first arm is circular. On a
    # real second setting it therefore gives half the sum of the H,V reads.
    predicted_d = [F(u+w,2) for u,w in zip(h,v)]
    actual_d = (16901,13441,32028)
    assert len({F(n,mu) for n,mu in zip(actual_d,predicted_d)}) == 3
    print('Nine-cell rephased real fit; held-out D,D prediction', predicted_d[2], 'observed', actual_d[2])


def run():
    rephased_control()
    assert determinant(COUNTS)==934360726437
    a,b,c = COUNTS
    den = a[0]*b[1]-a[1]*b[0]
    u = F(2*(c[0]*b[1]-c[1]*b[0]),den)
    v = F(2*(a[0]*c[1]-a[1]*c[0]),den)
    assert all(u*a[j]+v*b[j]==2*c[j] for j in range(2))
    residual = c[2]-(u*a[2]+v*b[2])/2
    bound = centered_fourth_bound(COUNTS)
    assert bound < F(16,1000)
    lo, hi = F(0), F(2,100)
    for _ in range(12):
        mid=(lo+hi)/2
        if minimum_corner(mid)>0:
            lo=mid
        else:
            hi=mid
    print("Third-setting count excess:",float(residual),"uniform relative margin:",float(lo),float(hi))
    print("Conservative nine-setting Poisson p bound:",float(bound))
    control = ((11,5,8),(3,7,5),(7,6,F(13,2)))
    for gains in ((1,1,1),(2,3,5)):
        assert determinant([[gains[i]*control[i][j]*(1+j) for j in range(3)]
                            for i in range(3)]) == 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    run()
