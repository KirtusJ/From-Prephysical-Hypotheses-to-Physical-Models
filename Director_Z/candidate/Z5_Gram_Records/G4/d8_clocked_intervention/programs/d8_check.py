"""D8 check: an intervention inside one homogeneous step (Z5 SPECIFICATION D8).

Map cell: none moves. This checks a definition of candidate Z5 (whole-case
challenger W3), not a cell of the Z5-04 map.

Construction (written before the first run).
  Carrier = clock Z_L x flag {0,1} x walker {0..N-1} x register {0,1}.
  One step U at every tick:  |c,f,w,r> -> |c+1 mod L, f> (x) B_{c,f} |w,r>.
  B_{c,f} = A (x) I_reg                      for c != k,
  B_{k,1} = (A (x) I) . CTRL                 (instrument, then walk),
  B_{k,0} = A (x) Cref                       (constant register step: reference).
  CTRL = sum_x |x><x| (x) C_x, with C_x in {I, X} chosen by a record map g.
  A ranges over degree-2 walker steps with fourth-root gains, A*A = 2I, N = 4:
  A = (H (x) I_2) . P . D, P a permutation, D diagonal fourth-root phases.
  Start: c = 0, f in {0,1}, w = w0 = 0, r = 0. Clock length L, instrument tick k.
  Amplitudes are Gaussian integers (unnormalised; the weight carries 2^-t);
  stored as complex128 with integer parts, exact below 2^53, asserted integral.

Predicates.
  D1 (class): U has exactly 2 non-zero entries per row and per column, all
     fourth roots of unity, and U*U = 2I, for every A and g tested.
  D2 (flag 1 = instrument then U alone): with L = k + N(N-1) + 2, for every tick
     t = k+1 .. k+1+N(N-1), the walker's reduced (unnormalised) density on the
     carrier equals that of the abstract model: walk k ticks, apply CTRL, then
     walk alone (A (x) I) for the remaining ticks.
  D3 (flag 0 = reference): same window, equals the abstract unmarked walk.
  D4 (visibility, F3 for the launch-vertex read): for every (A, g) whose
     instrument changes the walker's reduced state at tick k+1, the launch-vertex
     weight differs between f = 1 and f = 0 at some tick in k+1 .. k+1+N(N-1).
     Count the pairs that qualify (the hypothesis) and report the denominator.
  D5 (control, too short a clock): with L = k + 2 the instrument block recurs
     inside the window, and D2 must fail for at least one (A, g) that qualifies.
     A control that cannot fail is not a control.
  D6 (control, F1): g constant (C_x = X for all x) never changes the walker's
     reduced state, and the launch weights of f = 1 and f = 0 agree at every
     tick of the window.
Result file opened with 'x'.
"""
import itertools, sys, hashlib
import numpy as np

N, k = 4, 2
W = N * (N - 1)
I2 = np.eye(2); Xr = np.array([[0, 1], [1, 0]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex)

def walker_steps():
    out = []
    phases = [1, 1j, -1, -1j]
    rng = np.random.default_rng(20261211)
    perms = list(itertools.permutations(range(N)))
    for _ in range(40):
        p = perms[rng.integers(len(perms))]
        d = [phases[rng.integers(4)] for _ in range(N)]
        P = np.zeros((N, N), dtype=complex)
        for i, j in enumerate(p): P[j, i] = 1
        A = np.kron(H, I2) @ P @ np.diag(d)
        out.append(A)
    return out

def ctrl(g):
    M = np.zeros((2 * N, 2 * N), dtype=complex)
    for x in range(N):
        C = Xr if g[x] else I2
        M[2 * x:2 * x + 2, 2 * x:2 * x + 2] = C
    return M

def build_U(A, g, L, Cref=I2):
    n = 2 * N
    blocks = {}
    for c in range(L):
        for f in (0, 1):
            if c != k: B = np.kron(A, I2)
            elif f == 1: B = np.kron(A, I2) @ ctrl(g)
            else: B = np.kron(A, Cref)
            blocks[c, f] = B
    D = L * 2 * n
    U = np.zeros((D, D), dtype=complex)
    idx = lambda c, f: (c * 2 + f) * n
    for (c, f), B in blocks.items():
        U[idx((c + 1) % L, f):idx((c + 1) % L, f) + n, idx(c, f):idx(c, f) + n] = B
    return U, idx

def is_class(U):
    nz = np.abs(U) > 0.5
    if not (nz.sum(0) == 2).all() and (nz.sum(1) == 2).all(): return False
    if not ((nz.sum(0) == 2).all() and (nz.sum(1) == 2).all()): return False
    vals = U[nz]
    if not np.all(np.abs(vals ** 4 - 1) == 0): return False
    return np.array_equal(U.conj().T @ U, 2 * np.eye(U.shape[0]))

def rho_w(psi):  # psi over (w, r), unnormalised
    M = psi.reshape(N, 2)
    return M @ M.conj().T

def integral(v):
    return np.array_equal(v.real, np.round(v.real)) and np.array_equal(v.imag, np.round(v.imag))

def carrier_traj(A, g, L, f, T):
    U, idx = build_U(A, g, L)
    s = np.zeros(U.shape[0], dtype=complex); s[idx(0, f)] = 1  # w0=0, r=0
    out = []
    for t in range(T + 1):
        c = t % L
        out.append(s[idx(c, f):idx(c, f) + 2 * N].copy())
        assert np.abs(s).sum() == np.abs(s[idx(c, f):idx(c, f) + 2 * N]).sum()
        s = U @ s
        assert integral(s)
    return out

def abstract_traj(A, g, T, instrument):
    s = np.zeros(2 * N, dtype=complex); s[0] = 1
    out = []
    for t in range(T + 1):
        out.append(s.copy())
        B = np.kron(A, I2) @ ctrl(g) if (t == k and instrument) else np.kron(A, I2)
        s = B @ s
    return out

def launch(psi):
    return float(np.sum(np.abs(psi.reshape(N, 2)[0]) ** 2))

def main(out):
    lines = []
    As = walker_steps()
    gs = [g for g in itertools.product((0, 1), repeat=N) if 0 < sum(g) < N]
    T = k + 1 + W
    D1 = D2 = D3 = True; qual = vis = 0; d5_fail = 0; d5_qual = 0; D6 = True; ncase = 0
    for A in As:
        assert np.array_equal(A.conj().T @ A, 2 * np.eye(N))
        for g in gs:
            ncase += 1
            L = k + W + 2
            U, _ = build_U(A, g, L)
            D1 &= is_class(U)
            c1 = carrier_traj(A, g, L, 1, T); c0 = carrier_traj(A, g, L, 0, T)
            a1 = abstract_traj(A, g, T, True); a0 = abstract_traj(A, g, T, False)
            for t in range(k + 1, T + 1):
                D2 &= np.array_equal(rho_w(c1[t]), rho_w(a1[t]))
                D3 &= np.array_equal(rho_w(c0[t]), rho_w(a0[t]))
            changed = not np.array_equal(rho_w(c1[k + 1]), rho_w(c0[k + 1]))
            if changed:
                qual += 1
                if any(launch(c1[t]) != launch(c0[t]) for t in range(k + 1, T + 1)): vis += 1
                Ls = k + 2
                s1 = carrier_traj(A, g, Ls, 1, T)
                d5_qual += 1
                if any(not np.array_equal(rho_w(s1[t]), rho_w(a1[t])) for t in range(k + 1, T + 1)):
                    d5_fail += 1
        gc = (1,) * N
        L = k + W + 2
        c1 = carrier_traj(A, gc, L, 1, T); c0 = carrier_traj(A, gc, L, 0, T)
        D6 &= all(np.array_equal(rho_w(c1[t]), rho_w(c0[t])) and launch(c1[t]) == launch(c0[t]) for t in range(T + 1))
    D1 &= True
    lines.append(f"N={N} k={k} window N(N-1)+1={W+1} ticks; L={k+W+2}; walker steps={len(As)}; record maps={len(gs)}; cases={ncase}")
    lines.append(f"D1 class (degree 2, fourth roots, U*U=2I): {'PASS' if D1 else 'FAIL'}")
    lines.append(f"D2 flag 1 = instrument then U alone, ticks k+1..k+1+N(N-1): {'PASS' if D2 else 'FAIL'}")
    lines.append(f"D3 flag 0 = unmarked walk: {'PASS' if D3 else 'FAIL'}")
    lines.append(f"D4 visibility: qualifying (state changed at k+1) {qual} of {ncase}; seen in window {vis} of {qual}: {'PASS' if vis == qual and qual > 0 else 'FAIL'}")
    lines.append(f"D5 control L=k+2: D2 fails in {d5_fail} of {d5_qual} qualifying cases: {'PASS' if d5_fail > 0 else 'FAIL'}")
    lines.append(f"D6 control g constant: invisible at every tick for all {len(As)} steps: {'PASS' if D6 else 'FAIL'}")
    with open(out, 'x') as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == '__main__':
    main(sys.argv[1])
