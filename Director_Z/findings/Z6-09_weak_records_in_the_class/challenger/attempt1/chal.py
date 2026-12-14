"""Challenger for Z6-09. Exact arithmetic only: amplitudes live in Z[x]/(x^M - 1), M = lcm(2,N),
mapped to Z[zeta_M]; equality decided by reduction mod the cyclotomic polynomial Phi_M (sympy, integer coeffs).
No float decides anything.

Predicates (fixed before first run):
P0 (control) normalised H on |0>: P(0) = 1/2 exactly (computed as |1|^2/(|1|^2+|1|^2)).
Pa  for N in {2,3,5,7,4,6}, k in 0..6, j in 0..k: P(S=0) from exact simulation of W(k,j,N) with undo on R1..Rj
    in increasing order equals (1+Re(ov^(k-j)))/2, ov=(1+w)/2  (ov^0 := 1).
Pa2 same instances: final state with undo on R1..Rj in decreasing order equals the increasing-order state exactly.
Pa3 same instances, j>=1: undo on the LAST j records (R_{k-j+1}..R_k), reversed order, gives the same P(S=0).
Ph  hypothesis per coin (each of H, Wc, H^*, Wc^*): every entry unit modulus, A*A = 2I. Count qualifying.
Pb  count rule: all entries replaced by 1 (each path weight 1), share of path count ending S=0 equals 1/2.
Pc1 every gain appearing is a lcm(2,N)-th root of unity (g^M = 1).
Pc2 (literal reading "of order lcm(2,N)"): every gain has multiplicative order exactly M. EXPECTED TO FAIL (gain 1).
Pc3 the gains generate the full group mu_M (some gain has order M).
Pd1 the two record states (1,1)/sqrt2 and (1,w)/sqrt2 have equal basis weights 1/2,1/2.
Pd2 Helstrom accuracy with EQUAL PRIORS, 1/2 + ||rho0-rho1||_1/4 (trace norm of traceless 2x2 Hermitian = 2 sqrt(-det)),
    equals (1+sqrt(1-|ov|^2))/2, N=2..12 (sympy simplify of difference to 0).
Pd3 at N=6 the value is exactly 3/4.
Usage: python3 chal.py OUTFILE   (refuses to overwrite OUTFILE)
"""
import sys, os
from math import gcd
from itertools import product
import sympy as sp

out = sys.argv[1]
if os.path.exists(out):
    sys.exit("refusing to overwrite " + out)
lines = []
def rep(s): lines.append(s); print(s)
fails = []
def check(name, ok, info=""):
    rep(f"{name}: {'PASS' if ok else 'FAIL'} {info}")
    if not ok: fails.append(name)

# P0
check("P0", sp.Rational(1, 1) / (1 + 1) == sp.Rational(1, 2), "P(0)=1/2")

X = sp.symbols('x')
def lcm(a, b): return a * b // gcd(a, b)

class Ring:
    def __init__(s, M):
        s.M = M; s.phi = sp.Poly(sp.cyclotomic_poly(M, X), X)
    def z(s, e):  # zeta^e
        v = [0] * s.M; v[e % s.M] = 1; return tuple(v)
    def zero(s): return tuple([0] * s.M)
    def add(s, a, b): return tuple(x + y for x, y in zip(a, b))
    def mul(s, a, b):
        M = s.M; r = [0] * M
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y: r[(i + j) % M] += x * y
        return tuple(r)
    def conj(s, a):
        M = s.M; r = [0] * M
        for i, x in enumerate(a): r[(-i) % M] += x
        return tuple(r)
    def scal(s, c, a): return tuple(c * x for x in a)
    def iszero(s, a):
        p = sp.Poly(sum(c * X**i for i, c in enumerate(a)), X)
        return p.rem(s.phi).is_zero

def run(N, k, undo_targets):
    M = lcm(2, N); R = Ring(M); e = M // N  # w = zeta_M^e
    one, mone = R.z(0), R.z(M // 2)
    w, mw = R.z(e), R.z(e + M // 2)
    cw, mcw = R.z(-e), R.z(-e + M // 2)
    # matrices as [[a00,a01],[a10,a11]], row=output, col=input
    H = [[one, one], [one, mone]]
    Wc = [[one, one], [w, mw]]
    Hs = H
    Wcs = [[one, cw], [one, mcw]]
    coins = {'H': H, 'Wc': Wc, 'Hs': Hs, 'Wcs': Wcs}
    n = 1 + k  # qubit 0 = S, qubit i = Ri
    st = {tuple([0] * n): one}
    gains = set()
    def apply(st, q, Ms, ctrl):  # Ms: dict ctrl value -> matrix, or single
        new = {}
        for basis, amp in st.items():
            A = Ms[basis[0]] if ctrl else Ms
            b = basis[q]
            for o in (0, 1):
                g = A[o][b]; gains.add(g)
                nb = list(basis); nb[q] = o; nb = tuple(nb)
                new[nb] = R.add(new.get(nb, R.zero()), R.mul(g, amp))
        return new
    st = apply(st, 0, H, False)
    for i in range(1, k + 1): st = apply(st, i, {0: H, 1: Wc}, True)
    for i in undo_targets: st = apply(st, i, {0: Hs, 1: Wcs}, True)
    st = apply(st, 0, H, False)
    ngates = 2 + k + len(undo_targets)
    return R, st, ngates, coins, gains

def P0_of(R, st):
    num = R.zero()
    for b, a in st.items():
        if b[0] == 0: num = R.add(num, R.mul(a, R.conj(a)))
    return num

def pred_num(R, N, m, ngates):
    # target P*2^ngates = 2^ngates*(1+Re(ov^m))/2 ; ov = (1+w)/2
    M = R.M; e = M // N
    ov2 = R.add(R.z(0), R.z(e))  # 2*ov
    p = R.z(0)
    for _ in range(m): p = R.mul(p, ov2)   # (2ov)^m
    re2 = R.add(p, R.conj(p))              # 2^m * 2Re(ov^m)
    # P = 1/2 + Re(ov^m)/2 = 1/2 + re2/(4*2^m)
    # P*2^g = 2^(g-1) + re2*2^(g-2-m)
    g = ngates
    return R.add(R.scal(2**(g - 1), R.z(0)), R.scal(2**(g - 2 - m), re2)) if g - 2 - m >= 0 else None

cnt = {'Pa': [0, 0], 'Pa2': [0, 0], 'Pa3': [0, 0], 'Pb': [0, 0], 'Pc1': [0, 0], 'Pc2': [0, 0], 'Pc3': [0, 0], 'Ph': [0, 0]}
def tally(key, ok): cnt[key][0] += 1; cnt[key][1] += (1 if ok else 0)
bad = []
for N in (2, 3, 4, 5, 6, 7):
    for k in range(0, 7):
        for j in range(0, k + 1):
            R, st, g, coins, gains = run(N, k, list(range(1, j + 1)))
            # Ph
            for nm, A in coins.items():
                ok = True
                for c1 in range(2):
                    for c2 in range(2):
                        s = R.zero()
                        for r in range(2): s = R.add(s, R.mul(R.conj(A[r][c1]), A[r][c2]))
                        ok &= R.iszero(R.add(s, R.scal(-(2 if c1 == c2 else 0), R.z(0))))
                ok &= all(sum(x) == 1 and min(x) >= 0 for row in A for x in row)  # single root of unity
                tally('Ph', ok)
            num = P0_of(R, st)
            pn = pred_num(R, N, k - j, g)
            ok = R.iszero(R.add(num, R.scal(-1, pn)))
            tally('Pa', ok)
            if not ok: bad.append(('Pa', N, k, j))
            # total norm check folded: total = 2^g
            tot = R.zero()
            for a in st.values(): tot = R.add(tot, R.mul(a, R.conj(a)))
            assert R.iszero(R.add(tot, R.scal(-2**g, R.z(0))))
            R2, st2, _, _, _ = run(N, k, list(range(j, 0, -1)))
            keys = set(st) | set(st2)
            ok2 = all(R.iszero(R.add(st.get(b, R.zero()), R.scal(-1, st2.get(b, R.zero())))) for b in keys)
            tally('Pa2', ok2)
            if not ok2: bad.append(('Pa2', N, k, j))
            if j >= 1:
                R3, st3, g3, _, _ = run(N, k, list(range(k, k - j, -1)))
                ok3 = R.iszero(R.add(P0_of(R3, st3), R.scal(-1, pn)))
                tally('Pa3', ok3)
                if not ok3: bad.append(('Pa3', N, k, j))
            # gains
            M = R.M
            def order(gv):
                ex = gv.index(1); return M // gcd(ex, M)
            ords = [order(gv) for gv in gains]
            tally('Pc1', all(M % o == 0 for o in ords))
            tally('Pc2', all(o == M for o in ords))
            tally('Pc3', any(o == M for o in ords))
            # count rule
            c0 = c1 = 0
            # path counts: simulate with all entries 1 over integers
            stc = {tuple([0] * (1 + k)): 1}
            def ap(stc, q):
                new = {}
                for b, a in stc.items():
                    for o in (0, 1):
                        nb = list(b); nb[q] = o; nb = tuple(nb); new[nb] = new.get(nb, 0) + a
                return new
            stc = ap(stc, 0)
            for i in range(1, k + 1): stc = ap(stc, i)
            for i in range(1, j + 1): stc = ap(stc, i)
            stc = ap(stc, 0)
            c0 = sum(a for b, a in stc.items() if b[0] == 0); tot = sum(stc.values())
            okb = sp.Rational(c0, tot) == sp.Rational(1, 2)
            tally('Pb', okb)
for key, (n, p) in cnt.items():
    check(key, n == p, f"{p}/{n} instances")
rep("Pa/Pa2/Pa3 failures: " + str(bad[:20]))

# d
for N in range(2, 13):
    w = sp.exp(2 * sp.pi * sp.I / N)
    v0 = sp.Matrix([1, 1]) / sp.sqrt(2); v1 = sp.Matrix([1, w]) / sp.sqrt(2)
    wts_ok = all(sp.simplify(sp.Abs(v1[i])**2 - sp.Rational(1, 2)) == 0 for i in range(2))
    D = (v0 * v0.H - v1 * v1.H) / 2  # equal priors: (rho0 - rho1)/2
    tn = 2 * sp.sqrt(-sp.simplify(sp.expand(D.det())))
    acc = sp.Rational(1, 2) + tn / 2
    ov = (1 + w) / 2
    form = (1 + sp.sqrt(1 - sp.Abs(ov)**2)) / 2
    d = sp.nsimplify(sp.simplify(sp.expand_complex(acc - form)))
    check(f"Pd1 N={N}", wts_ok)
    check(f"Pd2 N={N}", sp.simplify(d) == 0, f"acc={sp.nsimplify(sp.simplify(sp.expand_complex(acc)))}")
    if N == 6:
        check("Pd3", sp.simplify(sp.expand_complex(acc - sp.Rational(3, 4))) == 0)
rep("FAILED PREDICATES: " + str(fails))
with open(out, 'x') as f: f.write("\n".join(lines) + "\n")
