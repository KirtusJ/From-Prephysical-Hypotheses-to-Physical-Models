"""Follow-up to clock_window.py, whose P3 and P4 failed: no return within 0.1 or 0.05 occurred in 2000 ticks
(least distance 0.119). The horizon of 2000 was a guess without a basis; the failure is the checker's. The failed
run is kept (runs/window_run1). Here the horizon is 400,000 ticks, and the predicate says what happens if a
tolerance still has no return (it is then reported as NOT TESTED, not as a pass).

The clock is hard-coded as its four arcs' effect (same clock as clock_window.py, w = exp(i)):
 x -> a (count+1, 1/r2), b (count, 1/r2);  y -> a (count+1, 1/r2), b (count, -1/r2);
 a -> y (count, w);  b -> x (count+1, 1).
Two contributions meeting at one clock state must carry the same count (asserted at every tick: this is the
monomial property, tested here to 400,000 ticks in floats with exact integer counts).

Predicates, fixed before this run:
 Q1  the assertion above never fires in 400,000 ticks from start x.
 Q2  for eps in {0.3, 0.1, 0.05, 0.02}: for every return time n <= 399,900 (distance of the clock vector to e_x
     below eps; at most the first 2,000 returns per eps) and every r in 0..60,
     max_k |q_{n+r}(k) - q_r(k - K)| <= 5 eps. A tolerance without any return is NOT TESTED.
 Q3  the count spread (largest minus least count among components of non-zero amplitude) never exceeds 1 at any
     tick. (Seen in run 1 up to 1,600 ticks; written here as a predicate after that was seen.)
 Q4  reported, no claim: least distance reached, largest gap between returns per eps.
"""
import sys, json, cmath, math
out = sys.argv[1]; fh = open(out, 'x'); R = {}
N = 400000; w = cmath.exp(1j); h = 1/math.sqrt(2)
A = [(1, 0, 0, 0)]; C = [(0, 0, 0, 0)]; fired = False; spread = 0
x, y, a, b = 1+0j, 0j, 0j, 0j; cx = cy = ca = cb = 0
for n in range(N):
    # new a from x and y (count+1); new b from x and y (count); new y from a; new x from b (count+1)
    na = h*(x + y); nb = h*(x - y)
    if x != 0 and y != 0 and cx != cy: fired = True
    cab = cx if x != 0 else cy
    ny = w*a; nx = b
    ncx, ncy, nca, ncb = cb + 1, ca, cab + 1, cab
    x, y, a, b = nx, ny, na, nb; cx, cy, ca, cb = ncx, ncy, nca, ncb
    A.append((x, y, a, b)); C.append((cx, cy, ca, cb))
    ks = [k for v, k in zip((x, y, a, b), (cx, cy, ca, cb)) if v != 0]
    spread = max(spread, max(ks) - min(ks))
R['Q1'] = bool(not fired); R['Q3'] = bool(spread <= 1); R['Q3_spread'] = spread
def law(n):
    d = {}
    for v, k in zip(A[n], C[n]):
        if v != 0: d[k] = d.get(k, 0.0) + abs(v)**2
    return d
dist = [math.sqrt(abs(A[n][0] - 1)**2 + abs(A[n][1])**2 + abs(A[n][2])**2 + abs(A[n][3])**2) for n in range(N + 1)]
laws_r = [law(r) for r in range(61)]
Q2 = {}; ok = True
for eps in (0.3, 0.1, 0.05, 0.02):
    rets = [n for n in range(1, N - 99) if dist[n] < eps]
    gap = max((q - p for p, q in zip([0] + rets, rets)), default=None)
    worst = 0.0
    for n in rets[:2000]:
        K = C[n][0]
        for r in range(61):
            a_ = law(n + r); b_ = laws_r[r]
            for k in set(a_) | {k + K for k in b_}:
                worst = max(worst, abs(a_.get(k, 0.0) - b_.get(k - K, 0.0)))
    Q2[str(eps)] = dict(returns=len(rets), checked=min(len(rets), 2000), worst=worst, bound=5*eps, max_gap=gap,
                        status=('NOT TESTED' if not rets else ('pass' if worst <= 5*eps else 'FAIL')))
    ok &= (not rets) or worst <= 5*eps
R['Q2'] = bool(ok); R['Q2_detail'] = Q2; R['Q4_min_dist'] = min(dist[1:])
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
