"""Follow-up to neon_reply_check.py Q6, Q7 (written after their failures; predicates fixed before this run):
 R1 Neon's 13 is the rounding count: np.unique(np.round(angle,6)) gives 13 AND both +pi and -pi (index +9 and -9) occur.
 R2 the Loschmidt sequence of the one-plaquette state under W3 over ticks 1..18 is printed; R2 passes if 1/81 occurs at some tick (to 1e-12).
 R3 under W3, the echo of a two-adjacent-plaquette state and of the state shift_p(e00,0,+1) composed with shift_p(.,0,+1) (charge 2) at ticks 6, 12 printed (informational: does any natural 'bare glueball' give 1/81 at tick 6?)."""
import sys, os, numpy as np, importlib.util
from scipy.linalg import expm
from collections import deque
s = importlib.util.spec_from_file_location('g', os.path.join(sys.argv[1], 'replay_2d_z3_gauge_2x3.py')); g = importlib.util.module_from_spec(s); s.loader.exec_module(g)
f = open(sys.argv[2], 'x')
hl, vl, pl, gauss, wind, sh = g.make_torus(3, 2); seed = (0,)*12
seen = {seed: 0}; sts = [seed]; q = deque([seed])
while q:
    e = q.popleft()
    for p in range(6):
        for sg in (1, -1):
            en = sh(e, p, sg)
            if en not in seen: seen[en] = len(sts); sts.append(en); q.append(en)
n = len(sts); HE = np.diag([sum(v != 0 for v in e) for e in sts]).astype(float); HB = np.zeros((n, n))
for i, e in enumerate(sts):
    for p in range(6): HB[seen[sh(e, p, 1)], i] += 1; HB[seen[sh(e, p, -1)], i] += 1
W3 = expm(1j*(2*np.pi/9)*HB) @ expm(-1j*(2*np.pi/3)*HE)
ang = np.angle(np.linalg.eigvals(W3)); idx = np.round(ang*18/(2*np.pi)).astype(int)
r6 = len(np.unique(np.round(ang, 6)))
print(f"R1 {'PASS' if (r6 == 13 and 9 in idx and -9 in idx) else 'FAIL'}: rounding count {r6}; indices present {sorted(set(idx.tolist()))}; mod 18: {len(set((idx % 18).tolist()))}", file=f)
def seq(psi): 
    out = []; p = psi.copy()
    for k in range(1, 19): p = W3 @ p; out.append(abs(np.vdot(psi, p))**2)
    return out
def basis(e): v = np.zeros(n, complex); v[seen[e]] = 1; return v
L1 = seq(basis(sh(seed, 0, 1)))
print(f"R2 {'PASS' if any(abs(x-1/81) < 1e-12 for x in L1) else 'FAIL'}: one-plaquette echo ticks 1..18 = {[round(x, 10) for x in L1]}", file=f)
for name, e in [('two adjacent plaquettes', sh(sh(seed, 0, 1), 1, 1)), ('plaquette 0 twice', sh(sh(seed, 0, 1), 0, 1)), ('plaquettes 0 and 3', sh(sh(seed, 0, 1), 3, 1))]:
    L = seq(basis(e)); print(f"R3 {name}: ticks 6,12,18 = {L[5]:.10f}, {L[11]:.10f}, {L[17]:.10f}; 1/81 anywhere: {[k+1 for k,x in enumerate(L) if abs(x-1/81)<1e-12]}", file=f)
f.close()
