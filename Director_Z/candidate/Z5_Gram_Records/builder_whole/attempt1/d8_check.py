"""D8 builder check (Z5 Gram Records). Predicates fixed before the first run.

Setting. Walker W (|W| = N), class step A of degree d on W; register R, class steps C_x (x in W) and C of
degree d_C on R; padding R' (copy of R, step C) and, for reading (ii), padding W' (copy of W, step A).
Clock Z_L (cyclic shift c -> c+1), flag f in {0,1} (static). All gains are fourth roots of unity.
Joint step X = sum_{c,f} |c+1 mod L, f><c, f| (x) B_c^f with
  B_c^f = A_W (x) I_R (x) C_{R'} (x) [I_{W'}]                    for c != k
  reading (i):  B_k^1 = (A_W (x) I_R) G (x) I_{R'},  B_k^0 = A_W (x) C_R (x) I_{R'},   G = sum_x |x><x| (x) C_x
  reading (ii): B_k^1 = G (x) I_{R'} (x) A_{W'},     B_k^0 = I_W (x) C_R (x) I_{R'} (x) A_{W'}
Start: sharp vertex (clock 0, f, w0, r0, p0[, w0']).
Clock length tested: L = max(k+1, Wn+1) with Wn = N(N-1)+1 (F3's window counted as U-alone ticks after the
instrument tick), which is weaker than D8's L >= k + N(N-1) + 2 whenever k >= 1.

Hypothesis H (tested per case before any predicate; non-qualifying cases are counted and skipped):
  A, every C_x and C are class steps (entries 0 or fourth roots, exactly the stated degree per row and column,
  M*M = degree * I), and 0 <= k <= L-1.

Predicates (exact integer arithmetic over Z[i]; no float decides anything):
 P0 control: A = H diag(1,i) is a degree-2 fourth-root class step with A*A = 2I.
 P1 class: X is a class step of degree d*d_C (fourth-root entries, d*d_C per row and per column, X*X = d d_C I),
    both readings, both flags.
 P2 reproduction, reading (i): for every t in 0..k+L, the unnormalised walker reduced state of X^t|start>
    equals d_C^t U'^t sigma0 U'^{*t} for t <= k, and d_C^t A^{t-k} Phi(A^k sigma0 A^{*k}) A^{*(t-k)} for
    k+1 <= t <= k+L, where Phi(s)_{xy} = s_{xy} <C_y r0, C_x r0> (f=1), Phi = d_C * id (f=0), U' = A.
 P3 reproduction, reading (ii): same with A^{t-k-1} after the instrument and an extra factor d (padding W').
 P4 reference: for f = 0 the walker state at every t in 0..k+L+1 equals the instrument-free model.
 P5 one step past the memory: at t = k+L+1 (second firing) the reading (i) f=1 walker state differs from the
    single-firing model in at least one qualifying case (expected; shows L bounds the window exactly).
 P6 necessity of L > k in this family: with L = k (k >= 1, block at clock state 0 = k mod L, so the first firing
    is at tick 1), the walker state at t = k differs from the single-firing-at-tick-k+1 model (i.e. A^k sigma0)
    in at least one qualifying case.
Seed 20261113. Result file opened with mode 'x'.
"""
import sys, random, itertools
from math import gcd

SEED = 20261113
OUT = sys.argv[1]

# Gaussian integers as (re, im) tuples; fourth roots as exponent e: i^e
def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def gadd(a, b): return (a[0]+b[0], a[1]+b[1])
def gconj(a): return (a[0], -a[1])
ROOT = [(1, 0), (0, 1), (-1, 0), (0, -1)]
Z = (0, 0)

# sparse matrix: dict row -> dict col -> exponent (entries are fourth roots), plus size
def seedblock(d):
    if d == 1: return [[0]]
    if d == 2: return [[0, 0], [0, 2]]
    if d == 4: return [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 0, 2], [0, 3, 2, 1]]
    raise ValueError

def rand_class(n, d, rng, perturb=False):
    S = seedblock(d)
    M = {}
    for b in range(n // d):
        for i in range(d):
            for j in range(d):
                M.setdefault(b*d+i, {})[b*d+j] = S[i][j]
    p1 = list(range(n)); rng.shuffle(p1)
    p2 = list(range(n)); rng.shuffle(p2)
    ph1 = [rng.randrange(4) for _ in range(n)]; ph2 = [rng.randrange(4) for _ in range(n)]
    R = {}
    for i, row in M.items():
        for j, e in row.items():
            R.setdefault(p1[i], {})[p2[j]] = (e + ph1[i] + ph2[j]) % 4
    if perturb:
        i = rng.randrange(n); j = rng.choice(list(R[i]))
        R[i][j] = (R[i][j] + 2) % 4  # sign flip of one entry
    return (n, R)

def is_class(Mx, deg):
    n, R = Mx
    cols = {}
    for i in range(n):
        row = R.get(i, {})
        if len(row) != deg: return False
        for j, e in row.items(): cols.setdefault(j, {})[i] = e
    if any(len(cols.get(j, {})) != deg for j in range(n)): return False
    # M*M[a,b] = sum_r conj M[r,a] M[r,b]
    acc = {}
    for r in range(n):
        it = list(R[r].items())
        for (a, ea) in it:
            for (b, eb) in it:
                v = acc.setdefault((a, b), [0, 0, 0, 0]); v[(eb - ea) % 4] += 1
    for a in range(n):
        for b in range(n):
            v = acc.get((a, b), [0, 0, 0, 0])
            val = (v[0]-v[2], v[1]-v[3])
            if val != ((deg, 0) if a == b else Z): return False
    return True

def kron(*mats):
    n = 1; R = {0: {0: 0}}
    for (m, Rm) in mats:
        newR = {}
        for i, row in R.items():
            for j, e in row.items():
                for i2, row2 in Rm.items():
                    for j2, e2 in row2.items():
                        newR.setdefault(i*m+i2, {})[j*m+j2] = (e + e2) % 4
        n *= m; R = newR
    return (n, R)

def ident(n): return (n, {i: {i: 0} for i in range(n)})

def matmul(P, Q):
    n, RP = P; _, RQ = Q
    out = {}
    for i, row in RP.items():
        acc = {}
        for k, e in row.items():
            for j, e2 in RQ.get(k, {}).items():
                v = acc.setdefault(j, [0, 0, 0, 0]); v[(e + e2) % 4] += 1
        for j, v in acc.items():
            val = (v[0]-v[2], v[1]-v[3])
            if val == Z: continue
            e = ROOT.index(val) if val in ROOT else None
            if e is None: raise ValueError("product not single root")
            out.setdefault(i, {})[j] = e
    return (n, out)

def controlled(N, Cs, nR):
    R = {}
    for x in range(N):
        for i, row in Cs[x][1].items():
            for j, e in row.items():
                R.setdefault(x*nR+i, {})[x*nR+j] = e
    return (N*nR, R)

def build_X(L, k, blocks):  # blocks[f][c] matrix on inner space; returns X on Z_L x {0,1} x inner
    m = blocks[0][0][0]
    R = {}
    for f in range(2):
        for c in range(L):
            _, B = blocks[f][c]
            for i, row in B.items():
                for j, e in row.items():
                    R.setdefault((((c+1) % L)*2+f)*m+i, {})[((c*2+f)*m)+j] = e
    return (L*2*m, R)

def apply(Mx, vec):  # vec dict idx->gauss
    out = {}
    for j, a in vec.items():
        pass
    n, R = Mx
    cols = {}
    return None

def apply_rows(Rcols, vec):
    out = {}
    for j, a in vec.items():
        for i, e in Rcols.get(j, {}).items():
            out[i] = gadd(out.get(i, Z), gmul(ROOT[e], a))
    return {i: v for i, v in out.items() if v != Z}

def colsof(Mx):
    cols = {}
    for i, row in Mx[1].items():
        for j, e in row.items(): cols.setdefault(j, {})[i] = e
    return cols

def walker_rho(vec, N, inner_after_w, inner_m, f_irrelevant=True):
    # index = ((c*2+f)*inner_m) + w*inner_after_w + rest   (walker is the first inner factor)
    rho = {}
    groups = {}
    for idx, a in vec.items():
        cf, inner = divmod(idx, inner_m)
        w, rest = divmod(inner, inner_after_w)
        groups.setdefault((cf, rest), []).append((w, a))
    for key, lst in groups.items():
        for (w, a) in lst:
            for (w2, b) in lst:
                rho[(w, w2)] = gadd(rho.get((w, w2), Z), gmul(a, gconj(b)))
    return {k: v for k, v in rho.items() if v != Z}

def dense(Mx):
    n, R = Mx
    D = [[Z]*n for _ in range(n)]
    for i, row in R.items():
        for j, e in row.items(): D[i][j] = ROOT[e]
    return D

def dmul(P, Q):
    n = len(P); m = len(Q[0]); kk = len(Q)
    out = [[Z]*m for _ in range(n)]
    for i in range(n):
        for l in range(kk):
            if P[i][l] == Z: continue
            for j in range(m):
                if Q[l][j] != Z: out[i][j] = gadd(out[i][j], gmul(P[i][l], Q[l][j]))
    return out

def dadj(P): return [[gconj(P[j][i]) for j in range(len(P))] for i in range(len(P[0]))]
def dscale(P, s): return [[(a[0]*s, a[1]*s) for a in row] for row in P]
def todict(P): return {(i, j): P[i][j] for i in range(len(P)) for j in range(len(P)) if P[i][j] != Z}

def conj_by(Ad, S, n):  # A^n S A*^n
    for _ in range(n): S = dmul(dmul(Ad, S), dadj(Ad))
    return S

def main():
    rng = random.Random(SEED)
    f = open(OUT, 'x')
    def log(s): f.write(s + "\n"); f.flush(); print(s)
    # P0
    H = [[(1, 0), (1, 0)], [(1, 0), (-1, 0)]]; Dg = [[(1, 0), Z], [Z, (0, 1)]]
    A0 = dmul(H, Dg)
    ok0 = all(sum(1 for a in r if a != Z) == 2 for r in A0) and all(sum(1 for r in A0 if r[j] != Z) == 2 for j in range(2)) \
        and all(a in ROOT for r in A0 for a in r if a != Z) and dmul(dadj(A0), A0) == [[(2, 0), Z], [Z, (2, 0)]]
    log(f"P0 control A=H diag(1,i) = {A0}: {'PASS' if ok0 else 'FAIL'}")
    configs = []
    for N in (2, 4):
        for d in ((1, 2) if N == 2 else (1, 2, 4)):
            for nR in (2, 4):
                for dC in ((1, 2) if nR == 2 else (1, 2, 4)):
                    configs.append((N, d, nR, dC))
    PER = 3
    cnt = dict(total=0, qual=0, P1=0, P2=0, P3=0, P4=0)
    fails = []
    p5_witness = 0; p5_tested = 0; p6_witness = 0; p6_tested = 0
    for (N, d, nR, dC) in configs:
        for rep in range(PER):
            cnt['total'] += 1
            perturb = rng.random() < 0.2
            A = rand_class(N, d, rng, perturb=perturb)
            Cs = [rand_class(nR, dC, rng) for _ in range(N)]
            C = rand_class(nR, dC, rng)
            k = rng.randrange(0, 5)
            Wn = N*(N-1)+1
            L = max(k+1, Wn+1)
            hyp = is_class(A, d) and all(is_class(Cx, dC) for Cx in Cs) and is_class(C, dC) and 0 <= k <= L-1
            tag = f"N={N} d={d} |R|={nR} dC={dC} k={k} L={L} perturbed={perturb}"
            if not hyp:
                log(f"case {cnt['total']}: {tag}: hypothesis FAILS, skipped"); continue
            cnt['qual'] += 1
            w0 = rng.randrange(N); r0 = rng.randrange(nR); p0 = rng.randrange(nR)
            G = controlled(N, Cs, nR)
            IW, IR = ident(N), ident(nR)
            AI = kron(A, IR)
            res = {}
            for reading in ('i', 'ii'):
                if reading == 'i':
                    other = kron(A, IR, C)
                    bk1 = kron(matmul(AI, G), IR); bk0 = kron(A, C, IR)
                    after = nR*nR; inner_m = N*nR*nR
                    start_inner = (w0*nR + r0)*nR + p0
                else:
                    other = kron(A, IR, C, IW)
                    bk1 = kron(G, IR, A); bk0 = kron(IW, C, IR, A)
                    after = nR*nR*N; inner_m = N*nR*nR*N
                    start_inner = ((w0*nR + r0)*nR + p0)*N + w0
                blocks = {f_: [other]*L for f_ in range(2)}
                blocks[1] = [bk1 if c == k else other for c in range(L)]
                blocks[0] = [bk0 if c == k else other for c in range(L)]
                X = build_X(L, k, blocks)
                cls = is_class(X, d*dC)
                Xc = colsof(X)
                Ad = dense(A)
                sigma0 = [[Z]*N for _ in range(N)]; sigma0[w0][w0] = (1, 0)
                # Phi kernel
                cv = [dict((i, ROOT[e]) for i, e in colsof(Cs[x])[r0].items()) for x in range(N)]
                def ip(y, x):  # <C_y r0, C_x r0>
                    s = Z
                    for i, a in cv[x].items():
                        if i in cv[y]: s = gadd(s, gmul(gconj(cv[y][i]), a))
                    return s
                ker = [[ip(y, x) for y in range(N)] for x in range(N)]
                for fl in (0, 1):
                    vec = {((0*2+fl)*inner_m) + start_inner: (1, 0)}
                    okrep = True; first_bad = None
                    for t in range(0, k+L+2):
                        rho = walker_rho(vec, N, after, inner_m)
                        # model (single firing at tick k+1)
                        if t <= k:
                            S = conj_by(Ad, sigma0, t); S = dscale(S, dC**t)
                        else:
                            Sk = conj_by(Ad, sigma0, k)
                            if fl == 1:
                                Phi = [[gmul(Sk[x][y], ker[x][y]) for y in range(N)] for x in range(N)]
                            else:
                                Phi = dscale(Sk, dC)
                            if reading == 'i':
                                S = conj_by(Ad, Phi, t-k); S = dscale(S, dC**(t-1))
                            else:
                                S = conj_by(Ad, Phi, t-k-1); S = dscale(S, d*dC**(t-1))
                        same = (todict(S) == rho)
                        if t <= k+L:
                            if not same and okrep: okrep = False; first_bad = t
                        else:  # t = k+L+1
                            if reading == 'i' and fl == 1:
                                p5_tested += 1
                                if not same: p5_witness += 1
                            if fl == 0 and not same: okrep = False; first_bad = t
                        vec = apply_rows(Xc, vec)
                    res[(reading, fl)] = (okrep, first_bad)
                res[(reading, 'cls')] = cls
            p1 = res[('i', 'cls')] and res[('ii', 'cls')]
            p2 = res[('i', 1)][0]; p3 = res[('ii', 1)][0]; p4 = res[('i', 0)][0] and res[('ii', 0)][0]
            cnt['P1'] += p1; cnt['P2'] += p2; cnt['P3'] += p3; cnt['P4'] += p4
            if not (p1 and p2 and p3 and p4): fails.append((tag, res))
            log(f"case {cnt['total']}: {tag}: P1={p1} P2={p2} P3={p3} P4={p4} detail={res}")
            # P6: L = k (k>=1): block at clock state 0, start clock 0 -> fires at tick 1
            if k >= 1:
                p6_tested += 1
                Lb = k
                other = kron(A, IR, C)
                bk1 = kron(matmul(AI, G), IR)
                blocks = {0: [other]*Lb, 1: [bk1 if c == 0 else other for c in range(Lb)]}
                X = build_X(Lb, 0, blocks); Xc = colsof(X)
                inner_m = N*nR*nR
                vec = {((0*2+1)*inner_m) + (w0*nR + r0)*nR + p0: (1, 0)}
                for _ in range(k): vec = apply_rows(Xc, vec)
                rho = walker_rho(vec, N, nR*nR, inner_m)
                S = dscale(conj_by(Ad, sigma0, k), dC**k)
                if todict(S) != rho: p6_witness += 1
    log(f"SUMMARY: cases={cnt['total']} qualifying={cnt['qual']}")
    for p in ('P1', 'P2', 'P3', 'P4'):
        log(f"{p}: {cnt[p]}/{cnt['qual']} -> {'PASS' if cnt[p] == cnt['qual'] else 'FAIL'}")
    log(f"P5: second firing at t=k+L+1 differs from single-firing model in {p5_witness}/{p5_tested} -> {'PASS' if p5_witness > 0 else 'FAIL'}")
    log(f"P6: L=k gives a different walker state at t=k in {p6_witness}/{p6_tested} -> {'PASS' if p6_witness > 0 else 'FAIL'}")
    log(f"failing cases: {len(fails)}")
    f.close()

if __name__ == '__main__':
    main()
