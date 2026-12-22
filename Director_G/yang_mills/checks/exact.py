"""Exact checks for the spectral and projection lemmas (standard library)."""
from fractions import Fraction as F
from math import comb, prod
from itertools import product
import json


def require(condition, name):
    if not condition:
        raise RuntimeError(name)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def mv(matrix, vector):
    return [dot(row, vector) for row in matrix]


def solve_lower(A, z, y):
    # Solve (zI+A)v=y exactly.
    v = []
    for i, row in enumerate(A):
        v.append((y[i] - dot(row[:i], v)) / (z + row[i]))
    return v


def residues(n):
    w = [F(i + 1, n) for i in range(n)]
    t = [x*x/2 for x in w]
    S = sum(t)
    A = [[t[i] if i == j else w[i]*w[j] if i > j else F(0)
          for j in range(n)] for i in range(n)]
    At = list(zip(*A))
    c = [2*u*prod((u+v)/(u-v) for v in t if u != v) for u in t]
    require(sum(c) == 2*S, "residues at infinity")
    require(all(sum(a/(u+v) for a, v in zip(c,t)) == 1 for u in t),
            "reproducing identity")
    require(all(A[i][j]+At[i][j] == w[i]*w[j] for i in range(n)
                for j in range(n)), "dissipation identity")
    require(sum(a*b/(u+v) for a,u in zip(c,t) for b,v in zip(c,t))
            == 2*S, "integral P^2")
    left = right = w
    # k-th derivatives at y=0 of the interpolating formula.
    for k in range(2*n+2):
        mk = dot(w, left)
        require(mk == sum(a*u**k for a,u in zip(c,t)), "matrix moment")
        require(mk >= (2*S)**(k+1)/prod(range(1, k+2)), "coefficient bound")
        for z in [*t, F(2), F(17, 11)]:
            B = prod((z-u)/(z+u) for u in t)
            Fk = dot(w, solve_lower(A, z, right))
            if k == 0:
                require(Fk == 1-B, "resolvent")
            if z in t:
                require(Fk == z**k, "interpolation")
            next_F = dot(w, solve_lower(A, z, mv(At, right)))
            require(next_F == z*Fk - B*mk, "interpolation ODE")
        left, right = mv(A, left), mv(At, right)
    return n


def alias(n):
    # t=j, E_i=i log(2), i=1..n+2. Gap comparison starts at 2 log(2).
    x = [F(1,2**i) for i in range(1, n+3)]
    a = [1/prod(u-v for v in x if v != u) for u in x]
    p = sum(v for v in a if v > 0)
    require(a[0] > 0 and a[1] < 0 and sum(a) == 0, "positive split")
    for j in range(n+1):
        require(sum(v*u**j for v,u in zip(a,x)) == 0, "exact alias")
    require(sum(v*u**(n+1) for v,u in zip(a,x)) == 1, "next moment")
    return {"last_equal_time": n, "mass_at_log2": str(a[0]/p),
            "next_difference": str(1/p)}


def gaussian(ell):
    # One transformed mode, 2 cosh(theta) = 5/2.
    # Check Dirichlet inverse and the separator correlation exactly.
    R = 2
    D = 3*ell-1
    def s(j):
        return (F(R)**j - F(1,R)**j)/2
    def G(i, j):
        a,b = sorted([i,j])
        return s(a)*s(D-b)/(s(1)*s(D))
    for i in range(1,D):
        for j in range(1,D):
            require(F(5,2)*G(i,j)-G(i-1,j)-G(i+1,j) == int(i == j),
                    "Green matrix recurrence")
    i,j = ell,2*ell-1
    require(G(i,j)**2/(G(i,i)*G(j,j)) == (s(ell)/s(2*ell-1))**2,
            "nearest slice ratio")
    return ell


def patches(k):
    loss = F(0)
    for v in product([-1,0,1], repeat=4):
        mult = prod(k-abs(i) for i in v)
        loss += 1-F(mult,k**4)
    require(loss == 81-(3-F(2,k))**4, "overlap loss")
    return loss


def adversarial():
    # An unchanged measured vector with a silent additional low level.
    full = [F(1), F(1,4), F(1,2)]
    observed = [F(0), F(1), F(0)]
    for n in range(30):
        require(sum(x*x*t**n for x,t in zip(observed,full)) == F(1,4)**n,
                "silent sector")
    require(full[2] > full[1] and observed[2] == 0, "invisible lower energy")
    # Pointwise equality after erasing vacuum, raw positive-time response remains.
    # One node t=1 and threshold log(4). Then S=1, c=2, exp(Delta t)=4.
    # The comparison is all vacuum. Dropping the difference violates J_nu<=2S.
    pure_vacuum = {F(1): F(1)}
    def C(time):
        return sum(weight*x**time for x,weight in pure_vacuum.items())
    raw = 2*4*C(1)
    corrected = 2*4*(C(1)-C(2))
    require(raw > 2 and corrected == 0, "vacuum cancellation")
    # Smooth stationary covariance C(t)=cos(t) at cos(s)=3/5.
    c = F(3,5)
    det = 2*c*c-1 - c*c
    require(det == -F(16,25), "reflection test")
    # Product chain r = 1-1/n^2; at physical time 1 gap goes to zero.
    for n in [4,16,64,256]:
        require(1-F(1,n) <= (1-F(1,n*n))**n < 1, "lost physical rate")
    return {"silent_times":30, "reflection_determinant":str(det),
            "vacuum_raw_and_corrected":[int(raw), int(corrected)]}


def replay():
    losses = {k:patches(k) for k in [2,3,4,16,512,4096]}
    require(losses[4096] < F(1,16) < losses[512], "threshold control")
    return {"residue_sizes":[residues(i) for i in range(1,10)],
            "aliases":[alias(n) for n in [1,3,6,10]],
            "gaussian_ell":[gaussian(i) for i in [4,5,8,13]],
            "patch_margin":str(F(1,16)-losses[4096]),
            "adversarial":adversarial()}


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2, sort_keys=True))
