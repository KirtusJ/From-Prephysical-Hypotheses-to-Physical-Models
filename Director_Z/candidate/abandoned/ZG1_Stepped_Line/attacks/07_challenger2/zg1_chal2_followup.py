"""Follow-up to zg1_chal2.py after P7_monotone failed. Command: python3 zg1_chal2_followup.py
Result: results_zg1_chal2_followup.json (mode 'x'). TOL 1e-9 (same basis). Start (0,+1) throughout. Window L=30.
PREDICATES (fixed before run):
F1 theta=pi/2, t=8: TV(p) to the count nonincreasing on p=0,0.002,...,1. [expect FAIL from first run]
F2 theta=2pi*4/9, t=15: same. [expect FAIL]
F3 theta=2pi/8, every t=1..24, p step 0.01: nonincreasing. [unknown]
F3b theta=0 (Hadamard), t=1..24, p step 0.01: nonincreasing. [unknown]
F4 S7 non-emptiness: "data" = all weight at site +8 after 8 ticks (reachable support). min over p in 0..1 step 0.02 and
   theta in 2pi*k/64, k=0..63 of TV(model, data) > 0.5, i.e. no (p, theta) fits. [expect hold => S7's break condition is not empty]
F5 second method for the read channel: exact mixture over read patterns (2^t patterns, pure-state evolution between reads,
   t=7, theta=pi/2, p=0.4 and 0.5) agrees with the density-matrix tick to 1e-10; and TV(0.5) > TV(0.4)+1e-6?  (reported)
"""
import json, math, itertools, numpy as np
fout = open("results_zg1_chal2_followup.json", "x")
TOL = 1e-9; L = 30; NS = 2*L+1; D = 2*NS
def idx(x, a): return 2*(x+L)+(0 if a == 1 else 1)
def Wth(th):
    W = np.zeros((D, D), dtype=complex)
    for x in range(-L, L+1):
        for a in (1, -1):
            for b in (1, -1):
                if -L <= x+b <= L: W[idx(x+b, b), idx(x, a)] = (-1 if a == b == -1 else 1)*np.exp(-1j*th*x)/math.sqrt(2)
    return W
def pos(d): return d.reshape(NS, 2).sum(axis=1).real
def binom(t):
    d = np.zeros(NS)
    for k in range(t+1): d[2*k-t+L] = math.comb(t, k)/2**t
    return d
def dist(th, T, p):
    W = Wth(th); rho = np.zeros((D, D), dtype=complex); rho[idx(0, 1), idx(0, 1)] = 1; out = []
    for t in range(1, T+1):
        r = W@rho@W.conj().T; rho = (1-p)*r+p*np.diag(np.diag(r)); out.append(pos(np.diag(rho)))
    return out
def curve(th, T, ps):
    c = np.zeros((len(ps), T))
    for i, p in enumerate(ps):
        for t, d in enumerate(dist(th, T, p)): c[i, t] = 0.5*np.abs(d-binom(t+1)).sum()
    return c
res = {"command": "python3 zg1_chal2_followup.py"}
ps = [k/500 for k in range(501)]
for nm, th, t in (("F1", math.pi/2, 8), ("F2", 2*math.pi*4/9, 15)):
    c = curve(th, t, ps)[:, t-1]; inc = np.diff(c); up = [i for i in range(len(inc)) if inc[i] > TOL]
    res[nm] = {"holds": len(up) == 0, "theta": th, "t": t, "p_increasing_from": ps[up[0]] if up else None, "p_increasing_to": ps[up[-1]+1] if up else None,
               "TV_at_start_of_rise": float(c[up[0]]) if up else None, "TV_at_end_of_rise": float(c[up[-1]+1]) if up else None, "TV_p0": float(c[0]), "TV_p1": float(c[-1])}
    print(nm, res[nm])
ps = [k/100 for k in range(101)]
for nm, th in (("F3", 2*math.pi/8), ("F3b", 0.0)):
    c = curve(th, 24, ps); bad = [(t+1, float(np.diff(c[:, t]).max())) for t in range(24) if np.diff(c[:, t]).max() > TOL]
    res[nm] = {"holds": len(bad) == 0, "theta": th, "violating_t": bad}; print(nm, res[nm])
data = np.zeros(NS); data[8+L] = 1; best = (9, None, None)
for k in range(64):
    for p in [j/50 for j in range(51)]:
        d = dist(2*math.pi*k/64, 8, p)[-1]; e = 0.5*np.abs(d-data).sum()
        if e < best[0]: best = (float(e), k, p)
res["F4"] = {"holds": best[0] > 0.5, "min_TV": best[0], "at_theta_k_of_64": best[1], "at_p": best[2]}; print("F4", res["F4"])
# F5 pattern mixture
def pattern_dist(th, T, p):
    W = Wth(th); tot = np.zeros(NS)
    for pat in itertools.product((0, 1), repeat=T):
        wt = np.prod([p if r else 1-p for r in pat])
        # ensemble of (prob, pure vector) ; a read splits the vector into its vertex components
        ens = {(): None}; vecs = [(1.0, None)]
        v0 = np.zeros(D, dtype=complex); v0[idx(0, 1)] = 1; vecs = [(1.0, v0)]
        for r in pat:
            new = []
            for pr, v in vecs:
                v = W@v
                if r:
                    for i in np.nonzero(np.abs(v) > 1e-14)[0]:
                        e = np.zeros(D, dtype=complex); e[i] = 1; new.append((pr*abs(v[i])**2, e))
                else: new.append((pr, v))
            # merge identical basis vectors to keep the list short
            merged = {}; rest = []
            for pr, v in new:
                nz = np.nonzero(np.abs(v) > 1e-14)[0]
                if len(nz) == 1 and abs(abs(v[nz[0]])-1) < 1e-12: merged[int(nz[0])] = merged.get(int(nz[0]), 0)+pr
                else: rest.append((pr, v))
            vecs = rest
            for i, pr in merged.items():
                e = np.zeros(D, dtype=complex); e[i] = 1; vecs.append((pr, e))
        for pr, v in vecs: tot += wt*pr*pos(np.abs(v)**2)
    return tot
f5 = {}
for p in (0.4, 0.5):
    a = pattern_dist(math.pi/2, 7, p); b = dist(math.pi/2, 7, p)[-1]
    f5[str(p)] = {"max_abs_diff_methods": float(np.abs(a-b).max()), "TV_to_count_pattern_method": float(0.5*np.abs(a-binom(7)).sum()), "TV_density_method": float(0.5*np.abs(b-binom(7)).sum())}
res["F5"] = {"holds": all(v["max_abs_diff_methods"] < 1e-10 for v in f5.values()), "detail": f5}; print("F5", res["F5"])
json.dump(res, fout, indent=1); fout.close()
