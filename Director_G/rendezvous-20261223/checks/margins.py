"""Ball-arithmetic finite tests for the local two-parameter visibility law.

Python + python-flint. Each case starts with a fresh set of six target signs.
Intervals prove each listed strict inequality. They do not prove asymptotics.
"""
from flint import arb, arb_mat, ctx
from itertools import product

ctx.prec = 640
I = range(3)
TIMES = [arb(i)/16 for i in (1, 4, 8, 16, 24, 40)]
PATHS = ("off", "fixed", "other", "plus", "minus")
POWERS = (12, 20, 40, 80)


def check(flag, why):
    if not flag:
        raise ArithmeticError(why)


def certify(M, name):
    for k in range(1, 4):
        minor = arb_mat([[M[i][j] for j in range(k)] for i in range(k)])
        check(minor.det() > 0, name+" leading minor "+str(k))


def one(path, exponent):
    h = arb(1)/(2**exponent)
    a = arb(1)
    b = {"off": arb(3)/2, "fixed": arb(2), "other": 2-2*h,
         "plus": 2-h+h*h, "minus": 2-h-h*h}[path]
    c = a+b-h
    w = 2*b-a-c
    rates = (a, b, c)
    check(0 < a < b < c and abs(w) > 0, "spectrum")
    def row(t):
        def e(r):
            return (-r*t).exp()
        return [e(2*a), e(a+b), e(2*b), (e(a+c)-e(2*b))/w, e(b+c), e(2*c)]
    M = arb_mat([row(t) for t in TIMES])
    target = arb_mat([[(-1)**i] for i in range(6)])
    sol = M.solve(target)
    x, y, z, d, q, f = [sol[i, 0] for i in range(6)]
    k = 64 if path == "off" else 1
    L = 2**18
    p = L/(h.sqrt()*abs(w))
    u = [x, (z-d/w)/k, p]
    v = [arb(1), arb(k), f/p]
    G = [[arb(int(i == j)) for j in I] for i in I]
    for i, j, coeff in [(0, 1, y), (0, 2, d/w), (1, 2, q)]:
        G[i][j] = G[j][i] = coeff/(u[i]*v[j]+u[j]*v[i])
    B = [[(sum(rates)-rates[i]-rates[j])*G[i][j] for j in I] for i in I]
    certify(G, "Gram")
    certify(B, "4K congruence")
    def sq(t, sign):
        vec = [(u[i]/p + sign*v[i])*(-rates[i]*t).exp()/(4*k) for i in I]
        # Direct quadratic forms, including the cancellations of almost equal radii.
        return sum(G[i][j]*vec[i]*vec[j] for i, j in product(I, repeat=2))
    for sign in (-1, 1):
        check(0 < sq(arb(0), sign) < 1, "initial state")
    vals = []
    for i, t in enumerate(TIMES):
        plus, minus = sq(t, 1), sq(t, -1)
        check(0 < plus < 1 and 0 < minus < 1, "evolved states")
        signed = (-1)**i * (plus.sqrt()-minus.sqrt())/2
        check(signed > 0, "strict order")
        vals.append(signed/(h.sqrt()*abs(w)))
    # Identify a certified minimum, never relying on midpoint comparisons for a verdict.
    j = min(range(6), key=lambda i: float(vals[i].mid()))
    check(all(i == j or vals[i] > vals[j] for i in range(6)), "minimum gap")
    return vals[j]


if __name__ == "__main__":
    print("path  h=2^(-n)  min absolute gap / (sqrt(h)*abs(w))")
    for path in PATHS:
        for n in POWERS:
            print(path, n, one(path, n).str(9))
    print("PASS", len(PATHS)*len(POWERS), "valid designs with six alternating orders each")
