"""Z6-10, the open limit: is every change of the walker's state made by an instrument visible to some later class
evolution followed by an end-vertex read? Same model and code as nsit.py (definitions imported by path).

Claim to test (Theorem C, stated before this run): for a walker vertex set of even size, if rho' != d_r rho, then
one degree-2 class step that pairs vertices u, v by B = [[1, g],[1, -g]], g in {1, i}, and pairs every other
vertex by H = [[1,1],[1,-1]], followed by the end-vertex read at u, gives a square weight that differs from d_r
times the weight without the instrument, for some choice of (u, v, g).

Predicates, fixed before the first run. Instruments: all of F1 (32,768) from start (0, 0) at t = 1 and t = 2, and
all of F2 (512) from every start at t = 0..3. The pairing step acts on the joint state (walker and register),
register untouched; the read sums the register.
 Q1 every case with rho' != d_r rho has some (u, v, g) whose read at u differs (the step applied to the actual
    joint state, not to a formula).
 Q2 no case with rho' = d_r rho has any (u, v, g) whose read differs.
 Q3 every pairing step used is in the class: two unit gains per column, A*A = 2I (checked as integer matrices).
 Q4 control with a forced answer: pairings that join only the two coin states of one position
    ((x,0) with (x,1), all x) never show a difference, in every case (same-position entries are unchanged).
 Q5 count: no pairing step and read shows a difference in any case (Theorem A for this later step).
"""
import sys, json, itertools, os
out = sys.argv[1]; fh = open(out, 'x'); R = {}
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'nsit.py')).read()
cut = src.index("P1 = P2 = P3 = True")
ns = {'__name__': 'nsit_defs', 'sys': sys}
exec(compile(src[:cut].replace("out = sys.argv[1]; fh = open(out, 'x'); R = {}", "R = {}"), 'nsit_defs', 'exec'), ns)
walk_tick, instrument, gmul, gadd, ONE, ZERO, F1, F2, rho_at, N = (ns[k] for k in
    ('walk_tick', 'instrument', 'gmul', 'gadd', 'ONE', 'ZERO', 'F1', 'F2', 'rho_at', 'N'))
V = [(x, c) for x in range(N) for c in (0, 1)]
def pairings_with(u, v):
    rest = [w for w in V if w not in (u, v)]
    # pair the rest in order (any complete pairing will do for the read at u)
    return [(u, v)] + [(rest[i], rest[i + 1]) for i in range(0, len(rest), 2)]
def step_matrix(pairs, g):
    M = {}
    for k, (a, b) in enumerate(pairs):
        gg = g if k == 0 else ONE
        # columns a, b ; rows a, b :  out a = in a + gg in b ; out b = in a - gg in b
        M[(a, a)] = ONE; M[(a, b)] = gg; M[(b, a)] = ONE; M[(b, b)] = (-gg[0], -gg[1])
    return M
def in_class(M):
    ok = True
    for col in V:
        ents = [M[(r, col)] for r in V if (r, col) in M]
        ok &= len(ents) == 2 and all(e[0] ** 2 + e[1] ** 2 == 1 for e in ents)
    for c1 in V:
        for c2 in V:
            s = ZERO
            for r in V:
                if (r, c1) in M and (r, c2) in M:
                    a = M[(r, c1)]; b = M[(r, c2)]; s = gadd(s, gmul((a[0], -a[1]), b))
            ok &= s == ((2, 0) if c1 == c2 else ZERO)
    return ok
def apply_step(state, M, count):
    new = {}
    for key, a in state.items():
        for r in V:
            if (r, key[:2]) in M:
                g = M[(r, key[:2])]; amp = a if count else gmul(g, a)
                k2 = r + key[2:]; new[k2] = gadd(new.get(k2, ZERO), amp)
    return {k: v for k, v in new.items() if v != ZERO}
def read(state, u, count):
    return sum((a[0] if count else a[0] ** 2 + a[1] ** 2) for k, a in state.items() if k[:2] == u)
steps = {}
for u, v in itertools.combinations(V, 2):
    for g in ((1, 0), (0, 1)):
        steps[(u, v, g)] = step_matrix(pairings_with(u, v), g)
R['Q3'] = all(in_class(M) for M in steps.values())
same_pos = [((x, 0), (x, 1), g) for x in range(N) for g in ((1, 0), (0, 1))]
def state_at(s, t, C, count):
    st = {s + (0, 0): ONE}
    for _ in range(t): st = walk_tick(st, count)
    if C is not None: st = instrument(st, C, 0, count)
    return st
Q1 = Q2 = Q4 = Q5 = True; stats = dict(cases=0, changed=0, unchanged=0)
cases = [(F1, 1, C, (0, 0), t) for C in itertools.product(range(32), repeat=N) for t in (1, 2)]
cases += [(F2, 2, C, s, t) for C in itertools.product(range(8), repeat=N) for s in V for t in range(4)]
base = {}
for fam, dr, Ci, s, t in cases:
    C = [fam[i] for i in Ci]; stats['cases'] += 1
    r1, _ = rho_at(s, t, C); r0, _ = rho_at(s, t, None)
    changed = r1 != {k: (dr * a[0], dr * a[1]) for k, a in r0.items()}
    stats['changed' if changed else 'unchanged'] += 1
    if (s, t, False) not in base: base[(s, t, False)] = state_at(s, t, None, False); base[(s, t, True)] = state_at(s, t, None, True)
    sq1 = state_at(s, t, C, False); ct1 = state_at(s, t, C, True)
    seen = False
    for (u, v, g), M in steps.items():
        a = read(apply_step(sq1, M, False), u, False); b = dr * read(apply_step(base[(s, t, False)], M, False), u, False)
        seen |= a != b
        ca = read(apply_step(ct1, M, True), u, True); cb = dr * read(apply_step(base[(s, t, True)], M, True), u, True)
        Q5 &= ca == cb
        if seen and changed: break
    if changed: Q1 &= seen
    else: Q2 &= not seen
    for (u, v, g) in same_pos:
        M = steps[(u, v, g)] if (u, v, g) in steps else step_matrix(pairings_with(u, v), g)
        Q4 &= read(apply_step(sq1, M, False), u, False) == dr * read(apply_step(base[(s, t, False)], M, False), u, False)
R.update(Q1=bool(Q1), Q2=bool(Q2), Q4=bool(Q4), Q5=bool(Q5), stats=stats)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
