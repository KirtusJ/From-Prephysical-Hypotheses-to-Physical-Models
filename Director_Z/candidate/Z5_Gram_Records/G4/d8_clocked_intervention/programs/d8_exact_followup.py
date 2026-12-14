"""Follow-up to d8_check.py, written after Director Codex's review (ad4bac4) reported that the
launch read in d8_check.py was computed as np.abs(z)**2 (a square root, then a square, in floating
point), so D4 compared rounded values. D2/D3 used M @ M^H on integer-valued entries and are exact.

Predicates (fixed before this run).
 X1 the launch weight recomputed exactly as Re(z)^2 + Im(z)^2 on Python integers (asserting every
    amplitude component is an integer) gives, over the same 560 cases (same seed and construction),
    the same qualifying count 462 and 462 of 462 seen within the window.
 X2 report the number of (case, tick) cells where the float read of d8_check.py and the exact read
    disagree on "differs", and the distribution of the earliest exact lag (ticks after k+1).
Result file opened with 'x'.
"""
import sys, itertools, runpy
import numpy as np
src = runpy.run_path(sys.argv[2])
N, k, W = src['N'], src['k'], src['W']
def ex(psi):
    v = psi.reshape(N, 2)[0]; s = 0
    for z in v:
        a, b = z.real, z.imag
        assert a == int(a) and b == int(b)
        s += int(a) ** 2 + int(b) ** 2
    return s
As = src['walker_steps']()
gs = [g for g in itertools.product((0, 1), repeat=N) if 0 < sum(g) < N]
T = k + 1 + W; L = k + W + 2
qual = seen = false_cells = 0; lags = {}
for A in As:
    for g in gs:
        c1 = src['carrier_traj'](A, g, L, 1, T); c0 = src['carrier_traj'](A, g, L, 0, T)
        if np.array_equal(src['rho_w'](c1[k + 1]), src['rho_w'](c0[k + 1])): continue
        qual += 1; first = None
        for t in range(k + 1, T + 1):
            de = ex(c1[t]) != ex(c0[t]); df = src['launch'](c1[t]) != src['launch'](c0[t])
            false_cells += de != df
            if de and first is None: first = t - (k + 1)
        if first is not None: seen += 1; lags[first] = lags.get(first, 0) + 1
L_ = [f"X1 exact: qualifying {qual}, seen {seen} of {qual}: {'PASS' if qual == 462 and seen == 462 else 'FAIL'}",
      f"X2 float-vs-exact disagreeing cells {false_cells}; earliest exact lag after tick k+1: {dict(sorted(lags.items()))}"]
with open(sys.argv[1], 'x') as fh: fh.write("\n".join(L_) + "\n")
print("\n".join(L_))
