"""Challenger 3 on Z5 Gram Records. Predicates fixed before the first run.

Exact arithmetic: Z[zeta8] as 4-tuples of ints (basis 1,z,z^2,z^3; z^4=-1); sympy for the rest.

P0 CONTROL: [[1,w],[1,-w]], w=e^{i pi/3}: 2 nonzeros per row/col, entries of order | 6, A*A = 2I (sympy exact).
P1 Closure (Statement 1 / S2): for every walker step A on 2 vertices of degree 2 with gains in 4th roots,
   and every family (C_0,C_1) of class steps on a 2-vertex register of one degree d_C in {1,2} (4th roots),
   X = (A (x) I) * sum_x |x><x| (x) C_x has: every entry 0 or a single 4th root; every row and column
   exactly d_A*d_C nonzeros; X*X = d_A d_C I. Also the other order W (A (x) I). Report count of triples.
P2 F2 second sentence (run 2: first non-zero entry of each row fixed to 1, since left row phases D keep (DA)*(DA) = A*A): there is no degree-2 class step on 3 vertices with 4th-root gains (exhaustive);
   also none on 3 vertices with 8th-root gains (exhaustive).
P3 F7 example: A = [[1,c],[1,-c]], c=e^{i pi/4}, is a class step (A*A=2I) and the eigenvalue ratio of A
   is not a root of unity: 2cos(phi) = T^2/D - 2 has minimal polynomial that is not monic over Z.
P4 F9(a): sqrt(30+12 sqrt6) > 1540327335869/200000000000, and that fraction equals 7.701636679345 exactly;
   and sqrt(30+12sqrt6) rounds to 7.706742 at 6 decimals (exact half-unit window).
P5 F3 (ACR14 as stated): on walkers N=4, step A = Pi1 (B1 (+) B2) Pi2 of degree 2 with 8th-root gains,
   start sigma = U^s|v>, s in 0..3, one instrument sum_x |x><x| (x) C_x on a 2-vertex register
   (C_x degree 1 or 2, 8th-root gains), then U alone: whenever Phi(sigma) != sigma, in every window of
   N(N-1)+1 = 13 consecutive ticks within t = 1..40, <v|U^t (Phi(sigma)-sigma) U^-t|v> != 0 (exact).
   Report how many instances qualify (Phi(sigma) != sigma).
P6 ANSWERS "classical probabilities FOLLOWS": a joint class step X = W(A (x) I) with A = Hadamard walker
   (N=2, d=2) and a degree-1 register R = Z_K, K = 2^t+1, C_x: r -> 2r+x mod K, is a class step, and at
   t = 4 every walker history to w leaves its own register vertex, and the walker-marginal weight
   (Gram form, d^-t normalisation) at each w equals (number of walker paths to w) * 2^-t.
P7 ANSWERS tally: parsing ANSWERS.md table rows gives 23 entries, 2 ADDED, 6 FOLLOWS, 15 SILENT,
   3 FOLLOWS with a scope qualifier after the mark.
P8 MAP tally: 8 rows; 6 with a non-'none' stipulation column.
"""
import itertools, os, sys, re
import sympy as sp

OUT = '/tmp/claude-0/s/848288062034/scratchpad/chal_z5_whole_3/results_run3.txt'
f = open(OUT, 'x')
def rep(*a):
    s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n'); f.flush()

# ---------- Z[zeta8] ----------
Z0 = (0, 0, 0, 0)
def zadd(a, b): return tuple(x + y for x, y in zip(a, b))
def zsub(a, b): return tuple(x - y for x, y in zip(a, b))
def zmul(a, b):
    r = [0] * 4
    for i in range(4):
        if a[i] == 0: continue
        for j in range(4):
            if b[j] == 0: continue
            k = i + j
            if k >= 4: r[k - 4] -= a[i] * b[j]
            else: r[k] += a[i] * b[j]
    return tuple(r)
def zconj(a):  # z -> z^-1 = -z^3, z^2 -> -z^2, z^3 -> -z
    return (a[0], -a[3], -a[2], -a[1])
def root(k):  # zeta8^k
    k %= 8; r = [0] * 4
    if k < 4: r[k] = 1
    else: r[k - 4] = -1
    return tuple(r)
ROOTS = {root(k): k for k in range(8)}
def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[ft(sum_z(zmul(A[i][k], B[k][j]) for k in range(m))) for j in range(p)] for i in range(n)]
def sum_z(it):
    r = Z0
    for x in it: r = zadd(r, x)
    return r
def ft(x): return x
def dag(A): return [[zconj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]
def is_class(A, roots_allowed):
    n = len(A)
    degs_r = [sum(1 for x in row if x != Z0) for row in A]
    degs_c = [sum(1 for i in range(n) if A[i][j] != Z0) for j in range(n)]
    if len(set(degs_r + degs_c)) != 1: return False, None
    d = degs_r[0]
    for row in A:
        for x in row:
            if x != Z0 and (x not in ROOTS or ROOTS[x] not in roots_allowed): return False, d
    P = matmul(dag(A), A)
    for i in range(n):
        for j in range(n):
            if P[i][j] != ((d, 0, 0, 0) if i == j else Z0): return False, d
    return True, d
def kron(A, B):
    return [[zmul(A[i // len(B)][j // len(B)], B[i % len(B)][j % len(B)]) for j in range(len(A) * len(B))] for i in range(len(A) * len(B))]

results = {}

# ---------- P0 ----------
w = sp.exp(sp.I * sp.pi / 3)
A0 = sp.Matrix([[1, w], [1, -w]])
p0a = all(sum(1 for x in A0.row(i) if sp.simplify(x) != 0) == 2 for i in range(2)) and all(sum(1 for x in A0.col(j) if sp.simplify(x) != 0) == 2 for j in range(2))
p0b = all(sp.simplify(x**6 - 1) == 0 for x in A0)
p0c = (sp.simplify(A0.H * A0 - 2 * sp.eye(2)) == sp.zeros(2))
results['P0'] = p0a and p0b and p0c
rep('P0 control', p0a, p0b, p0c, '->', results['P0'])

# ---------- P1 ----------
R4 = [root(0), root(2), root(4), root(6)]
def class_steps_2(deg):
    out = []
    if deg == 1:
        for perm in [(0, 1), (1, 0)]:
            for g in itertools.product(R4, repeat=2):
                M = [[Z0, Z0], [Z0, Z0]]
                for i in range(2): M[i][perm[i]] = g[i]
                out.append(M)
    else:
        for g in itertools.product(R4, repeat=4):
            M = [[g[0], g[1]], [g[2], g[3]]]
            if is_class(M, {0, 2, 4, 6})[0]: out.append(M)
    return out
I2 = [[root(0), Z0], [Z0, root(0)]]
walks = class_steps_2(2)
ok1 = None; n1 = 0  # run 3: P1 not rerun (PASS in run 1, results_run1.txt)
for A in []:
    AI = kron(A, I2)
    for dC in (1, 2):
        Cs = class_steps_2(dC)
        for C0 in Cs:
            for C1 in Cs:
                Wm = [[Z0] * 4 for _ in range(4)]
                for x, C in ((0, C0), (1, C1)):
                    for a in range(2):
                        for b in range(2): Wm[2 * x + a][2 * x + b] = C[a][b]
                for X in (matmul(AI, Wm), matmul(Wm, AI)):
                    c, d = is_class(X, {0, 2, 4, 6})
                    n1 += 1
                    if not (c and d == 2 * dC): ok1 = False
results['P1'] = ok1
rep('P1 closure: walks', len(walks), 'products checked', n1, '->', ok1)

# ---------- P2 ----------
def count_deg2(n, roots):
    cnt = 0
    rows = list(itertools.combinations(range(n), 2))
    for sup in itertools.product(rows, repeat=n):
        if any(sum(1 for r in sup if j in r) != 2 for j in range(n)): continue
        for g in itertools.product(roots, repeat=n):
            M = [[Z0] * n for _ in range(n)]
            for i, r in enumerate(sup):
                M[i][r[0]] = root(0); M[i][r[1]] = g[i]
            if is_class(M, set(ROOTS[x] for x in roots))[0]: cnt += 1
    return cnt
c4 = count_deg2(3, R4); c8 = count_deg2(3, [root(k) for k in range(8)])
results['P2'] = (c4 == 0 and c8 == 0)
rep('P2 degree-2 steps on 3 vertices: 4th roots', c4, '8th roots', c8, '->', results['P2'])

# ---------- P3 ----------
c = sp.exp(sp.I * sp.pi / 4)
A3 = sp.Matrix([[1, c], [1, -c]])
cls = sp.simplify(A3.H * A3 - 2 * sp.eye(2)) == sp.zeros(2)
T = sp.simplify(A3.trace()); D = sp.simplify(A3.det())
y = sp.nsimplify(sp.simplify(sp.expand_complex(T**2 / D - 2)))
xs = sp.Symbol('x'); mp = sp.minimal_polynomial(y, xs)
poly = sp.Poly(mp, xs)
monic_int = poly.LC() == 1 and all(cf.is_integer for cf in poly.all_coeffs())
results['P3'] = cls and not monic_int
rep('P3 F7 example: class', cls, '2cos(phi)=', y, 'minpoly', mp, 'monic over Z', monic_int, '->', results['P3'])

# ---------- P4 ----------
Tv = sp.sqrt(30 + 12 * sp.sqrt(6)); B = sp.Rational(1540327335869, 200000000000)
p4a = sp.simplify(Tv**2 - B**2) > 0
p4b = B == sp.Rational('7.701636679345')
lo, hi = sp.Rational('7.7067415'), sp.Rational('7.7067425')
p4c = (lo**2 <= 30 + 12 * sp.sqrt(6)) == True and (30 + 12 * sp.sqrt(6) < hi**2) == True
results['P4'] = bool(p4a and p4b and p4c)
rep('P4 F9 numbers', p4a, p4b, p4c, sp.N(Tv, 15), '->', results['P4'])

# ---------- P5 ----------
import random
random.seed(20261211)
R8 = [root(k) for k in range(8)]
def perm_mat(p):
    n = len(p); M = [[Z0] * n for _ in range(n)]
    for i in range(n): M[i][p[i]] = root(0)
    return M
def rand_block():
    while True:
        g = [random.choice(R8) for _ in range(4)]
        M = [[g[0], g[1]], [g[2], g[3]]]
        if is_class(M, set(range(8)))[0]: return M
def rand_walk():
    B1, B2 = rand_block(), rand_block()
    Bd = [[Z0] * 4 for _ in range(4)]
    for a in range(2):
        for b in range(2): Bd[a][b] = B1[a][b]; Bd[2 + a][2 + b] = B2[a][b]
    p1 = list(range(4)); random.shuffle(p1); p2 = list(range(4)); random.shuffle(p2)
    return matmul(matmul(perm_mat(p1), Bd), perm_mat(p2))
def rand_C(dC):
    if dC == 1:
        p = random.choice([(0, 1), (1, 0)]); M = [[Z0, Z0], [Z0, Z0]]
        for i in range(2): M[i][p[i]] = random.choice(R8)
        return M
    return rand_block()
N = 4; WIN = N * (N - 1) + 1; TMAX = 40
nq = 0; ninst = 0; ok5 = True; fails5 = []
for inst in range(150):
    A = rand_walk()
    assert is_class(A, set(range(8)))[0]
    dC = random.choice([1, 2]); Cs = [rand_C(dC) for _ in range(N)]
    vecs = [[C[r][0] for r in range(2)] for C in Cs]  # C_x|r0>, r0 = 0
    G = [[sum_z(zmul(zconj(vecs[yy][r]), vecs[xx][r]) for r in range(2)) for yy in range(N)] for xx in range(N)]  # G[x][y]=<c_y|c_x>
    v = random.randrange(N); s = random.randrange(4)
    u = [root(0) if i == v else Z0 for i in range(N)]
    for _ in range(s): u = [sum_z(zmul(A[i][k], u[k]) for k in range(N)) for i in range(N)]
    rho = [[zmul(u[i], zconj(u[j])) for j in range(N)] for i in range(N)]
    dCz = (dC, 0, 0, 0)
    Delta = [[zmul(rho[i][j], zsub(G[i][j], dCz)) for j in range(N)] for i in range(N)]
    ninst += 1
    if all(Delta[i][j] == Z0 for i in range(N) for j in range(N)): continue
    nq += 1
    row = [root(0) if i == v else Z0 for i in range(N)]  # e_v^T A^t
    vals = []
    for t in range(1, TMAX + 1):
        row = [sum_z(zmul(row[k], A[k][j]) for k in range(N)) for j in range(N)]
        rc = [zconj(x) for x in row]
        val = sum_z(zmul(zmul(row[i], Delta[i][j]), rc[j]) for i in range(N) for j in range(N))
        vals.append(val != Z0)
    for st in range(0, TMAX - WIN + 1):
        if not any(vals[st:st + WIN]):
            ok5 = False; fails5.append((inst, st))
results['P5'] = ok5
rep('P5 F3: instances', ninst, 'qualifying (changed)', nq, 'window', WIN, 'failures', fails5[:5], '->', ok5)

# ---------- P6 ----------
t6 = 4; K = 2**t6 + 1
H = [[root(0), root(0)], [root(0), root(4)]]
size = 2 * K
X = [[Z0] * size for _ in range(size)]
# X = W (A (x) I): (x,r) -> sum_y A[y][x] |y, 2r+y mod K>
for xw in range(2):
    for r in range(K):
        for yw in range(2):
            if H[yw][xw] != Z0:
                X[yw * K + (2 * r + yw) % K][xw * K + r] = H[yw][xw]
c6, d6 = is_class(X, {0, 4})
state = [Z0] * size; state[0 * K + 0] = root(0)
for _ in range(t6): state = [sum_z(zmul(X[i][k], state[k]) for k in range(size) if X[i][k] != Z0) for i in range(size)]
weights = []
for wv in range(2):
    tot = sum(zmul(state[wv * K + r], zconj(state[wv * K + r]))[0] for r in range(K))
    weights.append(sp.Rational(tot, 2**t6))
# path count by enumeration, and distinct records
paths = {0: 0, 1: 0}; recs = {0: set(), 1: set()}; ok_rec = True
for seq in itertools.product(range(2), repeat=t6):
    r = 0
    for yv in seq: r = (2 * r + yv) % K
    if r in recs[seq[-1]]: ok_rec = False
    recs[seq[-1]].add(r); paths[seq[-1]] += 1
p6 = c6 and d6 == 2 and ok_rec and all(weights[wv] == sp.Rational(paths[wv], 2**t6) for wv in range(2))
results['P6'] = p6
rep('P6 records: class', c6, 'deg', d6, 'distinct records', ok_rec, 'weights', weights, 'paths', paths, '->', p6)

# ---------- P7 ----------
txt = open('/tmp/claude-0/s/848288062034/scratchpad/chal_z5_whole_3/text/ANSWERS.md').read()
marks = []
for line in txt.splitlines():
    cells = [x.strip() for x in line.split('|')]
    if len(cells) >= 4 and cells[1] not in ('Question', 'Problem', '---') and not set(cells[1]) <= set('-'):
        m = cells[2]
        if m.split(',')[0] in ('FOLLOWS', 'ADDED', 'SILENT'): marks.append(m)
nA = sum(1 for m in marks if m.startswith('ADDED')); nF = sum(1 for m in marks if m.startswith('FOLLOWS'))
nS = sum(1 for m in marks if m.startswith('SILENT')); nFs = sum(1 for m in marks if m.startswith('FOLLOWS,'))
results['P7'] = (len(marks), nA, nF, nS, nFs) == (23, 2, 6, 15, 3)
rep('P7 tally', len(marks), nA, nF, nS, nFs, '->', results['P7'])

# ---------- P8 ----------
txt = open('/tmp/claude-0/s/848288062034/scratchpad/chal_z5_whole_3/text/MAP.md').read()
rows = [[x.strip() for x in l.split('|')] for l in txt.splitlines() if l.startswith('| ') and not l.startswith('| Row')]
nst = sum(1 for r in rows if r[2] != 'none')
results['P8'] = (len(rows), nst) == (8, 6)
rep('P8 map rows', len(rows), 'with stipulations', nst, '->', results['P8'])

rep('SUMMARY', results)
f.close()
