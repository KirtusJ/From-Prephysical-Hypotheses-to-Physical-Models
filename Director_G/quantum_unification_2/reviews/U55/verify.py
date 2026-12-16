"""U55. Forward equal-helicity matter cut and local mass reconstruction.

Python 3.10+ standard library. Rational Taylor data and rational intervals.
The verifier tests finite arithmetic, not any gravity completion.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial, isqrt, prod

ZERO = Q(0)
ONE = Q(1)


def need(x, msg):
    if not x:
        raise RuntimeError(msg)


# Ordinary power series about u=1. The last valid order is len(a)-1.
def const(x, n):
    return [Q(x)] + [ZERO] * n


def plus(*args):
    return list(map(sum, zip(*args)))


def scale(a, c):
    return [x*c for x in a]


def mul(a, b):
    return [sum(a[i]*b[j-i] for i in range(j+1))
            for j in range(min(len(a), len(b)))]


def power(a, n):
    b = const(1, len(a)-1)
    for _ in range(n):
        b = mul(b, a)
    return b


def sqrt(a, root):
    need(root > 0 and root**2 == a[0], "root control")
    b = [root]
    for j in range(1, len(a)):
        b.append((a[j] - sum(b[i]*b[j-i] for i in range(1, j))) / (2*root))
    return b


def deriv(a, n=1):
    for _ in range(n):
        a = [i*x for i, x in enumerate(a) if i]
    return a


def series(beta, N, k=0):
    # beta is the velocity at u=1 and z=4m^2/s0.  G=beta*integral.
    u = const(1, N)
    u[1] = ONE
    inv = [Q((-1)**j) for j in range(N+1)]
    z = 1-beta**2
    v = sqrt(plus(const(1, N), scale(inv, -z)), beta)
    d = mul(deriv(v), scale(u, 1/z))
    atanh = [Q(k)] + [x/(i+1) for i, x in enumerate(d)]
    G = scale(plus(atanh, scale(mul(v, u), 1/z)), Q(1, 2))
    return G, scale(inv, z/4)


def spinpoly(r, ns, nf, nv):
    return plus(scale(power(r, 4), ns-2*nf+3*nv),
                scale(power(r, 3), nf-4*nv),
                scale(power(r, 2), nv))


def spincheck(beta):
    z = 1-beta**2
    r = z/4
    y = (1+beta)/(1-beta)
    # Symmetric powers of the 2 by 2 spinor pairing.
    entries = [r**4 * sum(y**(j-2*h) for h in range(j+1)) for j in range(3)]
    need(entries == [r**4, r**3*(1-2*r), r**2*(1-4*r+3*r*r)], "spin sums")
    need(2*entries[0]+entries[1] == r**3, "chiral")
    need(entries[0]+2*entries[1]+entries[2] == r*r*(1-2*r), "massive vector")
    need(2*entries[0] != entries[1], "spin-degeneracy control")


def raw(data, n, offset):
    out = const(0, n)
    for k, (beta, counts) in enumerate(data.items()):
        spincheck(beta)
        G, r = series(beta, n, (k+1)*offset)
        out = plus(out, mul(G, spinpoly(r, *counts)))
    return out


def signal(B, model):
    n = len(B)-1
    u = const(1, n)
    u[1] = ONE
    root = sqrt(u, ONE)
    if model == 5:
        H = scale(mul(mul(u, root), deriv(mul(power(u, 4), B), 3)), 8)
    elif model == 3:
        H = scale(mul(root, deriv(mul(power(u, 3), B), 2)), 4)
    else:
        H = scale(mul(sqrt([Q((-1)**j) for j in range(n+1)], ONE),
                      deriv(mul(power(u, 3), B))), 128)
    alpha = Q(2-model, 2)
    out, factor = [], ONE
    for i, x in enumerate(H):
        out.append(factor*x)
        factor *= -(i+1)/(alpha+i)
    return out


# Check a finite input by recovering the unique shortest linear recurrence.
def solve(rows, b):
    n = len(b)
    need(len(rows) == n and all(len(r) == n for r in rows), "square")
    A = [r[:] + [y] for r, y in zip(rows, b)]
    for j in range(n):
        i = next((k for k in range(j, n) if A[k][j]), None)
        need(i is not None, "singular system")
        A[i], A[j] = A[j], A[i]
        a = A[j][j]
        A[j] = [x/a for x in A[j]]
        for i in range(j+1, n):
            a = A[i][j]
            if a:
                A[i] = [x-a*y for x, y in zip(A[i], A[j])]
    sol = [ZERO] * n
    for j in reversed(range(n)):
        sol[j] = A[j][-1]-sum(A[j][i]*sol[i] for i in range(j+1, n))
    return sol


def divide(f, x):
    g = [f[-1]]
    for a in reversed(f[1:-1]):
        g.append(a+x*g[-1])
    need(not f[0]+x*g[-1], "wrong pole")
    return g[::-1]


def paired(c, v):
    return 2*c+v, c+2*v, v


def recover(data, model):
    q = len(data)*model
    n = 2*q + (model+1)//2
    m = signal(raw(data, n, 0), model)
    need(m == signal(raw(data, n, 7), model), "constant subtraction")
    need(len(m) == 2*q+1, "held-out moment")
    rows = [m[k:k+q] for k in range(q)]
    recurrence = solve(rows, [-v for v in m[q:2*q]])+[ONE]
    for k in range(q+1):
        need(not sum(a*b for a,b in zip(recurrence,m[k:])), "recurrence")
    # A perturbation strictly confined to the check datum must be seen.
    bad = m[q:-1]+[m[-1]+Q(1,10**30)]
    need(sum(a*b for a,b in zip(recurrence,bad)), "mutated held-out datum")
    for beta in data:
        for _ in range(model):
            recurrence = divide(recurrence, 1/beta**2)
    need(recurrence == [ONE], "degree")
    alpha = Q(2-model, 2)
    cols = []
    for beta in data:
        for j in range(model):
            # Coefficient of (u-z)^(-alpha-j) in the moment basis.
            c = [beta**int(-2*(alpha+j))]
            for k in range(q-1):
                c.append(c[-1]*(alpha+j+k)/(alpha+k)/beta**2)
            cols.append(c)
    coeff = solve([list(row) for row in zip(*cols)], m[:q])
    for t, (beta, counts) in enumerate(data.items()):
        x = coeff[t*model:(t+1)*model]
        z = 1-beta**2
        if model == 3:
            v = 16*x[1]/(3*z*z)
            c = -64*x[2]/z**3-2*v
            need(paired(c,v) == counts and x[0] == v*z/4, "multiplets")
        elif model == 5:
            p, q1, q2 = x[4]/(3*z), x[3], x[2]
            derivative = (4*p-q1)/(3*z)
            leading = (q2+2*derivative)/(15*z)
            nv = 16*leading/z**2
            nf = 64*derivative/z**3 - 4*nv
            ns = 256*p/z**4 - 2*nf - 3*nv
            need((ns,nf,nv) == counts, "spins")
            need((x[0],x[1]) == (24*leading/z,40*leading), "polynomial remainder")
        else:
            need(paired(x[0]/z**2, 0) == counts, "singlet")
    print("rank", q, "distinct masses", len(data), "block", model, "extra moment OK")


def labels():
    table = {}
    for adj in (0, 1):
        for trip in (0, 1):
            for extra in range(5):
                key = adj*11+trip*6+extra
                need(key not in table, "heavy tags")
                table[key] = (adj,trip,extra)
    need(len(table) == 20 and table[11] == (1,0,0), "tag table")
    need(6+5 == 11, "one more singlet breaks this argument")
    # Rational open velocities.  v=3/5, sigma=23/35, sigma1=173/175, H=5/13.
    a, b, c, d = Q(3,5), Q(23,35), Q(173,175), Q(5,13)
    need(1-b*b == 25*(1-c*c), "adjoint singlet ratio")
    heavy = {a:paired(0,12), b:paired(11,0), c:paired(1,0), d:paired(6,0)}
    for beta in [Q(4,5),Q(7,25),Q(8,17)]:
        heavy[beta] = paired(1,0)
    need(tuple(map(sum,zip(*heavy.values()))) == (54,45,12), "heavy degrees")
    recover(heavy, 3)
    # Mixed nondegenerate-spin control with the broken-phase multiplicities.
    mix = {a:(20,25,8), b:(11,14,0), c:(104,48,0), d:(17,19,4)}
    need(tuple(map(sum,zip(*mix.values()))) == (152,106,12), "unpaired census")
    recover(mix, 5)
    # Coalescing two singlets reduces the true rank.
    recover({Q(3,5):paired(2,0),Q(4,5):paired(1,0)}, 1)


def detector(betas):
    data = {b:paired(betas.count(b),0) for b in betas}
    m = signal(raw(data, 3, -4), 1)
    jets = [sum((-1)**(k-j)*comb(k,j)*m[j] for j in range(k+1)) for k in range(3)]
    x = [1/b**2-1 for b in betas]
    need(jets == [sum(t**(k+2)*b**3 for b,t in zip(betas,x)) for k in range(3)], "moments")
    return jets


def inverse_tests():
    # All nonzero full-size minors of the derivative coefficient matrix.
    for n in range(1,4):
        rows = [[(i+2)*2 if j==i else 2*i+1 if j==i+1 else 0
                 for j in range(n+1)] for i in range(n)]
        for cols in combinations(range(n+1),n):
            A = [[row[k] for k in cols] for row in rows]
            a = sum((-1)**j*a*minor(A[1:],j) for j,a in enumerate(A[0]))
            need(a > 0, "Chebyshev minors")
    a, b = Q(3,5), Q(4,5)
    out = [detector(x) for x in ([a,b,b],[a,a,b])]
    print("three invariant tests",*[[str(q) for q in row] for row in out])
    diff = [t-r for r,t in zip(*out)]
    need(diff[0] == Q(781,1500), "first discrepancy")
    print("discrepancy",*[str(x) for x in diff])


def minor(A, j):
    if not A:
        return 1
    A = [r[:j]+r[j+1:] for r in A]
    return A[0][0] if len(A)==1 else A[0][0]*A[1][1]-A[0][1]*A[1][0]


# Arithmetic for the finite-window comparison. No transcendental floats
# enter the checks. G uses two different positive series.
def unitlog(y):
    need(1 <= y <= 2, "log reduction")
    t = (y-1)/(y+1)
    b = 44
    low = 2*sum(t**(2*i+1)/(2*i+1) for i in range(b))
    return low, low+2*t**(2*b+1)/((2*b+1)*(1-t*t))


def log(y):
    need(y >= 1, "positive range")
    t = 0
    while y > 2:
        y /= 2
        t += 1
    return tuple(a+t*b for a,b in zip(unitlog(y),unitlog(Q(2))))


def atan_inv(q):
    x = Q(1,q)
    n = 24
    low = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
    return low, low+x**(2*n+1)/(2*n+1)


def pival():
    a, b = atan_inv(5)
    c, d = atan_inv(239)
    return 16*a-4*d, 16*b-4*c


def G(beta):
    return tuple(beta/(2*(1-beta**2))+p/4
                 for p in log((1+beta)/(1-beta)))


def Gcheck(beta):
    n = 64
    x = sum(Q(i+1,2*i+1)*beta**(2*i+1) for i in range(n))
    low, high = G(beta)
    need(x < low <= high < x+beta**(2*n+1)/(1-beta**2), "integral check")


def interval(r, c, v):
    need(0 < r < Q(1,4), "open threshold")
    scale = 10**23
    a = 1-4*r
    n = isqrt(a.numerator*scale**2//a.denominator)
    b = Q(n,scale)
    need(b*b <= a < (b+1/Q(scale))**2, "root")
    t = c*r**3+v*r*r*(1-2*r)
    return G(b)[0]*t, G(b+1/Q(scale))[1]*t


def bound(y, x0, x1, tag):
    a, b = y
    need(Q(x0) < a <= b < Q(x1), tag)
    need(b-a < Q(1,10**18), "interval width")
    print(tag, format(float(a),".11g"))


def four_samples():
    # Masses in 1e13 GeV units with E0=10 units.
    pts = [ONE,Q(5,4),Q(3,2),Q(2)]
    def scaled(u, ma):
        return tuple(u**3*a for a in interval(ma**2/(100*u),1,0))
    def difference(x,y):
        return x[0]-y[1], x[1]-y[0]
    gap = [difference(scaled(u,4),scaled(u,3)) for u in pts]
    out = [difference(b,a) for a,b in zip(gap,gap[1:])]
    for g, cap in zip(out,[918,802,1447]):
        bound(g,Q(cap-1,10**6),Q(cap,10**6),"four-point gap")
    need(min(y[0] for y in out) > Q(4,5000), "scaled tolerance")
    # Kernel after differentiation in the squared mass.
    # (2+k)*binom(2k,k)/4^k is strictly positive at every order.
    # Check a strict lower bound for the leading Cauchy-Binet term.
    for n in range(1,4):
        u = list(reversed(pts[1:]))[:n]
        z = [Q(1,5),Q(9,25),Q(16,25)][:n]
        vand = lambda x: prod(v-w for i,v in enumerate(x) for w in x[:i])
        t = prod(Q((k+2)*comb(2*k,k),4**k) for k in range(n))
        need(t*vand([1/x for x in u])*vand(z) > 0, "strict minors")


def regulators():
    # R' = y^2 exp(-y) * [1/2+t*(3-(y-3)^2)].
    # Basis unit B=1, y=2x. Integrate R' by parts at zero mass.
    def exp_int(n, q=ONE):
        return factorial(n)/q**(n+1)
    norm = 2*Q(1,2)*exp_int(1)
    need(norm == 1, "base profile leading term")
    for t in [ZERO, Q(-1,12), Q(-1,6)]:
        need(t <= 0 and Q(1,2)+3*t >= 0, "monotone")
        shift = 2*t*(-exp_int(3)+6*exp_int(2)-6*exp_int(1))
        need(norm+shift == 1, "equal normalization")
        vals = []
        for p in [ZERO, Q(1,100), Q(1,10)]:
            q = 1+p/2
            diff = 2*t*(exp_int(2,q)-2*exp_int(1,q))
            need(diff == -2*t*p/q**3, "scheme shift")
            vals.append(diff)
        need((vals[1] == vals[2]) == (t == 0), "scheme difference")


def partial_checks():
    # Integral over log s for the algebraic kernel r^k G.
    def Ik(k):
        J = sum(Q((-1)**j*comb(k-1,j),2*j+1) for j in range(k))
        return J*(Q(1,2*k-2)+Q(1,2*k))/4**k
    a, b, c = map(Ik,(2,3,4))
    need((a,b,c) == (Q(1,32),Q(1,288),Q(1,1920)), "kernel integral")
    need((5760*c,5760*(b-2*c),5760*(a-4*b+3*c)) == (3,14,109), "spin weights")
    need((288*b,288*(a-2*b)) == (1,7), "multiplet weights")
    need(21+7*12 == 105, "heavy sector")
    need(3*36*Q(1,5)**4 == Q(108,625), "threshold omission")
    for b in [Q(3,5), Q(4,5)]:
        Gcheck(b)
    pl, ph = pival()
    M = 2435*10**15
    V = 3*10**15
    E = 35*10**15
    m = [5*V*x for x in [Q(7,10),Q(3,5),Q(3,25),Q(11,10)]]
    need(25*m[2]**2 == m[1]**2 and
         103*max(E**2,30*V**2,*[t*t for t in m]) < M**2, "A3 masses")
    weights = [(0,12),(11,0),(1,0),(6,0)]
    pieces = [interval((a/E)**2,c,v) for a,(c,v) in zip(m,weights)]
    lo, hi = map(sum, zip(*pieces))
    print("A2 component values",*[format(float(a),".11g") for a,b in pieces])
    bound((lo,hi),"0.16329207023","0.16329207025","A2 B")
    t = Q(E,M)**4/2
    bound((t*lo/ph,t*hi/pl),"1.109331e-9","1.109333e-9","A2 absorptive part")
    # Matter cut is small even at the nominal edge. No control of EFT errors here.
    envelope = Q(152,256)+Q(106,128)+Q(12,16)
    need(envelope == Q(139,64), "uniform matter bound")
    bound((envelope/(2*ph*103**2),envelope/(2*pl*103**2)),
          "3.2e-5","3.3e-5","uniform coefficient bound")
    # Compare the printed massless-limit coefficients in eq. (4.15) of CHL.
    w = 152+Q("5.6")*53+12*(Q("9.2")+Q("8.2"))
    need(w == Q("657.6"), "dispersive weights")
    bound((w/(8*ph*103),w/(8*pl*103)), "0.25","0.26","CHL light weight")
    bound(tuple(Q("1429.6")*a-Q("1735.6") for a in log(Q(100))),
          "4800","4900","CHL comparison side")


if __name__ == "__main__":
    labels()
    inverse_tests()
    four_samples()
    regulators()
    partial_checks()
    print("U55 PASS")
