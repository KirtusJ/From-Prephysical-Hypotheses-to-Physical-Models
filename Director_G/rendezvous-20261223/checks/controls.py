"""Additional exact controls. Uses only the Python standard library."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from witness import check, positive

I = range(3)
ID = [[int(i == j) for j in I] for i in I]


def mul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in I) for j in I] for i in I]


def K4(G, J):
    t = sum(J[i][i] for i in I)
    M = mul(G, J)
    return [[M[i][j]+M[j][i]-t*G[i][j] for j in I] for i in I]


def norm2(G, u):
    return sum(u[i]*u[j]*G[i][j] for i in I for j in I)


def j2():
    p, d = 2**24, 2**20
    m = Q(-d, p-1)
    n = (8*d+70*p*m)/(p-1)
    G = [[1, 0, m], [0, 1200, n], [m, n, 1]]
    check(positive(G), "J2 Gram")
    # The congruence is affine in b. Positivity at both endpoints suffices
    # at log 2 in (1/2,1), by integrating 1/x from 1 to 2.
    for b in (Q(1, 2), Q(1)):
        J = [[-2, 1, 0], [0, -2, 0], [0, 0, -2-b]]
        check(positive(K4(G, J)), "J2 complete positivity")
    def radius(t, sign):
        E = Q(1, 2**t)
        w = [(t+sign*(t-70)), 1+sign, (p-sign)*E]
        return norm2(G, w)/(2*p)**2
    for sign in [-1, 1]:
        check(0 < radius(0, sign) < 1, "J2 state")
    for j, t in enumerate((1, 6, 10, 20, 35, 50)):
        actual = p**2 * (radius(t, 1)-radius(t, -1))
        target = t*t-70*t+1200-Q(d*(t-8), 2**t)-Q(p, 4**t)
        check(actual == target and actual*(-1)**(j+1) > 0, "J2 sign brackets")
        if t == 1:
            check(actual == -523157, "J2 published value")
        print("J2", t, actual)


def j3():
    # Four shifts, including negative lower coefficients in the centered quartic.
    # Center 5, offsets -4, -1, 2, 3. Expand (s+4)(s+1)(s-2)(s-3).
    L = 16
    P, Q1, R = -15, 10, 24
    G = [[4, 0, 0], [0, 2*L*L+P, Q(Q1, 2)],
         [0, Q(Q1, 2), L**4+P*L*L+R]]
    J = [[-1, 1, 0], [0, -1, 1], [0, 0, -1]]
    check(positive(G) and positive(K4(G, J)), "J3 positivity")
    def h(t):
        return Q(t*t, 2), t, 1
    def rad(t, sign):
        u, v = h(t-5+L), h(t-5-L)
        return norm2(G, [(u[i]+sign*v[i])/2048 for i in I])
    check(0 < rad(0, 1) < 1 and 0 < rad(0, -1) < 1, "J3 states")
    # Degree at most four, so five distinct evaluations already prove identity.
    for t in range(11):
        diff = (rad(t, 1)-rad(t, -1))*1024**2
        check(diff == (t-1)*(t-4)*(t-7)*(t-8), "J3 translated product")
    print("J3 ties at 1, 4, 7, 8")


def oscillations():
    # Check G=I realizability and the integer/rational terms in the exact flows.
    A = [[-2, -1, 0], [1, -2, -1], [0, 0, -2]]
    B = [[-2, -2, 0], [Q(1, 2), -2, 0], [0, 0, -2]]
    C = [[-2, -1, 0], [1, -2, 0], [0, 0, -2]]
    for M in (A, B, C):
        check(positive(K4(ID, M)), "oscillatory complete positivity")
    for M, axis in [(A, [1, 0, 1]), (B, [0, 0, 1]), (C, [0, 0, 1])]:
        N = [[M[i][j]+2*ID[i][j] for j in I] for i in I]
        check(all(sum(N[i][j]*axis[j] for j in I) == 0 for i in I), "axis")
        NN = mul(N, N)
        check(all(NN[i][j] == -ID[i][j] for i in I for j in range(2)), "plane")
    # Rational points (cos t, sin t) via a stereographic parameter.
    for r in map(Q, [-3, -2, -1, 0, 1, 2, 3]):
        c, s = (1-r*r)/(1+r*r), 2*r/(1+r*r)
        first = (norm2(ID, [1+c, s, 1])-norm2(ID, [1-c, -s, 1]))/9
        second = norm2(ID, [c, s/2, 0])-Q(5, 8)
        check(first == 4*c/9, "oblique cosine")
        check(second == Q(3, 8)*(c*c-s*s), "axial cosine")
    print("Oscillatory controls passed")


if __name__ == "__main__":
    j2()
    j3()
    oscillations()
