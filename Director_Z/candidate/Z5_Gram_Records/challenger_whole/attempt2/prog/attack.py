"""Challenger program for Z5 "Gram Records" (text in ../text). Predicates fixed BEFORE first run.

P0  Control: A=[[1,i],[1,-i]] has 2 nonzeros per row/col, 4th-root gains, A*A = 2I.
P1  ANSWERS tally as printed: 23 entries, 2 ADDED, 6 FOLLOWS (3 scoped, i.e. mark text longer
    than the bare word), 15 SILENT.  Parsed from ANSWERS.md table rows.
P2  MAP tally: 8 rows; 6 rows have a non-"none" Z5-stipulations cell.
P3  F7 example: B = H*diag(1,e^{i pi/4}) (unnormalised) is a degree-2 class step (8th roots,
    B*B=2I) and has NO exact projective period: lambda1/lambda2 not a root of unity, decided
    exactly (mu+1/mu is not an algebraic integer, or not 2cos of a rational multiple of pi).
P4  F9(a): 30+12*sqrt6 > 7.701636679345**2 exactly (sympy rational compare).
P5  S2 closure: for all degree-2 4th-root walkers on N=2 and all instruments (C_0,C_1) of one
    degree d_C in {1,2} on |R|=2 with 4th roots: X=(A x I)W has d_A*d_C nonzeros per row/col,
    unit-modulus entries that are 4th roots, X*X = d_A d_C I.
P6  D4: on the D8 clocked carrier (P10 instances) the joint-form weights over joint end
    vertices sum to 1 (normalisation D^{-t}), and the Gram form at each walker vertex equals
    the sum over r of joint weights.
P7  F1 both directions, N=2 and sampled N=4 walkers (4th roots), sharp start, k in 0..3 ticks,
    instruments as in P5 (|R|=2): rho' == rho  iff  c_x == c_y for every pair with
    P_x rho P_y != 0  (exact integer arithmetic).
P8a F2: for every changed instance of P7, some degree-2 4th-root step B on the walker
    (N even) gives diag(B rho' B*) != diag(B rho B*).
P8b F2 scope: no degree-2 2x2 block with cube-root gains exists (so with D1's fixed M=3 there
    is no degree-2 class step at all, on any N).  PASS means "no such block" (i.e. scope wound).
P9  F3: for every changed instance of P7 (start = U^k|v>, one instrument, then U alone),
    the launch-vertex read differs at some t in 0..N(N-1) ticks after the instrument (exact).
P10 D8: the clocked homogeneous step (clock L = k+N(N-1)+2, flag f, register R, padding)
    is a class step (D nonzeros per row/col, X*X = D I) and within F3's window the f=1 run's
    walker marginal at the launch vertex equals the walker-only computation of P9; f=0 run
    equals the unperturbed walker read.
P11 D8 parity: a degree-3 class walker on N=4 exists (conference matrix); with d_C=1 the joint
    degree D=3 is odd, so a degree-2 walker block padded "in the same way" (B (x) P_m, 2m=D)
    does not exist.  PASS means the obstruction exists (wound on D8's F2 sentence).
P12 F6 under the reading K_ij = 2Re<a_i,a_j>/(|a_i|^2+|a_j|^2) (K is NOT defined in the
    input; this reading is the challenger's): sum_{i<j}K >= -n/2 on 20000 random instances,
    and equality instances built by the classification attain -n/2; a near-miss (unequal norms,
    vectors summing to 0 overall but not per class) is strictly above -n/2.
"""
import itertools, random, re, sys, os
import numpy as np
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results_attack_run2.txt')
f = open(OUT, 'x')
def log(*a):
    s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n'); f.flush()
TXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'text')
random.seed(20261211); np.random.seed(20261211)
res = {}
I4 = [1, 1j, -1, -1j]

def is_class(X, M):
    X = np.asarray(X, dtype=complex)
    nz = np.abs(X) > 0.5
    rows = set(nz.sum(1)); cols = set(nz.sum(0))
    if len(rows) != 1 or rows != cols: return False, None
    d = rows.pop()
    vals = X[nz]
    if not np.all(np.abs(vals**M - 1) < 1e-9): return False, None
    G = X.conj().T @ X
    return bool(np.allclose(G, d*np.eye(len(X)), atol=1e-9)), d

# P0
A0 = np.array([[1, 1j], [1, -1j]])
ok, d = is_class(A0, 4)
res['P0'] = ok and d == 2 and np.array_equal(A0.conj().T @ A0, 2*np.eye(2))
log('P0', res['P0'], A0.conj().T @ A0)

# P1
rows = []
for line in open(os.path.join(TXT, 'ANSWERS.md')):
    if line.startswith('|') and not line.startswith('|---') and not line.startswith('| Question') and not line.startswith('| Problem'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        rows.append(cells[1])
add = sum(1 for m in rows if m.startswith('ADDED')); fol = [m for m in rows if m.startswith('FOLLOWS')]
sil = sum(1 for m in rows if m.startswith('SILENT'))
scoped = sum(1 for m in fol if m != 'FOLLOWS')
log('P1 entries', len(rows), 'ADDED', add, 'FOLLOWS', len(fol), 'scoped', scoped, 'SILENT', sil)
res['P1'] = (len(rows), add, len(fol), scoped, sil) == (23, 2, 6, 3, 15)

# P2
mrows = []
for line in open(os.path.join(TXT, 'MAP.md')):
    if line.startswith('|') and not line.startswith('|---') and not line.startswith('| Row'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        mrows.append(cells)
withS = sum(1 for c in mrows if c[1].lower() != 'none')
log('P2 rows', len(mrows), 'with stipulation', withS)
res['P2'] = (len(mrows), withS) == (8, 6)

# P3
w = sp.exp(sp.I*sp.pi/4)
B = sp.Matrix([[1, w], [1, -w]])
okB, dB = is_class(np.array(B.evalf(), dtype=complex), 8)
tr = B.trace()/sp.sqrt(2); det = B.det()/2
s = sp.nsimplify(sp.simplify(sp.expand_complex(tr**2/det - 2)))   # = mu + 1/mu
x = sp.Symbol('x')
mp = sp.minimal_polynomial(s, x)
lc = sp.Poly(mp, x).LC()
log('P3 class', okB, dB, 'mu+1/mu =', s, 'minpoly', mp)
# mu root of unity => mu+1/mu = 2cos(2pi p/q) is an algebraic integer => monic integer minpoly
res['P3'] = okB and dB == 2 and abs(lc) != 1

# P4
res['P4'] = bool(sp.Integer(30) + 12*sp.sqrt(6) > sp.Rational('7.701636679345')**2)
log('P4', res['P4'], sp.N(sp.sqrt(30+12*sp.sqrt(6)), 15))

# helpers for class steps
def deg2_blocks(roots):
    out = []
    for a, b, c in itertools.product(roots, repeat=3):
        # need conj(a) b + conj(c) d = 0 -> d = -conj(a) b / conj(c)
        dd = -np.conj(a)*b/np.conj(c)
        if any(abs(dd - r) < 1e-9 for r in roots):
            dd = [r for r in roots if abs(dd-r) < 1e-9][0]
            out.append(np.array([[a, b], [c, dd]]))
    return out
B4 = deg2_blocks(I4)
perms2 = [np.eye(2), np.array([[0, 1], [1, 0]])]
deg1_2 = [P @ np.diag([a, b]) for P in perms2 for a in I4 for b in I4]
deg2_2 = B4
log('blocks: deg2 4th-root 2x2:', len(B4), ' deg1:', len(deg1_2))

# P5
bad = 0; cnt = 0
for A in deg2_2:
    for dC, pool in ((1, deg1_2), (2, deg2_2)):
        for C0 in pool:
            for C1 in pool:
                W = np.kron(np.diag([1, 0]), C0) + np.kron(np.diag([0, 1]), C1)
                X = np.kron(A, np.eye(2)) @ W
                ok, dX = is_class(X, 4); cnt += 1
                if not (ok and dX == 2*dC): bad += 1
res['P5'] = bad == 0
log('P5 triples', cnt, 'bad', bad)

# walkers
def perm_mats(n):
    for p in itertools.permutations(range(n)):
        P = np.zeros((n, n)); P[list(range(n)), list(p)] = 1; yield P
walk2 = deg2_2
walk4 = []
P4s = list(perm_mats(4))
for _ in range(40):  # run 2: was 600, run 1 timed out at 500 s (kept)
    Bk = np.zeros((4, 4), dtype=complex)
    Bk[:2, :2] = random.choice(B4); Bk[2:, 2:] = random.choice(B4)
    walk4.append(random.choice(P4s) @ Bk @ random.choice(P4s))
H4 = np.kron(np.array([[1, 1], [1, -1]]), np.array([[1, 1j], [1, -1j]]))
walk4 += [H4, np.kron(np.array([[1,1],[1,-1]]), np.array([[1,1],[1,-1]]))]
conf = np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]], dtype=complex)
walk4.append(conf)
for Wk in walk4: assert is_class(Wk, 4)[0]
instr = [(C0, C1) for pool in (deg1_2, deg2_2) for C0 in pool for C1 in pool]
instr = random.sample(instr, 60)

def deg2_steps(n):
    # degree-2 4th-root steps on n (even): pairings x block choices; enough: all for n=2, sample n=4
    if n == 2: return deg2_2
    out = []
    for pairing in ([(0,1),(2,3)], [(0,2),(1,3)], [(0,3),(1,2)]):
        for b1 in B4:
            for b2 in B4[:4]:  # run 2: was 16
                X = np.zeros((4, 4), dtype=complex)
                (a, b), (c, e) = pairing
                X[np.ix_([a, b], [a, b])] = b1; X[np.ix_([c, e], [c, e])] = b2
                out.append(X)
    return out

def exact(z):  # assert integer-valued complex
    assert np.allclose(z, np.round(z.real) + 1j*np.round(z.imag), atol=1e-6)
    return np.round(z.real) + 1j*np.round(z.imag)

def reduced_after(A, k, C0, C1, N):
    # unnormalised: psi = A^k e0 ; instrument on walker x R (R=2, r0=0); rho' = sum P_x rho P_y <c_y|c_x>
    psi = np.zeros(N, dtype=complex); psi[0] = 1
    for _ in range(k): psi = exact(A @ psi)
    Cs = [C0, C1]
    c = [ [None]*N ]
    # register vectors c_x depend on x; walker vertices x with control x mod 2 (R-controlled by parity of x)
    cv = [Cs[x % 2][:, 0] for x in range(N)]
    rho = np.outer(psi, psi.conj())
    G = np.array([[np.vdot(cv[y], cv[x]) for y in range(N)] for x in range(N)])
    dC = int(round(np.vdot(cv[0], cv[0]).real))
    rhop = rho * G  # entries rho_xy * <c_y|c_x>  (scaled by dC)
    return psi, rho*dC, exact(rhop), cv, dC

def wk(A, N):  # P7/P8/P9 for walker A
    r = {'n': 0, 'f1': 0, 'changed': 0, 'f2': 0, 'f3': 0, 'f2n': 0}
    D2 = deg2_steps(N)
    for k in range(4):
        for C0, C1 in instr:
            psi, rho, rhop, cv, dC = reduced_after(A, k, C0, C1, N)
            r['n'] += 1
            changed = not np.array_equal(rho, rhop)
            cond = all(np.allclose(cv[x], cv[y]) for x in range(N) for y in range(N) if abs(rho[x, y]) > 0.5)
            if changed == cond: r['f1'] += 1
            if not changed: continue
            r['changed'] += 1
            D = rhop - rho
            if any(not np.allclose(np.diag(Bm @ D @ Bm.conj().T), 0) for Bm in D2): pass
            else: r['f2'] += 1
            seen = False
            Dt = D.copy()
            for t in range(N*(N-1)+1):
                if abs(Dt[0, 0]) > 0.5: seen = True; break
                Dt = exact(A @ Dt @ A.conj().T)
            if not seen: r['f3'] += 1
    return r

tot = {'n': 0, 'f1': 0, 'changed': 0, 'f2': 0, 'f3': 0}
for A, N in [(a, 2) for a in walk2] + [(a, 4) for a in walk4]:
    r = wk(A, N)
    for kk in tot: tot[kk] += r[kk]
log('P7-P9 instances', tot['n'], 'F1 agree', tot['f1'], 'changed (qualify for F2/F3)', tot['changed'],
    'F2 failures', tot['f2'], 'F3 failures', tot['f3'])
res['P7'] = tot['f1'] == tot['n']
res['P8a'] = tot['f2'] == 0
res['P9'] = tot['f3'] == 0

# P8b
w3 = [1, np.exp(2j*np.pi/3), np.exp(4j*np.pi/3)]
res['P8b'] = len(deg2_blocks(w3)) == 0
log('P8b cube-root degree-2 blocks', len(deg2_blocks(w3)))

# P10 + P6: D8 clocked carrier, N=2 walker, R=2, pad=2
def d8_check(A, C0, C1, Cconst, P, k):
    N = 2; L = k + N*(N-1) + 2
    dA = 2; dC = int(round(np.vdot(C0[:,0], C0[:,0]).real))
    blocks = {}
    W = np.kron(np.diag([1, 0]), C0) + np.kron(np.diag([0, 1]), C1)
    for fl in (0, 1):
        for c in range(L):
            if c == k:
                core = np.kron(A, np.eye(2)) @ (W if fl else np.kron(np.eye(2), Cconst))
                blocks[(c, fl)] = np.kron(core, np.eye(2))
            else:
                blocks[(c, fl)] = np.kron(np.kron(A, np.eye(2)), P)
    nb = 8; dim = 2*L*nb
    X = np.zeros((dim, dim), dtype=complex)
    idx = lambda fl, c: (fl*L + c)*nb
    for (c, fl), Bk in blocks.items():
        X[idx(fl, (c+1) % L):idx(fl, (c+1) % L)+nb, idx(fl, c):idx(fl, c)+nb] = Bk
    ok, D = is_class(X, 4)
    good = ok and D == dA*dC
    reads = {}
    for fl in (0, 1):
        s = np.zeros(dim, dtype=complex); s[idx(fl, 0)] = 1  # walker 0, r0, pad0, clock 0
        rd = []; gram_ok = True; sum_ok = True
        for t in range(1, k + 1 + N*(N-1) + 2):
            s = exact(X @ s)
            wt = np.abs(s)**2
            sum_ok &= abs(wt.sum() - D**t) < 1e-6
            blk = s.reshape(2, L, 2, 2, 2)  # f, clock, walker, R, pad
            # walker marginal at 0 = Gram form: sum over (R,pad) |amp|^2
            rd.append(wt.reshape(2, L, 2, 4).sum(axis=(0, 1, 3))[0] / D**t)
        reads[fl] = (rd, sum_ok)
    return good, reads, L

d8bad = 0; d8n = 0; p6bad = 0; d8mis = 0
Pp = np.array([[1, 1], [1, -1]], dtype=complex)
for A in random.sample(walk2, 6):
    for (C0, C1) in [(c0, c1) for c0 in deg2_2[:6] for c1 in deg2_2[:6]][:12]:
        Cc = C0
        for k in (0, 1, 2):
            good, reads, L = d8_check(A, C0, C1, Cc, Pp, k); d8n += 1
            if not good: d8bad += 1
            if not (reads[0][1] and reads[1][1]): p6bad += 1
            # walker-only prediction
            psi, rho, rhop, cv, dC = reduced_after(A, k, C0, C1, 2)
            U = A/np.sqrt(2)
            r1 = rhop/(dC*2**k); r0 = rho/(dC*2**k)
            for j, t in enumerate(range(k+1, k + 1 + 2*1 + 1)):
                r1 = U @ r1 @ U.conj().T; r0 = U @ r0 @ U.conj().T
                if abs(reads[1][0][t-1] - r1[0, 0].real) > 1e-9 or abs(reads[0][0][t-1] - r0[0, 0].real) > 1e-9:
                    d8mis += 1
log('P10 D8 carriers', d8n, 'not class', d8bad, 'window mismatches', d8mis, '| P6 sum!=1', p6bad)
res['P10'] = d8bad == 0 and d8mis == 0
res['P6'] = p6bad == 0

# P11
okc, dc = is_class(conf, 2)
res['P11'] = okc and dc == 3 and (3*1) % 2 == 1
log('P11 conference class', okc, 'degree', dc, 'joint degree with d_C=1:', 3, 'odd')

# P12
def Ksum(vs):
    n = len(vs); s = 0.0
    for i in range(n):
        for j in range(i+1, n):
            s += 2*np.real(np.vdot(vs[i], vs[j]))/(np.vdot(vs[i], vs[i]).real + np.vdot(vs[j], vs[j]).real)
    return s
viol = 0
for _ in range(20000):
    n = random.randint(2, 6); dim = random.randint(1, 3)
    vs = [np.random.randn(dim) + 1j*np.random.randn(dim) for _ in range(n)]
    if Ksum(vs) < -n/2 - 1e-9: viol += 1
u = np.array([1.0, 0]); v = np.array([0, 1.0])
eq = [u, -u, 2*v, -2*v]           # classes {1,1},{2,2}: per-class sums zero
near = [u, 2*v, -u - 2*v]          # sum 0 overall, unequal norms
log('P12 random violations', viol, 'eq inst', Ksum(eq), '(-n/2=', -2, ') near', Ksum(near), '(-n/2=', -1.5, ')')
res['P12'] = viol == 0 and abs(Ksum(eq) + 2) < 1e-12 and Ksum(near) > -1.5 + 1e-6

log('SUMMARY', ' '.join(f'{k}:{"PASS" if v else "FAIL"}' for k, v in res.items()))
f.close()
