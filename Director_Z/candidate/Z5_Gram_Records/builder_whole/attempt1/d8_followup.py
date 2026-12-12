"""Follow-up to d8_check.py run1 (written after run1; predicates fixed before this file's first run).
Run1 P4 failed only at reading (ii), f=0, t=k+L+1 (50 cases): predicate over-claimed; reading (ii)'s f=0 block
skips a walker tick at every firing, so a second firing skips another. Run1 P6 failed (0/49): a firing on a
sharp walker state is invisible (Phi of a diagonal state is d_C times it), so the control was not forced.
 P6b: with L = k (k >= 1; block at clock state 0, clock start 0, reading (i), f=1), the walker state at t = k+1
      (second firing, register no longer at r0) differs from the single-firing model in >= 1 qualifying case.
 P7 : with L = N(N-1)+1 = Wn and k = 1 (D8-window minus one), the walker state at t = k+L+1 = k+Wn+1, i.e. the
      last state of an Wn-tick U-alone window, differs from the model in >= 1 qualifying case (window not kept).
Hypothesis per case as in d8_check.py. Seed 20261113 (stream separate from run1). Output opened with mode 'x'.
"""
import sys, random
sys.path.insert(0, '.')
import d8_check as D
rng = random.Random(20261113); out = open(sys.argv[1], 'x')
def log(s): out.write(s+"\n"); out.flush(); print(s)
def model(Ad, sigma0, ker, k, t, dC, N):
    if t <= k: return D.dscale(D.conj_by(Ad, sigma0, t), dC**t)
    Sk = D.conj_by(Ad, sigma0, k)
    Phi = [[D.gmul(Sk[x][y], ker[x][y]) for y in range(N)] for x in range(N)]
    return D.dscale(D.conj_by(Ad, Phi, t-k), dC**(t-1))
def run(N, d, nR, dC, k, L, fire_state, tcheck):
    A = D.rand_class(N, d, rng); Cs = [D.rand_class(nR, dC, rng) for _ in range(N)]; C = D.rand_class(nR, dC, rng)
    if not (D.is_class(A, d) and all(D.is_class(c, dC) for c in Cs) and D.is_class(C, dC)): return None
    w0 = rng.randrange(N); r0 = rng.randrange(nR); p0 = rng.randrange(nR)
    IR = D.ident(nR); G = D.controlled(N, Cs, nR)
    other = D.kron(A, IR, C); bk1 = D.kron(D.matmul(D.kron(A, IR), G), IR)
    blocks = {0: [other]*L, 1: [bk1 if c == fire_state else other for c in range(L)]}
    Xc = D.colsof(D.build_X(L, fire_state, blocks)); m = N*nR*nR
    vec = {(1*m) + (w0*nR + r0)*nR + p0: (1, 0)}
    for _ in range(tcheck): vec = D.apply_rows(Xc, vec)
    rho = D.walker_rho(vec, N, nR*nR, m)
    cv = [dict((i, D.ROOT[e]) for i, e in D.colsof(Cs[x])[r0].items()) for x in range(N)]
    ker = [[sum((D.gmul(D.gconj(cv[y][i]), a) for i, a in cv[x].items() if i in cv[y]), (0, 0)) if False else
            __import__('functools').reduce(D.gadd, [D.gmul(D.gconj(cv[y][i]), a) for i, a in cv[x].items() if i in cv[y]], (0, 0))
            for y in range(N)] for x in range(N)]
    sigma0 = [[(0, 0)]*N for _ in range(N)]; sigma0[w0][w0] = (1, 0)
    return D.todict(model(D.dense(A), sigma0, ker, k, tcheck, dC, N)) != rho
for name in ('P6b', 'P7'):
    q = w = 0
    for N, d, nR, dC in [(2, 2, 2, 2), (2, 2, 4, 2), (4, 2, 2, 2), (4, 4, 2, 2)]:
        for rep in range(4):
            if name == 'P6b':
                k = rng.randrange(1, 4); r = run(N, d, nR, dC, k, k, 0, k+1)
            else:
                Wn = N*(N-1)+1; k = 1; r = run(N, d, nR, dC, k, Wn, k, k+Wn+1)
            if r is None: continue
            q += 1; w += r
    log(f"{name}: differs in {w}/{q} qualifying -> {'PASS' if w > 0 else 'FAIL'}")
out.close()
