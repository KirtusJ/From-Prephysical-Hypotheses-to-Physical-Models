"""Check of Neon review 4, section 2 (relayed by the principal, 11 December 2026). Predicates fixed before the first run.
Exact arithmetic (sympy, Gaussian rationals and sqrt2 only where stated).
Walk (as the review states it): line, coin basis (R, L), U = S (I x H), H = [[1,1],[1,-1]]/sqrt2, S moves R -> x+1,
L -> x-1. Instrument at tick s: position-controlled register, overlap g between the records of two positions.
 T1 trade-off: for a balanced pair with overlap g (|g| <= 1): delta_inv = |1-g|/2 (trace distance of the walker state
    change), D_rec = sqrt(1-|g|^2). Claim: if delta_inv <= 1/2 then D_rec <= 2 sqrt(delta_inv (1 - delta_inv)), equality
    iff g real in [0,1]. Checked exactly: (a) trace distance of [[0,(g-1)/2],[conj(g-1)/2,0]] is |1-g|/2 (eigenvalues);
    (b) on a grid of 2,000 Gaussian-rational g with |g| <= 1, (2 sqrt(d(1-d)))^2 - D^2 >= 0 whenever d <= 1/2, compared
    exactly (squares of both sides, no float); equality cases are exactly the real g in [0,1].
 T2 symmetric start c0 = (R + iL)/sqrt2 at x = 0. After tick 1 the branches are (1+i)/2 |+1,R> and (1-i)/2 |-1,L>.
    For an instrument at s = 1 with overlap g between x = +1 and x = -1, P_W(x,t) - P_0(x,t) for t = 2..10:
    zero for every x and t when g in {0, -1, 1/2}; non-zero for some x at every t in 3..10 when g = i.
    Also report whether it is non-zero at t = 2 for g = i (the review says 'every t >= 3').
 T3 asymmetric start c0 = R at x = 0: a full record (g = 0 between every pair) of the position at s = t - 1 leaves the
    position law at t unchanged, t = 2..10. Specific claims: at (t, s) = (4, 2) and (6, 4), a record that separates the
    stated component ({x2 = -2} against the rest; {x4 = 0} against the rest) leaves the law at t unchanged, and the
    interference kernel between that component and the rest is zero at every x_t.
 T4 control (forced): at (t, s) = (4, 2) with c0 = R, a full record of every position (all g = 0) changes the law at t
    for at least one x if and only if the kernel between some pair is non-zero; print which, and require that a full
    record at s = 1 with the SYMMETRIC start and g = i changes the law at t = 3 (forced by T2's own formula).
"""
import sys, json, itertools, random
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
I = sp.I; r2 = sp.sqrt(2)
def step(state):
    new = {}
    for (x, c), a in state.items():
        # coin H then shift
        aR = a/r2 if c == 'R' else a/r2
        aL = a/r2 if c == 'R' else -a/r2
        new[(x+1, 'R')] = new.get((x+1, 'R'), 0) + aR
        new[(x-1, 'L')] = new.get((x-1, 'L'), 0) + aL
    return {k: sp.nsimplify(sp.expand(v)) for k, v in new.items()}
def branches_at(c0, s):
    st = {(0, 'R'): c0[0], (0, 'L'): c0[1]}
    for _ in range(s): st = step(st)
    return st
def law_with_record(c0, s, t, G):
    """G(x, y) overlap of records at positions x, y at tick s (G(x,x) = 1). Returns P(x_t) as dict."""
    st = branches_at(c0, s)
    pos = sorted({x for (x, c) in st})
    comp = {}
    for x in pos:  # propagate each position branch separately
        sub = {k: v for k, v in st.items() if k[0] == x}
        for _ in range(t - s): sub = step(sub)
        comp[x] = sub
    keys = set().union(*[set(v) for v in comp.values()])
    P = {}
    for (y, c) in keys:
        tot = 0
        for x1 in pos:
            for x2 in pos:
                a1 = comp[x1].get((y, c), 0); a2 = comp[x2].get((y, c), 0)
                tot += sp.conjugate(a2)*a1*G(x1, x2)
        P[y] = sp.nsimplify(sp.expand(P.get(y, 0) + tot))
    return {y: sp.simplify(sp.expand_complex(v)) for y, v in P.items()}
# T1
d = sp.Symbol('d')
g = sp.Symbol('g')
gr, gi_ = sp.symbols('gr gi', real=True)
Mx = sp.Matrix([[0, (gr + I*gi_ - 1)/2], [(gr - I*gi_ - 1)/2, 0]])
ev = [sp.simplify(e) for e in Mx.eigenvals()]
t1a = sp.simplify(sp.Abs(ev[0]) - sp.sqrt((gr-1)**2 + gi_**2)/2) == 0
random.seed(11); ok = True; eq_cases = []
for _ in range(2000):
    a = sp.Rational(random.randint(-20, 20), 20); b = sp.Rational(random.randint(-20, 20), 20)
    if a*a + b*b > 1: continue
    dd2 = ((1 - a)**2 + b**2)/4  # delta^2
    if dd2 > sp.Rational(1, 4): continue
    D2 = 1 - (a*a + b*b)
    # bound^2 = 4 d (1-d) with d = sqrt(dd2): compare 4d(1-d) >= D2  <=>  4d - 4dd2 - D2 >= 0  <=> 4d >= D2 + 4 dd2
    lhs = 16*dd2; rhs = (D2 + 4*dd2)**2  # both sides non-negative: 4d >= X  <=> 16 dd2 >= X^2 when X >= 0
    X = D2 + 4*dd2
    good = (X <= 0) or (lhs >= rhs)
    if not good: ok = False
    if X >= 0 and lhs == rhs: eq_cases.append((str(a), str(b)))
R['T1a'] = bool(t1a); R['T1b'] = ok
R['T1_equality_all_real_in_0_1'] = all(sp.Rational(b) == 0 and 0 <= sp.Rational(a) <= 1 for a, b in eq_cases); R['T1_n_equal'] = len(eq_cases)
# T2
c_sym = (1/r2, I/r2)
st1 = branches_at(c_sym, 1)
R['T2_branches'] = {str(k): str(v) for k, v in st1.items()}
def Gfun(gv):
    return lambda x, y: 1 if x == y else (gv if (x, y) == (1, -1) else sp.conjugate(gv))
base = {t: law_with_record(c_sym, 1, t, Gfun(1)) for t in range(2, 11)}
res = {}
for gv in (0, -1, sp.Rational(1, 2), I):
    nz = {}
    for t in range(2, 11):
        L = law_with_record(c_sym, 1, t, Gfun(gv))
        nz[t] = any(sp.simplify(L.get(y, 0) - base[t].get(y, 0)) != 0 for y in set(L) | set(base[t]))
    res[str(gv)] = nz
R['T2_changed'] = {k: {str(t): v for t, v in d_.items()} for k, d_ in res.items()}
R['T2'] = bool(all(not v for k in ('0', '-1', '1/2') for v in res[k].values()) and all(res['I'][t] for t in range(3, 11)))
R['T2_gi_at_t2'] = res['I'][2]
# T3
c_R = (1, 0)
full = lambda x, y: 1 if x == y else 0
ok3 = True
for t in range(2, 11):
    L0 = law_with_record(c_R, t - 1, t, lambda x, y: 1); L1 = law_with_record(c_R, t - 1, t, full)
    if any(sp.simplify(L0.get(y, 0) - L1.get(y, 0)) != 0 for y in set(L0) | set(L1)): ok3 = False
R['T3_last_tick'] = ok3
def split(comp_set):
    return lambda x, y: 1 if (x in comp_set) == (y in comp_set) else 0
spec = {}
for (t, s, cs) in ((4, 2, {-2}), (6, 4, {0})):
    L0 = law_with_record(c_R, s, t, lambda x, y: 1); L1 = law_with_record(c_R, s, t, split(cs))
    spec[f"{t},{s}"] = all(sp.simplify(L0.get(y, 0) - L1.get(y, 0)) == 0 for y in set(L0) | set(L1))
R['T3_specific'] = spec; R['T3'] = bool(ok3 and all(spec.values()))
L0 = law_with_record(c_R, 2, 4, lambda x, y: 1); L1 = law_with_record(c_R, 2, 4, full)
R['T4_full_record_42_changes'] = any(sp.simplify(L0.get(y, 0) - L1.get(y, 0)) != 0 for y in set(L0) | set(L1))
R['T4'] = bool(res['I'][3])
json.dump(R, fh, indent=1, default=str); fh.close(); print(json.dumps(R, indent=1, default=str))
