#!/usr/bin/env python3
"""Z5-09: independent numerical check of the varying-slope statement (GPTAuditor 2, ZG1-U02 part B) on
Director G4's agreed instance, with this side's own implementation (no code of G4's or the auditor's).

Step: W = S H M, M = exp(-i V(eps x)), V(q) = q + (1 - cos q)/4, H real Hadamard on the rail index,
S moves rail 0 one site right and rail 1 one site left. n = 1/eps ticks (scaled lapse 1).
Preparation (G4's contract, PR 293 comment 7427594095 and the flagship README): Gaussian
exp(-eps x^2/2 + 0.3 i x) on rail 0, projected on the band of U(k) = diag(e^{-ik}, e^{ik}) H whose
eigenvalue has positive real part (found here by numerical diagonalization at each k, not by formula),
normalized, set to zero beyond ceil(14/sqrt(eps)) sites, normalized again.
Ray: k_{j+1} = k_j - eps V'(q_j), q_{j+1} = q_j + eps v(k_{j+1}), v(k) = cos k / sqrt(1 + cos^2 k), q_0 = 0, k_0 = 0.3.

Predicates, fixed before the first run:
 V0 (control): norm after the last tick equals 1 to 1e-11 at every n; the window is never reached.
 V1 (agreement with G4's published table): root-mean-square scaled distance from the ray at n = 16, 32, 64, 128
     equals 0.179003, 0.124745, 0.087590, 0.061723 to 5e-6 (the table has six decimals).
 V2 (rate): least-squares exponent of RMS against eps over n = 16, ..., 1024 lies in [0.4, 0.6]. Basis: the
     statement gives O(sqrt eps) as an upper bound and the initial width is of order sqrt eps, so 1/2 is expected;
     the interval is a guess at finite-size drift and may fail.
 V3 (band): least-squares exponent of the final wrong-band population against eps over the same n lies in
     [1.6, 2.4] (statement: O(eps^2)).
 V4 (control with a known answer): with V(q) = 0 (no gain) the mean scaled position at n = 128 minus the free ray
     v(0.3) is smaller in modulus than the RMS width there.
Result file is not overwritten.
"""
import sys, os, json, math, numpy as np
out = sys.argv[1] if len(sys.argv) > 1 else "z5_09_varying_slope_result.json"
if os.path.exists(out): sys.exit("refusing to overwrite " + out)
r2 = 2 ** -0.5; Hm = np.array([[1, 1], [1, -1]]) * r2
def band_projector(k):
    P = np.zeros((k.size, 2, 2), complex)
    for i, kk in enumerate(k):
        U = np.diag([np.exp(-1j * kk), np.exp(1j * kk)]) @ Hm
        w, vec = np.linalg.eig(U); j = int(np.argmax(w.real)); u = vec[:, j] / np.linalg.norm(vec[:, j])
        P[i] = np.outer(u, u.conj())
    return P
def run(n, kind="curved"):
    eps = 1.0 / n; cut = math.ceil(14 * math.sqrt(n)); size = 1 << (2 * (n + cut + 4) - 1).bit_length()
    x = np.arange(size) - size // 2; k = 2 * np.pi * np.fft.fftfreq(size)   # psi_x = sum_k e^{ikx} hat(k)
    psi = np.zeros((2, size), complex); psi[0] = np.exp(-eps * x * x / 2 + 0.3j * x)
    P = band_projector(k); hat = np.fft.fft(np.fft.ifftshift(psi, axes=1), axis=1)
    hat = np.einsum("kab,bk->ak", P, hat); psi = np.fft.fftshift(np.fft.ifft(hat, axis=1), axes=1)
    psi /= np.linalg.norm(psi); psi[:, abs(x) > cut] = 0; psi /= np.linalg.norm(psi)
    q = eps * x
    V = {"curved": q + (1 - np.cos(q)) / 4, "none": 0 * q}[kind]; dV = (lambda s: 1 + math.sin(s) / 4) if kind == "curved" else (lambda s: 0.0)
    g = np.exp(-1j * V); ray, mom = 0.0, 0.3; v = lambda kk: math.cos(kk) / math.sqrt(1 + math.cos(kk) ** 2)
    for _ in range(n):
        a, b = psi * g
        psi = np.array([np.roll(r2 * (a + b), 1), np.roll(r2 * (a - b), -1)])
        mom -= eps * dV(ray); ray += eps * v(mom)
    p = (abs(psi) ** 2).sum(0); norm = float(p.sum())
    hat = np.fft.fft(np.fft.ifftshift(psi, axes=1), axis=1, norm="ortho"); leak = float(np.linalg.norm(hat - np.einsum("kab,bk->ak", P, hat)) ** 2)
    return dict(n=n, eps=eps, ray=ray, mean=float(p @ q), rms=float(math.sqrt(p @ (q - ray) ** 2)), norm=norm, leak=leak,
                window_ok=bool(cut + n < size // 2))
R = {"predicates": {}, "values": {}}; rows = [run(n) for n in (16, 32, 64, 128, 256, 512, 1024)]; R["values"]["rows"] = rows
R["predicates"]["V0"] = all(abs(r["norm"] - 1) < 1e-11 and r["window_ok"] for r in rows)
g4 = [0.179003, 0.124745, 0.087590, 0.061723]; dev = [abs(rows[i]["rms"] - g4[i]) for i in range(4)]
R["values"]["V1_dev"] = dev; R["predicates"]["V1"] = max(dev) < 5e-6
le = np.log([r["eps"] for r in rows]); s_rms = float(np.polyfit(le, np.log([r["rms"] for r in rows]), 1)[0]); s_leak = float(np.polyfit(le, np.log([r["leak"] for r in rows]), 1)[0])
R["values"].update(exponent_rms=s_rms, exponent_leak=s_leak, rms_over_sqrt_eps=[r["rms"] / math.sqrt(r["eps"]) for r in rows], leak_over_eps2=[r["leak"] / r["eps"] ** 2 for r in rows])
R["predicates"]["V2"] = 0.4 <= s_rms <= 0.6; R["predicates"]["V3"] = 1.6 <= s_leak <= 2.4
c = run(128, "none"); R["values"]["control_free"] = c; R["predicates"]["V4"] = abs(c["mean"] - c["ray"]) < c["rms"]
R["predicates"] = {a: bool(b) for a, b in R["predicates"].items()}; R["command"] = " ".join(sys.argv); R["numpy"] = np.__version__; R["python"] = sys.version.split()[0]
json.dump(R, open(out, "x"), indent=1, sort_keys=True)
print(R["predicates"]); print("dev", dev); print("exp", s_rms, s_leak); print("rms/sqrt", [round(z, 4) for z in R["values"]["rms_over_sqrt_eps"]]); print("leak/eps2", [round(z, 4) for z in R["values"]["leak_over_eps2"]])
sys.exit(0 if all(R["predicates"].values()) else 1)
