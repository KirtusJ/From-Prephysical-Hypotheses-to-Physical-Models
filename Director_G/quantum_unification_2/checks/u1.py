"""Independent rational check for U1. Standard library, Python 3.11+.

Run with python -IBO checks/u1.py. No untrusted source is executed by the
archive reader. Use verify_lean.py and guest/run.py for fresh executions.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import need, formal, payload

S = 10**8
CASES = [(1000,1000,22), (999,1000,22), (1001,1000,22),
         (500,500,22), (500,2000,22), (2000,500,22), (2000,2000,22),
         (2000,2000,10), (2000,2000,30), (2000,2000,37), (2000,2000,38),
         (2000,2000,50), (500,2000,30), (875,1120,47), (1973,508,21)]


def bounds(A, B, n=160):
    # Unlike the guest use -log(1-q), q = 1 - min(a,b)/max(a,b).
    # log is positive here. The prefactor uses the original order.
    a, b = F(A, 1000), F(B, 1000)
    if a == b:
        return a, a
    q = 1 - min(a,b)/max(a,b)
    need(0 < q <= F(3,4), "log argument")
    total = 0
    term = q
    for k in range(1,n+1):
        total += term/k
        term *= q
    coeff = 2*a*b*b/abs(a*a-b*b)
    limit = coeff*total, coeff*(total + term/(n+1)/(1-q))
    need(limit[1]-limit[0] < F(1,10**19), "increase order")
    return limit


def check(rows):
    need(len(rows) == len(CASES), "sample size")
    widths = []
    for case,row in zip(CASES,rows,strict=True):
        A,B,T,l,h,f,g = map(int,row.split())
        need(case == (A,B,T), "changed inputs")
        p,q = bounds(A,B)
        s = F(20*T,100+T*T)
        need(l <= p*S <= q*S <= h and 0 <= h-l <= 90, "loop enclosure")
        need(f <= p*s*S <= q*s*S <= g and 0 <= g-f <= 90, "response enclosure")
        widths.append(g-f)
    return max(widths)


def algebra():
    # The null and adjoint responses, with off-plane and wrong-sign controls.
    e = F(55,73)
    need(2*F(11,5)/(1+F(11,5)**2) == e and 1+e == F(128,73), "benchmark")
    need(S*F(9,25)**25 < 51*F(16,25), "guest series tail")
    need(bounds(2000,500)[0]*4 == bounds(500,2000)[0], "asymmetry")
    def r(x,y,z):
        return 5*x-3*y+10*z
    for m in (1, 150, 350, 1000):
        for L in (0,m*e,m*F(6,5),2*m):
            for d in (0,F(-7,101)*m,F(1,499)*m):
                x,y,z = F(33*m+3*L,5)-d, m+L-3*d, -3*m+2*d
                need(r(x,y,z)==24*d, "projection")
                need(r(x,y,-z)!=24*d and r(x+1,y,z)!=24*d, "adverse control")
    # Check the matching projection on a full basis of its seven inputs.
    for j in range(7):
        X,M,A,B,H,d,L = [F(int(i==j)) for i in range(7)]
        x = X - 10*M + 10*(A-B) + 2*H/5 - d + 3*L/5
        y = X - 6*M + 6*A - 4*B - 3*d + L
        z = X - 4*M + 4*A - B + H + 2*d
        need(r(x,y,z)==12*(X-6*M+6*A-4*B+H+2*d), "matching")
    return e


def main():
    rows = payload("U1_Threshold")
    width = check(rows)
    e = algebra()
    names = formal("HiggsThreshold","U1")
    need(len(names)==20 and {"inverse_test","attainable","matching_projection"} <= set(names),
         "theorem coverage")
    for i,j in ((0,-1),(1,-2),(2,3),(5,4),(11,0)):
        alt = rows.copy()
        v = alt[i].split()
        v[j] = "0"  # failed limit, altered off-diagonal or changed input
        alt[i] = " ".join(v)
        try:
            check(alt)
        except ValueError:
            continue
        raise RuntimeError(("undetected mutation",i,j))
    print("PASS U1",len(rows),"independent rational enclosures. Max response width",width,"/ 1e8")
    print("L/m =",e,"factor",1+e,"at equal input ratios and tan beta 11/5")
    print("PASS matching basis and 5 numerical mutations.",len(names),"archived Lean declarations.")


if __name__ == "__main__":
    main()
