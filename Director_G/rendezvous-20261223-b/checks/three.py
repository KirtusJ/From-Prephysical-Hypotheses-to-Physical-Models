"""Exact three-state certificate. Python >=3.10, standard library only."""
from fractions import Fraction as F

I = range(3)
PI = tuple(F(i, 9) for i in (4, 4, 1))
GEN = tuple(tuple(F(i, 9) for i in row) for row in
            ((-11, 10, 4), (10, -14, 16), (1, 4, -20)))
U, V = (2, -1, -1), (-1, 2, -1)
X = tuple(F(i, 54) for i in (22, 31, 1))
Y = tuple(F(i, 144) for i in (74, 49, 21))
ROOTS = (F(6, 13), F(2, 3), F(3, 2), F(13, 6))
PROBES = (F(3), F(2), F(1), F(1, 2), F(1, 4))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def act(Q, x):
    return tuple(sum(Q[i][j]*x[j] for j in I) for i in I)


def validate(Q, pi, u, v, a, b):
    check(sum(pi) == 1 and min(pi) > 0, "stationary law")
    check(all(sum(Q[i][j] for i in I) == 0 for j in I), "column sums")
    check(all(Q[i][j] > 0 for i in I for j in I if i != j), "positive rates")
    check(all(Q[i][j]*pi[j] == Q[j][i]*pi[i] for i in I for j in I), "balance")
    check(act(Q, pi) == (0, 0, 0), "stationarity")
    for z, rate in ((u, a), (v, b)):
        check(sum(z) == 0 and any(z), "nonzero deviation")
        check(act(Q, z) == tuple(-rate*t for t in z), "decay mode")


def tv(z):
    return sum(map(abs, z))/2


def segments(u, v, factor, k, end):
    """All affine cells of TV(u+s v)-factor*TV(u-k*s v), 0<=s<=end."""
    knots = {F(0), end}
    for t in (F(1), -k):
        for i in I:
            if t*v[i]:
                s = -F(u[i])/(t*v[i])
                if 0 < s < end:
                    knots.add(s)
    breaks = sorted(knots)

    def delta(s):
        return tv([u[i]+s*v[i] for i in I])-factor*tv([u[i]-s*k*v[i] for i in I])

    rows = []
    for lo, hi in zip(breaks, breaks[1:]):
        slope = (delta(hi)-delta(lo))/(hi-lo)
        intercept = delta(lo)-slope*lo
        root = -intercept/slope if slope else None
        if root is not None and not lo < root < hi:
            root = None
        rows.append((lo, hi, intercept, slope, root))
    return rows, delta


def main():
    validate(GEN, PI, U, V, 2, 3)
    for z, scale, sign in [(X, F(1, 54), 1), (Y, F(5, 432), -1)]:
        check(min(z) > 0 and sum(z) == 1, "initial probability")
        check(z == tuple(PI[i]+scale*(U[i]+4*sign*V[i]) for i in I), "decomposition")
    rows, delta = segments(U, V, F(5, 8), F(1), F(4))
    check(tuple(r[-1] for r in rows) == ROOTS, "exact roots")
    print("Lower, upper, intercept, slope, interior zero (increasing s)")
    for row in rows:
        check(row[-2] and delta(row[-1]) == 0, "simple tie")
        print(*row)
    print("s, actual signed TV gap (increasing physical time)")
    for i, s in enumerate(PROBES):
        actual = (s/4)**2*delta(s)/54
        check((-1)**i * actual > 0, "alternation")
        print(s, actual)
    print("PASS 4 strict transverse reversals")


if __name__ == "__main__":
    main()
