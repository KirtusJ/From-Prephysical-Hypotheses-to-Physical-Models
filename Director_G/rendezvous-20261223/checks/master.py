"""Numerical cross-check through the 4x4 density-operator generator.

Needs mpmath. Propagation and trace norms are evaluated in the Pauli model.
Only input parameters and expected sample locations are shared with witness.py.
The exact five-crossing proof does not rely on numerical tolerances.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mpmath import mp
from witness import G, U, V, GAMMA, SIZE, RATES, SAMPLES, check

mp.dps = 85
TOL = mp.mpf("1e-55")  # More than 40 guard digits below the smallest sampled gap.
eye = mp.eye(2)
sigma = [mp.matrix([[0, 1], [1, 0]]), mp.matrix([[0, -mp.j], [mp.j, 0]]),
         mp.matrix([[1, 0], [0, -1]])]
I = range(3)


def num(q):
    return mp.mpf(q.numerator)/q.denominator


def rho(v):
    return (eye + sum((v[i]*sigma[i] for i in I), mp.zeros(2)))/2


def tr(a):
    return sum(a[i, i] for i in range(a.rows))


def liouvillian(h, k):
    def deriv(x):
        y = -mp.j*(h*x-x*h)
        for i in I:
            for j in I:
                p = sigma[j]*sigma[i]
                y += k[i, j]*(sigma[i]*x*sigma[j]-(p*x+x*p)/2)
        return y
    mat = mp.zeros(4)
    for j in range(4):
        e = mp.zeros(2)
        e[j//2, j%2] = 1
        y = deriv(e)
        for i in range(4):
            mat[i, j] = y[i//2, i%2]
    return mat


def distance(evo, r):
    v = evo*mp.matrix([r[i//2, i%2] for i in range(4)])
    out = mp.matrix([[v[0], v[1]], [v[2], v[3]]])
    check(abs(tr(out)-1) < TOL and mp.norm(out-out.H) < TOL, "trace and adjoint")
    check(min(mp.eighe(out, eigvals_only=True)) >= -TOL, "positive state")
    return sum(abs(t) for t in mp.eighe(out-eye/2, eigvals_only=True))/2


def main():
    s = mp.cholesky(mp.matrix([[num(x) for x in row] for row in G])).T
    a = s*mp.diag([-GAMMA-i for i in RATES])*(s**-1)
    k = (a+a.T-tr(a)*mp.eye(3))/4
    check(min(mp.eigsy(k, eigvals_only=True)) > 0, "positive dissipation")
    skew = (a-a.T)/2
    omega = (skew[2, 1], skew[0, 2], skew[1, 0])
    h = sum((omega[i]*sigma[i] for i in I), mp.zeros(2))/2
    L = liouvillian(h, k)
    check(mp.norm(L*mp.matrix([1, 0, 0, 1])) < TOL, "stationarity")
    left, right = [rho(s*mp.matrix([num(U[i]+p*V[i])/SIZE for i in I]))
                   for p in (1, -1)]
    errors, reversals, visible = [], [], []
    print("z  time  D_plus  D_minus  difference")
    for j in range(12, 0, -1):
        z = mp.mpf(j)/12
        t = -mp.log(z)
        evo = mp.expm(t*L)
        a1, a2 = distance(evo, left), distance(evo, right)
        gap = a1-a2
        expected = z**6*(6*z+15)*mp.fprod(6*z-j for j in range(1, 6))/SIZE**2
        errors.append(abs(a1*a1-a2*a2-expected))
        check(errors[-1] < TOL, "factorized prediction versus master equation")
        if j % 2:
            check(num(SAMPLES[len(reversals)]) == z, "bracketing locations")
            reversals.append(mp.sign(gap))
            visible.append(abs(gap))
        elif j < 12:
            check(abs(gap) < TOL, "prescribed tie")
        print(f"{j}/12", *(mp.nstr(x, 13) for x in (t, a1, a2, gap)))
    check(reversals == [1, -1]*3, "sign sequence")
    print("Largest absolute squared-distance discrepancy", mp.nstr(max(errors), 6))
    print("Smallest absolute difference at six probes", mp.nstr(min(visible), 10))


if __name__ == "__main__":
    main()
