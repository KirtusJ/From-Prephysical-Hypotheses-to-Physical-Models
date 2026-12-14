"""Z5 G3 O13: the Galois-conjugate rival weight inside Z5's class (Director Codex's parity note, f5133e2).

Map cell: rule row (open face: why the square). Expected: no cell moves.

sigma: the automorphism of Q(i, sqrt2) fixing i and sending sqrt2 -> -sqrt2 (so zeta8 -> -zeta8 = zeta8^5).
Rival rule R_sigma: weight of an end vertex = |sigma(psi)|^2, psi the normalised square-rule amplitude.
Carriers: degree-2 eighth-root class steps on N = 4, A = P1 (H (x) I) P2 D, D diagonal eighth roots,
P1, P2 permutations (sampled with a fixed seed), and the H*diag(1, zeta8) family; normalisation 2^(-t/2).

Predicates (fixed before the first run).
 G1 closure: sigma(A) (entrywise) is a class step with the same support (2 per row/col,
    eighth roots, sigma(A)* sigma(A) = 2I), for every sampled A.
 G2 identity: for every sampled A, start vertex, t <= 5 and end vertex, |sigma(psi_A)|^2 equals the
    square-rule weight on the carrier sigma(A) (i.e. R_sigma on A = S3 on sigma(A)), and equals
    sigma(|psi_A|^2).
 G3 normalisation and darkness: R_sigma weights sum to 1 and vanish exactly where S3's do.
 G4 equality pattern (what F1-F3 use): for pairs of states rho, rho' produced by a walker-controlled
    record instrument (C_x in {I, X}) at tick k <= 2 followed by U, the launch-vertex weights at ticks
    k+1..k+1+N(N-1) differ under S3 iff they differ under R_sigma (sigma is injective on Q(sqrt2)).
 G5 values on a named carrier differ: on H*diag(1, zeta8)*H|0> (H T H word) the bright weight is
    (2+sqrt2)/4 under S3 and (2-sqrt2)/4 under R_sigma (Director Codex's 0.85355 / 0.14645).
 G6 third order: I3 = 0 under R_sigma for 3 disjoint path sets on sampled carriers (sigma additive).
 G7 control: a non-field map (weight |psi|^2 with sqrt2 -> 1.5 substituted) violates G3's normalisation
    on some carrier; a check that G3 can fail.
Result file opened with 'x'.
"""
import sys, itertools, random
import sympy as sp

s2 = sp.sqrt(2); z8 = (1 + sp.I) / s2
def sig(e): return sp.nsimplify(sp.expand(sp.sympify(e).subs(s2, -s2)))
def sig_exact(e): return sp.expand(sp.sympify(e).xreplace({s2: -s2}))
def ab2(e): return sp.expand(e * sp.conjugate(e))
H = sp.Matrix([[1, 1], [1, -1]])
def kron(A, B): return sp.kronecker_product(A, B)
random.seed(20261211)
N = 4
perms = list(itertools.permutations(range(N)))
def pm(p):
    M = sp.zeros(N, N)
    for i, j in enumerate(p): M[j, i] = 1
    return M
roots = [sp.expand(z8**k) for k in range(8)]
As = []
for _ in range(12):
    D = sp.diag(*[random.choice(roots) for _ in range(N)])
    As.append(sp.expand(pm(random.choice(perms)) * kron(H, sp.eye(2)) * pm(random.choice(perms)) * D))
def is_class(A):
    n = A.shape[0]
    if any(sum(1 for j in range(n) if A[i, j] != 0) != 2 for i in range(n)): return False
    if any(sum(1 for i in range(n) if A[i, j] != 0) != 2 for j in range(n)): return False
    if any(sp.simplify(sp.expand(e**8) - 1) != 0 for e in A if e != 0): return False
    return sp.simplify(A.H * A - 2 * sp.eye(n)) == sp.zeros(n, n)
L = []
sA = [A.applyfunc(sig_exact) for A in As]
G1 = all(is_class(B) and all((A[i] == 0) == (B[i] == 0) for i in range(N * N)) for A, B in zip(As, sA))
L.append(f"G1 sigma(A) is a class step on the same support, {len(As)} carriers: {'PASS' if G1 else 'FAIL'}")
G2 = G3 = True; ncmp = 0
for A, B in zip(As, sA):
    for v in range(N):
        psi = sp.zeros(N, 1); psi[v] = 1; phi = psi.copy()
        for t in range(1, 6):
            psi = sp.expand(A * psi / s2); phi = sp.expand(B * phi / s2)
            wS = [sp.simplify(ab2(x)) for x in psi]
            wR = [sp.simplify(ab2(sig_exact(x))) for x in psi]
            wB = [sp.simplify(ab2(x)) for x in phi]
            for a, b, c in zip(wS, wR, wB):
                ncmp += 1
                G2 &= sp.simplify(b - c) == 0 and sp.simplify(b - sig_exact(a)) == 0
                G3 &= (a == 0) == (b == 0)
            G3 &= sp.simplify(sum(wR) - 1) == 0
L.append(f"G2 R_sigma on A = S3 on sigma(A) = sigma(S3 weight), {ncmp} comparisons: {'PASS' if G2 else 'FAIL'}")
L.append(f"G3 normalised, same dark vertices: {'PASS' if G3 else 'FAIL'}")
X = sp.Matrix([[0, 1], [1, 0]])
G4 = True; nq = nd = 0
for A in As[:6]:
    U = A / s2
    for g in itertools.product((0, 1), repeat=N):
        if 0 < sum(g) < N:
            for k in (0, 1, 2):
                st = sp.zeros(2 * N, 1); st[0] = 1
                Uj = kron(U, sp.eye(2)); C = sp.zeros(2 * N, 2 * N)
                for x in range(N): C[2*x:2*x+2, 2*x:2*x+2] = X if g[x] else sp.eye(2)
                a = st.copy(); b = st.copy()
                for t in range(k): a = sp.expand(Uj * a); b = sp.expand(Uj * b)
                a = sp.expand(C * a)
                for t in range(N * (N - 1) + 1):
                    a = sp.expand(Uj * a); b = sp.expand(Uj * b)
                    lS = [sp.simplify(ab2(a[0]) + ab2(a[1])), sp.simplify(ab2(b[0]) + ab2(b[1]))]
                    lR = [sp.simplify(ab2(sig_exact(a[0])) + ab2(sig_exact(a[1]))), sp.simplify(ab2(sig_exact(b[0])) + ab2(sig_exact(b[1])))]
                    dS = sp.simplify(lS[0] - lS[1]) != 0; dR = sp.simplify(lR[0] - lR[1]) != 0
                    nq += 1; nd += dS
                    G4 &= dS == dR
            break
L.append(f"G4 launch-read differences agree under S3 and R_sigma: {nq} comparisons, {nd} differing: {'PASS' if G4 else 'FAIL'}")
T = sp.diag(1, z8)
amp = sp.expand((H * T * H / 2) * sp.Matrix([1, 0]))
bS = sp.simplify(ab2(amp[0])); bR = sp.simplify(ab2(sig_exact(amp[0])))
G5 = sp.simplify(bS - (2 + s2) / 4) == 0 and sp.simplify(bR - (2 - s2) / 4) == 0
L.append(f"G5 H T H|0> bright: S3 {bS} = {sp.N(bS, 6)}, R_sigma {bR} = {sp.N(bR, 6)}: {'PASS' if G5 else 'FAIL'}")
G6 = True
for A in As[:4]:
    U = A / s2
    # three disjoint sets of length-3 paths from vertex 0 to vertex 0
    paths = [p for p in itertools.product(range(N), repeat=2) if U[p[0], 0] != 0 and U[p[1], p[0]] != 0 and U[0, p[1]] != 0]
    amps = [sp.expand(U[0, p[1]] * U[p[1], p[0]] * U[p[0], 0]) for p in paths]
    if len(amps) >= 3:
        a1, a2, a3 = [sig_exact(x) for x in amps[:3]]
        w = lambda *z: ab2(sum(z))
        I3 = sp.simplify(w(a1, a2, a3) - w(a1, a2) - w(a1, a3) - w(a2, a3) + w(a1) + w(a2) + w(a3))
        G6 &= I3 == 0
L.append(f"G6 I3 = 0 under R_sigma: {'PASS' if G6 else 'FAIL'}")
bad = False
for A in As:
    psi = sp.zeros(N, 1); psi[0] = 1
    for t in range(3): psi = sp.expand(A * psi / s2)
    tot = sum(sp.expand(ab2(x)).subs(s2, sp.Rational(3, 2)) for x in psi)
    if sp.simplify(tot - 1) != 0: bad = True
L.append(f"G7 control (sqrt2 -> 3/2, not a field automorphism) breaks normalisation somewhere: {'PASS' if bad else 'FAIL'}")
with open(sys.argv[1], 'x') as fh: fh.write("\n".join(L) + "\n")
print("\n".join(L))
