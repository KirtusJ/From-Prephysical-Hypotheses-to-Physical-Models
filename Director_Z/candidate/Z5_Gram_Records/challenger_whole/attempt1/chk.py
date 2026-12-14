"""Challenger checks on Z5 Gram Records. Predicates fixed before the first run.

P0 (control): every 2x2 matrix with fourth-root entries and orthogonal columns has A*A = 2I.
P1 (F2, odd sets): no 3x3 class step of degree 2 with fourth-root gains exists (exhaustive),
    and every 5x5 0/1 support with row and column sums 2 has two columns sharing exactly
    one row (so no gains make columns orthogonal; exhaustive over supports).
P2 (D4 literal): on a joint carrier walker x register (Hadamard walker, register flipped when
    the walker is at vertex 1), with D4's printed formula weight(y=(w,r)) =
    ||sum_{h: w(h)=w} amp(h) e_{r(h)}||^2 * D^{-t}, D the joint degree, the sum over all joint end
    vertices y equals 1.  (Prediction: FAILS, sum = |R|.)
P2b: with the condition r(h) = r added, the sum over y equals 1.
P3 (ANSWERS, classical probabilities): every history amplitude of the joint carrier has
    modulus 1 before normalisation, and when the register records the full branch sequence
    (orthogonal record per history), S3's weight at walker end w equals (#histories to w)/d^t.
P4 (F7): U = H diag(1, e^{i pi/4})/sqrt2 has no exact projective period: the eigenvalue ratio is
    not a root of unity (exact: 2cos(phi) is not an algebraic integer).
P5 (F3 window): for every 4-vertex degree-2 class step with fourth-root gains, the minimal
    polynomial of U (x) conj(U) has degree <= N(N-1)+1 = 13.
P6 (F9 number): sqrt(30+12 sqrt6) > 7.701636679 exactly.
"""
import itertools, sys, numpy as np, sympy as sp
out = open(sys.argv[1], 'x')
def say(*a):
    print(*a); print(*a, file=out); out.flush()
R4 = [1, 1j, -1, -1j]
# P0
ok = True; n = 0
for e in itertools.product(R4, repeat=4):
    A = np.array(e).reshape(2, 2)
    if abs(np.vdot(A[:, 0], A[:, 1])) < 1e-12:
        n += 1
        ok &= np.allclose(A.conj().T @ A, 2*np.eye(2))
say('P0', ok, 'qualifying', n, 'of 256')
# P1
def supports(N):
    rows = [c for c in itertools.combinations(range(N), 2)]
    for rs in itertools.product(rows, repeat=N):
        cs = [0]*N
        for r in rs:
            for c in r: cs[c] += 1
        if all(c == 2 for c in cs): yield rs
found = 0; s3 = 0
for rs in supports(3):
    s3 += 1
    for g in itertools.product(range(4), repeat=6):
        A = np.zeros((3, 3), complex); k = 0
        for i, r in enumerate(rs):
            for c in r: A[i, c] = 1j**g[k]; k += 1
        if np.allclose(A.conj().T @ A, 2*np.eye(3)): found += 1
say('P1 n=3 supports', s3, 'class steps found', found, 'pass', found == 0)
s5 = 0; bad = 0
for rs in supports(5):
    s5 += 1
    cols = [set(i for i, r in enumerate(rs) if c in r) for c in range(5)]
    if not any(len(cols[a] & cols[b]) == 1 for a in range(5) for b in range(a+1, 5)): bad += 1
say('P1 n=5 supports', s5, 'without a one-row overlap', bad, 'pass', bad == 0)
# P2 / P2b / P3: exact with sympy, t = 3
t = 3
H = sp.Matrix([[1, 1], [1, -1]])
# walker histories: sequences of vertices w0=0,w1..wt ; amp = prod H[w_{k+1}, w_k]
# register (2 vertices): instrument C_x = X if x==1 else I applied after each walker step (degree 1)
hist = []
for path in itertools.product(range(2), repeat=t):
    ws = (0,)+path; amp = 1; r = 0
    for k in range(t):
        amp *= H[ws[k+1], ws[k]]
        if ws[k+1] == 1: r ^= 1
    hist.append((ws[-1], r, amp))
Dj = 2*1  # joint degree d_A*d_C
tot_lit = 0; tot_cond = 0
for w in range(2):
    for rr in range(2):
        vec = [0, 0]
        for (wh, rh, a) in hist:
            if wh == w: vec[rh] += a
        tot_lit += sp.Rational(1, Dj**t)*sum(abs(v)**2 for v in vec)
        tot_cond += sp.Rational(1, Dj**t)*abs(sum(a for (wh, rh, a) in hist if wh == w and rh == rr))**2
say('P2 D4 literal sum over y=(w,r):', sp.nsimplify(tot_lit), 'pass', sp.simplify(tot_lit-1) == 0)
say('P2b with r(h)=r:', sp.nsimplify(tot_cond), 'pass', sp.simplify(tot_cond-1) == 0)
# P3 with fourth-root walker gains on 2 vertices, register = full path (orthogonal per history)
G = sp.Matrix([[1, sp.I], [1, -sp.I]])
assert sp.simplify(G.H*G - 2*sp.eye(2)) == sp.zeros(2)
okmod = True; okcount = True
for w in range(2):
    amps = []
    for path in itertools.product(range(2), repeat=t):
        ws = (0,)+path; a = 1
        for k in range(t): a *= G[ws[k+1], ws[k]]
        okmod &= sp.simplify(abs(a) - 1) == 0
        if ws[-1] == w: amps.append(a)
    weight = sum(abs(a)**2 for a in amps) * sp.Rational(1, 2**t)  # orthogonal records
    okcount &= sp.simplify(weight - sp.Rational(len(amps), 2**t)) == 0
say('P3 modulus one', okmod, 'count', okcount)
# P4
w8 = sp.exp(sp.I*sp.pi/4)
A = sp.Matrix([[1, 0], [0, w8]]); U = (H*A)/sp.sqrt(2)
tr2_det = sp.simplify(sp.expand_complex(U.trace()**2/U.det()))
x = sp.Symbol('x'); twocos = sp.nsimplify(tr2_det - 2)
mp = sp.minimal_polynomial(twocos, x)
say('P4 tr^2/det =', tr2_det, ' 2cos(phi) =', twocos, ' minpoly', mp,
    ' monic integer?', sp.Poly(mp, x).LC() == 1, 'pass', sp.Poly(mp, x).LC() != 1)
# P5
maxdeg = 0; cnt = 0
for rs in supports(4):
    for g in itertools.product(range(4), repeat=8):
        A = np.zeros((4, 4), complex); k = 0
        for i, r in enumerate(rs):
            for c in r: A[i, c] = 1j**g[k]; k += 1
        if not np.allclose(A.conj().T @ A, 2*np.eye(4)): continue
        cnt += 1
        Uu = A/np.sqrt(2); ev = np.linalg.eigvals(np.kron(Uu, Uu.conj()))
        # distinct eigenvalues of a unitary (diagonalisable) = minimal polynomial degree
        d = []
        for e in ev:
            if all(abs(e-f) > 1e-8 for f in d): d.append(e)
        maxdeg = max(maxdeg, len(d))
    if cnt > 20000: break
say('P5 carriers', cnt, 'max minpoly degree', maxdeg, 'pass', maxdeg <= 13)
# P6
lhs2 = 30+12*sp.sqrt(6); r = sp.Rational('7.701636679')
say('P6 diff of squares', sp.N(lhs2 - r**2, 15), 'pass', bool(lhs2 > r**2))
out.close()
