"""Follow-up predicates F1-F4 (fixed in notes.txt step 3 before this run). Usage: python3 chal2.py OUT RUN1JSON"""
import sys, json, math, importlib.util
import numpy as np
r1 = json.load(open(sys.argv[2]))
out = {"argv": sys.argv}
# reuse functions by exec of definitions from chal1 without running it: re-define minimal
H = np.array([[1, 1], [1, -1]]) / math.sqrt(2); C = np.array([[1, -1], [1, 1]]) / math.sqrt(2)
def step(psi, xs, kind, phi, left0=False):
    if kind == 'W':
        psi = np.tensordot(H, psi * np.exp(-1j * phi * xs), axes=(1, 0)); a, b = 1, -1
        return np.array([np.roll(psi[0], a), np.roll(psi[1], b)])
    psi = np.tensordot(C, psi, axes=(1, 0)); a, b = (-1, 1) if left0 else (1, -1)
    return np.array([np.roll(psi[0], a), np.roll(psi[1], b)]) * np.exp(1j * phi * xs)
T = 30; L = T + 8; xs = np.arange(-L, L + 1)
def dists(c, x0, kind, phi, left0=False):
    psi = np.zeros((2, len(xs)), complex); psi[c, L + x0] = 1; o = []
    for t in range(T + 1):
        o.append((abs(psi) ** 2).sum(0)); psi = step(psi, xs, kind, phi, left0)
    return o
F1 = {}
for c in (0, 1):
    for x0 in (0, 3):
        ok = {}
        for c2 in (0, 1):
            for s in (1, -1):
                w = 0
                for phi in (0.0, 2 * math.pi / 8, -0.7, 2.1, math.pi / 2):
                    a = dists(c, x0, 'WE', phi, True); b = dists(c2, -x0, 'W', s * phi)
                    w = max(w, max(float(abs(p - q[::-1]).sum()) for p, q in zip(a, b)))
                ok[f"c'={c2},s={s}"] = w
        F1[f"c={c},x0={x0}"] = ok
out["F1"] = F1; print("F1", F1)
# F2
N = 12; idx = lambda c, x: c * N + (x % N)
S = np.zeros((2 * N, 2 * N), complex)
for x in range(N):
    S[idx(0, x + 1), idx(0, x)] = 1; S[idx(1, x - 1), idx(1, x)] = 1
X = np.concatenate([np.arange(N), np.arange(N)]); Hh = np.kron(H, np.eye(N))
F2 = {}
for (N_, phi) in ((12, 2 * math.pi / 6), (12, 0.0), (12, 2 * math.pi / 4)):
    Wa = S @ Hh @ np.diag(np.exp(-1j * phi * X)); Wb = S @ Hh @ np.diag(np.exp(-1j * (phi + math.pi) * X))
    for j in range(8):
        c = np.exp(2j * math.pi * j / 8)
        rows = []
        for i in range(2 * N):
            for k in range(2 * N):
                if abs(Wa[i, k]) > 1e-12 or abs(Wb[i, k]) > 1e-12:
                    r = np.zeros(2 * N, complex); r[i] += Wa[i, k]; r[k] -= c * Wb[i, k]; rows.append(r)
        sv = np.linalg.svd(np.array(rows), compute_uv=True)
        smin = sv[1][-1]
        if smin < 1e-10:
            v = sv[2][-1].conj()
            F2[f"phi={phi:.4f} c=exp(2 pi i {j}/8)"] = {"smin": float(smin), "moduli_minmax": (float(abs(v).min()), float(abs(v).max())),
                                                      "v_phase_over_pi (comp0 x=0..11)": [round(float(np.angle(z / v[0]) / math.pi), 3) for z in v[:N]],
                                                      "comp1": [round(float(np.angle(z / v[0]) / math.pi), 3) for z in v[N:]]}
out["F2"] = F2; print("F2", json.dumps(F2, indent=0))
# F3
rev = r1["data"]["revival"]; tab = {}
for k, v in rev.items():
    m = int(k.split("m=")[1].split()[0])
    tab[k] = (v["Wm_best"], v["2a^(m/2)"]) if m % 2 == 0 else (v["W2m_best"], v["2a^m"])
out["F3"] = tab
for k, v in tab.items(): print(k, v, "ratio %.3f" % (v[0][1] / v[1]))
sp = r1["data"]["speed"]
out["F4"] = all(v["dspeed_2048"] < v["dspeed_1024"] for v in sp.values())
print("F4", out["F4"], {k: (v["dspeed_1024"], v["dspeed_2048"]) for k, v in sp.items() if "(1,0)" in k or "unbal" in k})
json.dump(out, open(sys.argv[1], "x"), indent=1, default=str)
