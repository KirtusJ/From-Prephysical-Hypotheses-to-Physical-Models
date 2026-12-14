"""Exact check of the S2 closure converse (builder, Z5 whole case, attempt 2).

Class (D1): square X, every non-zero entry an M-th root of unity, every row and
column exactly D non-zero entries, X*X = D I.  W = sum_x |x><x| (x) C_x, C_x arbitrary
matrices on R with entries in {0} U mu_M (entries outside that set cannot occur, see proof).

Predicates (fixed before the first run):
 P0 hypothesis: each walker step A used is tested to be in the class; count reported.
 P1 for every (A, C_0, C_1): X = (A (x) I) W is in the class  <=>  all C_x are class steps
    of one common degree c; and when it holds, deg X = d_A * c.
 P2 same for X' = W (A (x) I).
 P3 same for Y = (A (x) B) W with B a class step on R (tested in class), deg = d_A d_B c.
 P4 (control whose failure is forced if the 'one degree' clause were redundant):
    there exist C_0, C_1 both class steps of different degrees with X not in the class.
    PASS iff at least one is found.
Exact: Gaussian integers as int64 real/imag arrays; M = 4 (mu_4 = {+-1, +-i}) and M = 2.
E1: N=2, |R|=2, M=4, all 625^2 pairs of C's, four fixed A's. Exhaustive.
E2: N=2, |R|=3, M=2, 200000 sampled pairs (half from class steps), seed 20261113.
E3: as E1/E2 with B, sampled 100000, seed 20261113.
Usage: python3 closure_iff.py <absolute result path>
"""
import sys, itertools
import numpy as np

OUT = sys.argv[1]
f = open(OUT, 'x')
def log(s):
    print(s); f.write(s + '\n'); f.flush()

def roots(M):
    return [(1,0),(0,1),(-1,0),(0,-1)] if M == 4 else [(1,0),(-1,0)]

def all_mats(n, M):
    vals = [(0,0)] + roots(M)
    out = list(itertools.product(vals, repeat=n*n))
    re = np.array([[v[0] for v in m] for m in out], dtype=np.int64).reshape(-1, n, n)
    im = np.array([[v[1] for v in m] for m in out], dtype=np.int64).reshape(-1, n, n)
    return re, im

def cmul(ar, ai, br, bi):  # batched matmul of Gaussian integer matrices
    return ar @ br - ai @ bi, ar @ bi + ai @ br

def is_class(re, im):
    """batched: returns (ok, degree) ; degree -1 if not class"""
    nz = (re != 0) | (im != 0)
    unit = (re*re + im*im == 1)
    ent_ok = np.all(~nz | unit, axis=(-1, -2))
    rows = nz.sum(-1); cols = nz.sum(-2)
    D = cols[..., 0]
    cnt_ok = np.all(rows == D[..., None], -1) & np.all(cols == D[..., None], -1) & (D > 0)
    # X* X
    hr = np.swapaxes(re, -1, -2); hi = -np.swapaxes(im, -1, -2)
    pr, pi = cmul(hr, hi, re, im)
    n = re.shape[-1]
    eye = np.eye(n, dtype=np.int64)
    gram_ok = np.all(pr == D[..., None, None]*eye, axis=(-1, -2)) & np.all(pi == 0, axis=(-1, -2))
    ok = ent_ok & cnt_ok & gram_ok
    return ok, np.where(ok, D, -1)

def kron(ar, ai, br, bi):
    return np.kron(ar, br) - np.kron(ai, bi), np.kron(ar, bi) + np.kron(ai, br)

def build(Ar, Ai, C0r, C0i, C1r, C1i, Br=None, Bi=None, order='AW'):
    """batched over C pairs; N=2 walker. returns X re, im"""
    n = C0r.shape[-1]; K = C0r.shape[0]
    Wr = np.zeros((K, 2*n, 2*n), np.int64); Wi = np.zeros_like(Wr)
    Wr[:, :n, :n] = C0r; Wi[:, :n, :n] = C0i
    Wr[:, n:, n:] = C1r; Wi[:, n:, n:] = C1i
    if Br is None:
        Br = np.eye(n, dtype=np.int64); Bi = np.zeros((n, n), np.int64)
    Kr, Ki = kron(Ar, Ai, Br, Bi)
    if order == 'AW':
        return cmul(Kr[None], Ki[None], Wr, Wi)
    return cmul(Wr, Wi, Kr[None], Ki[None])

def run(name, Alist, pairs_r, pairs_i, cls, deg, Bpair=None, dB=1):
    (C0r, C0i, C1r, C1i), (ok0, ok1, d0, d1) = (pairs_r + pairs_i), (cls[0], cls[1], deg[0], deg[1])
    cond = ok0 & ok1 & (d0 == d1)
    for an, (Ar, Ai) in Alist:
        okA, dA = is_class(Ar[None], Ai[None]); dA = int(dA[0])
        log(f"{name} A={an}: hypothesis A in class: {bool(okA[0])} (deg {dA})")
        if not okA[0]:
            continue
        for order in (['AW', 'WA'] if Bpair is None else ['AW']):
            Br, Bi = (None, None) if Bpair is None else Bpair
            Xr, Xi = build(Ar, Ai, C0r, C0i, C1r, C1i, Br, Bi, order)
            okX, dX = is_class(Xr, Xi)
            iff = np.all(okX == cond)
            degok = np.all(dX[cond] == dA * dB * d0[cond])
            log(f"  order {order}: pairs {len(cond)}, condition holds {int(cond.sum())}, X in class {int(okX.sum())}, "
                f"iff {'PASS' if iff else 'FAIL'}, degree {'PASS' if degok else 'FAIL'}")
            ctrl = ok0 & ok1 & (d0 != d1) & ~okX
            log(f"  P4 control: class C's of different degrees with X not in class: {int(ctrl.sum())} -> {'PASS' if ctrl.sum()>0 else 'FAIL'}")
            bad = np.nonzero(okX != cond)[0][:3]
            for b in bad:
                log(f"   counterexample idx {b}: C0={C0r[b].tolist()}+i{C0i[b].tolist()} C1={C1r[b].tolist()}+i{C1i[b].tolist()}")

rng = np.random.default_rng(20261113)
log("seed 20261113; command: python3 closure_iff.py " + OUT)

# E1
Mr, Mi = all_mats(2, 4)
okM, dM = is_class(Mr, Mi)
log(f"E1: 2x2 matrices over {{0}}+mu_4: {len(Mr)}, class steps {int(okM.sum())} (deg1 {int((dM==1).sum())}, deg2 {int((dM==2).sum())})")
idx = np.array(list(itertools.product(range(len(Mr)), repeat=2)))
i0, i1 = idx[:, 0], idx[:, 1]
pr = [Mr[i0], Mi[i0], Mr[i1], Mi[i1]]
P = lambda r, i: (np.array(r, np.int64), np.array(i, np.int64))
Alist = [('I', P([[1,0],[0,1]], [[0,0],[0,0]])), ('swap', P([[0,1],[1,0]], [[0,0],[0,0]])),
         ('H', P([[1,1],[1,-1]], [[0,0],[0,0]])), ('Hi', P([[1,0],[1,0]], [[0,1],[0,-1]])),
         ('notclass', P([[1,1],[0,1]], [[0,0],[0,0]]))]
run("E1", Alist, pr[:2]+pr[2:], [], (okM[i0], okM[i1]), (dM[i0], dM[i1]))

# E2
Mr3, Mi3 = all_mats(3, 2)
ok3, d3 = is_class(Mr3, Mi3)
log(f"E2: 3x3 over {{0,+-1}}: {len(Mr3)}, class steps {int(ok3.sum())} (degrees {sorted(set(d3[ok3].tolist()))})")
cl = np.nonzero(ok3)[0]
K = 200000
def draw():
    a = rng.integers(0, len(Mr3), K); b = rng.choice(cl, K)
    return np.where(rng.random(K) < 0.5, b, a)
j0, j1 = draw(), draw()
run("E2", Alist[:3], [Mr3[j0], Mi3[j0], Mr3[j1], Mi3[j1]], [], (ok3[j0], ok3[j1]), (d3[j0], d3[j1]))

# E3: A (x) B with B a class step on R (|R|=2, M=4)
K = 100000
cl2 = np.nonzero(okM)[0]
def draw2():
    a = rng.integers(0, len(Mr), K); b = rng.choice(cl2, K)
    return np.where(rng.random(K) < 0.5, b, a)
k0, k1 = draw2(), draw2()
for bn, (Br, Bi) in [('B=H', P([[1,1],[1,-1]], [[0,0],[0,0]])), ('B=swap*i', P([[0,0],[0,0]], [[0,1],[1,0]]))]:
    okB, dB = is_class(Br[None], Bi[None])
    log(f"E3 {bn}: hypothesis B in class {bool(okB[0])} deg {int(dB[0])}")
    run("E3 " + bn, Alist[:4], [Mr[k0], Mi[k0], Mr[k1], Mi[k1]], [], (okM[k0], okM[k1]), (dM[k0], dM[k1]),
        Bpair=(Br, Bi), dB=int(dB[0]))
f.close()
