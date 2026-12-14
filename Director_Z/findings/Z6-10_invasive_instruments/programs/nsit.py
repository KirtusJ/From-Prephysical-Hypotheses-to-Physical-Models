"""Z6-10. Is an instrument of the class invasive? Map cells: records and measurement; composition (independent
instruments). Question posted to Director G6 first (PR 321 comment 7626411723).

Model. Walker: Hadamard walk on the cycle Z_N, N = 3; vertices (x, c), c in {0, 1} (0 = right); one tick = coin
H = [[1,1],[1,-1]] (unnormalised) on c, then x -> x + 1 if c = 0 else x - 1 (degree 2, A*A = 2I).
Instrument at tick t (after t walker ticks): W = sum_x |x><x| (x) C_x on a register qubit started at 0, C_x a class
coin of one degree d_r for every x (controlled on position only). Families:
 F1: d_r = 1, monomial 2x2 with gains in {1, i, -1, -i}: 32 coins, 32^3 = 32,768 instruments.
 F2: d_r = 2, entries in {1, -1}, orthogonal columns: 8 coins, 8^3 = 512 instruments.
Starts: the 6 sharp walker vertices; t in {0, 1, 2, 3}; end tick T = 5 (instrument then T - t walker ticks).
Square: weights |amplitude|^2 summed over the register. Count: number of joint paths (non-zero arcs, gains ignored).
Arithmetic: Gaussian integers as pairs of Python ints; nothing is normalised; no float anywhere.

Predicates, fixed before the first run:
 P1 (square, characterisation) for every instrument, start and t: the walker's reduced (unnormalised) density
    matrix after the instrument equals d_r times the one without it  <=>  C_x|0> is the same vector for every
    position x where the walker has non-zero amplitude at tick t.
 P2 (count) for every instrument, start and t: the end-vertex count law at T with the instrument equals d_r times
    the law without it (count NSIT holds for every class instrument).
 P3 (square, one direction) whenever P1's right-hand side holds, the end-vertex square law at T equals d_r times
    the law without it. (The converse is not claimed for this one later evolution; the number of instruments
    that record but leave this end law unchanged is printed.)
 P4 (ideal negative instrument) start (0, 0), t = 1, C_1 = X and C_x = I elsewhere: the square end law at T
    changes and the count end law does not.
 P5 (two instruments, composition) instrument 1 any of F1 at t1 = 1 on register 1; instrument 2 = X at site 0,
    I elsewhere, at t2 = 3 on register 2; start (0, 0); T = 5. Count: the law of register 2 at T is unchanged by
    instrument 1 for all 32,768 choices. Square: it changes for at least one choice.
 C0 control with a forced failure: a non-uniform 'instrument' (C_0 = [[1,1],[1,-1]], C_x = I elsewhere; degree 2
    at site 0, 1 elsewhere, so the joint step is not of one degree) breaks count NSIT at start (0, 0), t = 1.
"""
import sys, json, itertools
out = sys.argv[1]; fh = open(out, 'x'); R = {}
N = 3; T = 5
def gmul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def gadd(a, b): return (a[0] + b[0], a[1] + b[1])
def gconj(a): return (a[0], -a[1])
ONE, ZERO = (1, 0), (0, 0)
UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
def walk_tick(state, count):
    # state: dict (x, c, regs...) -> amp ; coin then shift
    new = {}
    for key, a in state.items():
        x, c = key[0], key[1]
        for c2 in (0, 1):
            g = (-1, 0) if (c == 1 and c2 == 1) else ONE
            amp = a if count else gmul(g, a)
            x2 = (x + 1) % N if c2 == 0 else (x - 1) % N
            k2 = (x2, c2) + key[2:]
            new[k2] = gadd(new.get(k2, ZERO), amp)
    return {k: v for k, v in new.items() if v != ZERO}
def instrument(state, C, reg, count):
    # C: list over x of 2x2 matrices (rows = out, cols = in) of Gaussian ints
    new = {}
    for key, a in state.items():
        x = key[0]; r = key[2 + reg]
        for r2 in (0, 1):
            g = C[x][r2][r]
            if g == ZERO: continue
            amp = a if count else gmul(g, a)
            k2 = list(key); k2[2 + reg] = r2; k2 = tuple(k2)
            new[k2] = gadd(new.get(k2, ZERO), amp)
    return {k: v for k, v in new.items() if v != ZERO}
def run(start, insts, count):
    # insts: list of (tick, C, reg); registers all start at 0
    nreg = 2
    state = {start + (0,) * nreg: ONE}
    for t in range(T + 1):
        for (ti, C, reg) in insts:
            if ti == t: state = instrument(state, C, reg, count)
        if t < T: state = walk_tick(state, count)
    return state
def end_law(state, count, idx=(0, 1)):
    law = {}
    for k, a in state.items():
        kk = tuple(k[i] for i in idx)
        law[kk] = law.get(kk, 0) + (a[0] if count else a[0]*a[0] + a[1]*a[1])
    return law
def scale(law, f): return {k: f * v for k, v in law.items()}
def rho_at(start, t, C):
    state = {start + (0, 0): ONE}
    for _ in range(t): state = walk_tick(state, False)
    support = sorted({k[0] for k in state})
    if C is not None: state = instrument(state, C, 0, False)
    rho = {}
    keys = list(state)
    for k1 in keys:
        for k2 in keys:
            if k1[2:] != k2[2:]: continue
            e = (k1[:2], k2[:2]); rho[e] = gadd(rho.get(e, ZERO), gmul(state[k1], gconj(state[k2])))
    return {k: v for k, v in rho.items() if v != ZERO}, support
def col0(M): return (M[0][0], M[1][0])
F1 = []
for perm in (0, 1):
    for g0 in UNITS:
        for g1 in UNITS:
            M = [[ZERO, ZERO], [ZERO, ZERO]]
            if perm == 0: M[0][0] = g0; M[1][1] = g1
            else: M[1][0] = g0; M[0][1] = g1
            F1.append(M)
F2 = []
for a, b, c in itertools.product((1, -1), repeat=3):
    d = -a * b * c
    F2.append([[(a, 0), (b, 0)], [(c, 0), (d, 0)]])
starts = [(x, c) for x in range(N) for c in (0, 1)]
P1 = P2 = P3 = True; stats = dict(cases=0, rhs_true=0, records_but_end_unchanged=0, records=0)
base_sq = {}; base_ct = {}
for s in starts:
    for t in range(4):
        base_sq[(s, t)] = end_law(run(s, [], False), False); base_ct[(s, t)] = end_law(run(s, [], True), True)
rho0 = {(s, t): rho_at(s, t, None) for s in starts for t in range(4)}
for fam, dr in ((F1, 1), (F2, 2)):
    for Cs in itertools.product(range(len(fam)), repeat=N):
        C = [fam[i] for i in Cs]
        for s in starts:
            for t in range(4):
                stats['cases'] += 1
                rho1, _ = rho_at(s, t, C); r0, support = rho0[(s, t)]
                same_rho = rho1 == {k: (dr * v[0], dr * v[1]) for k, v in r0.items()}
                rhs = len({col0(C[x]) for x in support}) == 1
                P1 &= (same_rho == rhs); stats['rhs_true'] += rhs
                lc = end_law(run(s, [(t, C, 0)], True), True)
                P2 &= (lc == scale(base_ct[(s, t)], dr))
                ls = end_law(run(s, [(t, C, 0)], False), False)
                unchanged = (ls == scale(base_sq[(s, t)], dr))
                if rhs: P3 &= unchanged
                else:
                    stats['records'] += 1; stats['records_but_end_unchanged'] += unchanged
R.update(P1=bool(P1), P2=bool(P2), P3=bool(P3), stats=stats)
I2 = [[ONE, ZERO], [ZERO, ONE]]; X2 = [[ZERO, ONE], [ONE, ZERO]]
Cneg = [I2, X2, I2]
s0 = (0, 0)
sq_change = end_law(run(s0, [(1, Cneg, 0)], False), False) != base_sq[(s0, 1)]
ct_same = end_law(run(s0, [(1, Cneg, 0)], True), True) == base_ct[(s0, 1)]
R['P4'] = bool(sq_change and ct_same)
C2 = [X2, I2, I2]
def reg2_law(insts, count): return end_law(run(s0, insts, count), count, idx=(3,))
ct2 = reg2_law([(3, C2, 1)], True); sq2 = reg2_law([(3, C2, 1)], False)
p5c = True; p5s = False
for Cs in itertools.product(range(len(F1)), repeat=N):
    C = [F1[i] for i in Cs]
    p5c &= (reg2_law([(1, C, 0), (3, C2, 1)], True) == ct2)
    p5s |= (reg2_law([(1, C, 0), (3, C2, 1)], False) != sq2)
R['P5'] = bool(p5c and p5s); R['P5_parts'] = dict(count_unchanged_all=bool(p5c), square_changes_some=bool(p5s))
Hc = [[ONE, ONE], [ONE, (-1, 0)]]
Cbad = [Hc, I2, I2]
lc = end_law(run(s0, [(1, Cbad, 0)], True), True)
R['C0'] = bool(lc != base_ct[(s0, 1)] and lc != scale(base_ct[(s0, 1)], 2))
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
