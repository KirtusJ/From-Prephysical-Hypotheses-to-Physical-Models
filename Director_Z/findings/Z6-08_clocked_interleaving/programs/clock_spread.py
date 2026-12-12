"""Z6-08: is the count spread at most 1 forced by the monomial property (MP)? Observation so far: every clock
with (MP) found by this side or by challenger attempt 4 has spread <= 1. Construction tried here, worked by hand
for L = 2 before the run: the merge clock with each branch lengthened to L advances.

Clock C(L), 2 + 4L - 2... states: x, y, and two chains a_1..a_{2L-1}, b_1..b_{2L-1}.
 U: x -> (a_1 + b_1)/r2,  y -> (a_1 - b_1)/r2,  a_j -> a_{j+1},  b_j -> b_{j+1},  a_{2L-1} -> y,  b_{2L-1} -> x.
 The label of an arc is fixed by its target: P1 (factor 1 advances) = {a_1..a_L, b_{L+1}..b_{2L-1}, x},
 P2 = {b_1..b_L, a_{L+1}..a_{2L-1}, y}.  So branch a advances factor 1 L times then factor 2 L times, branch b the
 reverse, and they meet at count L after 2L ticks. L = 1 is the four-state merge clock.

Predicates, fixed before the first run (exact, sympy; for L = 1, 2, 3, 5):
 S1  T1*T2 = 0 and T1*T1 + T2*T2 = I.
 S2  (MP) from every basis start for n = 0..(8L + 4): every component zero or one monomial.
 S3  from start x the largest count spread over those ticks is exactly L, attained with weight 1/2 on each of the
     two counts.
 S4  M(z)^(4L) is a monomial matrix times ... not assumed: instead report the least p <= 16L with M(z)^p = c z^q I
     (c = +-1), if any; and (MP) for every n then follows from p ticks.
 S5  control: for L = 2 with the labels of a_2 and b_2 exchanged (P1 gets b_2, P2 gets a_2) the branches meet with
     different counts and (MP) fails at some tick <= 8.
"""
import sys, json
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
z = sp.Symbol('z'); r2 = sp.sqrt(2)
def clock(L, swap=None):
    names = ['x', 'y'] + [f'a{j}' for j in range(1, 2*L)] + [f'b{j}' for j in range(1, 2*L)]
    ix = {n: i for i, n in enumerate(names)}; m = len(names); U = sp.zeros(m, m)
    U[ix['a1'], ix['x']] = 1/r2; U[ix['b1'], ix['x']] = 1/r2; U[ix['a1'], ix['y']] = 1/r2; U[ix['b1'], ix['y']] = -1/r2
    for j in range(1, 2*L - 1):
        U[ix[f'a{j+1}'], ix[f'a{j}']] = 1; U[ix[f'b{j+1}'], ix[f'b{j}']] = 1
    U[ix['y'], ix[f'a{2*L-1}']] = 1; U[ix['x'], ix[f'b{2*L-1}']] = 1
    P1 = {'x'} | {f'a{j}' for j in range(1, L + 1)} | {f'b{j}' for j in range(L + 1, 2*L)}
    if swap:
        for u, v in swap: P1 = (P1 - {u}) | {v}
    Pm = sp.diag(*[1 if n in P1 else 0 for n in names])
    return Pm*U, (sp.eye(m) - Pm)*U, ix, m
def analyse(T1, T2, m, start, N):
    M = z*T1 + T2; v = sp.zeros(m, 1); v[start] = 1; mp = True; spread = 0; at = None
    for n in range(1, N + 1):
        v = (M*v).applyfunc(sp.expand); cnt = {}
        for e in v:
            if e == 0: continue
            t = sp.Poly(e, z).terms()
            if len(t) != 1: mp = False; continue
            (k,), c = t[0]; cnt[k] = cnt.get(k, 0) + sp.simplify(abs(c)**2)
        if cnt and max(cnt) - min(cnt) > spread: spread = max(cnt) - min(cnt); at = (n, {str(k): str(w) for k, w in cnt.items()})
        if not mp: return False, spread, at, n
    return True, spread, at, None
res = {}
for L in (1, 2, 3, 5):
    T1, T2, ix, m = clock(L)
    s1 = (T1.T*T2 == sp.zeros(m, m)) and ((T1.T*T1 + T2.T*T2).applyfunc(sp.simplify) == sp.eye(m))
    N = 8*L + 4; allmp = True
    for st in range(m):
        ok, sp_, at, _ = analyse(T1, T2, m, st, N); allmp &= ok
    ok, spr, at, _ = analyse(T1, T2, m, ix['x'], N)
    M = z*T1 + T2; Pw = sp.eye(m); per = None
    for p in range(1, 16*L + 1):
        Pw = (Pw*M).applyfunc(sp.expand)
        d = Pw[0, 0]
        if d != 0 and (Pw - d*sp.eye(m)).applyfunc(sp.expand) == sp.zeros(m, m): per = (p, str(d)); break
    res[L] = dict(states=m, S1=bool(s1), S2=bool(allmp), spread=spr, attained=at, S3=bool(spr == L and at and set(at[1].values()) == {'1/2'}), S4_period=per)
R['S1'] = all(v['S1'] for v in res.values()); R['S2'] = all(v['S2'] for v in res.values()); R['S3'] = all(v['S3'] for v in res.values())
R['S4'] = {str(L): v['S4_period'] for L, v in res.items()}; R['detail'] = {str(k): v for k, v in res.items()}
T1, T2, ix, m = clock(2, swap=[('a2', 'b2')])
ok, spr, at, failtick = analyse(T1, T2, m, ix['x'], 8)
R['S5'] = bool((not ok) and failtick is not None and failtick <= 8); R['S5_fail_tick'] = failtick
json.dump(R, fh, indent=1); fh.close(); print({k: v for k, v in R.items() if k != 'detail'}); print({k: (v['states'], v['spread'], v['attained']) for k, v in res.items()})
